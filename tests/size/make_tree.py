#!/usr/bin/env python3
"""Make an invented family tree of a given size and measure how many reads a question takes.

    python3 make_tree.py OUTPUT_FOLDER [PEOPLE] [SEED]

Every name is invented. The same size and seed always give the same tree.
"""
import json
import math
import pathlib
import random
import sys

PAGE = 32 * 1024  # what one fs_read returns
FIRST = ("Ana Artur Beatriz Bento Carla Célia Diogo Dora Edite Elói Fausto Filipa Gil Glória Hélder Helena Inês Ivo "
         "Joana Jorge Laura Leonel Lídia Manuel Marta Nuno Olga Otávio Paula Quim Raul Rita Rosa Rui Sara Simão "
         "Teresa Tomás Vera Xavier Zita Zulmira").split()
LAST = "Example Sample Placeholder Specimen Demo Mockup Testcase Fictional Invented Prototype".split()
PLACE = ["Exampleton", "Port Sample", "Demo Bay", "Mockville", "Upper Placeholder"]
JOBS = "Baker Carpenter Clerk Farmer Fisher Mason Miller Nurse Sailor Tailor Teacher Weaver".split()
LETTERS = "23456789ABCDEFGHJKMNPQRSTVWXYZ"
NOW = 2026


def build(total, seed):
    rnd = random.Random(seed)
    homes, people, used = {}, {}, set()

    def new_id():
        while True:
            code = "F-" + "".join(rnd.choice(LETTERS) for _ in range(4))
            if code not in used:
                used.add(code)
                return code

    def claim(value, status=None):
        return {"value": str(value), "status": status or rnd.choice(["confirmed", "likely", "unproven"]),
                "source": rnd.choice(["S-" + "".join(rnd.choice(LETTERS) for _ in range(4)), "told by Ana"]),
                "by": rnd.choice(["Ana", "Leo", "Olívia"]), "on": "2026-12-24", "preferred": True}

    def add(home, born, last, parents=None):
        pid = f"{home['id']}.{len(home['people']) + 1}"
        name = f"{rnd.choice(FIRST)} {rnd.choice(FIRST)} {last}" if rnd.random() < .5 else f"{rnd.choice(FIRST)} {last}"
        died = born + rnd.randint(35, 95)
        person = {"id": pid, "name": name}
        if died > NOW:
            person["living"], died = True, None
        else:
            person["birth"] = [claim(born)]
            if rnd.random() < .2:
                person["birth"].append({**claim(born + rnd.choice([-2, -1, 1, 2]), "unproven"), "preferred": False})
            person["birthplace"] = [claim(rnd.choice(PLACE))]
            person["occupation"] = [claim(rnd.choice(JOBS))]
            person["death"] = [claim(died)]
        home["people"].append(person)
        people[pid] = {"id": pid, "name": name, "born": born, "died": died, "living": died is None, "last": last,
                       "review": len(person.get("birth", [])) > 1, "parents": parents, "partner_in": []}
        return pid

    def new_home(partners):
        home = {"id": new_id(), "partners": list(partners), "children": [], "people": [], "changes": []}
        homes[home["id"]] = home
        return home

    waiting = []
    while len(people) < total:
        if not waiting:                       # start a new branch
            home = new_home([])
            born = rnd.randint(1800, 1830)
            couple = [add(home, born, rnd.choice(LAST)), add(home, born + rnd.randint(-4, 6), rnd.choice(LAST))]
        else:                                 # a child of an earlier home marries
            one = waiting.pop(0)
            home = new_home([one])
            couple = [one, add(home, people[one]["born"] + rnd.randint(-5, 5), rnd.choice(LAST))]
        home["partners"] = couple
        for pid in couple:
            people[pid]["partner_in"].append(home["id"])
        start = max(people[p]["born"] for p in couple) + 22
        for n in range(rnd.randint(1, 5)):
            born = start + 3 * n
            if len(people) >= total or born > NOW:
                break
            child = add(home, born, people[couple[0]]["last"], home["id"])
            home["children"].append({"id": child, "status": "confirmed", "source": "told by Ana"})
            if born < 2000 and rnd.random() < .6:
                waiting.append(child)
    return homes, people


def index_first_design(people):
    rows = [{"id": p["id"], "name": p["name"], "born": None if p["living"] else str(p["born"]),
             "died": p["died"] and str(p["died"]), "living": p["living"], "review": p["review"]} for p in people]
    return '{\n  "people": [\n' + ",\n".join("    " + json.dumps(r, ensure_ascii=False) for r in rows) + "\n  ]\n}\n"


def index_compact(people):
    """One short line per person, with links to the parents' home and to homes as a partner."""
    head = '{"columns":["id","name","born","died","flags: L living, R review","parents in","partner in"],"people":[\n'
    rows = [[p["id"], p["name"], "" if p["living"] else str(p["born"]), str(p["died"] or ""),
             "L" * p["living"] + "R" * p["review"], p["parents"] or "", " ".join(p["partner_in"])] for p in people]
    return head + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows) + "\n]}\n"


def main():
    out = pathlib.Path(sys.argv[1])
    total = int(sys.argv[2]) if len(sys.argv) > 2 else 500
    homes, people = build(total, int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    (out / "families").mkdir(parents=True, exist_ok=True)
    sizes = []
    for home in homes.values():
        text = json.dumps(home, ensure_ascii=False, indent=2) + "\n"
        sizes.append(len(text.encode()))
        (out / "families" / f"{home['id']}.json").write_text(text)
    rows = sorted(people.values(), key=lambda p: p["id"])
    print(f"people {len(people)}, homes {len(homes)}, living {sum(p['living'] for p in rows)}")
    print(f"home files: largest {max(sizes)} bytes, total {sum(sizes)}")
    for name, text in (("index.json", index_first_design(rows)), ("index-compact.json", index_compact(rows))):
        size = len(text.encode())
        (out / name).write_text(text)
        print(f"{name}: {size} bytes, {size / len(rows):.0f} per person, {math.ceil(size / PAGE)} reads")
    # Someone whose own home and parents' home are different files
    moved = [p for p in rows if p["parents"] and p["partner_in"]]
    print(f"people with links to two homes: {len(moved)}")
    shared = {}
    for p in rows:
        shared.setdefault(p["name"], []).append(p["id"])
    print(f"names shared by more than one person: {sum(len(v) > 1 for v in shared.values())}")


if __name__ == "__main__":
    main()
