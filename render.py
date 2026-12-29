import urllib.request,urllib.parse,json,io,time,os,subprocess
from PIL import Image,ImageDraw,ImageOps
UA={'User-Agent':'video-edukasi/1.0 (https://github.com/projekideme-alt/audio-video-psikologi)'}
def get(u,n=3):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except Exception:
            if i==n-1: raise
            time.sleep(10*(i+1))
Q=['couple looking eyes','couple talking','couple holding hands','couple laughing','couple arguing','couple hugging','elderly couple','wedding rings','couple cooking','couple hiking','woman phone','man alone','woman sad window','woman portrait smiling','man portrait','friends cafe','couple cycling','happy celebration','couple bench apart','old photographs','human eye','family holding hands child','couple sunset','thinking person']
def openverse(q):
    u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode({'q':q,'license':'cc0,pdm','source':'stocksnap,rawpixel,flickr','page_size':12,'mature':'false'})
    return [{'thumb':r.get('thumbnail') or r['url'],'url':r['url'],'by':r.get('creator'),'lic':r.get('license'),'page':r.get('foreign_landing_url')} for r in json.loads(get(u))['results']]
def commons(q):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','generator':'search','gsrsearch':'filetype:bitmap '+q,'gsrnamespace':6,'gsrlimit':30,'prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':960,'format':'json'})
    out=[]
    for p in sorted(json.loads(get(u)).get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',0)):
        i=p['imageinfo'][0]; m=i.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
        if i.get('width',0)>=900 and (lic.startswith('CC0') or lic.startswith('Public domain')):
            out.append({'thumb':i['thumburl'],'url':i['thumburl'],'by':m.get('Artist',{}).get('value','')[:80],'lic':lic,'page':i['descriptionurl']})
    return out
os.makedirs('cand',exist_ok=True)
data=[]; log=[]
for k,q in enumerate(Q):
    found=[]
    for name,f in (('openverse',openverse),('commons',commons)):
        if len(found)>=8: break
        try:
            r=f(q); log.append('%s %s %d'%(name,q,len(r)))
        except Exception as e:
            r=[]; log.append('%s %s GAGAL %s'%(name,q,e))
        for c in r:
            if len(found)>=8: break
            try:
                im=Image.open(io.BytesIO(get(c['thumb'],2))).convert('RGB')
            except Exception as e:
                log.append('unduh gagal %s'%e); continue
            found.append((c,ImageOps.fit(im,(200,170)))); time.sleep(1)
        time.sleep(3)
    data.append([c for c,i in found])
    if k%6==0: sheet=Image.new('RGB',(1600,1140),(20,20,20))
    d=ImageDraw.Draw(sheet); y=(k%6)*190
    d.text((5,y+2),'%d %s'%(k,q),fill=(255,255,0))
    for j,(c,im) in enumerate(found):
        sheet.paste(im,(j*200,y+18)); d.rectangle((j*200,y+18,j*200+24,y+34),fill=(0,0,0)); d.text((j*200+6,y+21),str(j),fill=(255,255,0))
    if k%6==5 or k==len(Q)-1: sheet.save('cand/sheet-%d.jpg'%(k//6),quality=75)
json.dump(data,open('cand/list.json','w'))
open('cand/log.txt','w').write('\n'.join(log))
subprocess.run(['git','add','cand'],check=True)
