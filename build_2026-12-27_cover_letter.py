#!/usr/bin/env python3
"""27 Dec cover-letter reel (Week-1 batch Reel 3, shifted by New Year trending reel).
Animated explainer: robot narrator, letter typing, live word counter, checklist.
Retention change vs 26 Dec (108 Views, 3s avg, 68.3% skip): ~15s, payoff frame 1,
proof by scene 2, formula on screen early. Preview only; publish after approval."""
import math, os, subprocess, sys, wave, struct
sys.path.insert(0, os.path.expanduser("~/workspace/instagram/reels"))
from build_pilot_chatbot_agent_v2 import (W,H,FPS,CREAM,PAPER,ORG,ORGD,BLK,MUT,WHT,GRN,SAND,TAN,
    F,clamp,ease,pop,lerp,bg,text_c,pill,card,tick,bubble,robot,ground,chrome,tts,dur)
from PIL import Image, ImageDraw
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/cover_letter"; os.makedirs(TMP,exist_ok=True)

def head(d,l1,l2,ts,col2=ORG):
    text_c(d,l1,W/2,252,112,BLK,pop(ts/0.45))
    if l2: text_c(d,l2,W/2,392,96,col2,pop((ts-0.25)/0.45))

def letter(d,cx,cy,s,words=150,parts=True):
    w,h=620*s,820*s; x,y=cx-w/2,cy-h/2
    card(d,x,y,w,h,r=int(36*s),outline=BLK)
    text_c(d,"COVER LETTER",cx,y+62*s,44,ORG,s)
    text_c(d,"Dear Hiring Team,",cx,y+145*s,46,BLK,s)
    rows=[("STRENGTH","Sales internship me"),("2 SKILLS","baat-cheet + follow-up"),("COMPANY","aapki team ke liye")]
    for i,(a,b) in enumerate(rows):
        ry=y+(245+i*150)*s
        if parts:
            pill(d,a,cx,ry,ORG if i!=1 else BLK,s=int(40*s),scale=s)
            text_c(d,b,cx,ry+58*s,42,MUT,s)
        else:
            d.rounded_rectangle([x+70*s,ry-18*s,x+w-70*s,ry+18*s],radius=int(18*s),fill=SAND)
    text_c(d,f"{int(words)} words",cx,y+h-62*s,52,ORG,s)

def s0(d,ts,p,tg):
    text_c(d,"BLANK PAGE?",W/2,240,124,BLK,pop(ts/0.35))
    text_c(d,"150 WORDS READY",W/2,400,104,ORG,pop((ts-0.15)/0.35))
    letter(d,660,1030,0.92,words=min(150,150*ease(ts/1.4)))
    robot(d,195,1140,0.58,tg,armL=0.15,armR=0.95,mouth="grin",look=20)
    pill(d,"5 MINUTE",215,1340,ORG,s=52,scale=pop((ts-0.6)/0.35))
    pill(d,"DUMMY DATA",215,1450,BLK,s=38,scale=pop((ts-0.8)/0.35))

def s1(d,ts,p,tg):
    head(d,"AI KO BAS","2 CHEEZEIN DI",ts)
    for i,(t1,t2) in enumerate([("MERI PROFILE","Sales intern"),("JOB DESCRIPTION","Customer support")]):
        ap=ease((ts-i*0.7)/0.6); cx=lerp(-700 if i==0 else W+700,540,ap); cy=680+i*330
        card(d,cx-430,cy-120,860,240,r=40,outline=BLK if i==0 else ORG)
        text_c(d,t1,cx,cy-72,58,ORG if i else BLK)
        text_c(d,t2,cx,cy+28,56,MUT)
    robot(d,210,1340,0.5,tg,armL=0.15,armR=0.9,mouth="smile",look=20)
    if ts>1.6: pill(d,"kuch invent nahi",620,1335,ORG,s=52,scale=pop((ts-1.6)/0.4))

def s2(d,ts,p,tg):
    head(d,"LETTER KE","3 HISSE",ts)
    words=int(150*ease(ts/3.4))
    letter(d,540,1010,1.0,words=words)
    robot(d,150,1420,0.42,tg,armL=0.15,armR=0.9,mouth="smile",look=20)

def s3(d,ts,p,tg):
    head(d,"BHEJNE SE PEHLE","CHECK KARO",ts)
    card(d,110,570,860,560,r=44)
    for i,ln in enumerate(["Naam sahi hai?","Role sahi hai?","Company sahi hai?"]):
        rp=pop((ts-0.5-i*0.8)/0.45)
        if rp<=0.05: continue
        tick(d,250,690+i*170,42,rp,GRN)
        # left-ish text via center offset
        text_c(d,ln,645,645+i*170,56,BLK,rp)
    robot(d,300,1330,0.58,tg,armL=0.15,armR=0.95,mouth="grin",look=18)
    pill(d,"copy-paste mat karo",680,1335,ORG,s=50,scale=pop((ts-2.2)/0.4))

