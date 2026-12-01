# Dec 4 release-day post: 30th Celebration products out today. Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(48,31,92)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION  RELEASE DAY",font=f("Inter-Bold.otf",40),fill=CY)
d.text((70,160),"Out today",font=f("Inter-ExtraBold.otf",190),fill=PINK)
d.text((70,440),"Friday, Dec 4: three more products",font=f("Inter-Regular.otf",44),fill=CR)
y=560
for name,info,price in (("Sylveon ex Tin","4 booster packs + promo card","$21.99"),
                        ("Greninja ex Tin","4 booster packs + promo card","$21.99"),
                        ("Binder Collection","5 booster packs + 9-pocket binder","$31.99")):
    d.rounded_rectangle([70,y,1010,y+180],radius=28,fill=PANEL)
    d.text((110,y+38),name,font=f("Inter-ExtraBold.otf",50),fill=CR)
    d.text((110,y+112),info,font=f("Inter-Regular.otf",32),fill=LAV)
    pf=f("Inter-Bold.otf",50)
    d.text((970-d.textlength(price,font=pf),y+38),price,font=pf,fill=CY)
    y+=210
d.text((70,1215),"US MSRP. Store prices and stock may vary.",font=f("Inter-Regular.otf",28),fill=LAV)
d.text((70,1265),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec4_release_day.png")
