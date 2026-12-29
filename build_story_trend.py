#!/usr/bin/env python3
"""Trending-style story builder @ck.builds.ai - dark, bold, high-contrast."""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H=1080,1920
BOLD="/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
BOLD2="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG="/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
EMOJI="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def font(p,s):
    try: return ImageFont.truetype(p,s)
    except: return ImageFont.truetype(BOLD2,s)

def wrap(d,text,f,maxw):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def build(kicker,headline,accent,body,prompt,options,source,emoji,out):
    img=Image.new("RGB",(W,H),(10,10,24))
    # gradient glow blobs
    glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse([-300,-200,700,700],fill=(90,0,160))
    gd.ellipse([500,1100,1400,2000],fill=(0,60,140))
    glow=glow.filter(ImageFilter.GaussianBlur(180))
    img=Image.blend(img,Image.new("RGB",(W,H),(0,0,0)),0)
    from PIL import ImageChops
    img=ImageChops.add(img,glow)
    d=ImageDraw.Draw(img)
    # top bar
    d.rounded_rectangle([60,240,470,320],40,fill=(230,0,40))
    d.text((95,258),"BREAKING AI",font=font(BOLD2,44),fill="white")
    d.text((60,350),"@ck.builds.ai",font=font(BOLD2,40),fill=(160,200,255))
    # kicker
    d.rounded_rectangle([60,440,60+d.textlength(kicker,font=font(BOLD2,42))+60,520],40,fill=(255,210,0))
    d.text((90,458),kicker,font=font(BOLD2,42),fill=(0,0,0))
    # headline huge, accent word yellow
    y=570; size=118
    while size>60:
        f=font(BOLD,size); lines=wrap(d,headline,f,940)
        if len(lines)<=4: break
        size-=8
    for line in lines:
        x=60
        for word in line.split():
            col=(255,210,0) if word.strip("?!.,").lower()==accent.lower() else (255,255,255)
            # stroke for pop
            d.text((x,y),word,font=f,fill=col,stroke_width=3,stroke_fill=(0,0,0))
            x+=d.textlength(word+" ",font=f)
        y+=int(size*1.08)
    # emoji big
    try: d.text((820,y-40),emoji,font=ImageFont.truetype(EMOJI,109),embedded_color=True)
    except: pass
    y+=30
    # body card
    bf=font(REG,50); blines=wrap(d,body,bf,860)
    cardh=len(blines)*68+60
    d.rounded_rectangle([60,y,1020,y+cardh],36,fill=(255,255,255))
    ty=y+30
    for l in blines:
        d.text((100,ty),l,font=bf,fill=(15,15,25)); ty+=68
    y+=cardh+60
    # prompt + poll pills
    d.text((60,y),prompt,font=font(BOLD2,54),fill=(255,255,255)); y+=90
    opts=options.split(",")
    pw=(960-(len(opts)-1)*30)//len(opts)
    for i,o in enumerate(opts):
        x=60+i*(pw+30)
        col=(0,200,90) if i==0 else (255,60,90)
        d.rounded_rectangle([x,y,x+pw,y+120],60,fill=col)
        tw=d.textlength(o,font=font(BOLD2,48))
        d.text((x+(pw-tw)/2,y+32),o,font=font(BOLD2,48),fill="white")
    y+=170
    d.text((60,y),"Vote karo, result kal ki story me!",font=font(BOLD2,44),fill=(255,210,0))
    d.text((60,y+90),source,font=font(REG,34),fill=(170,175,200))
    img.save(out,quality=92)
    print(out)

if __name__=="__main__":
    a=argparse.ArgumentParser()
    for n in ["kicker","headline","accent","body","prompt","options","source","emoji","out"]:
        a.add_argument("--"+n,required=True)
    x=a.parse_args()
    build(x.kicker,x.headline,x.accent,x.body,x.prompt,x.options,x.source,x.emoji,x.out)
