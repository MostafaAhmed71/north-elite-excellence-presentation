#!/usr/bin/env python3
import os, sys, builtins
# --- portable paths (Linux/Windows) ---
BASE = os.path.dirname(os.path.abspath(__file__))
DECK = os.environ.get('DECK') or (os.path.join(BASE, 'deck') if os.path.isdir(os.path.join(BASE, 'deck')) else os.path.dirname(BASE))
_open0 = builtins.open
def _uopen(f, mode='r', *a, **k):
    if 'b' not in mode and 'encoding' not in k and not a: k['encoding'] = 'utf-8'
    return _open0(f, mode, *a, **k)
builtins.open = _uopen
# Generates deck/index.html — cinematic offline HTML presentation (1920x1080 stage)
import json

C = dict(petrol="#055E5B", petrold="#033B38", orange="#FE7A08", oranget="#E8650A", gold="#FEAC24", goldt="#B97F00",
         mint="#2BB3A3", mintt="#138A7C", ink="#0B3B39", text="#2E4442", muted="#5F716E", cream="#FEFAEE")
DOM = {
    1: dict(n="الإدارة المدرسية", k="المجال الأول", base="#04504D", hi="rgba(20,145,138,.55)", lo="rgba(2,40,38,.9)", tint="#7FE0D3"),
    2: dict(n="التعليم والتعلم", k="المجال الثاني", base="#C24E06", hi="rgba(255,150,60,.55)", lo="rgba(150,50,0,.85)", tint="#FFD9A8"),
    3: dict(n="نواتج التعلم", k="المجال الثالث", base="#B57A00", hi="rgba(255,200,80,.55)", lo="rgba(120,75,0,.85)", tint="#FFE7B0"),
    4: dict(n="البيئة المدرسية", k="المجال الرابع", base="#0A7468", hi="rgba(70,211,193,.5)", lo="rgba(4,60,54,.88)", tint="#B5F2E8"),
}

def duo(img, d, extra_grad=True, pos="center"):
    D = DOM[d]
    return f'''<div class="abs fill" style="background:{D['base']}"></div>
<div class="abs fill kb" style="background:url(img/{img}.jpg) {pos}/cover;filter:grayscale(1) contrast(1.15) brightness(1.05);mix-blend-mode:luminosity;opacity:.6"></div>
<div class="abs fill" style="background:radial-gradient(circle at 30% 50%,{D['hi']},{D['lo']} 75%);mix-blend-mode:multiply"></div>
{'<div class="abs fill" style="background:linear-gradient(270deg,rgba(0,0,0,.45),rgba(0,0,0,.05) 60%,transparent)"></div>' if extra_grad else ''}'''

def duo_v(vid, d):
    D = DOM[d]
    return f'''<div class="abs fill" style="background:{D['base']}"></div>
<video class="abs fill vbg" src="video/{vid}.mp4" poster="video/{vid}.jpg" muted loop playsinline preload="auto" style="filter:grayscale(1) contrast(1.15) brightness(1.05);mix-blend-mode:luminosity;opacity:.6"></video>
<div class="abs fill" style="background:radial-gradient(circle at 30% 50%,{D['hi']},{D['lo']} 75%);mix-blend-mode:multiply"></div>
<div class="abs fill" style="background:linear-gradient(270deg,rgba(0,0,0,.45),rgba(0,0,0,.05) 60%,transparent)"></div>'''

def domain_chip(d):
    D = DOM[d]
    col = {1: C['petrol'], 2: C['oranget'], 3: C['goldt'], 4: C['mintt']}[d]
    return f'<div class="dchip" data-a="up"><i style="background:{col}"></i>{D["k"]} · {D["n"]}</div>'

V3 = os.environ.get('V3', '1') == '1'   # v3 is now the main deck (index.html). V3=0 builds legacy v1 (V2=1 → legacy v2)
V2 = os.environ.get('V2') == '1' or V3
slides = []
def S(html, cls="", dom=0, dark=False, attrs=""):
    slides.append(dict(html=html, cls=cls, dom=dom, dark=dark, attrs=attrs))


def gal(kick, title, sub, items, dom, cols=4, rows=2, accent=None):
    acc = accent or C['gold']
    from PIL import Image as _I
    GW, GH = 1290, 1000
    cw = (GW - 16*(cols-1)) / cols; rh = (GH - 16*(rows-1)) / rows
    def cell(it):
        sc = it[2] if len(it) > 2 else 1; sr = it[3] if len(it) > 3 else 1
        pos = it[4] if len(it) > 4 else 'center 35%'
        tw = cw*sc + 16*(sc-1); th = rh*sr + 16*(sr-1)
        iw, ih = _I.open(f'{DECK}/img/{it[0]}.jpg').size
        r = (iw/ih) / (tw/th)
        if r > 1.45 or r < 1/1.45:
            body = f'<div class="abs fill" style="background:url(img/{it[0]}.jpg) center/cover;filter:blur(28px) brightness(.55);transform:scale(1.2)"></div><div class="abs fill" style="background:url(img/{it[0]}.jpg) center/contain no-repeat"></div>'
        else:
            body = f'<div class="abs fill kb" style="background:url(img/{it[0]}.jpg) {pos}/cover"></div>'
        cap = f'<span class="cap">{it[1]}</span>' if it[1] else ''
        return f'<div class="photo" style="position:relative;overflow:hidden;grid-column:span {sc};grid-row:span {sr}" data-a="fade">{body}{cap}</div>'
    cells = ''.join(cell(it) for it in items)
    S(f'''
<div class="abs fill" style="background:#0B3B39"></div>
<div class="abs blob" style="right:-200px;bottom:-260px;width:800px;height:800px;background:{acc};opacity:.18"></div>
<div class="abs" style="left:40px;top:40px;bottom:40px;width:1290px;display:grid;grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr);gap:16px">{cells}</div>
<div class="abs" style="right:90px;top:0;bottom:0;width:470px;display:flex;flex-direction:column;justify-content:center;color:#fff">
 <div class="kick" style="color:{acc}" data-a="up">{kick}</div>
 <div style="font-weight:800;font-size:78px;line-height:1.2;margin:10px 0 24px" data-a="up">{title}</div>
 <div style="font-size:27px;line-height:1.65;color:rgba(255,255,255,.82)" data-a="up">{sub}</div>
</div>''', dom=dom, dark=True, cls="bg-ink")


# ---------------- 1 COVER ----------------
S(f'''
<video class="abs fill vbg" style="" src="video/aerial.mp4" poster="video/aerial.jpg" muted loop playsinline preload="auto"></video>
<div class="abs fill" style="background:linear-gradient(270deg,rgba(3,52,50,.97) 0%,rgba(5,94,91,.88) 36%,rgba(5,94,91,.35) 64%,rgba(5,94,91,.05) 88%)"></div>
<div class="abs fill" style="background:linear-gradient(0deg,rgba(3,40,38,.6),transparent 45%)"></div>
<img class="abs" src="img/logo.png" style="right:120px;top:90px;width:170px" data-a="fade">
<div class="abs kick" style="right:120px;top:300px;color:{C['gold']}" data-a="up">عرض لجنة التميز المدرسي · العام الدراسي 1448هـ</div>
<div class="abs mega" style="right:112px;top:350px;color:#fff" data-a="up">من الانطلاق</div>
<div class="abs mega" style="right:112px;top:540px;color:{C['gold']}" data-a="up">إلى التميز</div>
<div class="abs lead" style="right:120px;top:770px;color:rgba(255,255,255,.88)" data-a="up">رحلة مدرستنا في المجالات الأربعة للتقويم المدرسي</div>
<div class="abs row" style="right:120px;bottom:110px;gap:18px" data-a="up">
 <span class="pill dark">متوسطة وثانوية نخبة الشمال الأهلية</span>
 <span style="color:rgba(255,255,255,.78);font-size:24px">رفحاء · إدارة تعليم الحدود الشمالية · بإشراف مدير المدرسة محمد نصر الدين</span></div>
<div class="abs row" style="left:110px;bottom:124px;gap:14px" data-a="fade"><i class="bar4" style="background:{C['petrol']};box-shadow:0 0 0 1px rgba(255,255,255,.5)"></i><i class="bar4" style="background:{C['orange']}"></i><i class="bar4" style="background:{C['gold']}"></i><i class="bar4" style="background:{C['mint']}"></i></div>
''', dark=True)

# ---------------- 2 VISION ----------------
S(f'''
<div class="abs" style="left:0;top:0;bottom:0;width:820px;overflow:hidden"><div class="abs fill kb" style="background:url(img/chem_kid.jpg) center 30%/cover"></div></div>
<div class="abs" style="left:0;top:0;bottom:0;width:820px;background:linear-gradient(90deg,rgba(254,250,238,0) 45%,{C['cream']} 100%)"></div>
<div class="abs blob" style="right:-250px;top:-250px;width:800px;height:800px;background:{C['gold']};opacity:.18"></div>
<div class="abs kick" style="right:120px;top:150px;color:{C['oranget']}" data-a="up">رؤيتنا</div>
<div class="abs" style="right:120px;top:205px;width:1000px;font-weight:800;font-size:60px;line-height:1.45;color:{C['ink']}" data-a="up">أن نكون بيئة تعليمية رائدة ومستدامة، تخرّج جيلًا واعيًا ومبتكرًا، قادرًا على الإسهام بفاعلية في بناء مجتمعه ومواجهة تحديات المستقبل بثقة وكفاءة.</div>
<div class="abs" style="right:120px;top:640px;width:1000px" data-a="up"><div class="kick" style="color:{C['petrol']}">رسالتنا</div>
<div style="font-size:27px;line-height:1.75;color:{C['text']};margin-top:6px">تعليم نوعي محفّز للتميز والإبداع، بمنهج متطور وبيئة آمنة وداعمة وكادر مؤهل وملهم، وشراكة مجتمعية تمكّن طلابنا من تحقيق أقصى إمكاناتهم.</div></div>
<div class="abs row" style="right:120px;top:880px;gap:14px;flex-wrap:wrap;width:1020px" data-a="up">
{''.join(f'<span class="pill light">{v}</span>' for v in ["التميز","التعاون","الابتكار","المسؤولية","الاحترام","التعلم المستمر","الشفافية"])}</div>
''')

