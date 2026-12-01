from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
S="/tmp/claude-0/-home-user-AUG/63ff53e8-295c-5263-b176-19f493abc7f9/scratchpad"
F=lambda w,s: ImageFont.truetype(f"{S}/fonts/Kanit-{w}.ttf", s)
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from songs import songs, RANGE
W=2160; M=72; G=36; C=3
cw=(W-2*M-(C-1)*G)//C; th=cw*9//16; cap=150; ch=th+cap
rows=(len(songs)+C-1)//C
HEAD=620; FOOT=200
H=HEAD+rows*ch+(rows-1)*G+FOOT
BG=(14,14,18); ACC=(255,176,64); TXT=(240,240,245); SUB=(160,160,175)
img=Image.new("RGB",(W,H),BG)
# subtle glow
glow=Image.new("RGB",(W,H),BG); gd=ImageDraw.Draw(glow)
gd.ellipse((-400,-500,W+400,700),fill=(60,40,20)); glow=glow.filter(ImageFilter.GaussianBlur(220))
img=Image.blend(img,glow,0.8); d=ImageDraw.Draw(img)
d.text((W//2,150),"WORKS 2025 – 2026",font=F(500,54),fill=ACC,anchor="mm")
d.text((W//2,270),"AUG NAKARIN",font=F(700,170),fill=TXT,anchor="mm")
d.text((W//2,400),"Music Producer  ·  Mixing & Mastering Engineer",font=F(400,56),fill=SUB,anchor="mm")
d.line((W//2-120,480,W//2+120,480),fill=ACC,width=6)
d.text((W//2,545),f"{len(songs)} เพลง  ·  {RANGE}",font=F(400,46),fill=TXT,anchor="mm")
def fit(t,font,maxw):
    if d.textlength(t,font=font)<=maxw: return t
    while d.textlength(t+"…",font=font)>maxw: t=t[:-1]
    return t.rstrip()+"…"
mask=Image.new("L",(cw,th),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,th),24,fill=255)
for i,(vid,title,artist,role,mon) in enumerate(songs):
    r,c=divmod(i,C)
    n_in_row=min(C,len(songs)-r*C)
    off=(C-n_in_row)*(cw+G)//2
    x=M+off+c*(cw+G); y=HEAD+r*(ch+G)
    t=Image.open(f"{S}/thumbs/{vid}.jpg").convert("RGB").resize((cw,th),Image.LANCZOS)
    img.paste(t,(x,y),mask)
    # month badge
    bf=F(500,30); bw=d.textlength(mon,font=bf)+32
    d.rounded_rectangle((x+16,y+16,x+16+bw,y+60),12,fill=(0,0,0))
    d.text((x+16+bw/2,y+38),mon,font=bf,fill=ACC,anchor="mm")
    d.text((x+4,y+th+22),fit(title,F(500,40),cw-8),font=F(500,40),fill=TXT,anchor="la")
    d.text((x+4,y+th+72),fit(artist,F(400,32),cw-8),font=F(400,32),fill=SUB,anchor="la")
    d.text((x+4,y+th+112),fit(role,F(400,26),cw-8),font=F(400,26),fill=ACC,anchor="la")
d.text((W//2,H-110),"Producer · Arrange · Record · Mix & Master",font=F(400,40),fill=SUB,anchor="mm")
d.text((W//2,H-55),"AUG NAKARIN",font=F(700,40),fill=ACC,anchor="mm")
img.save(sys.argv[1],quality=92); print(img.size)
