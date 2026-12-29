#!/usr/bin/env python3
"""v3 catchy faceless reels: big hook, proof visuals, karaoke captions."""
import asyncio, math, os, subprocess, sys
import edge_tts
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels")
TMP="/tmp/v3"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,s)
BG1=(16,10,44); BG2=(52,10,74); YEL=(255,209,26); GRN=(74,255,140); WHT=(255,255,255); MUT=(190,180,230)

def bg(t):
    img=Image.new("RGB",(W,H))
    d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,8):
        k=y/H; c=tuple(int(BG1[i]+(BG2[i]-BG1[i])*k) for i in range(3))
        d.rectangle([0,y,W,y+8],fill=c)
    # moving glow orbs + grid dots
    for i,(cx,cy,r,col) in enumerate([(200,350,340,(120,60,255)),(900,1300,380,(255,60,160)),(850,250,240,(40,180,255))]):
        x=cx+90*math.sin(t*0.7+i*2.1); y=cy+70*math.cos(t*0.55+i*1.7)
        for rr in range(r,0,-40):
            d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(14,))
    off=int(t*36)%72
    for gx in range(-72,W+72,72):
        for gy in range(-72,H+72,72):
            d.ellipse([gx+off,gy+off,gx+off+4,gy+off+4],fill=(255,255,255,26))
    return img

def center_text(d,lines,y,sizes,colors,scale=1.0,spacing=1.12):
    total=sum(s*spacing for s in sizes)
    cy=y-total/2
    for line,s,col in zip(lines,sizes,colors):
        f=F(max(10,int(s*scale))); tw=d.textlength(line,font=f)
        if tw>1000:
            f=F(max(10,int(s*scale*1000/tw))); tw=d.textlength(line,font=f)
        d.text(((W-tw)/2+4,cy+5),line,font=f,fill=(0,0,0,160))
        d.text(((W-tw)/2,cy),line,font=f,fill=col)
        cy+=s*spacing*scale

def pill(d,text,x,y,fill,fg=(10,10,20),s=44):
    f=F(s); tw=d.textlength(text,font=f)
    d.rounded_rectangle([x,y,x+tw+56,y+s+34],radius=(s+34)//2,fill=fill)
    d.text((x+28,y+14),text,font=f,fill=fg)
    return tw+56

def card(d,x,y,w,h,fill=(255,255,255,235),r=36):
    d.rounded_rectangle([x+8,y+12,x+w+8,y+h+12],radius=r,fill=(0,0,0,110))
    d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill)

def karaoke(d,words,prog,y=1430):
    # words list, prog 0..1 across scene; show in lines of ~4, highlight current
    idx=min(len(words)-1,int(prog*len(words)))
    per=4; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(62); widths=[d.textlength(w,font=f) for w in chunk]
    total=sum(widths)+34*(len(chunk)-1); x=(W-total)/2
    for i,w in enumerate(chunk):
        gi=start+i
        if gi==idx:
            d.rounded_rectangle([x-16,y-12,x+widths[i]+16,y+86],radius=20,fill=YEL)
            d.text((x,y),w,font=f,fill=(15,10,30))
        else:
            d.text((x+3,y+3),w,font=f,fill=(0,0,0,170)); d.text((x,y),w,font=f,fill=WHT)
        x+=widths[i]+34

def chrome(d,t,dur):
    d.rectangle([0,0,W,14],fill=(255,255,255,60))
    d.rectangle([0,0,W*min(1,t/dur),14],fill=YEL)
    pill(d,"@ck.builds.ai",56,56,(255,255,255,40),WHT,40)

def pop(p):  # ease-out-back
    p=min(1,max(0.02,p)); return max(0.05,1+2.2*(p-1)**3+1.2*(p-1)**2) if p<1 else 1.0

