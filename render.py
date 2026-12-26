import urllib.request,sys,os,re,shutil,subprocess,difflib,multiprocessing,time,traceback
def hook(t,v,tb):
    os.makedirs('out',exist_ok=True)
    open('out/error.txt','w').write(''.join(traceback.format_exception(t,v,tb))[-3000:])
    for c in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','out/error.txt'],['commit','-m','error'],['push']): subprocess.run(['git']+c)
sys.excepthook=hook
subprocess.run([sys.executable,'-m','pip','install','--break-system-packages','faster-whisper'],check=True)
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(u).read()
        except Exception:
            if i==3: raise
            time.sleep(10)
base='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/550227b7384c1d3facc9d7646d903b4ef05d8fca/render.py'
exec(get(base).decode().split('\nT=19.2')[0])
red=(230,80,90); blue=(60,150,230); green=(60,190,110); gray=(110,115,135); white=(255,255,255); ink=(30,30,50); wood=(200,140,80)
E='https://elevenlabsusercontent.com/database/workspace/030a8a7b7f5b48958d329fd10eaf2690/content_generation/'
K='/content.mp3?Expires=1798358400&KeyName=assets-cdn-key-1&Signature='
URLS=[E+'0A7WGzJHrGLO4sSl3xNB/Jui7KWWN0dMZBPpZ6MqC'+K+'dcXX9wQSKHOdI4_bs8RwvVoAxLI=',
E+'u81fCgnZYFqvo73SjmFX/uEWE16ykdC1jHye3aSiv'+K+'usJbjrtuIlRhFY3BnaaGdjtGk5s=',
E+'Rc7f2LC47wvpPPEmFwsm/SPLS12AYltdEOMsMQsDa'+K+'zvfKkGtS554uOUPOj-Cfbs-erIQ=',
E+'GWDU3bFG3zZlGilMYQd8/1eRSVJqTUggw1fz6Qv9M'+K+'1FejiuRWMcGfoAtvQ4rHiVEXkr8=',
E+'j3q0K0H5f3K65rH6K6fI/Z7s9wzVNfTCaTO2lXFaR'+K+'0jdhkGyE3Kc-BauaZ7SB-yDI5N4=']

def label(g,x,y,s,size,col=white):
    f=font(max(8,int(size)))
    while g.textlength(s,font=f)>960: size-=3; f=font(int(size))
    g.text((x,y),s,font=f,fill=col,anchor='mm',stroke_width=3,stroke_fill=(15,12,30) if col!=ink else col)
