#!/usr/bin/env python3
"""Flat se Real: same robot scene, 6 prompts later. Preview only."""
import math, os, subprocess, wave, struct, sys
sys.path.insert(0, os.path.expanduser("~/workspace/instagram/reels"))
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import build_pilot_chatbot_agent_v2 as B

W,H,FPS=B.W,B.H,B.FPS
OUT=os.path.expanduser("~/workspace/instagram/reels/flat-se-real-6-prompts.mp4")
TMP="/tmp/flat_real"; os.makedirs(TMP,exist_ok=True)
CREAM,ORG,ORGD,BLK,MUT,WHT,GRN,SAND,TAN,PAPER=B.CREAM,B.ORG,B.ORGD,B.BLK,B.MUT,B.WHT,B.GRN,B.SAND,B.TAN,B.PAPER
clamp,ease,pop,lerp,text_c,pill,card,tick=B.clamp,B.ease,B.pop,B.lerp,B.text_c,B.pill,B.card,B.tick

def base_bg(level,t):
    if level==0:
        img=Image.new("RGB",(W,H),(238,236,232)); return img
    img=B.bg(t)
    if level>=6:
        img=ImageEnhance.Color(img).enhance(1.25)
        img=ImageEnhance.Contrast(img).enhance(1.08)
    return img

def draw_scene(d,level,t,ts,cx=470,cy=960,s=0.95,mini=False):
    """Same scene, cumulative upgrades. level 0=flat .. 6=final."""
    # ground
    gy=cy+285*s
    if level>=1:
        # depth: back hills / sun / distant shapes (parallax drift)
        drift=10*math.sin(t*0.8)
        d.ellipse([cx-430*s+drift,gy-560*s,cx-80*s+drift,gy-210*s],fill=(246,214,178,255))
        d.ellipse([cx+60*s-drift,gy-620*s,cx+440*s-drift,gy-240*s],fill=(240,224,196,255))
        d.ellipse([cx+210*s,gy-690*s,cx+330*s,gy-570*s],fill=(255,170,90,255),outline=BLK,width=max(3,int(6*s)))
        for i,fx in enumerate([-360,-250,300,390]):
            fh=(120+40*(i%2))*s
            d.rounded_rectangle([cx+fx*s-26*s,gy-fh,cx+fx*s+26*s,gy],radius=int(24*s),fill=(222,205,175,255),outline=BLK,width=max(3,int(5*s)))
    # ground band
    if level>=1:
        d.rectangle([0,gy,W,gy+150*s],fill=(233,219,194,255))
        d.line([0,gy,W,gy],fill=BLK,width=max(3,int(6*s)))
    else:
        d.line([cx-380*s,gy,cx+380*s,gy],fill=(170,165,158,255),width=max(3,int(5*s)))
    # sign card (same prop every step)
    sx,sy=cx+255*s,cy-330*s
    if level>=2:
        d.rounded_rectangle([sx-118*s+8,sy-72*s+14,sx+118*s+8,sy+72*s+14],radius=int(28*s),fill=(90,65,35,90))
    fill=(255,255,255,255) if level>=1 else (245,245,245,255)
    d.rounded_rectangle([sx-118*s,sy-72*s,sx+118*s,sy+72*s],radius=int(28*s),fill=fill,outline=BLK if level>=1 else (150,145,138,255),width=max(3,int(7*s)))
    text_c(d,"MERI",sx,sy-52*s,44*s,BLK if level>=1 else MUT)
    text_c(d,"REEL",sx,sy+2*s,52*s,ORG if level>=6 else (BLK if level>=1 else MUT))
    # shadow
    if level>=2:
        squash=1-0.25*abs(math.sin(t*3.2)) if level>=3 else 1
        sw=230*s*squash
        d.ellipse([cx-sw,gy-26*s,cx+sw,gy+34*s],fill=(90,65,35,110))
    # robot motion
    if level>=3:
        ph=(t*0.9)%1.0
        jump=-95*s*math.sin(math.pi*ease(ph)) if ph<0.55 else 0
        rx=cx+34*s*math.sin(t*2.2)
        arm=0.55+0.4*math.sin(t*4.5)
        # motion arcs
        for i in range(3):
            d.arc([cx-300*s+i*36*s,cy-260*s+i*30*s,cx+300*s-i*36*s,cy+260*s-i*30*s],200,320,fill=(255,92,40,140),width=max(3,int(8*s)))
    elif level>=1:
        jump=0; rx=cx; arm=0.5
    else:
        jump=0; rx=cx; arm=0.25
    B.robot(d,rx,cy+jump,s,t if level>=3 else 1.0,armL=arm,armR=0.95 if level>=3 else arm,
            mouth="grin" if level>=4 else ("smile" if level>=1 else "flat"))
    # counter + ticks
    if level>=4 and not mini:
        n=min(6,level)  # progress shown
        # checklist ticks top-left area under title handled by caller; here counter pill
        pill(d,f"{level} / 6 upgrade",745,248,ORG if level>=6 else BLK,s=44)
        for i in range(6):
            tx=165+i*88; ty=565
            if i<level: tick(d,tx,ty,30,pop((ts-0.15*i)/0.3) if i==level-1 else 1)
            else:
                d.ellipse([tx-30,ty-30,tx+30,ty+30],outline=(180,170,155,255),width=5)
    # sound pops visual
    if level>=5:
        for i,(px,py) in enumerate([(cx-330*s,cy-300*s),(cx+360*s,cy-80*s),(cx-350*s,cy+60*s)]):
            pr=((t*1.4+i*0.33)%1.0)
            r=(24+70*pr)*s; a=int(220*(1-pr))
            d.ellipse([px-r,py-r,px+r,py+r],outline=(255,92,40,a),width=max(3,int(9*s)))
            text_c(d,"♪",px,py-42*s,64*s,ORG)
    # foreground depth + grade sparkles
    if level>=1:
        for i,fx in enumerate([40,140,880,960]):
            fh=(90+50*(i%2))*s
            d.ellipse([fx-55*s,gy+120*s-fh,fx+55*s,gy+150*s],fill=(214,190,150,200))
    if level>=6:
        for i in range(14):
            px=(i*149+int(t*40))%980; py=300+((i*211)%900)
            d.line([px-14,py,px+14,py],fill=(255,150,60,220),width=6)
            d.line([px,py-14,px,py+14],fill=(255,150,60,220),width=6)

