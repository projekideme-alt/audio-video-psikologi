from PIL import Image,ImageDraw,ImageFont
import numpy as np,math,subprocess,os
W,H,F=1080,1920,30
def font(s): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
Y=(255,214,80)
def sphere(r,c):
    y,x=np.mgrid[-r:r,-r:r]+0.5; z=np.sqrt(np.clip(r*r-x*x-y*y,0,None))
    l=np.clip((-0.5*x-0.6*y+0.62*z)/r,0,1); s=l**18
    rgb=np.array(c)*(0.35+0.75*l[...,None])+70*s[...,None]
    a=np.clip(r-np.sqrt(x*x+y*y),0,1)*255
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),a]).astype(np.uint8),'RGBA')
cache={}
def ball(im,x,y,r,c):
    k=(r,c)
    if k not in cache: cache[k]=sphere(r,c)
    im.paste(cache[k],(int(x-r),int(y-r)),cache[k])
def person(im,g,x,y,s,c,mood=0,look=0):
    g.ellipse((x-110*s,y+205*s,x+110*s,y+250*s),fill=(0,0,0,80))
    for i in range(int(14*s),0,-2):
        k=i/(14*s); col=tuple(int(v*(1-.35*k)) for v in c)
        g.rounded_rectangle((x-85*s+i,y+40*s,x+85*s+i,y+230*s),int(70*s),fill=col)
    g.rounded_rectangle((x-85*s,y+40*s,x+85*s,y+230*s),int(70*s),fill=c)
    ball(im,x,y-40*s,max(4,int(90*s)),(245,190,150))
    for d in(-1,1):
        ex=x+d*32*s+look*12*s; ey=y-55*s
        g.ellipse((ex-12*s,ey-15*s,ex+12*s,ey+15*s),fill=(255,255,255))
        g.ellipse((ex-6*s+look*5*s,ey-7*s,ex+6*s+look*5*s,ey+7*s),fill=(30,30,40))
    m=(x-28*s,y-18*s,x+28*s,y+18*s)
    if mood<0:
        g.arc((m[0],y-8*s,m[2],y+28*s),200,340,fill=(90,30,30),width=max(2,int(7*s)))
        ball(im,x+82*s,y-75*s,max(3,int(14*s)),(120,200,255))
    else: g.arc(m,20,160,fill=(90,30,30),width=max(2,int(7*s)))
def logo(g,x,y,r):
    g.ellipse((x-r,y-r,x+r,y+r),fill=Y)
    for d in(-1,1): g.ellipse((x+d*r*.35-r*.12,y-r*.3,x+d*r*.35+r*.12,y),fill=(40,30,30))
    g.ellipse((x-r*.3,y+r*.15,x+r*.3,y+r*.65),fill=(200,40,70))
def floor(g,t):
    hz=1150
    for i in range(-8,9): g.line((540+i*45,hz,540+i*260,H),fill=(255,255,255,45),width=3)
    for k in range(9):
        z=((k+t*.6)%9)/9; yy=hz+(H-hz)*z*z; g.line((0,yy,W,yy),fill=(255,255,255,45),width=3)
def beam(g,x,a=60):
    g.polygon([(x-60,0),(x+60,0),(x+300,1270),(x-300,1270)],fill=(255,240,180,a))
    g.ellipse((x-300,1210,x+300,1330),fill=(255,240,180,a+20))
def text(g,s,y,size,col):
    f=font(size)
    while max(g.textlength(l,font=f) for l in s.split('\n'))>940: size-=2; f=font(size)
    g.multiline_text((540,y),s,font=f,fill=col,anchor='mm',align='center',spacing=18,stroke_width=5,stroke_fill=(15,12,30))
def ease(a): a=max(0,min(1,a)); return 1-(1-a)**3

T=19.2
cuts=[0,2.24,7.0,10.76,13.68,T]
titles=["Lagu apaan nih?","Diputar lagi,\nlagi, lagi","Bukan cuma lagu","Tapi ada batasnya","Mere Exposure\nEffect"]
cols=[(70,30,70),(16,62,80),(30,45,100),(92,34,56),(24,80,62)]
words="""0 Awalnya|.64 kamu|.84 nggak|1 suka
1.28 lagu|1.56 itu,|1.76 kan?
2.48 Sesuatu|2.96 yang|3.12 sering|3.33 kita|3.52 temui
4.08 cenderung|4.56 lebih|4.8 kita|5.04 sukai,
5.8 karena|6.04 sudah|6.32 akrab.
7.2 Ini|7.41 bisa|7.6 terjadi|8.08 pada
8.4 lagu,|9.04 wajah,|9.76 sampai|10.16 merek.
10.96 Tapi|11.2 kalau|11.36 kebanyakan,
12.28 bisa|12.52 juga|12.8 jadi|12.96 bosan.
13.92 Namanya|14.56 mere|14.96 exposure|15.6 effect.
16.48 Lagu|16.8 apa|17.12 yang
17.32 akhirnya|17.6 kamu|17.8 suka?"""
lines=[[(float(w.split()[0]),w.split()[1]) for w in l.split('|')] for l in words.split('\n')]
bgs=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in cols]
def note(g,x,y,s,c):
    g.ellipse((x-28*s,y-18*s,x+12*s,y+14*s),fill=c); g.line((x+9*s,y,x+9*s,y-85*s),fill=c,width=int(9*s)); g.line((x+9*s,y-85*s,x+42*s,y-60*s),fill=c,width=int(12*s))
