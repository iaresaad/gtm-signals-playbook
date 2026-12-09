#!/usr/bin/env python3
"""Score accounts: exclusions -> floor -> derived fields -> filters -> play -> signals -> caps -> tier.

Everything company-specific lives in two JSON files (templates/scoring.json and templates/signals.json), so
changing a weight or a threshold is a config edit. The config format is documented in templates/README.md.

Usage:
  python3 tools/score.py --config templates/scoring.json --signals templates/signals.json \
      --accounts accounts.csv [--today 2026-12-09] [--out scored.csv]

Input: a CSV with one row per account. Empty cells are missing, never 0. Dates are YYYY-MM-DD.
True values: yes, true, 1, y, x (any case).

Rules:
- Exclusions always win (tier "Excluded").
- Floor checks run in order and stop at the first failure (tier "Below floor"). A missing value fails its check
  with the reason "missing data: <field>". floor_overrides (optional) keep an account a person marked
  "work first"; the failed check is recorded as "overridden: <reason>".
- Bands are min inclusive, max exclusive, applied to the unrounded value.
- A signal with a date_field expires after window_days. Signals with copy_safe false never become the
  opening line; they still score and show in caller_context.
- flags (optional) mark context such as "being acquired" without changing the score.
- elevation (optional) reads a static_tier column (e.g. 1, 2, 3 from your account tiering) and raises it when the
  score clears a bar. Signals only ever move an account up. elevation_reason lists the copy-safe signals behind it.

Output: the input columns plus excluded_reason, floor_fail, derived and filter fields, play, score, tier, flags,
signals_fired, opening_line (strongest copy-safe dated signal), caller_context (every fired signal) and
score_version. Sorted by play, then tier, then score. Warnings (missing columns, unparseable dates) and a tier
distribution go to stderr.

Standard library only (Python 3.9+).
"""

import argparse
import csv
import json
import sys
from datetime import date

