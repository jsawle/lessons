#!/usr/bin/env python3
"""WWI lesson review packets 1.0: what each review persona sees of the three new First World War lessons.

For each persona writes OUT/<persona>.md: the persona (from review/personas.md), what is being reviewed, then for each
lesson the text a teacher sees (the Hub lesson page and, for teachers, the answer page) or a student sees (the student
sheet), a plain description of the web map and how the Atlas app behaves (checked in the app on 30 November 2026), and
the pictures in OUT/pictures to look at. Reviewers get only the packet and the pictures, never the lesson files.

Usage, from the repo root, after build-dist.mjs has run:
  python3 review/build_ww1_lesson_packets.py review/ww1-lessons-2026-11-30
"""
import html, json, os, re, sys, zipfile

OUT = sys.argv[1]; os.makedirs(os.path.join(OUT, "findings"), exist_ok=True)
LESSONS = ["western-front-1914-1918", "first-world-war-in-africa", "somme-1916-trench-map"]
PERSONAS = {"T12": ("T12 Naomi: world history", "teacher"), "T3": ("T3 Luis: shared devices and short periods", "teacher"),
            "S1": ("S1 Jordan: reads below grade level", "student"), "S3": ("S3 Eli: colour vision deficiency", "student"),
            "S7": ("S7 Devon: limited fine motor control, uses the keyboard", "student")}
pm = open("review/personas.md", encoding="utf-8").read()
bundle = json.load(open("resources/dist/hub-bundle.json", encoding="utf-8"))
pages = {p["slug"]: p for p in bundle["pages"]}

MAPS = {
 "western-front-1914-1918": """**The map (Atlas app, opens on August 1914).** Basemap: a light, antique-style world map. Four layers, all on:
- *Fighting this month*: fighting in the slider's month, as large symbols with bold names: red circle (battle, siege or raid), blue square (capture or surrender), purple diamond (rising against colonial rule), each with a white outline.
- *Western Front*: one dark red line for the slider's date (solid for a front line, dashed for the furthest an attack reached), labeled along its length with its name.
- *Fighting in earlier months*: small gray dots, no labels.
- *Countries and colonies, August 1914*: thin gray borders, small gray names (colonies as e.g. "Kamerun (German)").
Bookmarks (place only): Europe and Africa; The Western Front; Togoland and Kamerun; German South West Africa; East and Central Africa; North and West Africa.
**How the Atlas app behaves (checked 30 Nov 2026):** the time bar runs along the bottom. On a wide screen it has play, step back and step forward buttons, the start date "8/11/1914" at the left and the end date "11/11/1918" at the right, and tick labels Jan 1915, Jul 1915 ... Jul 1918. It does not show the date it is on. On a narrow window (about 1000 px) the step buttons are hidden; the arrow keys still step one month when the slider handle has focus. A clock button at the bottom right opens and closes the time bar; when it is closed every month's features show at once. Bookmarks move the map but never the slider. Measure gives miles. Pop-ups write dates day first (e.g. "21 March 1918 to 5 April 1918"); front-line pop-ups start "Shown on the map: <date> to <date>".
Pictures: pictures/timemap-*.jpg (drawn by the map test at each month, not the Atlas toolbar), pictures/atlas-time-map-wide.jpg, pictures/atlas-time-map-narrow-nov-1914.jpg, pictures/atlas-bookmarks-panel.jpg (the Atlas app itself).""",
 "first-world-war-in-africa": """**The map (Atlas app, opens on the whole of Europe and Africa).** No time slider. Four layers, all on:
- *Risings against colonial rule*: diamonds, colored by the year the rising began.
- *Battles, sieges, raids and captures*: circles colored by the year the fighting began (five colors, 1914 to 1918, in the legend).
- *Western Front*: six lines in six colors (1914 advance, 1914-17, 1917-18, spring 1918 advances, June 1918, Armistice).
- *Countries and colonies, August 1914*: thin gray borders and small gray names.
Names of the fighting show only when zoomed in to a region. Bookmarks: Europe and Africa; The Western Front; Togoland and Kamerun; German South West Africa; East and Central Africa; North and West Africa. Pop-ups: dates (day first), summary, "Fought between X and Y", "In 1914 this was in ... Today it is in ...", source.
Pictures: pictures/overview-*.jpg (drawn by the map test).""",
 "somme-1916-trench-map": """**The map (Atlas app).** Today's topographic basemap with one layer on top: a scan of a 1916 British paper map ("Map of the Somme Area", 1:40,000). The scan is a cream paper map with gray villages and roads, brown contour lines, small tree symbols for woods, blue river lines, four blue front lines each labeled with its date (dashed "before 1 July 1916", dashed "17 July 1916", solid "13 September 1916", dash-dot "30 November 1916") and many red trench lines with names (e.g. "Regina Trench", "Bayonet Trench"). It has no key. A black scanner border surrounds the sheet.
The lesson assumes a fix not yet applied to the web map: the layer renamed "British map of the Somme area, December 1916", its pixel-value pop-up turned off, and five bookmarks (The Somme battlefield; The map's title; Who made and sold the map; Albert to Bapaume road; Longueval and Delville Wood). Today the layer is called "somme_101723165_highres_auto_lambert93", a click shows "Pixel Value", and there are no bookmarks. Measure gives miles. The layer list can turn the scan off.
Pictures: pictures/atlas-somme-map.jpg (the Atlas app), pictures/somme-whole-sheet.jpg (the whole scan), pictures/somme-pozieres-lines.jpg, pictures/somme-le-sars.jpg, pictures/somme-delville-grid.jpg (close-ups at full detail; the green grid on the last is not on the map), pictures/somme-sellers.jpg (bottom of the sheet).""",
}


