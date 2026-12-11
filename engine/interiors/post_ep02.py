# Overlay captions + storage counter on the rendered video (one encode), plus synth SFX. Usage: python3 post_ep02.py in.mp4 out.mp4 [stills f1,f2..]
import sys, subprocess, numpy as np, cv2, wave
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,NF=1080,1920,30,840
FB='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; FX='/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
def card(text,size=74,fg=(255,255,255),bg=(20,28,28,235),pad=(40,22),font=FB,radius=30,maxw=980):
    f=ImageFont.truetype(font,size)
    while f.getbbox(text)[2]-f.getbbox(text)[0]>maxw-2*pad[0]: size-=3; f=ImageFont.truetype(font,size)
    b=f.getbbox(text); w=b[2]-b[0]+2*pad[0]; h=size+2*pad[1]+8
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),radius,fill=bg); d.text((pad[0]-b[0],pad[1]-2),text,font=f,fill=fg)
    return np.array(im)
Y=(255,214,64,255); DK=(22,30,30)
CAPS=[(61,125,'THE BED GOES UP','1/9'),(126,165,'MATTRESS + SAFETY RAIL','2/9'),(166,255,'STAIRS = DRAWERS','3/9'),(256,345,'WARDROBE TO THE CEILING','4/9'),(346,380,'DESK UNDER THE BED','5/9'),(381,445,'3 MORE DRAWERS','6/9'),(446,495,'CHAIR TUCKS IN','7/9'),(496,565,'SHELVES ABOVE THE DESK','8/9'),(566,630,'RUG + PLANT. DONE.','9/9'),(631,705,'LIGHTS ON',None),(706,780,'67% OF THE FLOOR IS STILL FREE',None)]
CAPI=[(a,b,card(t,78),card(n,46,fg=DK,bg=Y,pad=(24,12),radius=22) if n else None) for a,b,t,n in CAPS]
H1=card('85 SQ FT',150,fg=DK,bg=Y,pad=(48,26),radius=40); H2=card('EVERY STEP IS A DRAWER',80)
E1=card('WHAT WOULD YOU FIT',84); E2=card('IN 85 SQ FT?',120,fg=DK,bg=Y,pad=(44,24),radius=36)
CNT=[(0,0),(200,14),(296,92),(412,97),(520,101)]   # frame -> cu ft (cumulative)
def cval(f):
    v=0
    for (fa,va),(fb,vb) in zip(CNT,CNT[1:]):
        if f>=fb: v=vb if f>=fb+14 else va+(vb-va)*(1-(1-(f-fb)/14.0)**3)
    return int(round(v))
LBL=card('STORAGE',44,fg=(255,255,255),bg=(20,28,28,235),pad=(26,14),radius=22,font=FX)
_cc={}
def cnt_img(v):
    if v not in _cc: _cc[v]=card(f'{v} cu ft',92,fg=DK,bg=Y,pad=(34,16),radius=30)
    return _cc[v]
def put(fr,img,cx,y,scale=1.0,alpha=1.0,left=None):
    if scale!=1.0: img=cv2.resize(img,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_LINEAR)
    h,w=img.shape[:2]; x=int(left if left is not None else cx-w/2); y=int(y-(h*(scale-1)/2 if scale!=1 else 0))
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    sub=img[y0-y:y1-y,x0-x:x1-x]; a=(sub[:,:,3:4].astype(np.float32)/255)*alpha
    roi=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(roi*(1-a)+sub[:,:,2::-1].astype(np.float32)*a).astype(np.uint8)
def pop(f,a): 
    t=min(1,(f-a)/6.0); return 0.82+0.18*(1-(1-t)**3), min(1,(f-a+1)/4.0)
def overlay(fr,f):
    if f<=60:
        s,al=(1,1) if f<4 else (1,1); fade=1 if f<52 else max(0,(60-f)/8.0)
        if f<=34: put(fr,H2,W/2,96,1.0,1.0)
        else: put(fr,H1,W/2,120,1.0,fade); put(fr,H2,W/2,120+H1.shape[0]+18,1.0,fade)
    for a,b,ci,ni in CAPI:
        if a<=f<=b:
            s,al=pop(f,a); 
            if ni is not None: put(fr,ni,W/2,118,s,al)
            put(fr,ci,W/2,118+(74 if ni is not None else 20),s,al)
    if 61<=f<=780:
        v=cval(f); put(fr,LBL,0,1368,left=56); ci=cnt_img(v)
        bump=1.0
        for fb,_ in CNT[1:]:
            if fb<=f<fb+18: bump=1+0.10*np.sin(np.pi*(f-fb)/18.0)
        put(fr,ci,0,1368+LBL.shape[0]+10,bump,left=56)
    if f>=781:
        al=min(1,(f-781+1)/5.0)*(1 if f<834 else max(0,(840-f)/6.0)); put(fr,E1,W/2,120,1,al); put(fr,E2,W/2,120+E1.shape[0]+18,1,al)
