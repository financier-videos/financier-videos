# EP-13 overlay (99 sq ft studio: wall bed over the sofa, one-wall kitchen, drop-leaf table on wheels, pull-out closet; DINNER / NIGHT beats).
# NEW OPENING RULE test #3: frame 1 = messy studio + big "99 SQ FT" (white label, top; promise low), cabinet lands at 0.87 s, people only after step 5.
# Steps at 1.0 / 2.9 / 5.7 / 8.2 / 11.0 s (EP-12 1.0/3.0/5.3/7.9/10.3). Bed: soft shaker + electric-piano chords.
# Usage: python post_ep13.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,690,780
GAIN=os.environ.get('GAIN','11.4')   # measured: 12.2 dB -> -13.3 LUFS
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COB=(243,211,122,255); COR=(194,55,107,255); LEM=(143,168,118,255); MIN=(244,169,136,255); WINE=(42,46,27,255); WHITE=(255,255,255,255); INK=(51,48,44,255); CREAM=(251,248,241,255)
def sticker(text,size,bg,fg=WHITE,tilt=0.0,pad=(36,22),maxw=1000,rad=22):
    f=ImageFont.truetype(FB,size)
    while f.getbbox(text)[2]-f.getbbox(text)[0]>maxw-2*pad[0]: size-=3; f=ImageFont.truetype(FB,size)
    b=f.getbbox(text); w=b[2]-b[0]+2*pad[0]; h=b[3]-b[1]+2*pad[1]
    im=Image.new('RGBA',(w+16,h+16),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((8,12,w+8,h+12),rad,fill=(0,0,0,80)); d.rounded_rectangle((4,4,w+4,h+4),rad,fill=bg,outline=WHITE,width=6)
    d.text((pad[0]+4-b[0],pad[1]+4-b[1]),text,font=f,fill=fg)
    if tilt: im=im.rotate(tilt,resample=Image.BICUBIC,expand=True)
    return np.array(im)
def pill(text,bg=WINE): return sticker(text,50,bg,pad=(26,12))
BIG=sticker('99 SQ FT',200,CREAM,COR,pad=(46,30),rad=60,maxw=940)
SUB=sticker('BED + SOFA + KITCHEN + TABLE?',60,COR,WHITE)
DIM=pill('11′2″ × 8′10″  ·  3.4 × 2.7 M')
CAPS=[(30,80,'BED FOLDS INTO THE WALL','1/5',COR,WHITE),(88,164,'IT LANDS ON THE SOFA','2/5',COB,INK),
      (172,240,'KITCHEN ON ONE WALL','3/5',LEM,INK),(248,322,'10-INCH TABLE SEATS 4','4/5',MIN,INK),(330,392,'CLOSET PULLS OUT','5/5',COR,WHITE),
      (400,427,'ALL IN 99 SQ FT',None,COB,INK),(446,526,'DINNER FOR FOUR',None,LEM,INK),(544,606,'NIGHT: BED DOWN',None,MIN,INK),
      (616,690,'DAY FLOOR: 37% → 64%','43% WITH THE BED DOWN',COR,WHITE)]
CAPI=[(a,b,sticker(t,76,bg,fg),pill(n) if n else None) for a,b,t,n,bg,fg in CAPS]
LB=sticker('BEFORE',56,INK); LA=sticker('AFTER',56,COR); E2=sticker('WALL BED: YES OR NO?',80,COB,INK)
def put(fr,img,x,y,alpha=1.0,sc=1.0):
    if sc!=1.0: img=cv2.resize(img,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=img.shape[:2]; x=int(x); y=int(y); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or alpha<=0: return
    sub=img[y0-y:y1-y,x0-x:x1-x]; a=(sub[:,:,3:4].astype(np.float32)/255)*alpha
    roi=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(roi*(1-a)+sub[:,:,2::-1].astype(np.float32)*a).astype(np.uint8)
def popsc(f,a):  # sticker pop: 0.6 -> 1.08 -> 1.0 over 8 frames
    t=min(1,max(0,(f-a)/8.0)); return 0.6+0.48*np.sin(t*np.pi/2)**0.7-0.08*max(0,(t-0.6)/0.4)
def centre(fr,img,cy,f,a,b,fade=5,pop=True):
    s=popsc(f,a) if pop else 1.0; al=1 if f<b-fade else max(0,(b-f)/fade); w,h=img.shape[1]*s,img.shape[0]*s
    put(fr,img,(W-w)/2,cy-h/2,al,s)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
NG=None
def overlay(fr,f):
    k=sm((f-536)/10.0)*(1-sm((f-600)/8.0))
    if k>0:   # NIGHT: room dims, the lamp inside the wall-bed cabinet glows
        global NG
        if NG is None:
            yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-470)/560.0)**2+((yy-900)/760.0)**2); g=np.clip(1-r,0,1)**1.4
            NG=(np.stack([0.52-0.34*g,0.46-0.32*g,0.36-0.32*g],2).astype(np.float32), (g[...,None]*np.array([10,40,66],np.float32)))
        fr[:]=np.clip(fr.astype(np.float32)*(1-k*NG[0])+k*NG[1],0,255).astype(np.uint8)
    if f<=83:   # hook: size label on top (EP-12 low-left: opening_check 0.62 FAIL when low)
        al=1 if f<78 else max(0,(83-f)/5)
        sb=1.0+0.03*np.sin(f*0.25); im=cv2.resize(BIG,None,fx=sb,fy=sb,interpolation=cv2.INTER_LINEAR)
        put(fr,im,(W-im.shape[1])/2,200-im.shape[0]/2,al); put(fr,SUB,(W-SUB.shape[1])/2,1050,al)
        if f>=12: put(fr,DIM,(W-DIM.shape[1])/2,345,al*min(1,(f-12)/6))
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            y=1330 if a==CAPS[0][0] else 1330 if a in (CAPS[6][0],CAPS[7][0]) else 300
            if ni is not None: centre(fr,ni,y-ci.shape[0]/2-40,f,a,b)
            centre(fr,ci,y,f,a+2,b)
