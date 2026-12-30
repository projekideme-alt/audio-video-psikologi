import os,sys
if not os.environ.get('PIXABAY_API_KEY'): sys.exit(0)  # langkah Render pertama tanpa kunci
import urllib.request,time,json,shutil,subprocess
def fetch(sha):
    u='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/%s/render.py'%sha
    for i in range(4):
        try: return urllib.request.urlopen(u).read().decode()
        except Exception:
            if i==3: raise
            time.sleep(10)
eng=fetch('abaf86fcda5e039fc483778fb9cc97968c2f5d71')
lib=fetch('446a4afcd18956020f05ec3ebd82b36fd7b36eb7')
old="floor(g,t)\n        y=int(450+90"
assert old in eng
eng=eng.replace(old,"floor(g,t)\n        if n%2==0:\n            vis,arg=D3[num][n//2]; L[vis](im,g,t,u,d,arg); return im\n        y=int(450+90")
# latar berbeda untuk tiap video: (warna atas, warna bawah, motif)
TEMA=[((28,22,74),(8,8,30),'bintang'),((0,110,130),(4,38,66),'gelembung'),((150,50,70),(50,14,44),'hati'),((225,110,60),(80,30,70),'sinar'),((30,120,80),(8,44,40),'bukit'),((60,60,140),(16,16,48),'kota'),((20,90,170),(10,30,80),'ombak'),((120,70,30),(44,22,14),'garis'),((110,40,130),(30,10,54),'lantai')]
def latar(num,W,H):
    a,b,m=TEMA[(num-6)%len(TEMA)]
    k=np.linspace(0,1,H)[:,None,None]
    return Image.fromarray(np.repeat(np.array(a)*(1-k)+np.array(b)*k,W,1).astype(np.uint8))
def motif(g,t,num):
    m=TEMA[(num-6)%len(TEMA)][2]; w=(255,255,255)
    if m=='lantai': floor(g,t); return
    if m=='bintang':
        for i in range(90):
            x=(i*397)%1080; y=(i*733)%1900; r=2+i%4; s=int(90+80*math.sin(t*2+i)); g.ellipse((x-r,y-r,x+r,y+r),fill=w+(s,))
    elif m=='gelembung':
        for i in range(22):
            x=(i*271)%1080+20*math.sin(t+i); y=1980-((t*(40+i%5*18)+i*191)%2060); r=18+(i*13)%60; g.ellipse((x-r,y-r,x+r,y+r),outline=w+(70,),width=4)
    elif m=='hati':
        for i in range(20):
            x=(i*307)%1080; y=1980-((t*55+i*223)%2060); r=14+(i*11)%34
            g.ellipse((x-r,y-r,x,y),fill=(255,150,170,60)); g.ellipse((x,y-r,x+r,y),fill=(255,150,170,60)); g.polygon([(x-r,y-r*.45),(x+r,y-r*.45),(x,y+r)],fill=(255,150,170,60))
    elif m=='sinar':
        for i in range(14):
            a=t*.12+i*math.tau/14; g.polygon([(540,860),(540+1900*math.cos(a),860+1900*math.sin(a)),(540+1900*math.cos(a+.2),860+1900*math.sin(a+.2))],fill=(255,220,150,34))
    elif m=='bukit':
        for j,(base,col) in enumerate([(1330,(60,160,100,150)),(1480,(30,110,70,190)),(1650,(14,70,46,230))]):
            g.polygon([(x,base+70*math.sin(x/(190-30*j)+j*2+t*.15)) for x in range(0,1101,40)]+[(1100,1920),(0,1920)],fill=col)
    elif m=='kota':
        for i in range(12):
            x=i*94; top=1260+(i*149)%330; g.rectangle((x,top,x+80,1920),fill=(12,12,34,220))
            for q in range(int((1900-top)/70)):
                if (i+q)%3: g.rectangle((x+18,top+20+q*70,x+34,top+44+q*70),fill=(255,220,120,int(90+60*math.sin(t+i+q))))
    elif m=='ombak':
        for j in range(7):
            y=1150+j*110; g.line([(x,y+32*math.sin(x/90+t*2+j)) for x in range(0,1101,30)],fill=w+(55,),width=8)
    else:
        for i in range(-20,22):
            x=i*140+(t*40)%140; g.line((x,0,x+1100,1920),fill=(255,210,150,34),width=38)
