#!/usr/bin/env python3
"""DEMO (not for publishing) 2026-12-25: Reel2 weak resume bullet -> strong.
New production quality per Chaitanya 2026-12-25: first 3s real screen-recording
feel (AI chat phone, typing, cursor, punch zoom), 3D depth/shadow/parallax/
tilt, pop/whoosh SFX + music bed, karaoke captions, dummy data labelled."""
import math, os, subprocess, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/demobullet"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,245,240); BG2=(236,220,194); ORG=(255,92,40); BLK=(20,20,20); MUT=(110,98,84)
WHT=(255,255,255); GRN=(22,163,74); RED=(220,38,38); DARK=(24,24,28)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p); return max(0.05,1+2.6*(p-1)**3+1.6*(p-1)**2) if p<1 else 1
random.seed(25); PARTS=[(random.random(),random.random(),random.random()) for _ in range(70)]
def bg(t):
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,6):
        k=y/H; d.rectangle([0,y,W,y+6],fill=tuple(int(BG1[i]+(BG2[i]-BG1[i])*k) for i in range(3)))
    # parallax orbs at 3 depths, different speeds
    for i,(cx,cy,r,col,sp) in enumerate([(150,300,360,(255,170,90),1.0),(950,1450,420,(255,140,60),0.55),
                                          (900,220,240,(230,200,150),1.6),(120,1650,260,(255,190,120),0.8)]):
        x=cx+110*sp*math.sin(t*0.9*sp+i*2.1); y=cy+85*sp*math.cos(t*0.7*sp+i*1.7)
        for rr in range(r,0,-30): d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(12,))
    for (px,py,ps) in PARTS:  # foreground particles, faster = nearer
        x=(px*W + t*(20+70*ps))%W; y=(py*H - t*(26+85*ps))%H; r=2+7*ps*(0.7+0.3*math.sin(t*2.4+px*9))
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,92,40,int(40+70*ps)))
    return img
def shadow(img,x,y,w,h,r=40,blur=28,alpha=110,dy=26):
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle([x,y+dy,x+w,y+h+dy],radius=r,fill=(60,40,20,alpha))
    img.paste(Image.alpha_composite(img.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(blur))).convert("RGB"),(0,0))
    return ImageDraw.Draw(img,"RGBA")
def ct(d,lines,y,sizes,colors,scale=1.0):
    total=sum(s*1.12 for s in sizes); cy=y-total/2
    for line,s,col in zip(lines,sizes,colors):
        f=F(max(10,s*scale)); tw=d.textlength(line,font=f)
        if tw>1010: f=F(s*scale*1010/tw); tw=d.textlength(line,font=f)
        d.text(((W-tw)/2+4,cy+5),line,font=f,fill=(120,90,60,90))  # depth offset
        d.text(((W-tw)/2,cy),line,font=f,fill=col); cy+=s*1.12*scale
def pill(d,text,cx,y,fill,fg=WHT,s=50,scale=1.0):
    if scale<0.25: return
    f=F(s*scale); tw=d.textlength(text,font=f); w=tw+64*scale; h=(s+38)*scale
    d.rounded_rectangle([cx-w/2+5,y+8,cx+w/2+5,y+h+8],radius=h/2,fill=(60,40,20,80))
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+h],radius=h/2,fill=fill)
    d.text((cx-tw/2,y+16*scale),text,font=f,fill=fg)
def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        if d.textlength((cur+" "+w).strip(),font=f)<=maxw: cur=(cur+" "+w).strip()
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def cursor(d,x,y,s=1.0,click=0):
    pts=[(x,y),(x,y+64*s),(x+17*s,y+47*s),(x+28*s,y+76*s),(x+40*s,y+70*s),(x+29*s,y+42*s),(x+50*s,y+42*s)]
    d.polygon([(px+4,py+5) for px,py in pts],fill=(0,0,0,70))
    d.polygon(pts,fill=WHT,outline=BLK)
    if click>0:
        r=18+46*click; d.ellipse([x-r,y-r,x+r,y+r],outline=ORG+(int(200*(1-click)),),width=6)
