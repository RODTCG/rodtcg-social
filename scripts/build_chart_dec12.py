# Dec 12 market post: 30th Celebration Classic Collection Charizard + Lugia. Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION  CLASSIC COLLECTION",font=f("Inter-Bold.otf",38),fill=CY)
d.text((70,160),"Check-in",font=f("Inter-ExtraBold.otf",150),fill=PINK)
d.text((70,370),"Charizard and Lugia, raw copies, Dec 12*",font=f("Inter-Regular.otf",42),fill=CR)
for y,name,price,wk,mo in ((480,"Charizard","~$117","-12.7%","-1.1%"),(820,"Lugia","~$127","-11.8%","+1.0%")):
    d.rounded_rectangle([70,y,1010,y+300],radius=28,fill=PANEL)
    d.text((120,y+40),name,font=f("Inter-ExtraBold.otf",58),fill=CR)
    d.text((120,y+125),price,font=f("Inter-ExtraBold.otf",120),fill=PINK)
    for dy,lab,val in ((55,"past 7 days",wk),(165,"past 30 days",mo)):
        d.text((700,y+dy),val,font=f("Inter-Bold.otf",60),fill=CY)
        d.text((700,y+dy+72),lab,font=f("Inter-Regular.otf",30),fill=LAV)
d.text((70,1185),"*Out of Games (TCGplayer market price). Trackers vary.",font=f("Inter-Regular.otf",28),fill=LAV)
d.text((70,1260),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec12_classic_chart_v3.png")
