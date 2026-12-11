"""Read-only measurement of approved/ (stdlib only). Usage: python3 -I measure_hub.py <repo_root>"""
import sys, re, json
from pathlib import Path
from collections import Counter

root = Path(sys.argv[1]); A = root / "approved"
EMPTY_MARKERS = re.compile(r"(unknown|to confirm|pending|tbd|needed|not stated)", re.I)

def strip_comment(v):
    out, q = [], None
    for i, ch in enumerate(v):
        if q:
            if ch == q: q = None
        elif ch in "\"'": q = ch
        elif ch == "#" and (i == 0 or v[i-1] == " "): break
        out.append(ch)
    return "".join(out).strip()

def parse(text):
    """Tiny YAML subset: top-level keys; scalar, inline list, block list/map kept as raw lines."""
    d, comments, key = {}, {}, None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"): continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m and not line.startswith(" "):
            key = m.group(1); raw = m.group(2)
            comments[key] = "#" in raw
            d[key] = {"inline": strip_comment(raw), "block": []}
        elif key is not None:
            d[key]["block"].append(line)
    return d, comments

def is_empty(e):
    v = e["inline"].strip("\"' ")
    return (v in ("", "[]", "{}") and not e["block"])

def block_get(e, sub):
    for l in e["block"]:
        m = re.match(r"^\s+%s:\s*(.*)$" % sub, l)
        if m: return strip_comment(m.group(1)).strip("\"' ")
    return None

items = sorted(p for p in A.iterdir() if p.is_dir())
print(f"## Measured on {root}")
print(f"items (folders in approved/): {len(items)}")
idx = (A/"index.md").read_text(encoding="utf-8")
rows = [l for l in idx.splitlines() if re.match(r"^\| \d{4}-\d\d-\d\d \|", l)]
print(f"index.md table rows: {len(rows)}")
fm = dict(re.findall(r"^(\w+):\s*(.+)$", idx.split('---')[1], re.M))
print(f"index.md front matter: {fm}")

metas, keysets = {}, {}
for p in items:
    mp = p/"metadata.yaml"
    if not mp.exists(): print("NO metadata:", p.name); continue
    metas[p.name], _ = parse(mp.read_text(encoding="utf-8"))

print("\n### status values (metadata.yaml)")
st = Counter(m["status"]["inline"] if "status" in m else "(missing)" for m in metas.values())
print(dict(st))
print("items in approved/ whose status is not approved:", [n for n, m in metas.items() if m.get("status", {}).get("inline") != "approved"])

print("\n### key presence across items (n items =", len(metas), ")")
allkeys = Counter(k for m in metas.values() for k in m)
for k, c in sorted(allkeys.items(), key=lambda x: (-x[1], x[0])):
    emp = sum(1 for m in metas.values() if k in m and is_empty(m[k]))
    print(f"  {k:20} present {c:2}/{len(metas)}  empty {emp:2}")

print("\n### fields empty or with placeholder text, per item")
for n, m in metas.items():
    bad = []
    for k, e in m.items():
        if is_empty(e): bad.append(f"{k}=empty")
        elif EMPTY_MARKERS.search(e["inline"]) and k not in ("synthesis","interview_guide","evidence_type"): bad.append(f"{k}='{e['inline'][:25]}'")
    nn = block_get(m["sample"], "n") if "sample" in m else None
    br = block_get(m["sample"], "brands") if "sample" in m else None
    print(f"  {n}: sample.n={nn} sample.brands={br} | " + (", ".join(bad) if bad else "none"))

print("\n### placeholder markers in inline comments / values")
for k in ("evidence_type","synthesis","interview_guide"):
    print(f"  {k}:", dict(Counter(m[k]['inline'] for m in metas.values() if k in m)))
print("  evidence_type with 'researcher to confirm' comment:",
      sum(1 for n in metas if "researcher to confirm" in (A/n/'metadata.yaml').read_text()))

print("\n### review fields on approved items")
for k in ("reviewed_by","review_basis","reviewed_on","second_reviewer","limits"):
    ap = [n for n, m in metas.items() if m.get("status",{}).get("inline")=="approved"]
    have = [n for n in ap if k in metas[n] and not is_empty(metas[n][k])]
    print(f"  {k}: {len(have)}/{len(ap)} approved items have it filled")
sr = Counter(metas[n].get("second_reviewer",{}).get("inline","(missing)")[:40] for n in metas if metas[n].get("status",{}).get("inline")=="approved")
print("  second_reviewer values:", dict(sr))
print("  approved items with a 'limits' list of >=1:", sum(1 for n,m in metas.items() if m.get("status",{}).get("inline")=="approved" and m.get("limits") and m["limits"]["block"]))

print("\n### tags")
tagc, empty_tags = Counter(), []
for n, m in metas.items():
    t = m.get("tags", {"inline": ""})["inline"]
    lst = [x.strip().strip("\"'") for x in t.strip("[]").split(",") if x.strip()]
    if not lst: empty_tags.append(n)
    tagc.update(lst)