# ---------------- 3 NUMBERS ----------------
S(f'''
<div class="abs blob" style="left:-200px;top:-300px;width:800px;height:800px;background:{C['mint']};opacity:.16"></div>
<div class="abs kick" style="right:120px;top:90px;color:{C['oranget']}" data-a="up">مجمّع واحد · مرحلتان · مبنى مستقل</div>
<div class="abs h1" style="right:120px;top:130px" data-a="up">المدرسة بالأرقام</div>
<div class="abs row" style="left:120px;top:110px;gap:56px" data-a="up">
<div style="text-align:center"><div style="font-weight:800;font-size:84px;line-height:1;color:#B97F00" data-count="6">6</div><div style="font-size:24px;font-weight:700;color:#5F716E;margin-top:8px">مرافق مساندة</div></div><div style="text-align:center"><div style="font-weight:800;font-size:84px;line-height:1;color:#055E5B" data-count="28">28</div><div style="font-size:24px;font-weight:700;color:#5F716E;margin-top:8px">معلمًا</div></div><div style="text-align:center"><div style="font-weight:800;font-size:84px;line-height:1;color:#E8650A" data-count="21">21</div><div style="font-size:24px;font-weight:700;color:#5F716E;margin-top:8px">فصلًا دراسيًا</div></div><div style="text-align:center"><div style="font-weight:800;font-size:84px;line-height:1;color:#055E5B" data-count="505">505</div><div style="font-size:24px;font-weight:700;color:#5F716E;margin-top:8px">طالبًا</div></div>
</div>
<div class="abs row" style="left:120px;right:120px;top:268px;height:14px;border-radius:99px;overflow:hidden;gap:6px" data-a="fade">
 <div style="width:46.73%;background:linear-gradient(270deg,#0E8A83,#055E5B)"></div><div style="flex:1;background:linear-gradient(270deg,#FE7A08,#FEAC24)"></div></div>
<div class="abs" style="left:120px;top:330px;width:830px;height:520px;border-radius:34px;overflow:hidden;background:linear-gradient(150deg,#FEAC24 0%,#FE7A08 55%,#D9580A 100%);box-shadow:0 40px 80px -30px rgba(254,122,8,.55)" data-a="up">
 <div class="abs" style="right:56px;top:50px;color:rgba(255,255,255,.85);font-size:26px;font-weight:700">المرحلة</div>
 <div class="abs" style="right:56px;top:86px;color:#fff;font-size:62px;font-weight:800">الثانوية</div>
 <div class="abs" style="left:56px;top:56px;padding:8px 22px;border-radius:99px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);color:#fff;font-size:24px;font-weight:700"><span data-count="53.3" data-dec="1" data-suf="%">53.3%</span> من الطلاب</div>
 <div class="abs row" style="right:56px;top:190px;align-items:flex-end;gap:22px;color:#fff">
  <div style="font-weight:800;font-size:200px;line-height:.9" data-count="269">269</div>
  <div style="font-size:40px;font-weight:700;padding-bottom:22px;opacity:.9">طالبًا</div></div>
 <div class="abs" style="right:56px;left:56px;top:400px;height:1px;background:rgba(255,255,255,.25)"></div>
 <div class="abs row" style="right:56px;left:56px;top:425px;justify-content:space-between;align-items:center;color:#fff">
  <div class="row" style="align-items:baseline;gap:12px"><span style="font-weight:800;font-size:58px" data-count="10">10</span><span style="font-size:28px;opacity:.9">فصول دراسية</span></div>
  <div class="row" style="gap:10px"><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">أول</span><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">ثاني</span><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">ثالث</span></div></div>
</div>
<div class="abs" style="right:120px;top:330px;width:830px;height:520px;border-radius:34px;overflow:hidden;background:linear-gradient(150deg,#0E8A83 0%,#055E5B 55%,#033B38 100%);box-shadow:0 40px 80px -30px rgba(5,94,91,.55)" data-a="up">
 <div class="abs" style="right:56px;top:50px;color:rgba(255,255,255,.85);font-size:26px;font-weight:700">المرحلة</div>
 <div class="abs" style="right:56px;top:86px;color:#fff;font-size:62px;font-weight:800">المتوسطة</div>
 <div class="abs" style="left:56px;top:56px;padding:8px 22px;border-radius:99px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);color:#fff;font-size:24px;font-weight:700"><span data-count="46.7" data-dec="1" data-suf="%">46.7%</span> من الطلاب</div>
 <div class="abs row" style="right:56px;top:190px;align-items:flex-end;gap:22px;color:#fff">
  <div style="font-weight:800;font-size:200px;line-height:.9" data-count="236">236</div>
  <div style="font-size:40px;font-weight:700;padding-bottom:22px;opacity:.9">طالبًا</div></div>
 <div class="abs" style="right:56px;left:56px;top:400px;height:1px;background:rgba(255,255,255,.25)"></div>
 <div class="abs row" style="right:56px;left:56px;top:425px;justify-content:space-between;align-items:center;color:#fff">
  <div class="row" style="align-items:baseline;gap:12px"><span style="font-weight:800;font-size:58px" data-count="11">11</span><span style="font-size:28px;opacity:.9">فصلًا دراسية</span></div>
  <div class="row" style="gap:10px"><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">أول</span><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">ثاني</span><span style="padding:8px 18px;border-radius:99px;background:rgba(255,255,255,.14);font-size:22px;font-weight:700">ثالث</span></div></div>
</div>
<div class="abs row" style="right:120px;left:120px;top:900px;align-items:center;gap:14px" data-a="up">
 <span style="font-weight:800;font-size:28px;color:#0B3B39;margin-left:10px">مرافق مساندة</span>
 <span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">01</b>مختبر علوم</span><span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">02</b>معمل حاسب</span><span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">03</b>مصادر تعلم</span><span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">04</b>صالة رياضية</span><span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">05</b>قاعة متعددة الأغراض</span><span style="flex:1;text-align:center;padding:16px 10px;border-radius:18px;background:#fff;border:1px solid rgba(5,94,91,.12);box-shadow:0 10px 24px -14px rgba(11,59,57,.35);font-size:23px;font-weight:700;color:#0B3B39;white-space:nowrap"><b style="color:#FE7A08;margin-left:8px">06</b>مكتبة</span>
</div>
''')

# ---------------- 4 COMMITTEE ----------------
mem = [("محمد نصر الدين", "مدير المدرسة · رئيسًا"), ("مكتوم بن فواز الشمري", "وكيل المدرسة · نائبًا للرئيس"), ("عمرو مجدي عزت", "موجه طلابي"), ("أحمد مدحت الأمين", "رائد النشاط"),
       ("محمد إسماعيل داود", "معلم"), ("سلطان بن صليع الشمري", "معلم"), ("سلطان بن سمير الشمري", "معلم"), ("جمال محمد أحمد", "معلم")]
SIL = '<svg viewBox="0 0 100 100" style="position:absolute;left:50%;bottom:0;width:44%;transform:translateX(-50%)"><circle cx="50" cy="36" r="19" fill="rgba(255,255,255,.28)"/><path d="M10 100c2-26 20-40 40-40s38 14 40 40z" fill="rgba(255,255,255,.28)"/></svg>'
cards = ''
for i, (n, r) in enumerate(mem):
    lead = i == 0
    ph = f'img/committee/{i+1:02d}.png'   # background-removed, face-normalized cutout 800x500 (chin at y=345)
    if os.path.exists(DECK + '/' + ph):
        photo = f'<div class="abs fill cmcut" style="background-image:url({ph})"></div>'
    else:
        photo = f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-50%);width:112px;height:112px;border-radius:50%;background:rgba(255,255,255,.12);border:2px solid rgba(254,172,36,.55);display:grid;place-items:center;font:800 48px Cairo;color:#FEAC24;box-shadow:0 12px 28px -10px rgba(0,0,0,.45)">{n.strip()[0]}</div>'
    bg = 'radial-gradient(120% 70% at 50% 28%,#FFC15A,#FE7A08 55%,#B84F00)' if lead else 'radial-gradient(120% 70% at 50% 28%,#16A096,#055E5B 55%,#033B38)'
    cards += f'''<div class="cm{" lead" if lead else ""}" data-a="up"><div class="cmph" style="background:{bg}">{photo}<span class="cmn">{i+1:02d}</span></div>
<div class="cmb"><div class="cmname">{n}</div><div class="cmrole">{r}</div></div></div>'''
S(f'''
<div class="abs blob" style="left:-250px;bottom:-300px;width:900px;height:900px;background:{C['gold']};opacity:.15"></div>
<div class="abs blob" style="right:-250px;top:-320px;width:800px;height:800px;background:{C['mint']};opacity:.12"></div>
<div class="abs kick" style="right:120px;top:84px;color:{C['oranget']}" data-a="up">8 أعضاء · قيادة تشاركية</div>
<div class="abs h1" style="right:120px;top:110px;font-size:68px" data-a="up">لجنة التميز: العقل المخطط للتحسين</div>
<div class="abs" style="right:120px;top:205px;font-size:24px;color:{C['muted']}" data-a="up">تحلّل الواقع، وتحدد الأولويات، وتصمّم البرامج، وتتابع التنفيذ بالشواهد.</div>
<div class="abs cmgrid" style="left:120px;right:120px;top:275px;bottom:70px">{cards}</div>
''')

# ---------------- 5 STARTING POINT (cinematic) ----------------
TR, TL = 120, 1800
W = TL - TR
X = lambda v: TR + v / 100 * W
S(f'''
<div class="abs fill" style="background:#032F2D"></div>
<div class="abs fill kb" style="background:url(img/building2.jpg) center 35%/cover;filter:grayscale(1) contrast(1.2);mix-blend-mode:luminosity;opacity:.35"></div>
<div class="abs fill" style="background:radial-gradient(circle at 25% 30%,rgba(20,145,138,.55),rgba(2,30,28,.95) 70%)"></div>
<div class="abs blob" style="left:250px;top:80px;width:700px;height:500px;background:{C['gold']};opacity:.16"></div>
<div class="abs kick" style="right:120px;top:120px;color:{C['gold']}" data-a="up">التقويم الخارجي · الدورة الأولى</div>
<div class="abs" style="right:112px;top:180px;color:#fff;font-weight:800;font-size:120px;line-height:1.15" data-a="up">نقطة البداية</div>
<div class="abs" style="right:120px;top:340px;font-size:34px;color:rgba(255,255,255,.82)" data-a="up">خط الأساس الذي بنينا منه الخطة</div>
<div class="abs row" style="left:110px;top:110px;gap:50px" data-a="zoom">
 <div><div style="font-weight:800;font-size:190px;line-height:1;color:#fff;text-shadow:0 0 60px rgba(43,179,163,.45)" data-count="66" data-suf="%">66%</div><div style="font-size:30px;font-weight:700;color:#9FE6DC;text-align:center">المتوسطة</div></div>
 <div><div style="font-weight:800;font-size:190px;line-height:1;color:{C['gold']};text-shadow:0 0 60px rgba(254,172,36,.4)" data-count="69" data-suf="%">69%</div><div style="font-size:30px;font-weight:700;color:#FFD27A;text-align:center">الثانوية</div></div></div>
<div class="abs" style="right:{TR}px;width:{W}px;top:600px;height:40px;border-radius:22px;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.18)" data-a="fade"></div>
<div class="abs" style="right:{TR}px;top:600px;height:40px;display:flex;justify-content:flex-start" ><i class="glowbar" data-wpx="{0.69*W:.0f}" style="display:block;height:40px;border-radius:22px;width:{0.69*W:.0f}px;background:linear-gradient(270deg,#2BB3A3,#14918A 55%,#FEAC24);box-shadow:0 0 40px rgba(43,179,163,.6)"></i></div>
<div class="abs gapseg" style="right:{X(69):.0f}px;width:{X(90)-X(69):.0f}px;top:594px;height:52px;border:3px dashed {C['orange']};border-radius:26px" data-a="fade"></div>
<div class="abs" style="right:{X(79.5)-400:.0f}px;width:800px;top:480px;text-align:center;white-space:nowrap" data-a="up"><span style="font-weight:800;font-size:96px;line-height:1;color:{C['orange']}">+21</span><span style="font-size:28px;font-weight:700;color:#FFD0A6;margin-right:14px">نقطة تفصلنا عن التميز</span></div>
{''.join(f'<div class="abs" style="right:{X(v)-1:.0f}px;top:585px;width:3px;height:70px;background:{col}" data-a="fade"></div><div class="abs" style="right:{X(v)-110:.0f}px;width:220px;top:665px;text-align:center;font-weight:800;font-size:26px;color:{col}" data-a="fade">{t}</div>' for v,t,col in [(75,'التقدم 75%','#7FE0D3'),(90,'التميز 90%',C['orange'])])}
<div class="abs" style="right:{TR}px;width:300px;top:665px;font-weight:800;font-size:26px;color:rgba(255,255,255,.6)" data-a="fade">الانطلاق</div>
<div class="abs" style="right:120px;left:120px;top:780px;display:grid;grid-template-columns:1fr 1fr;gap:28px">
 <div class="gcard" data-a="up"><div class="gk" style="color:#FFB067">أضعف مجال · أولويتنا الأولى</div><div class="row" style="justify-content:space-between;align-items:center"><div class="gt">التعليم والتعلم</div><div class="gv" style="color:#FFB067">59% <small>|</small> 58.75%</div></div></div>
 <div class="gcard" data-a="up"><div class="gk" style="color:#7FE0D3">أقوى مجال · نحافظ عليه ونعززه</div><div class="row" style="justify-content:space-between;align-items:center"><div class="gt">البيئة المدرسية</div><div class="gv" style="color:#7FE0D3">81.5% <small>|</small> 81%</div></div></div>
</div>
<div class="abs" style="right:120px;bottom:36px;font-size:19px;color:rgba(255,255,255,.55)" data-a="fade">المتوسطة | الثانوية · التقويم الذاتي (85% و90%) تقدير داخلي يحتاج إلى تحقق بالشواهد.</div>
''', dark=True)

