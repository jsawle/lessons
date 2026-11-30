# First World War lessons: curriculum review and lesson set (30 November 2026)

What US world history standards ask about the First World War, where the WWI maps answer it, the four lessons that use them, and what is still missing. Standards were read on the state or framework pages on 30 November 2026 except where marked.

## What the standards ask

| Framework | WWI standard (wording abridged) | What a map can do |
|---|---|---|
| C3 | D2.His.1, 2, 10, 11 (9-12): context; change and continuity; limits of evidence; usefulness of sources by maker, date, audience and purpose | Every lesson; the Somme map is a source in its own right |
| California HSS-10.5.2 | Principal theaters, major turning points, geographic factors (topography, waterways, distance, climate) | Western Front over time; Africa as a theater |
| California HSS-10.5.3 | How the Russian Revolution and US entry affected the course and outcome | The spring 1918 offensives and the American battles of 1918 |
| California HSS-10.5.4 | Nature and human cost of the war, including how colonial peoples contributed | Africa: who fought, carriers, risings |
| California HSS-10.6.2 | Effects of the treaties on the borders of Europe and the Middle East | Europe Redrawn (existing lesson) |
| Texas 113.42(b)(10)(B) and (C) | Total war, trench warfare, modern technology, high casualties; Versailles, boundaries, mandates | Somme trench map; Europe Redrawn |
| Florida SS.912.W.7.2 and 7.3 | Changing nature of warfare (trench warfare, destruction of landscape); effects, including the end of four empires | Somme; Western Front; Europe Redrawn |
| New York 10.5a and 10.5b | Imperialism and alliances led to world war; technology increased damage and casualties | Africa (imperialism); Somme (casualties) |
| Virginia WHII.8.b and 8.c (2023) | Changes to modern warfare used in battles on the Eastern and Western fronts; major battles including Gallipoli, Marne, Meuse-Argonne, Somme and Verdun | Western Front; Somme |
| AP World History: Modern, Topic 7.3 (Learning Objective C) | First total war; mobilizing populations in the home countries and the colonies (KC-6.2.IV.A.i); new military technology and increased casualties (KC-6.1.III.C.i) | Africa; Somme |

Sources: California Department of Education standards pages HSS-10.5.1 to 10.5.4; CPALMS SS.912.W.7.1 to 7.3; TEA 113.42(b)(10) as listed by ClassAce; NYSED framework 10.5 as listed by ClassAce and school sites; C3 Framework Dimension 2 (Appalachian State copy); Virginia WHII.8 read on the Virginia Department of Education's copy of the April 2023 standards (doe.virginia.gov document 44219, marked as not yet edited for final publication; a secondary listing has "exemplified in" for "used in" in 8.b); AP read in the AP World History: Modern Course and Exam Description (apcentral.collegeboard.org), Topic 7.3.

## The lesson set

| Lesson | Map | Standards it serves | Status |
|---|---|---|---|
| Europe Redrawn, 1914–1924 (`europe-redrawn-1914-1924`) | WWI-era borders (`ffa17ccd…`), time slider | CA 10.6.2, FL W.7.3, TX (b)(10)(C) | draft 0.1.0, 19 Nov |
| Stalemate and Breakthrough: The Western Front, 1914–1918 (`western-front-1914-1918`) | WWI fighting, time slider (`7f260660…`) | CA 10.5.2, 10.5.3; TX (b)(10)(B); FL W.7.2; VA WHII.8.c | draft 0.1.0, 30 Nov |
| A World War: Fighting in Africa, 1914–1918 (`first-world-war-in-africa`) | WWI fronts and fighting by date (`c3a661fa…`) | CA 10.5.4, 10.5.2; NY 10.5a | draft 0.1.0, 30 Nov |
| The Somme, 1916: Reading a Trench Map (`somme-1916-trench-map`) | Somme 1916 scan (`2808d5c6…`), after `maps/fixes/somme_trench_map.py` | C3 His.10, His.11; TX (b)(10)(B); FL W.7.2; NY 10.5b; VA WHII.8.c | draft 0.1.0, 30 Nov |

Taught in order they make a short unit: where the war was fought (Western Front, Africa), what fighting was like (Somme), what it changed (Europe Redrawn). Each stands alone.

## Checked in the Atlas app (30 November 2026)

- `&webmap=<id>` on the MapMaker app's address opens that map.
- The time bar shows its start and end dates but not the date it is on, so lessons give a month mark, a number of steps and a check. Screen readers do read the date.
- Bookmarks move the map but not the time slider, so dated bookmarks mislead; map 0.11.0 removes them.
- Closing the time bar (clock button) shows every month at once.

## Map for a fifth lesson: empires and mobilization (30 November 2026)

`maps/specs/ww1-empires-mobilization-lab.json` 0.1.0 rebuilds the experimental map made with another AI model (`ff65a32c`). It covers the standards the four lessons only reach through Africa: AP World History Topic 7.3 (KC-6.2.IV.A.i, mobilizing the colonies), California HSS-10.5.4 (how colonial peoples contributed) and 10.5.2 (theaters beyond Europe), New York 10.5a (imperialism), and Virginia WHII.8.c (Gallipoli, as a point and a route). The empires are coloured; the stories include the Central Powers (German askari, the Ottoman mobilization, Germany's turnip winter) as well as the Allies. Map 0.4.0 (data 0.2.0) adds South Africa (German South West Africa, the Native Labour Corps, the SS Mendi), Russia (mobilization, workers from Turkestan, the 1916 revolt in Central Asia) and Italy's entry. Lesson: Empires at War: Mobilizing the World, 1914–1918 (`empires-and-mobilization-1914-1918`), draft 0.1.2, 30 Nov, persona-reviewed (`review/empires-lesson-2026-11-30.md`). Sources and open checks: `maps/data/ww1/SOURCES.md`.

## Not covered yet (would need new data)

- The Eastern Front, Italy, Gallipoli and the Middle East (VA WHII.8.c names Gallipoli; CA 10.6.2 names the Middle East). The WWI plan lists these as later work.
- The mandate system (TX (b)(10)(C)): a 1920s mandates layer would extend Europe Redrawn to the Middle East and Africa.
- The Armenian Genocide (CA 10.5.5, FL W.7.3) is in the standards; a map lesson on it needs care and its own sources, and is not proposed here.

A possible fifth lesson from content already in the group: the 1915 and 1920 National Geographic maps (`df1630ed…`) as sources, compared with the CShapes borders in Europe Redrawn. It needs the metadata fixes in `review/ww-group-content-2026-11-30.md` first.
