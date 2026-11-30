#!/usr/bin/env python3
"""Group share 1.0: makes a group (if it isn't there), shares a set of items to it, and writes a MapMaker link for each
web map (the MapMaker app's address with &webmap=<id> on the end).

  python maps/tools/group_share.py maps/groups/<name>.json --profile NAME         check only (changes nothing)
  python maps/tools/group_share.py maps/groups/<name>.json --profile NAME --go    make the group and share

The list file (Group share 1.0) gives the group's title, summary, tags and access; the groups whose items to take
("fromGroups", read when the script runs); any other items ("alsoItems", each with its title as listed); and the MapMaker
app address. The script:
  - refuses an "alsoItems" entry whose title no longer starts with the listed title;
  - finds the group by exact title among the signed-in user's groups, or (with --go) creates it;
  - shares each item to it, leaving every other sharing setting as it is (an item that is private stays private, and is
    named in the output, because people in a public group still can't open it);
  - writes <list>.links.csv next to the list: title, type, item id, owner, access, MapMaker link (web maps only).
Sharing someone else's item to a group needs an administrator account (or the owner's), so run it as one.
"""
import argparse, csv, json, sys
from pathlib import Path

VERSION = "1.0"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("list"); ap.add_argument("--profile", required=True); ap.add_argument("--go", action="store_true")
    a = ap.parse_args(); spec = json.loads(Path(a.list).read_text(encoding="utf-8"))
    if spec.get("format") != "Group share 1.0": sys.exit("Not a Group share 1.0 list")
    from arcgis.gis import GIS
    gis = GIS(profile=a.profile); me = gis.users.me
    print(f"Group share {VERSION} | {a.list} | signed in as {me.username} ({me.role})")
    items, seen = [], set()
    for g in spec.get("fromGroups", []):
        grp = gis.groups.get(g["id"])
        if grp is None: sys.exit(f"Not done: group {g['id']} ({g['title']}) can't be found")
        for it in grp.content(max_items=1000):
            if it.id not in seen: items.append(it); seen.add(it.id)
    for e in spec.get("alsoItems", []):
        it = gis.content.get(e["id"])
        if it is None: sys.exit(f"Not done: item {e['id']} ({e['title']}) can't be found")
        if not it.title.startswith(e["title"]): sys.exit(f"Not done: item {e['id']} is now titled {it.title!r}, not {e['title']!r}")
        if it.id not in seen: items.append(it); seen.add(it.id)
    G = spec["group"]
    found = [g for g in gis.groups.search(f'title:"{G["title"]}" AND owner:{me.username}') if g.title == G["title"]]
    grp = found[0] if found else None
    print(f"  group {G['title']!r}: " + (f"already there ({grp.id})" if grp else "will be created" if not a.go else "creating"))
    if grp is None and a.go:
        grp = gis.groups.create(title=G["title"], tags=",".join(G["tags"]), snippet=G["snippet"], access=G["access"])
        print(f"  created {grp.id} (access: {G['access']})")
    have = {i.id for i in grp.content(max_items=1000)} if grp else set()
    rows = []
    for it in items:
        link = f"{spec['mapmakerApp']}&webmap={it.id}" if it.type == "Web Map" else ""
        acc = it.access
        note = "already in the group" if it.id in have else ("will share" if not a.go else "")
        if a.go and it.id not in have:
            try:
                if hasattr(it, "sharing") and hasattr(it.sharing, "groups"):
                    r = it.sharing.groups.add(grp)          # arcgis 2.4 and later
                else:
                    r = it.share(groups=[grp])               # older arcgis: keeps everyone/org as they are
                note = "shared" if r else "NOT shared"
            except Exception as ex:
                note = f"NOT shared: {ex}"
        warn = "  (private: people in the group can't open it)" if acc == "private" else ""
        print(f"  {it.id} {it.type}: {it.title!r} [{it.owner}, {acc}] {note}{warn}")
        rows.append([it.title, it.type, it.id, it.owner, acc, link])
    out = Path(a.list).with_suffix(".links.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["Title", "Type", "Item ID", "Owner", "Access", "MapMaker link"]); w.writerows(rows)
    print(f"  {len(rows)} items; MapMaker links for {sum(1 for r in rows if r[5])} web maps written to {out}")
    if not a.go: print("  check only: nothing changed. Add --go to make the group and share.")


if __name__ == "__main__":
    main()