# ---------------- 6 SWOT ----------------
sw = [("نقاط القوة", C['petrol'], "#fff", ["البيئة المدرسية 81.5% و81% في التقويم الخارجي", "مبادرات قائمة: أثر، صدارة، أولمبياد النخبة، المجلة الرقمية", "انخفاض المخالفات السلوكية", "تجربة متنامية في التحول الرقمي"]),
      ("نقاط الضعف", C['oranget'], "#fff", ["التعليم والتعلم: 59% و58.75%", "تحليل نتائج التقويم 46.75% · تقويم التعلم 49%", "مهارات التفكير العليا: 45% و47%", "القراءة: 54.4% في المستوى المنخفض جدًا"]),
      ("الفرص", C['mintt'], "#fff", ["توظيف المبادرات لقياس تعليمي أصيل", "ربط التوجيه والأسرة بالتدخل المبكر", "بيانات نافس والقدرات والتحصيلي لتوجيه الدعم"]),
      ("التهديدات", C['gold'], C['ink'], ["فجوة بين التقويم الذاتي والخارجي", "ضعف استجابة بعض أولياء الأمور", "التنافس بين المدارس الأهلية في المخرجات"])]
Q = [  # letter, sub-label, x(left), y(top), notch corner, gradient, text color, align of giant letter
  ("S", "داخلية · تدعمنا", 972, 230, "0 100%", "linear-gradient(140deg,#0E8A83,#055E5B 70%)", "#fff", "left:-10px;top:-60px"),
  ("W", "داخلية · نعالجها", 120, 230, "100% 100%", "linear-gradient(140deg,#FF8A1F,#D9580A 75%)", "#fff", "right:-10px;top:-60px"),
  ("O", "خارجية · نستثمرها", 972, 647, "0 0", "linear-gradient(140deg,#2BB3A3,#138A7C 75%)", "#fff", "left:-10px;bottom:-90px"),
  ("T", "خارجية · نحذرها", 120, 647, "100% 0", "linear-gradient(140deg,#FFC24D,#F5A20F 75%)", "#0B3B39", "right:-10px;bottom:-90px")]
quads = ''
for k, ((n, b, t, items), (L, sub, x, y, nc, gr, tc, gl)) in enumerate(zip(sw, Q)):
    lis = ''.join(f'<li data-a="up"><b>{m+1:02d}</b>{it}</li>' for m, it in enumerate(items))
    inner = 'padding-left:170px;padding-right:46px' if x > 900 else 'padding-right:170px;padding-left:46px'
    quads += f'''<div class="abs swq" data-a="q" data-qx="{-1 if x > 900 else 1}" data-qy="{1 if y < 600 else -1}" style="left:{x}px;top:{y}px;width:828px;height:393px;background:{gr};color:{tc};{inner};-webkit-mask:radial-gradient(circle 138px at {nc},transparent 137px,#000 138px);mask:radial-gradient(circle 138px at {nc},transparent 137px,#000 138px)">
<div class="swL" style="{gl}">{L}</div>
<div class="swh"><span class="swt2">{n}</span><span class="swsub">{sub}</span></div>
<ul class="swl">{lis}</ul></div>'''
S(f'''
<div class="abs blob" style="left:-250px;top:-300px;width:800px;height:800px;background:{C['mint']};opacity:.14"></div>
<div class="abs kick" style="right:120px;top:70px;color:{C['oranget']}" data-a="up">تحليل SWOT · البيئة الداخلية والخارجية</div>
<div class="abs h1" style="right:120px;top:100px;font-size:76px" data-a="up">أين نقف بالضبط؟</div>
{quads}
<div class="abs swcore" style="left:845px;top:520px" data-a="zoom"><i class="r1"></i><i class="r2"></i><div><b>SWOT</b><span>1448هـ</span></div></div>
''')

# ---------------- 7 PLAN ----------------
chain = ["مؤشر الهيئة", "هدف تفصيلي", "برنامج ومسؤول", "خط أساس ومستهدف", "شاهد معتمد", "قياس وقرار"]
# --- plan pipeline + initiatives (unique design) ---
NX = [1720 - i * 172 for i in range(6)]
nodes = ''
for i, (c, x) in enumerate(zip(chain, NX)):
    last = i == 5
    nodes += f'<div class="abs pnode{" last" if last else ""}" style="left:{x-36}px;top:384px" data-a="pop"><b>{i+1:02d}</b></div>'
    nodes += f'<div class="abs plab{" last" if last else ""}" style="left:{x-85}px;top:456px;width:170px" data-a="up">{c}</div>'
