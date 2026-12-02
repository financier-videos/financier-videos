#!/bin/bash
# SK-4 hotel resort-fee skit footage (2026-12-02 A). Re-creates /tmp/fin/bg/sk4 in a fresh container.
set -e; G=/tmp/fin/bg/sk4; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "hotel room" room 1; get "hotel room" room2 2; get "hotel lobby" lobby 5
get "swimming pool empty" pool 2; get "snow winter" snow 0; get "winter" winter 2
get "credit card payment" card 1; get "suitcase" suitcase 3; get "calculator" calc 1
get "key card door" key 1; get "hotel lobby" elevator 2
