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
# Ep7: (file, ours start, ours end, video start, video end)
V=load(f"{S}/tx/e7_t1.wav"); STEP=0.22; LO,HI=0.72,1.6; DUR=36.04
F1,F3,L3=f"{S}/F1.wav",f"{S}/F3.wav",f"{S}/L3.wav"
P=[(F1,0.0,3.05,1.55,4.85),(F1,3.35,5.5,5.25,7.25),(F1,5.5,6.7,7.45,8.55),(F1,6.8,8.1,8.85,10.1),(F1,8.1,9.36,10.2,11.3),
   (L3,1.25,2.42,14.0,15.7),(F3,0.0,0.95,16.05,16.95),(F3,1.0,2.95,17.25,19.15),
   (L3,2.62,3.42,20.35,21.15),(L3,3.42,4.65,21.35,22.6),(L3,4.7,6.5,22.8,24.35),
   (L3,8.48,10.0,26.45,27.95),(L3,10.2,11.05,28.1,29.3),(L3,11.1,14.3,29.4,32.2)]
# plain placements, no warping: laugh from sample 3 twice, and the TEMPORARY "makhtouba" phrase from the video's own voice
R=[(L3,0.3,1.28,11.75),(L3,0.52,1.28,12.75),(f"{S}/V7.wav",24.78,26.36,24.78)]
IDX={F1:1,F3:2,L3:3,f"{S}/V7.wav":4}; flt=[];lab=[];k=0;prev=0;C={}
def add(f,x0,x1,tempo,st,fade=0.006):
    global k
    out=(x1-x0)/tempo; ms=int(round(st*1000))
    flt.append(f"[{IDX[f]}:a]atrim={x0:.3f}:{x1:.3f},asetpts=PTS-STARTPTS,atempo={tempo:.4f},afade=t=in:d={fade},afade=t=out:st={max(out-fade,0):.3f}:d={fade},adelay={ms}[p{k}]"); lab.append(f"[p{k}]"); k+=1
    return out
for f,a,b,c,d in P:
    xo=C.setdefault(f,load(f)); b=min(b,len(xo)/SR)
    a2,b2=onset(xo,a,b,-42); c2,d2=onset(V,c,d,-31)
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
    print(f"{f[-6:-4]} {a2:.2f}-{b2:.2f} -> {c2:.2f}-{d2:.2f} (ends {prev:.2f}) tempo {min(tl):.2f}-{max(tl):.2f} avg {L/(d2-c2):.2f}")
for f,a,b,st in R: add(f,a,b,1.0,st,0.02)
open(f"{S}/fc7.txt","w").write(";".join(flt)+";[0:a]"+"".join(lab)+f"amix=inputs={len(lab)+1}:duration=first:normalize=0[o]")
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-t",str(DUR),"-i","anullsrc=r=48000:cl=mono","-i",F1,"-i",F3,"-i",L3,"-i",f"{S}/V7.wav","-/filter_complex",f"{S}/fc7.txt","-map","[o]","-c:a","libmp3lame","-b:a","192k","audio/ep07/ep07_take1_sync.mp3"],check=True)
