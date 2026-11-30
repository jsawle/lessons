#!/usr/bin/env python3
"""Map preview 1.0: builds a map spec whose new data layers aren't published yet, so the map can be tested first.

A spec layer whose source is {"itemId": "PENDING", "url": "PENDING", "pending": "<data spec>"} stands for a layer
that Data publish will create. Map builder can't build that spec (it reads every source online). This tool runs Map
builder with those sources answered from the built GeoJSON (fields from its properties), then puts each pending
layer's features into the web map itself (a feature collection, the way Map Viewer stores a layer added from a file).
Everything else (basemap, published layers, renderers, labels, pop-ups, bookmarks) is exactly what Map builder makes.

It writes maps/build/<id>-preview/ (webmap.json, item.json, report.json), which Map test can test:
  python3 maps/tools/preview_map.py maps/specs/<id>.json
  node maps/tools/test_map.mjs maps/build/<id>-preview --sdk 5.2
A preview can't be published: Map publish reads maps/build/<id>/, never the -preview folder, and the spec can't be
built for real while it names PENDING sources (until the data is published and the real item IDs are put in).
"""
import copy, hashlib, json, sys
from pathlib import Path

VERSION = "1.0"
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "maps/tools"))
import build_map  # noqa: E402

FIELD_TYPES = {str: "esriFieldTypeString", int: "esriFieldTypeInteger", float: "esriFieldTypeDouble", bool: "esriFieldTypeSmallInteger"}


def geojson_for(data_spec):
    ds = json.loads((ROOT / data_spec).read_text(encoding="utf-8"))
    return ds, json.loads((ROOT / ds["file"]).read_text(encoding="utf-8"))


def fields_of(gj):
    seen = {}
    for f in gj["features"]:
        for k, v in f["properties"].items():
            if v is not None and k not in seen: seen[k] = FIELD_TYPES.get(type(v), "esriFieldTypeString")
            seen.setdefault(k, "esriFieldTypeString")
    return [{"name": "OBJECTID", "type": "esriFieldTypeOID", "alias": "OBJECTID"}] + [
        {"name": k, "type": t, "alias": k, **({"length": 4000} if t == "esriFieldTypeString" else {})} for k, t in seen.items()]


def esri_geometry(g):
    if g["type"] == "Point": return {"x": g["coordinates"][0], "y": g["coordinates"][1], "spatialReference": {"wkid": 4326}}
    if g["type"] == "LineString": return {"paths": [g["coordinates"]], "spatialReference": {"wkid": 4326}}
    if g["type"] == "MultiLineString": return {"paths": g["coordinates"], "spatialReference": {"wkid": 4326}}
    raise ValueError("geometry type " + g["type"])


def main(spec_path):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    pending = {l["title"]: l["source"]["pending"] for l in spec["layers"] if l["source"].get("itemId") == "PENDING"}
    if not pending: sys.exit("Nothing pending: build this spec with build_map.py")
    data = {t: geojson_for(p) for t, p in pending.items()}
    real_get = build_map.get

    def fake_get(url, **p):
        if url.endswith("/content/items/PENDING"): return {"access": "public", "url": "PENDING"}
        if url == "PENDING":
            # all pending layers share the address "PENDING", so the fields are the union of theirs
            return {"fields": [f for d in data.values() for f in fields_of(d[1])]}
        return real_get(url, **p)
    build_map.get = fake_get
    spec_obj, webmap, item, errors, warnings, checked = build_map.build(spec_path)
    for w in warnings: print("   warning:", w)
    if errors: sys.exit("Not built:\n  " + "\n  ".join(errors))
    for lyr in webmap["operationalLayers"]:
        if lyr["title"] not in data: continue
        ds, gj = data[lyr["title"]]
        flds = fields_of(gj)
        gtype = {"Point": "esriGeometryPoint", "LineString": "esriGeometryPolyline", "MultiLineString": "esriGeometryPolyline"}[gj["features"][0]["geometry"]["type"]]
        ld = copy.deepcopy(lyr["layerDefinition"])
        ld.update({"name": lyr["title"], "geometryType": gtype, "objectIdField": "OBJECTID", "fields": flds, "spatialReference": {"wkid": 4326}, "type": "Feature Layer"})
        feats = [{"attributes": dict({"OBJECTID": i + 1}, **f["properties"]), "geometry": esri_geometry(f["geometry"])} for i, f in enumerate(gj["features"])]
        sub = {"layerDefinition": ld, "featureSet": {"geometryType": gtype, "features": feats}}
        if "popupInfo" in lyr: sub["popupInfo"] = lyr["popupInfo"]
        for k in ("url", "itemId", "layerDefinition", "popupInfo"): lyr.pop(k, None)
        lyr["featureCollection"] = {"layers": [sub]}
        print(f"   {lyr['title']}: {len(feats)} features from {ds['file']} (data {ds['version']})")
    out = ROOT / "maps" / "build" / (spec_obj["id"] + "-preview"); out.mkdir(parents=True, exist_ok=True)
    wm = (json.dumps(webmap, indent=1, ensure_ascii=False) + "\n").encode("utf-8"); it = (json.dumps(item, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    (out / "webmap.json").write_bytes(wm); (out / "item.json").write_bytes(it)
    report = {"tool": f"Map preview {VERSION} (Map builder {build_map.VERSION})", "preview": True, "spec": Path(spec_path).resolve().relative_to(ROOT).as_posix(),
              "specId": spec_obj["id"], "specVersion": spec_obj["version"], "webmapFingerprint": hashlib.sha1(wm).hexdigest(),
              "itemFingerprint": hashlib.sha1(it).hexdigest(), "checked": checked, "warnings": warnings, "tested": None}
    (out / "report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"   preview built: {out.relative_to(ROOT)}; {len(webmap['operationalLayers'])} layers, {len(webmap['bookmarks'])} bookmarks")


if __name__ == "__main__":
    main(sys.argv[1])
