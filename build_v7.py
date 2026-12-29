#!/usr/bin/env python3
"""v7 dynamic job-hunt reel: 112 jobs, motion-first (rahulaiwallah style), brand cream/black/orange."""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/v7"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,240,226); BG2=(238,224,198); ORG=(255,107,0); BLK=(24,20,16); MUT=(110,98,84); WHT=(255,255,255); GRN=(22,163,74)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p)
 return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
def bg(t):
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,8):
        k=y/H; d.rectangle([0,y,W,y+8],fill=tuple(int(BG1[i]+(BG2[i]-BG1[i])*k) for i in range(3)))
    for i,(cx,cy,r,col) in enumerate([(180,320,360,(255,170,90)),(920,1350,400,(255,140,60)),(880,260,250,(230,200,150))]):
        x=cx+130*math.sin(t*1.1+i*2.1); y=cy+100*math.cos(t*0.9+i*1.7)
        for rr in range(r,0,-36): d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(15,))
    off=int(t*90)%72
    for gx in range(-72,W+72,72):
        for gy in range(-72,H+72,72): d.ellipse([gx+off,gy+off,gx+off+4,gy+off+4],fill=(60,45,25,32))
    # diagonal moving stripes top-right
    for i in range(5):
        x=760+i*70+int(t*60)%70; d.line([x,0,x-180,300],fill=(255,107,0,45),width=18)
    return img
def ct(d,lines,y,sizes,colors,scale=1.0,xoff=0):
    total=sum(s*1.12 for s in sizes); cy=y-total/2
    for line,s,col in zip(lines,sizes,colors):
        f=F(max(10,s*scale)); tw=d.textlength(line,font=f)
        if tw>1010: f=F(s*scale*1010/tw); tw=d.textlength(line,font=f)
        d.text(((W-tw)/2+4+xoff,cy+5),line,font=f,fill=(255,255,255,130))
        d.text(((W-tw)/2+xoff,cy),line,font=f,fill=col); cy+=s*1.12*scale
def pill(d,text,cx,y,fill,fg=WHT,s=50,scale=1.0):
    f=F(s*scale); tw=d.textlength(text,font=f); w=tw+60*scale; h=(s+36)*scale
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+h],radius=h/2,fill=fill)
    d.text((cx-tw/2,y+15*scale),text,font=f,fill=fg); return w
def card(d,x,y,w,h,fill=(255,255,255,242),r=36):
    d.rounded_rectangle([x+8,y+14,x+w+8,y+h+14],radius=r,fill=(90,65,35,75))
    d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill)
def tick(d,cx,cy,r,scale=1.0,col=ORG):
    r*=scale; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
    d.line([cx-r*.45,cy, cx-r*.1,cy+r*.4],fill=WHT,width=max(4,int(r*.28)))
    d.line([cx-r*.1,cy+r*.4,cx+r*.55,cy-r*.45],fill=WHT,width=max(4,int(r*.28)))
def karaoke(d,words,prog,y=1460):
    idx=min(len(words)-1,int(prog*len(words))); per=4; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(60); widths=[d.textlength(w,font=f) for w in chunk]; total=sum(widths)+32*(len(chunk)-1); x=(W-total)/2
    for i,w in enumerate(chunk):
        if start+i==idx:
            d.rounded_rectangle([x-16,y-12,x+widths[i]+16,y+84],radius=20,fill=ORG); d.text((x,y),w,font=f,fill=WHT)
        else: d.text((x,y),w,font=f,fill=BLK)
        x+=widths[i]+32
def chrome(d,t,dur):
    d.rectangle([0,0,W,14],fill=(24,20,16,50)); d.rectangle([0,0,W*min(1,t/dur),14],fill=ORG)
    pill(d,"@ck.builds.ai",205,54,BLK,s=40)
    # live dot pulse
    r=13+5*math.sin(t*6); d.ellipse([W-150-r,72-r,W-150+r,72+r],fill=ORG)
    d.text((W-128,52),"LIVE",font=F(38),fill=BLK)

