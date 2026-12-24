#!/bin/bash
export BW=648 SPP=10 PD=1; r(){ STEP=$2 OFF=$3 FA=${4:-0} FB=${5:-99999} timeout 3000 python3 -I ep.py $1 tl x /home/user/h01f 2>&1 | grep --line-buffered -E "^FR|Error:"; }
if [ $1 = A ]; then r run 1 0; r dry 2 0; r pop 2 0; else r ran 1 0; r elec 2 0; r canal 2 0; fi
if [ $1 = A ]; then r dive 2 1 459 479; else r dive 2 1 429 457; fi
echo DONE
