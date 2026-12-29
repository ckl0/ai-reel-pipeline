#!/usr/bin/env python3
import math, os, subprocess, random
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/claude56"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
BG1=(247,245,240); BG2=(238,224,198); ORG=(255,92,40); BLK=(20,20,20); MUT=(110,98,84); WHT=(255,255,255); GRN=(22,163,74); RED=(220,38,38)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
 p=clamp(p); return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
random.seed(7); PARTS=[(random.random(),random.random(),random.random()) for _ in range(90)]
def bg(t,zoom=0):
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,8):
        k=y/H; d.rectangle([0,y,W,y+8],fill=tuple(int(BG1[i]+(BG2[i]-BG1[i])*k) for i in range(3)))
    # continuous zoom rings (code-rendered simulation feel)
    cx,cy=W//2,820
    for i in range(9):
        ph=((t*0.45+i/9+zoom)%1.0); r=60+ph*950; a=int(70*(1-ph))
        d.ellipse([cx-r,cy-r*1.25,cx+r,cy+r*1.25],outline=(255,92,40,a),width=5)
    for (px,py,ps) in PARTS:
        x=(px*W + t*(20+60*ps))%W; y=(py*H - t*(30+80*ps))%H; r=3+7*ps*(0.7+0.3*math.sin(t*3+px*9))
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,92,40,70))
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
def karaoke(d,words,prog,y=1520):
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
    pill(d,"AI NEWS",W-170,54,ORG,s=38)

def s0(d,ts,p,tg):
    # payoff frame 1, already visible, zooming
    sc=1+0.06*math.sin(tg*4)
    ct(d,["FREE CLAUDE AB"],430,[104],[BLK],sc)
    ct(d,["SONNET 5.6"],620,[150],[ORG],pop(ts/0.25)*sc)
    ct(d,["hai!"],770,[92],[BLK],pop(max(0,ts-0.15)/0.25))
    # 3D-ish tilting cards
    for i,(lab,sub) in enumerate([("Opus 5.6","paid"),("Sonnet 5.6","FREE default")]):
        ap=ease((ts-0.2-i*0.3)/0.4)
        if ap<=0: continue
        x=110+i*450; y=980+22*math.sin(tg*3.5+i*2)+(1-ap)*260
        card(d,x,y,400,210,r=34)
        d.text((x+38,y+34),lab,font=F(50),fill=BLK)
        d.text((x+38,y+112),sub,font=F(44),fill=ORG if i==1 else MUT)
    pill(d,"21 Dec launch",W/2,1290,BLK,s=46,scale=pop(max(0,ts-0.7)/0.3))
def s1(d,ts,p,tg):
    ct(d,["PAR EK","TWIST HAI"],430,[104,104],[BLK,ORG],pop(ts/0.28))
    ap=ease((ts-0.25)/0.4); x=120+(1-ap)*-900; y=700
    card(d,x,y,840,280,r=40)
    d.text((x+50,y+38),"Opus 5.6",font=F(58),fill=BLK)
    d.text((x+50,y+122),"naya AI banane wali research?",font=F(42),fill=MUT)
    if ts>0.8:
        pill(d,"ROK  ✕",W/2,y+185,RED,s=56,scale=pop((ts-0.8)/0.25))
        # big X sweep
        k=ease((ts-0.8)/0.35)
        d.line([x+60,y+50,x+60+720*k,y+230],fill=RED+(180,),width=16)
    ct(d,["khud ko banane se roka"],1140,[72],[BLK],pop(max(0,ts-1.0)/0.3))
def s2(d,ts,p,tg):
    ct(d,["SIMPLE WORDS ME"],390,[82],[MUT],pop(ts/0.28))
    ct(d,["PRETRAINING","RESEARCH"],560,[104,104],[BLK,ORG],pop(ts/0.28))
    items=["pretraining data","architecture","scaling"]
    for i,it in enumerate(items):
        ap=ease((ts-0.3-i*0.32)/0.35)
        if ap<=0: continue
        y=800+i*125; x=170+(1-ap)*(900 if i%2 else -900)
        card(d,x,y,740,96,r=26); d.text((x+42,y+24),it,font=F(44),fill=BLK)
        if ts>0.65+i*0.32:
            d.ellipse([x+640,y+18,x+700,y+78],fill=RED); d.text((x+656,y+26),"✕",font=F(40),fill=WHT)
    pill(d,"request → Opus 5.5",W/2,1240,BLK,s=46,scale=pop(max(0,ts-1.25)/0.3))
