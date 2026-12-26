# frame, ribbon and title layers (transparent PNG) for every title card, then the finished still cards
import os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R="F:/New Channel/Instgram serise/500"; os.chdir(R); C="C:/Program Files/Google/Chrome/Application/chrome.exe"; D="episodes/title_cards"
for x in("layers","cards"): os.makedirs(f"{D}/{x}",exist_ok=True)
E=[("00","الحلقة التعريفية",["مبادرة بدنا نتجوّز","<b>٥٠٠</b> مقدّم و<b>٥٠٠</b> مؤخّر"]),("01","الحلقة ١",["الصورة الرسمية"]),("02","الحلقة ٢",["حسبة المحاسبة"]),("03","الحلقة ٣",["سعر الخروف"]),("04","الحلقة ٤",["٥٠٠ ليرة ذهب"]),("05","الحلقة ٥",["تصحيح بعد الجلي"]),("06","الحلقة ٦",["توصيلة عالطريق"]),("07","الحلقة ٧",["صاحبة الترند"]),("08","الحلقة ٨",["ورجّيني اسمها"]),("09","الحلقة ٩",["عالخاص"]),("10","الحلقة ١٠",["بعده موجود"])]
H='''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lalezar&display=block"><style>
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:Lalezar}
.bar{position:absolute;top:0;bottom:0;width:54px;background:repeating-linear-gradient(45deg,#0d4a3a 0 7px,#0a4133 7px 14px)}.l{left:0;border-right:4px solid #c79a45;box-shadow:6px 0 18px #0009}.r{right:0;border-left:4px solid #c79a45;box-shadow:-6px 0 18px #0009}
.rib{position:absolute;left:0;right:0;top:1420px;text-align:center}.rib span{display:inline-block;background:linear-gradient(#d81f2f,#b30f22);color:#fff6dc;font-size:80px;line-height:1;padding:14px 62px 22px;transform:rotate(-2.5deg);clip-path:polygon(2.5%% 6%%,100%% 0,97.5%% 50%%,99.5%% 95%%,0 100%%,2.5%% 52%%)}
.t{position:absolute;left:60px;right:60px;top:%dpx;text-align:center;color:#ffc61c;font-size:%dpx;line-height:1.12;text-shadow:0 5px 0 #00170f,0 8px 22px #000b}.t div{white-space:nowrap}.t div+div{color:#fff3d2;font-size:88px}.t b{font-weight:400;color:#ffc61c}
</style><body>%s'''
J=[("frame",'<div class="bar l"></div><div class="bar r"></div>',1525,130)]
for n,r,t in E:
    J.append((f"ribbon_{n}",f'<div class="rib"><span>{r}</span></div>',0,10)); J.append((f"title_{n}",'<div class="t">'+"".join(f"<div>{x}</div>" for x in t)+"</div>",1532,104 if len(t)>1 else 138))
def shot(j):
    n,b,top,fs=j; h=f"{sys.argv[1]}/tc/{n}.html"; open(h,"w",encoding="utf-8").write(H%(top,fs,b))
    subprocess.run([C,"--headless=new","--disable-gpu","--hide-scrollbars","--default-background-color=00000000","--window-size=1080,1920","--virtual-time-budget=8000",f"--user-data-dir={os.environ['TEMP']}/chr_tc_{n}",f"--screenshot={R}/{D}/layers/{n}.png","file:///"+h],stdout=-3,stderr=-3,timeout=60)
with ThreadPoolExecutor(5) as p: list(p.map(shot,J))
def card(e):
    n=e[0]; L=f"{D}/layers/"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{D}/art/art_{n}.png","-i",L+"frame.png","-i",f"{D}/art/logo.png","-i",L+f"ribbon_{n}.png","-i",L+f"title_{n}.png","-filter_complex","[0]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920[a];[2]scale=900:-1:flags=lanczos[l];[a][1]overlay[b];[b][l]overlay=90:950[c];[c][3]overlay[d];[d][4]overlay,format=rgb24","-frames:v","1",f"{D}/cards/card_{n}.png"],check=True)
with ThreadPoolExecutor(4) as p: list(p.map(card,E))
