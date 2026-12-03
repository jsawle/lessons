# Review 1.0: "World War 1 and 2 content" group, for focused lessons (30 November 2026)

Group `6c95d6f9af124a4b8ed702eacb51b1f2` (owner GIS-4-Schools, public), 7 items, plus the two new First World War maps that
are not in it yet. Checked: item metadata, layers, sources and reuse terms, and that the MapMaker app opens a map from
`&webmap=<id>` (tested with the all-dates map, `c3a661fa…`: the app loaded it, with its layers and title).

## The items

| Item | What it is | Source and reuse | Gaps |
|---|---|---|---|
| `df1630ed…` 1915 and 1920 National Geographic map of Europe… (web map) | Two scanned maps as tiled image layers on Topographic: NatGeo *Map of Europe and adjoining portions of Africa and Asia* 1915 (`22d56dce…`) and the 1920 edition (`5dc61886…`) | 1915: Stanford Libraries `yp348rw3862`, Public Domain Mark 1.0, no restrictions on use. 1920: Library of Congress `g5700.ct004275`; the LoC page could not be reached (Cloudflare check), so its rights statement is **not checked**; it was published in 1920, so it is out of US copyright by date | No summary, description, tags, credits or licence. Layer names are file names (`Europe_1915_NatGeo_Stanford_yp348rw3862`), which students see in the layer list and legend |
| `51bb0c1a…` 1915 National Geographic map… (web map) | The 1915 layer only | as above | Same gaps. Duplicates half of `df1630ed…`; worth keeping only if a lesson needs the 1915 map alone |
| `22d56dce…` Europe_1915_NatGeo_Stanford_yp348rw3862_WebMercator (image service) | The 1915 scan as a layer | as above | No metadata. A layer, not a map: no MapMaker link. Teachers browsing the group may not know what to do with it |
| `2808d5c6…` Somme Battlefield map (web map) | British War Office (GSGS) *Map of the Somme area*, 1:40,000, Edition 2, published December 1916, as one tiled image layer on Topographic | National Library of Scotland map `101723165`, re-use CC-BY (NLS): **the credit is required and missing** | No summary, description, tags, credits or licence. Layer name is a file name (`somme_101723165_highres_auto_lambert93`). Opacity 1, so the modern map underneath can't be seen until a student finds transparency |
| `ffa17ccd…` LAB: Europe's borders in the First World War era, 1914 to 1924 v0.3.1 | Pipeline borders map, time slider | CShapes 2.0, CC BY-NC-SA; ETH permission pending | Metadata complete. "LAB" title |
| `9e5437e2…` LAB: Europe's borders in the Second World War era, 1938 to 1947 v0.3.1 | Pipeline borders map, time slider | as above | Is this still needed beside `eac534f5…`? |
| `eac534f5…` LAB: … Second World War era, with Soviet annexations, 1938 to 1947 v0.4 | Pipeline borders map, time slider | as above | as above |
| `7f260660…` LAB: First World War fighting, Western Front and Africa, 1914 to 1918 v0.10 *(not in the group)* | Time map: fighting by month, the Western Front, 1914 borders | battles and lines: our sources; borders as above | Open items in `review/ww1-maps-2026-11-29.md` |
| `c3a661fa…` LAB: First World War fronts and fighting by date… v0.2 *(not in the group)* | All-dates map: fronts and fighting coloured by year | as above | Opens at the whole-map view (open item) |

## Focused lessons: options

One map, one question each. These are ideas a teacher could pick from, not a sequence.

1. **Where was the First World War fought?** (`c3a661fa…`) Students compare the fighting in Africa with the Western Front: how many places, which years, who fought. Pairs with the "Today" field in the pop-ups.
2. **How far did the front move?** (`7f260660…`) Students move the time slider through 1914 and then 1918 and describe when the line moved fast and when it barely moved. The German spring offensives of 1918 show the biggest change.
3. **The Somme from a 1916 map** (`2808d5c6…`) The map is dated December 1916, after the battle ended in November, so it shows where the line was left. Students turn the transparency down and find the villages, woods and roads that are still there today. Pairs with the 1916 front line and the Somme battle in `7f260660…`.
4. **Europe redrawn, 1915 and 1920** (`df1630ed…`) Students switch between the two maps and list the countries that appear or vanish (Poland, Czechoslovakia, the Kingdom of the Serbs, Croats and Slovenes, the Baltic states; Austria-Hungary broken up).
5. **Two sources for one border** (`df1630ed…` with `ffa17ccd…`) Students compare the 1920 National Geographic map with the 1920 borders in the data map and ask why they might differ: a map printed in the USA in 1920 against a dataset built by researchers a century later.
6. **Borders in the Second World War** (`eac534f5…`) Students move the slider from 1938 to 1947 and record which countries lost or gained land, and when.

## Fixes that would make the non-pipeline maps lesson-ready

1. **Somme map: add the NLS credit** (required by CC-BY): "Map of the Somme area, 1:40,000, Edition 2, War Office (GSGS), December 1916. Reproduced with the permission of the National Library of Scotland, CC-BY." Same in the layer's credits so it shows in the attribution bar.
2. **Rename the layers** to plain names: "National Geographic map, 1915", "National Geographic map, 1920", "British trench map, December 1916".
3. **Add a summary, description, tags and licence** to all four GIS-4-Schools items. The description doubles as the text alternative for the scanned map (US accessibility): what the map shows, its date and who made it.
4. **Set the Somme layer's opacity** to about 70% so the modern map shows through, or leave it at 100% if the lesson starts with the 1916 map alone.
5. **Check the 1920 map's LoC rights statement** by hand (the page blocked the automated check).
6. **Decide whether the 1915-only map and the image service belong** in a teaching group, and whether both Second World War border maps are needed.

## Licence note for the new group

Five of the maps carry CShapes borders (CC BY-NC-SA, ETH permission pending). The group list therefore sets the new
group to **organisation only**; the items themselves are already public, so the MapMaker links work for anyone. Make the
group public once ETH replies.
