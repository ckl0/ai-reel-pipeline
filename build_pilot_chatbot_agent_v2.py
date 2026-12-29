#!/usr/bin/env python3
"""Pilot animated explainer: Chatbot vs AI Agent. Robot mascot, metaphor story.
1080x1920 30fps, Hinglish VO, karaoke captions, brand cream/black/orange."""
import math, os, subprocess, wave, struct
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
OUT=os.path.expanduser("~/workspace/instagram/reels"); TMP="/tmp/pilot_agent_v2"; os.makedirs(TMP,exist_ok=True)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(BOLD if b else REG,max(8,int(s)))
CREAM=(247,245,240); PAPER=(252,250,246); ORG=(255,92,40); ORGD=(214,72,26); BLK=(20,20,20)
MUT=(112,104,94); WHT=(255,255,255); GRN=(22,163,74); SAND=(238,228,210); TAN=(222,205,175)
def clamp(p): return min(1,max(0,p))
def ease(p): p=clamp(p); return 1-(1-p)**3
def pop(p):
    p=clamp(p)
    return max(0.05,1+2.4*(p-1)**3+1.4*(p-1)**2) if p<1 else 1
def lerp(a,b,p): return a+(b-a)*clamp(p)

def bg(t):
    img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img,"RGBA")
    for y in range(0,H,8):
        k=y/H; d.rectangle([0,y,W,y+8],fill=tuple(int(CREAM[i]+(SAND[i]-CREAM[i])*k) for i in range(3)))
    for i,(cx,cy,r) in enumerate([(150,420,330),(950,1250,380),(900,300,230)]):
        x=cx+90*math.sin(t*0.7+i*2.1); y=cy+70*math.cos(t*0.6+i*1.7)
        for rr in range(r,0,-40): d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=(255,150,80,13))
    off=int(t*45)%76
    for gx in range(-76,W+76,76):
        for gy in range(-76,H+76,76): d.ellipse([gx+off,gy+off,gx+off+4,gy+off+4],fill=(60,45,25,26))
    return img

def text_c(d,txt,cx,y,size,col=BLK,scale=1.0):
    f=F(size*scale); tw=d.textlength(txt,font=f)
    if tw>1000: f=F(size*scale*1000/tw); tw=d.textlength(txt,font=f)
    d.text((cx-tw/2,y),txt,font=f,fill=col); return tw
def pill(d,txt,cx,y,fill,fg=WHT,s=50,scale=1.0):
    f=F(s*scale); tw=d.textlength(txt,font=f); w=tw+64*scale; h=(s+38)*scale
    d.rounded_rectangle([cx-w/2+5,y+8,cx+w/2+5,y+h+8],radius=h/2,fill=(90,65,35,70))
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+h],radius=h/2,fill=fill)
    d.text((cx-tw/2,y+16*scale),txt,font=f,fill=fg)
def card(d,x,y,w,h,fill=(255,255,255,248),r=36,outline=None):
    d.rounded_rectangle([x+8,y+14,x+w+8,y+h+14],radius=r,fill=(90,65,35,70))
    d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill,outline=outline,width=5 if outline else 1)
def tick(d,cx,cy,r,scale=1.0,col=GRN):
    r*=scale
    if r<4: return
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
    d.line([cx-r*.45,cy,cx-r*.1,cy+r*.42],fill=WHT,width=max(4,int(r*.3)))
    d.line([cx-r*.1,cy+r*.42,cx+r*.58,cy-r*.48],fill=WHT,width=max(4,int(r*.3)))
def bubble(d,x,y,w,h,txt,size=44,fill=(255,255,255,250),tail=(0,0)):
    card(d,x,y,w,h,fill=fill,r=34)
    if tail!=(0,0):
        d.polygon([(x+w*0.35,y+h-6),(x+w*0.55,y+h-6),(tail[0],tail[1])],fill=fill)
    lines=txt.split("\n"); ly=y+(h-len(lines)*size*1.25)/2
    for ln in lines:
        text_c(d,ln,x+w/2,ly,size); ly+=size*1.25

