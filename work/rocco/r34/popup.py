from PIL import Image, ImageDraw, ImageFont, ImageFilter
A="/home/user/financier-videos/assets/"
im=Image.open(A+"toon/penny_kitchen.jpg").convert("RGB").resize((1080,1920))
d=ImageDraw.Draw(im,"RGBA")
x0,y0,x1,y1=90,330,990,1010
d.rounded_rectangle([x0+14,y0+18,x1+14,y1+18],34,fill=(0,0,0,110))
d.rounded_rectangle([x0,y0,x1,y1],34,fill=(250,250,252),outline=(30,30,36),width=10)
d.rounded_rectangle([x0,y0,x1,y0+120],34,fill=(225,32,40)); d.rectangle([x0,y0+80,x1,y0+120],fill=(225,32,40))
d.line([(x0,y0+120),(x1,y0+120)],fill=(30,30,36),width=8)
fb=ImageFont.truetype(A+"fonts/ArchivoBlack-Regular.ttf",58); fm=ImageFont.truetype(A+"fonts/ArchivoBlack-Regular.ttf",92)
d.text((x0+40,y0+60),"WARNING",font=fb,fill="white",anchor="lm")
d.text((x1-60,y0+60),"X",font=fb,fill="white",anchor="mm")
# triangle
cx=540; d.polygon([(cx,y0+150),(cx-80,y0+290),(cx+80,y0+290)],fill=(255,200,0),outline=(30,30,36)); d.text((cx,y0+235),"!",font=fm,fill=(30,30,36),anchor="mm")
d.text((cx,y0+380),"VIRUS",font=fm,fill=(225,32,40),anchor="mm"); d.text((cx,y0+475),"DETECTED!",font=fm,fill=(225,32,40),anchor="mm")
# blurred phone number box
num=Image.new("RGBA",(700,110),(0,0,0,0)); nd=ImageDraw.Draw(num); nd.rounded_rectangle([0,0,699,109],20,fill=(30,30,36)); nd.text((350,55),"CALL 1-800-555-0199",font=ImageFont.truetype(A+"fonts/ArchivoBlack-Regular.ttf",54),fill="white",anchor="mm")
num=num.filter(ImageFilter.GaussianBlur(9)); im.paste(num,(190,y0+555),num)
im.save("popup_bg.jpg",quality=92)
