# Jan 1 market post (Dec 29).
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION",font=f("Inter-Bold.otf",40),fill=CY)
d.text((70,150),"The RGB Mews",font=f("Inter-ExtraBold.otf",112),fill=PINK)
d.text((70,315),"Raw market prices, Dec 27-29*",font=f("Inter-Regular.otf",38),fill=CR)
rows=[("Red Mew","30-day change: -12.8%",3765,"~$3,160–3,765",(232,72,85)),
      ("Blue Mew","30-day change: -7.2%",3913,"~$3,910 (one tracker)",(59,130,246)),
      ("Green Mew","30-day change: -11.6%",2955,"~$2,585–2,955",(34,197,94))]
for i,(name,sub,val,lab,col) in enumerate(rows):
    y=410+i*252
    d.rounded_rectangle([70,y,1010,y+228],radius=28,fill=PANEL)
    d.text((120,y+24),name,font=f("Inter-ExtraBold.otf",46),fill=CR)
    d.text((120,y+84),sub,font=f("Inter-Regular.otf",30),fill=LAV)
    w=int(val/3913*480)
    d.rounded_rectangle([120,y+145,120+w,y+191],radius=12,fill=col)
    d.text((120+w+22,y+148),lab,font=f("Inter-Bold.otf",30),fill=CR)
sf=f("Inter-Regular.otf",26)
d.text((70,1185),"*Range across trackers (Double Holo, TCGIndex). Trackers vary.",font=sf,fill=LAV)
d.text((70,1220),"Double Holo, Dec 27-29 (30-day changes). Blue: one tracker.",font=sf,fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/jan1_rgb_mews.png")
