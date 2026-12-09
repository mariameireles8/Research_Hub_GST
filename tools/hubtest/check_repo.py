#!/usr/bin/env python3
"""Layer 1: automatic repo checks (seconds, no AI). Usage: python3 check_repo.py [path-to-repo-root]
Exit code 1 if any FAIL. Safe to run in a GitHub Action on every PR."""
import re, sys, pathlib, yaml
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
A = root / "approved"
res = []
def add(level, msg): res.append((level, msg))

idx = (A / "index.md").read_text(encoding="utf-8")
fm = yaml.safe_load(idx.split("---")[1])
rows = [l for l in idx.splitlines() if re.match(r"^\| \d{4}-\d\d-\d\d \|", l)]
folders = sorted(p.name for p in A.iterdir() if p.is_dir())
add("INFO", f"hub_content_as_of={fm.get('hub_content_as_of')} | folders={len(folders)} | index rows={len(rows)}")
if len(rows) != len(folders): add("FAIL", f"index has {len(rows)} rows but approved/ has {len(folders)} folders")

REQ = ["status", "reviewed_by", "review_basis", "reviewed_on", "sample", "limits"]
approved = 0; newest = ""
for row in rows:
    c = [x.strip() for x in row.strip().strip("|").split("|")]
    date, folder, files, status = c[0], c[2].rstrip("/"), c[6], c[7]
    d = A / folder
    if not d.is_dir(): add("FAIL", f"{folder}: in index, no folder"); continue
    if not date.startswith(folder[:10]): add("WARN", f"{folder}: index date {date} differs from folder date")
    meta_p = d / "metadata.yaml"
    if not meta_p.exists(): add("FAIL", f"{folder}: no metadata.yaml"); continue
    m = yaml.safe_load(meta_p.read_text(encoding="utf-8")) or {}
    if m.get("status") != status: add("FAIL", f"{folder}: index says {status}, metadata says {m.get('status')}")
    if status == "approved":
        approved += 1
        for k in REQ:
            if not m.get(k): add("FAIL", f"{folder}: approved but metadata lacks '{k}'")
        if m.get("reviewed_on"): newest = max(newest, str(m["reviewed_on"]))
        if not m.get("second_reviewer"): add("INFO", f"{folder}: approved without second reviewer")
    names = [p.name for p in d.iterdir()]
    claims = {"synthesis": "synthesis.md", "transcript": "transcript.vtt", "full text": None, "metadata": "metadata.yaml", "card outcomes": "card-outcomes.md", "plan": "plan-full-text.md", "messages": None}
    for word, fn in claims.items():
        if word in files and fn and fn not in names: add("FAIL", f"{folder}: Files column says '{word}' but {fn} is missing")
    if "synthesis" not in files and "synthesis.md" in names: add("WARN", f"{folder}: synthesis.md exists but Files column omits it")
if fm.get("studies_approved") != approved: add("FAIL", f"front matter studies_approved={fm.get('studies_approved')} but {approved} rows are approved")
if newest and str(fm.get("hub_content_as_of")) < newest: add("FAIL", f"hub_content_as_of {fm.get('hub_content_as_of')} older than newest review {newest}")

# privacy / wording scans over everything the Hub reads
OWNER_OK = {"maria.meireles@flutter.com"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
for p in A.rglob("*"):
    if not p.is_file() or p.suffix not in {".md", ".vtt", ".yaml", ".html", ".txt"}: continue
    t = p.read_text(encoding="utf-8", errors="ignore"); rel = p.relative_to(root)
    ext = [e for e in EMAIL.findall(t) if e.lower() not in OWNER_OK]
    if ext: add("FAIL", f"{rel}: contains an e-mail address: {ext[:2]}")
    elif EMAIL.search(t): add("INFO", f"{rel}: contains the research owner's contact e-mail (original report footer; remove if the Hub is shared outside design)")
    if re.search(r"\bNFL\b", t) and re.search(r"risk trader", t, re.I) and p.suffix in {".md", ".yaml"} and p.name not in {"full-text.md", "executive-summary.md", "change-log.md"}:
        add("WARN", f"{rel}: 'risk trader' and 'NFL' in same file (identifiable combination?)")
    if p.suffix == ".vtt":
        spk = set(re.findall(r"^<v ([^>]+)>", t, re.M)) | set(re.findall(r"^([A-Z][\w ]{1,25}):", t, re.M))
        bad = [s for s in spk if not re.match(r"^(P\d+|Researcher|Designer|Technical contributor|Facilitator|Participant.*)$", s)]
        if bad: add("FAIL", f"{rel}: speaker labels not pseudonymised: {sorted(bad)}")
    if p.name == "glossary.md": continue
    if re.search(r"liquidez", t, re.I) and p.suffix in {".md", ".yaml"}: add("WARN", f"{rel}: uses 'liquidez' (liability = exposição)")

g = A / "glossary.md"
if g.exists():
    gt = g.read_text(encoding="utf-8")
    needed = re.findall(r"\|\s*needed\s*\|", gt)
    add("INFO", f"glossary: {len(needed)} terms still 'needed'")
else: add("WARN", "no glossary.md")

order = {"FAIL": 0, "WARN": 1, "INFO": 2}
for lv, msg in sorted(res, key=lambda x: order[x[0]]): print(f"{lv:5} {msg}")
f = sum(1 for lv, _ in res if lv == "FAIL"); w = sum(1 for lv, _ in res if lv == "WARN")
print(f"\n{f} FAIL, {w} WARN"); sys.exit(1 if f else 0)