def robot(d,cx,cy,s=1.0,t=0,armL=0.5,armR=0.5,mouth="smile",carry=False,cape=False,look=0):
    """Cream robot, orange antenna. cy = body centre. s: body half-height ~230*s.
    armL/armR: 0=down, 1=up-out."""
    bob=8*s*math.sin(t*5)
    cy=cy+bob
    bw,bh=200*s,225*s  # half width/height
    if cape:
        flap=26*s*math.sin(t*9)
        d.polygon([(cx-bw*0.7,cy-bh*0.55),(cx-bw*1.75,cy+bh*0.55+flap),(cx-bw*0.55,cy+bh*0.8)],fill=ORG)
    # feet
    step=14*s*math.sin(t*7)
    for sx,off in [(-1,step),(1,-step)]:
        fx=cx+sx*bw*0.48; fy=cy+bh+18*s+abs(off)*0.3
        d.ellipse([fx-62*s,fy-26*s,fx+62*s,fy+26*s],fill=PAPER,outline=BLK,width=max(4,int(9*s)))
    # arms (behind body edges)
    for sx,arm in [(-1,armL),(1,armR)]:
        ax=cx+sx*bw*0.92; ay=cy+bh*0.05
        ex=cx+sx*bw*(1.28+0.25*arm); ey=ay+bh*(0.62-1.15*arm)
        if carry:
            ex=cx+sx*bw*0.72; ey=cy+bh*0.42
        d.line([ax,ay,ex,ey],fill=BLK,width=max(6,int(30*s)))
        d.line([ax,ay,ex,ey],fill=PAPER,width=max(4,int(19*s)))
        d.ellipse([ex-24*s,ey-24*s,ex+24*s,ey+24*s],fill=PAPER,outline=BLK,width=max(4,int(8*s)))
    # ears
    for sx in (-1,1):
        ex=cx+sx*bw
        d.ellipse([ex-34*s,cy-bh*0.32,ex+34*s,cy+bh*0.18],fill=PAPER,outline=BLK,width=max(4,int(9*s)))
    # body
    d.rounded_rectangle([cx-bw,cy-bh,cx+bw,cy+bh],radius=int(150*s),fill=PAPER,outline=BLK,width=max(5,int(11*s)))
    # antenna
    sway=10*s*math.sin(t*4)
    ax0,ay0=cx-bw*0.34,cy-bh+6*s; ax1,ay1=cx-bw*0.52+sway,cy-bh-105*s
    d.line([ax0,ay0,ax1,ay1],fill=ORG,width=max(6,int(24*s)))
    d.line([ax0,ay0,ax1,ay1],fill=BLK,width=max(3,int(5*s)))
    pr=(46+5*math.sin(t*6))*s
    d.ellipse([ax1-pr,ay1-pr,ax1+pr,ay1+pr],fill=ORG,outline=BLK,width=max(4,int(9*s)))
    # eyes
    blink=1 if (t*0.7)%1>0.06 else 0.12
    for sx in (-1,1):
        ex=cx+sx*bw*0.42+look*s; ey=cy-bh*0.28
        d.ellipse([ex-30*s,ey-40*s*blink,ex+30*s,ey+40*s*blink],fill=BLK)
        if blink>0.5: d.ellipse([ex+6*s,ey-24*s,ex+20*s,ey-10*s],fill=WHT)
    # mouth
    my=cy+bh*0.02
    if mouth=="smile": d.arc([cx-52*s,my-34*s,cx+52*s,my+40*s],15,165,fill=BLK,width=max(4,int(10*s)))
    elif mouth=="flat": d.line([cx-40*s,my+8*s,cx+40*s,my+8*s],fill=BLK,width=max(4,int(10*s)))
    elif mouth=="o": d.ellipse([cx-24*s,my-16*s,cx+24*s,my+34*s],outline=BLK,width=max(4,int(9*s)))
    elif mouth=="grin":
        d.pieslice([cx-58*s,my-36*s,cx+58*s,my+52*s],0,180,fill=BLK)
        d.rectangle([cx-58*s,my-2*s,cx+58*s,my+14*s],fill=WHT)
    # belly pill
    d.rounded_rectangle([cx-52*s,cy+bh*0.52,cx+52*s,cy+bh*0.52+34*s],radius=int(14*s),fill=ORG,outline=BLK,width=max(3,int(6*s)))
    if carry:
        bx,by,bw2,bh2=cx-95*s,cy+bh*0.36,190*s,140*s
        d.rounded_rectangle([bx,by,bx+bw2,by+bh2],radius=int(16*s),fill=TAN,outline=BLK,width=max(4,int(9*s)))
        d.line([cx,by,cx,by+bh2],fill=BLK,width=max(3,int(7*s)))
        d.line([bx,by+bh2*0.32,bx+bw2,by+bh2*0.32],fill=ORGD,width=max(3,int(8*s)))

