#!/bin/bash
# SK-10 'same stuff, pricier' skit footage (2026-12-10 A). Re-creates /tmp/fin/bg/sk10 in a fresh container.
set -e; G=/tmp/fin/bg/sk10; mkdir -p $G
get(){ python3 -I engine/pixabay_bg.py "$1" $G/$2.mp4 --pick $3 --secs 12; }
get "christmas shopping" xmasmood 5; get "christmas shopping" arcade 1; get "christmas market" market 0; get "shopping mall christmas" mall2 2
get "receipt" calcroll 4; get "toaster" toaster 0; get "socks" stockings 2
get "candle christmas table" candle2 0; get "wrapping paper" giftglitter 2; get "price tag" aisle 1
get "shopping cart" cart 1; get "cash register" cash 4; get "christmas tree" tree 0
