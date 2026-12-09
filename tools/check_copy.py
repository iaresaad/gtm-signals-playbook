#!/usr/bin/env python3
"""Check email drafts against hard rules before anything is sent.

Usage:
  python3 tools/check_copy.py --rules templates/copy-rules.json --drafts drafts.csv
  python3 tools/check_copy.py --rules templates/copy-rules.json --drafts drafts.json

Drafts: a CSV with columns `id`, `subject`, `body` (paragraphs separated by blank lines), or a JSON list of
objects with `id`, `subject` and either `body` or `paragraphs` (the AI draft format in templates/email-prompt.md).
The greeting and signature should not be in the body: the rules count the paragraphs you write.

Prints one line per problem and exits 1 if any draft has problems, so it can gate a pipeline.
Standard library only (Python 3.9+).
"""

import argparse
import csv
import json
import re
import sys


def words(text):
    return re.findall(r"[A-Za-z0-9'’-]+", text)


def has_phrase(text, phrase):
    return re.search(r"(?<![A-Za-z])" + re.escape(phrase.lower()) + r"(?![A-Za-z])", text.lower()) is not None


DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2}|\d{1,2} (January|February|March|April|May|June|July|August|September|October|"
                  r"November|December)|(January|February|March|April|May|June|July|August|September|October|"
                  r"November|December)( \d{1,2})?|(this|last) (week|month|quarter)|since \w+)\b", re.I)
URL = re.compile(r"https?://\S+")


def check(draft, rules):
    """List of problems; an empty list means the draft passes. A draft the writer declined (no_draft_reason with
    no paragraphs) is not checked."""
    problems = []
    subject = (draft.get("subject") or "").strip()
    paras = draft.get("paragraphs")
    if isinstance(paras, str):
        paras = None
        draft = dict(draft, body=draft["paragraphs"])
    paras = paras or [p.strip() for p in re.split(r"\n\s*\n", draft.get("body") or "") if p.strip()]
    body = "\n\n".join(paras)

    if not paras:
        return [] if draft.get("no_draft_reason") else ["empty body"]
    n = len(words(body))
    if n > rules.get("max_words", 10**6):
        problems.append(f"{n} words, limit {rules['max_words']}")
    if rules.get("paragraphs") and len(paras) != rules["paragraphs"]:
        problems.append(f"{len(paras)} paragraphs, expected {rules['paragraphs']}")

    first = [re.sub(r"['’](re|m|ve|s|ll|d)$", "", w) for w in " ".join(words(body)[:4]).lower().split()]
    for w in rules.get("banned_first_words", []):
        if w.lower() in first:
            problems.append(f"'{w}' in the first four words")

    for group, phrases in rules.get("banned_phrases", {}).items():
        for ph in phrases:
            if has_phrase(body, ph) or has_phrase(subject, ph):
                problems.append(f"banned ({group}): '{ph}'")

    for ph in rules.get("banned_in_first_paragraph", []):
        if has_phrase(paras[0], ph):
            problems.append(f"interpretation word in the fact paragraph: '{ph}'")

    plain = URL.sub("", body)
    if rules.get("first_paragraph_needs_date") and not DATE.search(paras[0]):
        problems.append("fact paragraph has no date")

    q = plain.count("?") + plain.count("？")
    if q != rules.get("questions", 1):
        problems.append(f"{q} question marks, expected {rules.get('questions', 1)}")
    if rules.get("question_only_in_last_paragraph") and any("?" in URL.sub("", p) for p in paras[:-1]):
        problems.append("question outside the last paragraph")

    for label, pat in rules.get("banned_patterns", {}).items():
        if re.search(pat, body, re.I):
            problems.append(f"banned pattern ({label})")

    for pat in rules.get("leftover_patterns", []):
        if re.search(pat, body) or re.search(pat, subject):
            problems.append(f"leftover placeholder matching {pat}")

    s = rules.get("subject", {})
    if not subject:
        problems.append("no subject")
    else:
        if len(subject) > s.get("max_chars", 10**6):
            problems.append(f"subject {len(subject)} chars, limit {s['max_chars']}")
        for ch in s.get("banned_chars", []):
            if ch in subject:
                problems.append(f"subject contains '{ch}'")
        for ph in s.get("banned_phrases", []):
            if has_phrase(subject, ph):
                problems.append(f"subject contains '{ph}'")
        if s.get("sentence_case"):
            rest = subject.split()[1:]
            caps = [w for w in rest if w[:1].isupper() and not w.isupper()]
            if len(rest) >= 2 and len(caps) > len(rest) / 2:
                problems.append("subject looks Title Case, use sentence case")
    return problems


def load(path):
    if path.endswith(".json"):
        data = json.load(open(path))
        return data if isinstance(data, list) else [data]
    return list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rules", required=True)
    ap.add_argument("--drafts", required=True)
    a = ap.parse_args()
    rules = json.load(open(a.rules))
    bad = skipped = 0
    drafts = load(a.drafts)
    for i, d in enumerate(drafts):
        if not (d.get("paragraphs") or d.get("body")) and d.get("no_draft_reason"):
            print(f"{d.get('id', i + 1)}: no draft ({d['no_draft_reason']})")
            skipped += 1
            continue
        problems = check(d, rules)
        if problems:
            bad += 1
            for p in problems:
                print(f"{d.get('id', i + 1)}: {p}")
    print(f"\n{len(drafts) - bad - skipped} of {len(drafts) - skipped} drafts pass"
          + (f" ({skipped} with no draft)" if skipped else ""), file=sys.stderr)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
