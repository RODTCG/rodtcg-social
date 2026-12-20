# Dec 20 market post v3 (refreshed Dec 20).
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION",font=f("Inter-Bold.otf",40),fill=CY)
d.text((70,150),"The RGB Mews",font=f("Inter-ExtraBold.otf",112),fill=PINK)
d.text((70,315),"Raw market prices, Dec 16-19*",font=f("Inter-Regular.otf",38),fill=CR)
rows=[("Red Mew","30-day change: -10.8%",4030,"~$3,330–4,110",(232,72,85)),
      ("Blue Mew","30-day change: -13.7%",3828,"~$3,060–3,940",(59,130,246)),
      ("Green Mew","30-day change: -7.0%",3220,"~$2,690–3,240",(34,197,94))]
for i,(name,sub,val,lab,col) in enumerate(rows):
    y=410+i*252
    d.rounded_rectangle([70,y,1010,y+228],radius=28,fill=PANEL)
    d.text((120,y+24),name,font=f("Inter-ExtraBold.otf",46),fill=CR)
    d.text((120,y+84),sub,font=f("Inter-Regular.otf",30),fill=LAV)
    w=int(val/4110*520)
    d.rounded_rectangle([120,y+145,120+w,y+191],radius=12,fill=col)
    d.text((120+w+22,y+148),lab,font=f("Inter-Bold.otf",30),fill=CR)
sf=f("Inter-Regular.otf",26)
d.text((70,1185),"*Range across trackers (PokeValues, TCGIndex, Out of Games). Trackers vary.",font=sf,fill=LAV)
d.text((70,1220),"Top end: Out of Games, Dec 19. 30-day changes: PokeValues, Dec 16.",font=sf,fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec20_rgb_mews_v3.png")
