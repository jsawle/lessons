# Map specs

A map spec describes one web map in plain JSON: its item details, basemap, opening view, bookmarks and layers, with each layer's symbols, labels, pop-up and visible range, plus the checks a student's steps must pass. The same spec, builder, test and publish script work for any subject.

| Step | Tool | Where it runs | What it does |
|---|---|---|---|
| 1. Write | `maps/specs/<id>.json` (Map spec 1.0) | here | Describe the map; `checks` lists what students do and must see |
| 2. Build | `python3 maps/tools/build_map.py maps/specs/<id>.json` (Map builder 1.7) | anywhere | Checks the spec against its lesson, the layers' fields and the basemap (no CARTO, public sources); writes `maps/build/<id>/webmap.json`, `item.json`, `report.json` |
| 2a. Preview | `python3 maps/tools/preview_map.py maps/specs/<id>.json` (Map preview 1.0) | anywhere | For a spec whose new data isn't published yet (`"source": {"itemId": "PENDING", "url": "PENDING", "pending": "<data spec>"}`): builds it with that data placed in the map, in `maps/build/<id>-preview/`, so Map test can test it before anything is published. It can't be published |
| 3. Test | `node maps/tools/test_map.mjs maps/build/<id> --checker <mapchecker>/index.html` (Map test 1.0) | anywhere with Chromium | Draws the build with the Maps SDK 4.34 in US Central time, runs every check, flags long decimals and dates with times, runs the MapMaker Web Map Auditor; records a pass in `report.json` |
| 4. Publish | `python maps/tools/publish_map.py maps/build/<id> --profile NAME [--go]` (Map publish 1.2) | your computer, signed in by you | Dry run first; refuses a changed or untested build or the wrong organization; creates the item in the spec's folder (or `--update` replaces it, with a backup); never shares; reads the item back to check it |
| 5. Release | ArcGIS Online | you | Look at it in Map Viewer and the Atlas app, then share it |

## The spec

```jsonc
{
  "format": "Map spec 1.0",
  "id": "presidential-elections-1796-1800",       // file name and build folder
  "version": "1.0.0",                              // this map's version; bump it on every change
  "lesson": "resources/lessons/<id>.json",         // optional: the builder checks layer names, start visibility and bookmarks against it
  "item": {"title", "snippet", "description", "tags", "credits", "license"},
  "basemap": {"title", "layers": [{"type": "tile" | "vectorTile", "title", "itemId", "url" | "styleUrl", "blendMode"?, "reference"?}]},  // reference: true draws the layer above the map's own layers (labels)
  "view": {"extent": [west, south, east, north]},  // degrees
  "bookmarks": [{"name", "extent": [west, south, east, north]}],
  "layers": [                                      // top of the layer list first
    {"title", "source": {"itemId", "url"}, "visible", "filter"?, "visibleRange"?: {"minScale", "maxScale"},
     "symbol": {"type": "marker" | "line" | "fill" | "pieChart" | "raw", ...},
     "labels"?: {"expression", "placement", "font", "color", "halo", "overlap"?},
     "popup": {"title", "html", "fields"?: {"Field": {"places": 1}}, "expressions"?: {"name": {"title", "arcade"}}} | "popupOff": true}
  ],
  "checks": [{"name", "question", "do": {bookmark, on, off, goTo, legend, open, click}, "expect": {popupHas, legendHas, drawnAtScale, hiddenAtScale}}],
  "publish": {"org", "orgLabel", "folder", "thumbnail"}
}
```

Maps that build up over time open with only the first layer on (`"visible": false` on the rest), and their `checks` follow each reveal in order, so the lesson can ask students to notice, predict, reveal and then ask why (see `maps/plan/age-of-jackson.md`, "How students meet each map"). The layer list's order is the legend's order.

Pop-up links: write them the way ArcGIS Online stores them, `<a href='{Url}' target='_blank' rel='nofollow ugc noopener noreferrer'>`, or Map publish's read-back will differ. The sanitizer also removes `<small>`. Map builder 1.7 warns about both.

Colours are `#RRGGBB` or `#RRGGBBAA`. `"symbol": {"type": "raw", "renderer": {...}}` takes any ArcGIS renderer as it is. Date fields go in pop-ups through Arcade (`Text(ChangeTimeZone($feature.Date, 'UTC'), 'MMMM D, Y')`), so they read the same in every time zone; the builder warns otherwise.

## Signing in on your computer

The publish script never takes a password. Set up a sign-in once, in a terminal, as the account you publish with (for the pilot, a GIS-4-Schools user):

```
pip install arcgis
python -c "from arcgis.gis import GIS; GIS('https://www.arcgis.com', 'YOUR_USERNAME', profile='gis4schools')"
```

