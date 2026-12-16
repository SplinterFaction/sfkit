# Unit remodel brief

Goal: remodel and retexture one SplinterFaction (Recoil/Spring RTS) unit in the futuristic style already set by the Mammoth.
The user wants to SEE a family of units. **Being recognisable from straight above is a pretty big deal.** Same number of guns as the original.
User's style references: `/mnt/i/claude space/exampletank.png`, `exampletank2.jpg` ... `exampletank8.jpg` (inspiration, rough idea only; look at the ones named in your task).
Finished family, which the user loves: look at `out/fam_front.png`, `out/fam_top.png`, `out/fam_rear.png`. Read `kit.py` (all the shapes) in full, `mammoth.py`, and whichever of `roach.py` / `reaper.py` is nearer your unit's size, before designing.
The originals of this batch: `out/o_all.png`, or per unit `out/o_<orig>_a.png` (3/4) and `out/o_<orig>_t.png` (top). The unit's animation script is `/mnt/f/Forboding Angel/splinterfaction/Scripts/<name>_lus.lua` (read only): it tells which pieces move.

## Workflow, in ~/sfkit (WSL)
1. Write `<unit>.py` with `build()` returning `dict(root,decals,name,radius,height,mid,scale)`. Keep radius and mid exactly as the original header; set height to the real top of the hull/turret, antennas left out.
2. `python3 -W ignore make.py <unit> <sheet size>` -> `build/<name>/`
3. `python3 check.py <name> ref/<original>.s3o`: the piece tree must say identical
4. `python3 preview.py <name>` -> `out/<name>_sheet.png`. LOOK at it with Read, criticise it honestly, fix, repeat. Expect at least 3 or 4 rounds. Judge it as the user would: is it as good as the finished three, and can you tell what it is from the 40 px top view? Also view single shots (`out/<name>_a.png` etc.) at full size.

## Rules
- Create and edit only your own files: `<unit>.py`, plus your own outputs. Do NOT edit kit.py, paint.py, make.py, bake_ao.py, render_s3o.py, preview.py, check.py, mammoth.py or BRIEF.md: another worker uses them at the same time. If the kit has a real bug or a gap, work around it in your file and report it. mod files reaper.py and roach.py are also finished: read only. Blender runs are queued by a lock, so a render may wait for other workers. Never change the game repo under /mnt/f or anything in ~/engine. Don't launch the game engine; that test happens afterwards.
- Don't spawn other agents. Stop only processes you started.
- `scale`: design in bigger units and let export shrink them. Paint detail (panel lines, bolts, wear) has fixed sizes in design units, so scale sets how fine the detail looks on the unit. Small units need FEWER, BIGGER details. Offsets, sizes and decals are all in design units; only radius/height/mid are in elmos.
- Keep overall footprint (width, length) within about 10 % of the original, barrel overhang aside. Wheels touch y = 0.
- Every piece name and parent must match the original: the animation script moves them by name. Turrets turn about y, barrels pitch about x, wheels spin about x round their own origin, so each origin must be the true pivot. Barrels point +z at rest; firepoints sit at the muzzle, or just past it. Empty pieces (firepoints, dirt) have no geometry.
- Keep turret pivots and muzzles reasonably close to the original positions (barrels may grow somewhat): they affect play.
- Check clearance with `python3 clear.py <name> 0 <pitches>` (positive pitch = up; slow on big models, so run it when the shape has settled). Run it on `ref/<orig>.s3o` to see what the original tolerated. Small touches under .3 elmo at the ring are fine. Artillery and anti-air guns pitch far up: check 60 and 75, and that the breech does not sink into the deck.
- A turret must be able to turn all the way round without its barrel or body cutting through hull, pods or other guns.
- Axes: x side, y up, z forward. Left and right parts: use `Piece.both(part)` (adds the mirror). Never mirror UVs by hand: the game shader lights them wrongly. Parts that repeat unrotated (wheels, twin guns) should be the same Part object, added by translation, so they share texture space.

## Style
- Light armour ('armor') on top, slate trim ('armor2'), near-black running gear ('dark','metal','rubber','lug'), so guns stand out from above.
- 'team' on big simple areas that show from above. Energy glow is team colour too ('glow', 'rail'; mat 'line' = trim with a thin light in it).
- Muzzle and coil glow match the shot: 'glowR' red pulse laser, 'glowP' purple lightning. 'glowO' orange heat rays, flame lasers and orange shells, 'glowC' cyan shield emitters. Railguns use 'rail' between the rails.
- `dirt_top` in the returned dict: design-unit height where ground dirt has faded out (default 26). Set it to roughly a quarter of the unit's height in design units.
- 'amber' ring = something that turns. 'heat', 'heatgrille', 'grille' for engines. Use hazard stripes sparingly.
- Wedge shapes, chamfered edges, plates raised with `slabon`, real gaps between masses. No flat boxes. Deep cuts in the plan outline are what survive at 40 pixels.
- Family look, but a clearly different plan silhouette from the Mammoth (four corner pods + five guns) and from the other unit in this batch.
- Decal kinds: text, vent, hatch, hazard, stripe (see the end of mammoth.py). A decal only lands on faces of the same piece whose normal matches; keep it on one face and not under another part.
- Known traps: check for buried or inside-out plates, z-fighting, blank unpainted squares, floating parts, coplanar overlaps. Purely hidden faces waste texture: use caps=False or skip where you can.

## Report back (short)
Files, triangle/vertex counts, sheet size, design idea in two sentences, the numbers from check.py, how you checked turret clearance, and anything you are not happy with. Say plainly what is unverified.
