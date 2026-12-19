# EP-10 overlay (a teen got a drum kit for Christmas, his room is 70 sq ft: daybed with drawers, kit on a riser, foam panels, guitars on the
# wall, closet = desk; day = band practice / night = asleep): captions in plum/teal/tangerine, hook text centred at the top with opposite
# tilts (EP-09 right, EP-08 left, EP-07 centred lower), cymbal crash + sticks clatter from frame 1, before|after ending with a push-in
# that loops back into frame 1 (own sfx set: kick/snare/hi-hat groove instead of a shaker bed, crash on the hook and on the kit landing,
# drum fill during DAY, soft music-box notes at night).
# Usage: python post_ep10.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
# Audio: fixed gain +11 dB + limiter 0.6 -> about -14 LUFS, true peak below -1 dBFS (0.8 limit overshot to +0.8 dBTP after AAC).
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,780,870
# Retime (dup_check: EP-08/09 montage grids must not repeat): source frames are remapped per beat, so the on-screen rhythm differs from EP-08
SEG=[(1,97,1.0),(98,175,1.15),(176,255,1.3),(256,343,1.0),(344,433,1.25),(434,505,1.0),(506,553,1.2),(554,643,1.3),(644,705,1.1),(706,780,1.0)]
MAP=[]
for _a,_b,_s in SEG:
    for _k in range(round((_b-_a+1)/_s)): MAP.append(min(_b,_a+int(_k*_s)))
NRo=len(MAP); NFo=NRo+NF-NR   # 699 + 90 output frames = 26.3 s
def S2O(f): return f if f<=97 else (next((i+1 for i,m in enumerate(MAP) if m>=f),NRo) if f<=NR else NRo+(f-NR))
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
BLUE=(91,58,110,255); YEL=(242,140,56,255); COR=(42,157,143,255); NAVY=(27,31,58,255); WHITE=(255,255,255,255); INK=(29,35,50,255)
def sticker(text,size,bg,fg=WHITE,tilt=0.0,pad=(36,22),maxw=980):
    f=ImageFont.truetype(FB,size)
    while f.getbbox(text)[2]-f.getbbox(text)[0]>maxw-2*pad[0]: size-=3; f=ImageFont.truetype(FB,size)
    b=f.getbbox(text); w=b[2]-b[0]+2*pad[0]; h=b[3]-b[1]+2*pad[1]
    im=Image.new('RGBA',(w+16,h+16),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((8,12,w+8,h+12),22,fill=(0,0,0,70)); d.rounded_rectangle((4,4,w+4,h+4),22,fill=bg,outline=WHITE,width=5)
    d.text((pad[0]+4-b[0],pad[1]+4-b[1]),text,font=f,fill=fg)
    if tilt: im=im.rotate(tilt,resample=Image.BICUBIC,expand=True)
    return np.array(im)
def pill(text): return sticker(text,50,NAVY,pad=(26,12))
HOOK=[(1,92,sticker('DRUMS FOR CHRISTMAS.',92,BLUE,tilt=2.0)),(1,92,sticker('HIS ROOM: 70 SQ FT.',96,YEL,INK,tilt=-2.0))]
HOOK3=(30,92,sticker('WHERE DOES HE SLEEP?',66,COR))
_C=[(100,170,'DAYBED WITH 2 DRAWERS','1/5',BLUE,WHITE),(177,250,'DRUMS GO ON A RISER','2/5',YEL,INK),
    (262,338,'FOAM ON 3 WALLS','3/5',COR,WHITE),(350,428,'GUITARS HANG UP','4/5',BLUE,WHITE),(440,500,'CLOSET = DESK','5/5',YEL,INK),
    (508,550,'ALL IN 70 SQ FT',None,COR,WHITE),(558,640,'DAY: BAND PRACTICE',None,BLUE,WHITE),(648,702,'NIGHT: LIGHTS OUT',None,YEL,INK),
    (708,780,'FLOOR FREE: 30% → 44%','+ A STAGE',COR,WHITE)]
CAPS=[(S2O(a),S2O(b),t,n,bg,fg) for a,b,t,n,bg,fg in _C]   # source frames -> output frames (after retime)
CAPI=[(a,b,sticker(t,76,bg,fg),pill(n) if n else None) for i,(a,b,t,n,bg,fg) in enumerate(CAPS)]
LB=sticker('BEFORE',56,NAVY); LA=sticker('AFTER',56,COR); E2=sticker('DRUMS OR GUITAR?',84,YEL,INK)
def put(fr,img,x,y,alpha=1.0,sc=1.0):
    if sc!=1.0: img=cv2.resize(img,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=img.shape[:2]; x=int(x-(w-img.shape[1])/2) if False else int(x); y=int(y); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or alpha<=0: return
    sub=img[y0-y:y1-y,x0-x:x1-x]; a=(sub[:,:,3:4].astype(np.float32)/255)*alpha
    roi=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(roi*(1-a)+sub[:,:,2::-1].astype(np.float32)*a).astype(np.uint8)
def popsc(f,a):  # sticker pop: 0.6 -> 1.08 -> 1.0 over 8 frames
    t=min(1,max(0,(f-a)/8.0)); return 0.6+0.48*np.sin(t*np.pi/2)**0.7-0.08*max(0,(t-0.6)/0.4)
def centre(fr,img,cy,f,a,b,fade=5):
    s=popsc(f,a) if f>1 else 1.0; al=1 if f<b-fade else max(0,(b-f)/fade); w,h=img.shape[1]*s,img.shape[0]*s
    put(fr,img,(W-w)/2,cy-h/2,al,s)
NG=None
def overlay(fr,f,fo=None):
    fo=f if fo is None else fo
    k=sm((f-646)/10.0)*(1-sm((f-700)/8.0))
    if k>0:   # 2 AM: room dims, warm glow along the floor by the bed (lower-left of frame)
        global NG
        if NG is None:
            yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-560)/620.0)**2+((yy-1250)/720.0)**2); g=np.clip(1-r,0,1)**1.5
            NG=(np.stack([0.50-0.32*g,0.44-0.30*g,0.34-0.30*g],2).astype(np.float32), (g[...,None]*np.array([6,34,58],np.float32)))
        fr[:]=np.clip(fr.astype(np.float32)*(1-k*NG[0])+k*NG[1],0,255).astype(np.uint8)
    for i,(a,b,im) in enumerate(HOOK):   # centred at the top, opposite tilts (EP-09: right, EP-08: left)
        if a<=f<=b:
            al=1 if f<b-5 else max(0,(b-f)/5); put(fr,im,(W-im.shape[1])/2,120 if i==0 else 120+HOOK[0][2].shape[0]+6,al)
    a,b,im=HOOK3
    if a<=f<=b:
        s=popsc(f,a); al=1 if f<b-5 else max(0,(b-f)/5); put(fr,im,(W-im.shape[1]*s)/2,1560,al,s)
    for a,b,ci,ni in CAPI:
        if a<=fo<=b:
            y=1640 if a==CAPS[6][0] else 330   # DAY beat: the drummer sits mid-frame -> caption at the bottom
            if ni is not None: centre(fr,ni,y-ci.shape[0]/2-40,fo,a,b)
            centre(fr,ci,y,fo,a+2,b)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
