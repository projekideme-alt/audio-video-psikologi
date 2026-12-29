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
