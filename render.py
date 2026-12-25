import urllib.request
base='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/550227b7384c1d3facc9d7646d903b4ef05d8fca/render.py'
exec(urllib.request.urlopen(base).read().decode().split('\nT=19.2')[0])
T=22.0
cuts=[0,3.2,7.05,11.9,15.5,T]
titles=['Pilih yang mana?','Percobaan 1','Percobaan 2','Pilih yang\nlebih lama!','Peak-End Rule']
cols=[(70,30,70),(16,62,80),(30,45,100),(92,34,56),(24,80,62)]
subs=[(0,'Mau sakit 60 detik,'),(1.6,'atau 90 detik?'),(3.36,'Peserta eksperimen merendam tangan'),(5.2,'di air dingin 60 detik.'),(7.2,'Di percobaan lain, ditambah 30 detik'),(9.76,'dengan air yang sedikit lebih hangat.'),(12.08,'Anehnya, kebanyakan memilih'),(13.96,'mengulang yang lebih lama.'),(15.68,'Kita cenderung menilai pengalaman'),(17.2,'dari puncak dan akhirnya.'),(19.2,'Namanya peak-end rule.')]
bgs=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in cols]
red=(230,80,90)
skin=(245,190,150)
def button(g,x,y,r,label,col):
    dark=tuple(int(v*.55) for v in col)
    g.ellipse((x-r,y-r*.6+40,x+r,y+r*.6+40),fill=dark)
    g.rectangle((x-r,y,x+r,y+40),fill=dark)
    g.ellipse((x-r,y-r*.6,x+r,y+r*.6),fill=col)
    g.text((x,y),label,font=font(max(8,int(r*.4))),fill=(255,255,255),anchor='mm')
def tub(im,g,t,water,drop):
    y=930
    g.rounded_rectangle((220,y,860,y+270),60,fill=(200,215,235))
    g.ellipse((235,y-60,845,y+70),fill=water)
    hy=y-260+250*drop
    g.rounded_rectangle((500,hy-240,590,hy),40,fill=skin)
    g.ellipse((470,hy-60,620,hy+50),fill=skin)
    for i in range(4): g.rounded_rectangle((478+i*35,hy,510+i*35,hy+75),16,fill=skin)
    g.rounded_rectangle((235,y+20,845,y+240),50,fill=water+(170,))
    for i,(x,dy) in enumerate([(300,60),(420,150),(650,90),(750,160)]):
        yy=y+dy+10*math.sin(t*3+i)
        g.rounded_rectangle((x-34,yy-34,x+34,yy+34),12,fill=(235,250,255,190),outline=(255,255,255),width=4)
def clock(g,sec,col):
    g.rounded_rectangle((370,450,710,570),50,fill=(0,0,0,150))
    g.text((540,510),str(sec)+' detik',font=font(60),fill=col,anchor='mm')
def scene(n,t,u):
    im=bgs[n].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
    if n==0:
        person(im,g,540,620+8*math.sin(t*8),1.0,red,-1,math.sin(t*3))
        for i,(x,lab,c) in enumerate([(300,'60 dtk',(60,150,230)),(780,'90 dtk',(230,120,60))]):
            p=ease((u-i*1.6)/.4)
            if p>0: button(g,x,1100+10*math.sin(t*5+i),int(190*p)+1,lab,c)
    elif n==1:
        tub(im,g,t,(70,150,220),ease(u/1.8))
        clock(g,int(60*ease(u/3.5)),(150,215,255))
    elif n==2:
        a=ease((u-2.4)/1.8)
        water=(int(70+90*a),int(150-20*a),int(220-70*a))
        tub(im,g,t,water,1)
        clock(g,60+int(30*ease((u-1.2)/3)),Y)
    elif n==3:
        person(im,g,360,860-30*abs(math.sin(t*5)),1.25,red,0,1)
        button(g,780,1080+12*math.sin(t*6),190,'90 dtk',(230,120,60))
        p=ease((u-.8)/.5)
        if p>0:
            g.line((520,900,520+110*p,900+120*p),fill=Y,width=22)
            g.ellipse((520+110*p-28,900+120*p-28,520+110*p+28,900+120*p+28),fill=Y)
    else:
        pts=[(110,1180),(260,1050),(400,620),(540,900),(690,830),(830,970),(960,860)]
        p=ease(u/2.5)*6
        shown=pts[:int(p)+1]
        if int(p)<6:
            a,b=pts[int(p)],pts[int(p)+1]; k=p-int(p)
            shown.append((a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k))
        if len(shown)>1:
            g.polygon(shown+[(shown[-1][0],1250),(110,1250)],fill=(255,214,80,70))
            g.line(shown,fill=Y,width=16,joint='curve')
        for start,x,y,lab in [(1.6,400,620,'PUNCAK'),(2.8,960,860,'AKHIR')]:
            q=ease((u-start)/.4)
            if q>0:
                r=int(46*q*(1+.12*math.sin(t*8)))+2
                ball(im,x,y,r,red)
                g.text((min(x,930),y-90),lab,font=font(48),fill=(255,255,255),anchor='mm')
    return im
def overlay(im,n,t,u):
    g=ImageDraw.Draw(im,'RGBA'); p=ease(u/.35)
    text(g,titles[n],300-70*(1-p),100,Y)
    cur=[s for a,s in subs if a<=t+.05]
    if cur: text(g,cur[-1],1500,58,(255,255,255))
    g.rectangle((0,0,int(W*t/T),12),fill=Y)
def at(t):
    n=max(i for i in range(5) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
    if n and u<.3:
        a=ease(u/.3); prev=scene(n-1,t,t-cuts[n-1]); c=Image.new('RGB',(W,H))
        c.paste(prev,(int(-W*a),0)); c.paste(im,(int(W*(1-a)),0)); im=c
    overlay(im,n,t,u); return im
os.makedirs('out',exist_ok=True)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','hari-3.mp3','-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','out/video-terbaru.mp4'],stdin=subprocess.PIPE)
for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
p.stdin.close()
if p.wait()!=0: raise SystemExit('ffmpeg gagal')
