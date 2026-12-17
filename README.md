# sfkit

The toolkit that generates the remodelled SplinterFaction units and buildings. Each model is a Python script. Running it builds the `.s3o` model and its textures (color, glow/reflection, normal map) from scratch.

## Setup

It was written on Windows with WSL (Linux) and expects these places. Scripts that differ on your PC need their paths changed.

| What | Where |
|---|---|
| This repo | `~/sfkit` |
| Blender 3.1 (Windows) | `C:\Program Files\Blender Foundation\Blender 3.1` (path is in `blend.sh`) |
| The game repo | `/mnt/f/Forboding Angel/splinterfaction` (paths are in the shipping and test scripts) |
| Test engine, only for in-game tests and pictures | `~/engine` |

```
git clone https://github.com/SplinterFaction/sfkit.git ~/sfkit
cd ~/sfkit
pip install --target lib -r requirements.txt
export PYTHONPATH=~/sfkit/lib
mkdir -p build out
```

## Making a model

1. Write `<unit>.py` with a `build()` function. Copy the nearest existing unit as a start.
2. `python3 -W ignore make.py <unit> 2048` writes the model and textures to `build/<name>/`.
3. `python3 check.py <name> ref/<original>.s3o` compares the piece tree with the original model. The animation scripts need the same piece names.
4. `python3 preview.py <name>` renders `out/<name>_sheet.png`.
5. `python3 clear.py <name> 0 30 60` checks that turrets and barrels don't cut into the hull.

Read `BRIEF.md` first: it has the style rules, the workflow and the known traps. Then read the one for your kind of unit: `WALKERS.md`, `AIRCRAFT.md`, `SHIPS.md` or `BUILDINGS.md`. They were written as working notes, and mention pictures in `out/` that are not in this repo.

## What is where

- `kit.py`: the basic shapes. `paint.py`: texture painting. `s3o.py`, `dds.py`: file formats. `bake_ao.py`, `render_s3o.py`: run inside Blender.
- `legs.py`, `fedairkit.py`, `lozairkit.py`, `shipkit.py`, `bldkit.py`, `fed_*_kit.py`, `loz_*_kit.py`: shared parts per kind of unit and side.
- `mammoth.py`, `fedbear.py`, `lozwarlord.py` and so on: one script per unit or building. Commander and extractor levels share one script.
- `scripts/`: animation scripts for units that needed new ones.
- `ref/`: the original game models, used for comparison.
- `ship.sh`, `fedship.sh`, `bldship.sh`: copy finished models into the game, **commit and push**. They only work on a branch called `loz-remodel`, which was merged into master in December 2026: change the name in them for new work.
- `engine/`: launch scripts, gadgets and the widget for testing units in the real engine. They belong in `~/engine/sf-test` and in a test copy of the game, never in the game itself.
- `photo/`: the photo studio for build pictures (256x256) and hero pictures (840x473). `photo.py` takes the shots, `picfin.py` makes contact sheets and `picmake.py` writes the final files.

## Wrecks
`python3 wreckall.py [unit ...]` breaks the finished models into wrecks (`build/<unit>_dead/`). The list is in `wreckcfg.py`, per-unit settings go in `wrecktune/<unit>.json`.
`python3 wrecksheet.py out.png <unit>_dead ...` draws them; `python3 wreckship.py <game folder>` installs them and writes `Gamedata/wrecks.lua`.
After changing a unit's model, run these again for that unit. Engine tests are in `engine/wrecktest/` (kill every unit, pictures, behaviour in fights).
