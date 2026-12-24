# EP-14 overlay (90 sq ft: raised floor, bed rolls out from under it, half-way sofa, desk + closet on top, floor hatch; WORK / MOVIE / NIGHT beats).
# NEW OPENING RULE test #4: frame 1 = messy room + huge "90 SQ FT" (marigold letters, bottom right, no card; promise on top); platform lands at 0.87 s.
# Steps at 1.0 / 3.1 / 6.1 / 8.4 / 11.5 s (EP-13 1.0/2.9/5.7/8.2/11.0). Bed: brushed kalimba arpeggio (D major).
# Usage: python post_ep14.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,690,780
GAIN=os.environ.get('GAIN','11.4')   # measured: 12.2 dB -> -13.3 LUFS
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COB=(240,167,46,255); COR=(58,79,181,255); LEM=(207,230,223,255); MIN=(241,185,180,255); WINE=(51,32,63,255); WHITE=(255,255,255,255); INK=(51,48,44,255); CREAM=(251,248,241,255)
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
def bigtext():
    im=Image.new('RGBA',(700,520),(0,0,0,0)); d=ImageDraw.Draw(im); a=ImageFont.truetype(FB,330); b=ImageFont.truetype(FB,140)
    d.text((680,-30),'90',font=a,fill=COB,anchor='ra',stroke_width=14,stroke_fill=INK); d.text((680,318),'SQ FT',font=b,fill=WHITE,anchor='ra',stroke_width=12,stroke_fill=INK); return np.array(im)
BIG=bigtext()
SUB=sticker('BED + SOFA + OFFICE + CLOSET?',58,MIN,INK,tilt=-1.5)
DIM=pill('10′2″ × 8′10″  ·  3.1 × 2.7 M')
CAPS=[(30,82,'RAISE THE FLOOR 16 INCHES','1/5',COR,WHITE),(92,168,'BED ROLLS OUT FROM UNDER IT','2/5',COB,INK),
      (182,240,'HALFWAY, IT\'S A SOFA','3/5',MIN,INK),(252,338,'OFFICE + CLOSET ON TOP','4/5',COR,WHITE),(346,394,'FLOOR HATCH FOR LUGGAGE','5/5',COB,INK),
      (402,430,'ALL IN 90 SQ FT',None,MIN,INK),(440,476,'9 AM: WORK',None,LEM,INK),(490,534,'8 PM: MOVIE',None,COB,INK),(550,606,'11 PM: BED',None,MIN,INK),
      (616,690,'DAY FLOOR: 46% → 76%','50% WITH THE BED OUT',COR,WHITE)]
CAPI=[(a,b,sticker(t,76,bg,fg),pill(n) if n else None) for a,b,t,n,bg,fg in CAPS]
LB=sticker('BEFORE',56,INK); LA=sticker('AFTER',56,COR); E2=sticker('SLEEP UNDER THE FLOOR?',74,COB,INK)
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
    k=sm((f-540)/10.0)*(1-sm((f-600)/8.0))
    if k>0:   # NIGHT: room dims, the lamp inside the wall-bed cabinet glows
        global NG
        if NG is None:
            yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-600)/600.0)**2+((yy-1050)/760.0)**2); g=np.clip(1-r,0,1)**1.4
            NG=(np.stack([0.52-0.34*g,0.46-0.32*g,0.36-0.32*g],2).astype(np.float32), (g[...,None]*np.array([10,40,66],np.float32)))
        fr[:]=np.clip(fr.astype(np.float32)*(1-k*NG[0])+k*NG[1],0,255).astype(np.uint8)
    if f<=83:   # hook: size label on top (EP-12 low-left: opening_check 0.62 FAIL when low)
        al=1 if f<78 else max(0,(83-f)/5)
        sb=1.0+0.03*np.sin(f*0.25); im=cv2.resize(BIG,None,fx=sb,fy=sb,interpolation=cv2.INTER_LINEAR)
        put(fr,im,890-im.shape[1],930,al); put(fr,SUB,(W-SUB.shape[1])/2,150,al)
        if f>=12: put(fr,DIM,(890-DIM.shape[1]),1462,al*min(1,(f-12)/6))
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            y=400 if a==CAPS[0][0] else 1340 if a in (CAPS[6][0],CAPS[8][0]) else 300
            if ni is not None: centre(fr,ni,y-ci.shape[0]/2-40,f,a,b)
            centre(fr,ci,y,f,a+2,b)
FIRST=None
LAY=None
def layout(BEF,AFT):
    fr=np.empty((H,W,3),np.uint8); fr[:]=(63,32,51)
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
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(14)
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
    # bed: 90 bpm brushes + kalimba arpeggio (D major)
    AR=[293.7,440.0,587.3,740.0,587.3,440.0, 246.9,370.0,493.9,587.3,493.9,370.0, 196.0,293.7,392.0,493.9,392.0,293.7, 220.0,329.6,440.0,554.4,440.0,329.6]
    for i,f in enumerate(range(1,NF-10,10)):
        add(f,soft(0.12),0.16 if i%2 else 0.08); add(f,kal(AR[i%24],0.8),0.10)
    # opening: suitcase falls off the wardrobe, pillow flies, old bed leaves, platform slams at frame 26
    add(1,whoosh(0.3),0.3); add(15,cardboard(),0.6); add(17,knock(),0.4); add(18,soft(0.25),0.4); add(4,whoosh(0.35),0.3); add(20,whoosh(0.3),0.2); add(24,slam(),0.8)
    add(76,whoosh(0.35),0.3); add(96,roll(0.85),0.5); add(121,thud(0.25,60),0.45); add(146,roll(0.6),0.4); add(163,knock(),0.35)
    add(182,roll(0.6),0.45); add(192,soft(0.3),0.45); add(195,pop(),0.3); add(236,roll(0.45),0.35)
    add(250,whoosh(0.35),0.25); add(263,slam(),0.45); add(266,pop(),0.3); add(271,pop(),0.3); add(284,whoosh(0.35),0.25); add(297,slam(),0.45); add(304,rumble(0.45),0.45); add(317,clink(),0.12); add(326,rumble(0.45),0.4)
    add(344,creak(0.45),0.3); add(360,knock(),0.35); add(378,creak(0.35),0.2); add(391,thud(0.25,80),0.5); add(404,soft(0.3),0.3)
    for f in range(446,474,4): add(f,tick(),0.18)
    add(476,roll(0.45),0.4); add(482,swish(0.45),0.4); add(488,pop(),0.3); add(500,click(),0.25); add(538,roll(0.55),0.45); add(556,soft(0.35),0.4); add(560,click(),0.3)
    for i,f in enumerate((566,577,588)): add(f,chime([880.0,1108.7,1318.5][i],1.0),0.13)
    add(604,roll(0.45),0.3)
    for i,(a2,*_) in enumerate(CAPS): add(a2+2,wood([740,988,880,1175,990,1320,880,990,740,1175][i]),0.35)
    for i,q in enumerate((587.3,740.0,880.0)): add(616+4*i,kal(q,0.9),0.4)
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
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep14.wav'; sfx(wav)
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
