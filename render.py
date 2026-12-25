# render ulang
import urllib.request,shutil
base='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/550227b7384c1d3facc9d7646d903b4ef05d8fca/render.py'
exec(urllib.request.urlopen(base).read().decode().split('\nT=19.2')[0])
red=(230,80,90); gray=(100,110,160); orange=(240,170,40); white=(255,255,255)
T=26.0
cuts=[0,2.84,9.4,13.96,17.44,22.44]
titles=['Semua orang\nlihat aku?!','Eksperimen\nkaus memalukan','Mereka mengira\n50%','Nyatanya\ncuma \u00b125%','Spotlight Effect','Kamu pernah\nmerasa begini?']
cols=[(37,30,78),(16,62,80),(92,34,56),(18,82,60),(70,45,20),(37,30,78)]
BG=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in cols]
words="""0 Malu|.3 karena|.6 salah|.9 kostum?
1.87 Tenang|2.3 dulu.
3.05 Dalam|3.4 sebuah|3.8 eksperimen,
4.6 mahasiswa|5.2 memakai|5.7 kaus
6.1 yang|6.3 menurutnya|6.9 memalukan,
7.6 lalu|7.9 masuk|8.3 ke|8.5 ruangan|8.9 berisi|9.2 orang.
9.68 Mereka|10.1 mengira,|10.8 sekitar|11.3 50|11.8 persen
12.2 orang|12.5 akan|12.8 ingat|13.1 gambar|13.4 di|13.6 kausnya.
14.2 Nyatanya,|15 cuma|15.4 sekitar|15.9 25|16.4 persen.
17.4 Ini|17.7 namanya|18.2 spotlight|19 effect.
19.6 Kita|19.9 merasa|20.3 lebih|20.6 disorot,
21.2 daripada|21.7 kenyataannya.
22.6 Kamu|22.9 pernah|23.3 merasa|23.7 begini?
24.18 Ceritain|24.7 di|24.9 komentar."""
lines=[[(float(w.split()[0]),w.split()[1]) for w in l.split('|')] for l in words.split('\n')]
lines=[l[i:i+4] for l in lines for i in range(0,len(l),4)]
def hero(im,g,x,y,s,mood=-1,look=0):
    person(im,g,x,y,s,red,mood,look); logo(g,x,y+120*s,45*s)
def shirt(g,t):
    a=t*2.6; c=math.cos(a); w=lambda px:540+px*(abs(c)*.9+.1)
    sh=[(-130,620),(-330,720),(-270,880),(-180,840),(-180,1210),(180,1210),(180,840),(270,880),(330,720),(130,620),(60,660),(-60,660)]
    for i in range(24,0,-3): g.polygon([(w(px)+i*math.sin(a),py+i*.4) for px,py in sh],fill=(150,60,70))
    g.polygon([(w(px),py) for px,py in sh],fill=red)
    if c>0.3: logo(g,540,940,110*c)
def scene(n,t,u):
    im=BG[n].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
    if n==0:
        beam(g,540)
        for i,(x,y) in enumerate([(170,800),(910,800),(150,1130),(930,1130)]):
            person(im,g,x,y+8*math.sin(t*5+i),.75,gray,0,1 if x<540 else -1)
        hero(im,g,540,930+6*math.sin(t*14),1.35*ease(u/.4)+.01,-1,math.sin(t*6))
    elif n==1:
        if u<2.9: shirt(g,t)
        else:
            g.rectangle((330,560,750,1180),fill=(10,30,45),outline=Y,width=12)
            for i,x in enumerate([170,910,300,780]): person(im,g,x,900+(i>1)*190,.62+(i>1)*.2,gray,0,1 if x<540 else -1)
            p=ease((u-2.9)/3); hero(im,g,540,800+250*p+10*math.sin(t*10),.5+.7*p)
    elif n in(2,3):
        for i in range(12):
            x=180+(i%4)*240; y=600+(i//4)*270
            on=(i in [0,2,5,7,8,10] and u>.5+i*.2) if n==2 else i in [2,5,8]
            person(im,g,x,y+(8*math.sin(t*6+i) if on else 0),.6,orange if on else gray,0,0)
            if on: logo(g,x+65,y-95,32)
    elif n==4:
        beam(g,540+140*math.sin(t*1.3),75)
        pts=[(math.sin(t*.9+i*math.tau/10),math.cos(t*.9+i*math.tau/10)) for i in range(10)]
        for s,z in sorted(pts,key=lambda p:p[1]):
            if z<0: person(im,g,540+420*s,900+190*z,.45+.2*(z+1)/2,gray,0,0)
        hero(im,g,540,880,1.15,-1,math.sin(t*2))
        for s,z in sorted(pts,key=lambda p:p[1]):
            if z>=0: person(im,g,540+420*s,1000+190*z,.45+.25*z,gray,0,0)
    else:
        hero(im,g,540,1070,1.2,0)
        for i,(x,y,m) in enumerate([(270,720,'Aku pernah!'),(780,810,'Sering banget'),(640,590,'Relate!')]):
            p=ease((u-.3-i*.6)/.4)
            if p>0:
                w=210*p; g.rounded_rectangle((x-w,y-70*p,x+w,y+70*p),int(50*p),fill=white)
                if p>.9: g.text((x,y),m,font=font(42),fill=(30,30,50),anchor='mm')
    return im
def at(t):
    n=max(i for i in range(6) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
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
os.makedirs('out',exist_ok=True)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','hari-1.mp3','-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','out/hari-1.mp4'],stdin=subprocess.PIPE)
for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
p.stdin.close()
if p.wait()!=0: raise SystemExit('ffmpeg gagal')
subprocess.run(['git','add','out/hari-1.mp4'],check=True)
shutil.copy('out/hari-1.mp4','out/video-terbaru.mp4')