# ---------- sfx ----------
SR=44100
def sfx(path):
    n=int(SR*NF/FPS); out=np.zeros(n,np.float32); rng=np.random.default_rng(7)
    def add(f,sig,g=1.0):
        i=int(f/FPS*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
    def thud(f0=70,d=0.28):
        t=np.arange(int(SR*d))/SR; s=np.sin(2*np.pi*(f0*t+ -60*t*t))*np.exp(-t*16); c=rng.standard_normal(len(t))*np.exp(-t*90)*0.35; return (s+c).astype(np.float32)
    def whoosh(d=0.42,up=True):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); k=np.linspace(0.02,0.35,len(t)) if up else np.linspace(0.35,0.02,len(t)); y=np.zeros(len(t)); a=0.0
        for i in range(len(t)): a+=k[i]*(x[i]-a); y[i]=a
        return (y*np.sin(np.pi*t/d)**2).astype(np.float32)
    def pop_(f0=520,d=0.12):
        t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(f0+900*t)*t)*np.exp(-t*30)).astype(np.float32)
    def slide(d=0.45):
        t=np.arange(int(SR*d))/SR; x=rng.standard_normal(len(t)); y=np.convolve(x,np.ones(40)/40,'same'); return (y*np.sin(np.pi*t/d)*2.2).astype(np.float32)
    def chime(fs=(880,1320,1760),d=1.4):
        t=np.arange(int(SR*d))/SR; return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(3+i)) for i,f in enumerate(fs)).astype(np.float32)/len(fs)
    def click(): 
        t=np.arange(int(SR*0.03))/SR; return (rng.standard_normal(len(t))*np.exp(-t*200)).astype(np.float32)
    for i,f in enumerate((1,4,8,12,16)): add(f,slide(0.3),0.6); add(f+6,pop_(520+i*90,0.1),0.4)
    for f in (36,39,42,45): add(f,whoosh(0.35,True),0.5)
    add(56,thud(55,0.3),0.4)
    for f in (61,126,256,381,586): add(f-2,whoosh(0.4,False),0.55); add(f+12,thud(),0.95)
    for f in (166,346,446,496): add(f-1,whoosh(0.42,False),0.55); add(f+12,thud(95,0.2),0.7)
    for f in (146,366,516,566): add(f,pop_(),0.5); add(f+4,pop_(680),0.35)
    for i in range(5): add(190+i*5,slide(0.35),0.6)
    for f in (404,650): add(f,slide(),0.7)
    add(283,slide(0.65),0.8); add(228,slide(0.35),0.4); add(428,slide(0.35),0.4)
    for fb,_ in CNT[1:]: add(fb,pop_(900,0.09),0.3); add(fb+12,pop_(1200,0.1),0.35)
    add(631,click(),0.9); add(632,chime(),0.5); add(781,whoosh(0.5,True),0.5); add(800,chime((660,990,1320),1.2),0.35)
    out=np.tanh(out*0.9)*0.8; st=np.stack([out,out],1)
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    if len(sys.argv)>3:
        for f in [int(x) for x in sys.argv[3].split(',')]:
            p=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'select=eq(n\\,{f-1})','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
            fr=np.frombuffer(p.stdout,np.uint8).reshape(H,W,3).copy(); overlay(fr,f); cv2.imwrite(f'{dst}_{f:04d}.jpg',fr,[cv2.IMWRITE_JPEG_QUALITY,88])
        sys.exit()
    sfx('/home/claude/interiors/ep02/work/sfx.wav')
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/home/claude/interiors/ep02/work/sfx.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
    f=0
    while True:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f+=1; fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); overlay(fr,f); enc.stdin.write(fr.tobytes())
    enc.stdin.close(); rc=enc.wait(); print('frames',f,'rc',rc)
    if rc==0:
        import os; os.rename(dst+'.tmp.mp4',dst)
