import os,sys
if not os.environ.get('PIXABAY_API_KEY'): sys.exit(0)  # langkah Render pertama tanpa kunci
import urllib.request,time,json,shutil,subprocess
u='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/abaf86fcda5e039fc483778fb9cc97968c2f5d71/render.py'
for i in range(4):
    try: eng=urllib.request.urlopen(u).read().decode(); break
    except Exception:
        if i==3: raise
        time.sleep(10)
head,tail=eng.split('\njobs=[]; credit=[]')
exec(head)
# foto pilihan: baris kandidat.kolom untuk tiap adegan
P={6:'0.2 1.3 13.5 20.1 18.6 2.3',
7:'13.3 19.0 15.7 23.2 1.0 15.1',
8:'22.0 22.4 1.5 22.3 7.5 6.0',
9:'18.2 3.6 16.0 8.0 6.5 6.7',
10:'18.7 9.2 9.4 3.1 16.2 8.6',
11:'10.7 17.0 10.0 12.2 3.3 5.6',
12:'12.7 21.2 5.3 12.1 11.0 9.3',
13:'14.1 1.1 1.2 14.6 11.5 1.3',
14:'2.2 10.6 7.5 1.5 15.6 3.2'}
cand=json.load(open('cand/list.json'))
def photo(q,path,credit):
    num,k=map(int,os.path.basename(path)[:-4].split('-'))
    r,c=map(int,P[num].split()[k].split('.'))
    item=cand[r][c]
    shutil.copy(item['file'],path)
    credit.append('%d-%d | %s | Pixabay | %s'%(num,k,item['by'],item['page']))
    return True
exec('jobs=[]; credit=[]'+tail)
shutil.copy('out/j-6.mp4','out/video-terbaru.mp4')
for a in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','out/video-terbaru.mp4'],['commit','-m','render foto pixabay'],['push']): subprocess.run(['git']+a,check=True)
