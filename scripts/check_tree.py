#!/usr/bin/env python3
"""Check a family tree folder against docs/DATA-FORMAT.md.

    python3 check_tree.py TREE_FOLDER                 report problems
    python3 check_tree.py TREE_FOLDER --write-index   rebuild index.json from the households

Needs only Python 3. It never changes anything except index.json, and only when asked.
"""
import datetime
import json
import pathlib
import re
import sys

FORMAT = 1
CODE = "[2-9A-HJKMNP-TV-Z]{4}"
HOME = re.compile(rf"F-{CODE}")
PERSON = re.compile(rf"(F-{CODE})\.[1-9]\d*")
DATE = r"\d{4}(-\d{2}(-\d{2})?)?"
WHEN = re.compile(rf"(about |before |after )?{DATE}|between {DATE} and {DATE}")
STATUS = {"confirmed", "likely", "unproven", "disproved"}
ONE = ["birth", "birthplace", "baptism", "death", "deathplace", "burial"]          # one true answer
MANY = ["names", "occupation", "residence", "education", "military", "migration", "event"]  # several can be true
DATED = {"birth", "baptism", "death", "burial"}
HOME_ONE = ["marriage", "marriage_place", "separation"]
LINKS = {"birth", "adopted", "step", "foster", "unknown"}
COLUMNS = ["id", "name", "also", "years", "flags", "parents in", "partner in"]
READ = {"in full", "excerpt", "index only"}
PAGE = 32 * 1024


def live(claims):
    return [c for c in claims or [] if c.get("status") != "disproved"]


def shown(claims):
    """The claim to show: the preferred one, or the only one."""
    claims = live(claims)
    return next((c for c in claims if c.get("preferred")), claims[0] if claims else None)


def short_year(claim):
    if not claim:
        return ""
    years = re.findall(r"\b\d{4}\b", str(claim["value"]))
    mark = {"about": "c", "before": "<", "after": ">"}.get(str(claim["value"]).split()[0], "")
    return mark + "/".join(years)


def make_index(homes):
    parents, partner = {}, {}
    for h in homes.values():
        for c in h.get("children", []):
            link = c.get("link", "unknown")
            # Birth parents come first and have no label, so a step-parent is never mistaken for one
            parents.setdefault(c["id"], []).append((link != "birth", h["id"] + ("" if link == "birth" else f":{link}")))
        for p in h.get("partners", []):
            partner.setdefault(p, []).append(h["id"])
    rows = []
    for h in homes.values():
        for p in h.get("people", []):
            if "merged_into" in p or "removed" in p:
                continue
            span = f"{short_year(shown(p.get('birth')))}-{short_year(shown(p.get('death')))}"
            also = "; ".join(c["value"] for c in live(p.get("names")) if c["value"] != p["name"])
            rows.append([p["id"], p["name"], also, "" if p.get("living") or span == "-" else span,
                         "L" * bool(p.get("living")) + "R" * bool(p.get("review")),
                         " ".join(x for _, x in sorted(parents.get(p["id"], []))), " ".join(sorted(partner.get(p["id"], [])))])
    rows.sort(key=lambda r: (r[0].split(".")[0], int(r[0].split(".")[1])))
    return rows


def index_text(rows):
    def line(x):
        return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    return f'{{"format":{FORMAT},"columns":{line(COLUMNS)},"people":[\n' + ",\n".join(map(line, rows)) + "\n]}\n"


