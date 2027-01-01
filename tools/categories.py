#!/usr/bin/env python3
"""Move articles between subjects in bulk, through one spreadsheet.

  python3 tools/categories.py export articles.csv   write every article to a CSV
  python3 tools/categories.py apply  articles.csv   put the CSV's "category" column back

Only the category is read back. Needs PyYAML.
"""
import csv, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKS = ROOT / "data" / "weeks"
LINK = re.compile(r"\[([^\[\]]*)\]\((\S*)\)")


def load():
    return {p: yaml.safe_load(p.read_text()) for p in sorted(WEEKS.glob("*.yaml"), reverse=True)}


def dump(path, week):
    lines = [f"date: {week['date']}", "articles:"]
    for a in week["articles"]:
        lines += [f"  - text: {json.dumps(a['text'], ensure_ascii=False)}", f"    category: {a['category']}"]
        if a.get("hide"):
            lines.append(f"    hide: {a['hide']}")
    path.write_text("\n".join(lines) + "\n")


def subjects():
    """Map every id, merged ones included, to the subject it shows under."""
    out = {}
    for c in yaml.safe_load((ROOT / "data/categories.yaml").read_text()):
        for i in [c["id"], *c.get("also", [])]:
            out[i] = c["id"]
    return out


def export(out):
    shown = subjects()
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "week", "article", "category", "url"])
        for p, week in load().items():
            for n, a in enumerate(week["articles"], 1):
                m = LINK.search(a["text"])
                w.writerow([f"{p.stem}-{n}", p.stem, LINK.sub(r"\1", a["text"]), shown[a["category"]], m[2] if m else ""])


def apply(src):
    shown = subjects()
    with open(src, newline="", encoding="utf-8-sig") as f:
        want = {r["id"]: r["category"].strip() for r in csv.DictReader(f)}
    bad = sorted({c for c in want.values() if c not in shown})
    if bad:
        sys.exit(f"Not in data/categories.yaml: {', '.join(bad)}")
    moved = 0
    for p, week in load().items():
        before = moved
        for n, a in enumerate(week["articles"], 1):
            new = want.get(f"{p.stem}-{n}", a["category"])
            if shown[new] != shown[a["category"]]:
                a["category"] = new
                moved += 1
        if moved != before:
            dump(p, week)
    print(f"{moved} articles moved")


if len(sys.argv) != 3 or sys.argv[1] not in ("export", "apply"):
    sys.exit(__doc__)
{"export": export, "apply": apply}[sys.argv[1]](sys.argv[2])
