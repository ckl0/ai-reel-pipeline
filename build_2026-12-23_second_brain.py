#!/usr/bin/env python3
"""Second-brain file reel 2026-12-23 (2-reel test day 1, afternoon).
Calmer cut after 2026-12-22 'bhot rushed' feedback: 5 scenes, one point,
slower voiceover, scene changes breathe (~2.5-3.5s each)."""
import math, os, subprocess, random
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/secondbrain"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,245,240); BG2=(238,224,198); ORG=(255,92,40); BLK=(20,20,20); MUT=(110,98,84); WHT=(255,255,255); GRN=(22,163,74); RED=(220,38,38)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p); return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
random.seed(11); PARTS=[(random.random(),random.random(),random.random()) for _ in range(55)]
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
def file_card(d,cx,cy,scale=1.0,label="meri-profile.md"):
    scale=max(0.35,scale)
    w,h=520*scale,340*scale; x,y=cx-w/2,cy-h/2
    card(d,x,y,w,h,r=int(34*scale))
    # folded corner
    d.polygon([(x+w-90*scale,y),(x+w,y+90*scale),(x+w-90*scale,y+90*scale)],fill=(243,235,220,255))
    d.text((x+44*scale,y+40*scale),"1 FILE",font=F(58*scale),fill=ORG)
    d.text((x+44*scale,y+122*scale),label,font=F(44*scale),fill=BLK)
    for i,wd in enumerate([0.78,0.62,0.7]):
        yy=y+(205+i*42)*scale
        d.rectangle([x+44*scale,yy,x+44*scale+(w-88*scale)*wd,yy+20*scale],fill=(232,222,202,255))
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
    # payoff in frame 1: 1 file, every AI knows you
    sc=1+0.04*math.sin(tg*2.5)
    ct(d,["HAR NAYE AI KO"],360,[88],[BLK],pop(ts/0.3))
    ct(d,["DOBARA MAT","SAMJHAO"],540,[112,112],[ORG,BLK],pop(ts/0.3)*sc)
    file_card(d,W/2,1010+16*math.sin(tg*2),scale=pop(ts/0.35))
    pill(d,"1 file = kaam khatam",W/2,1260,BLK,s=50,scale=pop(max(0,ts-0.8)/0.35))
def s1(d,ts,p,tg):
    ct(d,["STEP 1"],350,[64],[MUT],pop(ts/0.3))
    ct(d,["CHATGPT SE","FILE BANWAO"],500,[104,104],[BLK,ORG],pop(ts/0.3))
    items=["tumhara kaam","likhne ka style","tumhare goals"]
    for i,it in enumerate(items):
        ap=ease((ts-0.45-i*0.55)/0.45)
        if ap<=0: continue
        y=760+i*140; x=170+(1-ap)*(-850 if i%2==0 else 850)
        card(d,x,y,740,104,r=28); d.text((x+46,y+28),it,font=F(48),fill=BLK)
        if ts>0.95+i*0.55: tick(d,x+655,y+52,34,pop((ts-0.95-i*0.55)/0.3))
    pill(d,"profile file ready",W/2,1245,GRN,s=48,scale=pop(max(0,ts-2.1)/0.35))
def s2(d,ts,p,tg):
    ct(d,["STEP 2"],350,[64],[MUT],pop(ts/0.3))
    ct(d,["WAHI FILE","HAR AI ME"],500,[104,104],[BLK,ORG],pop(ts/0.3))
    apps=["ChatGPT","Claude","Gemini"]
    for i,a in enumerate(apps):
        ap=ease((ts-0.4-i*0.45)/0.45)
        if ap<=0: continue
        x=95+i*315; y=800+(1-ap)*300+12*math.sin(tg*2.2+i*1.6)
        card(d,x,y,275,190,r=34)
        d.text((x+34,y+34),a,font=F(46),fill=BLK)
        if ts>0.95+i*0.45: tick(d,x+140,y+135,32,pop((ts-0.95-i*0.45)/0.3))
    # travelling file dot-path
    k=ease((ts-0.7)/1.7)
    fx=230+k*620; fy=740-70*math.sin(k*math.pi)
    d.ellipse([fx-26,fy-26,fx+26,fy+26],fill=ORG)
    d.text((fx-13,fy-24),"1",font=F(40),fill=WHT)
    pill(d,"upload karo, bas",W/2,1130,BLK,s=50,scale=pop(max(0,ts-1.9)/0.35))
def s3(d,ts,p,tg):
    ct(d,["AB HAR AI"],400,[112],[BLK],pop(ts/0.3))
    ct(d,["TUMHE JAANTA HAI"],530,[96],[ORG],pop(ts/0.3))
    ap=ease((ts-0.45)/0.5); y=700+(1-ap)*420
    card(d,150,y,780,300,r=44)
    d.text((210,y+42),"“Tumhare style me",font=F(52),fill=BLK)
    d.text((210,y+118),"likh diya.”",font=F(52),fill=BLK)
    if ts>1.25: tick(d,815,y+215,40,pop((ts-1.25)/0.3))
    pill(d,"pehle din se context",W/2,1120,GRN,s=50,scale=pop(max(0,ts-1.5)/0.35))
    ct(d,["file context hai, memory nahi"],1255,[50],[MUT],pop(max(0,ts-1.85)/0.35))
def s4(d,ts,p,tg):
    ct(d,["EK DHYAAN"],400,[112],[BLK],pop(ts/0.3))
    ct(d,["PRIVATE CHEEZ NAHI"],530,[84],[RED],pop(ts/0.3))
    for i,it in enumerate(["password","ID / Aadhaar","bank details"]):
        ap=ease((ts-0.45-i*0.5)/0.45)
        if ap<=0: continue
        y=680+i*128; x=190+(1-ap)*850
        card(d,x,y,700,96,r=26); d.text((x+44,y+24),it,font=F(46),fill=BLK)
        if ts>0.9+i*0.5:
            d.ellipse([x+595,y+18,x+657,y+80],fill=RED); d.text((x+612,y+27),"✕",font=F(38),fill=WHT)
    pill(d,"prompt caption me hai",W/2,1130+8*math.sin(tg*3),ORG,s=52,scale=pop(max(0,ts-1.9)/0.35))
    ct(d,["save karo · follow karo"],1285,[56],[MUT],pop(max(0,ts-2.25)/0.35))

SCENES=[s0,s1,s2,s3,s4]
LINES=[
 "Har naye AI ko khud ko dobara mat samjhao. Ek file kaafi hai.",
 "ChatGPT se apni profile file banwao. Kaam, style, goals.",
 "Wahi file Claude ya Gemini me upload kar do.",
 "Ab har AI ko pehle din se tumhara context milega.",
 "Bas password aur ID kabhi mat daalna. Prompt caption me hai, save karo!"]
CAPS=["Har naye AI ko dobara mat samjhao".split(),"ChatGPT se profile file banwao".split(),
 "Wahi file har AI me".split(),"Pehle din se context milega".split(),
 "Prompt caption me — save karo".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","138",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    name="2026-12-23-second-brain-file"; auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p); auds.append(p); durs.append(dur(p)+0.45)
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
    subprocess.run(["ffmpeg","-y","-v","error","-ss","1.0","-i",out,"-frames:v","1","-q:v","3",f"{OUT}/{name}-cover.jpg"],check=True)
    for ss in [0.4,4.0,7.5,11.0,14.5]:
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-i",out,"-frames:v","1","-q:v","4",f"{TMP}/frame-{ss}.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
