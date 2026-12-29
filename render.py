import os,sys
KEY=os.environ.get('PIXABAY_API_KEY')
if not KEY: sys.exit(0)  # langkah Render pertama tanpa kunci
import urllib.request,urllib.parse,json,io,time,subprocess
from PIL import Image,ImageDraw,ImageOps
UA={'User-Agent':'video-edukasi/1.0'}
def get(u,n=3):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except Exception:
            if i==n-1: raise
            time.sleep(10*(i+1))
Q=['couple looking eyes','couple talking','couple holding hands','couple laughing','couple arguing','couple hugging','elderly couple','wedding rings','couple cooking','couple hiking','woman phone','man alone','woman sad window','woman portrait smiling','man portrait','friends cafe','couple cycling','happy celebration','couple bench apart','old photographs','human eye','family holding hands child','couple sunset','thinking person']
os.makedirs('cand',exist_ok=True)
data=[]; log=[]
for k,q in enumerate(Q):
    found=[]
    try:
        u='https://pixabay.com/api/?'+urllib.parse.urlencode({'key':KEY,'q':q,'image_type':'photo','safesearch':'true','per_page':8})
        for h in json.loads(get(u))['hits']:
            c={'url':h['largeImageURL'],'by':h['user'],'lic':'Pixabay','page':h['pageURL']}
            found.append((c,ImageOps.fit(Image.open(io.BytesIO(get(h['webformatURL']))).convert('RGB'),(200,170))))
    except Exception as e:
        log.append('%s GAGAL %s'%(q,type(e).__name__))
    log.append('%s %d'%(q,len(found)))
    os.makedirs('cand/img',exist_ok=True)
    for j,(c,im) in enumerate(found):
        c['file']='cand/img/%d-%d.jpg'%(k,j)
    data.append([c for c,i in found])
    if k%6==0: sheet=Image.new('RGB',(1600,1140),(20,20,20))
    d=ImageDraw.Draw(sheet); y=(k%6)*190
    d.text((5,y+2),'%d %s'%(k,q),fill=(255,255,0))
    for j,(c,im) in enumerate(found):
        sheet.paste(im,(j*200,y+18)); d.rectangle((j*200,y+18,j*200+24,y+34),fill=(0,0,0)); d.text((j*200+6,y+21),str(j),fill=(255,255,0))
    if k%6==5 or k==len(Q)-1: sheet.save('cand/sheet-%d.jpg'%(k//6),quality=75)
    time.sleep(1)
for row in data:
    for c in row:
        try: Image.open(io.BytesIO(get(c['url']))).convert('RGB').save(c['file'],quality=85)
        except Exception: c['file']=None
json.dump(data,open('cand/list.json','w'))
open('cand/log.txt','w').write('\n'.join(log))
for a in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','cand'],['commit','-m','kandidat pixabay'],['push']): subprocess.run(['git']+a,check=True)
