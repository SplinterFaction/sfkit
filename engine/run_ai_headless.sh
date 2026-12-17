#!/bin/bash
S=$HOME/engine/sf-test
L=$HOME/engine/libs/root/usr/lib/x86_64-linux-gnu
export LD_LIBRARY_PATH=$L:$L/sdl2-classic:$L/pulseaudio:/usr/lib/wsl/lib
export GALLIUM_DRIVER=d3d12
cd $HOME/engine/2026.09.01
timeout ${T:-570} ./spring-headless --config $S/vis.cfg --isolation --isolation-dir $HOME/engine/2026.09.01 --write-dir $S/data $S/script_aih.txt > $S/out_aih.log 2>&1
echo exit $?
