#!/bin/bash
# SK-5 Cyber Monday "Pay in 4" skit footage (2026-12-04 A). Re-creates /tmp/fin/bg/sk5 in a fresh container.
set -e; G=/tmp/fin/bg/sk5; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "credit card" impulse 0; get "online shopping laptop" laptop 3
get "calendar" calendar 0; get "delivery boxes" boxes 1; get "refrigerator" fridge 2
get "shopping cart" cart 1; get "piggy bank empty" piggy 1
get "city night aerial" city 0
