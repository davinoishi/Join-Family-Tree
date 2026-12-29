#!/usr/bin/env python3
"""Check that SKILL.md can be installed, stays inside its limits and teaches the real data format."""
import json
import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_tree  # noqa: E402

TEXT = (ROOT / "skill/join-family-tree/SKILL.md").read_text(encoding="utf-8")
ALLOWED = {"whoami", "network_list", "org_create", "network_create", "org_invite_create", "fs_list", "fs_stat",
           "fs_read", "fs_write", "fs_edit", "fs_mkdir", "fs_copy", "fs_delete"}
done = 0


def test(name, ok, detail=""):
    global done
    done += 1
    print("ok  " if ok else "FAIL", name, detail)
    if not ok:
        test.failed += 1


test.failed = 0

head = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", TEXT)
test("frontmatter is a name and a description only", bool(head))
test("the name matches the folder", head and head[1] == "join-family-tree")
test("the description fits in 200 characters", head and len(head[2]) <= 200, str(len(head[2])))
test("no colon in the description that would break YAML", head and ": " not in head[2])

used = set(re.findall(r"`((?:fs|org|network|node)_[a-z_]+|whoami|command)`", TEXT))
test("names only the allowed Join tools", used <= ALLOWED, str(sorted(used - ALLOWED)))
test("explains every allowed tool", ALLOWED <= used, str(sorted(ALLOWED - used)))

blocks = [json.loads(b) for b in re.findall(r"```json\n(.*?)```", TEXT, re.S)]
test("all JSON examples parse", len(blocks) == 5, f"{len(blocks)} found")
tree, home, source, index, photos = blocks

with tempfile.TemporaryDirectory() as tmp:
    copy = pathlib.Path(tmp) / "tree"
    shutil.copytree(ROOT / "examples/example-family", copy)
    (copy / "families/F-7K3Q.json").write_text(json.dumps(home), encoding="utf-8")
    (copy / "sources/S-M2XD-rosa-baptism-1921.json").write_text(json.dumps(source), encoding="utf-8")
    bad, homes, rows, sources = check_tree.check(copy)
    wrong = [b for b in bad if b.startswith(("F-7K3Q", "S-M2XD"))]
    test("the household and source examples pass the checker", len(rows) == 16 and not wrong, str(wrong))
    test("Rosa's index line is what her household gives", index["people"][0] == rows["F-7K3Q.2"])

links = set(re.findall(r"https://[a-z.]+", TEXT))
test("links people only to pages, never to the files address for programs",
     links <= {"https://mcp.getjoin.ai", "https://app.nobgp.com"}, str(sorted(links)))
test("gives the upload address to copy exactly",
     "\n   https://app.nobgp.com/networks/NETWORK-ID/files/upload-here/NAME\n" in TEXT)
saving = TEXT.split("\n# Saving\n", 1)[1]
test("makes the day's copy before anything is saved, and never into an existing folder",
     -1 < saving.find("/copies/<today>/families") < saving.find("`fs_edit`")
     and "never copy into a folder" in saving and "Never change or delete anything in `/copies`" in saving)
test("the day's copy holds every file at the top of the tree",
     all(f'"{p.name}"' in saving for p in (ROOT / "examples/example-family").glob("*.json")))
test("the rules for the drive are the ones that the checker expects",
     tree["rules"] == check_tree.TREE_RULES and home["rules"] == check_tree.HOME_RULES)
test("an installed skill wins over the drive's copy, and no app changes that copy",
     "follow that one, not `/SKILL.md` on the drive" in TEXT and "Never change or replace `/SKILL.md`" in TEXT)
test("a free app can read the skill from the drive in one part", len(TEXT.encode()) < 32 * 1024, str(len(TEXT.encode())))
test("tree example has the known format", tree["format"] == check_tree.FORMAT)
test("index columns match", index["columns"] == check_tree.COLUMNS)
real = json.loads((ROOT / "examples/example-family/photos.json").read_text(encoding="utf-8"))
test("photo columns match", photos["columns"] == real["columns"])
for word in check_tree.STATUS | check_tree.LINKS | check_tree.READ | set(check_tree.ONE + check_tree.MANY + check_tree.HOME_ONE):
    if f"`{word}`" not in TEXT:
        test(f"mentions {word}", False)

print(f"{done} checks, {test.failed} failed")
sys.exit(bool(test.failed) or done < 12)
