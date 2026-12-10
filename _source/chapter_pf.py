# Chapter: «منظومة النخبة الرقمية» — exec'd inside gen.py (uses S, C)
import json as _json, segno as _segno, io as _io

_PF = _json.load(open(BASE + '/platforms.json'))
_DROP = {'13-reviews', '14-math-lab'}
_LINKED = [p for p in _PF if p.get('url') and p['folder'] not in _DROP]
_OTHERS = [p for p in _PF if not p.get('url')]

ROLES = ["الإدارة", "المعلم", "الطالب", "ولي الأمر"]
ROLE_C = {"الإدارة": "#055E5B", "المعلم": "#E8650A", "الطالب": "#B97F00", "ولي الأمر": "#138A7C"}
DOMN = {1: "الإدارة المدرسية", 2: "التعليم والتعلم", 3: "نواتج التعلم", 4: "البيئة المدرسية"}
DOMC = {1: "#055E5B", 2: "#E8650A", 3: "#B97F00", 4: "#138A7C"}

# per platform (keyed by folder): domains it contributes to, core flag, real screenshots + captions, documented impact
META = {
 "01-institutional-hub": dict(d=[1], core=True, shots=[("01-nokhba-admin", "الواجهة الرئيسية: خريطة الجودة والتميز المدرسي"), ("01-nokhba-admin-02-facilities", "استعراض مجال البيئة المدرسية بمعاييره ومؤشراته وشواهده")]),
 "02-control": dict(d=[1, 2], core=True, shots=[("02-control-02-dashboard", "لوحة الكنترول الرئيسية"), ("02-control", "واجهة التصحيح الذكي: رفع صور أوراق الإجابة")]),
 "03-enjaz": dict(d=[1], core=False, shots=[]),
 "04-grades": dict(d=[2], core=False, shots=[]),
 "05-mutaba": dict(d=[2, 3], core=True, shots=[]),
 "06-teacher-tools": dict(d=[2], core=False, shots=[]),
 "07-weekly-plans": dict(d=[2, 1], core=False, shots=[]),
 "08-portfolio": dict(d=[3], core=True, shots=[("05-injazi", "متابعة أعمال المعلمين وشواهدهم (الأسماء محجوبة)")]),
 "09-athar": dict(d=[2, 4], core=True, shots=[("08-athar", "الواجهة الرئيسية: «عالم العقل»"), ("08-athar-02-player-entry", "تسجيل اللاعب قبل بدء الرحلة")],
                  impact=dict(before="68.03", after="85.32", delta="+17.29", note="نقطة تحسن · 126 طالبًا أكملوا القياسين", src="القياس القبلي والبعدي المعروض في شريحة «أثر» بهذا العرض")),
 "10-sadara": dict(d=[3], core=True, shots=[("07-sadara", "الواجهة الرئيسية: تعلّم. نافس. تصدّر."), ("07-sadara-02-student-entry", "دخول الطالب برقم الهوية")],
                   impact=dict(before="56", after="82", delta="+25.5", note="نقطة · مؤشر مبكر على 37 طالبًا (الثالث المتوسط)", src="مهارات وثيقة نواتج التعلم 2026 كما وردت في شريحة «منصات صنعناها لرفع النواتج»", pct=True)),
 "11-qudrati": dict(d=[3], core=True, shots=[("06-qudrati", "شاشة دخول الطالب"), ("06-qudrati-02-invite", "تفعيل دعوة الطالب للمنصة")]),
 "12-olympiad": dict(d=[3, 4], core=True, shots=[("09-olympiad", "دخول الطلاب وأولياء الأمور")]),
 "13-reviews": dict(d=[2], core=False, shots=[]),
 "14-math-lab": dict(d=[2], core=False, shots=[]),
 "15-permission": dict(d=[4], core=True, shots=[("10-exit", "لوحة التحكم: طلبات الخروج اليومية"), ("10-exit-02-guide", "دليل المنصة: الأدوار ومسار طلب الخروج")]),
 "16-magazine": dict(d=[1], core=False, shots=[("11-magazine", "الصفحة الرئيسية للمجلة الإلكترونية"), ("11-magazine-03-competition", "مسابقة «بعدسة وطن» داخل المجلة"), ("11-magazine-04-archive", "أرشيف الأنشطة حسب الأعوام الدراسية")]),
}