def s4(d,ts,p,tg):
    head(d,"AGLI APPLICATION","ME KAAM AAYEGA",ts)
    letter(d,400,1010,0.78,words=150)
    bp=pop((ts-0.6)/0.45)
    if bp>0.05:
        card(d,700,820,300*bp,380*bp,r=38,outline=ORG)
        # bookmark
        cx=850; d.polygon([(cx-55,900),(cx+55,900),(cx+55,1030),(cx,975),(cx-55,1030)],fill=ORG)
        text_c(d,"SAVE",cx,1085,64,BLK,bp)
    robot(d,880,1410,0.46,tg,armL=0.95,armR=0.15,mouth="grin",look=-18)
    pill(d,"save kar lo",540,1460,ORG,s=54,scale=pop((ts-1.2)/0.4))

SCENES=[s0,s1,s2,s3,s4]
LINES=[
 "Blank page? Ek sau pachaas words ka cover letter ready!",
 "AI ko profile aur job description diya. Bas, kuch invent nahi.",
 "Pehli line strength. Beech me do skills. Aakhir me company ki baat.",
 "Bhejne se pehle naam, role, company check karo.",
 "Save karo. Agli application me kaam aayega."]
CAPS=["Blank page 150 words ready".split(),
 "Profile aur job description diya".split(),
 "Strength do skills company baat".split(),
 "Naam role company check karo".split(),
 "Save karo kaam aayega".split()]

def karaoke2(d,words,prog,y=1580):
    idx=min(len(words)-1,int(prog*len(words))); per=2; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(78); widths=[d.textlength(w,font=f) for w in chunk]; total=sum(widths)+38*(len(chunk)-1)
    x=(W-total)/2
    d.rounded_rectangle([x-34,y-26,x+total+34,y+116],radius=30,fill=(255,255,255,235),outline=(20,20,20,60),width=3)
    for i,w in enumerate(chunk):
        if start+i==idx:
            d.rounded_rectangle([x-16,y-14,x+widths[i]+16,y+104],radius=22,fill=ORG)
            d.text((x,y),w,font=f,fill=WHT)
        else: d.text((x,y),w,font=f,fill=BLK)
        x+=widths[i]+38

def sfx_track(total,bounds,path):
    sr=44100; n=int(total*sr); buf=[0.0]*n
    def pop_at(t0,freq=720,vol=0.08,dur_s=0.16):
        s0=int(t0*sr)
        for i in range(int(dur_s*sr)):
            if s0+i<n: buf[s0+i]+=vol*math.sin(2*math.pi*freq*i/sr)*math.exp(-i/(sr*0.04))
    for b in bounds[1:]: pop_at(b,520,0.07,0.2)
    for i in range(3): pop_at(bounds[2]+0.5+i*0.8,900,0.06)
    for i in range(3): pop_at(bounds[3]+0.5+i*0.8,1040,0.07)
    t0=0.3
    while t0<total-0.2:
        pop_at(t0,58,0.045,0.24); t0+=0.6
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/v_{i}.mp3"
        for attempt in range(3):
            try:
                if not (os.path.exists(p) and os.path.getsize(p)>10000): tts(ln,p,"130")
                break
            except Exception:
                if attempt==2: raise
        auds.append(p); durs.append(max(dur(p)+0.35,[2.9,3.0,3.9,3.0,2.7][i]))
    total=sum(durs)+0.3; bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    sfx=f"{TMP}/sfx.wav"; sfx_track(total,bounds,sfx)
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    inputs+=["-i",sfx]
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0,volume=1.25[voice];[{len(auds)}:a]volume=0.4[sfx];[voice][sfx]amix=inputs=2:normalize=0,alimiter=limit=0.95,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/2026-12-27-cover-letter-preview.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    frame_at={bounds[i]+durs[i]*0.82:chr(97+i) for i in range(5)}
    cover_at=bounds[0]+2.2
    for fr in range(int(total*FPS)):
        t=fr/FPS
        si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t); d=ImageDraw.Draw(img,"RGBA")
        SCENES[si](d,ts,p,t)
        if ts<0.15 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(70*(1-ts/0.15))))
        karaoke2(d,CAPS[si],p); chrome(d,t,total)
        for ft,tag in frame_at.items():
            if abs(t-ft)<0.5/FPS: img.save(f"{TMP}/frame-{tag}.jpg",quality=92)
        if abs(t-cover_at)<0.5/FPS: img.save(f"{OUT}/2026-12-27-cover-letter-cover.jpg",quality=92)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    imgs=[Image.open(f"{TMP}/frame-{t}.jpg").resize((300,533)) for t in "abcde"]
    sheet=Image.new("RGB",(300*5,533),"white")
    for i,im in enumerate(imgs): sheet.paste(im,(i*300,0))
    sheet.save(f"{OUT}/2026-12-27-cover-letter-contact-sheet.jpg",quality=92)
    print(out,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
