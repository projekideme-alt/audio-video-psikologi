import urllib.request,time
def fetch():
    u='https://raw.githubusercontent.com/projekideme-alt/audio-video-psikologi/446a4afcd18956020f05ec3ebd82b36fd7b36eb7/render.py'
    for i in range(4):
        try: return urllib.request.urlopen(u).read().decode()
        except Exception:
            if i==3: raise
            time.sleep(10)
src=fetch()
exec(src.split('\nV=[]')[0])
P='https://elevenlabsusercontent.com/database/workspace/030a8a7b7f5b48958d329fd10eaf2690/content_generation/'
Q='/content.mp3?Expires=1798455600&KeyName=assets-cdn-key-1&Signature='
URLS=[P+'kJuQbBQkOnNhcimZHqi9/Yuhb0T07D3v7Hin27JRj'+Q+'r0dcRgi0XcAKNadjgH8LNt8yia8=',
P+'p7Fp6E6LQHWXWldmR9Jy/Si8uOZZIjU2w0raPeGhW'+Q+'yo6GBf-h2d6i5mKQwS3MtDoVLF0=',
P+'9yITR6EeuSGtIcyiTDs7/ybyXltjAamBo2jgfoiQO'+Q+'qjdpwjoAzdqC3TDUTglzfmykJUE=',
P+'1cxn6SpYfxVfs660TU1u/lfdnR0CtgLyZ2RPyzrX4'+Q+'HgGc2Sg2vrNkbczZFE0lcQHGXiM=']
def S(title,vis,arg,text): return (title,vis,arg,text)
V=[[
S('Satu sifat baik',v_love,'Wah, baik banget',"Satu sifat baik bisa membuat semuanya terlihat baik."),
S('Dosen yang sama',v_venn,('Hangat','Dingin','Orangnya sama'),"Dalam sebuah eksperimen, mahasiswa menonton dosen yang sama. Ada yang melihatnya bersikap hangat, ada yang melihatnya dingin."),
S('Penilaiannya beda',v_bars,[(50,'Disukai','Hangat'),(22,'Kurang','Dingin')],"Yang melihat sisi hangat juga menilai penampilan dan logatnya lebih menyenangkan."),
S('Halo Effect',v_cards,['Satu kesan','Bukan seluruh orangnya','Pisahkan dulu'],"Ini disebut halo effect. Sebelum menilai orang, pisahkan satu kesan dari yang lain.")],[
S('Makin bingung?',v_big,('???','Terlalu banyak pilihan',-1),"Makin banyak pilihan, makin bingung?"),
S('24 lawan 6',v_bars,[(48,'24 rasa','Meja penuh'),(12,'6 rasa','Meja kecil')],"Di sebuah toko, peneliti memajang 24 rasa selai, lalu di waktu lain hanya 6 rasa."),
S('Yang membeli',v_bars,[(3,'3%','24 rasa'),(30,'30%','6 rasa')],"Meja yang penuh lebih ramai. Tapi yang membeli jauh lebih banyak saat pilihannya cuma 6."),
S('Kelebihan Pilihan',v_cards,['Tidak selalu terjadi','Kalau bingung...','Kecilkan pilihanmu'],"Ini disebut kelebihan pilihan. Tidak selalu terjadi, tapi kalau bingung, kecilkan dulu pilihanmu.")],[
S('Kenapa sakit?',v_big,('-1','Kehilangan vs mendapat',-1),"Kenapa kehilangan terasa lebih sakit daripada senangnya mendapat?"),
S('Sebuah mug',v_meet,'Mau dijual?',"Dalam eksperimen, sebagian orang diberi mug. Lalu mereka ditanya, mau dijual berapa?"),
S('Harganya 2x',v_bars,[(50,'2x','Pemilik'),(25,'1x','Pembeli')],"Pemilik mug meminta harga sekitar dua kali lipat dari yang mau dibayar orang lain."),
S('Takut rugi',v_cards,['Menghindari rugi','Mau melepas?','Apa akan beli lagi?'],"Ini kaitannya dengan kecenderungan menghindari rugi. Sebelum menolak melepas sesuatu, tanya, apa kamu akan membelinya lagi?")],[
S('Ikut orang banyak?',v_pair,(['Jawabnya B','B!','Hmm... B?'],False),"Pernah ikut jawaban orang banyak, padahal ragu?"),
S('Eksperimen Asch',v_big,('A B C','Garis mana yang sama?',0),"Dalam eksperimen Solomon Asch, peserta diminta mencocokkan panjang garis. Jawabannya sangat jelas."),
S('Sengaja salah',v_seats,'Semua jawab salah',"Tapi orang lain di ruangan sengaja menjawab salah."),
S('3 dari 4',v_bars,[(54,'±75%','Pernah ikut'),(18,'±25%','Tidak pernah')],"Sekitar 3 dari 4 peserta pernah ikut salah, setidaknya sekali."),
S('Konformitas',v_end,('Aku pernah!','Takut beda','Berani jujur'),"Ini disebut konformitas. Kalau kamu yakin, satu suara jujur tetap berharga.")]]
tail='BGC='+src.split('\nBGC=')[1]
tail=tail.replace('jan-','des-').replace('max(dur+.8,61.0)','dur+1.2').replace('range(1,6)','range(1,5)')
exec(tail)