def phone(img,ts,mode,prog):
    """AI chat phone with tilt + punch zoom. mode: type|reply"""
    pw,ph=650,1010
    lay=Image.new("RGBA",(pw+120,ph+120),(0,0,0,0)); d=ImageDraw.Draw(lay,"RGBA")
    x0,y0=60,60
    # bezel with side depth
    for i in range(10,0,-2):
        d.rounded_rectangle([x0+i,y0+i,x0+pw+i,y0+ph+i],radius=64,fill=(70,70,78,255))
    d.rounded_rectangle([x0,y0,x0+pw,y0+ph],radius=64,fill=DARK)
    sx,sy,sw,sh=x0+22,y0+22,pw-44,ph-44
    d.rounded_rectangle([sx,sy,sx+sw,sy+sh],radius=48,fill=(250,249,246,255))
    # status + header
    d.text((sx+36,sy+26),"9:41",font=F(34),fill=BLK)
    d.rounded_rectangle([sx+sw-150,sy+30,sx+sw-40,sy+58],radius=8,outline=MUT,width=3)
    d.rectangle([sx+sw-144,sy+36,sx+sw-70,sy+52],fill=GRN)
    d.ellipse([sx+34,sy+92,sx+110,sy+168],fill=ORG); d.text((sx+52,sy+112),"AI",font=F(40),fill=WHT)
    d.text((sx+132,sy+100),"AI Chat",font=F(44),fill=BLK)
    d.text((sx+132,sy+152),"online",font=F(32,False),fill=GRN)
    d.line([sx+30,sy+196,sx+sw-30,sy+196],fill=(225,218,205),width=3)
    weak="Is line ko strong banao: team ke saath kaam kiya, tickets handle kiye"
    strong="Roz 25+ support tickets resolve kiye, 95% SLA ke andar."
    by=sy+240
    if mode=="type":
        n=int(len(weak)*ease(prog*1.15)); txt=weak[:n]
        lines=wrap(d,txt,F(42,False),sw-220)
        bh=56+len(lines)*56
        d.rounded_rectangle([sx+sw-60-(sw-170),by,sx+sw-60,by+bh],radius=34,fill=(255,92,40,255))
        for i,ln in enumerate(lines): d.text((sx+sw-60-(sw-170)+34,by+28+i*56),ln,font=F(42,False),fill=WHT)
        if int(ts*2)%2==0 and n<len(weak):
            lx=sx+sw-60-(sw-170)+34+(d.textlength(lines[-1],font=F(42,False)) if lines else 0)
            d.rectangle([lx+6,by+30+(len(lines)-1)*56,lx+11,by+74+(len(lines)-1)*56],fill=WHT)
        # typing dots from AI
        if prog>0.72:
            for i in range(3):
                r=11+5*math.sin(ts*7-i*1.1); cx=sx+80+i*44; cy=by+bh+70
                d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=MUT)
        # input bar + send button, cursor flies to it
        iy=sy+sh-130
        d.rounded_rectangle([sx+30,iy,sx+sw-130,iy+92],radius=46,fill=(238,234,226,255))
        d.text((sx+62,iy+24),"Message…",font=F(38,False),fill=MUT)
        d.ellipse([sx+sw-112,iy+6,sx+sw-32,iy+86],fill=ORG)
        d.polygon([(sx+sw-88,iy+28),(sx+sw-88,iy+64),(sx+sw-56,iy+46)],fill=WHT)
        cp=ease((prog-0.55)/0.35)
        cx=sx+140+(sx+sw-84-(sx+140))*cp; cy=by+bh+160+(iy+40-(by+bh+160))*cp-120*math.sin(cp*math.pi)
        cursor(d,cx,cy,1.15,click=clamp((prog-0.92)/0.08) if prog>0.92 else 0)
    else:
        lines=wrap(d,weak,F(42,False),sw-220); bh=56+len(lines)*56
        d.rounded_rectangle([sx+sw-60-(sw-170),by,sx+sw-60,by+bh],radius=34,fill=(255,92,40,255))
        for i,ln in enumerate(lines): d.text((sx+sw-60-(sw-170)+34,by+28+i*56),ln,font=F(42,False),fill=WHT)
        ry=by+bh+44
        words=strong.split(); nw=max(1,int(len(words)*ease(prog*1.25)))
        shown=" ".join(words[:nw])
        slines=wrap(d,shown,F(40),sw-250); sbh=56+max(3,len(slines))*52
        d.rounded_rectangle([sx+56,ry+10,sx+56+(sw-170),ry+sbh+10],radius=34,fill=(90,65,35,60))
        d.rounded_rectangle([sx+50,ry,sx+50+(sw-170),ry+sbh],radius=34,fill=WHT,outline=(232,224,210),width=3)
        for i,ln in enumerate(slines):
            # orange numbers
            xx=sx+84
            for wtok in ln.split():
                col=ORG if any(c.isdigit() for c in wtok) else BLK
                d.text((xx,ry+26+i*52),wtok,font=F(40),fill=col); xx+=d.textlength(wtok+" ",font=F(40))
        if prog>0.55:  # count-up chips
            n1=int(25*ease((prog-0.55)/0.3)); n2=int(95*ease((prog-0.62)/0.3))
            pill(d,f"{n1}+ tickets",sx+210,ry+sbh+36,BLK,s=42,scale=pop((prog-0.55)/0.18))
            pill(d,f"{n2}% SLA",sx+520,ry+sbh+36,ORG,s=42,scale=pop((prog-0.65)/0.18))
    # tilt + punch zoom + float, paste with big soft shadow
    zoom=0.94+0.10*ease(prog) if mode=="type" else 1.0-0.04*ease(prog)
    tilt=-2.2+1.4*math.sin(ts*0.9)
    lay=lay.rotate(tilt,expand=True,resample=Image.BICUBIC)
    lay=lay.resize((int(lay.width*zoom),int(lay.height*zoom)),Image.LANCZOS)
    px=int((W-lay.width)/2); py=int(790-lay.height/2+16*math.sin(ts*1.6))
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle([px+70,py+90,px+lay.width-50,py+lay.height-30],radius=70,fill=(60,40,20,120))
    base=Image.alpha_composite(img.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(34)))
    base.alpha_composite(lay,(px,py))
    return base.convert("RGB")
