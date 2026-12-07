#!/bin/bash
# SK-7 minimum-payment skit footage (2026-12-07 A). Re-creates /tmp/fin/bg/sk7 in a fresh container.
set -e; G=/tmp/fin/bg/sk7; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "christmas gifts wrapping" gifts 4; get "christmas gifts wrapping" giftbox 0
get "credit card shopping" card 0; get "christmas tree presents" tree 2
get "calendar flipping" calendar 0; get "snow house night" snowhouse 2
get "dollar bills" bills 2; get "online shopping laptop" laptop 3
get "clock time lapse" clock 1; get "new year fireworks" fireworks 0
get "snail" snail 1; get "mailbox letters" mailbox 2
get "piggy bank" piggy 0