print(f"  items with empty tags: {len(empty_tags)} -> {empty_tags}")
print(f"  distinct tags: {len(tagc)}; used once: {sum(1 for c in tagc.values() if c==1)}")
print("  most used:", tagc.most_common(10))
low = Counter(t.lower() for t in tagc); print("  case-variant duplicates:", [t for t,c in low.items() if c>1])
print("  tag variants that look alike:", sorted(t for t in tagc if t.lower() in ("task-analysis","blueprints","price-history","pricehistory")))
# index tags vs metadata tags
mism = 0
for row in rows:
    c = [x.strip() for x in row.strip().strip('|').split('|')]
    folder, itags = c[2].rstrip('/'), [x.strip() for x in c[8].split(',')]
    mt = metas.get(folder, {}).get("tags", {"inline": ""})["inline"]
    mlst = [x.strip().strip("\"'") for x in mt.strip("[]").split(",") if x.strip()]
    if set(map(str.lower, itags)) != set(map(str.lower, mlst)): mism += 1; print(f"  tags differ index vs metadata: {folder}: index={itags} meta={mlst}")
print("  rows where index tags != metadata tags:", mism)

print("\n### files per item and size per file (bytes)")
tot = 0; per_item = {}; ftypes = Counter(); sizes = []
for p in items:
    fs = sorted(f for f in p.iterdir() if f.is_file())
    per_item[p.name] = fs
    print(f"  {p.name}: {len(fs)} files, {sum(f.stat().st_size for f in fs)} B")
    for f in fs:
        s = f.stat().st_size; tot += s; ftypes[f.name if f.name in ('metadata.yaml','synthesis.md','full-text.md','transcript.vtt') else 'other:'+f.name] += 1; sizes.append((s, f))
        print(f"      {f.name:34} {s:8}")
print("  file-name use:", dict(ftypes))
top = [x for x in root.glob("approved/*") if x.is_file()]
for f in top: print(f"  approved/{f.name}: {f.stat().st_size} B"); tot += f.stat().st_size
print(f"TOTAL approved/ (all files incl. index, glossary, to-verify): {tot} B = {tot/1024:.1f} KiB = {tot/1048576:.2f} MiB")
print(f"rough token estimate at 4 bytes/token (estimate, not measured): {tot//4}")
print("largest 5:", [(f.relative_to(root).as_posix(), s) for s, f in sorted(sizes, reverse=True)[:5]])
print("files per item: min", min(len(v) for v in per_item.values()), "max", max(len(v) for v in per_item.values()), "mean %.1f" % (sum(len(v) for v in per_item.values())/len(per_item)))
print("items with synthesis.md:", sum(1 for v in per_item.values() if any(f.name=='synthesis.md' for f in v)),
      "| with full-text.md:", sum(1 for v in per_item.values() if any(f.name=='full-text.md' for f in v)),
      "| with both:", sum(1 for v in per_item.values() if {'synthesis.md','full-text.md'} <= {f.name for f in v}),
      "| with neither:", sum(1 for v in per_item.values() if not ({'synthesis.md','full-text.md'} & {f.name for f in v})),
      "| with transcript.vtt:", sum(1 for v in per_item.values() if any(f.name=='transcript.vtt' for f in v)))
other = {}
for d in ("inbox","sources","tools",".github"):
    other[d] = sum(f.stat().st_size for f in (root/d).rglob("*") if f.is_file())
print("outside approved/ (bytes):", other, "README:", (root/'README.md').stat().st_size)

print("\n### duplication: reports (full-text vs executive-summary vs sources html)")
rr = A/"2026-11-30_research-report-2026"
for f in sorted(rr.iterdir()): print("  ", f.name, f.stat().st_size)
print("  sources/html bytes:", {f.name: f.stat().st_size for f in (root/'sources/html').iterdir()})
# repeated-sentence overlap between report full-text and other full-texts
def sents(t): return {re.sub(r"\s+"," ",s).strip().lower() for s in re.split(r"(?<=[.!?])\s+|\n", t) if len(s.strip())>60}
rep = sents((rr/"full-text.md").read_text(encoding="utf-8"))
for p in items:
    if p.name == rr.name: continue
    for f in p.glob("*.md"):
        s = sents(f.read_text(encoding="utf-8"))
        if s:
            ov = len(s & rep)
            if ov: print(f"  overlap of long sentences with report full-text: {p.name}/{f.name}: {ov}/{len(s)}")

print("\n### folder date vs metadata date")
for n, m in metas.items():
    d = m.get("date",{}).get("inline","")
    if d != n[:10]: print(f"  {n}: metadata date={d}")

print("\n### synthesis/quote guardrail fields")
for n, m in metas.items():
    t = (A/n/'metadata.yaml').read_text()
    print(f"  {n}: tool_context={'tool_context' in m} participants={'participants' in m} related_studies={'related_studies' in m} source_files={'source_files' in m} quote_check_mentioned={bool(re.search(r'quote', t, re.I))}")

print("\n### privacy-ish scans (counts only, no values)")
em = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
for p in sorted(A.rglob("*")):
    if p.is_file():
        t = p.read_text(encoding="utf-8", errors="ignore")
        n = len(em.findall(t))
        if n: print(f"  e-mail-like strings: {p.relative_to(root)}: {n}")
glos = (A/"glossary.md").read_text()
print("glossary statuses:", dict(Counter(re.findall(r"\|\s*(validated|from_source|general_unvalidated|needed)\s*\|", glos))))
print("glossary rows:", len([l for l in glos.splitlines() if l.startswith('| ') and not l.startswith('| Term') and not l.startswith('|---')]))
print("\n### README claims counted")
rd = (root/"README.md").read_text()
print("README decision-log rows:", len(re.findall(r"^\| 2026-12-\d\d \|", rd.split('## Corrections')[0], re.M)), "| corrections rows:", len(re.findall(r"^\| 2026-12-\d\d \|", rd.split('## Corrections')[1].split('## Uploading')[0], re.M)))