def block3d(img,cx,cy,w,h,text,sub,scale,fill):
    if scale<0.2: return ImageDraw.Draw(img,"RGBA")
    w,h=int(w*scale),int(h*scale); x,y=int(cx-w/2),int(cy-h/2)
    d=shadow(img,x,y,w,h,r=36,blur=24,alpha=100,dy=22)
    for i in range(12,0,-3):  # extruded side
        d.rounded_rectangle([x+i,y+i,x+w+i,y+h+i],radius=36,fill=tuple(max(0,c-55) for c in fill))
    d.rounded_rectangle([x,y,x+w,y+h],radius=36,fill=fill)
    f=F(64*scale); tw=d.textlength(text,font=f); d.text((cx-tw/2,cy-58*scale),text,font=f,fill=WHT)
    f2=F(38*scale,False); tw2=d.textlength(sub,font=f2); d.text((cx-tw2/2,cy+22*scale),sub,font=f2,fill=(255,235,220))
    return d
def karaoke(d,words,prog,y=1640):
    idx=min(len(words)-1,int(prog*len(words))); per=4; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(56); widths=[d.textlength(w,font=f) for w in chunk]; total=sum(widths)+30*(len(chunk)-1)
    d.rounded_rectangle([(W-total)/2-34,y-22,(W+total)/2+34,y+92],radius=30,fill=(20,20,20,215))
    x=(W-total)/2
    for i,w in enumerate(chunk):
        if start+i==idx:
            d.rounded_rectangle([x-13,y-9,x+widths[i]+13,y+78],radius=16,fill=ORG); d.text((x,y),w,font=f,fill=WHT)
        else: d.text((x,y),w,font=f,fill=WHT)
        x+=widths[i]+30
def chrome(d,t,dur):
    d.rectangle([0,0,W,14],fill=(20,20,20,45)); d.rectangle([0,0,W*min(1,t/dur),14],fill=ORG)
    pill(d,"@ck.builds.ai",205,54,BLK,s=40); pill(d,"DUMMY DATA",W-190,54,ORG,s=38)
    pill(d,"DEMO",W/2,54,RED,s=38)
def s0(img,ts,p,tg):
    img=phone(img,ts,"type",p); d=ImageDraw.Draw(img,"RGBA")
    ct(d,["1 KAMZOR LINE"],235,[92],[BLK],pop(ts/0.3))
    if p>0.35:  # orange cross over weak words
        sc=pop((p-0.35)/0.2); cx,cy=W//2,1395
        for (x1,y1,x2,y2) in [(-150,-42,150,42),(150,-42,-150,42)]:
            d.line([cx+x1*sc,cy+y1*sc,cx+x2*sc,cy+y2*sc],fill=RED,width=16)
    pill(d,"kuch samajh aaya?",W/2,1455,BLK,s=52,scale=pop(max(0,p-0.55)/0.2))
    return img
def s1(img,ts,p,tg):
    img=phone(img,ts,"reply",p); d=ImageDraw.Draw(img,"RGBA")
    ct(d,["AI NE BANAYA"],235,[92],[ORG],pop(ts/0.3))
    pill(d,"number ke saath strong",W/2,1455,GRN,s=52,scale=pop(max(0,p-0.6)/0.2))
    return img
