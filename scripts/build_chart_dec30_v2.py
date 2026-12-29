# Dec 24 market post: Delta Reign top three raw chase cards, refreshed Dec 29 (v2). Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
d.text((70,80),"DELTA REIGN",font=f("Inter-Bold.otf",40),fill=CY)
d.text((70,150),"Top 3 chase",font=f("Inter-ExtraBold.otf",120),fill=PINK)
d.text((70,315),"Raw market prices, Dec 28-29*",font=f("Inter-Regular.otf",38),fill=CR)
rows=[("Mega Rayquaza ex 138/103","Special Illustration Rare",250,"~$241-256"),
      ("Mega Rayquaza ex 141/103","Mega Hyper Rare",175,"~$167-187**"),
      ("Raikou ex 136/103","Special Illustration Rare",93,"~$93-94")]
for i,(name,rar,val,lab) in enumerate(rows):
    y=410+i*252
    d.rounded_rectangle([70,y,1010,y+228],radius=28,fill=PANEL)
    d.text((120,y+24),name,font=f("Inter-ExtraBold.otf",46),fill=CR)
    d.text((120,y+84),rar,font=f("Inter-Regular.otf",30),fill=LAV)
    w=int(val/260*520)
    d.rounded_rectangle([120,y+145,120+w,y+191],radius=12,fill=PINK)
    d.text((120+w+22,y+148),lab,font=f("Inter-Bold.otf",34),fill=CR)
sf=f("Inter-Regular.otf",26)
d.text((70,1170),"*CardPrice, BinderDex, My TCG Collection, Hobby Bin (Dec 28-29).",font=sf,fill=LAV)
d.text((70,1205),"**Weakly sourced, wide spread. Trackers vary.",font=sf,fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec30_delta_reign_top3_v2.png")
