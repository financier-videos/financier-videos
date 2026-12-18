# RC-38: Rocco's office with the power off - darkened, cool night tint, warm candle glow + drawn candle (own asset from assets/toon/rocco_office.jpg)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im=Image.open('/home/user/financier-videos/assets/toon/rocco_office.jpg').convert('RGB'); W,H=im.size
a=np.asarray(im,np.float32)/255
night=a*np.array([0.30,0.33,0.52])
win=(np.mgrid[0:H,0:W][1]<0.53*W)&(np.mgrid[0:H,0:W][0]<0.49*H)&(np.mgrid[0:H,0:W][0]>0.08*H)
night[win]=a[win]*np.array([0.16,0.2,0.42])                       # power off: dark + blue
yy,xx=np.mgrid[0:H,0:W]
cx,cy=0.30*W,0.66*H
r=np.sqrt(((xx-cx)/(0.42*W))**2+((yy-cy)/(0.26*H))**2); g=np.clip(1-r,0,1)**1.3
warm=a*np.array([1.05,0.80,0.52])
out=night*(1-g[...,None])+warm*g[...,None]*0.95
o=Image.fromarray((out.clip(0,1)*255).astype(np.uint8))
d=ImageDraw.Draw(o,'RGBA'); s=W/1080
x0,y0=int(cx),int(cy)                                     # candle on the desk
for k in range(6,0,-1): d.ellipse([x0-60*k*s/2,y0-170*s-60*k*s/2,x0+60*k*s/2,y0-170*s+60*k*s/2],fill=(255,200,90,14))
d.rounded_rectangle([x0-28*s,y0-120*s,x0+28*s,y0+10*s],8,fill=(245,236,215,255),outline=(60,40,30,255),width=int(5*s))
d.ellipse([x0-48*s,y0-4*s,x0+48*s,y0+26*s],fill=(150,110,70,255),outline=(60,40,30,255),width=int(5*s))
d.line([x0,y0-120*s,x0,y0-140*s],fill=(40,30,25,255),width=int(5*s))
d.polygon([(x0,y0-215*s),(x0-20*s,y0-150*s),(x0,y0-135*s),(x0+20*s,y0-150*s)],fill=(255,190,60,255),outline=(200,90,20,255))
d.polygon([(x0,y0-185*s),(x0-9*s,y0-152*s),(x0,y0-143*s),(x0+9*s,y0-152*s)],fill=(255,250,200,255))
o.save('rocco_office_dark.jpg',quality=92)
