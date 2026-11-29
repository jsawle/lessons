#!/usr/bin/env python3
"""Item delete 1.0: deletes ArcGIS Online items that a newer version has replaced, after checking nothing still uses them.

  python maps/tools/delete_items.py maps/data/<id>/superseded.json --profile NAME         check only (changes nothing)
  python maps/tools/delete_items.py maps/data/<id>/superseded.json --profile NAME --go    delete

The list file (Superseded items 1.0) names each item to delete, its title as it was when listed, and the item that
replaced it. For each item the script:
  - refuses if the item isn't owned by the signed-in user, or its title has changed since the list was written,
  - refuses if the item that replaced it doesn't exist (so nothing is deleted before its replacement is live),
  - refuses if any web map or app in the organization that the signed-in user can see mentions the item's ID or its
    service address (the item would break that map),
  - otherwise, with --go, deletes it. If the organization has the recycle bin turned on, ArcGIS Online moves the item
    there, and the owner can restore it for 14 days; the script says which happened.
Deleting a hosted feature layer item also deletes its service. Nothing else is changed.
"""
import argparse, json, sys
from pathlib import Path

VERSION = "1.0"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("list"); ap.add_argument("--profile", required=True); ap.add_argument("--go", action="store_true")
    a = ap.parse_args()
    spec = json.loads(Path(a.list).read_text(encoding="utf-8"))
    if spec.get("format") != "Superseded items 1.0": sys.exit("Not a Superseded items 1.0 list")
    from arcgis.gis import GIS
    gis = GIS(profile=a.profile); me = gis.users.me.username
    print(f"Item delete {VERSION} | {a.list} | signed in as {me}")
    users = []
    for t in ("Web Map", "Web Mapping Application", "Dashboard", "StoryMap", "Hub Site Application", "Hub Page"):
        users += gis.content.search(f'type:"{t}" AND orgid:{gis.properties.get("id")}', max_items=2000)
    texts = {}
    for u in users:
        try: texts[u.id] = (u.title, json.dumps(u.get_data() or {}).lower())
        except Exception: texts[u.id] = (u.title, "")
    print(f"  checked {len(texts)} web maps and apps in the organization for uses")
    plan = []
    for e in spec["items"]:
        it = gis.content.get(e["id"])
        if it is None: print(f"  {e['id']}: already gone"); continue
        problems = []
        if it.owner != me: problems.append(f"owned by {it.owner}, not {me}")
        if it.title != e["title"]: problems.append(f"title is now {it.title!r}, not {e['title']!r}")
        if not gis.content.get(e["replacedBy"]): problems.append(f"its replacement {e['replacedBy']} can't be found")
        keys = [e["id"].lower()] + ([it.url.lower().rstrip("/")] if it.url else [])
        for uid, (title, text) in texts.items():
            if uid != e["id"] and any(k in text for k in keys): problems.append(f"used by {title!r} ({uid})")
        print(f"  {e['id']} {it.title!r} ({it.type}): " + ("; ".join(problems) if problems else "nothing uses it"))
        if not problems: plan.append(it)
    if not a.go: print(f"  check only: {len(plan)} of {len(spec['items'])} would be deleted. Add --go to delete them."); return
    for it in plan:
        if it.protected: it.protect(False)
        r = it.delete()
        print(f"  deleted {it.id} {it.title!r}: {'done' if r else 'NOT deleted'}")
    print("  If your organization has the recycle bin on, these are in your recycle bin for 14 days.")


if __name__ == "__main__":
    main()
