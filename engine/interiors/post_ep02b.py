# EP-02b overlay (remake): left-aligned light captions in the lower third, step pills, before/after slider ending built from two stills, own sfx.
# Usage: python3 post_ep02b.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,720,900
FB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
TC=(200,85,61,255); INK=(34,30,44); PAPER=(250,246,238,240)
def card(text,size=64,fg=INK,bg=PAPER,pad=(34,20),radius=14,bar=True,maxw=960):
    f=ImageFont.truetype(FB,size)
    while f.getbbox(text)[2]-f.getbbox(text)[0]>maxw-2*pad[0]-(14 if bar else 0): size-=3; f=ImageFont.truetype(FB,size)
    b=f.getbbox(text); bx=14 if bar else 0; w=b[2]-b[0]+2*pad[0]+bx; h=size+2*pad[1]+6
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),radius,fill=bg)
    if bar: d.rounded_rectangle((0,0,bx+radius,h-1),radius,fill=TC); d.rectangle((bx,0,bx+radius,h-1),fill=bg)
    d.text((pad[0]+bx-b[0],pad[1]-2),text,font=f,fill=fg); return np.array(im)
def pill(text,size=36): return card(text,size,fg=(255,255,255),bg=TC,pad=(22,10),radius=24,bar=False)
HOOK=[(1,95,card('HE GETS 85 SQ FT',112,fg=(255,255,255),bg=TC,pad=(40,24),radius=18,bar=False)),
      (24,78,card('BED ON THE FLOOR. BOXES EVERYWHERE.',54)),(79,100,card('TIME TO BUILD UP',70))]
CAPS=[(100,200,'BED: 1.6 M OFF THE FLOOR','STEP 1 OF 5'),(205,300,'5 STAIRS, 5 DRAWERS','STEP 2 OF 5'),(305,390,'ALL HIS CLOTHES, ONE TALL CLOSET','STEP 3 OF 5'),
      (395,490,'HIS DESK HIDES UNDER THE BED','STEP 4 OF 5'),(495,570,'SHELVES, RUG, PLANT','STEP 5 OF 5'),(575,645,'NOW HE HAS A FLOOR',None),(650,720,'FLOOR FREE: 67%',None)]
CAPI=[(a,b,card(t),pill(n) if n else None) for a,b,t,n in CAPS]
LB=card('BEFORE',52,bar=False); LA=card('AFTER',52,fg=(255,255,255),bg=TC,bar=False)
E1=card('101 CU FT OF STORAGE',62); E2=card('WOULD YOU LIVE HERE?',90,fg=(255,255,255),bg=TC,pad=(40,24),radius=18,bar=False)
def put(fr,img,x,y,alpha=1.0,dx=0):
    h,w=img.shape[:2]; x=int(x+dx); y=int(y); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    sub=img[y0-y:y1-y,x0-x:x1-x]; a=(sub[:,:,3:4].astype(np.float32)/255)*alpha
    roi=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(roi*(1-a)+sub[:,:,2::-1].astype(np.float32)*a).astype(np.uint8)
def slide_in(f,a):   # slides in from the left over 7 frames
    t=min(1,(f-a)/7.0); return -(1-(1-t)**3)*0+(-260*(1-t)**3), min(1,(f-a+1)/4.0)
def overlay(fr,f):
    for a,b,im in HOOK:
        if a<=f<=b:
            al=1 if f<b-5 else max(0,(b-f)/5.0); y=150 if im is HOOK[0][2] else 150+HOOK[0][2].shape[0]+22
            put(fr,im,(W-im.shape[1])/2,y,al)
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            dx,al=slide_in(f,a); al*=1 if f<b-4 else max(0,(b-f)/4.0)
            if ni is not None: put(fr,ni,64,1150,al,dx)
            put(fr,ci,64,1150+(ni.shape[0]+14 if ni is not None else 0),al,dx)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def ending(f,BEF,AFT):
    """before full screen, then before|after side by side (same camera)"""
    k=f-NR; fr=np.empty((H,W,3),np.uint8); fr[:]=(64,33,43)
    def place(im,sc,cx,cy):
        r=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=r.shape[:2]; x=int(cx-w/2); y=int(cy-h/2)
        x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
        if x1>x0 and y1>y0: fr[y0:y1,x0:x1]=r[y0-y:y1-y,x0-x:x1-x]
    t=sm((k-30)/25.0)
    sb=1.0+0.03*min(1,k/30.0)-(0.53*t); place(BEF,sb,540-270*t,960)
    if k>30: place(AFT,0.5,810+560*(1-t),960)
    if k<=30: put(fr,LB,40,330,min(1,k/6.0))
    else:
        put(fr,LB,270-LB.shape[1]/2,400,t); put(fr,LA,810-LA.shape[1]/2,400,t)
    if k>=70: put(fr,E1,(W-E1.shape[1])/2,1470,min(1,(k-70)/6.0))
    if k>=100: put(fr,E2,(W-E2.shape[1])/2,230,min(1,(k-100)/6.0))
    return fr
