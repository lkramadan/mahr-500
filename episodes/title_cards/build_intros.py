# usage: build_intros.py episodes/title_cards/originals_no_intro [00 01 ...]
# 7 s animated title card with the series theme, joined in front of each approved episode -> videos/epXX_final.mp4
import os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
os.chdir("F:/New Channel/Instgram serise/500"); D="episodes/title_cards"; SRC=sys.argv[1]; EPS=sys.argv[2:] or [f"{i:02d}" for i in range(11)]
os.makedirs(D+"/intros",exist_ok=True); os.makedirs(D+"/videos",exist_ok=True)
L=7; FF=["ffmpeg","-v","error","-y"]
def lufs(a): return float(re.findall(r"I:\s+(-[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner"]+a+["-af","ebur128","-f","null","-"],capture_output=True,text=True,encoding="utf-8",errors="replace").stderr)[-1])
TH=lufs(["-t","7","-i","FINAL/series_theme.mp3"])
ease=lambda t0,d:f"pow(1-clip((t-{t0})/{d},0,1),3)"   # 1 -> 0
def one(n):
    src=f"{SRC}/ep{n}_final.mp4"; g=min(max(lufs(["-i",src,"-vn"]),-20),-15)-TH; y=D+"/layers/"
    st=lambda p:["-loop","1","-framerate","24","-t",str(L),"-i",p]
    fl=("[0]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='1+0.055*on/168':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*0.3':d=1:s=1080x1920:fps=24[a];"
     "[2]scale=900:-1:flags=lanczos,format=rgba,fade=t=in:st=0.25:d=0.25:alpha=1[l];[3]format=rgba,fade=t=in:st=0.85:d=0.2:alpha=1[r];[4]format=rgba,fade=t=in:st=1.2:d=0.3:alpha=1[t];"
     f"[a][1]overlay=format=rgb[b];[b][l]overlay=x=90:y='950-160*{ease(.25,.5)}':eval=frame:format=rgb[c];[c][r]overlay=x='500*{ease(.85,.4)}':y=0:eval=frame:format=rgb[d];[d][t]overlay=x=0:y='70*{ease(1.2,.45)}':eval=frame:format=rgb,"
     f"trim=0:{L},fade=t=in:st=0:d=0.15,fade=t=out:st={L-.3}:d=0.3,setsar=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[v];"
     f"[5:a]atrim=0:{L},aresample=48000,aformat=channel_layouts=stereo,volume={g:.2f}dB,afade=t=out:st={L-.65}:d=0.65,alimiter=limit=0.9:level=false,apad=whole_dur={L}[au]")
    enc=["-c:v","libx264","-preset","fast","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-color_range","tv"]
    intro=f"{D}/intros/intro_{n}.mp4"
    subprocess.run(FF+st(f"{D}/art/art_{n}.png")+st(y+"frame.png")+st(D+"/art/logo.png")+st(y+f"ribbon_{n}.png")+st(y+f"title_{n}.png")+["-i","FINAL/series_theme.mp3","-filter_complex",fl,"-map","[v]","-map","[au]","-frames:v",str(L*24)]+enc+["-crf","14","-c:a","pcm_s16le",intro.replace(".mp4",".mov")],check=True,timeout=170)
    d=float(subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout.split()[0])
    fc=(f"[1:v:0]setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709,setpts=PTS-STARTPTS,fps=24,setsar=1,format=yuv420p[v1];[1:a:0]asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=0:{d:.4f}[a1];"
        "[0:v]setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[v0];[0:a]aformat=sample_fmts=fltp:channel_layouts=stereo[a0];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    subprocess.run(FF+["-i",intro.replace(".mp4",".mov"),"-i",src,"-filter_complex",fc,"-map","[v]","-map","[a]","-map_chapters","-1"]+enc+["-crf","16","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{D}/videos/ep{n}_final.mp4"],check=True,timeout=400)
    print(n,"gain",round(g,1),"src",round(d,2),flush=True)
with ThreadPoolExecutor(3) as p: list(p.map(one,EPS))
