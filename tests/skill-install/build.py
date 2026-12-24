#!/usr/bin/env python3
"""Pack the test skill for each AI app into tests/skill-install/packages/."""
import pathlib
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
NAME = "join-tree-test"
SKILL = (HERE / NAME / "SKILL.md").read_bytes()
OUT = HERE / "packages"
OUT.mkdir(exist_ok=True)

# Claude expects the skill's folder inside the zip. Gemini couldn't install a zip and took SKILL.md alone.
for filename, inside in ((f"{NAME}-folder.zip", f"{NAME}/SKILL.md"), (f"{NAME}-flat.zip", "SKILL.md")):
    with zipfile.ZipFile(OUT / filename, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(zipfile.ZipInfo(inside, (2026, 1, 1, 0, 0, 0)), SKILL)
    print(filename, zipfile.ZipFile(OUT / filename).namelist())
(OUT / "SKILL.md").write_bytes(SKILL)
