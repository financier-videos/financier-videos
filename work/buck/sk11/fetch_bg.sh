#!/bin/bash
# SK-11 '$192,000 every second' skit footage (2026-12-11 A). Re-creates /tmp/fin/bg/sk11 in a fresh container.
set -e; G=/tmp/fin/bg/sk11; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "money falling" moneyrain 2; get "counting money machine" counter 0; get "dollar bills" press 5
get "stopwatch" watch 3; get "christmas street shopping" lucerne 4; get "hummingbird slow motion" hummer 1
get "shopping bags" walkers 3; get "money falling" coins 1; get "dollar bills" stack 2