PIPE = f'''<svg class="abs" style="left:780px;top:270px;width:1040px;height:200px;overflow:visible" viewBox="0 0 1040 200">
<defs><linearGradient id="pg" x1="1" x2="0"><stop offset="0" stop-color="#0E8A83"/><stop offset=".7" stop-color="#FEAC24"/><stop offset="1" stop-color="#FE7A08"/></linearGradient>
<marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#FE7A08"/></marker></defs>
<path data-draw d="M940 150 L80 150" stroke="url(#pg)" stroke-width="6" stroke-linecap="round" fill="none"/>
<path data-draw d="M80 108 C 120 6, 900 6, 940 104" stroke="#FE7A08" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round" fill="none" marker-end="url(#ah)" class="loop"/>
</svg>
<div class="abs" style="left:1150px;top:268px;width:300px;text-align:center;font:700 20px Cairo;color:#E8650A;background:#FEFAEE;padding:0 12px" data-a="fade">↻ تحسين مستمر</div>
{nodes}'''
ICO = {
 "brain": '<path d="M12 4a4 4 0 0 0-4 4 4 4 0 0 0-2 7.5A4 4 0 0 0 12 20V4zm0 0a4 4 0 0 1 4 4 4 4 0 0 1 2 7.5A4 4 0 0 1 12 20"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "trophy": '<path d="M7 4h10v5a5 5 0 0 1-10 0V4zM7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4M12 14v4M8 21h8"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5zM4 19a2 2 0 0 1 2-2h13"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'}
INI = [("أثر ATHAR", "التفكير بالدليل", "brain", "#055E5B"), ("صدارة", "مهارات نافس", "chart", "#0E8A83"), ("أولمبياد النخبة", "التنافس المعرفي", "trophy", "#F5A20F"), ("مجلة النخبة", "الإنتاج المعرفي", "book", "#138A7C"), ("قدراتي QUDRATI", "بنك 5,530 سؤالًا", "target", "#FE7A08")]
INITS = ''.join(f'''<div class="itile" style="--c:{c}" data-a="card"><div class="iico"><svg viewBox="0 0 24 24">{ICO[ic]}</svg></div><b>{n}</b><span>{d}</span><i>{k+1:02d}</i></div>''' for k, (n, d, ic, c) in enumerate(INI))

S(f'''
<div class="abs" style="left:0;top:0;bottom:0;width:720px;background:{C['petrol']}"></div>
<div class="abs kb-wrap" style="left:0;top:0;bottom:0;width:720px"><div class="abs fill kb" style="background:url(img/coord.jpg) center/cover;filter:grayscale(1);mix-blend-mode:luminosity;opacity:.28"></div></div>
<div class="abs" style="left:0;top:0;bottom:0;width:720px;background:radial-gradient(circle at 40% 45%,rgba(20,145,138,.55),rgba(3,59,56,.92) 75%)"></div>
<div class="abs blob" style="left:120px;top:200px;width:500px;height:500px;background:{C['gold']};opacity:.25"></div>
<div class="abs" style="left:0;width:720px;top:150px;text-align:center;font-weight:800;font-size:440px;line-height:1;color:#fff" data-a="zoom"><span data-count="29">29</span></div>
<div class="abs" style="left:60px;width:600px;top:640px;text-align:center;font-size:38px;font-weight:800;color:#fff;line-height:1.4" data-a="up">برنامجًا ومبادرة</div>
<div class="abs" style="left:60px;width:600px;top:700px;text-align:center;font-size:26px;color:rgba(255,255,255,.8)" data-a="up">في الخطة التشغيلية 1448هـ للمرحلتين</div>
<div class="abs row" style="left:60px;width:600px;top:820px;justify-content:center;gap:56px" data-a="up">{''.join(f'<div style="text-align:center;color:#fff"><div style="font-weight:800;font-size:76px;line-height:1;color:{c}">{n}</div><div style="font-size:22px;opacity:.85">{l}</div></div>' for n,l,c in [("10","أهداف عامة","#9FE6DC"),("20","هدفًا تفصيليًا",C['gold']),("5","مبادرات محورية","#FFB067")])}</div>
<div class="abs kick" style="right:120px;top:86px;color:{C['oranget']}" data-a="up">من التشخيص إلى الخطة</div>
<div class="abs h1" style="right:120px;top:112px;width:1040px;font-size:78px" data-a="up">خطة تُقاس، لا خطة تُكتب</div>
<div class="abs" style="right:120px;top:218px;font-size:25px;color:{C['muted']}" data-a="up">كل فجوة في التقويم تتحول إلى سلسلة واضحة، تنتهي بقياس وقرار</div>
{PIPE}
<div class="abs kick" style="right:120px;top:612px;color:{C['petrol']}" data-a="up">المبادرات المحورية</div>
<div class="abs initrow" style="right:120px;top:660px;width:1060px;bottom:80px">{INITS}</div>
''', dark=False)

# ---------------- 8 MAP ----------------
mp = [(1, "training", "التخطيط والحوكمة والشراكة"), (2, "class", "تدريس نوعي وتقويم بالبيانات"), (3, "honor", "تحصيل وتطور شخصي يُقاس"), (4, "evac", "بيئة آمنة ماديًا ونفسيًا")]
panels = ''
for d, img, s in mp:
    D = DOM[d]
    panels += f'''<div class="mpanel" data-go="dom{d}" data-a="fade"><div class="abs fill" style="background:{D['base']}"></div>
<div class="abs fill kb" style="background:url(img/{img}.jpg) center/cover;filter:grayscale(1) contrast(1.1);mix-blend-mode:luminosity;opacity:.55"></div>
<div class="abs fill" style="background:linear-gradient(0deg,{D['lo']},rgba(0,0,0,0) 70%)"></div>
<div class="abs outline" style="right:30px;top:40px;font-size:260px">0{d}</div>
<div class="abs" style="right:40px;left:30px;bottom:70px;color:#fff"><div class="kick" style="color:{D['tint']}">{D['k']}</div><div style="font-weight:800;font-size:56px;line-height:1.2">{D['n']}</div><div style="font-size:24px;opacity:.88;margin-top:8px">{s}</div></div></div>'''
S(f'<div class="abs mapgrid">{panels}</div>', dark=True)

# ---------------- DIVIDER helper ----------------
def divider(d, img, lines, badge=None, pos="center", vid=None):
    D = DOM[d]
    b = f'<div class="abs row" style="right:120px;top:{760 + 0}px;gap:16px" data-a="up">{badge}</div>' if badge else ''
    S(f'''{duo_v(vid, d) if vid else duo(img, d, pos=pos)}
<div class="abs outline big" style="left:60px;top:-130px">0{d}</div>
<div class="abs kick" style="right:120px;top:300px;color:{D['tint']}" data-a="up">{D['k']}</div>
<div class="abs mega2" style="right:112px;top:345px;color:#fff" data-a="up">{D['n']}</div>
<div class="abs" style="right:120px;top:560px;width:1000px" data-a="up"><div class="row" style="gap:12px;flex-wrap:wrap">{''.join(f'<span class="pill glass">{l}</span>' for l in lines)}</div></div>
{b}''', cls=f"dom{d}", dom=d, dark=True)

def gnum(v, l):
    return f'<div class="glass gbox"><div style="font-weight:800;font-size:64px;line-height:1">{v}</div><div style="font-size:22px;opacity:.9">{l}</div></div>'

# ---------------- D1 ----------------
divider(1, "training", vid="entrance", lines=["التخطيط والتطوير المؤسسي", "قيادة عمليات التعليم والتعلم", "المجتمع المدرسي والشراكة", "الحوكمة وإدارة الموارد والمخاطر"])

S(f'''
<div class="abs blob" style="left:-200px;top:-200px;width:900px;height:900px;background:{C['mint']};opacity:.16"></div>
<img class="abs doc" src="img/doc2.png" style="left:110px;top:200px;height:700px;transform:rotate(-8deg)" data-a="up">
<img class="abs doc" src="img/doc3.png" style="left:470px;top:200px;height:700px;transform:rotate(7deg)" data-a="up">
<img class="abs doc" src="img/doc1.png" style="left:270px;top:150px;height:760px" data-a="up">
<div class="abs" style="left:150px;top:950px;font-size:20px;color:{C['muted']}" data-a="fade">صفحات حقيقية من سجل متابعة الخطة التشغيلية 1448هـ</div>
{domain_chip(1).replace('class="dchip"','class="dchip abs" style="right:120px;top:90px"')}
<div class="abs h1" style="right:120px;top:140px" data-a="up">لا إنجاز بلا شاهد</div>
<div class="abs" style="right:120px;top:290px;width:860px">
{''.join(f'<div class="steprow" data-a="up"><span class="sn">{n}</span><div><div class="st">{t}</div><div class="ss">{s}</div></div></div>' for n,t,s in [("04","التكليف بتفعيل البرنامج","مدير المدرسة · عند البدء"),("01","بطاقة المتابعة الدورية","شهريًا لكل برنامج"),("02","تقرير الإنجاز وقياس الأثر","نهاية كل فصل")])}</div>
<div class="abs row" style="right:120px;top:745px;gap:14px" data-a="up"><span class="pill solid" style="background:{C['mintt']}">حتى 5% ← دعم وتوجيه</span><span class="pill solid" style="background:{C['goldt']}">6–15% ← مساءلة</span><span class="pill solid" style="background:#D64545">أكثر من 15% ← معالجة</span></div>
<div class="abs quote" style="right:120px;top:850px;width:860px" data-a="up">«لا تُعلَّم حالة مكتمل إلا بشاهد مرفق، ولا تُكتب نتيجة لم تُقَس.»</div>
''', dom=1)

S(f'''
<div class="abs blob" style="left:-200px;bottom:-300px;width:900px;height:900px;background:{C['gold']};opacity:.16"></div>
<div class="abs laptop" style="left:100px;top:230px;width:1000px" data-a="zoom"><div class="scr" style="background-image:url(img/p_01-nokhba-admin.jpg)"></div><div class="base"></div></div>
<div class="abs phone" style="left:930px;top:470px;width:230px" data-a="zoom"><div class="scr" style="background-image:url(img/p_02-control-02-dashboard.jpg);background-position:right top"></div></div>
<div class="abs" style="left:120px;top:900px;font-size:20px;color:{C['muted']}" data-a="fade">منصة النخبة للإدارة والتميز المؤسسي · كنترول نخبة الشمال</div>
{domain_chip(1).replace('class="dchip"','class="dchip abs" style="right:120px;top:90px"')}
<div class="abs h1" style="right:120px;top:140px;width:640px;font-size:76px" data-a="up">قيادة رقمية وشراكة مجتمعية</div>
<div class="abs" style="right:120px;top:400px;width:640px">
{''.join(f'<div class="li" data-a="up"><b>{t}</b><span>{s}</span></div>' for t,s in [("لوحة قيادة مؤشرات التميز","تحديث شهري لعشرة مؤشرات بقرار ومسؤول وشاهد"),("مجالس أولياء الأمور والتطوع","مستهدف حضور 60%، و50% من الطلاب بساعات تطوع"),("صوت الطالب والأسرة","قياس الرضا وربطه بقرارات تحسين متابعة"),("الرخصة المهنية والتطوير الموجّه","خطة دعم فردية وتطوير مبني على الاحتياج")])}</div>
''', dom=1)

# ---------------- D2 ----------------
divider(2, "smartclass", ["بناء خبرات التعلم", "الممارسات التدريسية والتعلم النشط", "تقويم التعلم وتحليل نتائجه", "التقنية في دعم التعلم"],
        badge=gnum("59%", "المتوسطة") + gnum("58.75%", "الثانوية") + '<div style="align-self:center;font-size:28px;color:#FFE7CC;font-weight:700;margin-right:10px">أضعف مجالاتنا… فجعلناه أولويتنا الأولى</div>')

S(f'''
{domain_chip(2).replace('class="dchip"','class="dchip abs" style="right:120px;top:80px"')}
<div class="abs h1" style="right:120px;top:125px" data-a="up">من الفجوة إلى الفعل</div>
<div class="abs row" style="right:120px;top:255px;gap:44px">
{''.join(f'<div data-a="up"><div style="font-weight:800;font-size:96px;line-height:1;color:{C["oranget"]}" data-count="{v}" data-dec="{2 if "." in v else 0}" data-suf="%">{v}%</div><div style="font-size:26px;color:{C["text"]};font-weight:700">{l}</div></div>' for v,l in [("45","مهارات التفكير العليا"),("46.75","تحليل نتائج التقويم"),("49","تقويم التعلم")])}</div>
<div class="abs" style="right:120px;top:440px;width:760px">
<div class="kick" style="color:{C['petrol']};margin-bottom:4px" data-a="up">ماذا فعلنا</div>
{''.join(f'<div class="li sm" data-a="up"><b>{t}</b><span>{s}</span></div>' for t,s in [("حقيبة التعلم النشط والتقويم","لمعلمي المرحلتين: استراتيجيات وأدوات تغذية راجعة"),("مجتمعات تعلم مبنية على الدليل","قرارات تعليمية من نتائج الطلبة"),("تحسين اللغة الإنجليزية","أضعف مادة في 4 صفوف"),("مهرجان العلوم والابتكار","تعلم تطبيقي قائم على التجريب")])}</div>
<div class="abs photo" style="left:120px;top:110px;width:820px;height:520px" data-a="fade"><div class="abs fill kb" style="background:url(img/smartclass2.jpg) center/cover"></div><span class="cap">التعلم النشط والسبورة التفاعلية</span></div>
<div class="abs photo" style="left:120px;top:660px;width:400px;height:300px" data-a="fade"><div class="abs fill" style="background:url(img/sci_organ.jpg) center/cover"></div><span class="cap">مهرجان العلوم والابتكار</span></div>
<div class="abs photo" style="left:540px;top:660px;width:400px;height:300px" data-a="fade"><div class="abs fill" style="background:url(img/maker2.jpg) center/cover"></div><span class="cap">تعلم تطبيقي</span></div>
<div class="abs" style="left:120px;top:975px;font-size:19px;color:{C['muted']}" data-a="fade">من داخل فصولنا ومعاملنا · الصور شواهد تنفيذ</div>
''', dom=2)

S(f'''
<div class="abs bento sci" style="inset:40px">
 <div class="bt1 photo" data-a="fade"><div class="abs fill kb" style="background:url(img/sci_fest.jpg) center/cover"></div><div class="abs fill" style="background:linear-gradient(0deg,rgba(120,36,0,.9),rgba(120,36,0,0) 55%)"></div>
  <div class="abs" style="right:60px;left:60px;bottom:60px;color:#fff"><div class="kick" style="color:#FFD9A8;margin-bottom:8px">التعليم والتعلم · تعلم تطبيقي</div><div style="font-weight:800;font-size:100px;line-height:1.15;margin-bottom:14px">مهرجان العلوم والابتكار</div><div style="font-size:28px;opacity:.9">الطالب يشرح ويجرّب ويبتكر… والمعلم يوجّه</div></div></div>
 <div class="bt2 photo" data-a="fade"><div class="abs fill" style="background:url(img/volcano.jpg) center 60%/cover"></div><span class="cap">نموذج البركان</span></div>
 <div class="bt3 photo" data-a="fade"><div class="abs fill" style="background:url(img/organs_pair.jpg) center 40%/cover"></div><span class="cap">أجهزة جسم الإنسان</span></div>
 <div class="bt4 photo" data-a="fade"><div class="abs fill" style="background:url(img/chem_lab.jpg) center 40%/cover"></div><span class="cap">تجارب الكيمياء</span></div>
 <div class="bt5 photo" data-a="fade"><div class="abs fill" style="background:url(img/skeleton.jpg) center 30%/cover"></div><span class="cap">الهيكل العظمي</span></div>
</div>
''', dom=2, dark=True, cls="bg-ink")

gal("التعليم والتعلم · مهرجان العلوم", "كل طالب عالِم صغير", "الطلاب يصمّمون المجسمات ويشرحونها للزوار: جسم الإنسان، البركان، الدوائر الكهربائية والتجارب العملية.",
    [("sci_fest2","",2,1),("o24","الهيكل العظمي"),("o27","البركان"),("organs_kid","جسم الإنسان"),("sci_organ2","الفحص بالمجهر",3,1),("o25","عرض المشروع"),("o23","تجربة الكيمياء")], 2, cols=5, rows=2, accent="#FFB066")

gal("التعليم والتعلم · المختبر", "التعلم بالتجربة في المختبر", "تجارب عملية يشارك فيها الطالب بيده بإشراف المعلم، تربط المفهوم بالواقع.",
    [("chem2","تجارب الكيمياء"),("lab1",""),("chem3",""),("lab2","")], 2, cols=2, rows=2, accent="#FFB066")

gal("التعليم والتعلم · التعلم التعاوني والتقنية", "نتعلّم معًا… وبالتقنية", "مجموعات تعاونية حول الطاولات، ومعامل حاسب مجهّزة، وتدريب الكادر على توظيف التقنية في التعليم.",
    [("group1","التعلم التعاوني",2,1),("teacher1","استراتيجيات تفاعلية"),("group3",""),("pc2",""),("meet3","تدريب الكادر على التقنية"),("sport2","معمل الحاسب"),("sport3",""),("complab","")], 2, cols=3, rows=3, accent="#FFB066")

hdr = ["الصف", "المختبرون", "متوسط المواد", "أضعف المواد", "علاجي", "إثرائي"]
rows_ = [["الأول المتوسط", "80", "89.2%", "الإنجليزية 74.7% · العلوم 78.3%", "34", "370"], ["الثاني المتوسط", "90", "92.1%", "الإنجليزية 84.6%", "17", "491"], ["الثالث المتوسط", "66", "86.3%", "الرياضيات 70.5% · لغتي 72.1%", "48", "280"], ["الأول الثانوي", "92", "81.3%", "الإنجليزية 74.6% · الرياضيات 77%", "94", "305"], ["الثاني الثانوي", "90", "81.3%", "الإنجليزية 74.1% · الكيمياء 78.6%", "102", "328"], ["الثالث الثانوي", "70", "69.5%", "الرياضيات 60.6% · علم الأرض 65%", "124", "136"]]
tbl = '<table class="tbl"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr></thead><tbody>' + ''.join('<tr data-a="up">' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows_) + '</tbody></table>'
S(f'''
<div class="abs blob" style="right:-250px;top:-250px;width:800px;height:800px;background:{C['orange']};opacity:.12"></div>
{domain_chip(2).replace('class="dchip"','class="dchip abs" style="right:120px;top:80px"')}
<div class="abs h1" style="right:120px;top:125px" data-a="up">كل صف له تشخيص وخطة</div>
<div class="abs lead2" style="right:120px;top:255px" data-a="up">اختبار الفترة الأولى 1448هـ — تقويم مبني على البيانات</div>
<div class="abs" style="left:120px;right:120px;top:350px">{tbl}</div>
<div class="abs row chain" style="left:120px;right:120px;bottom:90px">{''.join(f'<div class="chv o{" last" if i==3 else ""}" data-a="up"><span>{c}</span></div>' for i,c in enumerate(["اختبار","تحليل لكل مادة","خطط علاجية وإثرائية","إعادة قياس بعد 4 أسابيع"]))}</div>
''', dom=2)

S(f'''
<div class="abs blob" style="left:-200px;top:-200px;width:900px;height:900px;background:{C['orange']};opacity:.14"></div>
<img class="abs poster" src="img/athar_p2.jpg" style="left:70px;top:170px;height:640px;transform:rotate(-7deg)" data-a="up">
<img class="abs poster" src="img/athar_p5.jpg" style="left:470px;top:190px;height:620px;transform:rotate(6deg)" data-a="up">
<img class="abs poster" src="img/athar_p1.jpg" style="left:260px;top:130px;height:700px" data-a="up">
<div class="abs" style="left:110px;top:880px;width:900px;font-size:21px;color:{C['muted']}" data-a="fade">قضايا «أثر»: التنمر الإلكتروني · الأثر المفقود · راية لا تغيب</div>
{domain_chip(2).replace('class="dchip"','class="dchip abs" style="right:120px;top:90px"')}
<div class="abs h1" style="right:120px;top:140px;width:1000px;font-size:76px" data-a="up">«أثر ATHAR»: تفكير بالدليل</div>
<div class="abs lead2" style="right:120px;top:280px;width:680px" data-a="up">سبع ألعاب تفكير تنافسية، منها «الحقيقة أم الرأي» و«تحدي الـ60 ثانية»؛ لمعالجة ضعف مؤشر التفكير العليا.</div>
<div class="abs" style="right:120px;top:470px;width:680px" data-a="up">
 <div class="hbar"><span class="hl">قبل</span><i style="background:#B8C7C4" data-w="68.03"></i><b>68.03%</b></div>
 <div class="hbar"><span class="hl">بعد</span><i style="background:{C['petrol']}" data-w="85.32"></i><b style="color:{C['petrol']}">85.32%</b></div></div>
<div class="abs" style="right:120px;top:690px" data-a="zoom"><div style="font-weight:800;font-size:150px;line-height:1;color:{C['oranget']}">+<span data-count="17.29" data-dec="2">17.29</span></div><div style="font-size:28px;font-weight:700;color:{C['ink']}">نقطة تحسن · 126 طالبًا أكملوا القياسين</div><div style="font-size:22px;color:{C['muted']};margin-top:6px">أعلى تحسن: اختيار الأدلة (+28.2)</div></div>
''', dom=2)

S(f'''
<div class="abs fill" style="background:linear-gradient(160deg,#0B3B39,#06201F)"></div>
<div class="abs kick" style="right:120px;top:80px;color:{C['gold']}" data-a="up">التعليم والتعلم · أثر ATHAR</div>
<div class="abs" style="right:112px;top:120px;font-weight:800;font-size:76px;color:#fff" data-a="up">موسم كامل من القضايا</div>
<div class="abs" style="right:120px;top:252px;font-size:27px;color:rgba(255,255,255,.8)" data-a="up">قضية جديدة، وتكريم لأبطال كل قضية، وقضية وطنية بمناسبة اليوم الوطني</div>
<div class="abs row" style="left:60px;right:60px;top:320px;bottom:60px;gap:22px;justify-content:center;align-items:center">
{''.join(f'<img class="poster" src="img/athar_p{n}.jpg" style="height:490px;width:auto" data-a="up">' for n in [6,5,4,3,2,1])}
</div>
''', dom=2, dark=True, cls="bg-ink")

# ---------------- D3 ----------------
divider(3, "honor", ["التحصيل في الاختبارات الوطنية", "القراءة والرياضيات والعلوم", "جاهزية القدرات والتحصيلي", "التطور الشخصي والإنجاز"], pos="center 30%")

subj = [("الرياضيات", 52.2, 24.6, 23.8, C['petrol']), ("العلوم", 65.2, 35.4, 42.5, C['petrol']), ("القراءة", 28.3, 26.2, 23.9, C['oranget'])]
blocks = ''
for i, (n, v, prev, k, col) in enumerate(subj):
    blocks += f'''<div class="subj" data-a="up"><div class="row" style="align-items:baseline;gap:24px"><div style="font-weight:800;font-size:40px;color:{C['ink']};width:200px">{n}</div><div style="font-weight:800;font-size:84px;line-height:1;color:{col}"><span data-count="{v}" data-dec="1">{v}</span>%</div></div>
<div class="hbar sm"><span class="hl">2026</span><i style="background:{col}" data-w="{v}"></i><b>{v}%</b></div>
<div class="hbar sm"><span class="hl">2025</span><i style="background:#86B7B3" data-w="{prev}"></i><b>{prev}%</b></div>
<div class="hbar sm"><span class="hl">المملكة</span><i style="background:{C['orange']}" data-w="{k}"></i><b>{k}%</b></div></div>'''
S(f'''
<div class="abs kb-wrap" style="left:0;top:0;bottom:0;width:620px"><div class="abs fill kb" style="background:url(img/honor.jpg) 40% center/cover"></div></div>
<div class="abs" style="left:0;top:0;bottom:0;width:620px;background:linear-gradient(90deg,rgba(254,250,238,0) 55%,{C['cream']} 100%)"></div>
{domain_chip(3).replace('class="dchip"','class="dchip abs" style="right:120px;top:70px"')}
<div class="abs h1" style="right:120px;top:120px;width:1160px;font-size:52px;white-space:nowrap;z-index:2" data-a="up">نافس 1447هـ: قفزة في الرياضيات والعلوم</div>
<div class="abs" style="right:120px;top:230px;width:1120px">{blocks}</div>
<div class="abs note" style="right:120px;bottom:60px;width:1120px" data-a="fade">نسبة من اجتازوا الحد الأدنى للإتقان · الثالث المتوسط (46 مختبرًا من 59). القراءة أعلى من المملكة، والأولوية مستمرة: 54.4% في المستوى المنخفض جدًا.</div>
''', dom=3)

VX0, VX1 = 120, 1240   # viz area (left..right)
VW = VX1 - VX0
def test_row(top, name, val, delta, n, rank, pct, acc, acc2):
    dots = ''
    for r in range(1, 40):
        x = VX1 - (r-1) * VW / 38
        if r == rank:
            dots += f'<div class="abs" style="left:{x-26:.0f}px;top:-26px;width:52px;height:52px;border-radius:50%;background:{acc};box-shadow:0 0 0 8px {acc}33,0 0 40px {acc};display:grid;place-items:center;font-weight:800;font-size:26px;color:#06201F">{rank}</div>'
            dots += f'<div class="abs" style="left:{x-140:.0f}px;top:40px;width:280px;text-align:center;font-size:22px;font-weight:700;color:{acc}">المركز {rank} من 39 في الإدارة</div>'
        else:
            op = .55 if r < rank else .22
            dots += f'<div class="abs" style="left:{x-6:.0f}px;top:-6px;width:12px;height:12px;border-radius:50%;background:rgba(255,255,255,{op})"></div>'
    pw = VW * pct / 100
    return f'''
<div class="abs" style="right:120px;top:{top}px;width:520px;color:#fff;text-align:right" data-a="up">
 <div style="font-size:30px;font-weight:700;color:{acc};margin-bottom:10px">{name}</div>
 <div style="font-weight:800;font-size:170px;line-height:1;margin:6px 0 10px;text-shadow:0 0 70px {acc}55"><span data-count="{val}" data-dec="1">{val}</span></div>
 <div class="row" style="gap:12px;justify-content:flex-start">
  <span style="padding:8px 18px;border-radius:99px;background:{acc};color:#06201F;font-weight:800;font-size:24px">▲ +{delta}</span>
  <span style="font-size:24px;color:rgba(255,255,255,.75);align-self:center">عن العام السابق · {n} مختبرًا</span></div>
</div>
<div class="abs" style="left:{VX0}px;width:{VW}px;top:{top+18}px;font-size:21px;color:rgba(255,255,255,.6)" data-a="fade">ترتيب المدرسة بين مدارس الإدارة التعليمية</div>
<div class="abs" style="left:0;top:{top+130}px;width:1920px;height:0" data-a="fade">
 <div class="abs" style="left:{VX0}px;top:-1px;width:{VW}px;height:2px;background:rgba(255,255,255,.12)"></div>{dots}
 <div class="abs" style="left:{VX1+18}px;top:-14px;font-size:20px;color:rgba(255,255,255,.5)">1</div>
 <div class="abs" style="left:{VX0-44}px;top:-14px;font-size:20px;color:rgba(255,255,255,.5)">39</div></div>
<div class="abs" style="left:{VX0}px;width:{VW}px;top:{top+228}px;font-size:21px;color:rgba(255,255,255,.6)" data-a="fade">موقعنا بين مدارس المملكة</div>
<div class="abs" style="left:{VX0}px;width:{VW}px;top:{top+270}px;height:16px;border-radius:99px;background:rgba(255,255,255,.1)" data-a="fade">
 <div class="abs" style="right:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(270deg,{acc2},{acc});box-shadow:0 0 30px {acc}66" data-wpx="{pw:.0f}"></div></div>
<div class="abs" style="left:{VX1-pw-2:.0f}px;top:{top+255}px;width:4px;height:46px;border-radius:4px;background:#fff" data-a="fade"></div>
<div class="abs" style="left:{VX1-pw+18:.0f}px;top:{top+300}px;white-space:nowrap;color:#fff;font-size:26px;font-weight:700" data-a="fade">أعلى من <b style="color:{acc}">{pct}%</b> من مدارس المملكة</div>
'''
S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 80% 10%,#0E5A55 0%,#062A28 55%,#031716 100%)"></div>
<div class="abs blob" style="left:-200px;top:-250px;width:800px;height:800px;background:{C['gold']};opacity:.10"></div>
<div class="abs kick" style="right:120px;top:70px;color:{C['gold']}" data-a="up">نواتج التعلم · الثانوية · 1447هـ</div>
<div class="abs" style="right:112px;top:108px;color:#fff;font-weight:800;font-size:70px" data-a="up">القدرات والتحصيلي: في مقدمة الإدارة</div>
<div class="abs" style="right:120px;left:120px;top:600px;height:1px;background:linear-gradient(270deg,rgba(255,255,255,.25),transparent)"></div>
{test_row(230, "القدرات العامة (علمي)", "70.3", "2.47", 183, 5, 82.93, "#2BE0C8", "#0E8A83")}
{test_row(650, "التحصيلي (علمي)", "62.7", "0.57", 172, 6, 65.27, "#FEAC24", "#FE7A08")}
''', dom=3, dark=True)

S(f'''
<div class="abs fill" style="background:#0B3B39"></div>
<div class="abs" style="left:40px;top:40px;bottom:40px;width:1100px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px">
{''.join(f'<div class="photo" style="position:relative;overflow:hidden" data-a="fade"><div class="abs fill kb" style="background:url(img/{n}.jpg) center 42%/cover"></div></div>' for n in ["qhonor4","qhonor3","qhonor2","qhonor1"])}</div>
<div class="abs blob" style="right:-150px;top:-150px;width:700px;height:700px;background:{C['gold']};opacity:.22"></div>
<div class="abs kick" style="right:120px;top:300px;color:{C['gold']}" data-a="up">نواتج التعلم · القدرات العامة 2026</div>
<div class="abs" style="right:112px;top:340px;width:720px;font-weight:800;font-size:84px;line-height:1.2;color:#fff" data-a="up">تكريم المتفوقين<br>في القدرات</div>
<div class="abs" style="right:120px;top:580px;width:640px;font-size:30px;line-height:1.6;color:rgba(255,255,255,.85)" data-a="up">الإنجاز يُحتفى به أمام الجميع: حفل تكريم طلاب الثانوية المتميزين في اختبار القدرات العامة.</div>
''', dom=3, dark=True, cls="bg-ink")

S(f'''
<div class="abs blob" style="right:-200px;top:-250px;width:900px;height:900px;background:{C['gold']};opacity:.2"></div>
{domain_chip(3).replace('class="dchip"','class="dchip abs" style="right:120px;top:80px"')}
<div class="abs h1" style="right:120px;top:125px" data-a="up">منصات صنعناها لرفع النواتج</div>
<div class="abs laptop" style="right:120px;top:290px;width:780px" data-a="zoom"><div class="scr" style="background-image:url(img/p_07-sadara.jpg)"></div><div class="base"></div></div>
<div class="abs laptop" style="left:120px;top:290px;width:780px" data-a="zoom"><div class="scr" style="background-image:url(img/p_06-qudrati.jpg)"></div><div class="base"></div></div>
<div class="abs" style="right:120px;top:830px;width:780px" data-a="up"><div class="row" style="align-items:baseline;gap:20px"><b style="font-size:44px;color:{C['petrol']}">صدارة</b><span style="font-weight:800;font-size:72px;color:{C['oranget']}">+25.5</span><span style="font-size:24px;color:{C['text']}">نقطة (56% ← 82%)</span></div><div style="font-size:21px;color:{C['muted']}">الثالث المتوسط · مهارات وثيقة نواتج التعلم 2026 · مؤشر مبكر على 37 طالبًا</div></div>
<div class="abs" style="left:120px;top:830px;width:780px" data-a="up"><div class="row" style="align-items:baseline;gap:20px"><b style="font-size:44px;color:{C['petrol']}">قدراتي</b><span style="font-weight:800;font-size:72px;color:{C['oranget']}" data-count="5530" data-sep="1">5,530</span><span style="font-size:24px;color:{C['text']}">سؤالًا</span></div><div style="font-size:21px;color:{C['muted']}">الثانوية · 3,030 كمي و2,500 لفظي · منصة خاصة بالمدرسة وغير تجارية</div></div>
''', dom=3)

S(f'''
<div class="abs bento" style="inset:40px">
 <div class="bt1 photo" data-a="fade"><div class="abs fill kb" style="background:url(img/honor.jpg) center 30%/cover"></div><div class="abs fill" style="background:linear-gradient(0deg,rgba(3,40,38,.92),rgba(3,40,38,0) 55%)"></div>
  <div class="abs" style="right:60px;left:60px;bottom:60px;color:#fff"><div class="kick" style="color:{C['gold']};margin-bottom:8px">نواتج التعلم · التطور الشخصي</div><div style="font-weight:800;font-size:110px;line-height:1.15;margin-bottom:14px">إنجاز يُرى</div><div style="font-size:28px;opacity:.9">حفل تكريم الطلبة الفائزين في البرامج والمسابقات 2026</div><div class="row" style="gap:10px;margin-top:22px;flex-wrap:wrap">{''.join(f'<span class="pill glass sm">{x}</span>' for x in ["أولمبياد النخبة","اقرأ وارتقِ ورتّل","إنجازي: ملف إنجاز لكل طالب"])}</div></div></div>
 <div class="bt2 photo" data-a="fade" style="background:#0d1b3a"><div class="abs fill" style="background:url(img/olymp_board.jpg) center/contain no-repeat"></div><span class="cap">أولمبياد النخبة: لوحة المتصدرين</span></div>
 <div class="bt3 photo" data-a="fade"><div class="abs fill" style="background:url(img/sport_team.jpg) center 40%/cover"></div><span class="cap">النشاط البدني</span></div>
 <div class="bt4 photo" data-a="fade"><div class="abs fill" style="background:url(img/honor2.jpg) center 25%/cover"></div><span class="cap">تكريم المتميزين في الطابور</span></div>
 <div class="bt5 photo" data-a="fade"><div class="abs fill" style="background:url(img/natday1.jpg) center 30%/cover"></div><span class="cap">اليوم الوطني</span></div>
</div>
''', dom=3, dark=True, cls="bg-ink")

gal("نواتج التعلم · التطور الشخصي", "اللياقة جزء من التعلّم", "حصص وأنشطة بدنية يومية في الملعب: تمارين جماعية، ومنافسات، وروح فريق.",
    [("sport1","",2,1),("sport_kid","",1,1,"center 30%"),("field","تمارين اللياقة",2,1),("sport_plank","",1,1,"center 40%")], 3, cols=3, rows=2)

# ---------------- D4 ----------------
divider(4, "evac", vid="building", lines=["المبنى المدرسي والمرافق", "الأمن والسلامة والطوارئ", "المناخ الآمن نفسيًا واجتماعيًا", "الانضباط والسلوك والقيم"],
        badge=gnum("81.5%", "المتوسطة") + gnum("81%", "الثانوية") + '<div style="align-self:center;font-size:28px;color:#D9FFF8;font-weight:700;margin-right:10px">أقوى مجالاتنا… نحافظ عليه ونعززه</div>')

S(f'''
<div class="abs photo" style="left:100px;top:100px;width:1000px;height:600px" data-a="fade"><div class="abs fill kb" style="background:url(img/civil.jpg) center/cover"></div><span class="cap">فرضية الدفاع المدني</span></div>
<div class="abs photo" style="left:100px;top:730px;width:485px;height:260px" data-a="fade"><div class="abs fill" style="background:url(img/evac.jpg) center/cover"></div><span class="cap">إخلاء الطلاب</span></div>
<div class="abs photo" style="left:615px;top:730px;width:485px;height:260px" data-a="fade"><div class="abs fill" style="background:url(img/p_10-exit.jpg) top/cover"></div><span class="cap">الخروج الآمن إلكترونيًا</span></div>
{domain_chip(4).replace('class="dchip"','class="dchip abs" style="right:120px;top:100px"')}
<div class="abs h1" style="right:120px;top:145px;width:620px;font-size:76px" data-a="up">جاهزية حقيقية لا تغطية إعلامية</div>
<div class="abs" style="right:120px;top:420px;width:620px">
{''.join(f'<div class="li" data-a="up"><b>{t}</b><span>{s}</span></div>' for t,s in [("مخطط إخلاء وتجربة منفذة","المتوسط بالدور الأرضي والثانوي بالدور الأول"),("جاهزية البيئة والسلامة","فحص وتهيئة المرافق وإجراءات الاستجابة"),("إدارة المخاطر واستمرارية التعلم","جاهزية الطوارئ واستمرار التعليم"),("الخروج الآمن للطلاب","طلب من جوال ولي الأمر وإشعار واتساب")])}</div>
''', dom=4)

ps = ["حماية المتعلم وحقوقه", "تدخل مبكر في الغياب خلال 5 أيام", "القيم والهوية بالممارسة", "كيمياء الوطن", "الوعي الرقمي والحوار المسؤول", "أثر: الوقاية من التنمر الإلكتروني"]
S(f'''
<div class="abs kb-wrap" style="left:0;top:0;bottom:0;width:900px"><div class="abs fill kb" style="background:url(img/natday2.jpg) center 30%/cover"></div></div>
<div class="abs" style="left:0;top:0;bottom:0;width:900px;background:linear-gradient(90deg,rgba(254,250,238,0) 50%,{C['cream']} 100%)"></div>
{domain_chip(4).replace('class="dchip"','class="dchip abs" style="right:120px;top:100px"')}
<div class="abs h1" style="right:120px;top:145px;width:1000px;font-size:70px" data-a="up">بيئة آمنة نفسيًا وداعمة للقيم</div>
<div class="abs" style="right:120px;top:300px;width:880px">{''.join(f'<div class="bigli" data-a="up"><span>{i+1:02d}</span>{p}</div>' for i,p in enumerate(ps))}</div>
<div class="abs pill solid" style="right:120px;bottom:90px;background:{C['mintt']};font-size:24px" data-a="up">انخفاض المخالفات السلوكية = بيئة تعلم مستقرة</div>
''', dom=4)

# ---------------- ECOSYSTEM ----------------
plat = [("p_01-nokhba-admin", "منصة النخبة للإدارة والتميز المؤسسي", C['petrol']), ("p_02-control-02-dashboard", "كنترول نخبة الشمال", C['petrol']), ("p_05-injazi", "إنجازي", C['oranget']),
        ("p_06-qudrati", "قدراتي", C['goldt']), ("p_07-sadara", "صدارة", C['goldt']), ("p_08-athar", "أثر | تحدي العقول", C['goldt']),
        ("p_09-olympiad", "أولمبياد النخبة", C['goldt']), ("p_10-exit", "الخروج والاستئذان", C['mintt']), ("p_11-magazine", "مجلة الأنشطة المدرسية", C['petrol'])]
tiles = ''.join(f'<div class="ptile" data-a="zoom"><div class="pimg" style="background-image:url(img/{f}.jpg)"></div><div class="pl"><i style="background:{c}"></i>{n}</div></div>' for f, n, c in plat)
gal("البيئة المدرسية · القيم والهوية", "اليوم الوطني… هوية تُمارَس", "الطلاب يرسمون ويصمّمون ويبتكرون أعمالًا وطنية، ضمن برنامج القيم والانتماء.",
    [("natday1","",1,1,"center 30%"),("o03","رسم وطني"),("natday2",""),("maker1","مشغل الابتكار"),("maker2","",2,1)], 4, cols=3, rows=2, accent="#7FE0D3")

S(f'''
<div class="abs blob" style="left:-200px;top:-300px;width:900px;height:900px;background:{C['mint']};opacity:.18"></div>
<div class="abs blob" style="right:-200px;bottom:-300px;width:900px;height:900px;background:{C['gold']};opacity:.18"></div>
<div class="abs kick" style="right:120px;top:70px;color:{C['oranget']}" data-a="up">التحول الرقمي يخدم المجالات الأربعة</div>
<div class="abs h1" style="right:120px;top:108px;font-size:72px" data-a="up">«مدرستنا رقمية»: {'<span data-count="14">14</span> منصة تخدم المجالات الأربعة' if V2 else '<span data-count="11">11</span> منصة صُنعت داخل المدرسة'}</div>
<div class="abs" style="left:120px;bottom:40px;font-size:22px;color:{C['petrol']};font-weight:700" data-a="fade">{'من أبرزها · وقد استُعرضت كل منصة داخل المجال الذي تخدمه' if V2 else 'ومعها: بوابة المعلمين · منصة الواجبات والخطط الأسبوعية'}</div>
<div class="abs pgrid" style="left:120px;right:120px;top:240px;bottom:100px">{tiles}</div>
''')

# ---------------- DIGITAL ECOSYSTEM CHAPTER ----------------
exec(open(BASE + '/chapter_pf.py').read())

# ---------------- NEXT ----------------
nx = [("توسيع «أثر» للثانوية", "التفكير بالدليل في المرحلتين"), ("القراءة أولًا", "خفض المستوى المنخفض جدًا (54.4%)"), ("القدرات والتحصيلي", "محاكاة متكافئة · منصة «تحصيلي» قيد الإعداد"), ("اللغة الإنجليزية", "أضعف مادة في 4 صفوف · «طلاقة» و«خطوتي» قيد الإعداد"), ("لوحة مؤشرات التميز", "تحديث شهري لعشرة مؤشرات")]
S(f'''
<div class="abs blob" style="left:-200px;top:-200px;width:900px;height:900px;background:{C['gold']};opacity:.16"></div>
<div class="abs kick" style="right:120px;top:120px;color:{C['oranget']}" data-a="up">مبنية على الفجوات نفسها</div>
<div class="abs h1" style="right:120px;top:160px" data-a="up">ماذا بعد؟</div>
<div class="abs kb-wrap" style="left:0;right:0;bottom:0;height:380px"><div class="abs fill kb" style="background:url(img/meet2.jpg) center 40%/cover"></div></div>
<div class="abs" style="left:0;right:0;bottom:0;height:380px;background:linear-gradient(180deg,{C['cream']} 0%,rgba(254,250,238,.55) 45%,rgba(254,250,238,.15) 100%)"></div>
<div class="abs" style="left:120px;right:120px;top:400px;height:6px;border-radius:3px;background:linear-gradient(270deg,{C['petrol']},{C['gold']},{C['orange']});opacity:.6" data-a="fade"></div>
<div class="abs row" style="left:120px;right:120px;top:300px;justify-content:space-between">
{''.join(f'<div class="nx" data-a="up"><div class="nxn" style="color:{[C["petrol"],C["oranget"]][i%2]}">0{i+1}</div><div class="nxd" style="background:{[C["petrol"],C["oranget"]][i%2]}"></div><div class="nxt">{t}</div><div class="nxs">{s}</div></div>' for i,(t,s) in enumerate(nx))}</div>
''', cls="sl-next")

# ---------------- CLOSING ----------------
S(f'''
<video class="abs fill vbg" style="" src="video/aerial2.mp4" poster="video/aerial2.jpg" muted loop playsinline preload="auto"></video>
<div class="abs fill" style="background:radial-gradient(ellipse at 50% 50%,rgba(4,58,56,.72),rgba(3,35,33,.95) 75%)"></div>
<img class="abs" src="img/logo.png" style="left:50%;top:150px;width:240px;margin-left:-120px" data-a="zoom">
<div class="abs" style="left:0;right:0;top:400px;text-align:center;font-weight:800;font-size:130px;color:#fff;line-height:1.2" data-a="up">النخبة ليست مجرد مدرسة</div>
<div class="abs" style="left:0;right:0;top:600px;text-align:center;font-weight:800;font-size:64px;color:{C['gold']}" data-a="up">شكرًا لكم</div>
<div class="abs" style="left:0;right:0;bottom:120px;text-align:center;font-size:26px;color:rgba(255,255,255,.8)" data-a="fade">متوسطة وثانوية نخبة الشمال الأهلية · رفحاء</div>
''', dark=True)


# ---------------- V2: HIGHLIGHTS + REORDER ----------------
if V2:
    hi = [(2, "أثر | تحدي العقول", "68.03%", "85.32%", "+17.29 نقطة", "126 طالبًا · قياس قبلي وبعدي"),
          (3, "نافس · الرياضيات", "24.6%", "52.2%", "أكثر من الضعف", "الثالث المتوسط · 2025 ← 2026"),
          (3, "نافس · العلوم", "35.4%", "65.2%", "أعلى من المملكة (42.5%)", "الثالث المتوسط · 2025 ← 2026"),
          (3, "صدارة", "56%", "82%", "+25.5 نقطة", "مؤشر مبكر · 37 طالبًا"),
          (3, "القدرات العامة (علمي)", "", "70.3", "+2.47 · المركز 5 من 39", "أعلى من 82.93% من مدارس المملكة"),
          (3, "التحصيلي (علمي)", "", "62.7", "+0.57 · المركز 6 من 39", "أعلى من 65.27% من مدارس المملكة")]
    DC = {2: "#E8650A", 3: "#B97F00"}
    DN = {2: "التعليم والتعلم", 3: "نواتج التعلم"}
    cards = ''
    for d, name, a, b, delta, note in hi:
        ab = f'<div style="font:600 22px Cairo;color:#8A9895;margin-top:4px">بعد أن كانت {a}</div>' if a else ''
        cards += f'''<div class="hicard" data-a="up"><div class="hik" style="color:{DC[d]}">{DN[d]}</div><div class="hin">{name}</div>
<div class="hiv"><span>{b}</span></div>{ab}<div class="hid" style="background:{DC[d]}">{delta}</div><div class="hino">{note}</div></div>'''
    S(f'''
<div class="abs blob" style="right:-250px;top:-300px;width:900px;height:900px;background:{C['gold']};opacity:.14"></div>
<div class="abs kick" style="right:120px;top:70px;color:{C['oranget']}" data-a="up">الصورة الكاملة</div>
<div class="abs h1" style="right:120px;top:106px;font-size:72px" data-a="up">أبرز ما تحقق بالأرقام</div>
<div class="abs higrid" style="left:120px;right:120px;top:235px;bottom:110px">{cards}</div>
<div class="abs" style="right:120px;bottom:44px;width:1680px;font-size:20px;color:#5F716E" data-a="fade">كل الأرقام موثقة في شرائح هذا العرض. مجالا الإدارة المدرسية والبيئة المدرسية عُرضت شواهدهما، ولا تتوفر لهما بعدُ قياسات رقمية بعدية.</div>
''', cls="sl-hi")


    REPS = [
     ("athar", "أثر ATHAR", 30, 2, "التفكير بالدليل · 1448هـ", [("المقدمة",4),("نبذة عن المبادرة",6),("الأهداف",8),("الخطة التشغيلية",10),("فريق العمل",13),("ملفات القضايا",15),("مؤشرات الأداء",19),("رضا المستفيدين",20),("النتائج بالأرقام",21),("الارتباط بمعايير التقويم",22),("التوصيات",27)]),
     ("sadara", "صدارة", 22, 3, "نقيس المهارة… لنصنع التفوق", [("المقدمة",3),("نبذة عن المبادرة",5),("مصفوفة الأهداف",7),("خط الأساس والمستهدفات",9),("الهيكل التنظيمي",10),("الخطة التنفيذية",11),("منهجية القياس",14),("تحليل الفجوات",15),("التوصيات",19)]),
     ("olympiad", "أولمبياد النخبة", 31, 3, "نحو القمة… بالتميز", [("المقدمة",3),("نبذة عن الأولمبياد",4),("الأهداف",7),("آلية التنفيذ",9),("شواهد التطبيق",10),("فريق العمل",14),("الخطة الزمنية",15),("مؤشرات الأداء",20),("لوحة المؤشرات",21),("المواءمة مع المعايير",22),("التوصيات",27),("الشواهد",28)]),
     ("magazine", "مجلة النخبة الرقمية", 28, 1, "نكتب الحكاية… ونوثّق الإنجاز", [("المقدمة",3),("التعريف بالمجلة",5),("الأهداف",8),("فريق العمل",10),("الخطة التشغيلية",13),("النتائج والإحصائيات",20),("الأثر التربوي",21),("التوصيات",24),("فهرس الشواهد",25)])]
    DNM = {1: "الإدارة المدرسية", 2: "التعليم والتعلم", 3: "نواتج التعلم", 4: "البيئة المدرسية"}
    for key, name, n, dom, tag, chaps in REPS:
        chips = ''.join(f'<span class="rchip" data-rp="{pg}"><b>{pg:02d}</b>{t}</span>' for t, pg in chaps)
        ticks = ''.join(f'<i style="right:{(pg-1)/(n-1)*100:.2f}%"></i>' for t, pg in chaps)
        S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 30% 40%,#0E5A55 0%,#062A28 55%,#031716 100%)"></div>
<div class="abs blob" style="left:-200px;bottom:-300px;width:900px;height:900px;background:#FEAC24;opacity:.08"></div>
<div class="abs rview" data-rep="{key}" data-n="{n}" style="inset:0">
 <div class="abs rstack" style="left:96px;top:120px;width:1140px;height:806px" data-a="zoom"><i></i><i></i>
  <div class="rpage" title="اضغط للتكبير"><img class="rimg lz" data-src="img/rep/{key}/p-01.jpg" alt="صفحة من تقرير المبادرة"></div></div>
 <div class="abs rbar" style="left:96px;top:952px;width:1140px" data-a="fade"><div class="rfill"></div>{ticks}</div>
 <div class="abs row" style="left:96px;top:978px;width:1140px;justify-content:space-between;align-items:center" data-a="fade">
  <span class="rcount"><b class="rcur">01</b> / {n:02d}</span>
  <span class="row" style="gap:10px"><span class="rbtn" data-rnav="-1">→ السابقة</span><span class="rbtn" data-rnav="1">التالية ←</span><span class="rbtn ghost" data-rzoom="1">⤢ تكبير</span></span></div>
 <div class="abs" style="right:100px;top:110px;width:560px;color:#fff">
  <div class="kick" style="color:#FEAC24" data-a="up">{DNM[dom]} · تقرير المبادرة</div>
  <div style="font:800 64px/1.15 Cairo;margin:10px 0 8px" data-a="up">{name}</div>
  <div style="font:600 22px Cairo;color:rgba(255,255,255,.7)" data-a="up">{tag} · {n} صفحة</div>
  <div class="rchips{' two' if len(chaps) > 10 else ''}" data-a="fade">{chips}</div>
  <div style="margin-top:18px;font:500 17px Cairo;color:rgba(255,255,255,.5)" data-a="fade">تقرير المبادرة كما اعتمدته المدرسة · إعداد رائد النشاط واعتماد مدير المدرسة</div>
 </div>
</div>''', dom=dom, dark=True, cls=f"rep-{key}")
    exec(open(BASE + '/chapter_athar.py').read())
    exec(open(BASE + '/chapter_pages.py').read())
    from typing import TYPE_CHECKING as _TC
    if _TC:
        def page_slides(key: str, title: str, dom: int, kick: str) -> int: ...
    NPG_ATHAR = page_slides('athar', 'أثر ATHAR', 2, 'التعليم والتعلم · تقرير المبادرة')
    # v3 native platform chapters: chapter_<key>3.py (built with x4_kit.py). Missing file -> old report viewer slide is kept.
    def _chap(fn, fallback):
        p = os.path.join(BASE, fn); s0 = len(slides)
        if V3 and os.path.exists(p): exec(open(p).read(), globals())
        return list(range(s0, len(slides))) or fallback
    ATH_SEG = _chap('chapter_athar3.py', list(range(85, 85 + NPG_ATHAR)))
    SAD_SEG = _chap('chapter_sadara3.py', [72])
    QUD_SEG = _chap('chapter_qudrati3.py', [])
    OLY_SEG = _chap('chapter_olympiad3.py', [73])
    MAG_SEG = _chap('chapter_magazine3.py', [74])
    # ---- one platform = one contiguous block (user: "اسم المنصة وصور وبعدين تقرير المنصة… لغبطة") ----
    # A platform that has a native chapter is shown ONLY through its chapter; its old pf-* showcase slides are dropped.
    _has = lambda fn: V3 and os.path.exists(os.path.join(BASE, fn))
    def _ins_before_last(seg, extra):   # put extra slides just before the chapter's conclusion slide
        return seg[:-1] + extra + seg[-1:] if seg else extra
    # أثر: season photos (19) go after the 3 case files; poster gallery (18) + pf-09 «تحدي العقول» (47-50) dropped (duplicates)
    ATH = (ATH_SEG[:17] + [19] + ATH_SEG[17:]) if _has('chapter_athar3.py') else [18, 19, 47, 48, 49, 50] + ATH_SEG
    # صدارة: keep the measured-impact slide (54: 56%→82%) inside the chapter, before its conclusion
    SAD = _ins_before_last(SAD_SEG, [54]) if _has('chapter_sadara3.py') else [51, 52, 53, 54] + SAD_SEG
    QUD = QUD_SEG if _has('chapter_qudrati3.py') else [55, 56, 57]
    OLY = OLY_SEG if _has('chapter_olympiad3.py') else [58, 59] + OLY_SEG
    MAG = MAG_SEG if _has('chapter_magazine3.py') else [63, 64, 65, 66] + MAG_SEG
    W_IDX = len(slides)
    S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 75% 25%,#0E6A64 0%,#033B38 52%,#06201F 100%)"></div>
