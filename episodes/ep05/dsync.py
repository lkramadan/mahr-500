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
SRC={1:"audio/ep05/ep05_take1.mp3",2:"audio/ep05/ep05_take2.mp3"}
V={1:f"{S}/tx/e5_take1_home.wav",2:f"{S}/tx/e5_take2_stairs.wav"}
P={1:[(0.2,8.68,0.0,7.3),(8.83,11.95,7.9,11.6),(12.1,14.66,11.7,14.5),(14.81,17.05,14.6,17.6),(17.2,18.4,18.4,19.72),
      (18.55,21.27,19.72,22.66),(21.42,24.30,22.66,25.5),(24.45,29.70,25.5,30.05)],
   2:[(0.8,2.50,0.0,2.4),(3.0,7.25,3.3,None),(7.6,9.05,7.24,9.0)]}
DUR={1:30.05,2:10.04}; STEP=0.22; LO,HI=0.72,1.45
for take in (1,2):
    xo=load(SRC[take]); xv=load(V[take]); flt=[];lab=[];k=0;prev=0
    for (a,b,c,d) in P[take]:
        a2,b2=onset(xo,a,b,-42)
        if d is None:
            st=max(c,prev); prev=st+(b2-a2)
            flt.append(f"[1:a]atrim={a2:.3f}:{b2:.3f},asetpts=PTS-STARTPTS,aresample=48000,adelay={int(st*1000)}|{int(st*1000)}[p{k}]"); lab.append(f"[p{k}]"); k+=1
            print(f"T{take} off-screen line placed at {st:.2f} natural speed"); continue
        c2,d2=onset(xv,c,d,-36)
        if take==1 and (a,c)==(21.42,22.70): pass
        A,_=feats(xo[int(a2*SR):int(b2*SR)]); B,_=feats(xv[int(c2*SR):int(d2*SR)])
        path=dtw(A,B); mp={}
        for i,j in path: mp.setdefault(i,[]).append(j)
        fr=HOP/SR; lo_=b2-a2
        # anchors every STEP on our timeline
        xs=list(np.arange(0,lo_,STEP))[1:]
        anc=[(0.0,0.0)]
        for x in xs:
            i=min(int(x/fr),len(A)-1); y=np.mean(mp.get(i,[i]))*fr
            anc.append((x,y))
        anc.append((lo_,d2-c2))
        # enforce monotone + tempo bounds by forward/back clamping
        ys=[y for _,y in anc]; xs2=[x for x,_ in anc]
        for _ in range(4):
            for n in range(1,len(ys)):
                dx=xs2[n]-xs2[n-1]; ys[n]=min(max(ys[n],ys[n-1]+dx/HI),ys[n-1]+dx/LO)
            ys[-1]=d2-c2
            for n in range(len(ys)-2,-1,-1):
                dx=xs2[n+1]-xs2[n]; ys[n]=min(max(ys[n],ys[n+1]-dx/LO),ys[n+1]-dx/HI)
            ys[0]=0.0
        tl=[]
        for n in range(len(xs2)-1):
            x0,x1=a2+xs2[n],a2+xs2[n+1]; y0=c2+ys[n]; vd=max(ys[n+1]-ys[n],0.02)
            tempo=min(max((x1-x0)/vd,LO),HI); out=(x1-x0)/tempo; st=max(y0,prev) if k else y0; prev=st+out; tl.append(tempo)
            flt.append(f"[1:a]atrim={x0:.3f}:{x1:.3f},asetpts=PTS-STARTPTS,aresample=48000,atempo={tempo:.4f},afade=t=in:d=0.006,afade=t=out:st={max(out-0.006,0):.3f}:d=0.006,adelay={int(round(st*1000))}|{int(round(st*1000))}[p{k}]"); lab.append(f"[p{k}]"); k+=1
        print(f"T{take} ours {a2:.2f}-{b2:.2f} -> video {c2:.2f}-{d2:.2f} (ends {prev:.2f}) tempo {min(tl):.2f}-{max(tl):.2f}")
    fc=";".join(flt)+";[0:a]"+"".join(lab)+f"amix=inputs={len(lab)+1}:duration=first:normalize=0[o]"
    open(f"{S}/fcd{take}.txt","w").write(fc)
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-t",str(DUR[take]),"-i","anullsrc=r=48000:cl=stereo","-i",SRC[take],"-/filter_complex",f"{S}/fcd{take}.txt","-map","[o]","-c:a","libmp3lame","-b:a","192k",f"audio/ep05/ep05_take{take}_dsync.mp3"],check=True)
