import urllib.request,shutil
base='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/550227b7384c1d3facc9d7646d903b4ef05d8fca/render.py'
exec(urllib.request.urlopen(base).read().decode().split('\nT=19.2')[0])
red=(230,80,90); blue=(60,150,230); green=(60,190,110); gray=(110,115,135); white=(255,255,255); ink=(30,30,50)
COLS=[(70,30,70),(16,62,80),(30,45,100),(92,34,56),(24,80,62),(70,45,20)]
BG=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in COLS]
def label(g,x,y,s,size,col=white):
    g.text((x,y),s,font=font(max(8,int(size))),fill=col,anchor='mm')
def card(g,x,y,s,p,col=white):
    if p<=0: return
    w=110*p+1; h=150
    g.rounded_rectangle((x-w+14,y-h+18,x+w+14,y+h+18),20,fill=(0,0,0,90))
    g.rounded_rectangle((x-w,y-h,x+w,y+h),20,fill=col)
    if p>.7: label(g,x,y,s,90 if len(s)<3 else 70,ink)
def mark(g,x,y,ok,p):
    if p<=0: return
    r=60*p+1
    g.ellipse((x-r,y-r,x+r,y+r),fill=green if ok else red)
    label(g,x,y,'\u2713' if ok else '\u2717',70*p)
def day4(im,g,n,t,u):
    if n==0:
        for i,s in enumerate(['2','4','6']): card(g,240+i*300,720+14*math.sin(t*4+i),s,ease((u-1-i*.6)/.35))
        person(im,g,540,1000,.9,red,0,math.sin(t*3))
    elif n==1:
        for i,s in enumerate(['8','10','12']):
            card(g,240+i*300,650,s,ease((u-2.6-i*.3)/.35)); mark(g,240+i*300,870,True,ease((u-3.2-i*.3)/.3))
        person(im,g,540,1010+14*math.sin(t*7),.95,red,0,0)
        if u<2.6: label(g,540,700,'naik +2 ?',90+8*math.sin(t*6),Y)
    elif n==2:
        for i,s in enumerate(['7','20','100']):
            card(g,240+i*300,720,s,ease((u-.6-i*.5)/.35)); mark(g,240+i*300,940,True,ease((u-1.1-i*.5)/.3))
        person(im,g,540,1040,.8,red,-1,0)
    else:
        mark(g,300,820,True,1); mark(g,780,820,False,ease((u-2.4)/.4))
        x=300+480*ease((u-2.2)/.8); y=820+10*math.sin(t*4)
        g.ellipse((x-150,y-150,x+150,y+150),outline=Y,width=26)
        g.line((x+105,y+105,x+220,y+220),fill=Y,width=40)
        person(im,g,540,1070,.75,red,0,(x-540)/240)
