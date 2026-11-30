# Somme map fix 1.0: makes the "Somme Battlefield map" web map (2808d5c6..., GIS-4-Schools) ready for the lesson
# "The Somme, 1916: Reading a Trench Map". Paste this whole file into one ArcGIS Notebook cell in the GIS for Schools
# organization, signed in as the item's owner or an administrator.
#   1. Run it with DRY_RUN = True and read the plan. Nothing is changed.
#   2. Set DRY_RUN = False and run it again. The item's data and details are saved first to
#      /arcgis/home/map-fixes-backup/somme-<time>/; RESTORE_FROM puts a backup back.
# It changes: the item's title, summary, description, tags, credits and licence; the scan layer's name; the scan
# layer's pop-up (off: it only showed pixel values); and the bookmarks (five, replacing none). Running it again after
# it has worked changes nothing.

DRY_RUN = True
RESTORE_FROM = ""   # a backup folder printed by an earlier run, to undo that run

ITEM_ID = "2808d5c634f040d0b1336a2e9ce63c4d"
LAYER_URL_END = "/somme_101723165_highres_auto_lambert93/ImageServer"
LAYER_TITLE = "British map of the Somme area, December 1916"

DETAILS = {
    "title": "Battle of the Somme: British map, December 1916",
    "snippet": "A British map of the Somme battlefield printed in December 1916, marking the front line before 1 July and on 17 July, 13 September and 30 November 1916, laid over today's map.",
    "description": (
        "<p>A scan of <i>Map of the Somme Area</i>, scale 1:40,000 (War Office, Geographical Section, General Staff, "
        "Edition 2), printed by the Ordnance Survey in December 1916 and sold to the public for one shilling. It is "
        "fitted to today's map of northern France, so turning it off shows the same ground today.</p>"
        "<p>What the scan shows: four blue lines mark the British and French front line before 1 July 1916 and on "
        "17 July, 13 September and 30 November 1916, the main dates of the Battle of the Somme (1 July to 18 November "
        "1916). Red lines are German trenches, labeled with the names the British gave them. The villages, woods, "
        "roads and contour lines of 1916 are in gray, green-gray and brown. The town of Albert is at the lower left "
        "and Bapaume at the top; the River Somme runs along the bottom.</p>"
        "<p>The map has no pop-ups; zoom in to read it. The bookmarks go to the battlefield, the title, the makers "
        "and sellers, the Albert to Bapaume road and Longueval and Delville Wood.</p>"
        "<p>Scan: National Library of Scotland, map 101723165 "
        "(<a href='https://maps.nls.uk/view/101723165' target='_blank' rel='noopener'>maps.nls.uk/view/101723165</a>), "
        "re-use CC-BY. Fitted to today's map in Lambert 93 to within a few hundred yards.</p>"),
    "tags": ["First World War", "World War I", "Battle of the Somme", "trench map", "1916", "historical map",
             "world history", "MapMaker"],
    "accessInformation": "Map of the Somme Area, 1:40,000, Ordnance Survey, December 1916. Reproduced with the permission of the National Library of Scotland (CC-BY).",
    "licenseInfo": "<p>Scan: National Library of Scotland, re-use under CC-BY (<a href='https://creativecommons.org/licenses/by/4.0/' target='_blank' rel='noopener'>CC BY 4.0</a>); "
                   "credit: Reproduced with the permission of the National Library of Scotland.</p>",
}

# Extents in Web Mercator (EPSG 3857), worked out from the scan's own fit (Lambert 93, 5.24 m pixels at level 4).
BOOKMARKS = [
    ("The Somme battlefield", [290232, 6429427, 345641, 6474354]),
    ("The map's title", [330159, 6471091, 340345, 6475178]),
    ("Who made and sold the map", [331394, 6429284, 344775, 6432380]),
    ("Albert to Bapaume road", [294365, 6445313, 312710, 6461272]),
    ("Longueval and Delville Wood", [309033, 6448218, 315547, 6453123]),
]

import copy, datetime, json, os
from arcgis.gis import GIS

gis = GIS("home")
item = gis.content.get(ITEM_ID)
assert item is not None and item.type == "Web Map", "Web map not found"
print(f"Somme map fix 1.0 | {item.title} ({item.id}) | owner {item.owner} | signed in as {gis.users.me.username}")

if RESTORE_FROM:
    data = json.load(open(os.path.join(RESTORE_FROM, "data.json"), encoding="utf-8"))
    details = json.load(open(os.path.join(RESTORE_FROM, "details.json"), encoding="utf-8"))
    print("Restore plan: put back the saved data and details from", RESTORE_FROM)
    if not DRY_RUN:
        ok = item.update(item_properties={**details, "text": json.dumps(data)})
        print("restored" if ok else "NOT restored")
    raise SystemExit

data = item.get_data()
new = copy.deepcopy(data)
plan = []

layers = [l for l in new.get("operationalLayers", []) if str(l.get("url", "")).endswith(LAYER_URL_END)]
assert len(layers) == 1, f"Expected one scan layer, found {len(layers)}"
lyr = layers[0]
if lyr.get("title") != LAYER_TITLE:
    plan.append(f"layer name: {lyr.get('title')!r} -> {LAYER_TITLE!r}"); lyr["title"] = LAYER_TITLE
if not lyr.get("disablePopup"):
    plan.append("layer pop-up: off (it showed only pixel values)"); lyr["disablePopup"] = True
if "popupInfo" in lyr:
    lyr.pop("popupInfo")

want = [{"name": n, "extent": {"xmin": e[0], "ymin": e[1], "xmax": e[2], "ymax": e[3],
                               "spatialReference": {"wkid": 102100, "latestWkid": 3857}}} for n, e in BOOKMARKS]
have = [(b.get("name"), b.get("extent", {}).get("xmin")) for b in new.get("bookmarks", [])]
if have != [(b["name"], b["extent"]["xmin"]) for b in want]:
    plan.append(f"bookmarks: {len(have)} -> {len(want)} ({', '.join(n for n, _ in BOOKMARKS)})"); new["bookmarks"] = want

props = {}
for k, v in DETAILS.items():
    now = getattr(item, k, None)
    if (sorted(now) if isinstance(v, list) and now else now) != (sorted(v) if isinstance(v, list) else v):
        props[k] = ",".join(v) if k == "tags" else v
        plan.append(f"item {k}: set")

if not plan:
    print("Nothing to change: already done."); raise SystemExit
print("Plan:"); [print("  -", p) for p in plan]
if DRY_RUN:
    print("DRY_RUN: nothing changed. Set DRY_RUN = False and run again."); raise SystemExit

stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
folder = f"/arcgis/home/map-fixes-backup/somme-{stamp}"
os.makedirs(folder, exist_ok=True)
json.dump(data, open(os.path.join(folder, "data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({k: (",".join(item.tags) if k == "tags" else getattr(item, k, None)) for k in DETAILS},
          open(os.path.join(folder, "details.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Backup saved to", folder)

ok = item.update(item_properties={**props, "text": json.dumps(new)})
print("Updated" if ok else "NOT updated")
check = gis.content.get(ITEM_ID).get_data()
names = [b["name"] for b in check.get("bookmarks", [])]
title = [l.get("title") for l in check["operationalLayers"]]
print("Read back: bookmarks", names, "| layers", title)
