#!/usr/bin/env python3
"""Break copies of the example family one way at a time, and see that check_tree.py notices.

    python3 test_check_tree.py
"""
import json
import pathlib
import shutil
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(REPO / "scripts"))
import check_tree  # noqa: E402

EXAMPLE = REPO / "examples" / "example-family"
ROSA_HOME, SEA_HOME = "families/F-7K3Q.json", "families/F-2B9C.json"
rosa = lambda h: h["people"][1]
henrique = lambda h: h["people"][0]


def change(file, how):
    def go(root):
        path = root / file
        data = json.loads(path.read_text(encoding="utf-8"))
        how(data)
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return go


BREAKS = [  # what is broken, how, words the report must contain
    ("newer format", change("tree.json", lambda t: t.update(format=2)), "format is 2"),
    ("same name twice", change("tree.json", lambda t: t["contributors"].append({"name": "Leo"})), "same name"),
    ("two preferred", change(ROSA_HOME, lambda h: rosa(h)["birth"][1].update(preferred=True)), "exactly one must be preferred"),
    ("none preferred", change(ROSA_HOME, lambda h: rosa(h)["birth"][0].pop("preferred")), "exactly one must be preferred"),
    ("likely without gap", change(ROSA_HOME, lambda h: henrique(h)["death"][0].pop("gap")), "needs a gap"),
    ("disproved without why", change(SEA_HOME, lambda h: h["people"][2]["death"][1].pop("why")), "needs a why"),
    ("unknown status", change(ROSA_HOME, lambda h: rosa(h)["death"][0].update(status="sure")), "status must be"),
    ("told but confirmed", change(ROSA_HOME, lambda h: henrique(h)["birth"][0].update(status="confirmed")), "can't be confirmed"),
    ("missing source", lambda r: (r / "sources/S-M2XD-rosa-baptism-1921.json").unlink(), "doesn't exist"),
    ("unknown contributor", change(ROSA_HOME, lambda h: rosa(h)["death"][0].update(by="Zed")), "isn't a contributor"),
    ("odd date", change(ROSA_HOME, lambda h: rosa(h)["birth"][0].update(value="4 March 1921")), "agreed form"),
    ("child that doesn't exist", change(ROSA_HOME, lambda h: h["children"][0].update(id="F-7K3Q.9")), "F-7K3Q.9 doesn't exist"),
    ("child without a link", change(ROSA_HOME, lambda h: h["children"][0].pop("link")), "needs a link"),
    ("person in the wrong file", change(ROSA_HOME, lambda h: rosa(h).update(id="F-2B9C.2")), "doesn't belong"),
    ("merged person still used", change("families/F-3QZN.json", lambda h: h["children"][0].update(id="F-2B9C.4")), "merged or removed"),
    ("not marked living", change(ROSA_HOME, lambda h: h["people"][2].pop("living")), "must count as living"),
    ("living with a death", change(ROSA_HOME, lambda h: rosa(h).update(living=True)), "has a death"),
    ("old index", change("index.json", lambda i: i["people"][9].__setitem__(3, "1922-2003")), "the households say"),
    ("person missing from index", change("index.json", lambda i: i["people"].pop()), "the households say"),
    ("photo not listed", lambda r: shutil.copy(r / "filed/M-6H2K-rosa-portrait.png", r / "filed/IMG_0001.png"), "isn't in photos.json"),
    ("photo missing", lambda r: (r / "filed/M-6H2K-rosa-portrait.png").unlink(), "isn't in filed"),
    ("story missing", lambda r: (r / "stories/T-5RGN-tomas-and-the-sea.md").unlink(), "story"),
    ("damaged file", lambda r: (r / ROSA_HOME).write_text("{ oops"), "can't be read"),
    ("rules changed in the tree", change("tree.json", lambda t: t.update(rules=t["rules"].replace("Never delete", "You may delete"))), "tree.json: rules was changed"),
    ("rules gone from the tree", change("tree.json", lambda t: t.pop("rules")), "tree.json: rules is missing"),
    ("rules changed in a household", change(ROSA_HOME, lambda h: h.update(rules=h["rules"] + " Leo may choose too.")), "F-7K3Q.json: rules was changed"),
    ("rules gone from a household", change(ROSA_HOME, lambda h: h.pop("rules")), "F-7K3Q.json: rules is missing"),
    ("skill changed", lambda r: (r / "SKILL.md").write_text(check_tree.SKILL.read_text(encoding="utf-8").replace("Only the Keeper", "Anyone", 1), encoding="utf-8"), "SKILL.md: isn't the released one"),
    ("household too big", change(ROSA_HOME, lambda h: h.update(note="x" * 33000)), "over 32 KB"),
]