# ---------- scenes: draw(d, t_scene, p_scene, t_global) ----------
def job_scenes():
    def s0(d,ts,p,tg):
        sc=pop(ts/0.35)
        center_text(d,["RUKO! AI NE"],560,[118],[WHT],sc)
        center_text(d,["28 JOBS"],830,[300],[YEL],sc)
        center_text(d,["PE APPLY KIYA"],1080,[104],[WHT],sc)
        pill(d,"sirf 3 din me",(W-430)//2,1200,GRN,s=52)
    def s1(d,ts,p,tg):
        center_text(d,["HAR JOB KE LIYE"],430,[92],[WHT],pop(ts/0.3))
        center_text(d,["ALAG RESUME"],545,[118],[YEL],pop(ts/0.3))
        companies=["Vanguard","BNY","Microsoft","HCLTech","Northern Trust"]
        for i,c in enumerate(companies):
            ap=min(1,max(0,(ts-0.25*i)/0.3))
            if ap<=0: continue
            y=720+i*118-int((1-ap)*60)
            card(d,140,y,800,96)
            d.text((190,y+24),c,font=F(50),fill=(20,16,50))
            if ap>0.7:
                d.ellipse([820,y+18,880,y+78],fill=(30,190,90))
                d.line([834,y+48,846,y+62],fill=WHT,width=8); d.line([846,y+62,868,y+34],fill=WHT,width=8)
    def s2(d,ts,p,tg):
        center_text(d,["MERA KAAM?"],520,[110],[WHT],pop(ts/0.3))
        card(d,190,700,700,210,fill=(37,211,102,255))
        center_text(d,["CONFIRM ✓"],805,[110],[(255,255,255)],pop(ts/0.4))
        center_text(d,["bas itna hi"],1030,[76],[MUT])
    def s3(d,ts,p,tg):
        center_text(d,["RESUME TAILOR"],500,[118],[WHT],pop(ts/0.3))
        center_text(d,["CHAHIYE?"],650,[118],[YEL],pop(ts/0.3))
        pill(d,'comment "RESUME"',(W-640)//2,830,GRN,s=58)
        center_text(d,["follow karo — roz","AI kaam dikhaunga"],1080,[68,68],[WHT,MUT])
    return [s0,s1,s2,s3]

def prompt_scenes():
    def s0(d,ts,p,tg):
        center_text(d,["CHATGPT KO YE"],470,[104],[WHT],pop(ts/0.3))
        card(d,120,620,840,190)
        center_text(d,['"simple words','me samjhao"'],715,[72,72],[(90,80,120)]*2)
        if ts>0.7:
            k=min(1,(ts-0.7)/0.25)
            d.line([150,650,150+780*k,780],fill=(255,60,60),width=26)
            d.line([150,780,150+780*k,650],fill=(255,60,60),width=26)
        center_text(d,["BOLNA BAND KARO!"],950,[104],[YEL],pop(max(0,ts-0.5)/0.3) if ts>0.5 else 0.01)
    def s1(d,ts,p,tg):
        center_text(d,["YE PROMPT","USE KARO:"],470,[110,110],[WHT,YEL],pop(ts/0.3))
        card(d,110,720,860,300,fill=(24,24,60,255))
        txt="Explain like I'm smart but busy"
        n=int(len(txt)*min(1,ts/1.4))
        # wrap
        words=txt[:n].split(); lines=[]; cur=""
        for w in words:
            if len(cur+" "+w)>20: lines.append(cur); cur=w
            else: cur=(cur+" "+w).strip()
        if cur: lines.append(cur)
        yy=790
        for ln in lines: d.text((170,yy),ln,font=F(64),fill=WHT); yy+=86
        if int(ts*2)%2==0 and lines:
            lx=170+d.textlength(lines[-1],font=F(64))+14
            d.rectangle([lx,yy-86,lx+10,yy-14],fill=YEL)
    def s2(d,ts,p,tg):
        items=[("3 BULLETS",YEL),("1 REAL EXAMPLE",GRN),("HINGLISH ME",(90,200,255))]
        for i,(txt,col) in enumerate(items):
            ap=min(1,max(0,(ts-0.35*i)/0.3))
            if ap<=0: continue
            y=520+i*230
            card(d,130,y,820,170)
            d.ellipse([180,y+45,260,y+125],fill=col)
            d.text((205,y+58),str(i+1),font=F(56),fill=(15,10,30))
            d.text((300,y+52),txt,font=F(66),fill=(20,16,50))
    def s3(d,ts,p,tg):
        center_text(d,["SAVE KAR LO"],560,[150],[YEL],pop(ts/0.3))
        center_text(d,["warna bhool jaoge"],760,[80],[WHT])
        pill(d,'comment "PROMPT"',(W-660)//2,920,GRN,s=58)
        center_text(d,["follow — roz 1 prompt"],1130,[66],[MUT])
    return [s0,s1,s2,s3]

REELS={
 "03-job-hunt-v3":(job_scenes,[
   "Ruko! AI ne mere liye athaais jobs pe apply kar diya, sirf teen din me!",
   "Har job ke liye alag tailored resume banaya.",
   "Mera kaam? Sirf confirm bolna. Bas itna hi.",
   "Resume tailor karwana hai? Comment karo RESUME. Follow karo, roz AI kaam dikhaunga."]),
 "04-prompt-v3":(prompt_scenes,[
   "ChatGPT ko simple words me samjhao, bolna band karo!",
   "Ye prompt use karo: explain like I am smart but busy.",
   "Teen bullets, ek real example, Hinglish me.",
   "Save kar lo, warna bhool jaoge. Comment PROMPT, aur follow karo."]),
}
CAPTION_WORDS={
 "03-job-hunt-v3":[ "Ruko! AI ne 28 jobs pe apply kiya — 3 din me!".split(),
   "Har job ke liye alag resume".split(),"Mera kaam? Sirf CONFIRM".split(),
   "Comment RESUME + follow karo".split()],
 "04-prompt-v3":["'Simple words me samjhao' band karo!".split(),
   "Ye prompt use karo".split(),"3 bullets, 1 example, Hinglish".split(),
   "Save kar lo! Comment PROMPT".split()],
}

def tts(text,path):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed","128",
        "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,
        "--text",text],check=True,capture_output=True)

def dur(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))