old_bg="BG=[Image.fromarray(np.clip(np.repeat(np.array(c)*np.linspace(1.35,.55,H)[:,None,None],W,1),0,255).astype(np.uint8)) for c in COLS]"
old_im="im=BG[(n+num)%6].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)"
assert old_bg in eng and old_im in eng
eng=eng.replace(old_bg,'BG=latar(num,W,H)').replace(old_im,"im=BG.copy(); g=ImageDraw.Draw(im,'RGBA'); motif(g,t,num)")
head,tail=eng.split('\njobs=[]; credit=[]')
exec(head)
L=dict(globals())
a=lib.index('\nred=(230'); exec(lib[a:lib.index('\nE=',a)],L)
a=lib.index('\ndef label('); exec(lib[a:lib.index('\nV=[]',a)],L)
# adegan karakter 3D (bergantian dengan foto): 3 per video
D3={
6:[('v_love','2 menit, tanpa bicara'),('v_bars',[(50,'Lebih','Saling tatap'),(28,'Kurang','Tidak tatap')]),('v_big',('STOP','Kalau tidak nyaman',-1))],
7:[('v_big',('?','Menarik = baik?',0)),('v_cards',['Lebih ramah?','Lebih bahagia?','Hidup lebih baik?']),('v_love','Lagi naksir...')],
8:[('v_big',('Cinta?','Bukan cuma deg-degan',0)),('v_pair',(['Aku percaya kamu','Cerita saja','Aku dengarkan'],True)),('v_cards',['Tetap memilih','Tetap menjaga','Saat biasa saja pun'])],
9:[('v_big',('...','Debarannya ke mana?',-1)),('v_love','Kepikiran terus'),('v_venn',('Gelora','Sahabat','Bisa terus tumbuh'))],
10:[('v_big',('Zzz','Itu-itu saja',-1)),('v_venn',('Baru','Biasa','Mana yang lebih seru?')),('v_cards',['Resep asing','Jalan baru','Belajar bareng'])],
11:[('v_pair',(['Aku ada kabar baik!','Apa itu?'],False)),('v_pair',(['Aku diterima!','Oh, bagus.'],False)),('v_pair',(['Ceritakan!','Gimana rasanya?','Aku ikut senang!'],True))],
12:[('v_pair',(['Kok belum dibalas?','Jangan terlalu dekat'],False)),('v_love','Tenang dan dekat'),('v_big',('<->','Menjaga jarak',0))],
13:[('v_cards',['Menyerang','Meremehkan','Membela diri','Membisu']),('v_pair',(['Ah, kamu lagi...','Kok diejek?'],False)),('v_big',('...','Tembok diam',-1))],
14:[('v_pair',(['Lihat deh, burung itu!','Wah, lucu!'],True)),('v_love','Pengantin baru'),('v_bars',[(56,'86%','Bertahan'),(22,'33%','Berpisah')])]}
cand=json.load(open('cand/list.json'))
P={6:'0.2 1.3 13.5 20.1 18.6 2.3',7:'13.3 19.0 15.7 23.2 1.0 15.1',8:'22.0 22.4 1.5 22.3 7.5 6.0',
9:'18.2 3.6 16.0 8.0 6.5 6.7',10:'18.7 9.2 9.4 3.1 16.2 8.6',11:'10.7 17.0 10.0 12.2 3.3 5.6',
12:'12.7 21.2 5.3 12.1 11.0 9.3',13:'14.1 1.1 1.2 14.6 11.5 1.3',14:'2.2 10.6 7.5 1.5 15.6 3.2'}
def photo(q,path,credit):
    num,k=map(int,os.path.basename(path)[:-4].split('-'))
    r,c=map(int,P[num].split()[k].split('.'))
    item=cand[r][c]
    shutil.copy(item['file'],path)
    if k%2: credit.append('%d-%d | %s | Pixabay | %s'%(num,k,item['by'],item['page']))
    return True
exec('jobs=[]; credit=[]'+tail)
shutil.copy('out/j-6.mp4','out/video-terbaru.mp4')
for a in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','out/video-terbaru.mp4'],['commit','-m','render selang-seling'],['push']): subprocess.run(['git']+a,check=True)