TITLES=[None,
 ("1. DEPTH LAO","peeche + aage layers"),
 ("2. SHADOW DO","robot zameen pe lage"),
 ("3. EASING DO","motion zinda lage"),
 ("4. COUNTER LAGAO","progress dikhe, log ruke"),
 ("5. POP SOUND","aankh + kaan jude"),
 ("6. COLOR GRADE","contrast, scene chamke")]

def scene_hook(d,ts,p,t):
    text_c(d,"Same reel.",470,250,104,BLK,pop(ts/0.25))
    text_c(d,"6 prompts ka farak.",470,372,70,ORG,pop((ts-0.2)/0.25))
    # split panels: flat left, final right (right edge <=950)
    card(d,55,545,415,760,r=36); card(d,505,545,445,760,r=36,outline=ORG)
    pill(d,"PEHLE",262,585,(150,145,138),s=42)
    pill(d,"6 PROMPTS BAAD",727,585,ORG,s=42)
    # mini scenes clipped-ish by drawing small
    draw_scene(d,0,t,ts,cx=262,cy=1000,s=0.52,mini=True)
    draw_scene(d,6,t,ts,cx=727,cy=1000,s=0.52,mini=True)
    # divider arrow
    ax=487; ay=920+14*math.sin(t*6)
    d.ellipse([ax-42,ay-42,ax+42,ay+42],fill=BLK,outline=WHT,width=6)
    text_c(d,"›",ax,ay-44,72,WHT)
    text_c(d,"flat kyu lagti hai?",470,1215,58,MUT,pop((ts-0.5)/0.3))

