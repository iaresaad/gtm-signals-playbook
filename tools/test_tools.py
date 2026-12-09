#!/usr/bin/env python3
"""Regression checks for score.py and check_copy.py, using the examples. Run after any change to a tool or config:

  python3 tools/test_tools.py
"""

import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_copy  # noqa: E402
import score  # noqa: E402

failures = []


def expect(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


def scored(example):
    d = ROOT / "examples" / example
    cfg = json.load(open(d / "scoring.json"))
    sig = json.load(open(d / "signals.json"))["signals"]
    rows = list(csv.DictReader(open(d / "accounts.csv")))
    today = score.date(2026, 12, 9)
    return {r["company"]: score.score_row(r, cfg, sig, today) for r in rows}


# Example 1: hand-checked results (see examples/sales-enablement-saas/README.md)
s = scored("sales-enablement-saas")
expect("Northwind score", s["Northwind Payroll"]["score"], 48)        # role 25 + launch 15 + ratio 8
expect("Northwind tier", s["Northwind Payroll"]["tier"], "Warm")
expect("Lumen score", s["Lumen Analytics"]["score"], 100)             # hiring capped 35, ratio+hiring capped 40, web capped 25
expect("Harbor expired role", "enablement_role_open" in s["Harbor Cloud"]["signals_fired"], False)
expect("Harbor score", s["Harbor Cloud"]["score"], 35)                # role posted 191 days ago: expired
expect("Brightpath tier", s["Brightpath HR"]["tier"], "Priority")
expect("Quartz excluded", s["Quartz CRM"]["excluded_reason"], "customer")
expect("Meridian floor", s["Meridian Data"]["floor_fail"], "no enablement person")
expect("Pinecrest floor", s["Pinecrest Commerce"]["floor_fail"], "under 20 sellers")
expect("Copperline: bands use the unrounded share (6.25% is flat)", s["Copperline Security"]["score"], 33)
expect("Sable: internal-only signal gives no opening line", s["Sable Devices"]["opening_line"], "")
expect("Brightpath: human review never becomes the opener", "review" in s["Brightpath HR"]["opening_line"], False)
expect("Harbor flagged as acquisition target", s["Harbor Cloud"]["flags"], "being acquired: likely buying freeze")
expect("dates read as words", s["Northwind Payroll"]["opening_line"],
       "Northwind Payroll posted a Sales Enablement Director role on 16 October 2026")

# A person's "work first" call overrides the floor but never an exclusion
cfg = json.load(open(ROOT / "examples/sales-enablement-saas/scoring.json"))
sig = json.load(open(ROOT / "examples/sales-enablement-saas/signals.json"))["signals"]
base = {"company": "T", "industry_approved": "yes", "enabler_count": "0", "seller_count": "50", "headcount": "300", "review": "work_first", "review_date": "2026-11-02"}
r = score.score_row(base, cfg, sig, score.date(2026, 12, 9))
expect("override keeps account", (r["tier"], r["floor_fail"]), ("Priority", "overridden: no enablement person"))
r = score.score_row(dict(base, is_customer="yes"), cfg, sig, score.date(2026, 12, 9))
expect("exclusion beats override", r["tier"], "Excluded")

# Example 2
s = scored("security-compliance-saas")
expect("Tidewater score", s["Tidewater Health Cloud"]["score"], 70)
expect("Tidewater tier", s["Tidewater Health Cloud"]["tier"], "Hot")
expect("Juniper floor", s["Juniper Labs"]["floor_fail"], "under 50 employees")

# Missing data is named, and missing columns stop the run
r = score.score_row({"company": "M", "industry_approved": "yes", "enabler_count": "", "seller_count": "50", "headcount": "300"},
                    cfg, sig, score.date(2026, 12, 9))
expect("missing value reason", r["floor_fail"], "missing data: enabler_count")
errs = score.validate(cfg, sig, ["company", "industry_approved"])
expect("missing columns reported", any("doesn't have" in e for e in errs), True)
expect("unknown op reported", any("unknown op" in e for e in score.validate(cfg, [{"id": "x", "when": [{"field": "a", "op": "exists"}]}], [])), True)

# Static tier elevation: signals only move an account up
ecfg = dict(cfg, elevation=[{"from": 2, "min_score": 40, "to": 1}, {"from": 3, "min_score": 40, "to": 2}])
base_row = {"company": "E", "industry_approved": "yes", "enabler_count": "2", "seller_count": "80", "headcount": "400",
            "enablement_role_date": "2026-11-20", "enablement_role_title": "Sales Enablement Manager",
            "launches_last_6m": "3", "launch_pace": "increasing", "latest_launch_date": "2026-11-02", "is_software": "yes", "counts_checked": "2026-12-01", "open_sales_roles": "12"}
up = score.score_row(dict(base_row, static_tier="3"), ecfg, sig, score.date(2026, 12, 9))
expect("tier 3 with 40+ is elevated to 2", (up["effective_tier"], bool(up["elevation_reason"])), (2, True))
low = score.score_row(dict(base_row, static_tier="1", enablement_role_date=""), ecfg, sig, score.date(2026, 12, 9))
expect("tier 1 never moves down", low["effective_tier"], 1)

# Missing values never pass numeric tests
expect("empty is not >= 0", score.check({"x": ""}, {"field": "x", "op": ">=", "value": 0}), False)
expect("text is not a number", score.num("n/a"), None)

# Copy checker: the "open role" phrasings and other bypasses found in review
rules0 = json.load(open(ROOT / "templates/copy-rules.json"))
def probs(first, subject="Onboarding at Acme"):
    return check_copy.check({"subject": subject, "paragraphs": [first, "Pain.", "Proof.", "Ask?"]}, rules0)
for text in ["Acme has 45 open sales roles as of 2 November.", "The roles are open since October.", "The position remains open since 2 November."]:
    expect(f"catches: {text}", any("role called open" in x for x in probs(text)), True)
expect("contraction in first words", any("first four words" in x for x in probs("We're writing since 2 November.")), True)
expect("two-word title case subject", any("Title Case" in x for x in probs("Acme launched X on 2 November.", "Ramp At Northwind")), True)
expect("ordinary 'leading' is fine", probs("Acme launched X on 2 November, leading two product lines."), [])
expect("no date in fact paragraph", any("no date" in x for x in probs("Acme launched a product.")), True)

# Copy checker
drafts = json.load(open(ROOT / "examples/sales-enablement-saas/drafts-example.json"))
rules = json.load(open(ROOT / "templates/copy-rules.json"))
expect("good draft passes", check_copy.check(drafts[0], rules), [])
expect("bad draft fails", len(check_copy.check(drafts[1], rules)) > 5, True)

# The CLI runs end to end on the template (header-only CSV)
r = subprocess.run([sys.executable, str(ROOT / "tools/score.py"), "--config", str(ROOT / "templates/scoring.json"),
                    "--signals", str(ROOT / "templates/signals.json"), "--accounts", str(ROOT / "templates/accounts-template.csv")],
                   capture_output=True, text=True)
expect("template CLI exit code", r.returncode, 0)

if failures:
    print("\n".join(failures))
    sys.exit(1)
print("all checks pass")
