"""Story version (1080x1920) of the 2026 works collage."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, os
S="/tmp/claude-0/-home-user-AUG/63ff53e8-295c-5263-b176-19f493abc7f9/scratchpad"
F=lambda w,s: ImageFont.truetype(f"{S}/fonts/Kanit-{w}.ttf", s)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from songs import songs, RANGE
W,H=1080,1920; M=30; G=10; C=5
cw=(W-2*M-(C-1)*G)//C; th=cw*9//16; cap=52; ch=th+cap
rows=(len(songs)+C-1)//C
OY=150  # vertical offset to centre the block in the story frame
BG=(14,14,18); ACC=(255,176,64); TXT=(240,240,245); SUB=(160,160,175)
img=Image.new("RGB",(W,H),BG)
glow=Image.new("RGB",(W,H),BG); gd=ImageDraw.Draw(glow)
gd.ellipse((-300,-200,W+300,700),fill=(70,45,20)); glow=glow.filter(ImageFilter.GaussianBlur(160))
img=Image.blend(img,glow,0.85); d=ImageDraw.Draw(img)
# header (below top story UI ~200px)
d.text((W//2,222+OY),"WORKS 2025 – 2026",font=F(500,34),fill=ACC,anchor="mm")
d.text((W//2,296+OY),"AUG NAKARIN",font=F(700,104),fill=TXT,anchor="mm")
d.text((W//2,370+OY),"Music Producer  ·  Mixing & Mastering Engineer",font=F(400,32),fill=SUB,anchor="mm")
d.line((W//2-80,408+OY,W//2+80,408+OY),fill=ACC,width=4)
d.text((W//2,442+OY),f"{len(songs)} เพลง  ·  {RANGE}",font=F(400,28),fill=TXT,anchor="mm")
gridh=rows*ch+(rows-1)*G
top=486+OY
def fit(t,font,maxw):
    if d.textlength(t,font=font)<=maxw: return t
    while d.textlength(t+"…",font=font)>maxw: t=t[:-1]
    return t.rstrip()+"…"
mask=Image.new("L",(cw,th),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,th),10,fill=255)
for i,(vid,title,artist,role,mon) in enumerate(songs):
    r,c=divmod(i,C)
    n=min(C,len(songs)-r*C); off=(C-n)*(cw+G)//2
    x=M+off+c*(cw+G); y=top+r*(ch+G)
    t=Image.open(f"{S}/thumbs/{vid}.jpg").convert("RGB").resize((cw,th),Image.LANCZOS)
    img.paste(t,(x,y),mask)
    d.text((x+2,y+th+6),fit(title,F(500,18),cw-4),font=F(500,18),fill=TXT,anchor="la")
    d.text((x+2,y+th+29),fit(artist,F(400,14),cw-4),font=F(400,14),fill=SUB,anchor="la")
yb=top+gridh+40
d.text((W//2,yb),"Producer · Arrange · Record · Mix & Master",font=F(400,28),fill=ACC,anchor="mm")
img.save(sys.argv[1],quality=93); print(img.size, "grid bottom", top+gridh, "footer", yb)