<div class="abs blob" style="left:-220px;bottom:-260px;width:860px;height:860px;background:{C['gold']};opacity:.14"></div>
<img class="abs" src="img/logo.png" style="right:120px;top:90px;width:170px" data-a="fade">
<div class="abs kick" style="right:120px;top:300px;color:{C['gold']}" data-a="up">ترحيب بضيوف مدارس نخبة الشمال · العام الدراسي 1448هـ</div>
<div class="abs mega" style="right:112px;top:350px;width:1680px;font-size:88px;line-height:1.42;color:#fff" data-a="up">أهلًا وسهلًا بلجنة <span style="color:{C['gold']}">التقويم الخارجي</span><br>في متوسطة وثانوية نخبة الشمال الأهلية</div>
<div class="abs lead" style="right:120px;top:690px;width:1420px;color:rgba(255,255,255,.88);font-size:32px;line-height:1.6" data-a="up">يسعدنا أن نستعرض معكم رحلة متوسطة وثانوية نخبة الشمال الأهلية من الانطلاق إلى التميز في المجالات الأربعة.</div>
<div class="abs row" style="right:120px;bottom:110px;gap:18px" data-a="up">
 <span class="pill dark">متوسطة وثانوية نخبة الشمال الأهلية</span>
 <span style="color:rgba(255,255,255,.78);font-size:24px">رفحاء · إدارة تعليم الحدود الشمالية · بإشراف مدير المدرسة محمد نصر الدين</span></div>
