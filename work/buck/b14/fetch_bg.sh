#!/bin/bash
# BK-14 v2 footage (2026-11-30 B). Re-create /tmp/fin/bg/b14 + bank pool in a fresh container.
set -e; G=/tmp/fin/bg/b14; mkdir -p $G /tmp/fin/bg/bank
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "coin flip" coin 0; get "chess" chess 1; get "piggy bank" piggy 1; get "wallet empty" wallet 0
get "carousel" carousel 0; get "park bench" bench 1; get "coins falling" coins 0; get "chalkboard math" math 0
for n in coin chess coins wallet bench; do cp $G/$n.mp4 /tmp/fin/bg/bank/b14_$n.mp4; done