def heart(g,x,y,r,col=red):
    pts=[(x+r*math.sin(a)**3, y-r*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [i*math.tau/60 for i in range(60)]]
    g.polygon(pts,fill=col)
def chip(g,x,y,s,p,col=white,tc=ink):
    if p<=0: return
    w=390*p; g.rounded_rectangle((x-w,y-58*p,x+w,y+58*p),int(46*p),fill=col)
    if p>.85: label(g,x,y,s,46,tc)

def v_love(im,g,t,u,d,a):
    gap=170+230*(1-ease(u/2.5))
    person(im,g,540-gap,900+8*math.sin(t*5),1.0,red,0,1); person(im,g,540+gap,900+8*math.sin(t*5+2),1.0,blue,0,-1)
    heart(g,540,610,110+18*math.sin(t*8))
    for i in range(6):
        k=(t*.25+i/6)%1; heart(g,120+i*170,1300-800*k,26,(255,120,140,int(220*(1-k))))
    if a: chip(g,540,1270,a,ease((u-.8)/.4))
def v_bridge(im,g,t,u,d,a):
    wob=55 if a[0] else 0
    g.rectangle((0,1010,150,1330),fill=(90,70,60)); g.rectangle((930,1010,1080,1330),fill=(90,70,60))
    yy=lambda x:1010+wob*math.sin(t*5+x/140)*math.sin(math.pi*(x-150)/780)+(70 if a[0] else 0)*math.sin(math.pi*(x-150)/780)
    for i in range(20):
        x=150+i*39; g.polygon([(x,yy(x)),(x+34,yy(x+34)),(x+34,yy(x+34)+26),(x,yy(x)+26)],fill=wood)
    g.line([(x,yy(x)-150) for x in range(150,931,30)],fill=(230,200,150),width=9)
    for x in range(180,931,100): g.line((x,yy(x)-150,x,yy(x)),fill=(230,200,150),width=4)
    x=240+560*((u/max(d,1))%1)
    person(im,g,x,yy(x)-215,.85,red,-1 if a[0] else 0,1)
    label(g,540,560,a[1],62,Y)
def v_meet(im,g,t,u,d,a):
    person(im,g,300,960,1.15,red,0,1); person(im,g,780,960+8*math.sin(t*6),1.15,(150,90,210),0,-1)
    p=ease((u-d*.55)/.6)
    x=720-300*p; g.rounded_rectangle((x-150,650,x+150,780),24,fill=white); label(g,x,690,a,42,ink); label(g,x,745,'08xx-xxxx' if a=='Peneliti' else '...',44,ink)
def v_bars(im,g,t,u,d,a):
    for i,(v,txt,lab) in enumerate(a):
        x=330+i*420; c=(green,blue)[i]; h=max(8,v*11*ease((u-.5-i*d*.35)/1.2)); top=1200-h
        g.rectangle((x-110,top,x+110,1200),fill=c)
        g.polygon([(x+110,top),(x+160,top-40),(x+160,1160),(x+110,1200)],fill=tuple(int(k*.6) for k in c))
        g.polygon([(x-110,top),(x-60,top-40),(x+160,top-40),(x+110,top)],fill=tuple(min(255,int(k*1.2)) for k in c))
        if h>40: label(g,x,top-110,txt,72)
        label(g,x,1260,lab,44)
def v_big(im,g,t,u,d,a):
    big,sub,mood=a
    p=ease(u/.5)
    label(g,540,600+10*math.sin(t*4),big,(170 if len(big)<8 else 100)*p+8,Y)
    if sub: label(g,540,740,sub,50)
    person(im,g,540,940+10*math.sin(t*6),1.2,red,mood,math.sin(t*2))
    for i in range(6):
        an=t*1.2+i*math.tau/6; ball(im,540+360*math.cos(an),1030+110*math.sin(an),24,(255,214,80) if i%2 else (120,200,255))
def v_row(im,g,t,u,d,a):
    for i,x in enumerate([90,315,540,765]):
        g.rectangle((x,560,x+180,900),fill=(150,100,70),outline=(90,60,40),width=10)
        ball(im,x+145,740,14,(255,214,80))
    person(im,g,180,940,.8,red,0,1); person(im,g,405,940+8*math.sin(t*6),.8,blue,0,-1); person(im,g,900,940,.8,gray,0,-1)
    p=ease((u-d*.45)/.5)
    if p>0: heart(g,292,860,48*p+1); label(g,540,1270,a,50,Y)
def v_seats(im,g,t,u,d,a):
    for i in range(12):
        x=180+(i%4)*240; y=720+(i//4)*240
        hi=i==5; person(im,g,x,y+(14*math.sin(t*8) if hi else 0),.55,red if hi else gray,0,0)
    n=[5,10,15][min(2,int(u/max(d,1)*3.2))]
    label(g,540,540,a or ('hadir %d kali'%n),70,Y)
def v_pair(im,g,t,u,d,a):
    bubbles,love=a
    person(im,g,270,1020,1.0,red,0,1); person(im,g,810,1020+8*math.sin(t*6),1.0,blue,0,-1)
    for i,s in enumerate(bubbles):
        p=ease((u-.3-i*d*.7/max(1,len(bubbles)))/.4)
        chip(g,540+(-110 if i%2==0 else 110),540+i*130,s,p,white if i%2==0 else Y)
    if love: heart(g,540,1060,60+12*math.sin(t*8))
def v_venn(im,g,t,u,d,a):
    off=330-190*ease(u/(d*.6+.1))
    g.ellipse((540-off-260,620,540-off+260,1140),fill=(230,80,90,150),outline=white,width=6)
    g.ellipse((540+off-260,620,540+off+260,1140),fill=(60,150,230,150),outline=white,width=6)
    label(g,540-off-90,880,a[0],52); label(g,540+off+90,880,a[1],52)
    if off<170: heart(g,540,880,55+10*math.sin(t*8),Y)
    label(g,540,1270,a[2],48,Y)
def v_cards(im,g,t,u,d,a):
    n=len(a)
    for i,s in enumerate(a):
        p=ease((u-.3-i*d*.75/n)/.4)
        if p<=0: continue
        y=560+i*150+6*math.sin(t*4+i); w=430*p
        g.rounded_rectangle((540-w+14,y-56+16,540+w+14,y+56+16),24,fill=(0,0,0,90))
        g.rounded_rectangle((540-w,y-60,540+w,y+60),24,fill=white)
        if p>.85: label(g,540,y,s,44,ink)
    person(im,g,540,1150,.6,red,0,math.sin(t*3))
def v_end(im,g,t,u,d,a):
    person(im,g,540,1040-25*abs(math.sin(t*5)),1.2,red,0,math.sin(t*2))
    for i,(x,y,m) in enumerate([(300,560,a[0]),(725,690,a[1]),(500,820,a[2])]):
        p=ease((u-.3-i*.6)/.4)
        if p>0:
            w=240*p; g.rounded_rectangle((x-w,y-60*p,x+w,y+60*p),int(48*p),fill=white)
            if p>.85: label(g,x,y,m,40,ink)

V=[]
def S(title,vis,arg,text): return (title,vis,arg,text)
V.append([
S('Itu cinta?',v_love,'Deg-degan...',"Deg-degan dekat dia? Belum tentu itu cinta."),
S('Eksperimen 1974',v_big,('1974','Dutton & Aron',0),"Pada tahun 1974, dua peneliti, Dutton dan Aron, membuat eksperimen yang terkenal."),
S('Jembatan goyang',v_bridge,(1,'Tinggi dan bergoyang'),"Sejumlah pria diminta berjalan melewati jembatan gantung yang tinggi dan bergoyang."),
S('Jembatan kokoh',v_bridge,(0,'Rendah dan kokoh'),"Pria lain melewati jembatan yang rendah dan kokoh."),
S('Lalu...',v_meet,'Peneliti',"Di jembatan, seorang peneliti perempuan menghampiri mereka, meminta mengisi tugas, lalu memberikan nomor teleponnya."),
S('Siapa menelepon?',v_bars,[(50,'±50%','Goyang'),(13,'±13%','Kokoh')],"Hasilnya menarik. Dari jembatan goyang, sekitar separuh pria yang menerima nomor itu menelepon. Dari jembatan kokoh, hanya sekitar 1 dari 8."),
S('Otak salah baca',v_pair,(['Jantung berdebar','Takut?','Atau tertarik?'],False),"Penjelasannya begini. Jantung berdebar karena takut, tetapi otak bisa salah membaca debaran itu sebagai rasa tertarik."),
S('Salah atribusi',v_big,('?!','Penelitiannya kecil',-1),"Ini disebut salah atribusi gairah. Tapi ingat, penelitiannya kecil, jadi jangan dianggap rumus pasti."),
S('Beri waktu',v_cards,['Habis naik wahana?','Habis nonton film tegang?','Suka orangnya?','Atau suasananya?'],"Jadi kalau kamu jatuh hati setelah naik wahana atau nonton film tegang, beri waktu sebentar. Tanyakan, aku suka orangnya, atau suka suasananya?"),
S('Ceritamu?',v_end,('Pernah!','Ternyata cuma deg-degan','Wahana bikin baper'),"Kamu pernah salah baca perasaan? Ceritakan di komentar.")])
V.append([
S('Sering ketemu,\njadi suka?',v_love,'Lagi-lagi dia',"Kenapa sering ketemu bisa bikin suka?"),
S('Ingat temanmu',v_pair,(['Duduk berdekatan','Satu kelas','Satu tempat kerja'],False),"Coba ingat teman dekatmu. Mungkin dulu kalian duduk berdekatan, satu kelas, atau satu tempat kerja."),
S('Tahun 1950',v_big,('1950','Apartemen mahasiswa',0),"Pada tahun 1950, peneliti mengamati penghuni sebuah kompleks apartemen mahasiswa."),
S('Tetangga sebelah',v_row,'Lebih sering berteman',"Ternyata, tetangga sebelah pintu jauh lebih sering menjadi teman dibandingkan mereka yang tinggal di ujung lorong. Jarak beberapa langkah saja sudah berpengaruh."),
S('Eksperimen kelas',v_seats,None,"Lalu ada eksperimen lain. Beberapa perempuan diminta hadir di sebuah kelas, tanpa berbicara dengan siapa pun. Ada yang datang 5 kali, 10 kali, atau 15 kali."),
S('Siapa lebih menarik?',v_bars,[(25,'Menarik','Jarang hadir'),(50,'Lebih!','Sering hadir')],"Di akhir semester, mahasiswa menilai foto mereka. Yang lebih sering hadir dinilai lebih menarik."),
S('Akrab itu aman',v_venn,('Akrab','Aman','Bisa jadi suka'),"Kita cenderung merasa aman dengan hal yang akrab, dan rasa aman itu bisa berubah menjadi suka."),
S('Ada syaratnya',v_big,('TAPI','Kesan awal penting',-1),"Tapi kalau pertemuan pertamanya sudah menyebalkan, sering bertemu belum tentu menolong."),
S('Hadir dengan wajar',v_cards,['Hadir','Sapa seperlunya','Jangan memaksa'],"Jadi kalau ingin dekat dengan seseorang, hadirlah dengan wajar, tanpa memaksa."),
S('Siapa dia?',v_end,('Teman sekelas!','Rekan kerja','Tetanggaku'),"Siapa orang yang lama-lama kamu suka? Tulis di komentar.")])
V.append([
S('Lawan jenis sifat\nsaling tarik?',v_venn,('Pendiam','Ramai','Cek dulu'),"Lawan jenis sifat itu saling tarik? Coba cek dulu."),
S('Katanya...',v_pair,(['Aku pendiam','Aku ramai','Saling melengkapi?'],False),"Banyak orang percaya, si pendiam paling cocok dengan si ramai, karena saling melengkapi."),
S('Kata penelitian',v_big,('Mirip!','Sering kali sebaliknya',0),"Tapi penelitian tentang ketertarikan sering menunjukkan hal sebaliknya. Kita cenderung tertarik pada orang yang terasa mirip dengan kita."),
S('Mirip dalam apa?',v_cards,['Nilai hidup','Pandangan','Cara menikmati waktu'],"Misalnya sama dalam nilai hidup, pandangan, atau cara menikmati waktu."),
S('Kenapa?',v_pair,(['Aku mengerti!','Aku juga!','Setuju!'],True),"Kenapa begitu? Orang yang sepemikiran membuat kita merasa dimengerti. Obrolan jadi lebih lancar, dan pendapat kita terasa didukung."),
S('Rasa mirip',v_bars,[(48,'Kuat','Rasa mirip'),(28,'Lebih lemah','Mirip asli')],"Menariknya, sebuah tinjauan besar menemukan bahwa rasa mirip sering lebih penting daripada kemiripan yang sebenarnya."),
S('Merasa nyambung',v_love,'Nyambung banget',"Artinya, saat kita merasa nyambung, hati sudah ikut terbuka, walaupun aslinya banyak bedanya."),
S('Beda boleh',v_cards,['Musik: boleh beda','Kejujuran: bicarakan','Keluarga: bicarakan','Masa depan: bicarakan'],"Perbedaan tidak selalu buruk. Selera musik boleh beda, asalkan soal jujur, keluarga, dan masa depan bisa dibicarakan."),
S('Cari yang searah',v_love,'Satu arah',"Jadi, jangan hanya mencari yang berlawanan. Cari yang bisa diajak searah."),
S('Kamu yang mana?',v_end,('Tim mirip!','Tim beda!','Campuran'),"Kamu lebih suka yang mirip, atau yang berbeda? Jawab di komentar.")])
V.append([
S('Suka dia, atau\nsuka disukai?',v_love,'Dia naksir aku?',"Kamu suka dia, atau kamu suka karena dia menyukaimu?"),
S('Pernah begini?',v_pair,(['Dia naksir kamu','Hah, serius?'],True),"Pernah tiba-tiba jadi tertarik setelah tahu seseorang naksir kamu? Itu cukup wajar."),
S('Timbal balik',v_venn,('Disukai','Menyukai','Saling berbalas'),"Dalam psikologi, ini disebut timbal balik rasa suka. Kita cenderung menyukai orang yang menyukai kita."),
S('Eksperimen',v_meet,'Katanya suka',"Ada eksperimen menarik. Peserta dibuat percaya bahwa lawan bicaranya menyukai mereka. Padahal, informasi itu diberikan secara acak."),
S('Sikapnya berubah',v_cards,['Lebih terbuka','Lebih hangat','Lebih ramah'],"Apa yang terjadi? Mereka jadi lebih terbuka, lebih hangat, dan lebih ramah saat mengobrol."),
S('Jadi kenyataan',v_love,'Benar-benar disukai',"Akhirnya, lawan bicaranya pun benar-benar lebih menyukai mereka."),
S('Lingkarannya',v_cards,['Merasa disukai','Sikap berubah','Rasa suka datang'],"Jadi, keyakinan bahwa kita disukai bisa mengubah sikap, lalu sikap itu mengundang rasa suka."),
S('Coba ini',v_cards,['Tunjukkan senang bertemu','Ingat hal kecil','Dengarkan sungguh-sungguh'],"Kamu bisa mencobanya dengan cara sederhana. Tunjukkan bahwa kamu senang bertemu, ingat hal kecil yang dia ceritakan, dan dengarkan sungguh-sungguh."),
S('Hormati batas',v_big,('STOP','Jangan dipaksa',-1),"Tapi ingat, hormati batasnya. Kalau dia tidak tertarik, jangan dipaksa."),
S('Ceritamu?',v_end,('Pernah banget!','Aku yang naksir','Gengsi dulu'),"Pernah jadi suka karena disukai? Ceritakan di komentar.")])
V.append([
S('36 pertanyaan',v_big,('36','Bisa bikin dekat?',0),"Bisakah 36 pertanyaan membuat dua orang asing jadi dekat?"),
S('Arthur Aron',v_meet,'Psikolog',"Seorang psikolog bernama Arthur Aron dan timnya pernah mengujinya."),
S('Berhadapan',v_pair,(['Giliranmu','Sekarang aku','Sekitar 45 menit'],False),"Dua orang yang belum saling kenal duduk berhadapan, lalu bergantian menjawab pertanyaan selama sekitar 45 menit."),
S('Makin dalam',v_cards,['Undang siapa makan malam?','Kenangan','Ketakutan','Impian'],"Pertanyaannya bertahap. Awalnya ringan, misalnya siapa yang ingin kamu undang makan malam. Lama-lama makin dalam, tentang kenangan, ketakutan, dan impian."),
S('Kelompok lain',v_pair,(['Cuacanya panas ya','Iya, panas'],False),"Kelompok lain hanya berbasa-basi."),
S('Hasilnya',v_bars,[(52,'Lebih dekat','Mendalam'),(30,'Kurang','Basa-basi')],"Hasilnya, pasangan yang menjawab pertanyaan mendalam merasa jauh lebih dekat dibandingkan yang berbasa-basi."),
S('Kuncinya',v_cards,['Kamu bercerita','Dia bercerita','Percaya tumbuh'],"Kuncinya adalah keterbukaan diri yang bertahap dan saling berbalas. Kamu bercerita, dia bercerita, lalu kepercayaan tumbuh."),
S('Bukan mantra',v_big,('!','Dekat belum tentu jadian',0),"Tapi ini bukan mantra cinta. Eksperimennya mengukur rasa dekat, bukan menjamin orang jadi pasangan."),
S('Coba malam ini',v_love,'Apa yang kamu syukuri?',"Coba malam ini. Tanyakan satu hal, kenangan apa yang paling kamu syukuri? Lalu dengarkan tanpa menyela."),
S('Ajak siapa?',v_end,('Pasanganku','Sahabatku','Orang tuaku'),"Siapa yang ingin kamu ajak mencoba? Tulis di komentar.")])

BGC=[(70,30,70),(16,62,80),(30,45,100),(92,34,56),(24,80,62),(70,45,20)]
BG=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in BGC]
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
def align(audio,segs,dur,model):
    rec=[]
    for s in model.transcribe(np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',audio,'-f','f32le','-ac','1','-ar','16000','-']),np.float32).copy(),language='id',word_timestamps=True)[0]:
        rec+=[(norm(w.word),w.start) for w in s.words]
    words=[(i,w) for i,s in enumerate(segs) for w in s[3].split()]
    sm=difflib.SequenceMatcher(None,[norm(w) for i,w in words],[r[0] for r in rec],autojunk=False)
    tm=[None]*len(words)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): tm[a+k]=rec[b+k][1]
    print('cocok',sum(x is not None for x in tm),'dari',len(tm))
    if tm[0] is None: tm[0]=0.0
    if tm[-1] is None: tm[-1]=dur-.4
    known=[i for i,x in enumerate(tm) if x is not None]
    tm=list(np.interp(range(len(tm)),known,[tm[i] for i in known]))
    return [(i,w,float(x)) for (i,w),x in zip(words,tm)]

def make(job):
    num,segs,al,dur=job
    T=max(dur+.8,61.0)
    cuts=[0]+[max(0,next(x for i,w,x in al if i==k)-.2) for k in range(1,len(segs))]
    lines=[]; cur=[]
    for k,(i,w,x) in enumerate(al):
        cur.append((x,w))
        if len(cur)==4 or w[-1] in '.?!,' and len(cur)>1 or k==len(al)-1 or al[k+1][0]!=i: lines.append(cur); cur=[]
    def scene(n,t,u):
        title,vis,arg,text_=segs[n]; d=(cuts[n+1] if n+1<len(cuts) else T)-cuts[n]
        im=BG[(n+num)%6].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
        vis(im,g,t,u,d,arg); return im
    def at(t):
        n=max(i for i in range(len(cuts)) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
        if n and u<.3:
            a=ease(u/.3); prev=scene(n-1,t,t-cuts[n-1]); c=Image.new('RGB',(W,H))
            c.paste(prev,(int(-W*a),0)); c.paste(im,(int(W*(1-a)),0)); im=c
        g=ImageDraw.Draw(im,'RGBA')
        text(g,segs[n][0],300-70*(1-ease(u/.35)),96,Y)
        now=[l for l in lines if l[0][0]<=t+.05]
        if now:
            l=now[-1]; size=60; f=font(size); full=' '.join(w for _,w in l)
            while g.textlength(full,font=f)>940: size-=2; f=font(size)
            x=540-g.textlength(full,font=f)/2
            act=max([j for j,(s,_) in enumerate(l) if s<=t+.05] or [0])
            for j,(s,w) in enumerate(l):
                g.text((x,1500),w,font=f,fill=Y if j==act else white,anchor='lm',stroke_width=6,stroke_fill=(15,12,30))
                x+=g.textlength(w+' ',font=f)
        g.rectangle((0,0,int(W*t/T),12),fill=Y)
        return im
    sheet=Image.new('RGB',(2700,480))
    for k in range(len(segs)):
        end=cuts[k+1] if k+1<len(cuts) else T
        sheet.paste(at(cuts[k]+(end-cuts[k])*.8).resize((270,480)),(k*270,0))
    sheet.save('out/pratinjau-%d.jpg'%num,quality=80)
    out='out/jan-%d.mp4'%num
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','jan-%d.mp3'%num,'-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
    p.stdin.close()
    if p.wait()!=0: raise RuntimeError('ffmpeg gagal')
    return num

from faster_whisper import WhisperModel
model=WhisperModel('small',device='cpu',compute_type='int8')
os.makedirs('out',exist_ok=True)
jobs=[]
for num,(u,segs) in enumerate(zip(URLS,V),1):
    a='jan-%d.mp3'%num
    if not os.path.exists(a): open(a,'wb').write(get(u))
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',a]))
    jobs.append((num,segs,align(a,segs,dur,model),dur))
del model
with multiprocessing.get_context('fork').Pool(4) as pool: print(pool.map(make,jobs))
for n in range(1,6): subprocess.run(['git','add','jan-%d.mp3'%n,'out/jan-%d.mp4'%n,'out/pratinjau-%d.jpg'%n],check=True)
shutil.copy('out/jan-1.mp4','out/video-terbaru.mp4')
