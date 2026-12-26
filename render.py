import subprocess,sys,os
subprocess.run([sys.executable,'-m','pip','install','--break-system-packages','edge-tts'],check=True)
text="""Malu karena salah kostum? Tenang dulu.
Dalam sebuah eksperimen, mahasiswa memakai kaus yang menurutnya memalukan, lalu masuk ke ruangan berisi orang.
Mereka mengira, sekitar lima puluh persen orang akan ingat gambar di kausnya.
Nyatanya, cuma sekitar dua puluh lima persen.
Ini namanya spotlight effect. Kita merasa lebih disorot, daripada kenyataannya.
Kamu pernah merasa begini? Ceritain di komentar."""
os.makedirs('out',exist_ok=True)
for name,voice in [('pria','id-ID-ArdiNeural'),('wanita','id-ID-GadisNeural')]:
    out='out/contoh-suara-%s.mp3'%name
    subprocess.run([sys.executable,'-m','edge_tts','--voice',voice,'--rate=+5%','--text',text,'--write-media',out],check=True)
    subprocess.run(['git','add',out],check=True)
