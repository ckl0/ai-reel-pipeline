#!/usr/bin/env python3
"""Reel 2 (25 Dec batch): kamzor resume bullet -> strong. Animated explainer,
robot mascot narrator, khaali-dabba metaphor, dummy data, screen proof by ~3s.
Preview draft only — publish after Chaitanya approval. 1080x1920 30fps."""
import math, os, subprocess, sys, wave, struct
sys.path.insert(0, os.path.expanduser("~/workspace/instagram/reels"))
from build_pilot_chatbot_agent_v2 import (W,H,FPS,CREAM,PAPER,ORG,ORGD,BLK,MUT,WHT,GRN,SAND,TAN,
    F,clamp,ease,pop,lerp,bg,text_c,pill,card,tick,bubble,robot,ground,karaoke,chrome,tts,dur)
from PIL import Image, ImageDraw
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/resume_bullet_v2"; os.makedirs(TMP,exist_ok=True)

def s0(d,ts,p,tg): # hook: result+number frame 1, robot + khaali dabba bhar raha hai
    ground(d,1345)
    text_c(d,"1 KAMZOR LINE",W/2,262,104,BLK,pop(ts/0.22))
    text_c(d,"STRONG BAN GAYI",W/2,392,104,ORG,pop((ts-0.18)/0.22))
    # counters pop in frame-1 area
    n1=int(25*ease((ts-0.3)/0.9)); n2=int(95*ease((ts-0.45)/0.9))
    pill(d,f"{n1}+ tickets",300,545,BLK,s=56,scale=pop((ts-0.3)/0.3))
    pill(d,f"{n2}% SLA",770,545,ORG,s=56,scale=pop((ts-0.45)/0.3))
    rx=lerp(-260,360,ease(ts/0.5))
    robot(d,rx,1035,0.95,tg,armL=0.2,armR=0.9,mouth="grin",look=18,carry=True)
    bp=pop((ts-0.7)/0.3)
    if bp>0.05:
        bubble(d,540,760,420*bp,160*bp,"number lagao,\nline chamkegi!",46,tail=(rx+160,950))

def s1(d,ts,p,tg): # kamzor line, resume card screen, cross
    text_c(d,"YE LINE DEKHO",W/2,262,92,BLK,pop(ts/0.3))
    ap=ease(ts/0.45); cx=lerp(-760,90,ap)
    card(d,cx,430,760,430,r=36)
    d.rectangle([cx,430,cx+760,530],fill=BLK)
    text_c(d,"RESUME  •  DUMMY DATA",cx+380,458,46,WHT)
    for i,wline in enumerate([620,520,600]):
        d.rounded_rectangle([cx+60,575+i*78,cx+60+wline,575+i*78+34],radius=17,fill=(225,218,205,255))
    # weak line highlighted
    hy=575+3*78
    if ts>0.7:
        d.rounded_rectangle([cx+45,hy-14,cx+715,hy+58],radius=20,outline=ORG,width=7)
    text_c(d,"“tickets handle kiye”",cx+380,hy+2,52,BLK,pop((ts-0.7)/0.3))
    if ts>1.25: # orange cross over it
        xp=ease((ts-1.25)/0.3)
        d.line([cx+70,hy+62,cx+70+620*xp,hy-22],fill=ORG,width=18)
    robot(d,820,1085,0.62,tg,armL=0.95,armR=0.95,mouth="flat",look=-16)
    if ts>1.5:
        bubble(d,120,1010,520,150,"recruiter ko\nkya samjha?",48,tail=(740,1050))
    pill(d,"kuch bhi nahi",330,1235,ORG,s=52,scale=pop((ts-1.9)/0.3))