def check(root):
    bad = []
    homes, people, sources = {}, {}, set()

    def load(path, one_read=False):
        try:
            if one_read and path.stat().st_size > PAGE:
                bad.append(f"{path.name}: over 32 KB, so it takes more than one read")
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            bad.append(f"{path.name}: can't be read ({e})")

    tree = load(root / "tree.json") or {}
    if tree.get("format") != FORMAT:
        bad.append(f"tree.json: format is {tree.get('format')!r}, this checker knows {FORMAT}")
    names = [c.get("name") for c in tree.get("contributors", [])]
    if len(names) != len(set(names)):
        bad.append("tree.json: two contributors have the same name")
    if tree.get("keeper") not in names:
        bad.append("tree.json: the keeper isn't in contributors")
    if "last_copy" in tree and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(tree["last_copy"])):
        bad.append("tree.json: last_copy must be a full date")

    for path in sorted((root / "sources").glob("*.json")):
        s = load(path, one_read=True)
        if s is None:
            continue
        sources.add(path.stem)
        if s.get("id") != path.stem or not re.fullmatch(rf"S-{CODE}-[a-z0-9-]+", path.stem):
            bad.append(f"{path.name}: the id must match the file name, like S-M2XD-rosa-baptism-1921")
        if s.get("read") not in READ:
            bad.append(f"{path.name}: read must be one of {sorted(READ)}")
        for field in ("title", "citation", "by", "on"):
            if not s.get(field):
                bad.append(f"{path.name}: {field} is missing")

    for path in sorted((root / "families").glob("*.json")):
        h = load(path, one_read=True)
        if h is None:
            continue
        if h.get("id") != path.stem or not HOME.fullmatch(path.stem):
            bad.append(f"{path.name}: the id must match the file name, like F-7K3Q")
            continue
        homes[h["id"]] = h
        for p in h.get("people", []):
            m = PERSON.fullmatch(p.get("id", ""))
            if not m or m[1] != h["id"]:
                bad.append(f"{path.name}: {p.get('id')} doesn't belong in this file")
            elif p["id"] in people:
                bad.append(f"{path.name}: {p['id']} is used twice")
            people[p.get("id")] = p

    def claims(where, items, one, dated=False):
        for c in items:
            tag = f"{where} \"{c.get('value', c.get('id'))}\""
            if c.get("status") not in STATUS:
                bad.append(f"{tag}: status must be one of {sorted(STATUS)}")
            src = str(c.get("source", ""))
            if src.startswith("told by "):
                if c.get("status") == "confirmed" and one:
                    bad.append(f"{tag}: something told can't be confirmed without a record")
            elif src not in sources:
                bad.append(f"{tag}: source {src!r} doesn't exist")
            if c.get("by") not in names:
                bad.append(f"{tag}: {c.get('by')!r} isn't a contributor")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(c.get("on"))):
                bad.append(f"{tag}: on must be a full date")
            if c.get("status") == "likely" and not c.get("gap"):
                bad.append(f"{tag}: likely needs a gap")
            if c.get("status") == "disproved" and not c.get("why"):
                bad.append(f"{tag}: disproved needs a why")
            if dated and not WHEN.fullmatch(str(c.get("value"))):
                bad.append(f"{tag}: not a date in the agreed form")
        if one:
            chosen = sum(bool(c.get("preferred")) for c in live(items))
            if len(live(items)) > 1 and chosen != 1:
                bad.append(f"{where}: {len(live(items))} claims, so exactly one must be preferred, not {chosen}")

    this_year = datetime.date.today().year
    for h in homes.values():
        if not h.get("partners"):
            bad.append(f"{h['id']}: needs at least one partner")
        for ref in h.get("partners", []) + [c.get("id") for c in h.get("children", [])]:
            if ref not in people:
                bad.append(f"{h['id']}: {ref} doesn't exist")
            elif "merged_into" in people[ref] or "removed" in people[ref]:
                bad.append(f"{h['id']}: {ref} was merged or removed")
        for c in h.get("children", []):
            if c.get("link") not in LINKS:
                bad.append(f"{h['id']}: child {c.get('id')} needs a link, one of {sorted(LINKS)}")
        claims(f"{h['id']} child", h.get("children", []), one=False)
        for field in HOME_ONE:
            claims(f"{h['id']} {field}", h.get(field, []), one=True, dated=field != "marriage_place")
        inside = set(h.get("partners", [])) | {c.get("id") for c in h.get("children", [])}
        for p in h.get("people", []):
            pid = p.get("id")
            if "merged_into" in p:
                if p["merged_into"] not in people:
                    bad.append(f"{pid}: merged into {p['merged_into']}, which doesn't exist")
                continue
            if "removed" in p:
                continue
            if pid not in inside:
                bad.append(f"{pid}: is neither a partner nor a child in {h['id']}")
            if not p.get("name"):
                bad.append(f"{pid}: has no name")
            for field in ONE:
                claims(f"{pid} {field}", p.get(field, []), one=True, dated=field in DATED)
            for field in MANY:
                claims(f"{pid} {field}", p.get(field, []), one=False)
            for story in p.get("stories", []):
                if not (root / "stories" / story).is_file():
                    bad.append(f"{pid}: story {story} doesn't exist")
            born = shown(p.get("birth"))
            years = [int(y) for y in re.findall(r"\b\d{4}\b", str(born["value"]))] if born else []
            recent = not years or max(years) > this_year - 110
            if not live(p.get("death")) and recent and not p.get("living") and not p.get("living_why"):
                bad.append(f"{pid}: must count as living, or say why not in living_why")
            if live(p.get("death")) and p.get("living"):
                bad.append(f"{pid}: is marked living but has a death")

    photos = load(root / "photos.json") or {}
    listed = set()
    for row in photos.get("photos", []):
        listed.add(row[0])
        if not (root / "filed" / row[0]).is_file():
            bad.append(f"photos.json: {row[0]} isn't in filed")
        for pid in row[4].split():
            if pid not in people:
                bad.append(f"photos.json: {row[0]} names {pid}, who doesn't exist")
    for path in sorted((root / "filed").glob("*")):
        if path.name not in listed:
            bad.append(f"filed/{path.name}: isn't in photos.json")

    rows = make_index(homes)
    old = {r[0]: r for r in (load(root / "index.json") or {}).get("people", [])}
    new = {r[0]: r for r in rows}
    for pid in sorted(old.keys() | new.keys()):
        if old.get(pid) != new.get(pid):
            bad.append(f"index.json: {pid} is {old.get(pid)}, the households say {new.get(pid)}")
    return bad, homes, new, sources


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    root = pathlib.Path(args[0])
    bad, homes, rows, sources = check(root)
    if "--write-index" in sys.argv:
        (root / "index.json").write_text(index_text(list(rows.values())), encoding="utf-8")
        bad, homes, rows, sources = check(root)
    print(f"Checked {len(rows)} people, {len(homes)} households, {len(sources)} sources.")
    for b in bad:
        print("-", b)
    if not rows:
        sys.exit("Nothing was checked: no people found.")
    print("No problems." if not bad else f"{len(bad)} problems.")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