def s0(d,ts,p,tg): # counter hook
    n=int(112*ease(ts/1.5)) if ts<1.5 else 112
    shake=6*math.sin(ts*40)*max(0,1-ts/0.4)
    ct(d,["RUKO! AI NE"],430,[116],[BLK],pop(ts/0.3),shake)
    ct(d,[str(n)],760,[380],[ORG],pop(ts/0.35))
    ct(d,["JOBS PE APPLY KIYA"],1040,[92],[BLK],pop(max(0,ts-0.25)/0.3))
    pill(d,"sirf 5 din me",W/2,1160+10*math.sin(tg*5),BLK,s=54,scale=pop(max(0,ts-0.6)/0.3))
    # flying mini cards
    for i,lab in enumerate(["Resume ✓","Applied ✓","Tailored ✓"]):
        ap=ease((ts-0.3-i*0.35)/0.5)
        if ap<=0: continue
        x=-420+ap*(180+i*260); y=250+i*0+ (i%2)*1050 + 14*math.sin(tg*4+i)
        if i==1: x=W+40-ap*430; y=1240
        card(d,x,y,330,84,r=24); d.text((x+28,y+20),lab,font=F(40),fill=BLK)
def s1(d,ts,p,tg): # company cards slide alt
    ct(d,["HAR JOB KE LIYE"],360,[88],[BLK],pop(ts/0.3))
    ct(d,["ALAG RESUME"],475,[112],[ORG],pop(ts/0.3))
    cos=["Honeywell","ZEISS","AT&T","Matillion","TD SYNNEX","Gallup"]
    for i,c in enumerate(cos):
        ap=ease((ts-0.15-i*0.28)/0.38)
        if ap<=0: continue
        y=620+i*118+8*math.sin(tg*3+i*1.3)
        x=140+(1-ap)*(-900 if i%2==0 else 900)
        card(d,x,y,800,96); d.text((x+46,y+24),c,font=F(50),fill=BLK)
        d.text((x+46,y+24),c,font=F(50),fill=BLK)
        tp=pop((ts-0.45-i*0.28)/0.25)
        if ts>0.45+i*0.28: tick(d,x+720,y+48,34,tp)
    # counter chip
    done=sum(1 for i in range(6) if ts>0.45+i*0.28)
    pill(d,f"{done}/6 applied ✓",W/2,1350,ORG,s=44)
def s2(d,ts,p,tg): # chat confirm mockup
    ct(d,["MERA KAAM?"],380,[112],[BLK],pop(ts/0.3))
    # phone card slides up
    ap=ease(ts/0.45); y=560+(1-ap)*700
    card(d,190,y,700,640,r=52)
    d.rounded_rectangle([190,y,890,y+92],radius=52,fill=BLK); d.rectangle([190,y+50,890,y+92],fill=BLK)
    d.text((245,y+24),"AI Agent",font=F(44),fill=WHT); d.ellipse([790,y+30,824,y+64],fill=GRN)
    # bubble typing
    bp=ease((ts-0.4)/0.4)
    if bp>0:
        card(d,245,y+140,590*bp,120,fill=(243,235,220,255),r=30)
        if bp>0.6: d.text((275,y+178),"112 jobs ready. Apply karu?",font=F(36),fill=BLK)
    # confirm button pulse + tap ring
    if ts>1.0:
        sc=1+0.07*math.sin(tg*8)
        pill(d,"CONFIRM ✓",W/2,y+330,ORG,s=62,scale=sc*pop((ts-1.0)/0.3))
        if ts>1.55:
            rr=(ts-1.55)*260; d.ellipse([W/2-rr,y+385-rr*0.45,W/2+rr,y+385+rr*0.45],outline=ORG+(200,),width=8)
    if ts>1.7: ct(d,["bas itna hi"],1330,[78],[MUT],pop((ts-1.7)/0.3))
def s3(d,ts,p,tg): # recruiter notification
    ct(d,["AUR AAJ..."],400,[104],[BLK],pop(ts/0.3))
    ap=ease((ts-0.35)/0.45); y=560+(1-ap)*-650  # drops from top
    card(d,120,y,840,300,r=44)
    d.ellipse([175,y+48,285,y+158],fill=ORG); d.text((208,y+72),"✉",font=F(66),fill=WHT)
    d.text((320,y+52),"Recruiter Reply",font=F(56),fill=BLK)
    d.text((320,y+128),"Sr. Application Support Engg.",font=F(38),fill=MUT)
    d.text((320,y+182),"\"Your profile looks like a fit...\"",font=F(40),fill=BLK)
    # badge pop
    if ts>0.9: 
        d.ellipse([880,y-38,972,y+54],fill=(220,38,38)); d.text((908,y-24),"1",font=F(56),fill=WHT)
    ct(d,["PEHLA REPLY!"],1040,[124],[ORG],pop(max(0,ts-0.8)/0.32))
    pill(d,"zero se movement",W/2,1180,BLK,s=50,scale=pop(max(0,ts-1.15)/0.3))
