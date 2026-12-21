# EP-11 overlay (64 sq ft bedroom, 8 x 8 ft: bed goes up 4 ft, closet = 2 rolling carts under it, wall-hung desk, shelf over the door,
# ottoman = laundry basket; MORNING / NIGHT beats). NEW OPENING RULE test #1: frame 1 = messy room + a giant "64 SQ FT" label,
# the platform lands at 0.97 s; no person before step 5.
# Captions: cobalt / coral / lemon / mint; the size label is huge and straight (no tilt; EP-10 two tilted stickers centred, EP-09 right,
# EP-08 left). No retime (EP-10 used a SEG retime; this grid is native 30 fps with steps at 1.1 / 3.5 / 6.2 / 8.7 / 11.3 s).
# Own sfx set: cardboard tumble + hanger clink + platform slam in the opening, caster rolls, door click, lid knocks, a soft
# marimba/clock-tick bed (EP-10 drum groove, EP-09 shaker), music-box notes at night.
# Usage: python post_ep11.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,690,780
GAIN=os.environ.get('GAIN','12.7')   # measured: 12.7 dB -> -14.3 LUFS, true peak -4.2 dBTP
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COB=(47,93,168,255); COR=(238,108,77,255); LEM=(242,201,76,255); MIN=(143,211,193,255); WINE=(58,30,42,255); WHITE=(255,255,255,255); INK=(31,36,48,255)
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
BIG=sticker('64 SQ FT',210,COB,pad=(48,30),rad=34)            # the size label: biggest thing on frame 1
SUB=sticker('BED + CLOSET + DESK?',70,LEM,INK)
DIM=pill('8 FT × 8 FT  ·  2.4 × 2.4 M')
CAPS=[(32,95,'BED GOES UP 4 FT','1/5',COR,WHITE),(104,176,'THE CLOSET ROLLS OUT','2/5',MIN,INK),
      (186,250,'DESK UNDER THE WINDOW','3/5',LEM,INK),(262,328,'SHELF OVER THE DOOR','4/5',COB,WHITE),(340,398,'STOOL = LAUNDRY BASKET','5/5',COR,WHITE),
      (406,454,'ALL IN 64 SQ FT',None,COB,WHITE),(462,538,'MORNING: PICK A SHIRT',None,MIN,INK),(548,610,'NIGHT: SHE SLEEPS UP TOP',None,LEM,INK),
      (618,690,'FLOOR FREE: 25% → 42%','+ A CLOSET + A DESK',COR,WHITE)]
CAPI=[(a,b,sticker(t,76,bg,fg),pill(n) if n else None) for a,b,t,n,bg,fg in CAPS]
LB=sticker('BEFORE',56,WINE); LA=sticker('AFTER',56,COR); E2=sticker('SLEEP UP HERE? YES OR NO',72,LEM,INK)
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
    k=sm((f-550)/10.0)*(1-sm((f-606)/8.0))
    if k>0:   # NIGHT: room dims, warm reading-lamp glow on the platform (upper middle of frame)
        global NG
        if NG is None:
            yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-470)/560.0)**2+((yy-820)/600.0)**2); g=np.clip(1-r,0,1)**1.5
            NG=(np.stack([0.52-0.34*g,0.46-0.32*g,0.36-0.32*g],2).astype(np.float32), (g[...,None]*np.array([8,36,62],np.float32)))
        fr[:]=np.clip(fr.astype(np.float32)*(1-k*NG[0])+k*NG[1],0,255).astype(np.uint8)
    if f<=95:   # hook: giant size label from frame 1 (no pop-in: it must be readable at 0.0 s), the promise under it, dims pill
        al=1 if f<90 else max(0,(95-f)/5)
        sb=1.0+0.03*np.sin(f*0.25)   # label breathes slightly: never a frozen block
        im=cv2.resize(BIG,None,fx=sb,fy=sb,interpolation=cv2.INTER_LINEAR); put(fr,im,(W-im.shape[1])/2,70,al)
        put(fr,SUB,(W-SUB.shape[1])/2,70+BIG.shape[0]+4,al)
        if f>=12: centre(fr,DIM,70+BIG.shape[0]+SUB.shape[0]+44,f,12,95)
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            y=1700 if a==CAPS[0][0] else (1660 if a==CAPS[6][0] else 300)   # step 1 sits under the hook label; MORNING: she stands mid-frame
            if ni is not None: centre(fr,ni,y-ci.shape[0]/2-40,f,a,b)
            centre(fr,ci,y,f,a+2,b)