def ground(d,y=1400):
    d.rectangle([0,y,W,H],fill=(233,219,194,255))
    d.line([0,y,W,y],fill=BLK,width=6)
    for i in range(7):
        x=60+i*155; d.line([x,y+195,x+80,y+195],fill=(190,168,132,255),width=8)

# ---------- scenes: fn(d, ts, p, tg) ----------
def s0(d,ts,p,tg): # hook
    ground(d,1345)
    text_c(d,"CHATBOT",W/2,262,128,BLK,pop(ts/0.22))
    vs=pop((ts-0.15)/0.22)
    d.ellipse([W/2-62*vs,420-62*vs,W/2+62*vs,420+62*vs],fill=ORG,outline=BLK,width=7)
    text_c(d,"vs",W/2,420-44*vs,64,WHT,vs)
    text_c(d,"AI AGENT",W/2,512,128,ORG,pop((ts-0.28)/0.22))
    text_c(d,"ek nahi hai!",W/2,655,72,MUT,pop((ts-0.42)/0.22))
    rx=lerp(-260,W/2-190,ease(ts/0.5))
    robot(d,rx,1030,1.0,tg,armL=0.15+0.5*max(0,math.sin(tg*3)),armR=0.9,mouth="grin",look=18)
    bp=pop((ts-0.65)/0.3)
    if bp>0.05:
        bubble(d,520,770,420*bp,170*bp,"kuch karke\ndikhao?",46,tail=(rx+150,940))
    if ts>1.1:
        for i,qx in enumerate([120,900]):
            qy=980-((ts-1.1)*90+i*80)%200
            text_c(d,"?",qx,qy,76,ORG,0.8)

def s1(d,ts,p,tg): # dukandaar chatbot
    # shop awning
    ap=ease(ts/0.45)
    for i in range(8):
        x=i*135; col=ORG if i%2==0 else PAPER
        d.rectangle([x,215-(1-ap)*260,x+135,330-(1-ap)*260],fill=col,outline=BLK,width=4)
        d.pieslice([x,265-(1-ap)*260,x+135,395-(1-ap)*260],0,180,fill=col,outline=BLK,width=4)
    pill(d,"CHATBOT DUKAAN",W/2,410,BLK,s=46,scale=pop((ts-0.3)/0.3))
    # shelves with jars
    for row,sy in enumerate([560,730]):
        d.rectangle([90,sy+120,520,sy+140],fill=BLK)
        for i in range(4):
            jx=120+i*105; bob=4*math.sin(tg*3+i+row)
            d.rounded_rectangle([jx,sy+bob,jx+78,sy+120+bob],radius=18,fill=(255,255,255,235),outline=BLK,width=5)
            d.rectangle([jx+8,sy-16+bob,jx+70,sy+4+bob],fill=ORG,outline=BLK,width=4)
            text_c(d,"?",jx+39,sy+34+bob,52,MUT)
    # rate board
    bp=ease((ts-0.5)/0.45); bx=lerp(W+60,560,bp)
    card(d,bx,540,390,430,r=30)
    d.rectangle([bx,540,bx+390,640],fill=BLK)
    text_c(d,"RATE LIST",bx+195,562,52,WHT)
    rows=[("JAWAB","FREE"),("GYAAN","FREE"),("KAAM","✗")]
    for i,(a,b) in enumerate(rows):
        ry=680+i*95; rp=pop((ts-0.9-i*0.4)/0.3)
        if rp<=0.05: continue
        d.text((bx+36,ry),a,font=F(46*rp),fill=BLK)
        col=ORG if b=="✗" else GRN
        tw=d.textlength(b,font=F(50*rp)); d.text((bx+354-tw,ry-4),b,font=F(50*rp),fill=col)
    # robot behind counter
    ground(d,1345)
    robot(d,330,1040,0.92,tg,armL=0.2,armR=0.75+0.2*math.sin(tg*6),mouth="smile",look=22)
    # counter
    cp=ease((ts-0.2)/0.4); cy=lerp(H,1170,cp)
    d.rounded_rectangle([70,cy,950,cy+190],radius=26,fill=TAN,outline=BLK,width=8)
    d.rectangle([70,cy,950,cy+44],fill=ORGD)
    text_c(d,"sirf jawab milega",W/2,cy+78,56,BLK)
    # speech
    if ts>1.4:
        bubble(d,470,880,470,150,"ye raha jawab!",50,tail=(430,990))

