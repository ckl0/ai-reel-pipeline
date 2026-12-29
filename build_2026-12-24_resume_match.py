#!/usr/bin/env python3
"""Reel1 Week1 approved batch 2026-12-24: resume vs JD match 62/100, dummy data.
Prev reel retention: 121 views, avg 4s/17s, skip 78.6%, saves0 shares1 follows1
-> frame1 result+number+screen proof, VO payoff first, one point."""
import math, os, subprocess, random
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/resumematch"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,245,240); BG2=(238,224,198); ORG=(255,92,40); BLK=(20,20,20); MUT=(110,98,84); WHT=(255,255,255); GRN=(22,163,74); RED=(220,38,38)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p); return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
random.seed(24); PARTS=[(random.random(),random.random(),random.random()) for _ in range(55)]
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
def ct(d,lines,y,sizes,colors,scale=1.0):
    total=sum(s*1.12 for s in sizes); cy=y-total/2
    for line,s,col in zip(lines,sizes,colors):
        f=F(max(10,s*scale)); tw=d.textlength(line,font=f)
        if tw>1010: f=F(s*scale*1010/tw); tw=d.textlength(line,font=f)
        d.text(((W-tw)/2,cy),line,font=f,fill=col); cy+=s*1.12*scale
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
    pill(d,"DUMMY DATA",W-190,54,ORG,s=38)

def s0(d,ts,p,tg):
    n=int(62*ease(ts/1.4))
    ct(d,["RESUME MATCH SCORE"],300,[72],[BLK],pop(ts/0.3))
    ct(d,[f"{n}/100"],470,[170],[ORG],pop(ts/0.3))
    # screen proof already in frame 1: dummy resume + JD cards
    for i,(lab,sub) in enumerate([("DUMMY RESUME","support · tickets · SLA"),("DUMMY JOB DESCRIPTION","ticketing · SLA · docs")]):
        ap=ease((ts-0.1-i*0.25)/0.45); x=110+(1-ap)*(-860 if i==0 else 860); y=680+i*190
        card(d,x,y,860,150,r=30); d.text((x+42,y+26),lab,font=F(46),fill=BLK); d.text((x+42,y+88),sub,font=F(38,False),fill=MUT)
    pill(d,"keywords missing the",W/2,1100,BLK,s=52,scale=pop(max(0,ts-1.0)/0.35))
def s1(d,ts,p,tg):
    ct(d,["5 KEYWORDS","MISSING THE"],410,[96,96],[BLK,ORG],pop(ts/0.3))
    for i,kw in enumerate(["ticketing tool","SLA","documentation","escalation","shift handover"]):
        ap=ease((ts-0.35-i*0.45)/0.4)
        if ap<=0: continue
        y=620+i*118; x=150+(1-ap)*-820
        card(d,x,y,780,92,r=26); d.text((x+40,y+24),kw,font=F(44),fill=BLK)
        if ts>0.8+i*0.45: tick(d,x+700,y+46,30,pop((ts-0.8-i*0.45)/0.3))
def s2(d,ts,p,tg):
    ct(d,["KAAM KIYA THA,","LIKHA NAHI THA"],410,[88,88],[BLK,ORG],pop(ts/0.3))
    ap=ease((ts-0.4)/0.5); y=620+(1-ap)*360
    card(d,130,y,820,430,r=40)
    d.text((190,y+40),"DUMMY RESUME",font=F(46),fill=MUT)
    for i,kw in enumerate(["ticketing tool ✓","SLA ✓","documentation ✓"]):
        if ts>0.9+i*0.5:
            yy=y+130+i*92; d.rounded_rectangle([180,yy,900,yy+72],radius=18,fill=(255,92,40,55))
            d.text((210,yy+14),kw,font=F(46),fill=BLK)
    pill(d,"kuch invent nahi kiya",W/2,1140,GRN,s=50,scale=pop(max(0,ts-2.0)/0.35))
def s3(d,ts,p,tg):
    ct(d,["PEHLE MATCH CHECK,","PHIR APPLY"],450,[86,96],[BLK,ORG],pop(ts/0.3))
    pill(d,"Save kar lo",W/2,760,ORG,s=64,scale=pop(max(0,ts-0.5)/0.35))
    ct(d,["prompt ke liye comment"],950,[52],[MUT],pop(max(0,ts-0.9)/0.35))
    pill(d,"WORKFLOW",W/2,1030,BLK,s=72,scale=pop(max(0,ts-1.1)/0.35))
    ct(d,["free 10 workflows kit"],1200,[48],[MUT],pop(max(0,ts-1.5)/0.35))

SCENES=[s0,s1,s2,s3]
LINES=[
 "Dummy resume ka match score sirf 62 aaya. Keywords missing the.",
 "AI ne paanch missing keywords dikhaye — ticketing tool, SLA, documentation.",
 "Teeno kaam asal me kiye the, bas resume me likhe nahi the. Kuch invent nahi kiya.",
 "Apply se pehle ye check kar lo. Save karo, comment WORKFLOW."]
CAPS=["Match score sirf 62/100 aaya".split(),"5 keywords missing the".split(),
 "Kaam kiya tha likha nahi tha".split(),"Save karo comment WORKFLOW".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","140",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    name="2026-12-24-resume-match-score"; auds=[]; durs=[]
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
    # cover: hook words cream/black/orange
    img=bg(1.0); d=ImageDraw.Draw(img,"RGBA"); chrome(d,0,1)
    ct(d,["62/100"],520,[200],[ORG]); ct(d,["KEYWORDS","MISSING THE"],800,[110,110],[BLK,BLK])
    pill(d,"@ck.builds.ai",W/2,1120,BLK,s=48)
    img.save(f"{OUT}/{name}-cover.jpg",quality=92)
    for ss in [0.4,1.2,4.5,8.0,11.5,15.0]:
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-i",out,"-frames:v","1","-q:v","4",f"{TMP}/frame-{ss}.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
