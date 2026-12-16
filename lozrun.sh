#!/bin/bash
# lozrun.sh name sheet [orig]: make, check, preview
cd ~/sfkit; n=$1
python3 -W ignore make.py $n $2 2>&1 | grep -E "tris|rror|Trace"
[ -n "$3" ] && python3 check.py $n ref/b_$3.s3o | sed -n 2,4p
python3 fedprev.py $n
