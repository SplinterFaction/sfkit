#!/bin/bash
# install_test.sh name... : copy builds into the engine test mod as <name>_new
G=~/engine/sf-test/data/games/sfmammoth.sdd
for n in "$@"; do cp ~/sfkit/build/$n/$n.s3o $G/Objects3D/${n}_new.s3o; cp ~/sfkit/build/$n/*.dds $G/Unittextures/; done
