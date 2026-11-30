#!/usr/bin/env python3
"""Empires lesson review packets 1.0: what each review persona sees of the empires and mobilization lesson.

For each persona writes OUT/<persona>.md: the persona (from review/personas.md), what is being reviewed, then for each
lesson the text a teacher sees (the Hub lesson page and, for teachers, the answer page) or a student sees (the student
sheet), a plain description of the web map and how the Atlas app behaves (checked in the app on 30 November 2026), and
the pictures in OUT/pictures to look at. Reviewers get only the packet and the pictures, never the lesson files.

Usage, from the repo root, after build-dist.mjs has run:
  python3 review/build_empires_lesson_packets.py review/empires-lesson-2026-11-30
"""
import html, json, os, re, sys, zipfile

OUT = sys.argv[1]; os.makedirs(os.path.join(OUT, "findings"), exist_ok=True)
LESSONS = ["empires-and-mobilization-1914-1918"]
PERSONAS = {"T12": ("T12 Naomi: world history", "teacher"), "T5": ("T5 Ruth: Texas teacher, careful about scrutiny", "teacher"),
            "S1": ("S1 Jordan: reads below grade level", "student"), "S3": ("S3 Eli: colour vision deficiency", "student")}
pm = open("review/personas.md", encoding="utf-8").read()
bundle = json.load(open("resources/dist/hub-bundle.json", encoding="utf-8"))
pages = {p["slug"]: p for p in bundle["pages"]}

MAPS = {
 "empires-and-mobilization-1914-1918": """**The map (Atlas app, opens on the whole world).** Basemap: a light, antique-style world map. Three layers, all on, no time slider:
- *Places in the war*: 29 points with white outlines: purple squares (joining the war), red circles (fighting), teal diamonds (supporting the war: soldiers, workers, supplies, home fronts). Bold names show when zoomed to a region bookmark.
- *Routes: soldiers, workers and supplies (simplified)*: 16 lines, each with an arrow at the end: solid dark blue (soldiers), dashed brown (workers), dash-dot dark green (supplies).
- *Countries and colonies in 1914*: filled in pastel colors by who ruled them: British pink, French blue, German brown, Russian green, Ottoman yellow, Austria-Hungary orange, Japanese purple, gray for other empires, no color for independent countries. Large places are named from the region bookmarks (e.g. "Kamerun" with "(German)" under it); small ones when zoomed in further. Legend heading: "Who ruled it in 1914".
Bookmarks: The world; Europe and the Mediterranean; Africa and the Indian Ocean; The Middle East and India; East Asia; Australia and New Zealand; Samoa and the Cook Islands; The Americas and the Atlantic. Measure gives miles.
Pop-ups (places): name; "<kind>: <date>" (dates day first, e.g. 28 June 1914); a two- or three-sentence summary; "Empires involved"; "In 1914: ... Today: ..."; "Where the point is: ..."; sources. Routes: name; "<what>: <dates>"; From ... to ...; summary; empires; "About this line: ..." (which stops are documented); sources. Borders: 1914 name; "In 1914: <status>"; where the source layer's own name was wrong, a sentence saying so (e.g. The Gambia: "The source layer calls this “Senegal”, but its outline is the Gambia.").
Pictures: pictures/*.jpg, drawn by the map test at each bookmark and with pop-ups open.""",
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
           "A new draft World History lesson on the First World War, for grades 9-10, built on one web map that students open "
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
