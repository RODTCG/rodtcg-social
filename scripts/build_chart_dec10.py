# Dec 10 market post: Delta Reign Mega Rayquaza ex SIR 138/103. Run from repo root.
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1350
BG=(27,15,58);PINK=(255,79,154);CY=(34,211,238);CR=(255,246,229);LAV=(217,208,242);GRID=(58,42,107)
im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
def ctext(cx,y,t,font,fill): d.text((cx-d.textlength(t,font=font)/2,y),t,font=font,fill=fill)
d.text((70,80),"DELTA REIGN  SPECIAL ILLUSTRATION RARE",font=f("Inter-Bold.otf",38),fill=CY)
d.text((70,160),"~$280",font=f("Inter-ExtraBold.otf",200),fill=PINK)
d.text((70,430),"Mega Rayquaza ex 138/103",font=f("Inter-ExtraBold.otf",54),fill=CR)
d.text((70,515),"Market price on Dec 10, raw copies*",font=f("Inter-Regular.otf",38),fill=LAV)
x0,x1,top,base,vmax=230,930,660,1110,450
for v in (0,100,200,300,400):
    y=base-v/vmax*(base-top); d.line([(70,y),(1010,y)],fill=GRID,width=2)
    d.text((70,y-34),f"${v}",font=f("Inter-Regular.otf",24),fill=LAV)
pts=[(0,398,"Nov 6"),(7,296,"Nov 13"),(14,292,"Nov 20"),(21,292,"Nov 27"),(34,279.5,"Dec 10")]
xy=[(x0+day/34*(x1-x0), base-v/vmax*(base-top)) for day,v,_ in pts]
d.line(xy,fill=PINK,width=8,joint="curve")
for (x,y),(_,v,lab) in zip(xy,pts):
    d.ellipse([x-14,y-14,x+14,y+14],fill=CR,outline=PINK,width=5)
    ctext(x+(30 if lab=="Nov 13" else 0),y-70,f"${v:.0f}",f("Inter-Bold.otf",40),CR)
    ctext(x,1128,lab,f("Inter-Regular.otf",30),LAV)
sf=f("Inter-Regular.otf",26)
d.text((70,1190),"*Nov 6, 13: PokeWallet. 20: DexBindr. 27: NerdSnack. Dec 10: CardPrice.",font=sf,fill=LAV)
d.text((70,1225),"Trackers vary, especially for release day.",font=sf,fill=LAV)
d.text((70,1275),"ROD TCG",font=f("Inter-ExtraBold.otf",44),fill=PINK)
im.save("posts/2026-12/dec10_rayquaza_chart_v2.png") 
