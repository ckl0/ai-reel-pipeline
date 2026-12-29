#!/usr/bin/env python3
"""Gmail 3 AI settings reel 2026-12-23 evening (research winner 75/80).
Retention change from 2026-12-22 reel (137 views, avg watch 5s/12s, 0 shares/saves,
74.8% skip): payoff + 3-toggle proof visible in frame 1, twist in scene 2,
one point, calmer pace ~16-18s. Facts: Google Gmail Help smart features page
+ Gemini in Gmail data page, checked 2026-12-23."""
import math, os, subprocess, random
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/gmailsettings"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,245,240); BG2=(238,224,198); ORG=(255,92,40); BLK=(20,20,20); MUT=(110,98,84); WHT=(255,255,255); GRN=(22,163,74); RED=(220,38,38)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p); return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
random.seed(23); PARTS=[(random.random(),random.random(),random.random()) for _ in range(55)]
def bg(t):
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,8):
        k=y/H; d.rectangle([0,y,W,y+8],fill=tuple(int(BG1[i]+(BG2[i]-BG1[i])*k) for i in range(3)))
    for i,(cx,cy,r,col) in enumerate([(170,330,340,(255,170,90)),(930,1380,380,(255,140,60)),(890,250,240,(230,200,150))]):
        x=cx+90*math.sin(t*0.8+i*2.1); y=cy+70*math.cos(t*0.65+i*1.7)
        for rr in range(r,0,-36): d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(13,))
    for (px,py,ps) in PARTS:
        x=(px*W + t*(14+36*ps))%W; y=(py*H - t*(18+44*ps))%H; r=3+6*ps*(0.7+0.3*math.sin(t*2+px*9))
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,92,40,60))
    return img
def ct(d,lines,y,sizes,colors,scale=1.0,xoff=0):
    total=sum(s*1.12 for s in sizes); cy=y-total/2
    for line,s,col in zip(lines,sizes,colors):
        f=F(max(10,s*scale)); tw=d.textlength(line,font=f)
        if tw>1010: f=F(s*scale*1010/tw); tw=d.textlength(line,font=f)
        d.text(((W-tw)/2+xoff,cy),line,font=f,fill=col); cy+=s*1.12*scale
def pill(d,text,cx,y,fill,fg=WHT,s=50,scale=1.0):
    if scale<0.25: return
    f=F(s*scale); tw=d.textlength(text,font=f); w=tw+60*scale; h=(s+36)*scale
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+h],radius=h/2,fill=fill)
    d.text((cx-tw/2,y+15*scale),text,font=f,fill=fg)
def card(d,x,y,w,h,fill=(255,255,255,245),r=36):
    d.rounded_rectangle([x+8,y+14,x+w+8,y+h+14],radius=r,fill=(90,65,35,70))
    d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill)
def tick(d,cx,cy,r,scale=1.0,col=GRN):
    r*=scale; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
    d.line([cx-r*.45,cy,cx-r*.1,cy+r*.4],fill=WHT,width=max(4,int(r*.28)))
    d.line([cx-r*.1,cy+r*.4,cx+r*.55,cy-r*.45],fill=WHT,width=max(4,int(r*.28)))
def toggle(d,x,y,on=1.0,scale=1.0):
    """on: 0..1 animated switch position"""
    w,h=150*scale,84*scale
    col=tuple(int((205,195,178)[i]+(ORG[i]-(205,195,178)[i])*on) for i in range(3))
    d.rounded_rectangle([x,y,x+w,y+h],radius=h/2,fill=col+(255,))
    cx=x+h/2+(w-h)*on; cy=y+h/2; r=h/2-9*scale
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHT)
def toggle_row(d,x,y,label,sub,on,scale=1.0):
    card(d,x,y,820,150,r=30)
    d.text((x+42,y+26),label,font=F(46 if len(label)<24 else 40),fill=BLK)
    d.text((x+42,y+88),sub,font=F(36,False),fill=MUT)
    toggle(d,x+820-195,y+33,on)
def karaoke(d,words,prog,y=1560):
    idx=min(len(words)-1,int(prog*len(words))); per=4; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(58); widths=[d.textlength(w,font=f) for w in chunk]; total=sum(widths)+30*(len(chunk)-1); x=(W-total)/2
    for i,w in enumerate(chunk):
        if start+i==idx:
            d.rounded_rectangle([x-14,y-10,x+widths[i]+14,y+80],radius=18,fill=ORG); d.text((x,y),w,font=f,fill=WHT)
        else: d.text((x,y),w,font=f,fill=BLK)
        x+=widths[i]+30
def chrome(d,t,dur):
    d.rectangle([0,0,W,14],fill=(20,20,20,45)); d.rectangle([0,0,W*min(1,t/dur),14],fill=ORG)
    pill(d,"@ck.builds.ai",205,54,BLK,s=40)
    pill(d,"AI TUTORIAL",W-190,54,ORG,s=38)

def s0(d,ts,p,tg):
    # payoff + proof in frame 1: question hook AND the 3 toggles already visible
    ct(d,["GMAIL AI TUMHARA"],340,[84],[BLK],pop(ts/0.3))
    ct(d,["BANK STATEMENT","DEKH SAKTA HAI?"],500,[100,100],[ORG,BLK],pop(ts/0.3))
    for i,lab in enumerate(["1  Gmail smart features","2  Workspace features","3  Other Google products"]):
        ap=ease((ts-0.15-i*0.28)/0.4)
        if ap<=0: continue
        y=760+i*128; x=130+(1-ap)*(-850)
        card(d,x,y,820,104,r=26); d.text((x+42,y+27),lab,font=F(42),fill=BLK)
        toggle(d,x+820-165,y+20,1.0,scale=0.78)
    pill(d,"3 settings check karo",W/2,1195,BLK,s=52,scale=pop(max(0,ts-1.0)/0.35))