def s2(d,ts,p,tg): # jawab mila, kaam 0/3
    text_c(d,"JAWAB MILA...",W/2,275,96,BLK,pop(ts/0.3))
    text_c(d,"KAAM?",W/2,395,128,ORG,pop((ts-0.35)/0.3))
    # checklist card slides in (shrunk so robot hand never touches text)
    ap=ease((ts-0.4)/0.45); cx=lerp(-700,55,ap)
    card(d,cx,590,500,450,r=36)
    text_c(d,"TUMHARI LIST",cx+250,628,46,MUT)
    tasks=["File dhundhna","Email bhejna","Report banana"]
    for i,tk in enumerate(tasks):
        ty=730+i*105
        d.rounded_rectangle([cx+52,ty,cx+112,ty+60],radius=14,outline=BLK,width=6)
        if ts>1.2+i*0.45:
            xp=pop((ts-1.2-i*0.45)/0.25)
            d.line([cx+62,ty+10,cx+102,ty+50],fill=ORG,width=int(11*xp))
            d.line([cx+102,ty+10,cx+62,ty+50],fill=ORG,width=int(11*xp))
        d.text((cx+132,ty+6),tk,font=F(42),fill=BLK)
    # robot shrug right
    robot(d,778,845,0.60,tg,armL=0.95,armR=0.95,mouth="flat",look=-16)
    # counter 0/3 + clock
    cp=pop((ts-0.8)/0.35)
    pill(d,"kaam done: 0 / 3",W/2,1095,ORG,s=62,scale=cp)
    if ts>1.0:
        kx,ky=165,1270; d.ellipse([kx-78,ky-78,kx+78,ky+78],fill=PAPER,outline=BLK,width=8)
        ang=(ts-1.0)*4.2
        d.line([kx,ky,kx+52*math.sin(ang),ky-52*math.cos(ang)],fill=BLK,width=9)
        d.line([kx,ky,kx+34*math.sin(ang*0.3),ky-34*math.cos(ang*0.3)],fill=ORG,width=9)
        text_c(d,"time tumhara gaya",600,1242,52,MUT,pop((ts-1.3)/0.3))

def s3(d,ts,p,tg): # twist: agent alag hai, robot runs across
    ground(d,1345)
    text_c(d,"LEKIN...",W/2,290,84,MUT,pop(ts/0.3))
    text_c(d,"AGENT",W/2,400,150,BLK,pop((ts-0.3)/0.3))
    text_c(d,"ALAG HAI",W/2,565,150,ORG,pop((ts-0.5)/0.3))
    # speed lines
    for i in range(6):
        ly=880+i*82; lx=(W-((tg*900+i*260)%1400))
        d.line([lx,ly,lx+190,ly],fill=(255,92,40,150),width=12)
    rx=lerp(-240,W/2,ease((ts-0.4)/1.1))
    if ts>2.2: rx=W/2+26*math.sin(tg*5)
    robot(d,rx,1075,0.92,tg,carry=True,cape=True,mouth="grin",look=20)
    if ts>1.8:
        pill(d,"helper mode: ON",300,700,BLK,s=54,scale=pop((ts-1.8)/0.3))

