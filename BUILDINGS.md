# Building brief (both factions)

Read `BRIEF.md` first (workflow, rules, style, kit); it holds except where changed here. Then read `kit.py`, `shipkit.py`, `bldkit.py` (curved plates, plinths, tanks, cores, claws, domes, pipes) and the two finished buildings that set the standard: `fedfissionpowerplant.py`, `lozfissionpowerplant.py` with `out/fedfissionpowerplant_sheet.png`, `out/lozfissionpowerplant_sheet.png`.
Originals: contact sheet `out/bld_o.png` (short names), single `out/ob_<short>_a.png`, `_t.png`, pieces and sizes in `bld_trees.txt`, models `ref/b_<short>.s3o`.
Faction family to match: `out/fedcrusader_sheet.png` (Fed), `out/lozenforcer_sheet.png` (Loz).

The user's words: "remodel the economy buildings, defenses, etc. Much of these are shared and I don't have examples, so use your best judgement, but I would like for each faction to have all of it's own models". They love what is done so far: futuristic, bold, recognisable from straight above.

## Faction look
- **Fed** (`palette=FED`): a nest of birds of prey. Round or lobed plinths, feathered wing plates that rise like petals, beak prows, light and open. Sand, slate, burnt orange ('amber').
- **Loz** (standard cool grey palette, no palette key): a hive of insects. Hexagons, carapace domes, ribs, claw feet gripping the ground, pincers. Heavy and low.
- The same building on the other side is made by another worker. Never look alike: a player must see from above both WHAT it is and WHOSE it is.
- What it is: energy = glowing core/plasma; storage = tanks, silos, cells; supply = crates, landing pads, barracks-like blocks; metal = drills, ore, hot orange; converter = energy in, metal out; research = dish, scanner, purple; cloak = purple/dark sphere with antennae; shield = cyan/blue ball; heal = green; factories = open yard with nano arms. Tiers of one family must grow clearly (more cells, taller, richer), not just scale.

## Rules for buildings
- Geometry in ELMOS, `finish(base,D,SC)` at the end scales it. SC about .42 for footprints up to 6, .6 up to 9, .9 for 11-17, so that panel lines suit the size; when a part looks blank or noisy change SC. Sheet 1024 for footprints up to 6, 2048 above. Triangles: under 4000 small, 8000 medium, 14000 large.
- y 0 is the ground. Let foundations go about 1 elmo below 0 only if needed. The plan must stay inside footprint x 16 elmos (one footprint cell is 16 elmos; width close to the original, 85-105 %) (the footprint number is in your task); a claw or cable may stick out 2 elmos. Height within -20 % / +35 % of the original unless your task says otherwise.
- NEW piece tree; check.py will say DIFFERENT, use only its sizes (`python3 check.py <name> ref/b_<short>.s3o`). Names: `base` root; empty `sfxpoint1` (more: `sfxpoint2`..) where the effect appears; free names for moving parts (`ring1`, `ball`, `arm1`..) with the origin on their true axis. Moving parts must clear everything through their whole movement (check it yourself: a thing spinning round y needs a free ring).
- Guns: `turretN` (yaw) > `barrelN` (pitch) > optional `slideN` (recoils along -z; flares inside) and `spinN` (gatling barrels, about own z; flares NOT inside) > `flareN` or `flareN_1`,`flareN_2` (empty, just past the muzzle); several barrels one at a time: `slideN_1`.. / `spinN_1`.. matching the flares. Turret pivot and muzzle within about 4 elmos of the original heights and offsets. 360 degrees clear: `python3 clear.py <name> 0 30` (anti-air `0 45 75`).
- Something should move on most economy buildings (slow ring, pumping pistons, turning dish): it makes a base feel alive. Keep it simple.
- `radius`, `height`, `mid` in the returned dict exactly as the original header (bld_trees.txt); if the original header says radius 0, take sensible ones from your bounds. `dirt_top` about 10 elmos / SC.
- Each building needs `scripts/<name>_lus.lua`, which you write: read the header comment of `/mnt/f/Forboding Angel/splinterfaction/Scripts/headers/building_includes_lus.lua` (read only) for all options. Example, the two generators:
      include("headers/building_includes_lus.lua")

      Building({
      	effect = "powerplant-fireball-small-blue",
      	spin = { ring1 = 25 },
      })
  Use the effect names given in your task, unchanged. Effects are glowing fireballs of about a third of the building's width: sit them over the core.
- Look with `python3 fedprev.py <name>` -> `out/<name>_sheet.png`. Blender runs are queued, three at a time; run make and preview in the background if they take long and wait for them.
- Team colour about a third of the plan, in big simple areas. Remember the lesson of the first one: on curved plates the OUTSIDE, seen from above, must carry the team colour.
- Plan silhouette at 40 px is king. Avoid a ring of equal little things; have one main mass and a clear rhythm (3, 4 or 6).
- Helper functions go in your own unit files (or one own helper file `<faction>_<group>_kit.py`). No changes to bldkit.py, shipkit.py, kit.py, the game repo or other people's files. No engine launch.
- Finish one building to a standard you are proud of (3 rounds of looking at the sheet and single shots), then the next. Send nothing in between; final report short: one paragraph per building (idea, triangles, what moves, what is unverified).
