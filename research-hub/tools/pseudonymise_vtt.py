#!/usr/bin/env python3
"""Replace names in a .vtt transcript with participant ids.

Usage:
  python3 tools/pseudonymise_vtt.py input.vtt output.vtt mapping.json

mapping.json example:
  {"Maria Meireles": "Moderator", "Jane Doe": "P03", "Jane": "P03"}

Longest names are replaced first. The original file must stay OUTSIDE approved/.
Review the output: names written in other ways (nicknames, misspellings from
auto-transcription) are not caught.
"""
import json, re, sys

src, dst, mapping_path = sys.argv[1:4]
mapping = json.load(open(mapping_path, encoding="utf-8"))
text = open(src, encoding="utf-8").read()
for name in sorted(mapping, key=len, reverse=True):
    text = re.sub(re.escape(name), mapping[name], text)
open(dst, "w", encoding="utf-8").write(text)
left = [n for n in mapping if re.search(re.escape(n), text)]
print("done. names still present:", left or "none")
