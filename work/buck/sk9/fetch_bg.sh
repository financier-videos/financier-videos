#!/bin/bash
# SK-9 AI-shopping skit footage (2026-12-09 A). Re-creates /tmp/fin/bg/sk9 in a fresh container.
set -e; G=/tmp/fin/bg/sk9; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "phone scrolling night" phone 0; get "phone scrolling night" tap 2
get "winter gloves" santa 1; get "robot" robot 0; get "artificial intelligence" chip 4
get "scarf" snowglobe 4; get "winter gloves" cocoa 3; get "winter boots" skate 1
get "parcels doorstep" porch 0; get "parcels doorstep" taping 2
get "shopping bags christmas" bags 2; get "christmas gift mother" fireplace 0
