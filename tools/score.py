#!/usr/bin/env python3
"""Score accounts: exclusions -> floor -> derived fields -> filters -> play -> signals -> caps -> tier.

Everything company-specific lives in two JSON files (see templates/scoring.json and templates/signals.json),
so changing a weight or a threshold is a config edit, not a code change.

Usage:
  python3 tools/score.py --config templates/scoring.json --signals templates/signals.json \
      --accounts accounts.csv [--today 2026-12-09] [--out scored.csv]

Input: a CSV with one row per account. Column names are whatever your config refers to.
Empty cells are treated as missing (never as 0). Dates are YYYY-MM-DD.

Output: the input columns plus excluded_reason, floor_fail, the derived and filter fields, play, score,
tier, signals_fired, strongest_signal and score_version, sorted by play then score. A distribution summary
is printed, with a warning if more than a quarter of the scored accounts are in the top tier.

Standard library only (Python 3.9+).
"""

import argparse
import csv
import json
import sys
from datetime import date


def num(v):
    """A finite number, or None. Empty strings and text are missing, never 0."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v) if v == v and v not in (float("inf"), float("-inf")) else None
    s = str(v).strip().replace(",", "")
    if not s:
        return None
    try:
        f = float(s)
    except ValueError:
        return None
    return f if f == f and f not in (float("inf"), float("-inf")) else None


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "y", "x")


def check(row, cond):
    """cond = {"field", "op", "value"}; ops: truthy, falsy, present, >=, >, <=, <, ==, !=, in, not_in."""
    v = row.get(cond["field"])
    op, target = cond.get("op", "truthy"), cond.get("value")
    if op == "truthy":
        return truthy(v)
    if op == "falsy":
        return not truthy(v)
    if op == "present":
        return v not in (None, "")
    if op in ("in", "not_in"):
        hit = str(v).strip().lower() in [str(t).lower() for t in target]
        return hit if op == "in" else not hit
    if op in ("==", "!=") and num(target) is None:
        hit = str(v).strip().lower() == str(target).lower()
        return hit if op == "==" else not hit
    a, b = num(v), num(target)
    if a is None or b is None:
        return False  # a missing value never passes a numeric test
    return {">=": a >= b, ">": a > b, "<=": a <= b, "<": a < b, "==": a == b, "!=": a != b}[op]


def band(value, bands):
    """bands = [[min, max_or_null, label], ...]; min inclusive, max exclusive."""
    x = num(value)
    if x is None:
        return ""
    for lo, hi, label in bands:
        if x >= lo and (hi is None or x < hi):
            return label
    return ""


def days_old(v, today):
    try:
        return (today - date.fromisoformat(str(v).strip()[:10])).days
    except ValueError:
        return None


def fill(template, row):
    out = template
    for k, v in row.items():
        out = out.replace("{" + k + "}", str(v))
    return out


def score_row(row, cfg, signals, today):
    out = dict(row)
    out.update({"excluded_reason": "", "floor_fail": "", "play": "", "score": "", "tier": "",
                "signals_fired": "", "strongest_signal": "", "score_version": cfg["score_version"]})

    for rule in cfg.get("exclusions", []):
        if check(row, rule):
            out["excluded_reason"], out["tier"] = rule.get("label", rule["field"]), "Excluded"
            return out

    for rule in cfg.get("floor", []):  # in order: cheapest check first, stop at the first failure
        if not check(row, rule):
            out["floor_fail"], out["tier"] = rule.get("label", rule["field"]), "Below floor"
            return out

    for name, (a, b) in cfg.get("derived", {}).items():  # ratios, e.g. sellers per enabler
        x, y = num(row.get(a)), num(row.get(b))
        r = round(x / y, 1) if x is not None and y else ""
        out[name] = int(r) if r != "" and r == int(r) else r

    for name, f in cfg.get("filters", {}).items():
        out[name] = band(out.get(f["field"]), f["bands"])

    for play in cfg.get("plays", []):
        if all(check(out, c) for c in play.get("when", [])):
            out["play"] = play["name"]
            break

    fired, groups = [], {}
    for s in signals:
        if s.get("status", "live") != "live":
            continue
        if not all(check(out, c) for c in s.get("requires", [])):
            continue
        if not all(check(out, c) for c in s["when"]):
            continue
        if s.get("date_field"):
            age = days_old(out.get(s["date_field"]), today)
            if age is None or age < 0 or (s.get("window_days") and age > s["window_days"]):
                continue
        fired.append(s)
        g = s.get("cap_group", s["id"])
        groups[g] = groups.get(g, 0) + s["points"]

    caps = cfg.get("caps", {})
    capped = {g: min(p, caps[g]) if g in caps else p for g, p in groups.items()}
    for cc in cfg.get("combined_caps", []):
        total = sum(capped.get(g, 0) for g in cc["groups"])
        if total > cc["cap"]:  # trim the combined groups proportionally down to the cap
            for g in cc["groups"]:
                if g in capped:
                    capped[g] = capped[g] * cc["cap"] / total
    score = round(sum(capped.values()))

    tier = ""
    for t in cfg["tiers"]:
        if "signal" in t and t["signal"] in {s["id"] for s in fired}:
            tier = t["name"]
            break
        if "min" in t and score >= t["min"]:
            tier = t["name"]
            break

    top = sorted(fired, key=lambda s: -s["points"])
    out.update({"score": score, "tier": tier, "signals_fired": "; ".join(s["id"] for s in fired),
                "strongest_signal": fill(top[0].get("sentence", top[0]["label"]), out) if top else ""})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--config", required=True)
    ap.add_argument("--signals", required=True)
    ap.add_argument("--accounts", required=True)
    ap.add_argument("--today", default=date.today().isoformat())
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    cfg = json.load(open(a.config))
    signals = json.load(open(a.signals))["signals"]
    today = date.fromisoformat(a.today)
    rows = list(csv.DictReader(open(a.accounts, newline="", encoding="utf-8-sig")))
    scored = [score_row(r, cfg, signals, today) for r in rows]

    order = {p["name"]: i for i, p in enumerate(cfg.get("plays", []))}
    scored.sort(key=lambda r: (r["score"] == "", order.get(r["play"], 99), -(r["score"] or 0)))

    out = open(a.out, "w", newline="") if a.out else sys.stdout
    cols = list(scored[0].keys()) if scored else []
    w = csv.DictWriter(out, fieldnames=cols)
    w.writeheader()
    w.writerows(scored)

    counts = {}
    for r in scored:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    ranked = [r for r in scored if r["score"] != ""]
    print(f"\n{len(rows)} accounts, score {cfg['score_version']}: "
          + ", ".join(f"{k} {v}" for k, v in counts.items()), file=sys.stderr)
    top_tier = next((t["name"] for t in cfg["tiers"] if "min" in t), None)
    if ranked and top_tier and counts.get(top_tier, 0) > len(ranked) / 4:
        print(f"WARNING: more than a quarter of scored accounts are {top_tier}. Raise the bar.", file=sys.stderr)


if __name__ == "__main__":
    main()
