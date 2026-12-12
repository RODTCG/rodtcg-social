# Dec 14 market post: 30th Celebration SIRs, release day vs now. Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);PANEL=(45,28,88)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
def bar(y,val,label,color):
    w=int(val/200*600)
    d.rounded_rectangle([120,y,120+w,y+46],radius=12,fill=color)
    d.text((120+w+22,y+3),label,font=f("Inter-Bold.otf",34),fill=CR)
d.text((70,80),"30TH CELEBRATION  SPECIAL ILLUSTRATION RARES",font=f("Inter-Bold.otf",34),fill=CY)
d.text((70,150),"Then vs now",font=f("Inter-ExtraBold.otf",120),fill=PINK)
d.text((70,315),"Release day (Sep 16) and Dec 11-12, raw copies*",font=f("Inter-Regular.otf",36),fill=CR)
rows=[("Mew ex 152",194,67,"~$66–68"),("Gengar ex 154",145,50,"~$49–51"),("Pikachu ex 150",156,39,"~$38–41")]
for i,(name,then,now,nowlab) in enumerate(rows):
    y=410+i*252
    d.rounded_rectangle([70,y,1010,y+228],radius=28,fill=PANEL)
    d.text((120,y+24),name,font=f("Inter-ExtraBold.otf",46),fill=CR)
    bar(y+95,then,f"${then}",LAV)
    bar(y+157,now,nowlab,PINK)
    tag=f("Inter-Regular.otf",28)
    for x,t,c in ((730,"Sep 16",LAV),(870,"Now",PINK)):
        d.rounded_rectangle([x,y+40,x+22,y+62],radius=6,fill=c); d.text((x+32,y+36),t,font=tag,fill=LAV)
sf=f("Inter-Regular.otf",26)
d.text((70,1185),"*Sep 16: Bill's Archive. Now: Out of Games, Double Holo, RIPX, CardPrice.",font=sf,fill=LAV)
d.text((70,1220),"Trackers vary.",font=sf,fill=LAV)
d.text((70,1272),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec14_sir_chart_v2.png")
