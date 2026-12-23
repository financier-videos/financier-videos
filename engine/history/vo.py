#!/usr/bin/env python3
"""free Kokoro narration: vo.py dir [speed] [voice] -> dir/vo.wav + dir/words.json (one line of script.txt = one breath)"""
import sys,json,subprocess
sys.path.insert(0,'/home/claude/financier-videos/engine')
import numpy as np, soundfile as sf, free_dialogue as F
d=sys.argv[1]; speed=float(sys.argv[2]) if len(sys.argv)>2 else 1.12; v=sys.argv[3] if len(sys.argv)>3 else "am_michael"
F.CAST={"N":(v,0.0,speed),"R":(v,0.0,speed)}; GAP=.16; y=[];W=[];t=0; P=[l.strip() for l in open(d+'/script.txt') if l.strip()]
for i,p in enumerate(P):
    a,w=F.line_audio("N",p)
    for (x,s,e) in w: W.append({"word":x,"start":round(t+s,3),"end":round(t+e,3)})
    y.append(a);t+=len(a)/F.SR
    if i<len(P)-1: y.append(np.zeros(int(GAP*F.SR),np.float32)); t+=GAP
a=np.concatenate(y);a=.89*a/np.abs(a).max();sf.write('/tmp/raw_vo.wav',a,F.SR)
subprocess.run(f'ffmpeg -loglevel error -y -i /tmp/raw_vo.wav -af acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 {d}/vo.wav',shell=True,check=True)
json.dump({"words":W},open(d+'/words.json','w')); print('dur',round(t,2),'words',len(W))
