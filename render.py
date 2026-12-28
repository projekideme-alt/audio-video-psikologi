import urllib.request,urllib.parse,sys,os,re,io,json,time,asyncio,difflib,subprocess,traceback,multiprocessing
def hook(t,v,tb):
    os.makedirs('out',exist_ok=True)
    open('out/error.txt','w').write(''.join(traceback.format_exception(t,v,tb))[-3000:])
    for c in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','out/error.txt'],['commit','-m','error'],['push']): subprocess.run(['git']+c)
sys.excepthook=hook
subprocess.run([sys.executable,'-m','pip','install','--break-system-packages','edge-tts'],check=True)
UA={'User-Agent':'video-edukasi-psikologi/1.0 (github.com/projekideme-alt/audio-video-psikologi)'}
def get(u,n=4):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except Exception:
            if i==n-1: raise
            time.sleep(8*(i+1))
exec(get('https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/550227b7384c1d3facc9d7646d903b4ef05d8fca/render.py').decode().split('\nT=19.2')[0])
import edge_tts
from PIL import ImageOps
white=(255,255,255); red=(230,80,90)
V={}
def S(title,q,text): return (title,q,text)
V[6]=[
S('Tatap 2 menit','couple looking into eyes',"Berani menatap mata orang lain selama dua menit tanpa bicara?"),
S('Sebuah eksperimen','two people talking face to face',"Dalam sebuah eksperimen, pasangan orang asing diminta saling menatap mata selama dua menit."),
S('Yang dirasakan','woman smiling portrait',"Setelahnya, sebagian dari mereka melaporkan rasa hangat dan suka yang lebih besar dibandingkan kelompok yang tidak saling menatap."),
S('Kenapa bisa?','eyes close up',"Tatapan memberi tanda bahwa kita diperhatikan. Otak bisa membacanya sebagai kedekatan."),
S('Jangan salah paham','strangers sitting bench',"Tapi ini bukan cara membuat orang jatuh cinta. Menatap orang yang tidak nyaman justru bisa terasa mengancam."),
S('Coba dengan izin','couple holding hands',"Kalau pasanganmu setuju, coba dua menit saja. Simpan ponsel, dan rasakan bedanya. Sudah berani mencoba? Tulis di komentar.")]
V[7]=[
S('Cantik = baik?','person mirror portrait',"Kenapa orang yang menarik sering dianggap lebih baik?"),
S('Tahun 1972','old photographs album',"Pada tahun 1972, peneliti meminta mahasiswa menilai orang hanya dari selembar foto."),
S('Hasilnya','friends smiling group adults',"Orang yang dianggap menarik juga sering dinilai lebih ramah, lebih bahagia, dan punya hidup yang lebih baik."),
S('Padahal','man thinking window',"Padahal, penilai sama sekali tidak mengenal mereka. Satu kesan mengisi seluruh cerita."),
S('Dalam cinta','couple date cafe',"Saat naksir, kesan pertama bisa membuat kita menutup mata terhadap sifat yang sebenarnya penting."),
S('Kenali dulu','couple talking coffee',"Jadi beri waktu. Lihat cara dia memperlakukan orang lain, bukan hanya penampilannya. Apa sifat yang paling kamu cari? Tulis di komentar.")]
V[8]=[
S('Cinta itu apa?','heart hands couple',"Cinta itu cuma soal deg-degan? Tidak juga."),
S('Tiga bagian','triangle shape',"Psikolog Robert Sternberg menggambarkan cinta seperti segitiga, dengan tiga bagian."),
S('1. Keintiman','friends intimate conversation',"Pertama, keintiman. Rasa dekat, percaya, dan bisa bercerita apa adanya."),
S('2. Gairah','couple dancing',"Kedua, gairah. Ketertarikan yang membuat jantung berdebar dan ingin selalu dekat."),
S('3. Komitmen','wedding rings hands',"Ketiga, komitmen. Keputusan untuk tetap memilih dan menjaga, bahkan saat rasanya sedang biasa saja."),
S('Punyamu?','elderly couple walking',"Porsinya bisa berubah seiring waktu, dan itu wajar. Bagian mana yang paling perlu kamu rawat sekarang? Jawab di komentar.")]
V[9]=[
S('Sudah tidak\ndeg-degan?','couple sitting sofa',"Sudah tidak deg-degan lagi? Belum tentu cintanya hilang."),
S('Dua jenis cinta','two paths forest',"Psikolog Elaine Hatfield membedakan cinta yang bergelora dan cinta yang bersahabat."),
S('Bergelora','fireworks night',"Cinta bergelora terasa panas. Pikiran penuh tentang dia, perasaan naik turun, dan ingin selalu bersama."),
S('Bersahabat','couple cooking kitchen',"Cinta bersahabat lebih tenang. Ada rasa percaya, saling menghargai, dan nyaman menjalani hari bersama."),
S('Wajar berubah','autumn to spring tree',"Pada banyak pasangan, gelora cenderung mereda. Persahabatan di dalamnya bisa tetap tumbuh kalau dirawat."),
S('Rawat berdua','senior couple smiling',"Jadi jangan buru-buru menyerah saat suasana jadi tenang. Kamu dan dia sedang di tahap mana? Ceritakan di komentar.")]
V[10]=[
S('Hubungan\nterasa datar?','bored couple phones',"Hubungan terasa datar? Mungkin kalian butuh pengalaman baru."),
S('Eksperimen','couple outdoor adventure',"Arthur Aron dan timnya meminta pasangan melakukan kegiatan bersama."),
S('Baru vs biasa','couple hiking mountain',"Sebagian melakukan kegiatan yang baru dan menantang. Sebagian lagi kegiatan yang biasa saja."),
S('Hasilnya','couple laughing together',"Pasangan yang mencoba hal baru melaporkan kualitas hubungan yang lebih baik setelahnya."),
S('Tidak harus mahal','couple cycling',"Tidak perlu liburan mahal. Coba masak resep asing, lewati jalan baru, atau belajar hal yang sama-sama belum bisa."),
S('Minggu ini','couple painting together',"Kuncinya, lakukan berdua dan benar-benar hadir. Mau coba apa minggu ini? Tulis di komentar.")]
V[11]=[
S('Saat dia\npunya kabar baik','happy woman phone news',"Saat pasanganmu membawa kabar baik, apa reaksimu?"),
S('Bukan cuma\nsaat susah','friends celebrating',"Penelitian Shelly Gable dan timnya menunjukkan bahwa cara menyambut kabar baik juga penting."),
S('Dingin','man looking at phone ignoring',"Ada yang hanya menjawab, oh, bagus, lalu kembali ke ponselnya."),
S('Mematahkan','couple argument',"Ada juga yang langsung mencari sisi buruk, misalnya, nanti kamu jadi makin sibuk."),
S('Hangat','couple excited celebration',"Yang paling menguatkan adalah menyambut dengan antusias, lalu bertanya, bagaimana ceritanya, apa rasanya?"),
S('Praktikkan','couple hugging',"Respons seperti ini berkaitan dengan hubungan yang lebih memuaskan. Kabar baik apa yang ingin kamu ceritakan? Tulis di komentar.")]
V[12]=[
S('Gayamu\nyang mana?','person alone window',"Kenapa ada yang cemas kalau chat lama dibalas, dan ada yang justru menjauh saat didekati?"),
S('Gaya kelekatan','parent holding child hand silhouette',"Psikologi mengenalnya sebagai gaya kelekatan. Hazan dan Shaver memakainya untuk memahami cinta orang dewasa."),
S('Aman','happy relaxed couple',"Gaya aman nyaman untuk dekat, dan tetap tenang saat pasangan butuh waktu sendiri."),
S('Cemas','worried woman phone',"Gaya cemas sering takut ditinggalkan, sehingga butuh banyak kepastian."),
S('Menghindar','man walking alone',"Gaya menghindar merasa tidak nyaman saat terlalu dekat, dan lebih suka mengandalkan diri sendiri."),
S('Bukan cap tetap','sunrise road',"Ini bukan cap seumur hidup. Gaya bisa berubah lewat hubungan yang aman dan usaha sadar. Kamu merasa yang mana? Jawab di komentar.")]
V[13]=[
S('Tanda bahaya\nsaat bertengkar','couple conflict silhouette',"Empat kebiasaan saat bertengkar yang bisa merusak hubungan."),
S('1. Menyerang','angry pointing finger',"Peneliti John Gottman menyebut yang pertama kritik yang menyerang pribadi. Misalnya, kamu memang selalu egois."),
S('2. Meremehkan','woman rolling eyes annoyed',"Kedua, meremehkan. Mengejek, menyindir, atau memutar bola mata."),
S('3. Membela diri','arms crossed man',"Ketiga, langsung membela diri dan melempar balik kesalahan."),
S('4. Membisu','person turned away silent',"Keempat, menutup diri dan membangun tembok, seolah pasangan tidak ada."),
S('Ganti dengan ini','couple talking calmly',"Cobalah bicara tentang perasaanmu, hargai dia, akui bagianmu, dan minta jeda kalau mulai panas. Mana yang ingin kamu ubah? Tulis di komentar.")]
V[14]=[
S('Hal kecil\nyang besar','couple morning coffee',"Lihat deh, burung itu lucu. Kalimat sepele seperti ini ternyata penting."),
S('Ajakan terhubung','woman showing phone to man',"John Gottman menyebutnya ajakan untuk terhubung. Bisa berupa cerita, candaan, atau sentuhan."),
S('Pengamatan','newlywed couple',"Timnya mengamati pasangan pengantin baru, lalu melihat lagi kabar mereka enam tahun kemudian."),
S('Menoleh','couple listening smiling',"Yang masih bersama dulunya menanggapi sekitar 86 persen ajakan pasangannya."),
S('Berpaling','couple ignoring each other phones',"Yang berpisah hanya sekitar 33 persen. Angka ini berasal dari laporan Gottman, bukan rumus pasti."),
S('Mulai hari ini','couple laughing home',"Saat dia memanggil, menoleh sebentar saja sudah berarti. Siapa yang ingin kamu dengarkan hari ini? Tulis di komentar.")]