FIRST=None
LAY=None
def layout(BEF,AFT):
    fr=np.empty((H,W,3),np.uint8); fr[:]=(27,46,42)
    for im,y0 in ((BEF,330),(AFT,1110)):
        c=im[230:1590]; r=cv2.resize(c,None,fx=0.56,fy=0.56,interpolation=cv2.INTER_AREA); h,w=r.shape[:2]; x=(W-w)//2
        fr[y0:y0+h,x:x+w]=r
    return fr
def ending(f,BEF,AFT):
    global LAY
    if LAY is None: LAY=layout(BEF,AFT)
    k=f-NR; t=sm(k/16.0)
    fr=(AFT.astype(np.float32)*(1-t)+LAY.astype(np.float32)*t).astype(np.uint8)
    put(fr,LB,40,345,t); put(fr,LA,40,1125,t)
    if k>=20: centre(fr,E2,215,f,NR+20,NF+50)
    if k>16:   # slow push-in on the end card so it never sits still
        z=1+0.07*(k-16)/(NF-NR-16); cw,ch=int(W/z),int(H/z); x0,y0=(W-cw)//2,(H-ch)//2
        fr=cv2.resize(fr[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR)
    if k>NF-NR-10 and FIRST is not None:   # last 10 frames: dissolve back into frame 1 (loop)
        a=(k-(NF-NR-10))/10.0; fr[:]=(fr.astype(np.float32)*(1-a)+FIRST.astype(np.float32)*a).astype(np.uint8)
    return fr
SR=44100
def sfx(path):
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(13)
    def add(f,sig,g=1.0):
        i=int((f-1)/FPS*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
    def pop():
        t=np.arange(int(SR*0.09))/SR; return (np.sin(2*np.pi*(900-5000*t)*t)*np.exp(-t*45)).astype(np.float32)
    def knock():
        t=np.arange(int(SR*0.12))/SR; return ((np.sin(2*np.pi*180*t)+0.5*np.sin(2*np.pi*410*t))*np.exp(-t*40)).astype(np.float32)
    def whoosh(d=0.4):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.0015); y=np.convolve(x,np.ones(k)/k,'same'); return (y*np.sin(np.pi*t/d)**2).astype(np.float32)
    def thud(d=0.25,f0=70):
        t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(f0+60*np.exp(-t*25))*t)*np.exp(-t*14)).astype(np.float32)
    def slam():   # big wooden platform landing: low thud + short board rattle
        t=np.arange(int(SR*0.5))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.0008); x=np.convolve(x,np.ones(k)/k,'same')
        return (np.sin(2*np.pi*(52+70*np.exp(-t*20))*t)*np.exp(-t*8)*1.2+0.35*x*np.exp(-t*25)+0.3*np.sin(2*np.pi*240*t)*np.exp(-t*30)).astype(np.float32)
    def cardboard():   # box tumbling: dull papery thump
        t=np.arange(int(SR*0.18))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.002); x=np.convolve(x,np.ones(k)/k,'same')
        return ((0.8*x+np.sin(2*np.pi*120*t))*np.exp(-t*28)).astype(np.float32)
    def clink():   # wire hanger
        t=np.arange(int(SR*0.4))/SR; return ((np.sin(2*np.pi*2630*t)+0.6*np.sin(2*np.pi*4110*t))*np.exp(-t*14)).astype(np.float32)
    def roll(d=0.45):   # casters on a wood floor
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.003); y=np.convolve(x,np.ones(k)/k,'same')
        return ((y*0.7+0.2*np.sin(2*np.pi*48*t)*np.sign(np.sin(2*np.pi*22*t)))*np.sin(np.pi*t/d)).astype(np.float32)
    def click():   # door latch
        t=np.arange(int(SR*0.08))/SR; return ((np.sin(2*np.pi*1800*t)+np.sin(2*np.pi*640*t))*np.exp(-t*70)).astype(np.float32)
    def mar(fq,d=0.45):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.25*np.sin(2*np.pi*4*fq*t)*np.exp(-t*30))*np.exp(-t*9)).astype(np.float32)
    def tick():
        t=np.arange(int(SR*0.03))/SR; return (np.sin(2*np.pi*3200*t)*np.exp(-t*160)).astype(np.float32)
    def chime(fq=1760.0,d=0.9):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.4*np.sin(2*np.pi*fq*2.76*t)*np.exp(-t*9))*np.exp(-t*4.5)).astype(np.float32)
    def soft(d=0.3):   # cloth into a basket
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.006); y=np.convolve(x,np.ones(k)/k,'same'); return (y*np.exp(-t*12)).astype(np.float32)
    def wood(fq):
        t=np.arange(int(SR*0.08))/SR; return ((np.sin(2*np.pi*fq*t)+0.3*np.sin(2*np.pi*2.7*fq*t))*np.exp(-t*60)).astype(np.float32)
    def snap():
        t=np.arange(int(SR*0.05))/SR; x=rng.standard_normal(len(t)); return ((x*0.6+np.sin(2*np.pi*2100*t))*np.exp(-t*110)).astype(np.float32)
    def kal(fq,d=0.7):   # kalimba-ish: sine + inharmonic partial, fast decay
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.35*np.sin(2*np.pi*fq*5.4*t)*np.exp(-t*25))*np.exp(-t*6)).astype(np.float32)
    def swish(d=0.35):   # curtain on a rail
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=x-np.convolve(x,np.ones(4)/4,'same'); return (y*0.6*np.sin(np.pi*t/d)).astype(np.float32)
    def rumble(d=0.5):   # sliding door on a track
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.005); y=np.convolve(x,np.ones(k)/k,'same'); return ((y+0.2*np.sin(2*np.pi*70*t))*np.sin(np.pi*t/d)).astype(np.float32)
    def creak(d=0.4):
        t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(300+120*np.sin(2*np.pi*7*t))*t)*0.5*np.sin(np.pi*t/d)).astype(np.float32)
    def ep(fq,d=0.9):   # soft electric piano
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t+0.8*np.sin(2*np.pi*fq*2*t)*np.exp(-t*8)))*np.exp(-t*4)*np.minimum(1,t*200)).astype(np.float32)
    # bed: 100 bpm shaker + four-chord electric piano (F major)
    CH=[(349.2,440.0,523.3),(293.7,349.2,440.0),(233.1,293.7,349.2),(261.6,329.6,392.0)]
    for i,f in enumerate(range(1,NF-10,9)):
        add(f,swish(0.07),0.10 if i%2 else 0.05)
        if i%4==0:
            for q in CH[(i//8)%4]: add(f,ep(q,0.9),0.05)
    # opening: pans clang down, pizza box slaps, old bed leaves, cabinet slams at frame 26
    add(1,clink(),0.25); add(13,knock(),0.4); add(15,clink(),0.4); add(18,clink(),0.25); add(17,cardboard(),0.45)
    add(4,whoosh(0.35),0.3); add(20,whoosh(0.3),0.2); add(24,slam(),0.75); add(46,whoosh(0.3),0.2); add(59,thud(),0.45)
    for f in (84,98,170,244): add(f,whoosh(0.35),0.3)
    add(86,roll(0.5),0.35); add(100,soft(0.25),0.35); add(112,creak(0.5),0.3); add(129,thud(0.3,60),0.6); add(130,soft(0.3),0.4); add(146,creak(0.5),0.25); add(161,knock(),0.4)
    add(180,whoosh(0.35),0.25); add(193,slam(),0.45); add(200,pop(),0.35); add(214,pop(),0.35); add(218,clink(),0.15)
    add(252,whoosh(0.3),0.2); add(265,thud(),0.35); add(270,pop(),0.35); add(280,roll(0.55),0.45); add(294,click(),0.4); add(297,click(),0.4); add(309,roll(0.4),0.35)
    add(328,whoosh(0.35),0.25); add(341,slam(),0.4); add(350,rumble(0.45),0.45); add(365,clink(),0.12); add(378,rumble(0.4),0.4); add(391,knock(),0.3); add(398,soft(0.3),0.3)
    add(430,roll(0.4),0.35); add(452,pop(),0.35)
    for f in (464,472,485,493,504,512): add(f,clink(),0.13)
    add(524,roll(0.35),0.3); add(540,creak(0.5),0.3); add(555,thud(0.3,60),0.55); add(556,soft(0.35),0.4); add(562,click(),0.3)
    for i,f in enumerate((566,576,586,596)): add(f,chime([1046.5,1318.5,1568.0,1318.5][i],1.0),0.14)
    for i,(a2,*_) in enumerate(CAPS): add(a2+2,wood([880,1175,990,1320,880,1175,990,880,1320][i]),0.35)
    for i,q in enumerate((523.3,659.3,784.0)): add(616+4*i,ep(q,0.9),0.35)
    add(NR+1,whoosh(0.5),0.4); add(NR+22,ep(1046.5,0.9),0.35)
    out=np.tanh(out*0.9)*0.8; st=np.stack([out,out],1)
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    src,bp,ap,dst=sys.argv[1:5]
    BEF=cv2.resize(cv2.imread(bp),(W,H)); AFT=cv2.resize(cv2.imread(ap),(W,H))
    def rawframe(f):
        p=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'select=eq(n\\,{f-1})','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
        return np.frombuffer(p.stdout,np.uint8).reshape(H,W,3).copy()
    FIRST=rawframe(1); overlay(FIRST,1)
    if len(sys.argv)>5:
        for f in [int(x) for x in sys.argv[5].split(',')]:
            fr=ending(f,BEF,AFT) if f>NR else rawframe(f)
            if f<=NR: overlay(fr,f)
            cv2.imwrite(f'{dst}_{f:04d}.jpg',fr,[cv2.IMWRITE_JPEG_QUALITY,88])
        sys.exit()
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep13.wav'; sfx(wav)
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-af',f'volume={GAIN}dB,alimiter=limit=0.6:attack=1:release=60:level=false','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
    f=0
    while f<NR:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f+=1; fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); overlay(fr,f); enc.stdin.write(fr.tobytes())
    print('rendered frames',f)
    for g in range(NR+1,NF+1): enc.stdin.write(ending(g,BEF,AFT).tobytes())
    enc.stdin.close(); rc=enc.wait(); print('rc',rc)
    if rc==0: os.rename(dst+'.tmp.mp4',dst)
