#!/usr/bin/env python3
"""WWI towns builder 1.0: the Towns layer for the First World War lessons (places to find and measure to).

Reads maps/data/ww1/towns.json and writes maps/data/build/ww1/ww1-towns-v<version>.geojson with a .built.json record.
  python3 maps/data/ww1/towns.py
"""
import datetime, hashlib, json, sys
from pathlib import Path

VERSION = "1.0"
ROOT = Path(__file__).resolve().parents[3]
DATA = json.loads((ROOT / "maps/data/ww1/ww1-towns.data.json").read_text(encoding="utf-8"))
T = json.loads((ROOT / "maps/data/ww1/towns.json").read_text(encoding="utf-8"))["towns"]
LABEL = {"Ypres": "Ypres (Ieper)"}
feats = [{"type": "Feature", "geometry": {"type": "Point", "coordinates": [t["lon"], t["lat"]]},
          "properties": {"Name": t["name"], "Label": LABEL.get(t["name"], t["name"]), "In1914": t["in1914"], "Today": t["today"],
                         "LocationBasis": t["basis"], "DataVersion": DATA["version"]}} for t in T]
if len(feats) != DATA["expectFeatures"]: sys.exit(f"Not built: {len(feats)} towns, expected {DATA['expectFeatures']}")
out = ROOT / DATA["file"]; out.parent.mkdir(parents=True, exist_ok=True)
body = json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
out.write_bytes(body)
rec = {"tool": f"WWI towns builder {VERSION}", "when": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "sha1": hashlib.sha1(body).hexdigest(), "features": len(feats)}
out.with_suffix(".built.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
print(f"WWI towns builder {VERSION}: {len(feats)} towns -> {DATA['file']}")
