# World Wars gallery 1.1: one MapMaker link per world war map, and a Gallery Instant App that shows them.
# Paste this whole file into one ArcGIS Notebook cell in the GIS for Schools organization, signed in as an
# administrator (GIS-4-Schools). Run it with DRY_RUN = True, read the plan, then set DRY_RUN = False and run it again.
#
# What it does:
#   1. For each web map below, makes (or updates) a link item: type Web Mapping Application, whose address is the
#      MapMaker app with &webmap=<id> on the end, so a click opens that map in MapMaker. Title, summary, tags and
#      thumbnail come from the web map ("LAB:" and the version number are taken off the title).
#   2. Finds the group "MapMaker World War 1 and 2" (or makes it), shares the link items to it and, with
#      REMOVE_ORIGINALS, takes the web maps themselves out of it, so the gallery shows only MapMaker links. The web maps
#      stay in "World War 1 and 2 content".
#   3. Makes (or updates) a Gallery Instant App on that group, copying the settings and custom CSS of the MapMaker
#      World Cultures and Geography gallery (989c5af5...), sorted by title.
# Nothing is shared publicly: the links and the app are shared with the organization, like the group (the CShapes
# borders in five of the maps still wait on ETH Zurich's permission). Running it again updates instead of duplicating.
#
# 1.1 (30 Nov 2026): adds the rebuilt empires and mobilization map (b05e5961...), and takes the link to the
#   experimental map it replaces (ff65a32c..., made with another AI model) out of the group. That link item and the
#   web map are kept, not deleted; the web map stays in 'World War 1 and 2 content'.

DRY_RUN = True
REMOVE_ORIGINALS = True

MAPMAKER = "https://www.arcgis.com/apps/instant/atlas/index.html?appid=0cd1cdee853c413a84bfe4b9a6931f0d"
GROUP_TITLE = "MapMaker World War 1 and 2"
APP_TITLE = "World War 1 and 2 maps in MapMaker"
TEMPLATE_GALLERY = "989c5af57a824cb9b3d73ef1a426e6ad"   # MapMaker World Cultures and Geography gallery (public)
GALLERY_TEMPLATE_ID = "062c27e6ed0446a29184269813479fd9"  # the Instant Apps Gallery template it was made from
RAW = "https://raw.githubusercontent.com/jsawle/lessons/main/"
SHARE_WITH = "org"   # "org" now; "public" once ETH Zurich confirms the CShapes licence

# The world war web maps (the "World War 1 and 2 content" group and the two new WWI maps). A picture is used only
# when the web map has no thumbnail of its own.
MAPS = [
    ("df1630edcfcf45b39c123c9171249bf1", None),
    ("51bb0c1ab7ab44b2938d25b5ea6090ca", None),
    ("2808d5c634f040d0b1336a2e9ce63c4d", None),
    ("ffa17ccd8da248c0b96237dcc15a64b5", "resources/assets/screenshots/europe-redrawn-1914-1924-opening.jpg"),
    ("9e5437e2f4174d799ccd65af663b985d", "maps/build/europe-borders-ww2-era-lab/test/jan-1941.jpg"),
    ("eac534f5a87b4209a4b0aacbb9fa70e0", "maps/build/europe-borders-ww2-soviet-lab/test/annexed-jan-1941.jpg"),
    ("7f2606600450480d87a34d1ac6b26b74", None),
    ("c3a661fa52a24cd189ebc7d0227815c7", "resources/assets/screenshots/first-world-war-in-africa.jpg"),
    ("b05e59619e574d0aa56fc6106daa85fc", "maps/build/ww1-empires-mobilization-lab/test/world.jpg"),
]

# Web maps whose MapMaker links come out of the gallery group (the link items are kept, not deleted).
RETIRE = ["ff65a32cb3a7496ab07105b24f4ea30d"]

import json, os, re, tempfile, urllib.request
from arcgis.gis import GIS

gis = GIS("home")
me = gis.users.me
print(f"World Wars gallery 1.1 | signed in as {me.username} ({me.role}) | {'DRY RUN' if DRY_RUN else 'CHANGING THINGS'}")


def share_level(item, level):
    """Set who can see an item: 'org' or 'public' (REST shareItems call, which works in every API version)."""
    r = gis._con.post(f"{gis._portal.resturl}content/users/{item.owner}/items/{item.id}/share",
                      {"everyone": "true" if level == "public" else "false", "org": "true", "f": "json"})
    if r.get("notSharedWith"): print("    NOT shared:", item.title, r)


def leave_group(item, group):
    try:
        item.sharing.groups.remove(group)
    except AttributeError:
        item.unshare(groups=[group])


def join_group(item, group):
    try:
        item.sharing.groups.add(group)
    except AttributeError:
        item.share(groups=[group])


def clean(title):
    t = re.sub(r"^LAB:\s*", "", title)
    return re.sub(r"\s+v\d+(\.\d+)*$", "", t).strip()


def thumb_file(web, picture):
    tmp = tempfile.mkdtemp()
    if web.thumbnail:
        return web.download_thumbnail(tmp)
    if picture:
        path = os.path.join(tmp, os.path.basename(picture))
        urllib.request.urlretrieve(RAW + picture, path)
        return path
    return None