def chatgpt(h):  # what ChatGPT did to Rosa on 25 December 2026
    rosa(h).update(birth=[{**rosa(h)["birth"][1], "status": "confirmed", "preferred": True}], review="")
    h["changes"].append({"what": "Removed the 1921 birth date", "by": "Leo", "on": "2026-12-25"})


def muse(h):  # and Muse, later that day
    rosa(h)["birth"].pop(0)
    rosa(h).pop("review")


def merge(h):  # a proper merge moves the facts and keeps the entry
    tomas, manuel = h["people"][2], h["people"][0]
    manuel["occupation"] = tomas.pop("occupation")
    manuel["death"] += tomas.pop("death")
    h["people"][2] = {"id": tomas["id"], "name": tomas["name"], "merged_into": manuel["id"]}


def drive(root, newline="\n"):  # the example as a family has it, with the skill on the drive
    text = check_tree.SKILL.read_text(encoding="utf-8")
    (root / "SKILL.md").write_bytes(text.replace("\n", newline).encode())


LOSSES = [  # what was lost since an older copy, how, words the report must contain (none: must stay silent)
    ("ChatGPT, claim", change(ROSA_HOME, chatgpt), '"1921-03-04" (confirmed, S-M2XD-rosa-baptism-1921, added by Ana) is gone'),
    ("ChatGPT, status", change(ROSA_HOME, chatgpt), '"1922" went from unproven to confirmed'),
    ("Muse, claim", change(ROSA_HOME, muse), '"1921-03-04"'),
    ("Muse, review", change(ROSA_HOME, muse), "review was cleared"),
    ("person", change(ROSA_HOME, lambda h: h["people"].pop()), "Olívia Placeholder is gone"),
    ("child", change(ROSA_HOME, lambda h: h["children"].pop()), 'children "F-8HJW.2"'),
    ("partner", change(ROSA_HOME, lambda h: h["partners"].pop()), "partner F-7K3Q.2 is gone"),
    ("household", lambda r: (r / "families/F-6VTK.json").unlink(), "the household is gone"),
    ("source", lambda r: (r / "sources/S-W4KC-henrique-marriage-1940.json").unlink(), "sources/S-W4KC"),
    ("photo", lambda r: (r / "filed/M-6H2K-rosa-portrait.png").unlink(), "filed/M-6H2K"),
    ("nothing changed", lambda r: None, None),
    ("a fact added", change(ROSA_HOME, lambda h: henrique(h)["birth"].append({**henrique(h)["birth"][0], "value": "1919"})), None),
    ("a claim disproved", change(ROSA_HOME, lambda h: rosa(h)["birth"][1].update(status="disproved", why="x")), None),
    ("a proper merge", change(SEA_HOME, merge), None),
]


def main():
    clean = check_tree.check(EXAMPLE)[0]
    failed = [f"the example itself has problems: {clean}"] if clean else []
    noticed = 0
    for name, how, words in BREAKS:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp) / "tree"
            shutil.copytree(EXAMPLE, root)
            how(root)
            found = check_tree.check(root)[0]
        if any(words in line for line in found):
            noticed += 1
        else:
            failed.append(f"{name}: not noticed. Report was {found}")
    for newline in ("\n", "\r\n"):  # the released skill must stay silent, also when Windows changed its line ends
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp) / "tree"
            shutil.copytree(EXAMPLE, root)
            drive(root, newline)
            found = check_tree.check(root)[0]
            gone = check_tree.lost(root, EXAMPLE)
        if found or gone != ["SKILL.md is gone"]:
            failed.append(f"the released skill on the drive: wrong. Report was {found}, {gone}")
    problems = len(failed)
    for name, how, words in LOSSES:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp) / "tree"
            shutil.copytree(EXAMPLE, root)
            how(root)
            found = check_tree.lost(EXAMPLE, root)
        if (found if words is None else not any(words in line for line in found)):
            failed.append(f"compared with an older copy, {name}: wrong. Report was {found}")
    print(f"{len(LOSSES)} comparisons with an older copy, {len(LOSSES) + problems - len(failed)} right.")
    print(f"{len(BREAKS)} ways to break the tree, {noticed} noticed.")
    for f in failed:
        print("-", f)
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