def s3(d,ts,p,tg):
    ct(d,["CODING SCORE"],400,[96],[BLK],pop(ts/0.28))
    ct(d,["FrontierCode 2.0"],510,[52],[MUT],pop(ts/0.28))
    rows=[("Opus 5.6",57.6,ORG),("GPT-6.3 Astra",44.1,BLK)]
    for i,(lab,val,col) in enumerate(rows):
        y=680+i*250; ap=ease((ts-0.3-i*0.35)/0.9)
        d.text((130,y),lab,font=F(52),fill=BLK)
        d.rounded_rectangle([130,y+82,950,y+150],radius=34,fill=(232,222,202))
        fw=820*(val/65)*ap
        if fw>20: d.rounded_rectangle([130,y+82,130+fw,y+150],radius=34,fill=col)
        ct(d,[f"{val*ap:.1f}%"],y+42,[76],[col],1,xoff=300)
    pill(d,"Anthropic ke numbers",W/2,1260,BLK,s=44,scale=pop(max(0,ts-1.2)/0.3))
def s4(d,ts,p,tg):
    ct(d,["PRICE SAME"],420,[118],[BLK],pop(ts/0.28))
    ct(d,["power zyada"],545,[76],[ORG],pop(max(0,ts-0.2)/0.28))
    for i,(lab,price) in enumerate([("Opus 5.6","$4 / $20"),("Sonnet 5.6","$2 / $10")]):
        ap=ease((ts-0.35-i*0.35)/0.4)
        if ap<=0: continue
        x=110+i*450; y=720+(1-ap)*320+14*math.sin(tg*3+i)
        card(d,x,y,400,260,r=36)
        d.text((x+36,y+36),lab,font=F(46),fill=BLK)
        d.text((x+36,y+112),price,font=F(58),fill=ORG)
        d.text((x+36,y+190),"per 1M tokens",font=F(34),fill=MUT)
    pill(d,"free = near-frontier model",W/2,1130,GRN,s=48,scale=pop(max(0,ts-1.0)/0.3))
def s5(d,ts,p,tg):
    ct(d,["CLAUDE KHOLO"],430,[112],[BLK],pop(ts/0.28))
    ct(d,["CHECK KARO"],560,[112],[ORG],pop(ts/0.28))
    ap=ease((ts-0.35)/0.4); y=740+(1-ap)*460
    card(d,190,y,700,300,r=46)
    d.text((250,y+42),"Model",font=F(44),fill=MUT)
    d.text((250,y+112),"Sonnet 5.6",font=F(72),fill=BLK)
    pill(d,"FREE ✓",W/2,y+205,GRN,s=50,scale=pop(max(0,ts-0.9)/0.3))
    pill(d,"save karo · dost ko bhejo",W/2,1160+9*math.sin(tg*5),BLK,s=46,scale=pop(max(0,ts-1.15)/0.3))
    ct(d,["follow — roz AI, simple words"],1330,[54],[MUT],pop(max(0,ts-1.35)/0.3))

SCENES=[s0,s1,s2,s3,s4,s5]
LINES=[
 "Free Claude ab Sonnet 5.6 hai!",
 "Par Opus ko khud ko banane se roka hai.",
 "Naya AI banane wali research pe rok.",
 "Coding 57.6, Astra 44.1.",
 "Price same, free me near-frontier model!",
 "Claude kholo, check karo. Save, follow!"]
CAPS=["Free Claude ab Sonnet 5.6".split(),"Opus ko khud ko banane se roka".split(),
 "Pretraining research pe rok".split(),"57.6% vs 44.1% coding".split(),
 "Price same, power zyada".split(),"Save karo · follow karo".split()]
def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","165",
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    name="2026-12-22-claude-56-free-sonnet"; auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p); auds.append(p); durs.append(dur(p)+0.22)
    total=sum(durs)+0.2; inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(sum(durs[:i])*1000)}|{int(sum(durs[:i])*1000)},apad[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.09,tremolo=f=2.4:d=0.9[beat];[voice][beat]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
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
        if ts<0.10 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(80*(1-ts/0.10))))
        karaoke(d,CAPS[si],p); chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    subprocess.run(["ffmpeg","-y","-v","error","-ss","0.6","-i",out,"-frames:v","1","-q:v","3",f"{OUT}/{name}-cover.jpg"],check=True)
    for ss in [0.3,2.8,5.2,7.6,10.0,12.2]:
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-i",out,"-frames:v","1","-q:v","4",f"{TMP}/frame-{ss}.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
