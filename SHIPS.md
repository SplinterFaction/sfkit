# Ship brief (both factions)

Read `BRIEF.md` first (workflow, rules, style, kit); it holds except where changed here. Then read `kit.py`, `shipkit.py` (hulls, towers, turret bodies, barrels, masts, drives) and the two finished ships that set the standard: `fedcrusader.py` and `lozenforcer.py` with `out/fedcrusader_sheet.png`, `out/lozenforcer_sheet.png`.
Originals: `out/ships_o.png` (all ten), `out/o_<name>_a.png`, `_t.png`. The user's idea pictures: `out/shipref/examples.png` (full size `/mnt/i/claude space/shipexample*`).

The user's words: "I have put some ship example pictures in claude space, but the ships are already pretty unique in how they look, so I'm really excited to see your take on them."
So: keep each original's plan idea recognisable (trimaran, catamaran, cross, detached flank barges, open water between hulls) and turn it into a proud futuristic warship. Be bold. Don't copy the pictures.

## Rules for ships
- Geometry in ELMOS, `finish(base,D,SC)` at the end scales it. Sheet 1024 for tier 1, 2048 for tier 2 and 3. SC about .4 tier 1, .5 tier 2, .7 tier 3. Under 5000 triangles tier 1, 9000 tier 2, 14000 tier 3.
- The sea stands 1 elmo above the keel (the engine ignores the unit's own waterline value). Use WL=1.2 and look with `python3 shipprev.py <name> 1`. Keel at y 0, nearly the whole hull shows, with a boot stripe at the water: burnt orange ('amber') for Fed, dark ('armor2') for Loz.
- NEW piece tree; check.py will say DIFFERENT, use only its sizes. `base` (root, hull, towers) > `turretN` (yaw) > `barrelN` (pitch) > optional `slideN` (recoils along -z; flares inside it) and `spinN` (gatling barrels, turn about own z; flares NOT inside it) > `flareN` or `flareN_1`,`flareN_2`.. (empty, just past the muzzle). Several barrels that recoil/spin one at a time: `slideN_1`,`slideN_2` / `spinN_1`.. matching the flares. Empty `wake` (or `wake1`,`wake2`) at the drive nozzles, as in the original. Gun N serves weapon N as listed in your task; the scripts are already written in `scripts/<name>_lus.lua` (read only, they tell which turret does what). The text in brackets there about left and right: +x is the ship's LEFT.
- Every turret turns 360 degrees and must clear hull, towers and masts: `python3 clear.py <name> 0 45` (anti-air) or `0 30`. Barrels of neighbouring turrets may touch each other when both point exactly along the row, small touches under .3 at rings are fine, and thin aerials may be grazed. Solve it with stepped heights (superfiring), low towers, or towers carrying the turret. Negative pitch hardly occurs.
- Turret and muzzle positions within about 5 elmos of the original (listed by `check.py`, names differ). Tall towers are welcome where no gun sweeps. Overall width and length within 10 % of the original, the top may rise up to about 40 %.
- `radius` and `mid` in the returned dict exactly as the original header, `height` too. `dirt_top=0`.
- Faction look. **Fed**: `palette=FED`, sand and slate and burnt orange, light multi-hulls with sharp hawk prows, stepped feather decks between the hulls, open water showing through. **Loz**: standard cool grey palette, heavy armoured hulls, pincer bows, ribs/hoops over the back, insect or crustacean feel. Team colour about a third of the plan, in big simple areas; guns stand out dark or light against it.
- Plan silhouette at 40 px is king: every ship different from the others and from aircraft. Bow must be obvious from above.
- Text decals: never mirrored; add one per side with mir=False, on a clean face without vents.
- Deck equipment (dishes, vents, rails, boats, hatches, missile hatches) gives scale, but fewer and bigger. 'glow' window band on bridges.
- No changes to the game repo, kit.py, shipkit.py or other people's files. No engine launch. Helper functions go in your own unit file.
- Finish one ship to a standard you are proud of (at least 3 or 4 rounds of looking at the sheet and at single shots), then the next. Report short: one paragraph per ship plus what is unverified.
