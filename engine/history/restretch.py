# restretch.py hNN "old_i:old_j:new_k:new_l" ... : swap word spans for spans from /tmp/nv/all at natural speed; moves words and tl with them
import sys,json,numpy as np,soundfile as sf,os,shutil
R='/home/claude/financier-videos/work/history/'; h=sys.argv[1]; d=R+h
for f in ('vo.wav','words.json','b3d/tl.json'):
    b=f'/tmp/bak_{h}_'+f.replace('/','_')
    if not os.path.exists(b): shutil.copy(f'{d}/{f}',b)
a,sr=sf.read(f'/tmp/bak_{h}_vo.wav'); W=json.load(open(f'/tmp/bak_{h}_words.json'))['words']; T=json.load(open(f'/tmp/bak_{h}_b3d_tl.json')); n,s2=sf.read('/tmp/nv/all/vo.wav'); N=json.load(open('/tmp/nv/all/words.json'))['words']; assert sr==s2
if a.ndim>1:a=a.mean(1)
if n.ndim>1:n=n.mean(1)
def cut(V,i,j,L):
    p=.05; lo=max(V[i]['start']-p,(V[i-1]['end']+V[i]['start'])/2) if i else 0; hi=min(V[j]['end']+p*2,(V[j]['end']+V[j+1]['start'])/2) if j+1<len(V) else L; return lo,hi
S=sorted(tuple(map(int,x.split(':'))) for x in sys.argv[2:]); out=[];words=[];knots=[(0,0)];pos=0;wi=0;off=0; f=int(.006*sr)
def fade(x): x=x.copy(); g=np.linspace(0,1,f); x[:f]*=g; x[-f:]*=g[::-1]; return x
for i,j,k,l in S:
    lo,hi=cut(W,i,j,len(a)/sr); nlo,nhi=cut(N,k,l,len(n)/sr)
    out.append(fade(a[int(pos*sr):int(lo*sr)]) if lo>pos else np.zeros(0)); words+=[dict(word=w['word'],start=round(w['start']+off,3),end=round(w['end']+off,3)) for w in W[wi:i]]
    c=n[int(nlo*sr):int(nhi*sr)]; out.append(fade(c)); b=lo+off; words+=[dict(word=w['word'],start=round(b+w['start']-nlo,3),end=round(b+w['end']-nlo,3)) for w in N[k:l+1]]
    knots+=[(lo,b),(hi,b+nhi-nlo)]; off+=(nhi-nlo)-(hi-lo); pos=hi; wi=j+1; print(h,' '.join(w['word'] for w in W[i:j+1]),'->',' '.join(w['word'] for w in N[k:l+1]),'delta',round((nhi-nlo)-(hi-lo),2))
if pos<len(a)/sr: out.append(fade(a[int(pos*sr):]))
words+=[dict(word=w['word'],start=round(w['start']+off,3),end=round(w['end']+off,3)) for w in W[wi:]]
X,Y=zip(*knots); M=lambda t: t+off if t>=X[-1] else float(np.interp(t,X,Y)); q=lambda t: round(round(t*24)/24,4)
for s in T:
    s0,e0=s['start'],s['end']; s['start'],s['end']=q(M(s0)),q(M(e0))
    if 'map' in s: s['map']=[[round(M(s0+x)-s['start'],2) if x else 0,y] for x,y in s['map']]
sf.write(f'{d}/vo.wav',np.concatenate(out),sr); json.dump({'words':words},open(f'{d}/words.json','w')); json.dump(T,open(f'{d}/b3d/tl.json','w')); print(' end',T[-1]['end'],'vo',round(sum(map(len,out))/sr,2)); print([(s['shot'],s['start'],s.get('map')) for s in T])
