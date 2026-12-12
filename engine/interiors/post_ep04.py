# EP-04 overlay (story arc: office by day, guest room by night): tilted "sticker" captions (upper-middle band, out of the Shorts UI zone),
# hook text + sound from frame 1, before|after ending that loops back into frame 1 (own sfx set: marimba + pops + knocks).
# Usage: python post_ep04.py render.mp4 before.jpg after.jpg out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NR,NF=1080,1920,30,1470,1620
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
BLUE=(58,110,165,255); YEL=(242,179,61,255); COR=(228,102,79,255); NAVY=(29,45,80,255); WHITE=(255,255,255,255); INK=(29,35,50,255)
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
HOOK=[(1,112,sticker('89 SQ FT OFFICE.',104,BLUE,tilt=-3)),(1,112,sticker('MOM ARRIVES TONIGHT.',66,COR,tilt=2))]
CAPS=[(128,262,'THE BED HIDES IN THE WALL','1/6',BLUE,WHITE),(272,372,'CABINETS ABOVE IT','2/6',COR,WHITE),
      (382,562,'A DESK UNDER THE WINDOW','3/6',YEL,INK),(572,722,'CLOSET WITH SLIDING DOORS','4/6',BLUE,WHITE),(732,862,'THIS SHELF BECOMES A NIGHTSTAND','5/6',COR,WHITE),
      (872,988,'THE DOOR SLIDES INTO THE WALL','6/6',YEL,INK),(996,1040,'WORK MODE: ON',None,BLUE,WHITE),(1046,1140,'9 AM: OFFICE',None,BLUE,WHITE),(1150,1250,'10 PM: GUEST ROOM',None,COR,WHITE),
      (1256,1308,'THE TEDDY KEEPS MOM COMPANY',None,YEL,INK),(1314,1370,'MORNING: BED BACK IN THE WALL',None,BLUE,WHITE),
      (1378,1470,'FLOOR FREE: 42% → 67%',None,YEL,INK)]
CAPI=[(a,b,sticker(t,66,bg,fg,tilt=(-2.5 if i%2 else 2.0)),pill(n) if n else None) for i,(a,b,t,n,bg,fg) in enumerate(CAPS)]
LB=sticker('BEFORE',56,NAVY); LA=sticker('AFTER',56,COR); E2=sticker('WOULD YOU SLEEP HERE?',78,YEL,INK,tilt=-2)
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
def overlay(fr,f):
    for i,(a,b,im) in enumerate(HOOK):
        if a<=f<=b: centre(fr,im,330 if i==0 else 330+HOOK[0][2].shape[0]/2+70,f,a if i==0 else 1,b)
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            y=380
            if ni is not None: centre(fr,ni,y-ci.shape[0]/2-40,f,a,b)
            centre(fr,ci,y,f,a+2,b)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
FIRST=None
LAY=None
def layout(BEF,AFT):
    fr=np.empty((H,W,3),np.uint8); fr[:]=(80,45,29)
    for im,y0 in ((BEF,330),(AFT,1110)):
        c=im[380:1420]; r=cv2.resize(c,None,fx=0.72,fy=0.72,interpolation=cv2.INTER_AREA); h,w=r.shape[:2]; x=(W-w)//2
        fr[y0:y0+h,x:x+w]=r
    return fr
def ending(f,BEF,AFT):
    global LAY
    if LAY is None: LAY=layout(BEF,AFT)
    k=f-NR; t=sm(k/16.0)
    fr=(AFT.astype(np.float32)*(1-t)+LAY.astype(np.float32)*t).astype(np.uint8)
    put(fr,LB,170,345,t); put(fr,LA,170,1125,t)
    if k>=22: centre(fr,E2,215,f,NR+22,NF+50)
    if k>16:   # slow push-in on the end card so it never sits still (ritm: no static run over 3 s)
        z=1+0.07*(k-16)/(NF-NR-16); cw,ch=int(W/z),int(H/z); x0,y0=(W-cw)//2,(H-ch)//2
        fr=cv2.resize(fr[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR)
    if k>NF-NR-10 and FIRST is not None:   # last 10 frames: dissolve back into frame 1 (loop)
        a=(k-(NF-NR-10))/10.0; fr[:]=(fr.astype(np.float32)*(1-a)+FIRST.astype(np.float32)*a).astype(np.uint8)
    return fr
SR=44100
def sfx(path):
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(23)
    def add(f,sig,g=1.0):
        i=int((f-1)/FPS*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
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
    C=[261.6,329.6,392.0,523.3]
    # bed: soft marimba arpeggio every 15 frames all the way through (no silence)
    for i,f in enumerate(range(1,NF-10,15)): add(f,mar(C[i%4]*(0.5 if i%8<4 else 0.667),0.4),0.16)
    add(1,mar(523.3,0.6),0.6); add(1,mar(659.3,0.6),0.45); add(1,whoosh(0.3),0.4)   # sound at 0.0
    for f in range(100,119,3): add(f,whoosh(0.3),0.3)
    DROP=[128,272,572,732,1015]; POP=[412,426,790,1000,1046,1236,1256]
    for f in DROP: add(f+12,thud(),0.5); add(f,whoosh(0.35),0.25)
    for f in POP: add(f,pop(),0.45)
    add(382,whoosh(0.4),0.35)
    for f in (470,528,620,682,768,832): add(f,knock(),0.45)
    add(880,whoosh(0.6),0.35); add(948,whoosh(0.6),0.3); add(974,knock(),0.4)
    add(205,whoosh(0.4),0.25); add(250,knock(),0.4)
    add(1150,whoosh(0.4),0.25); add(1176,whoosh(1.2),0.4); add(1224,thud(),0.6); add(1316,whoosh(1.0),0.35); add(1354,thud(),0.5)
    for i,(a,*_) in enumerate(CAPS): add(a+2,mar(C[(i+1)%4]*2,0.3),0.35)
    add(1030,mar(784,0.8),0.4); add(1034,mar(1046.5,0.8),0.3)
    add(1378,mar(392,0.6),0.4); add(1382,mar(523.3,0.6),0.4); add(1386,mar(659.3,0.9),0.45)
    add(NR+1,whoosh(0.5),0.4); add(NR+26,mar(659.3,0.5),0.5); add(NR+30,mar(784,0.8),0.5)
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
    wav=os.path.dirname(os.path.abspath(dst))+'/sfx_ep04.wav'; sfx(wav)
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-af','loudnorm=I=-16:TP=-1.5','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
    f=0
    while f<NR:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f+=1; fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); overlay(fr,f); enc.stdin.write(fr.tobytes())
    print('rendered frames',f)
    for g in range(NR+1,NF+1): enc.stdin.write(ending(g,BEF,AFT).tobytes())
    enc.stdin.close(); rc=enc.wait(); print('rc',rc)
    if rc==0: os.rename(dst+'.tmp.mp4',dst)
