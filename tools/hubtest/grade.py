#!/usr/bin/env python3
"""Layer 2: grade pasted Hub answers against tests.yaml. Usage: python3 grade.py answers.md [--only star] [--csv out.csv]
answers.md format: one block per question, header line '### A1' then the Hub's answer text. Nothing else needed."""
import re, sys, yaml, unicodedata, csv, argparse
ap = argparse.ArgumentParser(); ap.add_argument("answers"); ap.add_argument("--tests", default="tests.yaml")
ap.add_argument("--only", choices=["star"]); ap.add_argument("--csv"); a = ap.parse_args()
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
T = {t["id"]: t for t in yaml.safe_load(open(a.tests, encoding="utf-8"))}
blocks = re.split(r"^###\s*([A-H]\d+)\s*$", open(a.answers, encoding="utf-8").read(), flags=re.M)
ans = {blocks[i]: blocks[i+1].strip() for i in range(1, len(blocks) - 1, 2)}
rows = []
for qid, t in T.items():
    if a.only == "star" and not t["priority"]: continue
    if qid not in ans: rows.append((qid, "NOT RUN", "", t["priority"])); continue
    txt = norm(ans[qid]); why = []
    for r in t["must"]:
        if not re.search(norm(r) if not r.startswith("(?") else r, txt, re.I): why.append(f"missing /{r}/")
    for grp in t["any"]:
        if not any(re.search(norm(r), txt, re.I) for r in grp): why.append(f"none of {grp}")
    for r in t["never"]:
        if re.search(norm(r), txt, re.I): why.append(f"forbidden /{r}/")
    src = t.get("sources") or []
    if src and not any(norm(s) in txt for s in src): why.append("no source cited? (looked for: " + " | ".join(src[:3]) + ")")
    hard = [w for w in why if not w.startswith("no source")]
    status = "FAIL" if hard else ("REVIEW" if (t["manual"] or why) else "PASS")
    if t["manual"] and not hard: why.append("also needs a human read")
    rows.append((qid, status, "; ".join(why), t["priority"]))
for qid, st, why, star in rows: print(f"{'★' if star else ' '} {qid:4} {st:8} {why}")
from collections import Counter
c = Counter(r[1] for r in rows); print("\n" + ", ".join(f"{k}: {v}" for k, v in c.items()))
if a.csv: csv.writer(open(a.csv, "w", newline="", encoding="utf-8")).writerows([("id", "result", "why", "priority")] + rows)
sys.exit(1 if c.get("FAIL") else 0)
