# Jan 1 market post (refreshed Dec 31/Jan 1).
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"30TH CELEBRATION",font=f("Inter-Bold.otf",40),fill=CY)
d.text((70,150),"The RGB Mews",font=f("Inter-ExtraBold.otf",112),fill=PINK)
d.text((70,315),"Raw market prices, Dec 31*",font=f("Inter-Regular.otf",38),fill=CR)
rows=[("Red Mew","30-day change: about -13% to -14%",3765,"~$3,627–3,765",(232,72,85)),
      ("Blue Mew","30-day change: about -3% to -6%",3855,"~$3,702–3,855",(59,130,246)),
      ("Green Mew","30-day change: about -4% to -5%",2953,"~$2,953",(34,197,94))]
for i,(name,sub,val,lab,col) in enumerate(rows):
    y=410+i*252
    d.rounded_rectangle([70,y,1010,y+228],radius=28,fill=PANEL)
    d.text((120,y+24),name,font=f("Inter-ExtraBold.otf",46),fill=CR)
    d.text((120,y+84),sub,font=f("Inter-Regular.otf",30),fill=LAV)
    w=int(val/3855*440)
    d.rounded_rectangle([120,y+145,120+w,y+191],radius=12,fill=col)
    d.text((120+w+22,y+148),lab,font=f("Inter-Bold.otf",30),fill=CR)
sf=f("Inter-Regular.otf",26)
d.text((70,1185),"*TCGplayer market snapshots (Out of Games, RankedBoost), Dec 31.",font=sf,fill=LAV)
d.text((70,1220),"30-day changes per Out of Games and Hobby Bin. Trackers vary.",font=sf,fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/jan1_rgb_mews_v3.png")