def disc(g,x,y,r,a):
    for i in range(18,0,-3): g.ellipse((x-r,y-r*.55+i,x+r,y+r*.55+i),fill=(12,12,18))
    g.ellipse((x-r,y-r*.55,x+r,y+r*.55),fill=(30,30,40))
    for k in(.82,.66,.5): g.ellipse((x-r*k,y-r*.55*k,x+r*k,y+r*.55*k),outline=(90,90,110),width=3)
    g.ellipse((x-r*.3,y-r*.165,x+r*.3,y+r*.165),fill=Y)
    g.line((x,y,x+r*.28*math.cos(a),y+r*.155*math.sin(a)),fill=(120,40,50),width=10)
def scene(n,t,u):
    im=bgs[n].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
    red=(230,80,90)
    if n==0:
        beam(g,540,45); person(im,g,540+10*math.sin(t*30)*(u<1),900,1.35,red,-1,math.sin(t*4))
        for d in(-1,1): ball(im,540+d*130,847,48,(120,130,170))
        for i in range(8):
            a=t*2+i*math.tau/8; note(g,540+400*math.cos(a),850+260*math.sin(a),.9,Y)
    elif n==1:
        disc(g,540,1180,300,t*5)
        person(im,g,540,800+14*math.sin(t*6)*(u>2),1.05,red,0 if u>2 else -1,0)
        g.rounded_rectangle((370,480,710,570),40,fill=(0,0,0,140))
        g.text((540,525),f"Diputar {1+int(ease(u/4.5)*19)}x",font=font(46),fill=Y,anchor='mm')
    elif n==2:
        for i,(lab,x) in enumerate([("Lagu",220),("Wajah",540),("Merek",860)]):
            p=ease((u-[1.2,1.9,2.9][i])/.45); y=900+18*math.sin(t*4+i)
            if p<=0: continue
            r=140*p; g.rounded_rectangle((x-r,y-r*1.25,x+r,y+r*1.25),int(36*p),fill=(255,255,255,45),outline=Y,width=6)
            if i==0: note(g,x,y+50*p,2*p,Y)
            elif i==1: person(im,g,x,y-10,.62*p+.01,(90,170,190),0,math.sin(t*3))
            else: logo(g,x,y,80*p)
            g.text((x,y+225),lab,font=font(48),fill=(255,255,255),anchor='mm')
    elif n==3:
        person(im,g,540,930,1.35,red,-1,0)
        r=20+55*abs(math.sin(u*2.6)); g.ellipse((540-r*.7,912-r*.5,540+r*.7,912+r*.5),fill=(70,20,30))
        for i in range(3): g.text((760+i*60,720-i*80-20*math.sin(t*3+i)),"z",font=font(60+i*25),fill=(200,220,255),anchor='mm')
        g.rounded_rectangle((340,470,740,570),45,fill=(0,0,0,140)); g.text((540,520),f"Diputar {20+int(ease(u/1.5)*79)}x",font=font(48),fill=(255,120,120),anchor='mm')
    else:
        beam(g,540+130*math.sin(t*1.5),60)
        person(im,g,540+45*math.sin(t*5),920-40*abs(math.sin(t*5)),1.25,red,0,math.sin(t*5))
        for i in range(10):
            k=(t*.35+i*.1)%1; note(g,100+i*98+25*math.sin(t*3+i),1250-700*k,.8,(255,214,80,int(255*(1-k))))
        p=ease((u-2.8)/.4)
        if p>0:
            g.rounded_rectangle((540-340*p,520-60*p,540+340*p,520+60*p),int(40*p),fill=(255,255,255))
            if p>.9: g.text((540,520),"Tulis lagumu di komentar",font=font(40),fill=(30,30,50),anchor='mm')
    return im
def overlay(im,n,t,u):
    g=ImageDraw.Draw(im,'RGBA'); p=ease(u/.35)
    text(g,titles[n],300-70*(1-p),100,Y)
    cur=[l for l in lines if l[0][0]<=t+.05]
    if cur:
        l=cur[-1]; size=60; f=font(size); full=' '.join(w for _,w in l)
        while g.textlength(full,font=f)>940: size-=2; f=font(size)
        x=540-g.textlength(full,font=f)/2
        act=[s for s,_ in l if s<=t+.05][-1]
        for s,w in l:
            g.text((x,1500),w,font=f,fill=Y if s==act else (255,255,255),anchor='lm',stroke_width=6,stroke_fill=(15,12,30))
            x+=g.textlength(w+' ',font=f)
    g.rectangle((0,0,int(W*t/T),12),fill=Y)
def at(t):
    n=max(i for i in range(5) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
    if n and u<.3:
        a=ease(u/.3); prev=scene(n-1,t,t-cuts[n-1]); c=Image.new('RGB',(W,H))
        c.paste(prev,(int(-W*a),0)); c.paste(im,(int(W*(1-a)),0)); im=c
    overlay(im,n,t,u); return im

os.makedirs('out',exist_ok=True)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','hari-2.mp3','-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','out/video-terbaru.mp4'],stdin=subprocess.PIPE)
for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
p.stdin.close()
if p.wait()!=0: raise SystemExit('ffmpeg gagal')
