#!/bin/bash
# q.sh EPDIR OUTDIR OFF shots...  : resumable render queue (every 2nd frame)
cd "$1"; o=$2; export BW=648 SPP=${SPP:-10} STEP=2 OFF=$3; shift 3
for s in "$@"; do timeout 9000 python3 -I ep.py $s tl x $o 2>&1 | grep --line-buffered -E "^FR|Error:|line [0-9]"; done; echo DONE