def make_step(level):
    def fn(d,ts,p,t):
        title,sub=TITLES[level]
        # step badge + title, left-aligned within safe zone
        pill(d,f"PROMPT {level} / 6",235,255,ORG,s=44,scale=pop(ts/0.25))
        text_c(d,title,470,345,88,BLK,pop((ts-0.12)/0.25))
        text_c(d,sub,470,455,54,MUT,pop((ts-0.3)/0.25))
        # transition pop ring at start
        draw_scene(d,level,t,ts)
        if ts<0.45:
            r=80+520*ease(ts/0.45)
            d.ellipse([470-r,960-r,470+r,960+r],outline=(255,92,40,int(180*(1-ts/0.45))),width=10)
    return fn

def scene_end(d,ts,p,t):
    draw_scene(d,6,t,ts,cx=470,cy=880,s=0.82,mini=True)
    text_c(d,"Flat reel,",470,1170,96,BLK,pop(ts/0.3))
    text_c(d,"flat views.",470,1282,96,ORG,pop((ts-0.3)/0.3))
    # note: captions at 1402; brand line above captions would clash -> put brand top
    pill(d,"AI, in simple words",470,255,BLK,s=48,scale=pop((ts-0.6)/0.3))

SCENES=[scene_hook]+[make_step(i) for i in range(1,7)]+[scene_end]
LINES=[
 "Same reel! Sirf chhe prompts ka farak hai.",
 "Pehla prompt, depth lao. Peeche aur aage ki layers banao.",
 "Lekin shadow nahi, to robot hawa mein latka lagega. Ground shadow do.",
 "Ab motion ko easing do. Robot robot jaisa nahi, zinda lagega.",
 "Phir live counter aur ticks lagao. Progress dikhega, to log rukenge.",
 "Har movement par halka pop sound. Aankh aur kaan, dono judenge.",
 "Aakhir mein color grade. Contrast badhao, scene chamkega.",
 "Yaad rakho. Flat reel, flat views."]
CAPS=[l.replace("!","").replace(".","").replace(",","").split() for l in LINES]
# fix caption wording (no =, 3-word chunks handled by karaoke)
CAPS[0]="Same reel 6 prompts ka farak".split()
CAPS[7]="Flat reel flat views".split()

def sfx_track(total,bounds,path):
    sr=44100; n=int(total*sr); buf=[0.0]*n
    def pop_at(t0,freq=720,vol=0.16,dur_s=0.14):
        s0=int(t0*sr)
        for i in range(int(dur_s*sr)):
            if s0+i<n: buf[s0+i]+=vol*math.sin(2*math.pi*freq*i/sr)*math.exp(-i/(sr*0.035))
    for b in bounds[1:-1]: pop_at(b,520,0.13,0.18)
    # step5 pops synced to rings + tick pops step4
    for k in range(6): pop_at(bounds[4]+0.25+k*0.45,980,0.12)
    for k in range(8): pop_at(bounds[5]+0.2+k*0.42,880,0.15)
    pop_at(bounds[7]+0.35,660,0.15); pop_at(bounds[7]+1.1,990,0.15)
    t0=0.25
    while t0<total-0.2:
        pop_at(t0,58,0.09,0.22); t0+=0.5
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[];durs=[]
    pads=[0.1,0.3,0.3,0.3,0.3,0.3,0.3,0.4]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"
        if not os.path.exists(p): B.tts(ln,p,"140" if i in (0,7) else "132")
        auds.append(p); durs.append(B.dur(p)+pads[i])
    total=sum(durs)+0.2
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    sfx=f"{TMP}/sfx.wav"; sfx_track(total,bounds,sfx)
    inputs=[];filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    inputs+=["-i",sfx]
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.85[sfx];[voice][sfx]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
    for fr in range(int(total*FPS)):
        t=fr/FPS
        si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        level=6 if si in (0,7) else si
        img=base_bg(level,t); d=ImageDraw.Draw(img,"RGBA")
        SCENES[si](d,ts,p,t)
        if ts<0.12 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(70*(1-ts/0.12))))
        B.karaoke(d,CAPS[si],p); B.chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    print(OUT,"dur",round(B.dur(OUT),2),"scenes",[round(x,2) for x in durs],"bounds",[round(x,2) for x in bounds])
if __name__=="__main__": build()