def s2(d,ts,p,tg): # screen proof: AI chat me line + asal number
    text_c(d,"AI KO DIYA",W/2,262,100,BLK,pop(ts/0.3))
    text_c(d,"LINE + ASAL NUMBER",W/2,385,72,ORG,pop((ts-0.25)/0.3))
    ap=ease(ts/0.45); cx=lerp(W+80,150,ap)
    card(d,cx,520,640,620,r=40)
    d.rectangle([cx,520,cx+640,620],fill=BLK)
    text_c(d,"AI CHAT  •  DUMMY",cx+320,548,46,WHT)
    # user bubble typing
    d.rounded_rectangle([cx+70,665,cx+590,800],radius=28,fill=(255,232,222,255),outline=ORG,width=5)
    txt="Is line ko strong banao"
    shown=txt[:max(0,int(len(txt)*clamp((ts-0.6)/1.0)))]
    text_c(d,shown,cx+330,714,40,BLK)
    if ts>1.7:
        d.rounded_rectangle([cx+70,830,cx+590,945],radius=28,fill=(255,232,222,255),outline=ORG,width=5)
        text_c(d,"25+ tickets, 95% SLA",cx+330,870,40,ORGD,pop((ts-1.7)/0.3))
    if ts>2.2: # typing dots / reply coming
        for i in range(3):
            r=16+7*math.sin(tg*8+i*1.2)
            d.ellipse([cx+250+i*52-r,1045-r,cx+250+i*52+r,1045+r],fill=MUT)
        text_c(d,"jawab aa raha hai...",cx+455,1024,40,MUT)
    robot(d,235,1095,0.66,tg,armL=0.15,armR=0.85+0.15*math.sin(tg*6),mouth="smile",look=20)

def s3(d,ts,p,tg): # strong line word-by-word, counters live
    text_c(d,"AB DEKHO",W/2,262,110,ORG,pop(ts/0.3))
    ap=ease(ts/0.4); cx=lerp(-800,90,ap)
    card(d,cx,430,900,400,r=36,outline=GRN)
    d.rectangle([cx,430,cx+900,530],fill=GRN)
    text_c(d,"STRONG LINE  ✓",cx+450,458,50,WHT)
    words=["Roz","25+","tickets","resolve"]
    x=cx+70
    for i,w in enumerate(words):
        wp=pop((ts-0.5-i*0.32)/0.28)
        if wp<=0.05: continue
        col=ORG if w=="25+" else BLK
        f=F(58*wp); d.text((x,600),w,font=f,fill=col); x+=d.textlength(w,font=F(58))+22
    words2=["kiye,","95%","SLA","ke","andar"]
    x=cx+70
    for i,w in enumerate(words2):
        wp=pop((ts-2.1-i*0.32)/0.28)
        if wp<=0.05: continue
        col=ORG if w in ("95%","25+") else BLK
        f=F(58*wp); d.text((x,705),w,font=f,fill=col); x+=d.textlength(w,font=F(58))+22
    tick(d,cx+845,585,42,pop((ts-3.2)/0.3))
    ground(d,1345)
    robot(d,330,1105,0.72,tg,armL=0.9,armR=0.9+0.1*math.sin(tg*8),mouth="grin")
    n1=int(25*ease((ts-0.8)/1.2)); n2=int(95*ease((ts-2.2)/1.2))
    pill(d,f"{n1}+",640,960,BLK,s=64,scale=pop((ts-0.8)/0.3))
    pill(d,f"{n2}%",855,960,ORG,s=64,scale=pop((ts-2.2)/0.3))
    if ts>3.4:
        for i in range(18):
            cx2=(i*197)%W; cy2=180+((ts-3.4)*300+i*83)%900
            d.rectangle([cx2,cy2,cx2+15,cy2+9],fill=(ORG if i%3 else BLK)+(210,))

def s4(d,ts,p,tg): # formula 4 blocks, robot ek-ek rakhta hai
    text_c(d,"FORMULA SIMPLE HAI",W/2,262,84,BLK,pop(ts/0.3))
    ground(d,1345)
    blocks=[("ACTION","resolve"),("KAAM","tickets"),("NUMBER","25+ / 95%"),("RESULT","SLA andar")]
    for i,(name,sub) in enumerate(blocks):
        bp=pop((ts-0.4-i*0.55)/0.38)
        if bp<=0.05: continue
        bx=140+i*215; drop=(1-ease((ts-0.4-i*0.55)/0.38))*-260
        by=680+drop; s=bp
        d.rounded_rectangle([bx-98*s,by-105*s,bx+98*s,by+105*s],radius=int(26*s),
            fill=TAN if i%2==0 else (255,255,255,255),outline=BLK,width=8)
        d.rectangle([bx-98*s,by-105*s,bx+98*s,by-38*s],fill=ORG if i==2 else BLK)
        text_c(d,name,bx,by-92*s,40,WHT,s)
        text_c(d,sub,bx,by+10*s,30,BLK,s)
        pass
    # robot travels under blocks
    seg=clamp((ts-0.4)/2.2); rx=lerp(180,820,ease(seg))
    robot(d,rx,1095,0.68,tg,carry=seg<0.95,mouth="grin" if seg>0.9 else "smile",look=16)
    pill(d,"action + kaam + number + result",W/2,1300,BLK,s=44,scale=pop((ts-2.6)/0.3))