<div class="abs row" style="left:110px;bottom:124px;gap:14px" data-a="fade"><i class="bar4" style="background:{C['petrol']};box-shadow:0 0 0 1px rgba(255,255,255,.5)"></i><i class="bar4" style="background:{C['orange']}"></i><i class="bar4" style="background:{C['gold']}"></i><i class="bar4" style="background:{C['mint']}"></i></div>
''', dark=True, cls="sl-welcome")
    A_IDX = len(slides)
    S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 25% 20%,#0E5A55 0%,#033B38 55%,#06201F 100%)"></div>
<div class="abs blob" style="right:-220px;top:-260px;width:820px;height:820px;background:{C['mint']};opacity:.10"></div>
<div class="abs kick" style="right:120px;top:110px;color:{C['gold']}" data-a="up">تنظيم العرض · خطة اليومين</div>
<div class="abs" style="right:112px;top:155px;font-weight:800;font-size:78px;line-height:1.2;color:#fff" data-a="up">أجندة العرض التقديمي</div>
<div class="abs" style="right:120px;left:120px;top:315px;bottom:210px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px">
 <div class="gcard" style="padding:44px 36px;border-color:rgba(43,224,200,.38);display:flex;flex-direction:column;justify-content:center" data-a="up">
  <div class="gk" style="color:#2BE0C8">اليوم الأول · الشرائح 3–73</div>
  <div class="gt" style="font-size:42px;margin:10px 0 18px">المجال الأول والثاني</div>
  <div style="font-size:25px;line-height:1.75;color:rgba(255,255,255,.84)">الافتتاح والرؤية والأرقام، ثم مجال <b>الإدارة المدرسية</b> (ومجلة النخبة الرقمية)، ومجال <b>التعليم والتعلم</b> (ومبادرة أثر).</div>
 </div>
 <div class="gcard" style="padding:44px 36px;border-color:rgba(254,172,36,.42);cursor:pointer;display:flex;flex-direction:column;justify-content:center" data-go="dom3" data-a="up">
  <div class="gk" style="color:{C['gold']}">اليوم الثاني · الشرائح 74–154</div>
  <div class="gt" style="font-size:42px;margin:10px 0 18px">المجال الثالث والرابع والختام</div>
  <div style="font-size:25px;line-height:1.75;color:rgba(255,255,255,.84)">مجال <b>نواتج التعلم</b> (صدارة، قدراتي، أولمبياد النخبة)، ومجال <b>البيئة المدرسية</b>، ثم المنظومة الرقمية والختام.</div>
 </div>
 <div class="gcard" style="padding:44px 36px;border-color:rgba(232,101,10,.45);cursor:pointer;display:flex;flex-direction:column;justify-content:center" data-go="pf-index" data-a="up">
  <div class="gk" style="color:#FFB067">مرجع وملحق · الشرائح 155–156</div>
  <div class="gt" style="font-size:42px;margin:10px 0 18px">فهرس المنصات والملحق</div>
  <div style="font-size:25px;line-height:1.75;color:rgba(255,255,255,.84)">فهرس تفاعلي للمنصات حسب المستفيد، وقائمة الأدوات قيد التوثيق للرجوع السريع.</div>
 </div>
</div>
<div class="abs row" style="left:110px;bottom:124px;gap:14px" data-a="fade"><i class="bar4" style="background:{C['petrol']};box-shadow:0 0 0 1px rgba(255,255,255,.5)"></i><i class="bar4" style="background:{C['orange']}"></i><i class="bar4" style="background:{C['gold']}"></i><i class="bar4" style="background:{C['mint']}"></i></div>
''', dark=True, cls="sl-agenda")
    ORDER = ([W_IDX, A_IDX, 0,1,2,3,4,5,6,7] +
             [8,9,10, 34,35,36, 37,38,39, 40] + MAG +
             [11,12,17,13,14,15,16, 42,41,43,44] + ATH +
             [20,21,22,23,24] + SAD + QUD + [25,26, 45,46] + OLY +
             [27,28, 60,61,62, 29,30] +
             [31, 70, 68, 69] + [33, 67])
    DOMOF = {}
    for rng, d in [([34,35,36,37,38,39,40,63,64,65,66],1),([42,41,43,44,47,48,49,50],2),([51,52,53,54,55,56,57,45,46,58,59],3),([60,61,62],4)]:
        for i in rng: DOMOF[i] = d
    assert len(ORDER) == len(set(ORDER)), 'duplicate slide in ORDER'
    new = []
    for i in ORDER:
        sl = dict(slides[i]); sl['dom'] = DOMOF.get(i, sl['dom']); new.append(sl)
    slides = new

