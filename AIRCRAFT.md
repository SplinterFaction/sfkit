# Aircraft brief (both factions)

Read `BRIEF.md` first (workflow, rules, style, kit); it holds except where changed here. Then read `kit.py` in full, and as examples `legs.py` (the FED palette), `fedak.py` (Fed look), `lozengineer_up1.py` and `lozwasp`-size tanks such as `roach.py` (Loz look). See `out/fed_done.png`, `out/fam_front.png`.
Originals: `out/o_<name>_a.png` (3/4), `out/o_<name>_t.png` (top), part trees with positions and sizes in `air_trees.txt`, scripts `/mnt/f/Forboding Angel/splinterfaction/Scripts/<name>_lus.lua` (read only). The user's idea pictures, all on one sheet: `out/airex.png` (full size `/mnt/i/claude space/exampleaircraft*`).

The user's words: "I have added a bunch of examples just for the sake of ideas. I enjoy the shapes and ideas of the existing aircraft models, but I'm very excited to see your take on them."
So: keep each original's basic idea and plan shape recognisable (swept wing, ring, tri-arm, cross ...), and make it a proud, sleek, futuristic machine. Be bold. Don't copy the example pictures.

## Rules for aircraft
- **The piece tree stays exactly as in the original** (names, parents, even odd ones and duplicate names): `check.py` must say identical. Scripts, jet flames and wing trails address pieces by name. Nothing is renamed or added.
- `engineN`/`thrusterN`/`..thrustN` pieces are where the game draws a jet flame: there must be a visible nozzle or lift fan right there, the piece a hair past its mouth. Pieces at the rear blow straight back (-z). On craft whose engine pieces sit at y about 0 under the body (transports, Loz air builder) and where `LuaUI/Configs/lupsunitfxs.lua` gives them emitVector {0,-1,0}, they blow straight down: build lift fans/nozzles facing down there. Look your units up in that file. You may move engine pieces up to about 15 % of the craft's size to suit the design.
- `wingtip..`/`canard..` pieces leave vapour trails: put them exactly on the new wing tips/canard tips.
- Turrets: `turretballN` turns and pitches about its own origin (both axes on the ball itself), gun parts are children. Keep them as clear little ball turrets, same count, free to turn; barrels clear of the hull in their useful arc (forward/down for gunships, rear for tail guns).
- `link` is where cargo hangs: transports carry ground units there (below the body). Leave the belly under it open/flat, with visible clamps or a cradle around it.
- `bombbay`: visible bay doors or bomb racks on the belly/in the plan view where it sits.
- Aircraft are seen from straight above nearly all the time, at 30 to 60 px: the PLAN SILHOUETTE is everything. Deep notches, gaps and forward/back sweep beat surface detail. Never a plain triangle. Within your batch and compared with the originals' roles: fighter = small, sharp; bomber = broad, heavy wing; transport = open frame with big lift fans; builder = arms.
- Thin wings are fine but give them some thickness (chamfered edge) and a clean underside: it shows when they bank. The underside gets simple plates and dark colour, not details.
- Faction look: **Fed (birds)**: `palette=FED` from legs.py (sand/khaki, bronze-slate, burnt orange), feathered/stepped wing plates, beak noses. **Loz (insects)**: the standard cool grey palette (no palette entry), segmented hulls, wing pairs, compound-eye canopies. Team colour on big top areas, about a third of the plan. Engine nozzles glow 'heat'/'glowO' (the flames are orange). Muzzle colours: 'glowO' orange, 'glowR' red, 'glowB' blue, 'glowP' purple.
- Keep width and length within about 10-15 % of the original, `radius` and `mid` as the original, `height` the real top. Keep the original's vertical placement (y range).
- `dirt_top`: 0 (no ground dirt on aircraft).
- Sheet 1024 for tier 1 and 2, 2048 for tier 3. `scale` about .3-.4 for the small ones, .5 for tier 2, .8 for tier 3. Under 5000 triangles (tier 3: 9000).
- Preview with `python3 fedprev.py <name>`. Besides the top view look at `_a` and at least one view from below that you render yourself (`rend.sh`, negative pitch) while designing.
- No script changes. No game repo changes. The engine test and the shipping are done by the lead.
- Finish one unit to a standard you are proud of, then the next. Deliver each with its `out/<name>_sheet.png` up to date. Your report: short, one paragraph per unit plus what is unverified.
