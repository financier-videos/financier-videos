from PIL import Image, ImageDraw, ImageFont
W,BH=1080,470
im=Image.new("RGBA",(W,BH),(240,234,222,255)); d=ImageDraw.Draw(im)
f=ImageFont.truetype("/home/user/financier-videos/assets/fonts/ArchivoBlack-Regular.ttf",76)
L=["“You skipped jury duty.","Pay $1,500 today!”"]
y=95
for i,s in enumerate(L):
    while d.textlength(s,font=f)>W-220 and f.size>50: f=ImageFont.truetype("/home/user/financier-videos/assets/fonts/ArchivoBlack-Regular.ttf",f.size-2)
for i,s in enumerate(L):
    tw=d.textlength(s,font=f); extra=130 if i==1 else 0; x=(W-tw-extra)/2
    d.text((x,y),s,font=f,fill=(0,0,0))
    if i==1:
        e=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
        em=Image.new("RGBA",(140,140),(0,0,0,0)); ImageDraw.Draw(em).text((0,0),"\u2696\ufe0f",font=e,embedded_color=True)
        em=em.resize((100,100),Image.LANCZOS); im.alpha_composite(em,(int(x+tw+30),int(y+2)))
    y+=120
im.save("band.png")