os.makedirs('out',exist_ok=True); os.makedirs('foto',exist_ok=True)
used=set()
def photo(q,path,credit):
    for query in (q,' '.join(q.split()[:2]),q.split()[0]):
        try:
            u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode({'q':query,'license':'cc0,pdm','category':'photograph','page_size':12,'mature':'false'})
            res=json.loads(get(u))['results']
        except Exception as e:
            print('cari gagal',query,e); time.sleep(20); continue
        for r in res:
            if r['id'] in used or (r.get('width') or 999)<600: continue
            try:
                im=ImageOps.exif_transpose(Image.open(io.BytesIO(get(r['url'],2)))).convert('RGB')
            except Exception: continue
            used.add(r['id']); im.thumbnail((1600,1600)); im.save(path,quality=88)
            credit.append('%s | %s | %s | %s'%(q,r.get('creator'),r.get('license'),r.get('foreign_landing_url')))
            time.sleep(3); return True
    return False
async def speak(text,path):
    c=edge_tts.Communicate(text,'id-ID-ArdiNeural',boundary='WordBoundary'); marks=[]
    with open(path,'wb') as f:
        async for x in c.stream():
            if x['type']=='audio': f.write(x['data'])
            elif x['type']=='WordBoundary': marks.append((x['offset']/1e7,x['text']))
    return marks
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
def align(marks,segs,dur):
    words=[(i,w) for i,s in enumerate(segs) for w in s[2].split()]
    sm=difflib.SequenceMatcher(None,[norm(w) for i,w in words],[norm(m[1]) for m in marks],autojunk=False)
    tm=[None]*len(words)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): tm[a+k]=marks[b+k][0]
    if tm[0] is None: tm[0]=0.0
    if tm[-1] is None: tm[-1]=dur-.4
    known=[i for i,x in enumerate(tm) if x is not None]
    tm=np.interp(range(len(tm)),known,[tm[i] for i in known])
    return [(i,w,float(x)) for (i,w),x in zip(words,tm)]
