import subprocess,sys,os,numpy as np
os.chdir(sys.argv[1]); S=sys.argv[2]
SR=16000; HOP=160; WIN=400
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)
def melfb(n=26):
    f=np.linspace(0,SR/2,WIN//2+1); mel=lambda x:2595*np.log10(1+x/700); imel=lambda m:700*(10**(m/2595)-1)
    pts=imel(np.linspace(mel(80),mel(7600),n+2)); fb=np.zeros((n,len(f)))
    for i in range(n):
        l,c,r=pts[i:i+3]; fb[i]=np.clip(np.minimum((f-l)/(c-l),(r-f)/(r-c)),0,None)
    return fb
FB=melfb(); 
def dct(n,k=13):
    i=np.arange(n); return np.cos(np.pi/n*(i[None,:]+0.5)*np.arange(k)[:,None])
D=dct(26)
def feats(x):
    n=1+max(0,(len(x)-WIN)//HOP); fr=np.stack([x[i*HOP:i*HOP+WIN]*np.hanning(WIN) for i in range(n)])
    P=np.abs(np.fft.rfft(fr,axis=1))**2; lm=np.log(P@FB.T+1e-9); c=lm@D.T
    e=10*np.log10((fr**2).mean(1)+1e-10)
    c=(c-c.mean(0))/(c.std(0)+1e-6); de=np.gradient(e); 
    return np.column_stack([c[:,1:],(e-e.mean())/(e.std()+1e-6)*2,de/(de.std()+1e-6)]),e
def onset(x,t0,t1,thr=-32):
    a=int(t0*SR); seg=x[a:int(t1*SR)]; n=len(seg)//HOP
    e=np.array([10*np.log10((seg[i*HOP:i*HOP+WIN]**2).mean()+1e-10) for i in range(max(n-2,1))])
    idx=np.where(e>thr)[0]
    if len(idx)==0: return t0,t1
    return t0+idx[0]*HOP/SR, t0+(idx[-1]+2)*HOP/SR
def dtw(A,B):
    n,m=len(A),len(B); C=np.sqrt(((A[:,None,:]-B[None,:,:])**2).sum(2))
    band=max(int(0.35*max(n,m)),abs(n-m)+10)
    Dm=np.full((n+1,m+1),np.inf); Dm[0,0]=0
    for i in range(1,n+1):
        jc=int(i*m/n); lo=max(1,jc-band); hi=min(m,jc+band)
        for j in range(lo,hi+1):
            Dm[i,j]=C[i-1,j-1]+min(Dm[i-1,j-1],Dm[i-1,j]+0.3*C[i-1,j-1],Dm[i,j-1]+0.3*C[i-1,j-1])
    i,j,p=n,m,[(n-1,m-1)]
    while i>1 or j>1:
        opts=[(Dm[i-1,j-1],i-1,j-1),(Dm[i-1,j],i-1,j),(Dm[i,j-1],i,j-1)]
        _,i,j=min(opts); p.append((max(i-1,0),max(j-1,0)))
    return p[::-1]
# usage: dsync.py ROOT SCRATCH plan.json
# plan: {"video":wav16k,"dur":s,"out":mp3,"vthr":-31,"P":[[line, ours0, ours1, vid0, vid1],...],"R":[[line, ours0, ours1, start],...]}
# P = stretched onto the video's own speech, R = placed as recorded. Lines are our clean recordings.
import json
J=json.load(open(sys.argv[3],encoding="utf-8")); V=load(J["video"]); STEP=0.22; LO,HI=0.72,1.6
P=J["P"]; R=J.get("R",[]); files=[]
for r in P+R:
    if r[0] not in files: files.append(r[0])
flt=[];lab=[];k=0;prev=0;C={f:load(f) for f in files}
def add(f,x0,x1,tempo,st,fade=0.006):
    global k
    out=(x1-x0)/tempo; ms=int(round(st*1000))
    flt.append(f"[{files.index(f)+1}:a]atrim={x0:.3f}:{x1:.3f},asetpts=PTS-STARTPTS,atempo={tempo:.4f},afade=t=in:d={fade},afade=t=out:st={max(out-fade,0):.3f}:d={fade},adelay={ms}[p{k}]"); lab.append(f"[p{k}]"); k+=1
    return out
for f,a,b,c,d in P:
    xo=C[f]; b=min(b,len(xo)/SR)
    a2,b2=onset(xo,a,b,-42); c2,d2=onset(V,c,d,J.get("vthr",-31))
    A,_=feats(xo[int(a2*SR):int(b2*SR)]); B,_=feats(V[int(c2*SR):int(d2*SR)])
    mp={}
    for i,j in dtw(A,B): mp.setdefault(i,[]).append(j)
    fr=HOP/SR; L=b2-a2; xs=[0.0]+list(np.arange(STEP,L-0.08,STEP))+[L]
    ys=[0.0]+[np.mean(mp.get(min(int(x/fr),len(A)-1),[int(x/fr)]))*fr for x in xs[1:-1]]+[d2-c2]
    for _ in range(4):
        for n in range(1,len(ys)):
            dx=xs[n]-xs[n-1]; ys[n]=min(max(ys[n],ys[n-1]+dx/HI),ys[n-1]+dx/LO)
        ys[-1]=d2-c2
        for n in range(len(ys)-2,-1,-1):
            dx=xs[n+1]-xs[n]; ys[n]=min(max(ys[n],ys[n+1]-dx/LO),ys[n+1]-dx/HI)
        ys[0]=0.0
    tl=[]
    for n in range(len(xs)-1):
        vd=max(ys[n+1]-ys[n],0.02); tempo=min(max((xs[n+1]-xs[n])/vd,LO),HI)
        st=max(c2+ys[n],prev); prev=st+add(f,a2+xs[n],a2+xs[n+1],tempo,st); tl.append(tempo)
    print(f"{os.path.basename(f)[:-4]} {a2:.2f}-{b2:.2f} -> {c2:.2f}-{d2:.2f} (ends {prev:.2f}) tempo {min(tl):.2f}-{max(tl):.2f} avg {L/(d2-c2):.2f}")
for f,a,b,st,*tm in R: add(f,a,b,tm[0] if tm else 1.0,st,0.02)  # optional 5th value = steady tempo
fc=f"{S}/fc_{os.path.basename(J['out'])}.txt"
open(fc,"w").write(";".join(flt)+";[0:a]"+"".join(lab)+f"amix=inputs={len(lab)+1}:duration=first:normalize=0[o]")
inp=[]
for f in files: inp+=["-i",f]
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-t",str(J["dur"]),"-i","anullsrc=r=48000:cl=mono"]+inp+["-/filter_complex",fc,"-map","[o]","-c:a","libmp3lame","-b:a","192k",J["out"]],check=True)