# ---------- sfx (plucked steps + soft beat; no chime/thud set from EP-01/02) ----------
SR=44100
def sfx(path):
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(11)
    def add(f,sig,g=1.0):
        i=int(f/FPS*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
    def pluck(fq,d=0.5):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.4*np.sin(4*np.pi*fq*t))*np.exp(-t*7)).astype(np.float32)
    def kick(d=0.22):
        t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(48+90*np.exp(-t*30))*t)*np.exp(-t*12)).astype(np.float32)
    def noise_sweep(d=0.6,up=False):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.002); y=np.convolve(x,np.ones(k)/k,'same')
        env=np.sin(np.pi*t/d)**2; return (y*env*(1.4 if up else 1.0)).astype(np.float32)
    def tick(): t=np.arange(int(SR*0.04))/SR; return (np.sin(2*np.pi*2400*t)*np.exp(-t*120)).astype(np.float32)
    for f in range(100,NR,18): add(f,kick(),0.22)
    for f in (1,24): add(f,pluck(220,0.6),0.5); add(f+3,pluck(277,0.6),0.4)
    for i,f in enumerate((76,79,82,85,88)): add(f,noise_sweep(0.35,True),0.35)
    notes=[261.6,293.7,329.6,392.0,440.0]
    for i,f in enumerate((100,205,305,395,495)): add(f,pluck(notes[i]),0.7); add(f+4,pluck(notes[i]*2,0.3),0.25)
    for f in (130,152,414,428,458,512,532,550): add(f,tick(),0.4)
    for i in range(5): add(236+i*6,noise_sweep(0.25),0.35)
    for f in (335,450,600): add(f,noise_sweep(0.5),0.4)
    add(571,pluck(523.3,0.9),0.5); add(575,pluck(659.3,0.9),0.4); add(650,pluck(784,0.9),0.4)
    add(NR-6,noise_sweep(0.6,True),0.5); add(NR+70,pluck(523.3),0.5); add(NR+105,pluck(392,0.8),0.5); add(NR+109,pluck(523.3,0.9),0.5)
    out=np.tanh(out*0.9)*0.8; st=np.stack([out,out],1)
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    src,bp,ap,dst=sys.argv[1:5]
    BEF=cv2.resize(cv2.imread(bp),(W,H)); AFT=cv2.resize(cv2.imread(ap),(W,H))
    def rawframe(f):
        p=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'select=eq(n\\,{f-1})','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
        return np.frombuffer(p.stdout,np.uint8).reshape(H,W,3).copy()
    if len(sys.argv)>5:
        for f in [int(x) for x in sys.argv[5].split(',')]:
            fr=ending(f,BEF,AFT) if f>NR else rawframe(f)
            if f<=NR: overlay(fr,f)
            cv2.imwrite(f'{dst}_{f:04d}.jpg',fr,[cv2.IMWRITE_JPEG_QUALITY,88])
        sys.exit()
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep02b.wav'; sfx(wav)
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
    f=0
    while f<NR:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f+=1; fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); overlay(fr,f); enc.stdin.write(fr.tobytes())
    print('rendered frames',f)
    for g in range(NR+1,NF+1): enc.stdin.write(ending(g,BEF,AFT).tobytes())
    enc.stdin.close(); rc=enc.wait(); print('rc',rc)
    if rc==0: os.rename(dst+'.tmp.mp4',dst)
