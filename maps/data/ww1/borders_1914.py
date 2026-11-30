#!/usr/bin/env python3
"""WWI borders 1914 builder 1.1: cuts the countries and colonies of Europe, Africa and the Middle East as they were on
4 August 1914 out of CShapes 2.0 (ETH Zurich), names them as they were then (borders-1914.json), and writes the GeoJSON
that Data publish puts into ArcGIS Online.

CShapes names places by today's country ("Ghana", "Namibia"); borders-1914.json gives each its 1914 name ("Gold Coast",
"German South West Africa"), who ruled it, its status, and the countries there today. The builder refuses to build if
any area in the extent has no entry, or an entry has no area.

Whole areas (1.1): with "clip": false in borders-1914.json, each area that reaches into the extent is kept whole
instead of cut at the extent's edge, so the map shows no straight cut-off lines (Russia runs to the Pacific).

Source: CShapes 2.0, licence CC BY-NC-SA 4.0; see maps/data/europe-borders/LICENCE.md. The source and the built file are
not kept in this repository (the builder downloads the source and checks its fingerprint).

  python3 maps/data/ww1/borders_1914.py [path/to/cshapes_2_gw.topojson.xz]
Writes maps/data/build/ww1/ww1-borders-1914-v<version>.geojson and a .built.json record next to it.
"""
import datetime, hashlib, importlib.util, json, sys, urllib.request
from pathlib import Path
from shapely.geometry import box, mapping

VERSION = "1.1"
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location("eb", ROOT / "maps/data/europe-borders/build.py"); eb = importlib.util.module_from_spec(spec); spec.loader.exec_module(eb)
CFG = json.loads((HERE / "borders-1914.json").read_text(encoding="utf-8"))
DATA = json.loads((HERE / "ww1-borders-1914.data.json").read_text(encoding="utf-8"))


def main():
    raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(eb.SRC_URL, timeout=120).read()
    sha = hashlib.sha1(raw).hexdigest()
    if sha != eb.CFG["source"]["sha1"]: sys.exit(f"Not built: source fingerprint {sha}, expected {eb.CFG['source']['sha1']}")
    src = eb.read_source(raw, CFG["simplifyDegrees"])
    day, bb, U = CFG["date"], box(*CFG["extent"]), CFG["units"]
    feats, seen, problems = [], set(), []
    for p, g in src:
        if not (p["start"] <= day <= p["end"]) or not g.intersects(bb): continue
        n = p["country_name"]
        if n not in U: problems.append(f"no entry in borders-1914.json for {n!r}"); continue
        g = eb.polygons((g.intersection(bb) if CFG.get("clip", True) else g).buffer(0))
        if g is None: continue
        u = U[n]; seen.add(n)
        label = u["name"] if not u["ruler"] else f"{u['name']}\n({u['ruler']})"
        m = mapping(g)
        feats.append({"type": "Feature", "geometry": {"type": m["type"], "coordinates": eb.rnd(m["coordinates"], 3)},
                      "properties": {"Name1914": u["name"], "Label": label, "RuledBy": u["ruler"] or "", "Status1914": u["status"],
                                     "Today": u["today"], "SourceName": n, "BorderFrom": p["start"], "BorderTo": p["end"],
                                     "Snapshot": day, "DataVersion": DATA["version"]}})
    problems += [f"entry {n!r} has no area on {day}" for n in U if n not in seen]
    if len(feats) != DATA["expectFeatures"]: problems.append(f"{len(feats)} features, expected {DATA['expectFeatures']}")
    if problems: sys.exit("Not built:\n  " + "\n  ".join(problems))
    feats.sort(key=lambda f: f["properties"]["Name1914"])
    out = ROOT / DATA["file"]; out.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")).encode("utf-8"); out.write_bytes(body)
    rec = {"tool": f"WWI borders 1914 builder {VERSION}", "when": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "sha1": hashlib.sha1(body).hexdigest(), "features": len(feats), "cshapes": {"url": eb.SRC_URL, "sha1": sha, "licence": "CC BY-NC-SA 4.0"}}
    out.with_suffix(".built.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print(f"WWI borders 1914 builder {VERSION}: {len(feats)} areas -> {DATA['file']} ({len(body) / 1e3:.0f} kB)")


if __name__ == "__main__":
    main()