OPS = {"truthy", "falsy", "present", ">=", ">", "<=", "<", "==", "!=", "in", "not_in"}
NUMERIC_OPS = {">=", ">", "<=", "<"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
WARN = {}


def warn(key, msg):
    WARN.setdefault(key, [msg, 0])[1] += 1


def num(v):
    """A finite number, or None. Empty strings and text are missing, never 0."""
    if v is None:
        return None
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
    """cond = {"field", "op", "value"}."""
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
    x = num(value)
    if x is None:
        return ""
    for lo, hi, label in bands:
        if x >= lo and (hi is None or x < hi):
            return label
    return ""


def parse_date(v, field):
    s = str(v or "").strip()[:10]
    if not s:
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        warn(("date", field), f"unparseable date in '{field}' (use YYYY-MM-DD), e.g. '{v}'")
        return None


def say(v):
    """How a value reads in a sentence: ISO dates as '16 October 2026', whole numbers without '.0'."""
    s = str(v).strip()
    if len(s) == 10 and s[4] == "-" and s[7] == "-":
        try:
            d = date.fromisoformat(s)
            return f"{d.day} {MONTHS[d.month - 1]} {d.year}"
        except ValueError:
            return s
    n = num(s)
    if n is not None and n == int(n) and "." in s:
        return str(int(n))
    return s


def fill(template, row):
    out = template
    for k, v in row.items():
        if k is not None:
            out = out.replace("{" + k + "}", say(v))
    return out


def conditions(cfg, signals, live_only=True):
    conds = (cfg.get("exclusions", []) + cfg.get("floor", []) + cfg.get("floor_overrides", []) + cfg.get("flags", [])
             + [c for p in cfg.get("plays", []) for c in p.get("when", [])])
    for s in signals:
        if live_only and s.get("status", "live") != "live":
            continue
        conds += s.get("when", []) + s.get("requires", [])
    return conds


def validate(cfg, signals, header):
    errors = []
    for s in signals:
        if not s.get("when"):
            errors.append(f"signal '{s.get('id')}' has no 'when' conditions")
    for c in conditions(cfg, signals, live_only=False):
        if c.get("op", "truthy") not in OPS:
            errors.append(f"unknown op '{c.get('op')}' on field '{c.get('field')}' (use one of {sorted(OPS)})")
    computed = set(cfg.get("derived", {})) | set(cfg.get("filters", {}))
    need = {c["field"] for c in conditions(cfg, signals)}
    need |= {f for pair in cfg.get("derived", {}).values() for f in pair}
    need |= {f["field"] for f in cfg.get("filters", {}).values()}
    need |= {s["date_field"] for s in signals if s.get("status", "live") == "live" and s.get("date_field")}
    if cfg.get("elevation"):
        need.add("static_tier")
    missing = sorted(need - computed - set(header))
    if missing:
        errors.append("columns the config reads but the CSV doesn't have: " + ", ".join(missing))
    return errors


def score_row(row, cfg, signals, today):
    out = {k: v for k, v in row.items() if k is not None}
    if cfg.get("elevation"):
        out.update({"effective_tier": "", "elevation_reason": ""})
    out.update({"excluded_reason": "", "floor_fail": "", "play": "", "score": "", "tier": "", "flags": "",
                "signals_fired": "", "opening_line": "", "caller_context": "", "score_version": cfg["score_version"]})

    for rule in cfg.get("exclusions", []):
        if check(row, rule):
            out["excluded_reason"], out["tier"] = rule.get("label", rule["field"]), "Excluded"
            return out

    override = any(check(row, c) for c in cfg.get("floor_overrides", []))
    for rule in cfg.get("floor", []):  # in order: cheapest check first, stop at the first failure
        if check(row, rule):
            continue
        reason = rule.get("label", rule["field"])
        if rule.get("op") in NUMERIC_OPS and num(row.get(rule["field"])) is None:
            reason = "missing data: " + rule["field"]
        if override:
            out["floor_fail"] = "overridden: " + reason
            break
        out["floor_fail"], out["tier"] = reason, "Below floor"
        return out

    for name, (a, b) in cfg.get("derived", {}).items():
        x, y = num(row.get(a)), num(row.get(b))
        out[name] = x / y if x is not None and y else ""

    for name, f in cfg.get("filters", {}).items():
        out[name] = band(out.get(f["field"]), f["bands"])

    for play in cfg.get("plays", []):
        if all(check(out, c) for c in play.get("when", [])):
            out["play"] = play["name"]
            break
    if not out["play"]:
        out["play"] = row.get("play_hint") or "unassigned"

    out["flags"] = "; ".join(f.get("label", f["field"]) for f in cfg.get("flags", []) if check(out, f))

    fired, groups = [], {}
    for s in signals:
        if s.get("status", "live") != "live":
            continue
        if not all(check(out, c) for c in s.get("requires", []) + s["when"]):
            continue
        when = None
        if s.get("date_field"):
            when = parse_date(out.get(s["date_field"]), s["date_field"])
            age = (today - when).days if when else None
            if age is None or age < 0 or (s.get("window_days") and age > s["window_days"]):
                continue
        fired.append((s, when))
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

    ids = {s["id"] for s, _ in fired}
    tier = ""
    for t in cfg["tiers"]:
        if ("signal" in t and t["signal"] in ids) or ("min" in t and score >= t["min"]):
            tier = t["name"]
            break

    if cfg.get("elevation"):
        base = num(row.get("static_tier"))
        eff = base
        for rule in cfg["elevation"]:  # {"from": 2, "min_score": 40, "to": 1}
            if base == rule["from"] and score >= rule["min_score"]:
                eff = min(eff, rule["to"])
        out["effective_tier"] = int(eff) if eff is not None else ""
        if eff is not None and eff < base:
            out["elevation_reason"] = " + ".join(s["label"] for s, _ in fired if s.get("copy_safe", True))

    ranked = sorted(fired, key=lambda sw: (-sw[0]["points"], -(sw[1].toordinal() if sw[1] else 0)))
    opener = next((s for s, w in ranked if s.get("copy_safe", True) and w), None)
    for name in cfg.get("derived", {}):
        if out.get(name) != "":
            out[name] = round(out[name], 1)
    out.update({
        "score": score, "tier": tier, "signals_fired": "; ".join(s["id"] for s, _ in fired),
        "opening_line": fill(opener.get("sentence", opener["label"]), out) if opener else "",
        "caller_context": " | ".join(fill(s.get("sentence", s["label"]), out) for s, _ in ranked),
    })
    return out


def read_csv(path):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            with open(path, newline="", encoding=enc) as f:
                r = csv.DictReader(f)
                rows = [x for x in r if any((v or "").strip() for k, v in x.items() if k is not None)]
                return r.fieldnames or [], rows
        except UnicodeDecodeError:
            continue
    sys.exit(f"could not read {path}: save it as UTF-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--config", required=True)
    ap.add_argument("--signals", required=True)
    ap.add_argument("--accounts", required=True)
    ap.add_argument("--today", default=date.today().isoformat(), help="YYYY-MM-DD")
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    try:
        today = date.fromisoformat(a.today)
    except ValueError:
        sys.exit(f"--today must be YYYY-MM-DD, got '{a.today}'")
    cfg = json.load(open(a.config))
    signals = json.load(open(a.signals))["signals"]
    header, rows = read_csv(a.accounts)
    errors = validate(cfg, signals, header)
    if errors:
        sys.exit("config problems:\n- " + "\n- ".join(errors))

    scored = [score_row(r, cfg, signals, today) for r in rows]
    play_order = {p["name"]: i for i, p in enumerate(cfg.get("plays", []))}
    tier_order = {t["name"]: i for i, t in enumerate(cfg["tiers"])}
    scored.sort(key=lambda r: (r["score"] == "", play_order.get(r["play"], 99), tier_order.get(r["tier"], 99),
                               -(r["score"] or 0)))

    out = open(a.out, "w", newline="") if a.out else sys.stdout
    if scored:
        w = csv.DictWriter(out, fieldnames=list(scored[0].keys()))
        w.writeheader()
        w.writerows(scored)

    for msg, n in WARN.values():
        print(f"warning ({n}x): {msg}", file=sys.stderr)
    counts = {}
    for r in scored:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    ranked = [r for r in scored if r["score"] != ""]
    print(f"{len(rows)} accounts, score {cfg['score_version']}: " + ", ".join(f"{k} {v}" for k, v in counts.items()),
          file=sys.stderr)
    top = next((t["name"] for t in cfg["tiers"] if "min" in t), None)
    if len(ranked) >= 20 and top and counts.get(top, 0) > len(ranked) / 4:
        print(f"warning: more than a quarter of scored accounts are {top}. Raise the bar.", file=sys.stderr)


if __name__ == "__main__":
    main()
