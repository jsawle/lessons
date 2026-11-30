#!/usr/bin/env python3
"""Empires 1914 lookup 1.0: writes the Arcade that names and colours the University of Minnesota 1914 boundaries by empire.

The map uses the University of Minnesota's Historical National Boundaries 1914 layer as it is, without copying it.
That layer has only a NAME field, and some of its names are from after 1914 or belong to another outline (see
empires-1914.json). This script reads empires-1914.json and writes four Arcade expressions into the map spec's
"Countries and colonies in 1914" layer:
  - the renderer's value (which empire ruled the place, for the colour),
  - the label (the 1914 name, with its ruler on a second line for colonies, e.g. "Kamerun" over "(German)"),
  - the pop-up title and status (the 1914 name, and who ruled it),
  - the pop-up note where the source layer's own name is wrong for 1914.

Labels come in two classes: the outlines marked "largeLabel" in empires-1914.json are named from LARGE_MIN_SCALE
(the region views), the rest from SMALL_MIN_SCALE (zoomed in further). 1.1 added the two classes, so names show at the
region bookmarks, where empire colours alone are hard to tell apart with red-green colour vision deficiency.

Before it writes anything it reads every NAME from the live layer and refuses if a name has no entry in the table
or the table has a name the layer doesn't (so a change to the source layer is caught here, not in a classroom).
  python3 maps/data/ww1/empires_1914.py maps/specs/<spec>.json
"""
import json, sys, urllib.parse, urllib.request
from pathlib import Path

VERSION = "1.1"
ROOT = Path(__file__).resolve().parents[3]
T = json.loads((ROOT / "maps/data/ww1/empires-1914.json").read_text(encoding="utf-8"))
LAYER = "Countries and colonies in 1914"
LARGE_MIN_SCALE, SMALL_MIN_SCALE = 80000000, 25000000
ADJ = {"British Empire": "British", "French Empire": "French", "German Empire": "German", "Russian Empire": "Russian", "Japanese Empire": "Japanese"}
OTHER_ADJ = [("Italian", "Italian"), ("Belgian", "Belgian"), ("Dutch", "Dutch"), ("Portuguese", "Portuguese"), ("Portugal", "Portuguese"),
             ("Spanish", "Spanish"), ("Spain", "Spanish"), ("Danish", "Danish"), ("U.S.", "U.S."), ("Britain and France", "British and French")]
HOME = {"United Kingdom", "France", "Germany", "Russian Empire", "Ottoman Empire", "Austria-Hungary", "Japan", "Italy", "Belgium", "Netherlands",
        "Portugal", "Spain", "Denmark", "United States"}


def q(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def decode(pairs, default):
    body = ",\n  ".join(f"{q(k)}, {q(v)}" for k, v in pairs)
    return f"var n = Trim($feature.NAME);\nreturn Decode(n,\n  {body},\n  {default});"


def label_of(e):
    if e["name"] in HOME or e["empire"] == "Independent countries" or e["empire"] == "Ottoman Empire" or e["empire"] == "Austria-Hungary": return e["name"]
    if e["empire"] in ADJ: return f"{e['name']}|{ADJ[e['empire']]}"
    for key, adj in OTHER_ADJ:
        if key in e["status"]: return f"{e['name']}|{adj}"
    return e["name"]


def live_names():
    """Trimmed NAME -> NAME exactly as stored (a few have trailing spaces, which a label class's where clause must match)."""
    url = T["source"]["url"] + "/query?" + urllib.parse.urlencode({"where": "1=1", "outFields": "NAME", "returnGeometry": "false", "f": "json"})
    d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"Referer": "https://www.arcgis.com/"}), timeout=60).read())
    return {f["attributes"]["NAME"].strip(): f["attributes"]["NAME"] for f in d["features"]}


def main(spec_path):
    raw = live_names(); names = set(raw); table = T["names"]
    problems = [f"the layer has {n!r}, which empires-1914.json doesn't" for n in sorted(names - set(table))]
    problems += [f"empires-1914.json has {n!r}, which the layer doesn't" for n in sorted(set(table) - names)]
    classes = [c["empire"] for c in T["classes"]]
    problems += [f"{n!r}: unknown empire {e['empire']!r}" for n, e in table.items() if e["empire"] not in classes]
    if problems: sys.exit("Not written:\n  " + "\n  ".join(problems))
    items = sorted(table.items())
    expr = {
        "empire": decode([(n, e["empire"]) for n, e in items if e["empire"] != "Independent countries"], q("Independent countries")),
        "label": decode([(n, label_of(e)) for n, e in items if label_of(e) != n], "n").replace(
            "return Decode(", "var s = Decode(", 1) + "\nvar p = Split(s, '|');\nreturn IIf(Count(p) > 1, p[0] + TextFormatting.NewLine + '(' + p[1] + ')', s);",
        "name": decode([(n, e["name"]) for n, e in items if e["name"] != n], "n"),
        "status": decode([(n, e["status"]) for n, e in items], "''"),
        "note": decode([(n, "The source layer calls this “" + n + "”, but " + e["note"] + ".") for n, e in items if e.get("note")], "''"),
    }
    p = Path(spec_path); spec = json.loads(p.read_text(encoding="utf-8"))
    lyr = next((l for l in spec["layers"] if l["title"] == LAYER), None)
    if lyr is None: sys.exit(f"Not written: the spec has no layer {LAYER!r}")
    r = lyr["symbol"]["renderer"]; r["valueExpression"] = expr["empire"]
    base = dict(lyr["labels"][0] if isinstance(lyr["labels"], list) else lyr["labels"]); base.pop("where", None); base["expression"] = expr["label"]
    big = ", ".join("'" + raw[n].replace("'", "''") + "'" for n, e in items if e.get("largeLabel"))
    lyr["labels"] = [dict(base, where=f"NAME IN ({big})", minScale=LARGE_MIN_SCALE),
                     dict(base, where=f"NAME NOT IN ({big})", minScale=SMALL_MIN_SCALE)]
    ex = lyr["popup"]["expressions"]
    ex["name"]["arcade"] = expr["name"]; ex["status"]["arcade"] = expr["status"]; ex["note"]["arcade"] = expr["note"]
    lyr["lookup"] = f"Written by Empires 1914 lookup {VERSION} from maps/data/ww1/empires-1914.json ({len(table)} names)."
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Empires 1914 lookup {VERSION}: {len(table)} names checked against the live layer; Arcade written into {LAYER!r} in {p.name}")


if __name__ == "__main__":
    main(sys.argv[1])