FIRST=None
LAY=None
def layout(BEF,AFT):
    fr=np.empty((H,W,3),np.uint8); fr[:]=(42,30,58)
    for im,y0 in ((BEF,330),(AFT,1110)):
        c=im[330:1690]; r=cv2.resize(c,None,fx=0.56,fy=0.56,interpolation=cv2.INTER_AREA); h,w=r.shape[:2]; x=(W-w)//2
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
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(11)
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
    # bed: 100 bpm clock tick on beats, marimba arpeggio every 2 beats (F major: F A C E)
    beat=18; M=[349.2,440.0,523.3,659.3,523.3,440.0]
    for i,f in enumerate(range(1,NF-10,beat)):
        add(f,tick(),0.12 if i%2 else 0.18)
        if i%2==0: add(f,mar(M[(i//2)%6],0.5),0.10)
    # opening (frame 1 on): box tumbles, shirt + hanger drop, mess whooshes out, platform slams down at frame 29
    add(1,cardboard(),0.5); add(14,cardboard(),0.55); add(17,cardboard(),0.3); add(2,clink(),0.25); add(13,soft(0.25),0.4); add(9,thud(0.2,90),0.25)
    add(5,whoosh(0.35),0.35); add(8,whoosh(0.35),0.3); add(10,whoosh(0.5),0.3); add(27,slam(),0.75)
    add(40+1,pop(),0.4); add(50+1,pop(),0.4); add(60,whoosh(0.3),0.25); add(72,thud(),0.45)
    for f in (98,101,272,366): add(f,whoosh(0.35),0.3)                     # mess leaves at each step
    add(104,roll(0.55),0.5); add(114,roll(0.55),0.45); add(128,pop(),0.35)  # carts roll in
    add(140,roll(0.4),0.4); add(152,knock(),0.25); add(164,roll(0.4),0.35); add(176,knock(),0.25); add(148,roll(0.4),0.3); add(172,roll(0.4),0.3)
    for f in (186,260): add(f,whoosh(0.35),0.25); add(f+13,thud(),0.5)
    for f in (204,282,290,298,316,340): add(f,pop(),0.4)
    for k2,f in enumerate((284,292,300)): add(f+6,cardboard(),0.3)
    add(298,whoosh(0.3),0.2); add(311,click(),0.5); add(312,knock(),0.3)     # door swings shut
    add(352,knock(),0.35); add(366,soft(0.35),0.5); add(372,soft(0.3),0.35); add(388,knock(),0.4)   # lid up, laundry in, lid down
    add(470,roll(0.4),0.4); add(482,knock(),0.25); add(474,clink(),0.2); add(522,roll(0.4),0.35); add(534,knock(),0.25)
    for i,f in enumerate((556,568,580,592)): add(f,chime([1396.9,1760.0,2093.0,1760.0][i],1.0),0.16)
    for i,(a2,*_) in enumerate(CAPS): add(a2+2,wood([880,1175,990,1320,880,1175,990,1320,1175][i]),0.35)
    add(618,mar(349.2,0.6),0.4); add(622,mar(440,0.6),0.4); add(626,mar(523.3,0.9),0.45)
    add(NR+1,whoosh(0.5),0.4); add(NR+24,mar(698.5,0.8),0.45); add(NR+30,chime(1760,0.8),0.2)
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
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep11.wav'; sfx(wav)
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
