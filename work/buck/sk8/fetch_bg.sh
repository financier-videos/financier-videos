#!/bin/bash
# SK-8 gift-card skit footage (2026-12-08 A). Re-creates /tmp/fin/bg/sk8 in a fresh container.
set -e; G=/tmp/fin/bg/sk8; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "grandmother gift" grandma 2; get "christmas morning" greeting 2
get "pizza" pizza 3; 
get "hourglass" hourglass 0; get "melting ice" melt 4
get "christmas morning" envelope 3; get "coins falling" coins 0
get "calendar" calendar 1; get "shopping bags" bags 0
get "christmas stocking" stocking 0; get "snow falling" snow 1
