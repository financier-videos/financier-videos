#!/bin/bash
# SK-6 bag-fee skit footage (2026-12-05 A). Re-creates /tmp/fin/bg/sk6 in a fresh container.
set -e; G=/tmp/fin/bg/sk6; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "baggage carousel" carousel 0
get "suitcase airport" xmas 4; get "suitcase packing" packing 0
get "airport check in" terminal 1; get "airplane takeoff" takeoff 5
get "airplane window" window 2; get "money counting" cash 3
get "airplane cargo loading" sky 5; get "baggage carousel" claim 2