def _qr(url, dark="#0B3B39"):
    b = _io.BytesIO(); _segno.make(url, error='m').save(b, kind='svg', scale=1, border=1, dark=dark, light=None, xmldecl=False, svgns=True)
    s = b.getvalue().decode(); import re as _re
    w = _re.search(r'width="(\d+)"', s).group(1)
    s = _re.sub(r'width="\d+" height="\d+"', f'viewBox="0 0 {w} {w}" style="width:100%;height:100%;display:block" shape-rendering="crispEdges"', s, 1)
    return s

def _bframe(url, img, w, extra=""):
    h = w * 9 / 16
    return f'''<div class="bframe" style="width:{w}px;{extra}"><div class="bbar"><i></i><i></i><i></i><span>{url.replace("https://","")}</span></div>
<div style="width:{w}px;height:{h:.0f}px;background:#F3F5F4"><img class="lz" data-src="img/plat/{img}.png" alt="لقطة واجهة حقيقية" style="width:100%;height:100%;object-fit:contain;display:block"></div></div>'''

def _nav():
    if V2: return ''
    return '''<div class="pfnav"><span data-go="pf-index">☰ الفهرس</span><span data-go="sl-next">تجاوز الفصل ↞</span></div>'''

def _bens(p):
    return '|'.join(r for r in ROLES if r in p['benefits'])

N = len(_LINKED)
PLACE = {'01-institutional-hub':1,'02-control':1,'03-enjaz':1,'16-magazine':1,'05-mutaba':2,'04-grades':2,'06-teacher-tools':2,'07-weekly-plans':2,'09-athar':2,'10-sadara':3,'11-qudrati':3,'08-portfolio':3,'12-olympiad':3,'15-permission':4}

# ---- 1. chapter opener ----
S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 75% 20%,#0E6A64 0%,#063331 50%,#021C1B 100%)"></div>
<div class="abs" style="left:110px;top:150px;width:780px;display:grid;grid-template-columns:repeat(8,1fr);gap:14px;opacity:.9" data-a="fade">
{''.join(f'<div style="aspect-ratio:1;border-radius:14px;background:{"rgba(254,172,36,.9)" if i < N else "rgba(255,255,255,.09)"};box-shadow:{"0 0 24px rgba(254,172,36,.35)" if i < N else "none"}"></div>' for i in range(37))}
</div>
<div class="abs" style="left:110px;top:690px;width:780px;display:flex;gap:30px;font-size:22px;color:rgba(255,255,255,.75)" data-a="fade"><span><b style="display:inline-block;width:16px;height:16px;border-radius:5px;background:#FEAC24;margin-left:8px;vertical-align:middle"></b>تُستعرض في هذا الفصل</span><span><b style="display:inline-block;width:16px;height:16px;border-radius:5px;background:rgba(255,255,255,.2);margin-left:8px;vertical-align:middle"></b>منصات أخرى في المنظومة</span></div>
<div class="abs kick" style="right:120px;top:200px;color:#FEAC24" data-a="up">فصل خاص · التحول الرقمي</div>
<div class="abs" style="right:112px;top:250px;width:860px;color:#fff;font-weight:800;font-size:112px;line-height:1.1" data-a="up">منظومة النخبة الرقمية</div>
<div class="abs" style="right:120px;top:520px;width:820px;font-size:30px;line-height:1.6;color:rgba(255,255,255,.85)" data-a="up">منصات بُنيت داخل مدارس نخبة الشمال لخدمة الإدارة والمعلم والطالب وولي الأمر.</div>
<div class="abs row" style="right:120px;top:650px;gap:60px;color:#fff" data-a="up">
 <div><div style="font-weight:800;font-size:96px;line-height:1;color:#FEAC24" data-count="37">37</div><div style="font-size:22px;opacity:.8;margin-top:8px">منصة وأداة على مستوى<br>مدارس نخبة الشمال</div></div>
 <div><div style="font-weight:800;font-size:96px;line-height:1" data-count="{N}">{N}</div><div style="font-size:22px;opacity:.8;margin-top:8px">منصة<br>تُستعرض هنا</div></div>
 <div><div style="font-weight:800;font-size:96px;line-height:1;color:#7FE0D3" data-count="4">4</div><div style="font-size:22px;opacity:.8;margin-top:8px">فئات مستفيدة</div></div></div>