def s5(d,ts,p,tg): # end card: asal number warning + Save CTA
    ground(d,1345)
    text_c(d,"NUMBER TUMHARA",W/2,270,88,BLK,pop(ts/0.3))
    text_c(d,"ASAL HOGA",W/2,380,110,ORG,pop((ts-0.25)/0.3))
    text_c(d,"dummy nahi — jo interview me",W/2,545,52,MUT,pop((ts-0.5)/0.3))
    text_c(d,"explain kar sako, wahi likho",W/2,615,52,MUT,pop((ts-0.65)/0.3))
    robot(d,350,1025,0.88,tg,armL=0.2,armR=0.95,mouth="grin",look=18)
    bp=pop((ts-0.9)/0.32)
    if bp>0.05:
        # save bookmark icon card
        card(d,600,800,330*bp,300*bp,r=34,outline=ORG)
        d.polygon([(705,860),(795,860),(795,1020),(750,965),(705,1020)],fill=ORG,outline=BLK)
        text_c(d,"SAVE",765,1035,54,BLK,bp)
    pill(d,"apni sabse kamzor line check karo",W/2,1245,BLK,s=46,scale=pop((ts-1.3)/0.35))

SCENES=[s0,s1,s2,s3,s4,s5]
LINES=[
 "Ek kamzor line, number lagte hi strong ban gayi!",
 "Ye line dekho, tickets handle kiye. Recruiter ko kya samjha? Kuch bhi nahi.",
 "AI ko wahi line di, saath me apne asal numbers diye.",
 "Ab dekho, roz pachchees plus tickets, pachaanve percent SLA ke andar.",
 "Formula simple hai. Action, kaam, number, result.",
 "Number tumhara asal hoga, dummy nahi. Save kar lo."]
CAPS=["Ek kamzor line strong ban gayi".split(),
 "Tickets handle kiye kuch samjha nahi".split(),
 "AI ko line aur asal number diya".split(),
 "Roz 25+ tickets 95% SLA andar".split(),
 "Action kaam number result".split(),
 "Number asal hoga Save kar lo".split()]

def sfx_track(total,bounds,path):
    sr=44100; n=int(total*sr); buf=[0.0]*n
    def pop_at(t0,freq=720,vol=0.16,dur_s=0.14):
        s0=int(t0*sr)
        for i in range(int(dur_s*sr)):
            if s0+i<n: buf[s0+i]+=vol*math.sin(2*math.pi*freq*i/sr)*math.exp(-i/(sr*0.035))
    for b in bounds[1:-1]: pop_at(b,520,0.13,0.18)
    for k in range(4): pop_at(bounds[4]+0.4+k*0.55,900,0.14)   # formula blocks
    pop_at(bounds[1]+1.25,340,0.15,0.2)                          # cross
    pop_at(bounds[3]+3.2,1040,0.15)                              # tick
    t0=0.25
    while t0<total-0.2:
        pop_at(t0,58,0.10,0.22); t0+=0.5
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p,"145"); auds.append(p)
        durs.append(dur(p)+[0.1,0.2,0.2,0.3,0.25,0.4][i])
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
    out=f"{OUT}/2026-12-25-resume-bullet-v2-preview.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    cover_at=1.6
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
        if abs(t-cover_at)<0.5/FPS:
            img.save(f"{OUT}/2026-12-25-resume-bullet-v2-cover.jpg",quality=92)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    print(out,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