def s2(img,ts,p,tg):
    d=ImageDraw.Draw(img,"RGBA")
    ct(d,["FORMULA SIMPLE HAI"],300,[84],[BLK],pop(ts/0.3))
    items=[("ACTION","resolve kiye",ORG),("KAAM","support tickets",BLK),("NUMBER","roz 25+",ORG),("RESULT","95% SLA",GRN)]
    for i,(a,b,c) in enumerate(items):
        ap=pop((ts-0.35-i*0.55)/0.35)
        cx=290 if i%2==0 else 790; cy=640+(i//2)*380+14*math.sin(tg*2+i*1.7)
        d=block3d(img,cx,cy,440,300,a,b,ap,c)
    return img
def s3(img,ts,p,tg):
    d=ImageDraw.Draw(img,"RGBA")
    ct(d,["NUMBER TUMHARA","ASAL HOGA"],480,[96,96],[BLK,ORG],pop(ts/0.3))
    ct(d,["dummy number mat lagana"],720,[54],[MUT],pop(max(0,ts-0.6)/0.3))
    pill(d,"Save kar lo",W/2,880,ORG,s=68,scale=pop(max(0,ts-1.0)/0.35))
    ct(d,["apni sabse kamzor line check karo"],1060,[50],[BLK],pop(max(0,ts-1.4)/0.3))
    return img
SCENES=[s0,s1,s2,s3]
LINES=["Ye line dekho — team ke saath kaam kiya, tickets handle kiye. Kuch samajh aaya?",
 "AI ne ise banaya — roz 25 plus tickets, 95 percent SLA ke andar.",
 "Formula simple hai: action, kaam, number, result.",
 "Number tumhara asal hoga, dummy nahi. Save kar lo."]
CAPS=["Ye line dekho kuch samajh aaya".split(),"Roz 25+ tickets 95% SLA".split(),
 "Action kaam number result".split(),"Number asal hoga save karo".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","140",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def sfx_music(total,bounds,path):
    sr=44100; n=int(total*sr); t=np.arange(n)/sr; out=np.zeros(n)
    # music bed: Am-F-C-G pad + soft arp plucks
    chords=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)]
    for ci,ch in enumerate(chords*3):
        st=ci*2.0
        if st>=total: break
        seg=(t>=st)&(t<st+2.0); tt=t[seg]-st; env=np.minimum(1,tt*3)*np.exp(-tt*0.7)
        for f in ch: out[seg]+=0.028*env*(np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*f*2*tt))
    for i in range(int(total*2)):
        st=i*0.5; f=chords[(i//4)%4][i%3]*2; seg=(t>=st)&(t<st+0.32); tt=t[seg]-st
        out[seg]+=0.05*np.exp(-tt*9)*np.sin(2*np.pi*f*tt)
    rng=np.random.default_rng(7)
    def whoosh(st):
        seg=(t>=st)&(t<st+0.45); tt=t[seg]-st; noise=rng.standard_normal(seg.sum())
        k=np.ones(220)/220; sm=np.convolve(noise,k,mode="same")
        out[seg]+=0.55*sm*np.sin(np.pi*tt/0.45)**2
    def pop_s(st,f0=520):
        seg=(t>=st)&(t<st+0.16); tt=t[seg]-st
        out[seg]+=0.30*np.exp(-tt*26)*np.sin(2*np.pi*(f0-900*tt)*tt)
    def click(st):
        seg=(t>=st)&(t<st+0.05); tt=t[seg]-st
        out[seg]+=0.16*np.exp(-tt*90)*np.sin(2*np.pi*1900*tt)
    for b in bounds[1:-1]: whoosh(max(0,b-0.18))
    for i in range(14): click(0.25+i*0.16)          # typing clicks
    pop_s(bounds[0]+bounds[1]*0.93,700)              # send tap
    for i in range(4): pop_s(bounds[2]+0.35+i*0.55,480+i*90)  # formula blocks
    pop_s(bounds[3]+1.0,760)                          # save pill
    out=np.clip(out,-0.9,0.9)
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((out*32767).astype(np.int16).tobytes())
def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"
        if not os.path.exists(p): tts(ln,p)
        auds.append(p); durs.append(dur(p)+0.35)
    total=sum(durs)+0.3; bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    bed=f"{TMP}/bed.wav"; sfx_music(total,bounds,bed)
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.85[bed];[voice][bed]amix=inputs=2:normalize=0,atrim=0:{total:.2f},alimiter=limit=0.92[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-i",bed,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/demo-2026-12-25-resume-bullet.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for fr in range(int(total*FPS)):
        t=fr/FPS; si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t)
        # scene punch-in: scale whole frame slightly at scene start
        img=SCENES[si](img,ts,p,t)
        if ts<0.22 and si>0:
            z=1+0.05*(1-ts/0.22); img=img.resize((int(W*z),int(H*z)),Image.LANCZOS).crop(((int(W*z)-W)//2,(int(H*z)-H)//2,(int(W*z)+W)//2,(int(H*z)+H)//2))
        d=ImageDraw.Draw(img,"RGBA"); karaoke(d,CAPS[si],p); chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    for ss in [1.2,2.6,bounds[1]+1.6,bounds[2]+1.8,bounds[3]+1.2]:
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-i",out,"-frames:v","1","-q:v","4",f"{TMP}/frame-{ss:.1f}.jpg"],check=True)
    print(out,"dur",round(dur(out),2),"size",os.path.getsize(out),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
