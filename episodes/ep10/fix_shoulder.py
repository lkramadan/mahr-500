# Ep10 take 1, tag shot: the blurred plaid shoulder in front becomes the husband's brown jacket.
import subprocess,sys,numpy as np
SRC,OUT=sys.argv[1:3]; W,H,FPS=1080,1920,24; F0,F1=344,563   # frames of the shot (cuts at 14.333 and 23.458 s)
RW,Y0=560,720                                                # region x<560, y>=720
Y=480+1.2*np.array([200,300,400,500,600,700,800,900,1000,1100,1200])
T=[14.4,17.3,20.2,23.3]
E=1.2*np.array([[-60,-5,42,85,125,170,205,240,270,292,305],[-90,-35,15,65,105,145,185,220,250,275,290],[-30,40,110,170,210,250,290,325,350,365,380],[-30,37,105,165,200,245,285,315,340,355,365]])
rd=lambda a,n:subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE,bufsize=W*H*3)
N=W*H*3
# pass 1: how far the shoulder moves sideways between frames
p=rd(0,0); prev=None; mv={F0:0.0}; i=0
while True:
    b=p.stdout.read(N)
    if len(b)<N or i>=F1: break
    if F0<=i<F1:
        g=np.frombuffer(b,np.uint8).reshape(H,W,3)[1100:1900,:,1].astype(np.float32).reshape(200,4,W).mean(1)
        if prev is not None:
            c=[((g[:,20+d:170+d]-prev[:,20:170])**2).mean() for d in range(-12,13)]; k=int(np.argmin(c)); s=k-12.0
            if 0<k<24: q=c[k-1]-2*c[k]+c[k+1]; s+=0.5*(c[k-1]-c[k+1])/q if q else 0
            mv[i]=mv[i-1]+s
        prev=g
    i+=1
p.kill()
fr=np.arange(F0,F1); m=np.array([mv[k] for k in fr]); a=[int(round(t*FPS))-F0 for t in T]
off=E[:, 4:].mean(1)
print("measured",np.round(off-off[2]),"tracked",np.round(m[a]-m[a[2]]))
fixm=m+np.interp(np.arange(len(m)),a,(off-off[2])-(m[a]-m[a[2]])); base=np.interp(np.arange(H),Y,E[2])
sm=np.convolve(np.pad(fixm-0,3,mode="edge"),np.ones(7)/7,"valid")
def up(x,h,w):
    yi=np.clip((np.arange(h)+.5)/20-.5,0,x.shape[0]-1);xi=np.clip((np.arange(w)+.5)/20-.5,0,x.shape[1]-1)
    y0=yi.astype(int);x0=xi.astype(int);y1=np.minimum(y0+1,x.shape[0]-1);x1=np.minimum(x0+1,x.shape[1]-1);fy=(yi-y0)[:,None];fx=(xi-x0)[None]
    return (x[y0][:,x0]*(1-fy)+x[y1][:,x0]*fy)*(1-fx)+(x[y0][:,x1]*(1-fy)+x[y1][:,x1]*fy)*fx
xx=np.arange(RW)[None]; yy=np.arange(Y0,H); rng=np.random.default_rng(1)
grain=rng.normal(0,1.5,(H-Y0,RW,1)).astype(np.float32)
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",SRC,"-map","0:v","-map","1:a","-c:v","libx264","-crf","12","-preset","fast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
p=rd(0,0); i=0
while True:
    b=p.stdout.read(N)
    if len(b)<N: break
    if F0<=i<F1:
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); r=f[Y0:,:RW].astype(np.float32)
        e=(base[yy]+sm[i-F0])[:,None]; al=np.clip((e+14-xx)/34,0,1); al=al*al*(3-2*al)
        # light across the jacket: rounder towards the edge, plaid gone
        d=np.clip((e-xx)/260,0,1); sh=0.80+0.38*np.exp(-((d-0.22)/0.22)**2)
        L=r.mean(2); k=L[:1200,:560].reshape(60,20,28,20).mean((1,3)); M=al[:1200,:560].reshape(60,20,28,20).mean((1,3))+1e-3
        row=(k*M).sum(1)/M.sum(1); row=np.convolve(np.pad(row,12,mode="edge"),np.ones(25)/25,"valid"); lo=np.interp(np.arange(H-Y0)/20,np.arange(60),row)[:,None]
        c=(lo/90*sh)[...,None]*np.array([84,56,42],np.float32)+grain
        f[Y0:,:RW]=np.clip(r*(1-al[...,None])+c*al[...,None],0,255).astype(np.uint8); b=f.tobytes()
    w.stdin.write(b); i+=1
w.stdin.close(); w.wait(); print("frames",i)
