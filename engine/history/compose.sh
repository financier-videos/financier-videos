# compose.sh hNN : pause renders, compose, check, contact sheets
h=$1; P="$(pgrep -f 'python3 -I ep.py')"; kill -STOP $P 2>/dev/null; cd /home/claude/financier-videos/work/history; timeout 420 python3 -I ../../engine/history/render.py $h/spec3d.json /tmp/$h.mp4 2>&1 | grep -v WARN | tail -2; kill -CONT $P 2>/dev/null
ffmpeg -nostats -i /tmp/$h.mp4 -vf blackdetect=d=0.02 -af silencedetect=d=1,ebur128 -f null - 2>&1 | grep -E "black_start|silence_|^    I:|Duration" | tail -5; ffmpeg -v error -y -i /tmp/$h.mp4 -vf "fps=2,scale=180:-1,tile=15x6" -frames:v 1 /tmp/c2/$h.png