<div class="abs row" style="right:120px;top:900px;gap:16px" data-a="up"><span class="pfbtn solid" data-go="pf-index">ابدأ الاستعراض</span><span class="pfbtn" data-go="sl-next">تجاوز الفصل ↞</span></div>
<div class="abs" style="left:110px;bottom:60px;width:780px;font-size:18px;color:rgba(255,255,255,.5)" data-a="fade">العدد يشمل منصات جميع مراحل مدارس نخبة الشمال، ولا يعبّر عن عدد المستفيدين.</div>
''', dark=True, cls="pf-open", attrs='data-dur="20"')

# ---- 2. index by beneficiary ----
tiles = ''
for k, p in enumerate(_LINKED, 1):
    m = META[p['folder']]
    dots = ''.join(f'<i title="{r}" style="background:{ROLE_C[r]}"></i>' for r in ROLES if r in p['benefits'])
    badge = '<em class="ok">لقطات حقيقية</em>' if m['shots'] else '<em>التوثيق البصري قيد الإعداد</em>'
    tiles += f'<div class="pftile" data-go="pf-{k:02d}" data-ben="{_bens(p)}"><b>{k:02d}</b><h4>{p["name"]}</h4><p>{p["description"]}</p><div class="pfdots">{dots}</div>{badge}</div>'
S(f'''
<div class="abs blob" style="left:-250px;top:-300px;width:800px;height:800px;background:{C['mint']};opacity:.14"></div>
<div class="abs kick" style="right:100px;top:60px;color:{C['oranget']}" data-a="up">منظومة النخبة الرقمية · الفهرس</div>
<div class="abs h1" style="right:100px;top:96px;font-size:64px" data-a="up">{N} منصة… اختر حسب المستفيد</div>
<div class="abs row pffilter" style="left:100px;top:118px;gap:10px" data-a="up">
 <span class="on" data-filter="">الكل</span>{''.join(f'<span data-filter="{r}"><i style="background:{ROLE_C[r]}"></i>{r}</span>' for r in ROLES)}</div>
<div class="abs pfgrid" style="left:100px;right:100px;top:225px;bottom:70px" data-a="fade">{tiles}<div class="pftile pfmore" data-go="pf-more" style="grid-column:span {16-N};background:#0B3B39;color:#fff"><h4 style="color:#fff">+{len(_OTHERS)-1} منصة وأداة أخرى</h4><p style="color:rgba(255,255,255,.75)">مدرجة في الملف المرجعي وقيد التوثيق · اضغط لعرض القائمة</p></div></div>
<div class="abs row" style="left:100px;right:100px;bottom:22px;justify-content:space-between;font-size:18px;color:{C['muted']}" data-a="fade"><span>اضغط على أي منصة للانتقال إلى فصلها · الأوصاف والفوائد من الملف المرجعي للمنصات</span><span class="pfnav2"><span data-go="pf-more">منصات أخرى قيد التوثيق</span> · <span data-go="sl-next">تجاوز الفصل ↞</span></span></div>
''', cls="pf-index", attrs='data-dur="20"')

# ---- 3. per platform mini-chapters ----
for k, p in enumerate(_LINKED, 1):
    m = META[p['folder']]; url = p['url']; shots = m['shots']; ns = 1 + len(shots) + (1 if m.get('impact') else 0)
    dur = 30 if m['core'] else 15
    dchips = ''.join(f'<span style="border-color:{DOMC[d]};color:{DOMC[d]}">{DOMN[d]}</span>' for d in m['d'])
    bcards = ''.join(f'<div class="pfben"><b style="color:{ROLE_C[r]}"><i style="background:{ROLE_C[r]}"></i>{r}</b><span>{p["benefits"][r]}</span></div>' for r in ROLES if r in p['benefits'])
    head = f'<div class="abs kick" style="right:110px;top:70px;color:{C["oranget"]}" data-a="up">' + (f'{DOMN[PLACE[p["folder"]]]} · منصة رقمية داعمة' if V2 else f'منظومة النخبة الرقمية · المنصة {k:02d} من {N}') + '</div>'
    if shots:
        left = f'<div class="abs" style="left:90px;top:230px" data-a="zoom">{_bframe(url, shots[0][0], 900)}</div><div class="abs" style="left:90px;top:800px;width:900px;font-size:20px;color:{C["muted"]}" data-a="fade">{shots[0][1]} · لقطة من الواجهة الفعلية</div>'
    else:
        left = f'''<div class="abs" style="left:90px;top:215px" data-a="zoom">
 <div class="bframe" style="width:900px"><div class="bbar"><i></i><i></i><i></i><span>{url.replace("https://","")}</span></div>
  <div style="width:900px;height:506px;background:linear-gradient(155deg,#FFFDF7,#F3EFE0);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;border-top:1px solid rgba(11,59,57,.08)">
   <div style="width:74px;height:74px;border-radius:22px;background:rgba(5,94,91,.09);border:2px dashed rgba(5,94,91,.3);display:grid;place-items:center;font-size:34px;color:{C['petrol']}">▣</div>
   <div style="font:800 30px Cairo;color:{C['ink']}">ضع لقطة المنصة هنا</div>
   <div style="font:600 19px Cairo;color:{C['muted']}">{p['name']}</div>
  </div>
 </div>
