# sound only: run after build_video_ep00.py, writes the finished episode
import subprocess,os,sys
os.chdir("F:/New Channel/Instgram serise/500"); S=sys.argv[1]; E="episodes/ep00"; V=E+"/videos/takes/"; I=E+"/images/"; X="audio/ep00/sfx/"
fr=lambda d:round(d*24)/24
# clip lengths in order -> start times
seq=[("A",2.8),("B",6.8),("C0",1.2),("C1",6.5),("m1",.9),("m2",.9),("m3",.9),("m4",.9),("E0",2.45),("p0",1.7),("p1",1.7),("p2",1.25),("E1",1.4),("F",5.2),("G",8.3),("ph",1.6),("H",13.9),("I0",3.1),("J",5),("I1",6.2),("K",6.0)]
T={};t=0
# measured lengths: frames kept by trim = ceil differences; derive exactly from rounding of trim points
for n,d in seq: T[n]=t; t+=fr(d)
END=t; print({k:round(v,2) for k,v in T.items()},"end",round(END,2))
inp=[]
n=0; au=[]; voice=[]; other=[]
def add(path,at,flt="",grp=other,lead=None):
    global n
    inp.extend(["-i",path]); ms=int(round(at*1000)); l=f"x{n}"
    au.append(f"[{n}:a]{flt+',' if flt else ''}asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={ms}|{ms}[{l}]"); grp.append(f"[{l}]"); n+=1
N=lambda i:f"{S}/n0/n{i}.wav"; q="atempo=1.1"
z=T["B"]+2.25
nar=[(1,T["B"]+5.1),(2,T["C0"]+.95),(3,T["C1"]+3.35),(4,T["m1"]+.02),(5,T["E0"]+.02),(6,T["p1"]-.02),(7,T["E1"]+1.1),(8,T["ph"]+.05),(9,T["H"]+1.6),(10,T["I0"]+.1),(11,T["J"]+1.4)]
for i,a in nar: add(N(i),a,q,voice)
add("audio/ep00/sync_b.mp3",T["B"],"atrim=0:6.8",voice); add("audio/ep00/sync_g.mp3",T["G"],"atrim=0.6:8.9",voice)
add("audio/ep00/sync_h.mp3",T["H"],"atrim=0:13.9",voice); add("audio/ep00/sync_i.mp3",T["I1"],"atrim=4.7:10.9",voice)
add(f"{S}/n0/bride.wav",T["H"]+6.4,"highpass=f=450,lowpass=f=3200,volume=3dB",voice)
def dur(a,b,off,vol,fd=.15): return f"atrim={off}:{off+b-a:.3f},asetpts=PTS-STARTPTS,volume={vol}dB,afade=t=in:d={fd},afade=t=out:st={b-a-fd:.3f}:d={fd}"
add(X+"zaffa.mp3",0,f"atrim=0:{z:.3f},asetpts=PTS-STARTPTS,volume='if(lt(t,{T['B']:.2f}),0.8,0.28)':eval=frame,afade=t=out:st={z-.04:.3f}:d=0.04")
add(V+"a.mp4",0,"atrim=0:2.8,volume=-4dB,afade=t=out:st=2.6:d=0.2"); add(X+"ululation.mp3",.35,"volume=-13dB,atrim=0:2.4,afade=t=out:st=2.0:d=0.4")
add(X+"scratch.mp3",z-.12,"volume=-12dB")
add(X+"shop_tone.mp3",z,dur(z,T["G"],10,4)); add(X+"room_tone.mp3",T["G"],dur(T["G"],T["I0"],10,10))
for a,b in [("I0","J"),("I1","K")]: add(X+"car_drive.mp3",T[a],dur(T[a],T[b],30,-8))
add(V+"j.mp4",T["J"],"atrim=0:5,volume=JVdB,afade=t=out:st=4.8:d=0.2")
add(X+"creak.mp3",T["C1"]+3.2,"volume=-10dB")
for i in range(1,5): add(X+"shutter.mp3",T[f"m{i}"],"volume=-9dB")
for p in ("p1","p2"): add(X+"marker.mp3",T[p]+.05,"atrim=2.1:2.6,volume=-8dB")
add(X+"cup_saucer.mp3",T["G"]+.9,"volume=-10dB"); add(X+"page_turn.mp3",T["H"]+9.7,"volume=-8dB"); add(X+"page_turn.mp3",T["H"]+10.6,"volume=-10dB")
add(X+"horns.mp3",T["K"]-.75,"volume=17dB,afade=t=out:st=4.3:d=0.7"); add(V+"k.mp4",T["K"],"atrim=0.8:5,volume=-3dB,afade=t=out:st=3.6:d=0.6"); add(X+"ululation.mp3",T["K"]+.5,"volume=-9dB,afade=t=out:st=2.6:d=0.4")
m0=T["B"]+4.9
inp+=["-stream_loop","1","-i","FINAL/series_theme.mp3"]; ms=int(m0*1000)
mu=f"[{n}:a]atrim=0:{END-m0:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,volume='if(lt(t,{T['K']-m0:.2f}),0.25,0.4)':eval=frame,afade=t=in:d=0.4,afade=t=out:st={END-m0-1.2:.3f}:d=1.2,adelay={ms}|{ms}[mu]"
A=";\n".join(au)+f";\n{''.join(voice)}amix=inputs={len(voice)}:duration=longest:normalize=0,apad=whole_dur={END:.3f},asplit=2[vo][key];\n{mu};\n[mu][key]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=500[mud];\n[vo][mud]{''.join(other)}amix=inputs={len(other)+2}:duration=first:normalize=0,alimiter=limit=0.9:level=false,atrim=0:{END:.3f}[a]"
A=A.replace("JVdB","-2dB"); open(E+"/mix_audio_resolved.txt","w",encoding="utf-8").write(A)
W=S+"/ep00_mix.wav"
subprocess.run(["ffmpeg","-v","error","-y"]+inp+["-/filter_complex",E+"/mix_audio_resolved.txt","-map","[a]","-t",f"{END:.3f}","-ar","48000","-ac","2",W],check=True,timeout=120)
subprocess.run(["ffmpeg","-v","error","-y","-i",S+"/ep00_v.mp4","-i",W,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",E+"/videos/final_v1/ep00_full_v1.mp4"],check=True,timeout=60)