def s4(d,ts,p,tg): # agent does 3 tasks, robot moves station to station
    text_c(d,"AGENT KHUD",W/2,262,100,BLK,pop(ts/0.3))
    text_c(d,"KAAM KARTA HAI",W/2,380,100,ORG,pop((ts-0.3)/0.3))
    ground(d,1345)
    stations=[("FILE","dhundha",205),("EMAIL","bheja",480),("REPORT","banayi",755)]
    seg=min(3.0,p*3.45)  # finish tasks early, hold 3/3 before cut
    for i,(name,verb,sx) in enumerate(stations):
        ap=pop((ts-0.3-i*0.25)/0.35)
        if ap<=0.05: continue
        done=seg>i+0.82
        card(d,sx-128,520,256,295,r=32,outline=GRN if done else None)
        # icon
        # same thin black line-icon style for all three
        if i==0:
            d.rounded_rectangle([sx-56,600,sx+56,730],radius=12,outline=BLK,width=6)
            for k in range(3): d.line([sx-34,637+k*32,sx+34,637+k*32],fill=BLK,width=6)
        elif i==1:
            d.rounded_rectangle([sx-70,615,sx+70,720],radius=12,outline=BLK,width=6)
            d.line([sx-70,622,sx,687],fill=BLK,width=6); d.line([sx+70,622,sx,687],fill=BLK,width=6)
        else:
            for k,hh in enumerate([55,95,140]):
                d.rounded_rectangle([sx-66+k*48,735-hh,sx-30+k*48,735],radius=8,outline=BLK,width=6)
        text_c(d,name,sx,753,44,BLK)
        if done:
            tick(d,sx+98,553,40,pop((seg-(i+0.82))/0.12))
            text_c(d,verb+" ✓",sx,843,46,GRN)
    # robot travels
    stops=[205,480,755,755]
    idx=min(2,int(seg)); frac=clamp(seg-idx)
    rx=lerp(stops[idx],stops[idx+1],ease(clamp((frac-0.55)/0.45))) if seg<3 else 755
    carry=frac<0.8
    robot(d,rx,1115,0.64,tg,carry=carry,mouth="grin" if seg>2.8 else "smile",look=16)
    # progress bar + counter
    done_n=sum(1 for i in range(3) if seg>i+0.82)
    d.rounded_rectangle([130,1308,950,1372],radius=32,fill=(255,255,255,235),outline=BLK,width=5)
    fw=820*clamp(seg/3)
    if fw>72: d.rounded_rectangle([130,1308,130+fw,1372],radius=32,fill=ORG)
    # label inside a crisp black pill fully within the bar
    d.rounded_rectangle([W/2-205,1314,W/2+205,1366],radius=26,fill=BLK)
    text_c(d,f"{done_n} / 3 kaam done",W/2,1323,40,WHT)

def s5(d,ts,p,tg): # 3 kaam, bina haath lagaye
    ground(d,1345)
    n=int(3*ease(ts/1.6)) if ts<1.6 else 3
    text_c(d,str(n),W/2-170,285,330,ORG,pop(ts/0.35))
    text_c(d,"KAAM",W/2+210,415,110,BLK,pop((ts-0.3)/0.3))
    text_c(d,"bina tumhare haath lagaye",W/2,672,58,MUT,pop((ts-0.6)/0.3))
    # boxes stack bounce in
    for i,(bx,by) in enumerate([(255,1165),(500,1165),(378,995)]):
        bp=pop((ts-0.5-i*0.45)/0.4)
        if bp<=0.05: continue
        drop=(1-ease((ts-0.5-i*0.45)/0.4))*-420
        s=bp
        d.rounded_rectangle([bx-105*s,by-85*s+drop,bx+105*s,by+85*s+drop],radius=int(18*s),fill=TAN,outline=BLK,width=8)
        d.line([bx,by-85*s+drop,bx,by+85*s+drop],fill=BLK,width=7)
        d.line([bx-105*s,by-30*s+drop,bx+105*s,by-30*s+drop],fill=ORGD,width=8)
        tick(d,bx+92*s,by-78*s+drop,36,s)
    robot(d,700,1065,0.82,tg,armL=0.95,armR=0.95+0.1*math.sin(tg*8),mouth="grin")
    # confetti
    if ts>1.4:
        for i in range(26):
            cx2=(i*173)%W; cy2=180+((ts-1.4)*330+i*97)%1050
            col=ORG if i%3 else BLK
            d.rectangle([cx2,cy2,cx2+16,cy2+9],fill=col+(210,))

