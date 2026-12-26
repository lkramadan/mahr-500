# picture only: each shot to its own file (4 at a time), then join + labels + title
import subprocess,os,re,sys
from concurrent.futures import ThreadPoolExecutor
os.chdir("F:/New Channel/Instgram serise/500"); E="episodes/ep00"; W=sys.argv[1]+"/seg0"; os.makedirs(W,exist_ok=True)
seq=[("A",2.8),("B",6.8),("C0",1.2),("C1",6.5),("m1",.9),("m2",.9),("m3",.9),("m4",.9),("E0",2.45),("p0",1.7),("p1",1.7),("p2",1.25),("E1",1.4),("F",5.2),("G",8.3),("ph",1.6),("H",13.9),("I0",3.1),("J",5),("I1",6.2),("K",6.0)]
src={"A":("a",0),"B":("b",0),"C0":("c",.9,.6),"C1":("c",1.5),"E0":("e",.5),"E1":("e",4.5),"F":("f",.8),"G":("g",.6),"H":("h",0),"I0":("i",0),"J":("j",0),"I1":("i",4.7),"K":("k",.8,4.2)}
zoom="scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='{y}':d=1:s=1080x1920:fps=24"
enc=["-c:v","libx264","-crf","12","-preset","veryfast","-threads","3"]
def seg(a):
    n,d=a; fr=round(d*24); tail="setsar=1,format=yuv420p"
    if n in src:
        s=src[n]; vf="setpts=PTS-STARTPTS,fps=24,"
        inp=["-ss",str(s[1])]
        if len(s)>2: inp+=["-t",str(s[2])]; vf+="tpad=stop_mode=clone:stop_duration=3,"
        else: vf+="tpad=stop_mode=clone:stop_duration=0.2,"
        inp+=["-i",f"{E}/videos/takes/{s[0]}.mp4"]; vf+="scale=1080:1920,"+tail
    else:
        i=int(n[1]) if n!="ph" else 0
        img={"m":f"d_month{i}","p":f"post_{i}"}[n[0]] if n!="ph" else "phone_photo"
        inp=["-loop","1","-framerate","24","-i",f"{E}/images/{img}.png"]
        if n=="ph": vf=zoom.format(z="1+0.6*pow(min(on/26,1),2)",y="(ih-ih/zoom)*0.42")
        elif n[0]=="m": vf=zoom.format(z=f"{1+.03*(i-1):.2f}+0.0015*on",y="ih/2-(ih/zoom/2)")
        else: vf="scale=1080:1920"
        vf+=","+tail
    subprocess.run(["ffmpeg","-v","error","-y"]+inp+["-an","-vf",vf,"-frames:v",str(fr)]+enc+[f"{W}/{n}.mp4"],check=True,timeout=200)
with ThreadPoolExecutor(4) as p: list(p.map(seg,seq))
T={};t=0
for n,d in seq: T[n]=t; t+=round(d*24)/24
END=t; open(W+"/l.txt","w").write("".join(f"file '{n}.mp4'\n" for n,_ in seq))
TIT=T["K"]+2.55
ov=[("label_firas",T["C0"]+.95,T["C1"]+3.25),("label_hamza",T["C1"]+3.4,T["m1"]-.02),("label_umm_fayez",T["H"]+.05,T["H"]+1.55),("label_umm_raed",T["H"]+1.75,T["H"]+6.1),("label_abu_fayez",T["I0"]+.5,T["J"]-.02)]+[(f"month_{i}",T[f"m{i}"]-.01,T[f"m{i}"]+.89) for i in range(1,5)]
inp=[];f="";c="0:v"
for k,(n,a,b) in enumerate(ov,1):
    inp+=["-i",f"{E}/images/{n}.png"]; f+=f"[{c}][{k}:v]overlay=enable='between(t,{a:.3f},{b:.3f})'[v{k}];"; c=f"v{k}"
k=len(ov)+1; inp+=["-loop","1","-framerate","24","-t","4","-i",f"{E}/images/title_end.png"]
f+=f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,setpts=PTS+{TIT:.3f}/TB[tt];[{c}][tt]overlay=eof_action=repeat:enable='gte(t,{TIT:.3f})',fade=t=out:st={END-.4:.3f}:d=0.4,format=yuv420p[v]"
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",W+"/l.txt"]+inp+["-filter_complex",f,"-map","[v]","-t",f"{END:.3f}","-c:v","libx264","-crf","17","-preset","fast",sys.argv[1]+"/ep00_v.mp4"],check=True,timeout=280)
print("END",END)