COLS=[(70,30,70),(16,62,80),(30,45,100),(92,34,56),(24,80,62),(70,45,20)]
def make(job):
    num,al,dur=job; segs=V[num]; T=max(dur+1,61.0)
    cuts=[0]+[max(0,next(x for i,w,x in al if i==k)-.2) for k in range(1,len(segs))]
    BG=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in COLS]
    pics=[]
    for k in range(len(segs)):
        p='foto/%d-%d.jpg'%(num,k)
        pics.append(ImageOps.fit(Image.open(p).convert('RGB'),(1012,880)) if os.path.exists(p) else None)
    mask=Image.new('L',(920,800),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,920,800),40,fill=255)
    lines=[]; cur=[]
    for k,(i,w,x) in enumerate(al):
        cur.append((x,w))
        if len(cur)==4 or (w[-1] in '.?!,' and len(cur)>1) or k==len(al)-1 or al[k+1][0]!=i: lines.append(cur); cur=[]
    def scene(n,t,u):
        d=(cuts[n+1] if n+1<len(cuts) else T)-cuts[n]
        im=BG[(n+num)%6].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)
        y=int(450+90*(1-ease(u/.45)))
        g.rounded_rectangle((100,y+25,1020,y+825),40,fill=(0,0,0,110))
        g.rounded_rectangle((68,y-12,1012,y+812),48,fill=white)
        if pics[n] is not None:
            z=min(1,u/max(d,1)); w,h=int(1012-80*z),int(880-70*z)
            x0=(1012-w)//2+int((n%2*2-1)*12*z); y0=(880-h)//2
            im.paste(pics[n].resize((920,800),Image.BILINEAR,box=(x0,y0,x0+w,y0+h)),(80,y),mask)
            g.rounded_rectangle((110,y+735,360,y+785),22,fill=(0,0,0,150)); g.text((235,y+760),'Foto ilustrasi',font=font(28),fill=white,anchor='mm')
        else: person(im,g,540,y+340,1.6,red,0,math.sin(t*2))
        person(im,g,920,1175-18*abs(math.sin(t*5)),.72,red,0,-1)
        return im
    def at(t):
        n=max(i for i in range(len(cuts)) if cuts[i]<=t); u=t-cuts[n]; im=scene(n,t,u)
        if n and u<.3:
            a=ease(u/.3); prev=scene(n-1,t,t-cuts[n-1]); c=Image.new('RGB',(W,H))
            c.paste(prev,(int(-W*a),0)); c.paste(im,(int(W*(1-a)),0)); im=c
        g=ImageDraw.Draw(im,'RGBA')
        text(g,segs[n][0],270-50*(1-ease(u/.35)),92,Y)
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
    sheet=Image.new('RGB',(270*len(segs),480))
    for k in range(len(segs)):
        end=cuts[k+1] if k+1<len(cuts) else T
        sheet.paste(at(cuts[k]+(end-cuts[k])*.6).resize((270,480)),(k*270,0))
    sheet.save('out/pratinjau-j%d.jpg'%num,quality=80)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','j-%d.mp3'%num,'-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5,apad','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart','out/j-%d.mp4'%num],stdin=subprocess.PIPE)
    for i in range(int(T*F)): p.stdin.write(at(i/F).tobytes())
    p.stdin.close()
    if p.wait()!=0: raise RuntimeError('ffmpeg gagal')
    return (num,round(T,1))
jobs=[]; credit=[]
for num,segs in V.items():
    a='j-%d.mp3'%num
    for attempt in range(8):
        try:
            marks=asyncio.run(speak(' '.join(s[2] for s in segs),a)); break
        except Exception as e:
            print('suara gagal',num,attempt,e)
            if attempt==7: raise
            time.sleep(15*(attempt+1))
    time.sleep(5)
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',a]))
    for k,s in enumerate(segs):
        if not photo(s[1],'foto/%d-%d.jpg'%(num,k),credit): print('tanpa foto',num,k,s[1])
    jobs.append((num,align(marks,segs,dur),dur))
open('out/kredit-foto.txt','w').write('\n'.join(credit))
with multiprocessing.get_context('fork').Pool(4) as pool: print(pool.map(make,jobs))
for n in V: subprocess.run(['git','add','j-%d.mp3'%n,'out/j-%d.mp4'%n,'out/pratinjau-j%d.jpg'%n],check=True)
subprocess.run(['git','add','foto','out/kredit-foto.txt'],check=True)
