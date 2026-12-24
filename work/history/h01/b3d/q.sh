#!/bin/bash
# q.sh NAME OFF shots...
export BW=648 SPP=10 STEP=2 OFF=$2 PD=1; n=$1; shift 2
for s in "$@"; do timeout 7000 python3 -I ep.py $s tl x /home/user/h01f 2>&1 | grep --line-buffered -E "^FR|Error:|line [0-9]"; done
echo DONE $n
