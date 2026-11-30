#!/usr/bin/env python3
"""WWI empires map review packets 1.0: what each review persona sees of the WWI empires and mobilization lab map and its data.

For each persona writes OUT/<persona>.md: the persona (from review/personas.md), what is being reviewed, the item page
text a teacher would see (maps and, for teachers, the data layers), then each captured view of each map: the picture,
what was done to get there, and the legend and pop-up text as shown (from the Map test run's results.json). S3 Eli also
gets a copy of every picture simulating red-green colour vision deficiency (deuteranomaly, severity 100, colorspacious).
Reviewers get only the packet and the pictures, never the specs, data files, SOURCES.md or this repository.

Usage, from the repo root, after build_map.py and test_map.mjs have run for both maps:
  python3 review/build_empires_packets.py review/ww1-empires-2026-11-30
"""
import json, os, re, sys, html
OUT = sys.argv[1]; os.makedirs(os.path.join(OUT, "findings"), exist_ok=True)
MAPS = [("ww1-empires-mobilization-lab", "The map")]
DATA = ["maps/data/ww1/ww1-mobilization-places.data.json", "maps/data/ww1/ww1-mobilization-routes.data.json"]
PERSONAS = {"T12": "T12 Naomi: world history", "T11": "T11 Thandi: teacher in a national programme outside the US",
            "S1": "S1 Jordan: reads below grade level", "S3": "S3 Eli: colour vision deficiency"}
pm = open("review/personas.md", encoding="utf-8").read()


def section(title):
    m = re.search(r"^### " + re.escape(title) + r"\n(.*?)(?=^### |^## )", pm, re.S | re.M); return m.group(1).strip()


def text(h): return html.unescape(re.sub(r"<[^>]+>", " ", h.replace("</p>", "\n\n"))).replace("  ", " ").strip()


def sim_pictures():
    import numpy as np
    from PIL import Image
    from colorspacious import cspace_convert
    cvd = {"name": "sRGB1+CVD", "cvd_type": "deuteranomaly", "severity": 100}
    for mid, _ in MAPS:
        src = f"maps/build/{mid}/test"; dst = os.path.join(OUT, "deuteranomaly", mid); os.makedirs(dst, exist_ok=True)
        for f in sorted(os.listdir(src)):
            if f.endswith(".jpg"):
                a = np.asarray(Image.open(os.path.join(src, f)).convert("RGB")) / 255.0
                b = np.clip(cspace_convert(a, cvd, "sRGB1"), 0, 1)
                Image.fromarray((b * 255).astype("uint8")).save(os.path.join(dst, f), quality=88)


def views(mid, sim):
    r = json.load(open(f"maps/build/{mid}/test/results.json")); spec = json.load(open(f"maps/specs/{mid}.json"))
    do = {c["name"]: c["do"] for c in spec["checks"]}; out = []
    for x in r["results"]:
        d = do.get(x["name"], {}); how = [f"bookmark \"{d['bookmark']}\""] if d.get("bookmark") else []
        if d.get("time"): how.append(f"time slider set to {d['time']}")
        if d.get("open"): how.append(f"clicked a feature in \"{d['open']['layer']}\"")
        pic = os.path.abspath(f"maps/build/{mid}/test/{x['name']}.jpg")
        s = f"#### View: {x['name']}\n- What was done: {', '.join(how) or 'opened the map'}\n- Picture: {pic}\n"
        if sim: s += f"- Same picture as seen with red-green colour vision deficiency: {os.path.abspath(os.path.join(OUT, 'deuteranomaly', mid, x['name'] + '.jpg'))}\n"
        if x.get("legend"): s += "- Legend text as shown:\n```\n" + x["legend"].replace("\n\n", "\n") + "\n```\n"
        if x.get("popup"): s += "- Pop-up text as shown:\n```\n" + x["popup"].replace("\n\n", "\n") + "\n```\n"
        out.append(s)
    return out


sim_pictures()
for pid, title in PERSONAS.items():
    teacher = pid.startswith("T")
    p = [f"# Review packet: {title}\n", section(title), "\n## What you are reviewing\n",
         "A draft (lab) web map about the First World War, for world history classes, made to open in National Geographic MapMaker (an ArcGIS Online map viewer for schools). There is no lesson or worksheet yet: review the map itself, as you would meet it. "
         "It shows the world in 1914 coloured by the empire that ruled each place, with places (joining the war, fighting, supporting the war) and routes (soldiers, workers, supplies). "
         "The pictures were captured at 1200 x 800 pixels in a browser with the legend open where it is shown; the live map can be zoomed and clicked further.\n"]
    for mid, name in MAPS:
        it = json.load(open(f"maps/specs/{mid}.json"))["item"]
        p += [f"\n## {name}: item page\n", f"**Title:** {it['title']}\n\n**Summary:** {it['snippet']}\n\n**Description:**\n\n{text(it['description'])}\n"]
        p += [f"\n## {name}: views\n"] + views(mid, pid == "S3")
    if teacher:
        for d in DATA:
            it = json.load(open(d))["item"]
            p += [f"\n## Data layer item page: {it['title']}\n", f"**Summary:** {it.get('snippet','')}\n\n**Description:**\n\n{text(it['description'])}\n\n**Credits:** {it.get('credits','')}\n\n**Licence:** {text(it.get('license',''))}\n"]
    p += ["\n## How to report\n",
          f"Look at every picture (open each file). Write your findings as a JSON list to {os.path.abspath(os.path.join(OUT, 'findings', pid + '.json'))}: "
          "each finding {\"map\": \"map\" | \"data\", \"where\": exact view, legend entry, pop-up or item-page section, \"what\": what you saw, "
          "\"why\": why it matters to you, \"severity\": \"stops the use\" | \"slows it down\" | \"minor\", \"suggest\": a change, \"needsLiveMap\": true if judging it needs the live map}. "
          "Also say in one or two findings what works well (severity \"works\"). Stay in character: judge only what this person would see and care about."]
    open(os.path.join(OUT, f"{pid}.md"), "w", encoding="utf-8").write("\n".join(p))
print("packets:", ", ".join(PERSONAS))
