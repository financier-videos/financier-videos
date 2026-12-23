import sys,json,subprocess
sys.path.insert(0,'/home/claude/financier-videos/engine')
import numpy as np, soundfile as sf
import free_dialogue as F
speed=float(sys.argv[1]) if len(sys.argv)>1 else 1.05
F.CAST={"R":("am_michael",0.0,speed),"N":("am_michael",0.0,speed)}
paras=[l.strip() for l in open('/home/claude/financier-videos/work/certified/ep05/script45.txt') if l.strip()]
GAP=0.24
y=[];W=[];sil=[];t=0
for i,p in enumerate(paras):
    a,w=F.line_audio("N",p)
    for (x,s,e) in w: W.append({"word":x,"start":round(t+s,3),"end":round(t+e,3)})
    y.append(a);t+=len(a)/F.SR
    if i<len(paras)-1: y.append(np.zeros(int(GAP*F.SR),np.float32)); t+=GAP
a=np.concatenate(y);a=.89*a/np.abs(a).max();sf.write('raw.wav',a,F.SR)
subprocess.run('ffmpeg -loglevel error -y -i raw.wav -af acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 vo.wav',shell=True,check=True)
json.dump({"words":W},open('words.json','w'))
out=subprocess.run('ffmpeg -i raw.wav -af silencedetect=noise=-38dB:d=0.12 -f null -',shell=True,capture_output=True,text=True).stderr
import re
s=[m for m in re.findall(r'silence_(?:start|end): ([\d.]+)',out)]
open('sil.txt','w').write(' '.join(s))
print('dur',round(t,2),'words',len(W))
