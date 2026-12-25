#!/bin/bash
# worker.sh NAME [pid to wait for] : takes the next "ep shot" from /tmp/q.txt
n=$1; [ -n "$2" ] && while kill -0 $2 2>/dev/null; do sleep 3; done
while :; do L=$(flock /tmp/q.lock bash -c 'head -1 /tmp/q.txt; sed -i 1d /tmp/q.txt'); [ -z "$L" ] && { [ -f /tmp/q.stop ] && break; sleep 10; continue; }
set -- $L; cd /home/claude/financier-videos/work/history/$1/b3d; echo "BEGIN $1 $2 $(date +%T)"
if [ -n "$3" ]; then FR=$3 BW=648 SPP=8 STEP=1 OFF=0 PD=1 TH=1 timeout 7000 python3 -I ep.py $2 tl x /home/user/$1f 2>&1 | grep --line-buffered -E "^FR|Error:"; else BW=648 SPP=8 STEP=2 OFF=0 PD=1 TH=1 timeout 7000 python3 -I ep.py $2 tl x /home/user/$1f 2>&1 | grep --line-buffered -E "^FR|Error:"; fi; echo "END $1 $2 $(date +%T)"; done
