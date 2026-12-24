#!/usr/bin/env python3
"""Pack the skill for each AI app into dist/. Needs only Python 3.

    dist/join-family-tree.zip   Claude and ChatGPT: the skill's folder in a zip
    dist/SKILL.md               Gemini and Muse: the file on its own
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "join-family-tree"
SKILL = (ROOT / "skill" / NAME / "SKILL.md").read_bytes()
OUT = ROOT / "dist"
OUT.mkdir(exist_ok=True)

with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    # A fixed date, so the same skill always gives the same zip
    z.writestr(zipfile.ZipInfo(f"{NAME}/SKILL.md", (2026, 1, 1, 0, 0, 0)), SKILL)
(OUT / "SKILL.md").write_bytes(SKILL)
print(f"dist/{NAME}.zip and dist/SKILL.md, {len(SKILL):,} bytes of skill")