def s6(d,ts,p,tg): # verdict split
    text_c(d,"YAAD RAKHO",W/2,262,92,BLK,pop(ts/0.3))
    # left panel chatbot
    lp=ease(ts/0.4); lx=lerp(-560,60,lp)
    card(d,lx,455,400,610,r=40)
    d.rectangle([lx,455,lx+400,558],fill=BLK)
    text_c(d,"CHATBOT",lx+200,478,54,WHT)
    robot(d,lx+200,822,0.60,tg,armL=0.2,armR=0.7,mouth="smile")
    d.rounded_rectangle([lx+34,932,lx+366,1002],radius=20,fill=TAN,outline=BLK,width=6)
    text_c(d,"matlab JAWAB",lx+200,992,46,BLK)
    # right panel agent
    rp=ease((ts-0.3)/0.4); rx2=lerp(W+120,510,rp)
    card(d,rx2,455,400,610,r=40,outline=ORG)
    d.rectangle([rx2,455,rx2+400,558],fill=ORG)
    text_c(d,"AI AGENT",rx2+200,478,54,WHT)
    robot(d,rx2+200,822,0.60,tg,carry=True,mouth="grin")
    tick(d,rx2+348,602,38,pop((ts-0.9)/0.3))
    text_c(d,"matlab KAAM",rx2+200,992,46,ORG)
    pill(d,"follow — roz 1 AI trick",W/2,1135+8*math.sin(tg*5),BLK,s=46,scale=pop((ts-1.0)/0.35))
    text_c(d,"AI, in simple words",W/2,1268,66,(38,36,34),pop((ts-1.25)/0.3))

SCENES=[s0,s1,s2,s3,s4,s5,s6]
LINES=[
 "Chatbot aur AI agent ek nahi hai!",
 "Chatbot dukandaar jaisa hai. Tum poochte ho, wo sirf rate batata hai.",
 "Jawab mil gaya... lekin kaam? Kaam abhi bhi tumhe hi karna hai.",
 "Lekin AI agent alag hai. Ye helper hai.",
 "Agent ko bolo, aur wo khud kaam karke deta hai. File dhundha, email bheja, report banayi.",
 "Teen kaam. Bina tumhare haath lagaye.",
 "Yaad rakho. Chatbot matlab jawab, agent matlab kaam."]
CAPS=["Chatbot aur AI agent ek nahi hai".split(),
 "Chatbot ek dukandaar hai sirf rate batata hai".split(),
 "Jawab mila kaam abhi bhi tumhara hai".split(),
 "Lekin AI agent alag hai".split(),
 "Agent khud kaam karke deta hai".split(),
 "3 kaam bina haath lagaye".split(),
 "Chatbot matlab jawab Agent matlab kaam".split()]

def karaoke(d,words,prog,y=1402):
    idx=min(len(words)-1,int(prog*len(words))); per=3; start=(idx//per)*per; chunk=words[start:start+per]
    f=F(60); widths=[d.textlength(w,font=f) for w in chunk]; total=sum(widths)+34*(len(chunk)-1); x=(W-total)/2
    for i,w in enumerate(chunk):
        if start+i==idx:
            d.rounded_rectangle([x-18,y-14,x+widths[i]+18,y+88],radius=22,fill=ORG)
            d.text((x,y),w,font=f,fill=WHT)
        else: d.text((x,y),w,font=f,fill=BLK)
        x+=widths[i]+34
def chrome(d,t,dur):
    d.rectangle([0,0,W,14],fill=(20,20,20,45)); d.rectangle([0,0,W*min(1,t/dur),14],fill=ORG)
    pill(d,"@ck.builds.ai",212,154,BLK,s=40)
    r=13+5*math.sin(t*6); d.ellipse([W-262-r,193-r,W-262+r,193+r],fill=ORG)
    d.text((W-238,173),"AI",font=F(38),fill=BLK)

def tts(text,path,speed="130"):
    subprocess.run(["/opt/hatch/bin/tts","speak","--language","hi","--speed",speed,
      "--voice","avocado_v2:vdc_12430_hi_in_3133c583","--output",path,"--text",text],
      check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))