</div>
<div class="abs pfqr" style="left:90px;top:768px;width:900px;height:142px;flex-direction:row;justify-content:flex-start;gap:24px;padding:14px 24px" data-a="up">
 <div style="width:112px;height:112px;padding:8px;background:#fff;border-radius:14px;box-shadow:0 12px 24px -14px rgba(11,59,57,.35);flex:none">{_qr(url)}</div>
 <div style="text-align:right">
  <div style="font:800 22px Cairo;color:{C['petrol']}">امسح للزيارة</div>
  <div style="font:700 20px Cairo;color:{C['ink']};direction:ltr;text-align:right;margin-top:2px">{url.replace("https://","")}</div>
 </div>
</div>'''
    S(f'''
<div class="abs blob" style="left:-260px;bottom:-320px;width:900px;height:900px;background:{DOMC[m['d'][0]]};opacity:.12"></div>
{_nav()}{head}
<div class="abs" style="right:104px;top:150px;width:780px;font-weight:800;font-size:68px;line-height:1.2;color:{C['ink']}" data-a="up">{p['name']}</div>
<div class="abs" style="right:110px;top:{340 if len(p['name'])>22 else 255}px;width:780px" data-a="up">
 <div class="pfurl">{url.replace("https://","")}</div>
 <div style="font-size:30px;line-height:1.6;color:{C['text']};margin:22px 0 30px">{p['description']}</div>
 <div class="kick" style="color:{C['petrol']};margin-bottom:12px">المستفيدون والفائدة</div>
 <div class="pfbens">{bcards}</div>
 <div class="pfdom"><b>يسهم في مجال:</b>{dchips}</div>