FIRST=None
LAY=None
def layout(BEF,AFT):
    fr=np.empty((H,W,3),np.uint8); fr[:]=(58,31,27)
    for im,y0 in ((BEF,330),(AFT,1110)):
        c=im[120:1480]; r=cv2.resize(c,None,fx=0.56,fy=0.56,interpolation=cv2.INTER_AREA); h,w=r.shape[:2]; x=(W-w)//2
        fr[y0:y0+h,x:x+w]=r
    return fr
def ending(f,BEF,AFT):
    global LAY
    if LAY is None: LAY=layout(BEF,AFT)
    k=f-NRo; t=sm(k/16.0)
    fr=(AFT.astype(np.float32)*(1-t)+LAY.astype(np.float32)*t).astype(np.uint8)
    put(fr,LB,40,345,t); put(fr,LA,40,1125,t)
    if k>=22: centre(fr,E2,215,f,NRo+22,NFo+50)
    if k>16:   # slow push-in on the end card so it never sits still (ritm: no static run over 3 s)
        z=1+0.07*(k-16)/(NF-NR-16); cw,ch=int(W/z),int(H/z); x0,y0=(W-cw)//2,(H-ch)//2
        fr=cv2.resize(fr[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR)
    if k>NF-NR-10 and FIRST is not None:   # last 10 frames: dissolve back into frame 1 (loop)
        a=(k-(NF-NR-10))/10.0; fr[:]=(fr.astype(np.float32)*(1-a)+FIRST.astype(np.float32)*a).astype(np.uint8)
    return fr
SR=44100
def sfx(path):
    n=int(SR*NFo/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(23)
    def add(f,sig,g=1.0,raw=False):
        f=f if raw else S2O(f); i=int((f-1)/FPS*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
    def mar(fq,d=0.45):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.25*np.sin(2*np.pi*4*fq*t)*np.exp(-t*30))*np.exp(-t*9)).astype(np.float32)
    def pop():
        t=np.arange(int(SR*0.09))/SR; return (np.sin(2*np.pi*(900-5000*t)*t)*np.exp(-t*45)).astype(np.float32)
    def knock():
        t=np.arange(int(SR*0.12))/SR; return ((np.sin(2*np.pi*180*t)+0.5*np.sin(2*np.pi*410*t))*np.exp(-t*40)).astype(np.float32)
    def whoosh(d=0.4):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.0015); y=np.convolve(x,np.ones(k)/k,'same'); return (y*np.sin(np.pi*t/d)**2).astype(np.float32)
    def thud():
        t=np.arange(int(SR*0.25))/SR; return (np.sin(2*np.pi*(70+60*np.exp(-t*25))*t)*np.exp(-t*14)).astype(np.float32)
    def pluck(fq,d=0.5):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.4*np.sin(2*np.pi*2*fq*t)+0.15*np.sin(2*np.pi*3*fq*t))*np.exp(-t*7)).astype(np.float32)
    def chime(fq=1760.0,d=0.9):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.4*np.sin(2*np.pi*fq*2.76*t)*np.exp(-t*9))*np.exp(-t*4.5)).astype(np.float32)
    def tap():
        t=np.arange(int(SR*0.06))/SR; return (np.sin(2*np.pi*1200*t)*np.exp(-t*80)).astype(np.float32)
    def bang(d=0.35):   # wooden door hitting a dresser: low knock + short noise burst
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.0006); x=np.convolve(x,np.ones(k)/k,'same')
        return ((np.sin(2*np.pi*(95+40*np.exp(-t*30))*t)*1.2+0.5*x*np.exp(-t*35)+0.4*np.sin(2*np.pi*230*t))*np.exp(-t*16)).astype(np.float32)
    def glide(d=0.6):   # roller on a track
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.004); y=np.convolve(x,np.ones(k)/k,'same')
        return ((y*0.8+0.15*np.sin(2*np.pi*60*t))*np.sin(np.pi*t/d)).astype(np.float32)
    def wood(fq):   # woodblock
        t=np.arange(int(SR*0.08))/SR; return ((np.sin(2*np.pi*fq*t)+0.3*np.sin(2*np.pi*2.7*fq*t))*np.exp(-t*60)).astype(np.float32)
    def bell(fq,d=1.4):
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*fq*t)+0.3*np.sin(2*np.pi*2.0*fq*t)*np.exp(-t*3)+0.2*np.sin(2*np.pi*3.01*fq*t)*np.exp(-t*6))*np.exp(-t*3.2)).astype(np.float32)
    def shaker(d=0.09):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=x-np.convolve(x,np.ones(6)/6,'same'); return (y*np.exp(-t*40)).astype(np.float32)
    def clap():
        t=np.arange(int(SR*0.12))/SR; x=rng.standard_normal(len(t)); k=int(SR*0.0004); y=np.convolve(x,np.ones(k)/k,'same'); return (y*(np.exp(-t*55)+0.4*np.exp(-((t-0.012)*400)**2))).astype(np.float32)
    def boing(fq=180.0,d=0.35):   # rubber ball bounce
        t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(fq+120*np.exp(-t*18))*t)*np.exp(-t*12)).astype(np.float32)
    def clank(d=0.5):   # iron dumbbell on wood
        t=np.arange(int(SR*d))/SR; return ((np.sin(2*np.pi*620*t)+0.6*np.sin(2*np.pi*1710*t)+0.4*np.sin(2*np.pi*2930*t))*np.exp(-t*9)+0.8*np.sin(2*np.pi*90*t)*np.exp(-t*30)).astype(np.float32)
    def sleigh(d=0.6):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=x-np.convolve(x,np.ones(3)/3,'same')
        return (y*0.5*(0.6+0.4*np.sin(2*np.pi*14*t))*np.exp(-t*4)+0.3*np.sin(2*np.pi*3520*t)*np.exp(-t*8)).astype(np.float32)
    def kick():
        t=np.arange(int(SR*0.3))/SR; return (np.sin(2*np.pi*(55+90*np.exp(-t*30))*t)*np.exp(-t*11)).astype(np.float32)
    def snare(d=0.22):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); return ((0.7*x*np.exp(-t*22))+0.6*np.sin(2*np.pi*190*t)*np.exp(-t*30)).astype(np.float32)
    def hat(d=0.06):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=x-np.convolve(x,np.ones(3)/3,'same'); return (y*np.exp(-t*70)).astype(np.float32)
    def crash(d=1.6):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=x-np.convolve(x,np.ones(2)/2,'same')
        return ((y*0.8+0.25*np.sin(2*np.pi*3150*t)*rng.standard_normal(len(t))*0.3)*np.exp(-t*2.6)).astype(np.float32)
    def stick():   # wooden drumstick clatter on the floor
        t=np.arange(int(SR*0.07))/SR; return ((np.sin(2*np.pi*2300*t)+0.6*np.sin(2*np.pi*3600*t))*np.exp(-t*90)).astype(np.float32)
    C=[293.7,370.0,440.0,587.3]
    beat=15   # 120 bpm groove: kick on 1 and 3, snare on 2 and 4, hats on 8ths (soft, under everything)
    for i,f in enumerate(range(1,NFo-10,beat)):
        add(f,hat(),0.10 if i%2 else 0.16,True)
        if i%4==0: add(f,kick(),0.32,True)
        if i%4==2: add(f,snare(),0.14,True)
    for i,f in enumerate(range(1,NFo-10,30)): add(f,pluck(C[(i//2)%4],0.6),0.08,True)
    add(1,crash(),0.5); add(1,kick(),0.6); add(3,snare(0.25),0.35)                      # the hit that starts the video
    for f2,g in ((14,0.45),(17,0.3),(20,0.38),(22,0.22)): add(f2,stick(),g)            # sticks land on the floor
    add(4,knock(),0.3); add(12,thud(),0.35)                                              # gift lid pops and lands
    add(30,pluck(440,0.5),0.3); add(34,pluck(587.3,0.6),0.3)
    for f in range(78,95,3): add(f,whoosh(0.3),0.3)
    DROP=[100,168,184,350,440]; POP=[124,262,280,298,384,470,482,516,560,652]
    for f in DROP: add(f+12,thud(),0.5); add(f,whoosh(0.35),0.25)
    for f in POP: add(f,pop(),0.42)
    add(201,crash(1.2),0.3)                                                               # kit lands, cymbal rings
    add(138,glide(0.45),0.4); add(152,knock(),0.3); add(164,glide(0.45),0.35); add(178,knock(),0.28)   # drawers out / in
    for k2 in range(2): add(360+6*k2,pluck([196.0,246.9][k2],0.9),0.3)                                 # guitars: open strings ring
    for k2 in range(8): add(566+k2*4,snare(0.12),0.22+0.02*k2)                                          # DAY: drum fill
    add(600,crash(1.4),0.35); add(600,kick(),0.5)
    for i,f in enumerate((656,668,680,692)): add(f,chime([1174.7,1480.0,1760.0,1480.0][i],1.0),0.16)     # NIGHT: music-box notes
    for i,(a2,*_) in enumerate(CAPS): add(a2+2,wood([990,1320,880,1175,990,1320,880,1175,1320][i]),0.35,True)
    add(708,pluck(293.7,0.6),0.4); add(712,pluck(370.0,0.6),0.4); add(716,pluck(440,0.9),0.45)
    add(NR+1,whoosh(0.5),0.4); add(NR+26,crash(1.0),0.3); add(NR+30,pluck(587.3,0.8),0.45); add(NR+40,kick(),0.4)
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
        for f in [int(x) for x in sys.argv[5].split(',')]:   # output frame numbers
            fr=ending(f,BEF,AFT) if f>NRo else rawframe(MAP[f-1])
            if f<=NRo: overlay(fr,MAP[f-1],f)
            cv2.imwrite(f'{dst}_{f:04d}.jpg',fr,[cv2.IMWRITE_JPEG_QUALITY,88])
        sys.exit()
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep10.wav'; sfx(wav)
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-af','volume=11dB,alimiter=limit=0.6:attack=1:release=60:level=false','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
    f=0; fo=0
    while f<NR and fo<NRo:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f+=1
        while fo<NRo and MAP[fo]==f:
            fo+=1; fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); overlay(fr,f,fo); enc.stdin.write(fr.tobytes())
    print('rendered frames',fo)
    for g in range(NRo+1,NFo+1): enc.stdin.write(ending(g,BEF,AFT).tobytes())
    enc.stdin.close(); rc=enc.wait(); print('rc',rc)
    if rc==0: os.rename(dst+'.tmp.mp4',dst)
