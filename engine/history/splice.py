# splice.py old.wav old.json new.wav new.json out.wav out.json "first word idx old:last idx old:first new:last new" ...
import sys,json,numpy as np,soundfile as sf,subprocess
o,oj,n,nj,out,outj=sys.argv[1:7]; a,sr=sf.read(o); b,_=sf.read(n); W=json.load(open(oj))['words']; N=json.load(open(nj))['words']
if a.ndim>1:a=a.mean(1)
if b.ndim>1:b=b.mean(1)
a=a.copy(); R=[]
for s in sys.argv[7:]:
    i,j,k,l=map(int,s.split(':')); p=.05
    lo=max(W[i]['start']-p, (W[i-1]['end']+W[i]['start'])/2 if i else 0); hi=(W[j]['end']+W[j+1]['start'])/2 if j+1<len(W) else W[j]['end']+p
    nlo=max(N[k]['start']-p,(N[k-1]['end']+N[k]['start'])/2 if k else 0); nhi=(N[l]['end']+N[l+1]['start'])/2 if l+1<len(N) else N[l]['end']+p
    r=(nhi-nlo)/(hi-lo); off=0
    import os
    if os.environ.get('PADF') and r<.95: off=(hi-lo)-(nhi-nlo); r=1.0
    sf.write('/tmp/_s.wav',b[int(nlo*sr):int(nhi*sr)],sr); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_s.wav','-af',f'atempo={r:.5f}','-ar',str(sr),'/tmp/_t.wav'],check=True); c,_=sf.read('/tmp/_t.wav')
    x=int(lo*sr); L=min(int((hi-lo)*sr),len(a)-x); c=np.pad(c,(int(off*sr),max(0,L-len(c)-int(off*sr))))[:L]; f=int(.008*sr); w=np.ones(L); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); a[x:x+L]=a[x:x+L]*(1-w)+c*w
    R.append((i,j,[dict(word=q['word'],start=round(lo+off+(q['start']-nlo)/r,3),end=round(lo+off+(q['end']-nlo)/r,3)) for q in N[k:l+1]])); print(s,' '.join(q['word'] for q in W[i:j+1]),'->',' '.join(q['word'] for q in N[k:l+1]),'tempo',round(r,3))
for i,j,q in sorted(R,reverse=True): W[i:j+1]=q
sf.write(out,a,sr); json.dump({'words':W},open(outj,'w'))