def day5(im,g,n,t,u):
    if n==0:
        for i in range(8): person(im,g,180+(i%4)*240,740+(i//4)*300+6*math.sin(t*4+i),.65,gray,0,0)
        label(g,540,540,'!',150+20*math.sin(t*9),Y)
    elif n==1:
        g.rounded_rectangle((390,620,690,1040),50,fill=(200,205,220))
        for k in range(5): g.rounded_rectangle((430,680+k*48,650,704+k*48),12,fill=ink)
        ball(im,540,970,34,red)
        for i in range(3):
            r=210+((t*180+i*90)%270)
            g.arc((540-r,830-r,540+r,830+r),-35,35,fill=Y,width=14); g.arc((540-r,830-r,540+r,830+r),145,215,fill=Y,width=14)
    elif n==2:
        x=160+700*ease((u-2.5)/2.5)
        person(im,g,x,900-40*abs(math.sin(t*9)),1.2,red,0,1)
        label(g,540,640,str(int(85*ease((u-2)/1.5)))+'%',190,green)
    elif n==3:
        person(im,g,540,960,1.0,red,-1,math.sin(t*4))
        for i,x in enumerate([150,330,750,930]):
            p=ease((u-.3-i*.25)/.35)
            if p>0:
                person(im,g,x,1000,.6*p+.01,gray,0,1 if x<540 else -1)
                label(g,x,860+10*math.sin(t*5+i),'?',80,Y)
        label(g,540,640,str(int(31*ease((u-2)/1.2)))+'%',190,red)
    else:
        beam(g,540,60)
        for i,x in enumerate([170,910]): person(im,g,x,820,.6,gray,0,1 if x<540 else -1)
        p=ease(u/2.5)
        person(im,g,540,720+220*p+10*math.sin(t*8),.8+.6*p,red,0,0)
def wheel(g,a,val):
    cx,cy,r=540,850,300
    cs=[red,blue,Y,green]
    g.ellipse((cx-r,cy-r+30,cx+r,cy+r+30),fill=(40,30,30))
    for i in range(8): g.pieslice((cx-r,cy-r,cx+r,cy+r),a+i*45,a+(i+1)*45,fill=cs[i%4])
    g.ellipse((cx-110,cy-110,cx+110,cy+110),fill=white)
    label(g,cx,cy,val,100,ink)
    g.polygon([(cx-40,cy-r-60),(cx+40,cy-r-60),(cx,cy-r+30)],fill=white)
def day6(im,g,n,t,u):
    if n==0:
        wheel(g,t*260,'?')
    elif n==1:
        if u<2.2: wheel(g,900*ease(u/2.2),'?')
        elif u<2.9: wheel(g,900,'10')
        elif u<3.9: wheel(g,900+720*ease((u-2.9)/1),'?')
        else: wheel(g,1620,'65')
        if u>5: label(g,540,1270,'Berapa % negara Afrika di PBB?',48,Y)
    elif n==2:
        for i,(x,v,lab,c,st) in enumerate([(330,25,'Angka 10',blue,1.2),(750,45,'Angka 65',red,3.6)]):
            h=v*12*ease((u-st)/1.2); top=1200-h
            g.rectangle((x-110,top,x+110,1200),fill=c)
            g.polygon([(x+110,top),(x+160,top-40),(x+160,1160),(x+110,1200)],fill=tuple(int(k*.6) for k in c))
            g.polygon([(x-110,top),(x-60,top-40),(x+160,top-40),(x+110,top)],fill=tuple(min(255,int(k*1.2)) for k in c))
            if h>30: label(g,x,top-110,str(int(h/12))+'%',80)
            label(g,x,1260,lab,50)
    else:
        g.rounded_rectangle((260,720,820,1120),50,fill=white)
        label(g,540,820,'Rp500.000',70,gray); g.line((350,820,730,820),fill=red,width=12)
        label(g,540,980,'Rp199.000',100+8*math.sin(t*6),red)
        y=380+200*ease(u/1.2)
        g.ellipse((510,y-110,570,y-50),outline=Y,width=14)
        g.line((540,y-50,540,y+100),fill=Y,width=22); g.line((480,y-10,600,y-10),fill=Y,width=20)
        g.arc((440,y-60,640,y+110),20,160,fill=Y,width=24)
def box(g,x,y,s,col=(200,140,80)):
    d=tuple(int(k*.65) for k in col); l=tuple(min(255,int(k*1.2)) for k in col)
    g.rectangle((x-s,y-s,x+s,y+s),fill=col)
    g.polygon([(x+s,y-s),(x+s*1.45,y-s*1.4),(x+s*1.45,y+s*.6),(x+s,y+s)],fill=d)
    g.polygon([(x-s,y-s),(x-s*.55,y-s*1.4),(x+s*1.45,y-s*1.4),(x+s,y-s)],fill=l)
def day7(im,g,n,t,u):
    wood=(200,140,80)
    if n==0:
        k=30*math.sin(t*2)
        for x in [260,820]: g.polygon([(x-25,560),(x+25,560),(x+25+k,1150),(x-25+k,1150)],fill=wood)
        for i,y in enumerate([640,820,1000]): g.polygon([(240,y),(840,y+40),(840,y+80),(240,y+40)],fill=(225,165,100))
        person(im,g,540+10*math.sin(t*4),950,1.1,red,0,0)
    elif n==1:
        p=ease((u-.8)/2.6)
        for i,(dx,dy) in enumerate([(-420,-300),(400,-260),(-380,320),(420,300)]):
            x=540+(-90 if i%2==0 else 90)+dx*(1-p); y=850+(-90 if i<2 else 90)+dy*(1-p)
            g.rounded_rectangle((x-86,y-86,x+86,y+86),10,fill=wood,outline=(120,75,40),width=8)
        person(im,g,170,1020+12*math.sin(t*9),.75,red,0,1)
    elif n==2:
        box(g,270,900,120,gray); box(g,780,900,120)
        label(g,290,1090,'Kotak jadi',48); label(g,800,1090,'Rakit sendiri',48)
        for x,h,c,st in [(290,130,gray,1),(800,220,green,2)]:
            v=h*ease((u-st)/1)
            g.rounded_rectangle((x-70,680-v,x+70,700),24,fill=c)
            label(g,x,640-v,'Rp',70,Y)
    else:
        for i in range(12):
            a=t*.8+i*math.tau/12
            g.line((540+260*math.cos(a),760+260*math.sin(a),540+380*math.cos(a),760+380*math.sin(a)),fill=(255,214,80,150),width=16)
        box(g,520,790,140)
        person(im,g,540,1000-30*abs(math.sin(t*5)),1.0,red,0,0)
DAYS=[
(4,17.5,[0,3.1,7.9,11.7],['Tebak aturannya','Pasti naik\ndua-dua!','Ternyata salah','Confirmation Bias'],day4,
"""0 Tebak|.32 aturannya.
.96 Dua,|2 empat,|2.72 enam.
3.12 Banyak|3.96 orang|4.16 menebak|4.56 naik|4.84 dua-dua,
5.68 lalu|6.08 hanya|6.4 mengetes|6.88 angka|7.08 yang|7.2 cocok.
8.08 Padahal|8.64 aturannya|9.12 cuma,
9.96 angka|10.32 harus|10.64 makin|11 besar.
11.92 Kita|12.12 cenderung|12.52 mencari
13 yang|13.12 membenarkan|13.68 kita.
14.48 Coba|14.96 sesekali|15.52 cari|15.8 yang|15.92 membantah."""),
(5,21.9,[0,2.45,6.9,12.05,15.9],['Siapa yang bantu?','Ada yang kejang','Merasa sendirian','Ada 4 orang lain','Bystander Effect'],day5,
"""0 Banyak|.4 orang|.8 belum|1.04 tentu|1.44 cepat|1.72 ditolong.
2.64 Dalam|2.96 eksperimen,|3.92 peserta|4.28 mendengar
4.72 seseorang|5.2 kejang|5.68 lewat|5.92 interkom.
7.04 Saat|7.36 merasa|7.68 hanya|8 dia|8.28 yang|8.4 mendengar,
9.28 85|10 persen|10.4 segera|10.84 mencari|11.2 bantuan.
12.16 Saat|12.44 mengira|12.92 ada|13.12 empat|13.36 orang|13.6 lain,
14.32 hanya|14.56 31|15.12 persen.
16.08 Ini|16.56 bystander|17.36 effect.
18.08 Kalau|18.32 melihat|18.76 orang|18.96 butuh|19.16 bantuan,
20.08 anggap|20.4 giliranmu."""),
(6,22.1,[0,2.7,10.4,16.75],['Roda ajaib?','10 atau 65','Tebakannya ikut!','Anchoring'],day6,
"""0 Roda|.32 undian|.8 bisa|1.32 mengubah|1.72 tebakanmu.
2.8 Peserta|3.28 melihat|3.68 roda|4 berhenti
4.44 di|4.56 angka|4.88 10|5.52 atau|5.92 65,
7.04 lalu|7.32 menebak|7.76 persentase
8.32 negara|8.64 Afrika|9.2 di|9.44 PBB.
10.48 Kelompok|10.88 angka|11.12 10|11.68 menebak|12.12 sekitar|12.64 25.
13.8 Kelompok|14.12 65,|15.04 sekitar|15.6 45.
16.88 Namanya|17.52 anchoring.
18.8 Hati-hati|19.36 dengan|19.6 harga|19.92 coret|20.36 saat|20.64 belanja."""),
(7,18.3,[0,2.65,6.8,11.5],['Kok sayang banget?','Rakit sendiri','Harganya naik','IKEA Effect'],day7,
"""0 Kenapa|.4 rak|.56 rakitan|.96 sendiri|1.44 terasa|1.76 spesial?
2.8 Dalam|3.12 sebuah|3.44 eksperimen,
4.32 sebagian|4.84 orang|5.04 merakit|5.48 sendiri|5.84 sebuah|6.16 kotak.
6.96 Mereka|7.4 mau|7.56 membayar|8.08 jauh|8.48 lebih|8.72 mahal
9.12 daripada|9.6 orang|9.92 yang|10.13 menerima|10.45 kotak|10.72 jadi.
11.6 Ini|12.08 IKEA|12.56 effect.
13.36 Usaha|13.76 membuat|14.12 kita|14.36 lebih|14.64 sayang,
15.48 asalkan|16.12 berhasil|16.61 diselesaikan.""")]
os.makedirs('out',exist_ok=True)
for num,T,cuts,titles,draw,words in DAYS:
    lines=[[(float(w.split()[0]),w.split()[1]) for w in l.split('|')] for l in words.split('\n')]
    lines=[l[i:i+4] for l in lines for i in range(0,len(l),4)]
    def scene(n,t,u):
        im=BG[(n+num)%6].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
        draw(im,g,n,t,u); return im
    def at(t):
        n=max(i for i in range(len(cuts)) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
        if n and u<.3:
            a=ease(u/.3); prev=scene(n-1,t,t-cuts[n-1]); c=Image.new('RGB',(W,H))
            c.paste(prev,(int(-W*a),0)); c.paste(im,(int(W*(1-a)),0)); im=c
        g=ImageDraw.Draw(im,'RGBA')
        text(g,titles[n],300-70*(1-ease(u/.35)),100,Y)
        cur=[l for l in lines if l[0][0]<=t+.05]
        if cur:
            l=cur[-1]; size=60; f=font(size); full=' '.join(w for _,w in l)
            while g.textlength(full,font=f)>940: size-=2; f=font(size)
            x=540-g.textlength(full,font=f)/2
            act=[s for s,_ in l if s<=t+.05][-1]
            for s,w in l:
                g.text((x,1500),w,font=f,fill=Y if s==act else white,anchor='lm',stroke_width=6,stroke_fill=(15,12,30))
                x+=g.textlength(w+' ',font=f)
        g.rectangle((0,0,int(W*t/T),12),fill=Y)
        return im
    out='out/hari-%d.mp4'%num
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','hari-%d.mp3'%num,'-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
    p.stdin.close()
    if p.wait()!=0: raise SystemExit('ffmpeg gagal')
    subprocess.run(['git','add',out],check=True)
shutil.copy('out/hari-4.mp4','out/video-terbaru.mp4')
