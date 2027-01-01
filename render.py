import os,sys
if not os.environ.get('PIXABAY_API_KEY'): sys.exit(0)  # langkah Render pertama tanpa kunci
import urllib.request,time,json,subprocess
u='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/446a4afcd18956020f05ec3ebd82b36fd7b36eb7/render.py'
for i in range(4):
    try: src=urllib.request.urlopen(u).read().decode(); break
    except Exception:
        if i==3: raise
        time.sleep(10)
# latar sendiri untuk tiap video lama
TEMA={2:((0,130,110),(6,40,54),'cincin'),3:((170,60,130),(40,14,60),'konfeti'),5:((235,160,90),(70,40,90),'awan')}
def latar(num,W,H):
    a,b,m=TEMA[num]; k=np.linspace(0,1,H)[:,None,None]
    return Image.fromarray(np.repeat(np.array(a)*(1-k)+np.array(b)*k,W,1).astype(np.uint8))
def motif(g,t,num):
    m=TEMA[num][2]
    if m=='cincin':
        for i in range(9):
            r=(i*150+t*60)%1350+20; g.ellipse((540-r,880-r,540+r,880+r),outline=(255,255,255,45),width=6)
    elif m=='konfeti':
        cs=[(255,214,80),(120,200,255),(255,140,170),(150,230,150)]
        for i in range(70):
            x=(i*367)%1080+18*math.sin(t*2+i); y=(t*(60+i%5*25)+i*197)%1980-30
            g.rounded_rectangle((x,y,x+14+i%3*6,y+24),5,fill=cs[i%4]+(110,))
    else:
        for i in range(9):
            x=(i*330+t*(18+i%3*9))%1500-200; y=140+(i*227)%1650
            for dx,dy,r in [(0,0,60),(60,-28,75),(130,0,55),(65,12,70)]: g.ellipse((x+dx-r,y+dy-r,x+dx+r,y+dy+r),fill=(255,255,255,22))
# foto untuk adegan ganjil: baris.kolom kandidat
P={2:'15.1 15.7 19.4 23.0 15.4',3:'1.3 16.2 3.3 21.1 18.7',5:'23.2 19.6 1.5 18.2 6.7'}
cand=json.load(open('cand/list.json'))
def foto(im,g,t,u,d,num,n):
    r,c=map(int,P[num].split()[n//2].split('.'))
    p=Image.open(cand[r][c]['file']).convert('RGB')
    z=1.0+.12*min(1,u/max(d,.1)); k=max(920/p.width,780/p.height)*z
    a=p.resize((int(p.width*k)+1,int(p.height*k)+1),Image.BILINEAR)
    x=(a.width-920)//2; y0=(a.height-780)//2; y=int(470+60*(1-ease(u/.5)))
    mask=Image.new('L',(920,780),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,919,779),46,fill=255)
    g.rounded_rectangle((96,y+24,1024,y+812),54,fill=(0,0,0,100)); g.rounded_rectangle((70,y-10,1010,y+790),54,fill=(255,255,255))
    im.paste(a.crop((x,y0,x+920,y0+780)),(80,y),mask)
    g.rounded_rectangle((100,y+20,350,y+72),24,fill=(0,0,0,140)); g.text((225,y+46),'Foto ilustrasi',font=font(26),fill=(255,255,255),anchor='mm')
    person(im,g,930 if n%4==1 else 150,1215+8*math.sin(t*6),.55,(230,80,90),0,-1 if n%4==1 else 1)
a="im=BG[(n+num)%6].copy(); g=ImageDraw.Draw(im,'RGBA'); floor(g,t)\n        vis(im,g,t,u,d,arg); return im"
b="im=latar(num,W,H); g=ImageDraw.Draw(im,'RGBA'); motif(g,t,num)\n        if n%2: foto(im,g,t,u,d,num,n)\n        else: vis(im,g,t,u,d,arg)\n        return im"
loop="for num,(u,segs) in enumerate(zip(URLS,V),1):\n"
assert a in src and loop in src
src=src.replace(a,b).replace(loop,loop+"    if num not in TEMA: continue\n")
exec(src)
for c in (['config','user.name','github-actions'],['config','user.email','github-actions@users.noreply.github.com'],['add','out'],['commit','-m','render seragam'],['push']): subprocess.run(['git']+c,check=True)
