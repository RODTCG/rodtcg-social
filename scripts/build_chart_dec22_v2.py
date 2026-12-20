# Dec 22 v2 (refreshed Dec 20); was Dec 22 market post: Classic Collection Charizard + Lugia, ranges from NerdSnack (Dec 13) and The Hobby Bin (Dec 18). Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION  CLASSIC COLLECTION",font=f("Inter-Bold.otf",38),fill=CY)
d.text((70,160),"Check-in",font=f("Inter-ExtraBold.otf",150),fill=PINK)
d.text((70,370),"Charizard and Lugia, Dec 13-20*",font=f("Inter-Regular.otf",42),fill=CR)
for y,name,price,a,b in ((480,"Charizard","~$112-117","$112.52","$116.74"),(820,"Lugia","~$105-124","$105.29","$123.93")):
    d.rounded_rectangle([70,y,1010,y+300],radius=28,fill=PANEL)
    d.text((120,y+40),name,font=f("Inter-ExtraBold.otf",58),fill=CR)
    d.text((120,y+125),price,font=f("Inter-ExtraBold.otf",110),fill=PINK)
    d.text((120,y+245),f"Low: {a}   High: {b}",font=f("Inter-Regular.otf",30),fill=LAV)
d.text((70,1185),"*Range across Out of Games, Dittobase, TCGIndex (Dec 20) and earlier checks.",font=f("Inter-Regular.otf",26),fill=LAV)
d.text((70,1220),"Trackers vary.",font=f("Inter-Regular.otf",26),fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec22_classic_chart_v2.png")
