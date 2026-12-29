#!/usr/bin/env python3
"""26 Dec New Year greeting reel V2 — Chaitanya: "Thodi aur ach aur clear".
Bigger text, fewer words/scene, slower calmer pacing, voice above music,
one idea per scene, frame-1 payoff, prompt proof, hosting truth, Share CTA.
Preview only; publish after his approval."""
import math, os, subprocess, sys, wave, struct
sys.path.insert(0, os.path.expanduser("~/workspace/instagram/reels"))
from build_pilot_chatbot_agent_v2 import (W,H,FPS,CREAM,PAPER,ORG,ORGD,BLK,MUT,WHT,GRN,SAND,TAN,
    F,clamp,ease,pop,lerp,bg,text_c,pill,card,tick,bubble,robot,ground,chrome,tts,dur)
from PIL import Image, ImageDraw
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/ny_greeting_v2"; os.makedirs(TMP,exist_ok=True)

def confetti(d,ts,n=18):
    for i in range(n):
        cx=(i*211+70)%W; cy=300+((ts*170+i*131)%980)
        d.rectangle([cx,cy,cx+22,cy+14],fill=(ORG if i%3==0 else BLK if i%3==1 else (255,181,157))+(215,))

def phone(d,cx,cy,s,opened=True):
    """Big clear phone. s=1 -> 540x880."""
    w,h=540*s,880*s; x,y=cx-w/2,cy-h/2
    card(d,x,y,w,h,r=int(56*s),outline=BLK)
    d.rounded_rectangle([cx-72*s,y+22*s,cx+72*s,y+60*s],radius=int(12*s),fill=BLK)
    text_c(d,"2027",cx,y+92*s,72,ORG,s)
    text_c(d,"Happy New Year",cx,y+188*s,56,BLK,s)
    text_c(d,"Aarav!",cx,y+272*s,118,ORG,s)
    if opened:
        text_c(d,"Canteen wali chai",cx,y+452*s,48,MUT,s)
        text_c(d,"abhi bhi yaad hai!",cx,y+528*s,48,BLK,s)
        pill(d,"— tumhara dost",cx,y+650*s,BLK,s=int(50*s),scale=s)
    else:
        pill(d,"Tap karo",cx,y+520*s,ORG,s=int(64*s),scale=s)

def head(d,l1,l2,ts,col2=ORG):
    text_c(d,l1,W/2,252,112,BLK,pop(ts/0.45))
    if l2: text_c(d,l2,W/2,392,96,col2,pop((ts-0.25)/0.45))

def s0(d,ts,p,tg): # VIRAL HOOK frame 1: pattern interrupt + payoff visible + curiosity gap
    text_c(d,"FORWARD",W/2,240,138,BLK,pop(ts/0.35))
    text_c(d,"MAT BHEJO!",W/2,400,138,ORG,pop((ts-0.15)/0.35))
    confetti(d,ts)
    phone(d,655,1020,0.98,opened=True)
    robot(d,185,1130,0.58,tg,armL=0.15,armR=0.95,mouth="grin",look=20)
    pill(d,"YE BHEJO",215,1320,ORG,s=52,scale=pop((ts-0.6)/0.35))
    pill(d,"DUMMY NAAM",215,1435,BLK,s=38,scale=pop((ts-0.8)/0.35))

def s1(d,ts,p,tg): # boring forward
    head(d,"WAHI BORING","FORWARD?",ts)
    ap=ease(ts/0.7); cx=lerp(-860,110,ap)
    card(d,cx,560,860,380,r=40)
    text_c(d,"Happy New Year!!!",cx+430,665,68,MUT)
    text_c(d,"sabko ek jaisa",cx+430,775,56,MUT)
    if ts>1.2:
        xp=ease((ts-1.2)/0.5)
        d.line([cx+60,880,cx+60+740*xp,620],fill=ORG,width=24)
    robot(d,330,1210,0.72,tg,armL=0.95,armR=0.95,mouth="flat",look=10)
    if ts>1.8:
        bubble(d,560,1060,460,180,"naam wala\nbhejo na!",60,tail=(520,1180))

def s2(d,ts,p,tg): # prompt screen proof, 3 big lines, slow reveal
    head(d,"AI KO BAS","YE BOLA",ts)
    ap=ease(ts/0.7); cx=lerp(W+60,90,ap)
    card(d,cx,560,900,620,r=44)
    d.rounded_rectangle([cx,560,cx+900,688],radius=44,fill=BLK)
    d.rectangle([cx,640,cx+900,688],fill=BLK)
    text_c(d,"AI CHAT  •  DUMMY",cx+450,588,54,WHT)
    lines=["Mere dost Aarav ke liye","New Year page banao.","Canteen wali yaad daalo."]
    for i,ln in enumerate(lines):
        lp=pop((ts-0.7-i*0.8)/0.4)
        if lp>0.05: text_c(d,ln,cx+450,745+i*118,60,BLK,lp)
    if ts>3.2:
        for i in range(3):
            r=17+7*math.sin(tg*6+i*1.2)
            d.ellipse([cx+390+i*60-r,1108-r,cx+390+i*60+r,1108+r],fill=ORG)
    robot(d,210,1330,0.5,tg,armL=0.15,armR=0.85+0.12*math.sin(tg*4),mouth="smile",look=20)
    if ts>3.2: pill(d,"page ban raha hai",640,1285,ORG,s=52,scale=pop((ts-3.2)/0.4))