def section(title):
    m = re.search(r"^### " + re.escape(title) + r"\n(.*?)(?=^### |^## )", pm, re.S | re.M); return m.group(1).strip()


def strings(o, out):
    if isinstance(o, str):
        if "<" in o or " " in o.strip(): out.append(o)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("id", "type", "class", "style", "url", "href", "src", "width", "height", "slug", "kind"): strings(v, out)
    elif isinstance(o, list):
        for v in o: strings(v, out)
    return out


def page_text(slug):
    raw = "\n".join(strings(pages[slug]["layout"], []))
    raw = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    raw = re.sub(r"</(p|h\d|li|tr|div|table|section)>", "\n", raw); raw = re.sub(r"<br\s*/?>", "\n", raw)
    t = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    t = re.sub(r"[ \t]+", " ", t); t = re.sub(r"\n\s*\n+", "\n\n", t)
    return t.strip()


def docx_text(path):
    x = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    paras = re.findall(r"<w:p[ >].*?</w:p>", x, re.S)
    lines = ["".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, re.S)) for p in paras]
    return html.unescape("\n".join(l for l in lines if l.strip()))


for pid, (title, kind) in PERSONAS.items():
    out = [f"# Review packet: {title}", "", "## Who you are", "", section(title), "",
           "## What you are reviewing", "",
           "Three new draft World History lessons on the First World War, for grades 9-10, each built on one web map that students open "
           "in the Atlas app (National Geographic MapMaker). Students answer every question from the map. You see only what "
           + ("a teacher sees: the lesson page on the Hub site and the separate answer page." if kind == "teacher" else
              "a student sees: the student sheet (two pages, printed or as a Word file), and the map.")
           + " Pictures are in the pictures folder next to this file; open the ones named for each lesson.", ""]
    for lid in LESSONS:
        out += [f"---\n\n## Lesson: {pages[lid]['title']}", "", MAPS[lid], ""]
        if kind == "teacher":
            out += ["### Lesson page (Hub)", "", page_text(lid), "", "### Answer page (Hub)", "", page_text(lid + "-teacher"), ""]
        else:
            out += ["### Student sheet", "", docx_text(f"resources/dist/sheets/{lid}-student-sheet-en.docx"), ""]
    out += ["---\n\n## What to send back", "",
            "Write your findings as a JSON list to findings/" + pid + ".json. Each finding: "
            '{"lesson": id, "where": exact place (page section, or sheet question and step), "what": what happened, '
            '"why": why it matters to you, "severity": "stops the lesson" | "slows it down" | "minor", "suggest": a change, '
            '"needsLiveMap": true/false}. Be specific and honest; say what works too, in a final finding with severity "works". '
            "Stay in character, judge only what is in this packet, and don't invent facts about the map beyond it."]
    open(os.path.join(OUT, pid + ".md"), "w", encoding="utf-8").write("\n".join(out))
    print(pid, len("\n".join(out)), "chars")