def s4(d,ts,p,tg): # gallup assessment progress
    ct(d,["GALLUP KA"],390,[104],[BLK],pop(ts/0.3))
    ct(d,["ASSESSMENT BHI"],510,[104],[ORG],pop(ts/0.3))
    ap=ease((ts-0.3)/0.4); x=140+(1-ap)*950; y=700
    card(d,x,y,800,330,r=44)
    d.text((x+55,y+45),"Talent Assessment",font=F(54),fill=BLK)
    # progress bar fills
    d.rounded_rectangle([x+55,y+150,x+745,y+205],radius=27,fill=(232,222,202))
    fw=690*ease((ts-0.7)/1.1)
    if fw>10: d.rounded_rectangle([x+55,y+150,x+55+fw,y+205],radius=27,fill=GRN)
    pct=int(100*ease((ts-0.7)/1.1))
    d.text((x+55,y+235),f"{pct}% complete",font=F(46),fill=MUT)
    if ts>1.85: tick(d,x+680,y+255,44,pop((ts-1.85)/0.3),GRN)
    if ts>2.0: ct(d,["ab interview ka wait"],1180,[76],[BLK],pop((ts-2.0)/0.3))
def s5(d,ts,p,tg): # CTA typing
    ct(d,["RESUME TAILOR"],420,[112],[BLK],pop(ts/0.3))
    ct(d,["CHAHIYE?"],545,[112],[ORG],pop(ts/0.3))
    # comment box typing RESUME
    ap=ease((ts-0.35)/0.4); y=720+(1-ap)*500
    card(d,140,y,800,150,r=75)
    txt="RESUME"; n=int(len(txt)*clamp((ts-0.8)/0.9))
    d.text((230,y+42),txt[:n],font=F(64),fill=BLK)
    if int(tg*2.5)%2==0: 
        lx=230+d.textlength(txt[:n],font=F(64))+12; d.rectangle([lx,y+42,lx+9,y+112],fill=ORG)
    pill(d,"POST ↑",820,y+38,ORG,s=42)
    ct(d,["comment karo"],1010,[72],[MUT],pop(max(0,ts-1.2)/0.3))
    pill(d,"follow — roz real AI kaam",W/2,1140+9*math.sin(tg*5),BLK,s=48,scale=pop(max(0,ts-1.5)/0.3))

SCENES=[s0,s1,s2,s3,s4,s5]
LINES=[
 "Ruko! AI ne ek sau baarah jobs pe apply kiya, sirf paanch din me!",
 "Honeywell, ZEISS, AT&T — har job ke liye alag tailored resume banaya.",
 "Mera kaam? Sirf confirm bolna. Bas itna hi.",
 "Aur aaj pehla recruiter reply bhi aa gaya!",
 "Gallup ka assessment bhi de diya. Ab interview ka wait hai.",
 "Resume tailor chahiye? Comment RESUME. Follow karo!"]
CAPS=["Ruko! AI ne 112 jobs — 5 din me!".split(),"Har job ke liye alag resume".split(),
 "Mera kaam? Sirf CONFIRM".split(),"Pehla recruiter reply aa gaya!".split(),
 "Gallup assessment bhi done".split(),"Comment RESUME + follow karo".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","142",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    name="03-job-hunt-v7-dynamic"; auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p); auds.append(p); durs.append(dur(p)+0.30)
    total=sum(durs)+0.25; inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(sum(durs[:i])*1000)}|{int(sum(durs[:i])*1000)},apad[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.10,tremolo=f=2.2:d=0.9[beat];[voice][beat]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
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
        # scene transition wipe flash first 0.12s
        SCENES[si](d,ts,p,t)
        if ts<0.12 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(90*(1-ts/0.12))))
        karaoke(d,CAPS[si],p); chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    subprocess.run(["ffmpeg","-y","-v","error","-ss","1.7","-i",out,"-frames:v","1","-q:v","3",f"{OUT}/{name}-cover.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