# ---------------- ASSEMBLE ----------------
css = open(BASE + '/style.css').read()
js = open(BASE + '/app.js').read()
secs = ''
for i, s in enumerate(slides):
    secs += f'<section class="slide{" dark" if s["dark"] else ""} {s["cls"]}" data-i="{i}" data-dom="{s["dom"]}" {s.get("attrs","")}>{s["html"]}<div class="grain"></div></section>\n'
html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>من الانطلاق إلى التميز — متوسطة وثانوية نخبة الشمال الأهلية</title><style>{css}</style></head><body>
<div id="stage">{secs}</div>
<div id="hud"><div id="prog"><i></i></div><div id="cnt"></div><button id="auto" title="تشغيل تلقائي (A)">▶ تلقائي</button></div>
<script src="js/gsap.min.js"></script><script>{js}</script></body></html>'''
if V2:   # index links of platforms now shown through their native chapter → jump to the chapter cover
    for _pf, _fn, _cv in [('pf-09', 'chapter_athar3.py', 'x3-01'), ('pf-10', 'chapter_sadara3.py', 'sd-01'), ('pf-11', 'chapter_qudrati3.py', 'qd-01'),
                          ('pf-12', 'chapter_olympiad3.py', 'ol-01'), ('pf-14', 'chapter_magazine3.py', 'mg-01')]:
        if _has(_fn): html = html.replace(f'data-go="{_pf}"', f'data-go="{_cv}"')
open(DECK + '/' + ('index.html' if V3 else 'index-v2-legacy.html' if V2 else 'index-v1-legacy.html'), 'w').write(html)
print('slides', len(slides))
