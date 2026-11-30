# WWI data: sources, licences and open checks

## Battles (`battles.json`, data 0.5.0)

- **Facts** (dates, sides, places) come from the sources named in each record: National Army Museum, American Battle Monuments Commission (US federal), The National Archives (UK), 1914-1918-online, London Gazette despatches, newspapers of the time (Papers Past), Western Front Association, SA Military History Society and published research. The full list with links is under `sources` in `battles.json`.
- **Summaries** are written for this layer; nothing is copied from a source.
- **Coordinates** come from GeoNames (CC BY 4.0), so the item credits must name GeoNames.
- **Not used:** Wikipedia or Wikidata, Britannica, CARTO, Google Earth Engine, McMaster trench maps (non-commercial licence) and World History Encyclopedia maps (no derivatives).

### Open checks before this goes beyond the lab

| Record | Issue |
|---|---|
| AF31 Kasama | Sources differ: WFA gives 9 Nov 1918, NAM teachers' notes give 13 Nov. The record spans both |
| AF03, AF06, AF20, AF22, AF25, AF27, AF30, AF35, AF37, AF38, AF39 | Event confirmed; exact days from secondary literature, or month-level only (see `DateCheck`) |
| AF15 Khorab, AF34 Agagia, AF35 Beringia | Place not in GeoNames; plotted at the nearest gazetteer town (see `LocationBasis`) |
| AF37 Volta-Bani War | A region-level point at Dédougou |

Left out: the attack on Namema (June 1916), because its location couldn't be confirmed.

Settled 29 Nov 2026 (data 0.3.0):
- AF10 Naulila, 18 December 1914: 1914-1918-online (Warfare 1914-1918, Portugal) and Luís Barroso, Relações Internacionais 47 (2015), a peer-reviewed article.
- AF36 El Herri, 13 November 1914: Le Matin (Morocco, 2001) gives the day with times of the march and attack; Historical Reflections 46(3) (2020) gives November 1914. The day rests on the newspaper account, which matches the annual 13 November commemoration it reports.

### Changes in data 0.5.0 (30 Nov 2026, from the persona review of the WWI lessons)

- AF21 Chilembwe Rising: the summary says the rising grew from long-standing grievances made worse by wartime demands for labour (The National Archives (UK), Nyasaland in the First World War, which also gives the December 1914 Defence Ordinance and about 180,000 Nyasalanders as military labourers) and that Chilembwe had written in protest at Africans being sent to fight (Rotberg, Harvard Magazine, 2005, quoting his 1914 open letter). Not used: Wikipedia, and secondary pages that quote the letter without a source.
- AF38 Siege of Agadez: the summary says historians count Kaocen's revolt as part of the wider Senussi war (the ProQuest article already cited: "a component part" of the "larger Senussi War"). The core.ac.uk source could not be reopened on 30 Nov to check its wording on the Senussi.
- AF39 Egba uprising: position checked, GeoNames 2352947 Abeokuta (7.156 N, 3.345 E), about 70 km east of the Dahomey border; it looks close to the border only at the whole-Africa scale.

### Changes in data 0.4.0 (29 Nov 2026, from the persona review)

- Three 1918 battles added: the Lys (9-29 April; NAM, 1914-1918-online, Government of Canada battle honours), the Third Battle of the Aisne (27 May - 6 June; NAM, Western Front Association), St Quentin Canal (29 September - 10 October; NAM, ABMC). Plotted at Estaires, Fismes and Bellicourt (GeoNames); each is a representative point for a battle over a wide front.
- East Africa: the German side is now "Germany (Schutztruppe, mostly African askari soldiers)"; Tanga names Indian Expeditionary Force B and the askari (NAM; 1914-1918-online).
- Where1914 and Today: each point's 1914 country or colony comes from the WWI borders 1914 layer by position; one exception set by hand: AF24 Latema Nek falls just inside Kenya on the simplified border but was in German East Africa (now Tanzania). Today names the one country a point is in now where the 1914 area is split today (Togoland points are in Togo, Kamerun points in Cameroon, German East Africa points in Tanzania, Dédougou in Burkina Faso).

## Countries and colonies, August 1914 (`borders-1914.json`, layer ww1-borders-1914 0.2.0)

- **Borders:** CShapes 2.0 (ETH Zurich), the same source as the Europe borders layers, on 4 August 1914; licence CC BY-NC-SA 4.0. Same position as those layers (`maps/data/europe-borders/LICENCE.md`): permission for MapMaker not confirmed, so lab use only.
- **Names in 1914, who ruled each place, today's countries:** written for this layer (CShapes uses today's names), from general knowledge of the period; not yet checked by a historian. Simplified to about 2 km for drawing.
- 0.2.0: every area that reaches into the map's extent is kept whole (0.1.0 cut them at the edge, which drew straight lines across Russia and the Arctic in Map Viewer); Norway and Iceland added.
- `borders_1914.py` 1.1 builds it; it refuses an area without an entry and an entry without an area.

