from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
S="/tmp/claude-0/-home-user-AUG/63ff53e8-295c-5263-b176-19f493abc7f9/scratchpad"
F=lambda w,s: ImageFont.truetype(f"{S}/fonts/Kanit-{w}.ttf", s)
songs=[ # id, title, artist, role, date
("CzBN7KFXeck","DR FEEL GOOD (Remix)","Jophielia","Re-Arrange · Mix & Master","ม.ค."),
("YZjwnhSIvHw","GOODBYE","Jophielia","Re-Arrange · Mix & Master","ก.พ."),
("SXvNfcLqTI8","พี่คนพิเศษ My Special One","COMPASS","Mix & Master","ก.พ."),
("RXXKGdN86js","รักคือเธอ Love is You","COMPASS","Mix & Master","ก.พ."),
("TwtxKHtfoVQ","Crazy Night, Crazy Move","COMPASS","Mix & Master","ก.พ."),
("vHvPs4qdGMo","Unconditional Love","COMPASS","Mix & Master","ก.พ."),
("yD5oDefnaZk","ยิ้มที่ยังเจ็บ Painful Smile","COMPASS","Mix & Master","ก.พ."),
("UJG7f9SuIWg","รักกันมั้ย (Love?)","COMPASS","Mix & Master","เม.ย."),
("6d6fcuZezc0","บนบานทั้งใจ All In Prayer","COMPASS","Mix & Master","เม.ย."),
("mVEjCt1M9rw","อัศศะจอรอหัน (Cover)","Geno × KawaKami","Mix & Master","เม.ย."),
("lPnMR7aKYdY","Time Changes Everything","JohnnyB","Mix & Master","พ.ค."),
("tXLSlNy82Hg","Fired Up","JohnnyB","Mix & Master","พ.ค."),
("E3dhg2uvTSY","Alone but Not Lonely","JohnnyB","Mix & Master","พ.ค."),
("4xwFlMMHshw","Lost in The Scroll","JohnnyB","Mix & Master","พ.ค."),
("h7AvrWOMrw4","Suffocating","JohnnyB","Mix & Master","พ.ค."),
("5grugheJz1k","ชอบคุณ","NICK KIT feat. Pleng Pleng","Record","พ.ค."),
("o6Ejj_3doqc","ไม่มีรักดีดี (No Good Love)","NICK KIT feat. MAWIN","Produce · Record · Mix & Master","มิ.ย."),
("Xnrg-IyqG-8","YOU AND ME AND ME AND YOU","MAWIN AWG","Record · Mix & Master","ก.ย."),
("_vOMfqDP_mo","ปลายฝน","KATCHA","Produce · Arrange","พ.ย."),
("1vu0B894YZI","CLOCK IN CLOCK OUT","XWYNN","Arrange · Produce · Record · Mix & Master","พ.ย."),
]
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
d.text((W//2,150),"WORKS 2026",font=F(500,54),fill=ACC,anchor="mm")
d.text((W//2,270),"AUG NAKARIN",font=F(700,170),fill=TXT,anchor="mm")
d.text((W//2,400),"Music Producer  ·  Mixing & Mastering Engineer",font=F(400,56),fill=SUB,anchor="mm")
d.line((W//2-120,480,W//2+120,480),fill=ACC,width=6)
d.text((W//2,545),f"{len(songs)} เพลง  ·  ม.ค. – พ.ย. 2026",font=F(400,46),fill=TXT,anchor="mm")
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
