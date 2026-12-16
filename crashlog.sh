#!/bin/bash
# every 5 s: time, load, busiest processes, GPU temperature and power. Synced to disk so the last line survives a crash.
L=~/sfkit/crashlog.txt; echo "=== start $(date)" >> $L
while :; do echo "$(date +%T) load $(cut -d' ' -f1-2 /proc/loadavg) mem $(free -m | awk '/Mem/{print $3}')M gpu $(nvidia-smi.exe --query-gpu=temperature.gpu,power.draw,utilization.gpu --format=csv,noheader 2>/dev/null | tr -d '\r') | $(ps -eo pcpu,args --sort=-pcpu | sed -n 2,5p | cut -c1-60 | tr '\n' ';')" >> $L; sync $L; sleep 5; done
