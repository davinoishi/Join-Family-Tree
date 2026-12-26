#!/usr/bin/env python3
"""Pack the skill for each AI app into dist/. Needs only Python 3.

    dist/join-family-tree-chatgpt.zip   ChatGPT: a plugin that holds the skill. Join is connected separately
    dist/join-family-tree.zip           Claude: the skill's folder in a zip
    dist/SKILL.md                       Gemini and Muse: the file on its own
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "join-family-tree"
VERSION = "0.3.0"  # raise it when the skill changes for users
SKILL = (ROOT / "skill" / NAME / "SKILL.md").read_bytes()
OUT = ROOT / "dist"
OUT.mkdir(exist_ok=True)

description = SKILL.decode("utf-8").split("\ndescription: ", 1)[1].split("\n", 1)[0]
REPO = "https://github.com/davinoishi/Join-Family-Tree"
# No connection inside: with one, ChatGPT marks the plugin "Desktop only", and it can't be used on the web.
# ChatGPT refuses a plugin without "interface". Its display name and short description hold 30 characters at most.
MANIFEST = {
    "name": NAME,
    "version": VERSION,
    "description": description,
    "author": {"name": "Join Family Tree", "url": REPO},
    "repository": REPO,
    "license": "MIT",
    "skills": "./skills/",
    "interface": {
        "displayName": "Join Family Tree",
        "shortDescription": "A family tree you share",
        "longDescription": "Build and research a family tree together. The tree is a set of files on your family's own drive in Join, "
                           "so Join has to be connected first. Every fact keeps its source and how sure it is.",
        "developerName": "Join Family Tree",
        "category": "Productivity",
        "capabilities": ["Interactive", "Read", "Write"],
        "defaultPrompt": ["Open our family tree", "Start a family tree"],
        "websiteURL": REPO,
        "brandColor": "#2F6B4F",
        "composerIcon": "./assets/icon.svg",
        "logo": "./assets/icon.svg",
    },
}


def text(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def pack(filename, files):
    with zipfile.ZipFile(OUT / filename, "w", zipfile.ZIP_DEFLATED) as z:
        for inside, data in files.items():
            # A fixed date, so the same skill always gives the same zip
            z.writestr(zipfile.ZipInfo(inside, (2026, 1, 1, 0, 0, 0)), data)
    print(f"dist/{filename}:", ", ".join(files))


pack(f"{NAME}.zip", {f"{NAME}/SKILL.md": SKILL})
rest = {f"skills/{NAME}/SKILL.md": SKILL, "assets/icon.svg": (ROOT / "assets/icon.svg").read_bytes()}
pack(f"{NAME}-chatgpt.zip", {".codex-plugin/plugin.json": text(MANIFEST), **rest})
(OUT / "SKILL.md").write_bytes(SKILL)
print(f"dist/SKILL.md: {len(SKILL):,} bytes")