It asks for the password and keeps it in Keychain (Mac) or Credential Manager (Windows). After that, `--profile gis4schools` uses it. On Windows with ArcGIS Pro signed in and running, `--pro` uses Pro's sign-in instead. This works for ArcGIS accounts with a username and password; an account that signs in through an organization's single sign-on needs the OAuth route instead (an application registered in the organization).

## Specs

| Spec | Version | Lesson | Notes |
|---|---|---|---|
| `presidential-elections-1796-1800.json` | 1.0.0 | Presidential Elections, 1796 and 1800 | Pilot: the lesson's map with fixes B8 and B9 and 10 pt case labels. Published private 28 Oct (2ba7a7dc315a4d65a3f4b4cb879e4e2a) with Map publish 1.0, whose read-back flagged whole-number floats; 1.1 compares those by value |
| `land-cessions-1784-1894.json` | 0.5.1 (published 11 Nov) | `resources/lessons/land-cessions-1784-1894.json` (draft 0.3.0) | Published private 30 Oct (fd8f742aec1c4a8a9648cd20dafffe11); opens on cessions before 1830 so students reveal the later periods; read-back matches |
| `election-1828-right-to-vote.json` | 0.7.0 (published 11 Nov) | `resources/lessons/election-1828-right-to-vote.json` (draft 0.2.0) | Data: election-1828 1.1.0 (edb62b919c9a44bca6be425bcf047d38, public), built with Data publish 1.0; published private 30 Oct (1bd912453059450dac83074ea42e5424; a duplicate from a second run was deleted; Map publish 1.2 now refuses that), updated to 0.3.0 and then to 0.4.0 on 3 Nov, read-back matches |
| `civil-war-1863.json` | 0.1.1 (published 11 Nov) | `resources/lessons/civil-war-battlefields.json` (draft 0.8.0) | Data: civil-war-1863 0.2.0 (e28b1b1b617c47bd9ca3c0baa628186c, public). Item a93738b1850a48308dc797a1cc8352be, private, read-back matches. Plan: `maps/plan/replacement-maps.md` |
| `slavery-1850.json` | 0.1.0 (published 11 Nov) | `resources/lessons/us-slavery-and-slave-trade-1850.json` (draft 0.9.0) | Data: slavery-1850-states 0.2.0 (0fbb64de0f874d349b12da7ff37ded9e) and routes 0.2.0 (2ed6e68901a141b8908a1350461b9fb4), public. Item cbee648b1f43455daae038b4bc64d6f4, private, read-back matches. Plan: `maps/plan/replacement-maps.md` |
| `europe-borders-1914-1947.json` | 0.1.0 (published 19 Nov) | none yet | Data: europe-1914, -1925, -1938, -1947 0.3.0, public in the sandbox since 19 Nov (ids in `maps/plan/europe-borders.md`). Built from CShapes 2.0, licence CC BY-NC-SA 4.0, permission pending: `maps/data/europe-borders/LICENCE.md`. Item 54918986a3b44053a777d6c4b609b98a, private, read-back matches. Map test 10 of 10; Map checker and persona review not yet run |
| `europe-borders-through-time-lab.json` | 0.2.0 (built, not published; superseded by the two era maps below) | none: lab map | Tests the time slider. Data: europe-borders-timeline 0.1.0 (item 3d3baeaaca124de3bdb223281eb0c13c, public in the sandbox since 19 Nov). Same licence position as the map above. and europe-borders-changes 0.1.0 (item d41979c819334fe99199fe4530657fcf, public since 19 Nov). Map test 11 of 11 with SDK 5.2 (4.34 ignores time fields set in the map) |
| `europe-borders-ww1-era-lab.json` | 0.2.0 (built, not published) | none: lab map | The time slider for 1914 to 1924 only, stepping three months; same two data layers, filtered to the era. Map test 8 of 8 with SDK 5.2 |
| `europe-borders-ww2-era-lab.json` | 0.2.0 (built, not published) | none: lab map | The time slider for 1938 to 1947 only, stepping three months; same two data layers, filtered to the era. Map test 5 of 5 with SDK 5.2 |
| `ww1-battles-fronts-lab.json` | 0.14.0 (built 4 Dec: the 1914 countries and colonies coloured by empire, the same University of Minnesota layer and Empires 1914 lookup as `ww1-empires-mobilization-lab`, in place of the grey CShapes borders, so the map no longer needs ETH Zurich's permission; title v0.14; Map test 19 of 19 with SDK 5.2; the Armistice line now measures about 100 miles in Belgium, 185 in France and 55 in Germany on these borders, against 100, 178 and 65 on CShapes) 0.13.0 (built 30 Nov: battles data 0.5.0 (risings linked to the war), title v0.13; Map test 18 of 18; not yet published. 0.12.0 published 30 Nov. 0.12.0 (built 30 Nov: Towns layer added (ww1-towns 0.1.0), title v0.12; Map test 18 of 18; not yet published. 0.11.0 published 30 Nov, read-back matches. 0.11.0 (built 30 Nov: the six bookmarks named with a month removed, because the Atlas app moves the map but not the slider for them (checked in the app 30 Nov); item description says how to move the slider in MapMaker; Map test 17 of 17; not yet published. 0.10.1 (built 30 Nov: 1914 borders 0.2.0, kept whole, no cut-off edges; Map test 18 of 18; not yet published. 0.10.0 published 30 Nov, read-back matches: 1914 borders layer, 1914 and present-day places in pop-ups, short line summaries, six key-month bookmarks with time, data battles 0.4.0 and lines 0.7.0; Map test 18 of 18. 0.9.0 published as `7f2606600450480d87a34d1ac6b26b74`, public) | none: lab map | WWI fighting, Western Front and Africa, a month at a time, with the Western Front moving: Sep 1914 limit, 1914-17, 1917-18, twenty dated 1918 fronts from Truman M550 to M571, the Somme and Lys advances of spring 1918, the Armistice. Data: ww1-battles 0.3.0 (`3efe1350…`) and ww1-western-front-lines 0.6.0 (`111f25c4…`), both public. Map test 15 of 15 with SDK 5.2. Plan: `maps/plan/ww1-battles-fronts.md` |
| `ww1-fronts-fighting-overview-lab.json` | 0.4.0 (built 30 Nov: battles data 0.5.0, title v0.4; Map test 12 of 12; not yet published. 0.3.1 published 30 Nov.) 0.3.1 (title v0.3; not yet published. 0.3.0 published 30 Nov, read-back matches.) 0.3.0 (built 30 Nov: the year added to every fighting label (for example Battle of Tanga, 1914), so the year can be read without telling the colours apart; Map test 12 of 12; not yet published. 0.2.1 (built 30 Nov: 1914 borders 0.2.0; Map test 12 of 12; not yet published. 0.2.0 published 30 Nov, read-back matches: 1914 borders layer, places and short summaries in pop-ups, three 1918 battles; Map test 12 of 12. 0.1.0 published as `c3a661fa52a24cd189ebc7d0227815c7`, public) | none: lab map | No time slider: four stages of the Western Front and every fighting at once, colour = year (1914 blue, 1915 sky blue, 1916 gold, 1917 grey, 1918 red, Armistice black; checked under colour vision deficiency); solid front lines, dashed furthest advances; risings as diamonds. Same data as the time-slider map. Map test 11 of 11 with SDK 5.2; persona review 29 Nov |
| `ww1-empires-mobilization-lab.json` | 0.4.0 (built 30 Nov with the published data: ww1-mobilization-places 0.2.0 `73f2eb6a2ef548c99cd2204a2d3410d6` and -routes 0.2.0 `04d8773348ba48c0b88b894cbe4f1f00`, both public; three source checks closed, six places and three routes for South Africa, Russia and Italy, the SS Mendi labelled below its point; Map test 19 of 19 with SDK 5.2 on the preview and on the build; to be published over the same item with `--update`) 0.3.0 (built 30 Nov after the persona review `review/ww1-empires-2026-11-30.md`: the 45 largest outlines named from the region views, atlas colours with lightness set for red-green colour vision deficiency, plain words in pop-ups, legend 'Who ruled it in 1914', title v0.3; Map test 14 of 14; published 30 Nov over the same item (`--update`), read-back matches, still public; in the World Wars gallery since 30 Nov (World Wars gallery 1.1, link shared with the organization).) 0.2.0 (built 30 Nov: traditional atlas colours (British pink, French blue, German brown, Russian green, Ottoman yellow, Austria-Hungary orange, Japanese violet), title v0.2; Map test 13 of 13; published 30 Nov over the same item (`--update`), read-back matches, still public.) 0.1.0 (built 30 Nov with the published data: ww1-mobilization-places 0.1.0 `da4a22f29a4b408fb5f371c98a6a1e26` and -routes 0.1.0 `68c02e7a4fec4bb5b085c49712236ed5`, both public; Gallipoli, Réunion and London labelled on the left; Map test 13 of 13 with SDK 5.2. Published 30 Nov as `b05e59619e574d0aa56fc6106daa85fc`, public; checked against the build: same layers, renderers, pop-ups and 8 bookmarks) | none: lab map | Rebuild of the experimental map made with another AI model (`ff65a32c`): the world in 1914 coloured by empire (University of Minnesota 1914 borders, used from the University's service, names corrected by `maps/data/ww1/empires_1914.py`), 35 places and 19 routes (ww1-mobilization-places and -routes 0.2.0, `maps/data/ww1/mobilization.py`). For AP World History 7.3 (KC-6.2.IV.A.i) and California HSS-10.5.4. Sources and open checks: `maps/data/ww1/SOURCES.md` |
