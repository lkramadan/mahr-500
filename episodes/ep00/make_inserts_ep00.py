import os,subprocess
R="F:/New Channel/Instgram serise/500"; os.chdir(R); C="C:/Program Files/Google/Chrome/Application/chrome.exe"
PH="file:///"+(R+"/references/08_firas_official_photo.png").replace(" ","%20")
BASE='<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>html,body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:"Segoe UI",Tahoma,sans-serif;color:#1c1e21;background:%s}*{box-sizing:border-box}%s</style><body>%s'
J=[]
def page(name,css,body,bg="#fff",tr=False):
    d="episodes/ep00/images"; h=f"{d}/{name}.html"; open(h,"w",encoding="utf-8").write(BASE%("transparent" if tr else bg,css,body))
    a=[C,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--window-size=1080,1920",f"--user-data-dir={os.environ['TEMP']}/chr_e0_{name}"]
    if tr:a.append("--default-background-color=00000000")
    J.append(subprocess.Popen(a+[f"--screenshot={R}/{d}/{name}.png",f"file:///{R}/{h}".replace(" ","%20")],stdout=-3,stderr=-3))
# name labels
lb='.l{position:absolute;right:70px;top:%dpx;background:#7a1022f0;color:#fff;border-radius:18px;padding:20px 44px 26px;box-shadow:0 14px 40px #0007;border-right:14px solid #e7b94c}.l b{display:block;font-size:92px;line-height:1.25;font-weight:800}.l span{display:block;font-size:52px;font-weight:600;color:#ffe9bf}'
for n,a,b,t in [("firas","فراس","32 سنة",1380),("hamza","حمزة","ابن خالة فراس وصاحب المحلّ",1380),("umm_fayez","أم فايز","أمّ فراس وأكبر معجبة فيه",1380),("umm_raed","أم رائد","جارتهم وخطّابة الحارة",1380),("abu_fayez","أبو فايز","أبو فراس",1380)]:
    page("label_"+n,lb%t,f'<div class="l"><b>{a}</b><span>{b}</span></div>',tr=True)
# months
mo='.c{position:absolute;left:70px;top:1330px;width:330px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #0008;text-align:center;overflow:hidden;transform:rotate(-3deg)}.c i{display:block;font-style:normal;background:#b3122b;color:#fff;font-size:58px;font-weight:700;padding:12px}.c b{display:block;font-size:190px;line-height:230px}'
for i in range(1,5): page(f"month_{i}",mo,f'<div class="c"><i>الشهر</i><b>{i}</b></div>',tr=True)
# facebook post
po='.h{display:flex;align-items:center;gap:28px;padding:110px 50px 30px}.h i{width:140px;height:140px;border-radius:50%;background:#0b7a55;color:#fff;font-style:normal;font-size:74px;display:flex;align-items:center;justify-content:center}.h b{font-size:62px}.h small{display:block;font-size:40px;color:#65676b;font-weight:400}.k{margin:30px 0;background:linear-gradient(160deg,#0f8f64,#075b43);color:#fff;padding:90px 50px 110px;text-align:center}.k h1{font-size:104px;margin:0 0 70px;line-height:1.3}.r{font-size:104px;font-weight:800;line-height:1.35;margin:44px auto;width:fit-content;position:relative}.r.u:after{content:"";position:absolute;left:-14px;right:-14px;bottom:-14px;height:16px;border-radius:10px;background:#ffd84a;transform:rotate(-1.2deg)}.f{display:flex;justify-content:space-around;font-size:52px;color:#65676b;padding:34px 0;border-top:3px solid #e4e6eb;margin-top:20px}'
def post(n,rows): page(n,po,'<div class="h"><i>م</i><b>مبادرة بدنا نتجوّز<small>منشور مموّل</small></b></div><div class="k"><h1>«بدنا نتجوّز»</h1>'+rows+'</div><div class="f"><span>👍 إعجاب</span><span>💬 تعليق</span><span>↗ مشاركة</span></div>')
r=lambda t,u:f'<div class="r{" u" if u else ""}">{t}</div>'; A,B="500 دينار مقدّم","500 دينار مؤخّر"; H='<div class="r" style="visibility:hidden">'+B+'</div>'
post("post_0",H.replace(B,A)+H); post("post_1",r(A,1)+H); post("post_2",r(A,1)+r(B,1))
# phone gallery with the official photo
page("phone_photo",'.p{position:absolute;inset:0;background:#000}.i{position:absolute;left:0;right:0;top:240px;height:1440px;background:url("'+PH+'") 50% 50%/cover}.t{position:absolute;top:80px;right:50px;left:50px;color:#fff;font-size:54px;font-weight:700;display:flex;justify-content:space-between}.b{position:absolute;bottom:70px;left:0;right:0;color:#fff;font-size:70px;display:flex;justify-content:space-around}','<div class="p"><div class="t"><span>عريسنا</span><span>‹</span></div><div class="i"></div><div class="b"><span>♡</span><span>↗</span><span>⋯</span></div></div>',"#000")
# end title
page("title_end",'.t{position:absolute;left:0;right:0;top:560px;text-align:center;color:#fff;text-shadow:0 6px 30px #000c,0 2px 6px #000}.t h1{font-size:158px;margin:0;font-weight:900;color:#ffe2a0}.t h2{font-size:72px;margin:20px 0 90px;font-weight:700}.t p{display:inline-block;margin:0;font-size:78px;font-weight:800;background:#7a1022f0;border-radius:22px;padding:22px 56px 30px;text-shadow:none}','<div class="t"><h1>مهر الخمسمية</h1><h2>مسلسل كوميدي أردني</h2><p>10 حلقات | قريباً</p></div>',tr=True)
for p in J:p.wait()
