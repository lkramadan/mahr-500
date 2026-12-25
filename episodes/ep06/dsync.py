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
# Ep6: (ours start, ours end, video start, video end) per speaker turn
SRC={1:"audio/ep06/ep06_take1.mp3",2:"audio/ep06/ep06_take2.mp3"}
V={1:f"{S}/tx/e6_t1.wav",2:f"{S}/tx/e6v4.wav"}
P={1:[(0.4,3.3,0.0,2.3),(3.35,7.6,2.45,5.3),(7.62,9.5,5.4,6.6),(9.6,11.8,6.62,8.25),(12.1,18.1,8.7,14.45),
      (18.2,21.1,15.6,18.55),(21.2,24.3,19.5,21.62),(24.8,28.9,22.4,25.4)],
   2:[(0.4,4.6,0.45,4.05),(5.6,10.6,5.0,9.0)]}
DUR={1:30.04,2:12.04}; STEP=0.22; LO,HI=0.72,1.6
for take in (1,2):
    xo=load(SRC[take]); xv=load(V[take]); flt=[];lab=[];k=0;prev=0
    for (a,b,c,d) in P[take]:
        a2,b2=onset(xo,a,b,-42); c2,d2=onset(xv,c,d,-42 if c==5.4 else -36)
        A,_=feats(xo[int(a2*SR):int(b2*SR)]); B,_=feats(xv[int(c2*SR):int(d2*SR)])
        mp={}
        for i,j in dtw(A,B): mp.setdefault(i,[]).append(j)
        fr=HOP/SR; L=b2-a2; xs=[0.0]+[x for x in np.arange(STEP,L-0.08,STEP)]+[L]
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
            x0,x1=a2+xs[n],a2+xs[n+1]; vd=max(ys[n+1]-ys[n],0.02)
            tempo=min(max((x1-x0)/vd,LO),HI); out=(x1-x0)/tempo; st=max(c2+ys[n],prev); prev=st+out; tl.append(tempo)
            ms=int(round(st*1000))
            flt.append(f"[1:a]atrim={x0:.3f}:{x1:.3f},asetpts=PTS-STARTPTS,aresample=48000,atempo={tempo:.4f},afade=t=in:d=0.006,afade=t=out:st={max(out-0.006,0):.3f}:d=0.006,adelay={ms}|{ms}[p{k}]"); lab.append(f"[p{k}]"); k+=1
        print(f"T{take} ours {a2:.2f}-{b2:.2f} -> video {c2:.2f}-{d2:.2f} (ends {prev:.2f}) tempo {min(tl):.2f}-{max(tl):.2f} avg {L/(d2-c2):.2f}")
    open(f"{S}/fc6{take}.txt","w").write(";".join(flt)+";[0:a]"+"".join(lab)+f"amix=inputs={len(lab)+1}:duration=first:normalize=0[o]")
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-t",str(DUR[take]),"-i","anullsrc=r=48000:cl=stereo","-i",SRC[take],"-/filter_complex",f"{S}/fc6{take}.txt","-map","[o]","-c:a","libmp3lame","-b:a","192k",f"audio/ep06/ep06_take{take}_sync.mp3"],check=True)