def s1(d,ts,p,tg):
    ct(d,["SACH YE HAI"],380,[104],[BLK],pop(ts/0.3))
    ap=ease((ts-0.4)/0.5); y=560+(1-ap)*380
    card(d,130,y,820,300,r=40)
    d.text((190,y+44),"Smart features ON =",font=F(54),fill=BLK)
    d.text((190,y+128),"Gmail tumhara content",font=F(50),fill=ORG)
    d.text((190,y+202),"personalise karta hai",font=F(50),fill=BLK)
    pill(d,"tabs · Smart Compose · summaries",W/2,970,BLK,s=44,scale=pop(max(0,ts-1.2)/0.35))
    ct(d,["par training wala darr alag hai"],1120,[52],[MUT],pop(max(0,ts-1.7)/0.35))
def s2(d,ts,p,tg):
    ct(d,["GOOGLE KEHTA HAI"],380,[88],[BLK],pop(ts/0.3))
    ct(d,["GEMINI IN GMAIL","TRAIN NAHI KARTA"],520,[92,92],[ORG,BLK],pop(ts/0.3))
    ap=ease((ts-0.5)/0.5); y=760+(1-ap)*380
    card(d,150,y,780,240,r=40)
    d.text((215,y+40),"tumhare email content se",font=F(48),fill=BLK)
    d.text((215,y+118),"model train nahi hota",font=F(48),fill=BLK)
    if ts>1.3: tick(d,855,y+205,36,pop((ts-1.3)/0.3))
    pill(d,"phir bhi choice tumhari hai",W/2,1110,GRN,s=48,scale=pop(max(0,ts-1.6)/0.35))
def s3(d,ts,p,tg):
    ct(d,["ABHI CHECK KARO"],370,[96],[BLK],pop(ts/0.3))
    ct(d,["Settings → Data privacy"],490,[56],[ORG],pop(ts/0.3))
    rows=[("1. Gmail, Chat, Meet","smart features"),("2. Google Workspace","smart features"),("3. Other Google products","smart features")]
    for i,(lab,sub) in enumerate(rows):
        ap=ease((ts-0.4-i*0.55)/0.45)
        if ap<=0: continue
        y=620+i*185; x=130+(1-ap)*(850 if i%2 else -850)
        # toggle flips off then settles on-check, to show it is a choice
        on=1-ease((ts-1.0-i*0.55)/0.4)*0.0
        toggle_row(d,x,y,lab,sub,on)
        if ts>1.35+i*0.55: tick(d,x+52,y+132,0.001)  # no-op keep timing simple
    pill(d,"teeno alag-alag hain",W/2,1225,BLK,s=48,scale=pop(max(0,ts-1.9)/0.35))
def s4(d,ts,p,tg):
    ct(d,["EK TRADE-OFF"],380,[100],[BLK],pop(ts/0.3))
    ct(d,["PEHLA OFF = YE BAND"],510,[80],[RED],pop(ts/0.3))
    for i,it in enumerate(["Primary / Social / Promotions tabs","Smart Compose + Smart Reply","summary cards"]):
        ap=ease((ts-0.45-i*0.5)/0.45)
        if ap<=0: continue
        y=680+i*128; x=110+(1-ap)*850
        card(d,x,y,860,100,r=26); d.text((x+40,y+27),it,font=F(42 if len(it)<30 else 36),fill=BLK)
        if ts>0.95+i*0.5:
            d.ellipse([x+860-82,y+19,x+860-20,y+81],fill=RED); d.text((x+860-65,y+28),"✕",font=F(36),fill=WHT)
    pill(d,"save karo · dost ko bhejo",W/2,1145+8*math.sin(tg*3),ORG,s=52,scale=pop(max(0,ts-2.0)/0.35))
    ct(d,["choice soch ke lo"],1280,[54],[MUT],pop(max(0,ts-2.35)/0.35))

SCENES=[s0,s1,s2,s3,s4]
LINES=[
 "Gmail AI bank statement dekh sakta hai? Teen settings check karo.",
 "Smart features on hain toh Gmail content personalise karta hai.",
 "Par Google kehta hai, Gemini email se model train nahi karta.",
 "Settings, Data privacy — ye teen toggles check karo.",
 "Pehla off toh tabs, Smart Compose band. Save karo, dost ko bhejo!"]
CAPS=["Gmail AI bank statement dekh sakta hai?".split(),"Smart features content personalise karte hain".split(),
 "Gemini email se train nahi karta".split(),"Settings → Data privacy → 3 toggles".split(),
 "Save karo, dost ko bhejo".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","140",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    name="2026-12-23-gmail-ai-settings"; auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p); auds.append(p); durs.append(dur(p)+0.35)
    total=sum(durs)+0.3; inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(sum(durs[:i])*1000)}|{int(sum(durs[:i])*1000)},apad[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.07,tremolo=f=1.8:d=0.8[beat];[voice][beat]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-f","lavfi","-i","sine=frequency=55:sample_rate=44100","-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/{name}.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    for fr in range(int(total*FPS)):
        t=fr/FPS; si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t); d=ImageDraw.Draw(img,"RGBA")
        SCENES[si](d,ts,p,t)
        if ts<0.10 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(70*(1-ts/0.10))))
        karaoke(d,CAPS[si],p); chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    subprocess.run(["ffmpeg","-y","-v","error","-ss","1.2","-i",out,"-frames:v","1","-q:v","3",f"{OUT}/{name}-cover.jpg"],check=True)
    for ss in [0.4,1.2,4.5,8.0,11.5,15.0]:
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-i",out,"-frames:v","1","-q:v","4",f"{TMP}/frame-{ss}.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
