#!/usr/bin/env python3
"""26 Dec trending reel (topic approved): New Year greeting page, dummy name/memory.
Animated explainer, robot mascot, payoff frame 1 (retention change: prev skip 73.1%,
avg watch 3s/19s -> payoff first, shorter cut). Preview draft; publish after preview approval."""
import math, os, subprocess, sys, wave, struct
sys.path.insert(0, os.path.expanduser("~/workspace/instagram/reels"))
from build_pilot_chatbot_agent_v2 import (W,H,FPS,CREAM,PAPER,ORG,ORGD,BLK,MUT,WHT,GRN,SAND,TAN,
    F,clamp,ease,pop,lerp,bg,text_c,pill,card,tick,bubble,robot,ground,karaoke,chrome,tts,dur)
from PIL import Image, ImageDraw
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/ny_greeting"; os.makedirs(TMP,exist_ok=True)

def confetti(d,ts,n=26,y0=180,span=950):
    for i in range(n):
        cx=(i*173+60)%W; cy=y0+((ts*260+i*97)%span)
        d.rectangle([cx,cy,cx+16,cy+10],fill=(ORG if i%3==0 else BLK if i%3==1 else (255,181,157))+(220,))

def phone(d,cx,cy,s,ts,opened=True):
    w,h=430*s,760*s; x,y=cx-w/2,cy-h/2
    card(d,x,y,w,h,r=int(52*s),outline=BLK)
    d.rounded_rectangle([cx-70*s,y+20*s,cx+70*s,y+56*s],radius=int(10*s),fill=BLK)
    text_c(d,"2027",cx,y+95*s,54,ORG,s)
    text_c(d,"Happy New Year",cx,y+165*s,42,BLK,s)
    text_c(d,"Aarav!",cx,y+232*s,92,ORG,pop(ts/0.35)*s if s else 0)
    if opened:
        text_c(d,"College canteen ki",cx,y+365*s,34,MUT,s)
        text_c(d,"woh last chai...",cx,y+418*s,34,MUT,s)
        text_c(d,"abhi bhi yaad hai!",cx,y+478*s,36,BLK,s)
        pill(d,"— tumhara dost",cx,y+585*s,BLK,s=int(42*s),scale=s)
    else:
        pill(d,"Tap karo",cx,y+470*s,ORG,s=int(50*s),scale=s)

def s0(d,ts,p,tg): # payoff frame 1: page khula, confetti, 1 prompt number
    text_c(d,"1 PROMPT SE",W/2,248,104,BLK,pop(ts/0.22))
    text_c(d,"DOST KE NAAM KA PAGE",W/2,368,72,ORG,pop((ts-0.15)/0.22))
    phone(d,600,880,0.92,ts,opened=True)
    confetti(d,ts)
    robot(d,235,1120,0.72,tg,armL=0.2,armR=0.95,mouth="grin",look=20)
    pill(d,"sirf 6 din bache",330,1265,ORG,s=50,scale=pop((ts-0.5)/0.3))

def s1(d,ts,p,tg): # boring forward vs naam wala
    text_c(d,"WAHI BORING",W/2,248,96,BLK,pop(ts/0.3))
    text_c(d,"FORWARD?",W/2,360,96,ORG,pop((ts-0.2)/0.3))
    ap=ease(ts/0.45); cx=lerp(-720,150,ap)
    card(d,cx,500,780,360,r=36)
    text_c(d,"Happy New Year!!!",cx+390,600,50,MUT)
    text_c(d,"(sab ko ek jaisa)",cx+390,690,44,MUT)
    if ts>0.9:
        xp=ease((ts-0.9)/0.3)
        d.line([cx+70,800,cx+70+640*xp,560],fill=ORG,width=20)
    ground(d,1345)
    robot(d,360,1100,0.78,tg,armL=0.95,armR=0.95,mouth="flat",look=10)
    if ts>1.3:
        bubble(d,560,960,470,160,"naam wala\nbhejo na!",52,tail=(500,1060))

def s2(d,ts,p,tg): # screen proof: prompt typing
    text_c(d,"AI KO BAS YE BOLA",W/2,248,84,BLK,pop(ts/0.3))
    ap=ease(ts/0.45); cx=lerp(W+80,130,ap)
    card(d,cx,420,820,640,r=40)
    d.rectangle([cx,420,cx+820,520],fill=BLK)
    text_c(d,"AI CHAT  •  DUMMY NAAM",cx+410,448,46,WHT)
    lines=["Mere dost Aarav ke liye","New Year greeting page banao.","College canteen wali yaad","daalo, tap karne par khule."]
    for i,ln in enumerate(lines):
        start=0.55+i*0.75
        shown=ln[:max(0,int(len(ln)*clamp((ts-start)/0.65)))]
        if shown: text_c(d,shown,cx+410,590+i*88,46,BLK)
    if ts>3.7:
        for i in range(3):
            r=15+7*math.sin(tg*8+i*1.2)
            d.ellipse([cx+340+i*54-r,975-r,cx+340+i*54+r,975+r],fill=ORG)
        text_c(d,"page ban raha hai...",cx+410,1020,42,MUT)
    robot(d,220,1200,0.58,tg,armL=0.15,armR=0.85+0.15*math.sin(tg*6),mouth="smile",look=20)