## Empires and mobilization: places and routes (`mobilization.json`, layers ww1-mobilization-places and -routes 0.1.0)

Rebuilt 30 Nov 2026 from the experimental map made with another AI model (GIS-4-Schools `ff65a32c`), whose 31 features were stored inside the web map. Every fact was re-checked against the source named in its record; the source pages were read through web search and fetch on 30 Nov (the workspace can't reach most of them directly).

- **Kept, with corrections:**
  - Cook Islanders served from October 1915, not 1916; they never reached France.
  - The Mauritius Labour Battalion's dates are given as "during the war", because the Mauritius Museums Council panel gives two different dates.
  - The Falklands battle now cites National Records of Scotland. The National WWI Museum's interactive map couldn't be read.
  - Martinique now cites the Académie de la Martinique. The France TV article couldn't be read.
- **Dropped or replaced:**
  - Réunion "served as a naval base for Allied forces" (no source found). Replaced with the general mobilization of 2 August 1914 (Archives départementales de La Réunion) and about 15,000 men called up (Ministère des Armées).
  - The Mémoire des hommes record of one Somali soldier. Replaced with 1914-1918-online, Somalia.
  - The separate points for the convoy ports (Wellington, Albany, Alexandria). The routes carry them.
- **Added:**
  - Chinese Labour Corps (The National Archives, UK)
  - tirailleurs sénégalais (Chemins de mémoire)
  - British West Indies Regiment (The National Archives, UK; Imperial War Museums)
  - Egyptian Labour Corps (Anderson, IJMES 2017; Ruiz, Georgetown)
  - Canada's first contingent (Parks Canada; The National Archives, UK)
  - the first AEF convoy (ABMC; American Legion; 1914-1918-online)
  - the Ottoman mobilization (1914-1918-online)
  - Germany's turnip winter (Deutsches Historisches Museum)
  - the German askari at Abercorn (DHM; CWGC)
- **Dates:** text only (`WhenText`), no date fields. The day-level dates in the old map weren't all in its sources.
- **Positions:**
  - Natural Earth populated places (public domain) for 27 of the 29 places.
  - Neuve-Chapelle uses the battles layer's GeoNames point.
  - Anzac Cove uses the CWGC position of Beach Cemetery, at the south end of the cove.
  - Valcartier is shown at Quebec City, and Hoboken at New York harbor. Each pop-up says what its point stands for.
- **Routes:** simplified lines through named places, drawn for the map. Each `RouteNote` says which stops are documented. A one-off check against Natural Earth land (50 m) on 30 Nov found no sea route crossing land except at ports, the Suez Canal, and the overland legs the notes describe (India to the coast, the Tigris, the rail line across Canada, rail across England).
- **Not used:** Wikipedia, Wikiwand, Britannica, History.com.
- **Open checks:**
  - The Egyptian Labour Corps "used force" rests on Ruiz (Georgetown) and the IJMES abstract; read the IJMES article itself.
  - The Egyptian Labour Corps in France (R14) rests on The Long, Long Trail, a well-sourced private site; find a museum or archive source.
  - The American Legion article is the source for the first sailing from Hoboken on 14 June 1917; ABMC confirms the convoy but not the port.

## 1914 names and rulers for the University of Minnesota borders (`empires-1914.json`)

- **Borders:** University of Minnesota, Historical National Boundaries, 1914 layer (item `85e35d64…`, sublayer 6), built from the Rand McNally New Library Atlas (1914) and Bartholomew's Atlas of Economic Geography (1914). Licence CC BY 3.0 US on the University's item and in its data repository readme. Older catalogue records (GMU, UWM) carry a stricter statement: re-release only with permission. Because of that, the map uses the University's own service as published. Nothing is copied.
- **Names and rulers:** the layer has only `NAME`. `empires-1914.json` gives each of its 201 names a 1914 name, a ruler and a status. These were written for this map from general knowledge of the period and checked against each outline, but not yet checked by a historian. `empires_1914.py` (Empires 1914 lookup 1.0) turns the table into the map's Arcade and refuses to write if the live layer's names and the table differ.
- **Source names corrected:**
  - "Russian Federation" → Russian Empire
  - "Turkey" → Ottoman Empire
  - "Senegal" is the outline of the Gambia
  - "French Guinea" is Portuguese Guinea
  - "French Sudan" covers Algeria and most of French West Africa
  - "Samoa" is German Samoa, and "German Samoa Island" is American Samoa (Tutuila)
  - "US Virgin Islands" → Danish West Indies

  Each correction is shown in the pop-up.
- **Not separated in the source:** Newfoundland (inside Canada), the German lease at Qingdao and the British lease at Weihaiwei (inside China), and the Arabian rulers (one "Central Arabia" area).

## Western Front lines (`western-front-lines.json`, data 0.7.0)

| Line | Shows (time slider) | Source | Rights | Accuracy |
|---|---|---|---|---|
| WFL_1914_09, furthest German advance | 5 to 13 Sep 1914 | Truman Library M1236, solid red ("Extreme limit of the German invasion in 1914") | Public domain (Truman: unrestricted; 1918 publication) | Control-point RMS 2.5 km; worst leave-one-out 7.1 km |
| WFL_1914_1917, front late 1914 to March 1917 | 14 Sep 1914 to 15 Mar 1917 | M1236, dashed blue (after the Marne) from Lens to the Aisne, solid blue elsewhere | as above | as above |
| WFL_1917_1918, front March 1917 to March 1918 | 16 Mar 1917 to 20 Mar 1918 | M1236, solid blue ("Front line, February 1918") | as above | as above; checked against Truman M549 (G-3, GHQ, AEF, front on 21 Mar 1918): median 3.2 km, 90% within 5.4 km |
| WFL_1918_SOMME, furthest German advance on the Somme (dashed) | 21 Mar to 9 May 1918 | M1236, dashed red ("March 1918"); M608 (Map Room 63, GHQ, AEF, May 1920) dates the battle 21 Mar to 6 Apr | Public domain (as M1236) | as M1236; south of Albert, median 2.2 km (90% within 4.1 km) from the 30 March front on M550 |
| WFL_1918_LYS, furthest German advance on the Lys (dashed) | 9 Apr to 19 Jul 1918 | M1236, dashed red, labelled 1918; M608 dates the battle 9 to 27 Apr | Public domain (as M1236) | as M1236; median 4.2 km (90% within 9.6, max 12.1 km) from the 20 July front on M561, the first map in that series to reach Flanders. Near Hazebrouck M561 puts the front up to about 12 km further west; the true line is probably between the two |
| WFL_1918_03_30, front on 30 March 1918 | 30 Mar to 9 Apr 1918 | Truman M550, "Length of front occupied by Belgian, French, British and American forces", March 30, 1918, Map Room, G-3, GHQ, AEF (US annotations on a French base map, 1:600,000) | Public domain (Truman: "can be used freely"; US Army 1918 on a pre-1929 French map) | Control-point RMS 1.8 km (29 towns on M562); worst leave-one-out 5.5 km; each map matched to M562 by SIFT, RMS under 0.71 px |
| WFL_1918_04_10 | 10 to 19 Apr 1918 | M551, April 10, 1918 | as above | as above |
| WFL_1918_04_20 | 20 to 29 Apr 1918 | M552, April 20, 1918 | as above | as above |
| WFL_1918_04_30 | 30 Apr to 9 May 1918 | M553, April 30, 1918 | as above | as above |
| WFL_1918_05_10 | 10 to 19 May 1918 | M554, May 10, 1918 | as above | as above |
| WFL_1918_05_20 | 20 to 29 May 1918 | M555, May 20, 1918 | as above | as above |
| WFL_1918_05_30 | 30 May to 9 Jun 1918 | M556, May 30, 1918 | as above | as above |
| WFL_1918_06_10, front on 10 June 1918 | 10 to 19 Jun 1918 | Truman M557, "Length of front occupied by Belgian, French, British and American forces", June 10, 1918, Map Room, G-3, GHQ, AEF (US annotations on a French base map, 1:600,000) | Public domain (Truman: "can be used freely"; US Army 1918 on a pre-1929 French map) | Control-point RMS 1.8 km (29 towns on M562); worst leave-one-out 5.5 km; each map matched to M562 by SIFT, RMS under 0.6 px |
| WFL_1918_06_20 | 20 to 27 Jun 1918 | M558, June 20, 1918 | as above | as above |
| WFL_1918_06_28 | 28 Jun to 9 Jul 1918 | M559, June 28, 1918 | as above | as above |
| WFL_1918_07_10 | 10 to 19 Jul 1918 | M560, July 10, 1918 | as above | as above |
| WFL_1918_07_20 | 20 to 29 Jul 1918 | M561, July 20, 1918 | as above | as above |
| WFL_1918_07_30 | 30 Jul to 19 Aug 1918 | M562, July 30, 1918 (the control-point map) | as above | as above |
| WFL_1918_08_20 | 20 Aug to 9 Sep 1918 | M564, August 20, 1918 | as above | as above |
| WFL_1918_09_10 | 10 to 19 Sep 1918 | M566, September 10, 1918 | as above | as above |
| WFL_1918_09_20 | 20 to 29 Sep 1918 | M567, September 20, 1918 | as above | as above |
| WFL_1918_09_30 | 30 Sep to 9 Oct 1918 | M568, September 30, 1918 | as above | as above |
| WFL_1918_10_10 | 10 to 19 Oct 1918 | M569, October 10, 1918 | as above | as above |
| WFL_1918_10_20 | 20 to 29 Oct 1918 | M570, October 20, 1918 | as above | as above |
| WFL_1918_10_30 | 30 Oct to 10 Nov 1918 | M571, October 30, 1918 | as above | as above |
| WFL_1918_11_11, the Armistice | 11 Nov 1918 | Order of Battle on Western Front, 11 A.M., Nov. 11, 1918, G-3, GHQ, AEF. LOC g5701s.ct004277 | US government work: public domain in the US | Control-point RMS 3.6 km; worst leave-one-out about 11 km |

M1236: "The Western Theatre of the European War", 1918 edition, Prof. B. Barrecchia, Société Editrice Géographique, Paris, 1:500,000. Image: https://www.trumanlibrary.gov/sites/default/files/maps/M1236.jpg (the M608 and M549 record pages are no longer on the Truman site, but their images are, at the same address with M608.jpg and M549.jpg).

Dates: the switch from WFL_1914_1917 to WFL_1917_1918 is 16 March 1917, when the main withdrawal to the Hindenburg Line began (1914-1918-online, Operation Alberich, IWM map caption). The National Army Museum gives the whole retreat as 23 February to 5 April 1917.

Known limits:
- WFL_1914_09: the source's line runs off its western edge north-east of Paris, so the part to the sea isn't shown. Around Verdun the source line also takes in the 1916 advance.
- WFL_1914_1917: near Ypres the source shows only the later line, so this line runs about 10 km east of Ypres (the 1917 Passchendaele gains), where the 1915–16 front was 3 to 4 km away. Ypres 1915, Verdun 1916 and Somme 1916 changes are not shown.
- WFL_1917_1918: for spring to December 1917 it is approximate; Arras, Messines, Passchendaele and Cambrai moved parts of it.
- 1918 series (M550 to M571): each map's date is handwritten on it and read from there; M551, M555, M556, M557, M559 to M562, M564, M566 and M571 also match the Truman catalogue. Each line shows from its map's date to the day before the next map used. M563 and M565 are not used (probably 10 and 30 August; not checked).
- 1918 series coverage: M550 starts near Albert and stops in Lorraine east of Nancy; M551 to M553 start near Montdidier, so the Somme bulge and the Lys (April 1918) are not shown; M554 to M556 and M558 start near Albert; M557 and M559 stop near Albert and M560 just west of Château-Thierry (the front north of there is missing); M566 and M567 stop west of Cambrai, M568 at Cambrai, M569 just north of Cambrai and M570 south-west of Valenciennes; M561, M564 and M568 stop in the Vosges short of the Swiss border; M571 stops east of the Moselle. M561, M562 and M564 start near Diksmuide, so only the last stretch to the sea is missing. Each line's Description says so.
- 1918 series check: where the front did not move between February and September 1918 (Champagne, Lorraine, Vosges), each line is within a median 1.4 to 2.0 km of WFL_1917_1918 (90% within 2.7 to 4.7 km; max 6.4 km). M567 to M571 are within a median 0.9 to 2.4 km of the Armistice line in the Woëvre, where the front did not move after 16 September.
- 1918 series: the front line is the black ink; the coloured bands show which army held each sector (not used).
- The Somme bulge and the Lys, which M551 to M553 leave out, are covered by the two dashed furthest-advance lines from M1236 (`trace_m1236.py` 1.1). Each shows its final limit for the whole of its window, including the days before the Germans reached it.
- M552 has a separate scrap of line in its top-left corner (British sector near Albert); the trace starts at the main line (`trace_truman_1918.py` 1.2 start hint).

`trace_armistice.py` (1.0), `trace_m1236.py` (1.1) and `trace_truman_1918.py` (1.2) re-trace the lines from the source images and reproduce the stored coordinates. The 1918 series images: https://www.trumanlibrary.gov/sites/default/files/maps/M557.jpg (and M550 to M562, M564, M566 to M571); their record pages are not on the Truman site.
