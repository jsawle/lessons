#!/usr/bin/env python3
"""WWI mobilization builder 1.0: the places and routes layers for the First World War empires and mobilization map.

Reads maps/data/ww1/mobilization.json and writes two GeoJSON files with .built.json records:
  maps/data/build/ww1/ww1-mobilization-places-v<version>.geojson   points: joining the war, fighting, supporting the war
  maps/data/build/ww1/ww1-mobilization-routes-v<version>.geojson   lines: soldiers, workers and supplies on the move

Routes are simplified lines through the waypoints in mobilization.json. Each segment is split into short steps so it
draws as a smooth line, and a route that crosses the 180th meridian is split there into a two-part line, so that it
doesn't draw the long way round the world.

It refuses to build if a record names a source that isn't in the "sources" list, a place lies outside -180..180 or
-90..90, a summary is over 70 words, or a feature count differs from the data spec.
  python3 maps/data/ww1/mobilization.py
"""
import datetime, hashlib, json, sys
from pathlib import Path

VERSION = "1.0"
ROOT = Path(__file__).resolve().parents[3]
HERE = ROOT / "maps/data/ww1"
SRC = json.loads((HERE / "mobilization.json").read_text(encoding="utf-8"))
SPECS = {k: json.loads((HERE / f"ww1-mobilization-{k}.data.json").read_text(encoding="utf-8")) for k in ("places", "routes")}
STEP = 1.0  # degrees between added points on a route


def sources(rec, problems):
    out = {}
    for i, s in enumerate(rec["sources"][:3], start=1):
        if s not in SRC["sources"]: problems.append(f"{rec['id']}: unknown source {s}"); continue
        out[f"Source{i}"] = SRC["sources"][s]["name"]; out[f"Source{i}Url"] = SRC["sources"][s]["url"]
    if len(rec["sources"]) > 3: problems.append(f"{rec['id']}: more than three sources")
    for i in range(len(rec["sources"]) + 1, 4): out[f"Source{i}"] = None; out[f"Source{i}Url"] = None
    return out


def densify(path):
    """Split the path where it crosses the 180th meridian, and add points every STEP degrees."""
    parts, cur = [], [path[0]]
    for a, b in zip(path, path[1:]):
        if abs(a[0] - b[0]) > 180:  # the path runs from +180 to -180 (or back): start a new part
            parts.append(cur); cur = [b]; continue
        n = max(1, int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) / STEP))
        cur += [[round(a[0] + (b[0] - a[0]) * k / n, 4), round(a[1] + (b[1] - a[1]) * k / n, 4)] for k in range(1, n + 1)]
    parts.append(cur)
    return [p for p in parts if len(p) > 1]


def main():
    problems = []
    places = []
    for r in SRC["places"]:
        if not (-180 <= r["lon"] <= 180 and -90 <= r["lat"] <= 90): problems.append(f"{r['id']}: position out of range")
        if len(r["summary"].split()) > 70: problems.append(f"{r['id']}: summary over 70 words")
        places.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [r["lon"], r["lat"]]},
                       "properties": dict({"PlaceId": r["id"], "Name": r["name"], "Label": r["label"], "Kind": r["kind"], "WhenText": r["when"],
                                           "Place1914": r["place1914"], "Today": r["today"], "Empires": r["empires"], "Summary": r["summary"],
                                           "LocationNote": r["locationNote"], "LocationBasis": r["positionBasis"]}, **sources(r, problems), DataVersion=SPECS["places"]["version"])})
    routes = []
    for r in SRC["routes"]:
        if len(r["summary"].split()) > 70: problems.append(f"{r['id']}: summary over 70 words")
        if any(not (-180 <= x <= 180 and -90 <= y <= 90) for x, y in r["path"]): problems.append(f"{r['id']}: a waypoint is out of range")
        parts = densify(r["path"])
        geom = {"type": "LineString", "coordinates": parts[0]} if len(parts) == 1 else {"type": "MultiLineString", "coordinates": parts}
        routes.append({"type": "Feature", "geometry": geom,
                       "properties": dict({"RouteId": r["id"], "Name": r["name"], "What": r["what"], "FromPlace": r["from"], "ToPlace": r["to"],
                                           "WhenText": r["when"], "Empires": r["empires"], "Summary": r["summary"], "RouteNote": r["routeNote"]},
                                          **sources(r, problems), DataVersion=SPECS["routes"]["version"])})
    for k, feats in (("places", places), ("routes", routes)):
        if len(feats) != SPECS[k]["expectFeatures"]: problems.append(f"{k}: {len(feats)} features, the data spec expects {SPECS[k]['expectFeatures']}")
    if problems: sys.exit("Not built:\n  " + "\n  ".join(problems))
    for k, feats in (("places", places), ("routes", routes)):
        out = ROOT / SPECS[k]["file"]; out.parent.mkdir(parents=True, exist_ok=True)
        body = json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        out.write_bytes(body)
        rec = {"tool": f"WWI mobilization builder {VERSION}", "when": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "sha1": hashlib.sha1(body).hexdigest(), "features": len(feats)}
        out.with_suffix(".built.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        print(f"WWI mobilization builder {VERSION}: {len(feats)} {k} -> {SPECS[k]['file']} ({len(body) / 1e3:.0f} kB)")


if __name__ == "__main__":
    main()