def sfx_track(total,bounds,path):
    sr=44100; n=int(total*sr); buf=[0.0]*n
    def pop_at(t0,freq=720,vol=0.16,dur_s=0.14):
        s0=int(t0*sr)
        for i in range(int(dur_s*sr)):
            if s0+i<n: buf[s0+i]+=vol*math.sin(2*math.pi*freq*i/sr)*math.exp(-i/(sr*0.035))
    for b in bounds[1:-1]: pop_at(b,520,0.13,0.18)          # scene whoosh-pop
    # ticks in agent scene (s4) and boxes (s5)
    for k in range(3):
        pop_at(bounds[4]+(bounds[5]-bounds[4])*(k+0.82)/3,980,0.15)
        pop_at(bounds[5]+0.5+k*0.45,860,0.14)
    # soft beat
    t0=0.25
    while t0<total-0.2:
        pop_at(t0,58,0.10,0.22); t0+=0.5
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,int(v*32767)))) for v in buf))

def build():
    auds=[]; durs=[]
    for i,ln in enumerate(LINES):
        p=f"{TMP}/{i}.mp3"; tts(ln,p,"150" if i==6 else "130"); auds.append(p); durs.append(dur(p)+[0.15,0.35,0.35,0.35,0.85,0.35,0.05][i])
    total=sum(durs)+0.3
    bounds=[0]
    for dd in durs: bounds.append(bounds[-1]+dd)
    sfx=f"{TMP}/sfx.wav"; sfx_track(total,bounds,sfx)
    inputs=[]; filt=[]
    for i,p in enumerate(auds):
        inputs+=[ "-i",p]; filt.append(f"[{i}:a]adelay={int(bounds[i]*1000)}|{int(bounds[i]*1000)},apad[a{i}]")
    inputs+=[ "-i",sfx]
    mix="".join(f"[a{i}]" for i in range(len(auds)))
    fc=";".join(filt)+f";{mix}amix=inputs={len(auds)}:normalize=0[voice];[{len(auds)}:a]volume=0.85[sfx];[voice][sfx]amix=inputs=2:normalize=0,atrim=0:{total:.2f}[out]"
    audio=f"{TMP}/audio.wav"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",fc,"-map","[out]","-ar","44100",audio],check=True)
    out=f"{OUT}/pilot-chatbot-vs-agent-v2.mp4"
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
      "-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for fr in range(int(total*FPS)):
        t=fr/FPS
        si=max(i for i in range(len(SCENES)) if t>=bounds[i]-0.001) if t<bounds[-1] else len(SCENES)-1
        ts=t-bounds[si]; p=min(1,ts/durs[si])
        img=bg(t); d=ImageDraw.Draw(img,"RGBA")
        SCENES[si](d,ts,p,t)
        # punch-in zoom over scene (1.0 -> 1.055), captions/chrome stay fixed
        z=1+0.018*ease(p)  # gentle punch-in, keeps safe zones intact
        if z>1.001:
            cw,ch=int(W/z),int(H/z); x0,y0=(W-cw)//2,int((H-ch)*0.42)
            img=img.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS)
            d=ImageDraw.Draw(img,"RGBA")
        if ts<0.12 and si>0: d.rectangle([0,0,W,H],fill=(255,255,255,int(85*(1-ts/0.12))))
        karaoke(d,CAPS[si],p); chrome(d,t,total)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    print(out,"dur",round(dur(out),2),"scenes",[round(x,2) for x in durs])
if __name__=="__main__": build()