def s3(d,ts,p,tg): # page khulta hai: tap -> wish
    text_c(d,"PAGE KHUL GAYA",W/2,248,96,ORG,pop(ts/0.3))
    opened=ts>1.0
    phone(d,540,900,1.0,ts,opened=opened)
    if ts>1.0: confetti(d,ts-1.0,n=34)
    if ts<=1.0:
        # tap finger dot pulsing on button
        r=34+10*math.sin(tg*7)
        d.ellipse([540-r,900+95-r,540+r,900+95+r],outline=BLK,width=8)
    robot(d,905,1180,0.55,tg,armL=0.95,armR=0.2,mouth="grin",look=-18)
    pill(d,"naam + yaad + wish",360,1275,BLK,s=50,scale=pop((ts-1.4)/0.3))

def s4(d,ts,p,tg): # sach + Share CTA
    text_c(d,"EK SACH BHI",W/2,248,92,BLK,pop(ts/0.3))
    card(d,120,400,840,430,r=36)
    rows=[("HTML page ki file","ban jati hai ✓"),("WhatsApp link chahiye","to hosting lagegi"),("Bina hosting","file bhej do")]
    for i,(a,b) in enumerate(rows):
        rp=pop((ts-0.4-i*0.55)/0.35)
        if rp<=0.05: continue
        text_c(d,a,W/2,470+i*125,50,BLK,rp)
        text_c(d,b,W/2,528+i*125,46,ORG if i==1 else MUT,rp)
    ground(d,1345)
    robot(d,330,1120,0.74,tg,armL=0.2,armR=0.95,mouth="grin",look=18)
    bp=pop((ts-2.2)/0.32)
    if bp>0.05:
        card(d,590,960,360*bp,300*bp,r=34,outline=ORG)
        # share arrow icon
        cx,cy=770,1075
        d.line([cx-55,cy+55,cx+45,cy-45],fill=ORG,width=22)
        d.polygon([(cx+15,cy-70),(cx+75,cy-70),(cx+75,cy-10)],fill=ORG)
        text_c(d,"SHARE",cx,1160,54,BLK,bp)
    pill(d,"us dost ko share karo",W/2,1280,ORG,s=48,scale=pop((ts-2.5)/0.35))

SCENES=[s0,s1,s2,s3,s4]
LINES=[
 "Ek prompt se dost ke naam ka New Year page ban gaya!",
 "Wahi boring forward bhejoge? Naam wala bhejo na.",
 "AI ko bas ye bola, dost ka naam aur ek chhoti si yaad.",
 "Page khula, naam, yaad aur wish, sab screen par.",
 "Sach ye hai, link ke liye hosting lagegi. Us dost ko share karo jise wish karni hai."]
CAPS=["Ek prompt se naam wala page".split(),
 "Boring forward naam wala bhejo".split(),
 "AI ko naam aur yaad bola".split(),
 "Naam yaad wish sab screen par".split(),
 "Link ke liye hosting lagegi Share karo".split()]

def sfx_track(total,bounds,path):
    sr=44100; n=int(total*sr); buf=[0.0]*n
    def pop_at(t0,freq=720,vol=0.16,dur_s=0.14):
        s0=int(t0*sr)
        for i in range(int(dur_s*sr)):
            if s0+i<n: buf[s0+i]+=vol*math.sin(2*math.pi*freq*i/sr)*math.exp(-i/(sr*0.035))
    for b in bounds[1:-1]: pop_at(b,520,0.13,0.18)
    pop_at(bounds[1]+0.9,340,0.15,0.2)
    pop_at(bounds[3]+1.0,1040,0.16,0.2)
    for k in range(3): pop_at(bounds[4]+0.4+k*0.55,900,0.13)
    t0=0.25
    while t0<total-0.2:
        pop_at(t0,58,0.09,0.22); t0+=0.5
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"
        if not (os.path.exists(p) and os.path.getsize(p)>10000): tts(ln,p,"145")
        auds.append(p)
        durs.append(max(dur(p)+[0.15,0.2,0.25,0.3,0.45][i],[2.6,2.6,4.4,3.0,4.2][i]))
    total=sum(durs)+0.2
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    sfx=f"{TMP}/sfx.wav"; sfx_track(total,bounds,sfx)
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    inputs+=["-i",sfx]
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.85[sfx];[voice][sfx]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/2026-12-26-new-year-greeting-preview.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    frames={0.8:"a",3.8:"b",8.5:"c",12.5:"d",15.5:"e"}
    for fr in range(int(total*FPS)):
        t=fr/FPS
        si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t); d=ImageDraw.Draw(img,"RGBA")
        SCENES[si](d,ts,p,t)
        z=1+0.018*ease(p)
        if z>1.001:
            cw,ch=int(W/z),int(H/z); x0,y0=(W-cw)//2,int((H-ch)*0.42)
            img=img.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS)
            d=ImageDraw.Draw(img,"RGBA")
        if ts<0.12 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(85*(1-ts/0.12))))
        karaoke(d,CAPS[si],p); chrome(d,t,total)
        for ft,tag in frames.items():
            if abs(t-ft)<0.5/FPS: img.save(f"{TMP}/frame-{tag}.jpg",quality=90)
        if abs(t-1.2)<0.5/FPS: img.save(f"{OUT}/2026-12-26-new-year-greeting-cover.jpg",quality=92)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    # contact sheet
    imgs=[Image.open(f"{TMP}/frame-{t}.jpg").resize((270,480)) for t in "abcde"]
    sheet=Image.new("RGB",(270*5,480),"white")
    for i,im in enumerate(imgs): sheet.paste(im,(i*270,0))
    sheet.save(f"{OUT}/2026-12-26-new-year-greeting-contact-sheet.jpg",quality=90)
    print(out,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