def s3(d,ts,p,tg): # tap -> wish opens
    head(d,"TAP KARO,","WISH KHULI",ts)
    opened=ts>1.6
    if opened: confetti(d,ts-1.6,n=22)
    phone(d,540,1020,0.98,opened=opened)
    if not opened:
        r=44+12*math.sin(tg*5)
        d.ellipse([540-r,1020+150-r,540+r,1020+150+r],outline=BLK,width=9)
    robot(d,905,1240,0.52,tg,armL=0.95,armR=0.15,mouth="grin",look=-18)

def s4(d,ts,p,tg): # hosting truth + Share CTA
    head(d,"EK SACH","BHI SUNO",ts)
    card(d,90,560,900,400,r=40)
    rows=[("Page ki file","ban jati hai ✓",GRN),("Link chahiye?","Hosting lagegi",ORG)]
    for i,(a,b,c) in enumerate(rows):
        rp=pop((ts-0.5-i*0.9)/0.45)
        if rp<=0.05: continue
        text_c(d,a,W/2,625+i*185,64,BLK,rp)
        text_c(d,b,W/2,710+i*185,64,c,rp)
    robot(d,300,1240,0.66,tg,armL=0.15,armR=0.95,mouth="grin",look=18)
    bp=pop((ts-2.4)/0.45)
    if bp>0.05:
        card(d,580,1030,380*bp,330*bp,r=38,outline=ORG)
        cx,cy=770,1155
        d.line([cx-60,cy+60,cx+50,cy-50],fill=ORG,width=26)
        d.polygon([(cx+12,cy-82),(cx+84,cy-82),(cx+84,cy-10)],fill=ORG)
        text_c(d,"SHARE",cx,1250,62,BLK,bp)
    pill(d,"ye page apne dost ko bhejo",W/2,1405,ORG,s=52,scale=pop((ts-2.8)/0.4))

def s5(d,ts,p,tg): # loopable ending -> connects back to frame 1
    s0(d,ts+1.2,p,tg)
SCENES=[s0,s1,s2,s3,s4,s5]
LINES=[
 "Ruko! Forward mat bhejo. Ye naam wala page bhejo!",
 "Wahi boring forward? Naam wala bhejo na.",
 "AI ko bas naam bola, aur ek chhoti si yaad.",
 "Tap karo. Naam, yaad, wish, sab khul gaya.",
 "Sach ye hai, link ke liye hosting lagegi. Ye page apne dost ko bhejo!",
 "Aur haan, forward mat bhejo!"]
CAPS=["Ruko Forward mat bhejo Ye bhejo".split(),
 "Boring forward naam wala bhejo".split(),
 "Naam bola aur ek yaad".split(),
 "Tap karo wish khul gayi".split(),
 "Link ke liye hosting lagegi Dost ko bhejo".split(),
 "Forward mat bhejo".split()]

def karaoke2(d,words,prog,y=1540):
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
    for b in bounds[1:-1]: pop_at(b,520,0.07,0.2)
    pop_at(bounds[1]+1.2,340,0.08,0.22)
    pop_at(bounds[3]+1.6,1040,0.09,0.22)
    pop_at(bounds[4]+2.4,900,0.07)
    pop_at(bounds[5]+0.1,1040,0.08,0.2)
    t0=0.3
    while t0<total-0.2:
        pop_at(t0,58,0.045,0.24); t0+=0.6
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/v2_{i}.mp3"
        for attempt in range(3):
            try:
                if not (os.path.exists(p) and os.path.getsize(p)>10000): tts(ln,p,"130")
                break
            except Exception:
                if attempt==2: raise
        auds.append(p)
        durs.append(max(dur(p)+0.35,[3.0,3.0,4.2,3.3,4.3,1.7][i]))
    total=sum(durs)+0.3
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    sfx=f"{TMP}/sfx.wav"; sfx_track(total,bounds,sfx)
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    inputs+=["-i",sfx]
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    # voice clearly above music/sfx
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0,volume=1.25[voice];[{len(auds)}:a]volume=0.4[sfx];[voice][sfx]amix=inputs=2:normalize=0,alimiter=limit=0.95,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/2026-12-26-new-year-greeting-v2-preview.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    frame_at={bounds[i]+durs[i]*0.82:chr(97+i) for i in range(6)}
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
        if abs(t-cover_at)<0.5/FPS: img.save(f"{OUT}/2026-12-26-new-year-greeting-v2-cover.jpg",quality=92)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    imgs=[Image.open(f"{TMP}/frame-{t}.jpg").resize((300,533)) for t in "abcdef"]
    sheet=Image.new("RGB",(300*6,533),"white")
    for i,im in enumerate(imgs): sheet.paste(im,(i*300,0))
    sheet.save(f"{OUT}/2026-12-26-new-year-greeting-v2-contact-sheet.jpg",quality=92)
    print(out,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