def build(name):
    scenes_fn,lines=REELS[name]; scenes=scenes_fn()
    auds=[]; durs=[]
    for i,ln in enumerate(lines):
        p=f"{TMP}/{name}-{i}.mp3"; tts(ln,p)
        auds.append(p); durs.append(dur(p)+0.28)
    total=sum(durs)+0.25
    # audio: concat with pads + soft beat
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=["-i",p]; filt.append(f"[{i}:a]adelay={int(sum(durs[:i])*1000)}|{int(sum(durs[:i])*1000)},apad[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    filt.append(f"{mix}amix=inputs={len(auds)}:normalize=0[voice]")
    beat=f"sine=frequency=55:sample_rate=44100"
    fc=";".join(filt)+f";[{len(auds)}:a]volume=0.10,tremolo=f=2.2:d=0.9[beat];[voice][beat]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/{name}.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-f","lavfi","-i",beat,
        "-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    # video frames -> pipe
    out=f"{OUT}/{name}.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
        "-c:v","libx264","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",
        "-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    nframes=int(total*FPS)
    for fr in range(nframes):
        t=fr/FPS
        si=max(i for i in range(len(scenes)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(scenes)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t); d=ImageDraw.Draw(img,"RGBA")
        # scene slide-in
        scenes[si](d,ts,p,t)
        karaoke(d,CAPTION_WORDS[name][si],p)
        chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    # cover from t=0.6
    subprocess.run(["ffmpeg","-y","-v","error","-ss","0.6","-i",out,"-frames:v","1",
        "-q:v","3",f"{OUT}/{name}-cover.jpg"],check=True)
    print(name,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])

if __name__=="__main__":
    for n in (sys.argv[1:] or list(REELS)): build(n)