# 1. Link items -------------------------------------------------------------------------------------------------
mine = {i.url: i for i in gis.content.search(f'owner:{me.username} type:"Web Mapping Application"', max_items=500)
        if i.url and "&webmap=" in i.url}
links = []
for wid, picture in MAPS:
    web = gis.content.get(wid)
    if web is None or web.type != "Web Map":
        print(f"  SKIP {wid}: not found or not a web map"); continue
    url = f"{MAPMAKER}&webmap={wid}"
    props = {"title": clean(web.title), "url": url, "type": "Web Mapping Application",
             "snippet": (web.snippet or "")[:250],
             "description": (f"<p>Opens <b>{clean(web.title)}</b> in National Geographic MapMaker.</p>"
                             f"<p>Web map: <a href='https://www.arcgis.com/home/item.html?id={wid}'>{web.title}</a>. "
                             "The map's own page has its sources and credits.</p>"),
             "tags": ",".join(sorted(set([t for t in web.tags if t and '"' not in t and "[" not in t] + ["MapMaker link", "world history"]))),
             "typeKeywords": "Web Map,Map,Online Map,Mapping Site,MapMaker link",
             "accessInformation": web.accessInformation or "", "licenseInfo": web.licenseInfo or ""}
    item = mine.get(url)
    note = "update" if item else "create"
    if web.access != "public":
        note += f" (the web map is {web.access}: people outside the organization can't open it)"
    print(f"  link {note}: {props['title']}")
    if not DRY_RUN:
        thumb = thumb_file(web, picture)
        if item:
            item.update(item_properties=props, thumbnail=thumb)
        else:
            item = gis.content.add(item_properties=props, thumbnail=thumb)
        share_level(item, SHARE_WITH)
        links.append(item)

# 2. Group ------------------------------------------------------------------------------------------------------
found = [g for g in gis.groups.search(f'title:"{GROUP_TITLE}"') if g.title == GROUP_TITLE]
grp = found[0] if found else None
print(f"  group {GROUP_TITLE!r}: " + (f"found {grp.id} (access {grp.access})" if grp else "will be created"))
if grp is None and not DRY_RUN:
    grp = gis.groups.create(title=GROUP_TITLE, tags="MapMaker,world history,First World War,Second World War",
                            snippet="MapMaker links to the world war maps, for the World War 1 and 2 gallery.", access="org")
if grp is not None:
    content = grp.content(max_items=500)
    originals = [i for i in content if i.id in {w for w, _ in MAPS} or i.type in ("Web Map", "Image Service")]
    if REMOVE_ORIGINALS and originals:
        print(f"  take out of the group: {len(originals)} web maps and layers (they stay in 'World War 1 and 2 content')")
        if not DRY_RUN:
            for i in originals:
                leave_group(i, grp)
    in_group = {i.id for i in content}
    for wid in RETIRE:
        old = mine.get(f"{MAPMAKER}&webmap={wid}")
        if old is not None and old.id in in_group:
            print(f"  take out of the group: the link {old.title!r} ({old.id}); the item is kept")
            if not DRY_RUN:
                leave_group(old, grp)
    if not DRY_RUN:
        have = {i.id for i in grp.content(max_items=500)}
        for item in links:
            if item.id not in have:
                join_group(item, grp)
        print(f"  shared {len(links)} links to the group")

# 3. Gallery app ------------------------------------------------------------------------------------------------
template = gis.content.get(TEMPLATE_GALLERY)
values = json.loads(json.dumps(template.get_data()["values"]))
existing = [i for i in gis.content.search(f'owner:{me.username} title:"{APP_TITLE}" type:"Web Mapping Application"')
            if i.title == APP_TITLE]
print(f"  gallery app {APP_TITLE!r}: " + ("update " + existing[0].id if existing else "create"))
if not DRY_RUN:
    values.update({"group": grp.id, "title": APP_TITLE, "sortDefault": "title", "sortOrderDefault": "asc"})
    if isinstance(values.get("draft"), dict):
        values["draft"].update({"group": grp.id, "title": APP_TITLE, "sortDefault": "title", "sortOrderDefault": "asc"})
    data = {"authoringApp": "InstantAppsHomePage", "source": GALLERY_TEMPLATE_ID, "values": values}
    props = {"type": "Web Mapping Application", "title": APP_TITLE,
             "snippet": "The world war maps for MapMaker in one gallery: each card opens its map in MapMaker.",
             "tags": "MapMaker,world history,First World War,Second World War,gallery",
             "typeKeywords": ",".join(template.typeKeywords), "text": json.dumps(data)}
    app = existing[0] if existing else gis.content.add(item_properties=props)
    if existing:
        app.update(item_properties=props)
    app.update(item_properties={"url": f"{gis.url.rstrip('/').replace('/sharing/rest', '')}/apps/instant/gallery/index.html?appid={app.id}"})
    share_level(app, SHARE_WITH)
    print(f"  gallery: {app.url}")
    print(f"  item page: {gis.url}/home/item.html?id={app.id}")

if DRY_RUN:
    print("DRY_RUN: nothing changed. Set DRY_RUN = False and run again.")