</div>
{left}
<div class="abs" style="left:90px;bottom:44px;font-size:18px;color:{C['muted']}" data-a="fade">المشهد 1 من {ns} · الإسهام في المجالات هدف تصميمي وليس قياس أثر</div>
''', cls=f"pf-{k:02d}", attrs=f'data-dur="{dur}"')
    # large real-interface scenes (all screenshots, first one included, big)
    for j, (img, cap) in enumerate(shots, 2):
        S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 50% 0%,#0E5A55,#06201F 70%)"></div>
{_nav()}
<div class="abs" style="right:210px;top:30px;color:#FEAC24;font-size:26px;font-weight:800" data-a="up">{"" if V2 else f"{k:02d} · "}{p['name']}</div>
<div class="abs" style="left:50%;top:86px;transform:translateX(-50%)" data-a="zoom">{_bframe(url, img, 1500)}</div>
<div class="abs" style="left:210px;right:210px;top:996px;text-align:center;color:#fff;font-size:28px;font-weight:700" data-a="up">{cap}</div>
<div class="abs" style="right:210px;top:1040px;font-size:15px;color:rgba(255,255,255,.45)" data-a="fade">المشهد {j} من {ns} · لقطة من الواجهة الفعلية دون بيانات شخصية</div>
''', dark=True, cls=f"pf-{k:02d}-s{j}", attrs=f'data-dur="{dur}"')
    imp = m.get('impact')
    if imp:
        suf = '%' if imp.get('pct') else '%'
        S(f'''
<div class="abs fill" style="background:radial-gradient(ellipse at 80% 20%,#0E6A64,#041F1E 70%)"></div>
{_nav()}
<div class="abs kick" style="right:120px;top:150px;color:#FEAC24" data-a="up">{"" if V2 else f"{k:02d} · "}{p['name']} · أثر موثق</div>
<div class="abs" style="right:112px;top:200px;color:#fff;font-weight:800;font-size:80px" data-a="up">ماذا تغيّر؟</div>
<div class="abs row" style="right:120px;top:350px;gap:60px;align-items:flex-end;color:#fff" data-a="up">
 <div><div style="font-size:26px;opacity:.7">قبل</div><div style="font-weight:800;font-size:110px;line-height:1;opacity:.55"><span data-count="{imp['before']}" data-dec="{2 if '.' in imp['before'] else 0}" data-suf="%">{imp['before']}%</span></div></div>
 <div style="font-size:70px;opacity:.5;padding-bottom:14px">←</div>
 <div><div style="font-size:26px;opacity:.7">بعد</div><div style="font-weight:800;font-size:110px;line-height:1;color:#7FE0D3"><span data-count="{imp['after']}" data-dec="{2 if '.' in imp['after'] else 0}" data-suf="%">{imp['after']}%</span></div></div></div>
<div class="abs" style="right:120px;top:540px;width:900px;text-align:right;color:#fff" data-a="zoom"><div style="font-weight:800;font-size:200px;line-height:1;color:#FE7A08;text-shadow:0 0 80px rgba(254,122,8,.4);direction:ltr;display:inline-block">{imp['delta']}</div><div style="font-size:32px;line-height:1.5;opacity:.9;margin-top:6px">{imp['note']}</div></div>
<div class="abs" style="left:170px;top:250px;width:560px;height:620px" data-a="fade">
 <div class="abs" style="left:0;right:0;bottom:60px;height:2px;background:rgba(255,255,255,.2)"></div>
 <div class="abs" style="right:60px;bottom:62px;width:170px;height:{float(imp['before'])*5:.0f}px;border-radius:18px 18px 0 0;background:rgba(255,255,255,.22)"></div>
 <div class="abs" style="left:60px;bottom:62px;width:170px;height:{float(imp['after'])*5:.0f}px;border-radius:18px 18px 0 0;background:linear-gradient(180deg,#7FE0D3,#0E8A83);box-shadow:0 0 50px rgba(43,224,200,.35)"></div>
 <div class="abs" style="left:60px;bottom:62px;width:170px;height:{(float(imp['after'])-float(imp['before']))*5:.0f}px;top:auto;transform:translateY(-{float(imp['before'])*5:.0f}px);border-radius:18px 18px 0 0;background:repeating-linear-gradient(135deg,rgba(254,122,8,.9) 0 10px,rgba(254,122,8,.55) 10px 20px)"></div>
 <div class="abs" style="right:60px;bottom:10px;width:170px;text-align:center;color:rgba(255,255,255,.7);font-size:24px">قبل</div>
 <div class="abs" style="left:60px;bottom:10px;width:170px;text-align:center;color:#fff;font-size:24px;font-weight:700">بعد</div>
</div>
<div class="abs" style="right:120px;bottom:90px;width:1100px;font-size:22px;color:rgba(255,255,255,.6)" data-a="fade">المصدر: {imp['src']}.</div>
''', dark=True, cls=f"pf-{k:02d}-impact", attrs=f'data-dur="{dur}"')

# ---- 4. other platforms (no link / no evidence) ----
_others = [p for p in _OTHERS if 'الابتدائية' not in p['name']]
_prim = [p for p in _OTHERS if 'الابتدائية' in p['name']]
chips = ''.join(f'<div class="pfo"><b>{p["name"]}</b><span>{p["description"]}</span></div>' for p in _others)
S(f'''
<div class="abs blob" style="right:-250px;top:-300px;width:800px;height:800px;background:{C['gold']};opacity:.14"></div>
<div class="abs kick" style="right:100px;top:60px;color:{C['oranget']}" data-a="up">منظومة النخبة الرقمية · ملحق</div>
<div class="abs h1" style="right:100px;top:96px;font-size:60px" data-a="up">منصات وأدوات أخرى قيد التوثيق</div>
<div class="abs" style="right:100px;top:190px;width:1500px;font-size:24px;color:{C['muted']}" data-a="up">مدرجة في الملف المرجعي دون رابط مباشر أو شاهد بصري؛ تُستعرض عند اكتمال توثيقها.</div>
<div class="abs pfogrid" style="left:100px;right:100px;top:250px;bottom:90px" data-a="fade">{chips}</div>
<div class="abs row" style="left:100px;right:100px;bottom:34px;justify-content:space-between;font-size:18px;color:{C['muted']}" data-a="fade"><span>{"، ".join(p["name"] for p in _prim)}: خاصة بالمرحلة الابتدائية، وخارج نطاق هذا العرض.</span><span class="pfnav2"><span data-go="pf-index">☰ الفهرس</span> · <span data-go="sl-next">متابعة العرض ↞</span></span></div>
''', cls="pf-more", attrs='data-dur="15"')
