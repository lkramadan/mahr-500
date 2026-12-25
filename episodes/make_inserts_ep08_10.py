import os,sys,subprocess
R="F:/New Channel/Instgram serise/500"; os.chdir(R); C="C:/Program Files/Google/Chrome/Application/chrome.exe"
PH="file:///"+(R+"/references/08_firas_official_photo.png").replace(" ","%20")
AV="file:///"+(R+"/references/avatar_umm_fayez.png").replace(" ","%20")
BASE='''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:"Segoe UI",Tahoma,sans-serif;color:#1c1e21;background:%s}*{box-sizing:border-box}%s</style><body>%s'''
def page(ep,name,css,body,bg="#fff",tr=False):
    d=f"episodes/{ep}/images"; h=f"{d}/{name}.html"; open(h,"w",encoding="utf-8").write(BASE%(bg,css,body))
    a=[C,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--window-size=1080,1920",f"--user-data-dir={os.environ['TEMP']}/chr_{name}"]
    if tr:a.append("--default-background-color=00000000")
    return subprocess.Popen(a+[f"--screenshot={R}/{d}/{name}.png",f"file:///{R}/{h}".replace(" ","%20")],stdout=-3,stderr=-3)
J=[]
# ep8 notebook
nb='''.p{position:absolute;left:90px;top:300px;width:900px;height:1320px;background:repeating-linear-gradient(#fbf5e4 0 118px,#b9c7da 118px 121px);box-shadow:0 30px 70px #0006,inset 40px 0 60px #0000001a;border-radius:6px;transform:rotate(-1.5deg)}
.m{position:absolute;right:110px;top:0;bottom:0;width:4px;background:#d98a8a}.w{position:absolute;right:150px;font-family:"Aldhabi","Arabic Typesetting","Traditional Arabic";color:#1d2f6f;font-size:92px;line-height:121px;white-space:nowrap}
.n{font-size:170px;color:#1d2f6f;top:62px;line-height:180px}.f{position:absolute;right:-6px;top:-6px;width:700px;height:270px;background:linear-gradient(200deg,#e9dfc6,#d6c9a8);box-shadow:-8px 14px 22px #0005;border-radius:4px}'''
rows=["من الزرقا","شغل باليوميّة","السكن: غرفة عند الأهل","إلها باب بسكّر"]
rw="".join(f'<div class="w" style="top:{358+121*i+4}px">{r}</div>' for i,r in enumerate(rows))
wood="linear-gradient(160deg,#6b2330,#4b1620)"
J.append(page("ep08","page_folded",nb,f'<div class="p"><div class="m"></div>{rw}<div class="f"></div></div>',wood))
J.append(page("ep08","page_open",nb,f'<div class="p"><div class="m"></div><div class="w n">فراس ابني</div>{rw}</div>',wood))
# phone post
post='''.h{display:flex;align-items:center;gap:26px;padding:70px 44px 20px}.a{width:130px;height:130px;border-radius:50%%;background:url("%s") 50%% 50%%/cover}.h b{font-size:56px}.h small{display:block;font-size:36px;color:#65676b;font-weight:400}
.x{font-size:58px;font-weight:700;line-height:1.5;padding:6px 48px 30px}.i{position:relative;height:1080px;background:url("%s") 50%% 60%%/cover}.o{position:absolute;left:0;right:0;bottom:60px;text-align:center;font-size:74px;font-weight:800;color:#fff;background:#b3122bd9;padding:22px 0}
.c{display:flex;justify-content:space-between;padding:34px 48px;font-size:46px;color:#65676b}.big{color:#1877f2;font-weight:800;font-size:64px}.btn{margin:36px 48px;background:#1877f2;color:#fff;font-size:54px;font-weight:700;text-align:center;border-radius:20px;padding:30px}'''%(AV,PH)
hd=lambda s:f'<div class="h"><div class="a"></div><b>أم فايز<small>{s}</small></b></div>'
J.append(page("ep09","post_compose",post,hd("منشور جديد")+'<div class="x">مطلوب عروس لابني. التفاصيل عالخاص</div><div class="i"><div class="o">500 مقدّم و500 مؤخّر</div></div><div class="btn">مشاركة في مجموعة</div>'))
gl='''h1{font-size:62px;padding:90px 50px 30px;margin:0;border-bottom:3px solid #e4e6eb}.g{display:flex;align-items:center;gap:36px;padding:44px 50px;border-bottom:3px solid #eef0f3;font-size:58px;font-weight:600}.g i{width:120px;height:120px;border-radius:26px;display:flex;align-items:center;justify-content:center;font-size:66px;font-style:normal}.g small{display:block;font-size:36px;font-weight:400;color:#65676b}.on{background:#dcebff;box-shadow:inset -14px 0 #1877f2}'''
gs=[("💍","عرايس الزرقا","12 ألف عضو",0),("🛋️","عفش الزرقا بيع وشراء","38 ألف عضو",1),("🍲","طبخات أم العبد","9 آلاف عضو",0),("🏘️","جيران حي معصوم","ألفين عضو",0)]
J.append(page("ep09","group_pick",gl,'<h1>اختاري مجموعة</h1>'+"".join(f'<div class="g{" on" if o else ""}"><i style="background:#eef0f3">{e}</i><div>{n}<small>{m}</small></div></div>' for e,n,m,o in gs)))
ch='''.t{display:flex;align-items:center;gap:30px;padding:80px 50px 34px;background:#fff;border-bottom:3px solid #dfe3e8;font-size:56px;font-weight:700}.t i{width:110px;height:110px;border-radius:50%;background:#c9b6d8;display:flex;align-items:center;justify-content:center;font-style:normal;color:#fff}.b{margin:60px 50px 0 auto;max-width:860px;width:fit-content;background:#fff;border-radius:44px;border-top-right-radius:8px;padding:44px 54px;font-size:72px;line-height:1.45;font-weight:600;box-shadow:0 6px 18px #0001}.m{margin:60px auto 0 50px;background:#1877f2;color:#fff;border-radius:44px;border-top-left-radius:8px}.s{margin:26px 0 0 64px;text-align:left;font-size:66px;font-weight:700;color:#4b4f56}.w{padding-top:0}'''
def chat(ep,n,who,msgs,extra="",col="#c9b6d8"): return page(ep,n,ch,f'<div class="t"><i style="background:{col}">{who[0]}</i>{who}</div><div style="height:420px"></div>'+"".join(f'<div class="b{" m" if me else ""}">{m}</div>' for m,me in msgs)+extra,"#eef1f5")
no='''.n{position:absolute;left:50px;right:50px;top:760px;background:#fffffff2;border-radius:50px;padding:54px 56px;display:flex;gap:40px;align-items:center;box-shadow:0 30px 80px #0006}.n i{width:170px;height:170px;border-radius:40px;background:#1877f2;color:#fff;font-size:100px;font-style:normal;display:flex;align-items:center;justify-content:center}.n b{font-size:92px;display:block;line-height:1.2}.n span{font-size:46px;color:#65676b}'''
J.append(page("ep09","notif_47",no,'<div class="n"><i>💬</i><div><b>47 رسالة</b><span>على منشورك الأخير</span></div></div>',"linear-gradient(160deg,#5b3a52,#22304d)"))
J.append(chat("ep09","msg_1","رنين",[("الخمسمية الثانية عند الاستلام؟",0)]))
J.append(chat("ep09","msg_2","أم سيف",[("في منه لون بيج؟",0)],col="#8fb3a0"))
J.append(chat("ep09","msg_3","إسراء – إربد",[("الصالون عندي 4 متر بـ 3 ونص",0),("بيفوت من الباب؟",0)],col="#d3a26e"))
gn='''.cv{height:760px;background:url("%s") 50%% 75%%/cover}h1{font-size:88px;margin:60px 50px 10px;line-height:1.35}p{font-size:46px;color:#65676b;margin:0 50px}.k{margin:60px 50px;border:4px solid #e4e6eb;border-radius:26px;padding:40px;font-size:52px;line-height:1.5}'''%PH
J.append(page("ep09","group_name",gn,'<div class="cv"></div><h1>عفش الزرقا بيع وشراء</h1><p>مجموعة عامة · 38 ألف عضو</p><div class="k"><b>أم فايز</b><br>مطلوب عروس لابني. التفاصيل عالخاص</div>'))
J.append(chat("ep09","reply","إسراء – إربد",[("الصالون عندي 4 متر بـ 3 ونص",0),("النقل عليكم.",1)],col="#d3a26e"))
tt='''.q{position:absolute;left:0;right:0;top:%s;text-align:center;color:#fff;font-weight:800;font-size:%s;text-shadow:0 4px 30px #000c}'''
J.append(page("ep10","title_month",tt%("1500px","130px"),'<div class="q">بعد شهر</div>',"transparent",True))
J.append(page("ep10","title_end",tt%("850px","110px"),'<div class="q">نهاية المسلسل</div>',"transparent",True))
J.append(page("ep10","post_1003",post,hd("قبل شهر")+'<div class="x">عريسنا الله يحميه ❤️</div><div class="i"></div><div class="c"><span>👍 ❤️ 2.4 ألف</span><span class="big">1003 مشاركات</span></div>'))
J.append(chat("ep10","msg_gone","بيان",[("راح؟",0)],col="#7fa3c9"))
J.append(chat("ep10","msg_reply","بيان",[("راح؟",0),("الطقم راح يا خالتي. ابني بعده موجود.",1)],col="#7fa3c9"))
J.append(chat("ep10","msg_seen","بيان",[("راح؟",0),("الطقم راح يا خالتي. ابني بعده موجود.",1)],'<div class="s">شوهدت</div>',"#7fa3c9"))
for p in J:p.wait()
