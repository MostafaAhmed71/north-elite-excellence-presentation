# «أثر» — native chapter built from the initiative report (exec'd inside gen.py, V2 only)
AG = "#FEAC24"; AM = "#2BE0C8"; AO = "#FE7A08"
RP = "img/rep/athar"

def fpage(pg, x, y, w, rot=-5, cap=True, dly=0, side="left"):
    h = w * 1132 / 1600
    c = f'<div class="fpcap">صفحة {pg:02d} من التقرير ⤢</div>' if cap else ''
    return f'''<div class="abs fpw" style="{side}:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px" data-a="zoom"><div class="fp" style="--r:{rot}deg;animation-delay:{dly}s" data-lb="{RP}/p-{pg:02d}.jpg"><img class="lz" data-src="{RP}/p-{pg:02d}.jpg" alt="صفحة من تقرير أثر"><i class="scan"></i></div>{c}</div>'''

def abg(extra=""):
    return f'''<div class="abs fill" style="background:radial-gradient(ellipse at 75% 15%,#0F4D49 0%,#06211F 55%,#020F0E 100%)"></div>
<div class="abs fill agrid"></div>{extra}'''

def ahead(kick, title, sub="", top=70, w=1100):
    s = f'<div class="abs" style="right:120px;top:{top+118}px;width:{w}px;font:500 26px/1.6 Cairo;color:rgba(255,255,255,.72)" data-a="up">{sub}</div>' if sub else ''
    return f'''<div class="abs kick" style="right:120px;top:{top}px;color:{AG}" data-a="up">{kick}</div>
<div class="abs" style="right:116px;top:{top+28}px;width:{w}px;font:800 66px/1.25 Cairo;color:#fff" data-a="up">{title}</div>{s}'''

K = "التعليم والتعلم · مبادرة أثر"

# 1 ── COVER
S(f'''{abg()}
<div class="abs" style="left:110px;top:150px;width:900px;height:637px;perspective:1600px">{fpage(1, 0, 0, 900, rot=-7, cap=False).replace('class="abs fpw"','class="abs fpw big"')}</div>
<div class="abs aring" style="right:330px;top:150px" data-a="zoom"><i></i><i></i></div>
<div class="abs kick" style="right:120px;top:110px;color:{AG}" data-a="up">{K}</div>
<div class="abs" style="right:112px;top:175px;font:800 230px/1 Cairo;color:#fff;text-shadow:0 0 80px rgba(43,224,200,.25)" data-a="up">أثر</div>
<div class="abs" style="right:124px;top:430px;font:800 54px Cairo;letter-spacing:22px;color:{AG};direction:ltr" data-a="up">ATHAR</div>
<div class="abs" style="right:120px;top:520px;width:700px;font:700 34px/1.5 Cairo;color:#fff" data-a="up">لا تبحث عن الإجابة… <span style="color:{AM}">ابحث عن الدليل</span></div>
<div class="abs" style="right:120px;top:640px;width:700px;display:flex;flex-direction:column;gap:14px">
 <div class="achip" data-a="card"><b>التصنيف</b>تجربة تعليمية تفاعلية قائمة على المحاكاة والتحقيق</div>
 <div class="achip" data-a="card"><b>الفئة المستهدفة</b>طلاب المرحلتين المتوسطة والثانوية</div>
 <div class="achip" data-a="card"><b>العام الدراسي</b>1448هـ · تقرير المبادرة (30 صفحة)</div></div>
''', dom=2, dark=True, cls="ath-1")

# 2 ── IDEA
needs = [("تنمية التفكير الناقد", "فحص المعلومات وتقييم الأدلة قبل إصدار الأحكام"), ("حل المشكلات", "مواقف تتطلب تحليل البدائل واختيار الحل المناسب"), ("التعلم النشط", "من متلقٍّ للمعلومة إلى مشارك في اكتشافها وتفسيرها"), ("التعاون والتواصل", "حوار وتبادل أفكار وتوزيع مسؤوليات داخل الفريق"), ("التقنية في التعلم", "بيئة رقمية تقدّم تجربة تفاعلية هادفة")]
nl = ''.join(f'<div class="aneed" data-a="up"><b>{i+1:02d}</b><div><h5>{a}</h5><p>{b}</p></div></div>' for i, (a, b) in enumerate(needs))
S(f'''{abg()}
{ahead(K + " · الفكرة", "لأن التفكير لا يُكتسب بالتلقين… بل بالممارسة", "", w=1700)}
<div class="abs" style="right:120px;top:250px;width:760px">{nl}</div>
<svg class="abs" style="left:110px;top:250px;width:860px;height:640px;overflow:visible" viewBox="0 0 860 640">
 <path data-draw d="M430 120 L170 470" stroke="{AG}" stroke-width="3" stroke-dasharray="6 10" fill="none"/>
 <path data-draw d="M430 120 L690 470" stroke="{AG}" stroke-width="3" stroke-dasharray="6 10" fill="none"/>
 <path data-draw d="M170 470 L690 470" stroke="{AG}" stroke-width="3" stroke-dasharray="6 10" fill="none"/></svg>
<div class="abs anode" style="left:530px;top:360px" data-a="pop"><b>القضية</b><span>موقف قصصي يتضمن لغزًا<br>يستدعي البحث والاستقصاء</span></div>
<div class="abs anode" style="left:270px;top:710px" data-a="pop"><b>الأدلة</b><span>معلومات وإفادات وقرائن<br>تُفحص ويُربط بينها</span></div>
<div class="abs anode" style="left:790px;top:710px" data-a="pop"><b>فرق التحقيق</b><span>تناقش الاحتمالات وتبني<br>الفرضيات وتختبرها</span></div>
<div class="abs" style="left:110px;top:930px;width:860px;text-align:center;font:600 22px Cairo;color:rgba(255,255,255,.6)" data-a="fade">محاور المبادرة · الطالب يُقيَّم على تحليل الأدلة وتبرير الاستنتاج، لا على الإجابة وحدها</div>
''', dom=2, dark=True, cls="ath-2")

# 3 ── GOALS (radial)
goals = [("التفكير الناقد", "التمييز بين الحقائق والافتراضات"), ("الاستدلال المنطقي", "تحليل المعطيات واكتشاف العلاقات"), ("حل المشكلات", "صياغة الفرضيات واختبار البدائل"), ("العمل الجماعي", "الحوار وتوزيع الأدوار وتحمّل المسؤولية"),
         ("التواصل", "مناقشة الأفكار وعرض النتائج والدفاع عنها"), ("التقنية في التعلم", "الأدوات الرقمية في البحث والتحليل"), ("بديل تربوي جاذب", "تشويق وتحدٍّ بدل الألعاب التقليدية"), ("القيم الأخلاقية", "الأمانة والتعاون واحترام الآخرين")]
cx, cy = 960, 610
gpos = [(1500, 300), (1560, 470), (1560, 640), (1500, 810), (420, 300), (360, 470), (360, 640), (420, 810)]
lines = ''.join(f'<path data-draw d="M{cx + (130 if x > cx else -130)} {cy} Q {(cx + x) / 2} {y} {x + (-170 if x > cx else 170)} {y}" stroke="rgba(254,172,36,.45)" stroke-width="2" fill="none"/>' for x, y in gpos)
gl = ''.join(f'<div class="abs agoal{" l" if x < cx else ""}" style="{"left" if x < cx else "right"}:{(1920 - x - 170) if x > cx else (x - 170)}px;top:{y - 44}px" data-a="card"><b>{i+1:02d}</b><div><h5>{a}</h5><p>{b}</p></div></div>' for i, ((a, b), (x, y)) in enumerate(zip(goals, gpos)))
S(f'''{abg()}
<div class="abs kick" style="left:0;right:0;top:70px;text-align:center;color:{AG}" data-a="up">{K} · الأهداف التفصيلية</div>
<div class="abs" style="left:0;right:0;top:100px;text-align:center;font:800 64px Cairo;color:#fff" data-a="up">ثمانية أهداف… هدف واحد: عقل يفكر بالدليل</div>
<svg class="abs" style="left:0;top:0;width:1920px;height:1080px;overflow:visible" viewBox="0 0 1920 1080">{lines}</svg>
<div class="abs atarget" style="left:{cx - 130}px;top:{cy - 130}px" data-a="zoom"><i></i><i></i><i></i><div><b>8</b><span>أهداف</span></div></div>
{gl}
''', dom=2, dark=True, cls="ath-3")

# 4 ── TEAM ROLES + MECHANISM
roles = [("قائد الفريق", "تنسيق العمل وإدارة النقاش والوقت"), ("محلل الأدلة", "فحص المعلومات واستخلاص القرائن"), ("مدقق الفرضيات", "اختبار توافق التفسيرات مع الأدلة"), ("موثق التحقيق", "تسجيل الملاحظات والفرضيات والنتائج"), ("المتحدث الرسمي", "عرض استنتاج الفريق وأدلته")]
import math
rc = (500, 600); R = 270
rb = ''
for i, (a, b) in enumerate(roles):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x = rc[0] + R * math.cos(ang); y = rc[1] + R * math.sin(ang)
    rb += f'<div class="abs arole" style="left:{x - 115:.0f}px;top:{y - 62:.0f}px" data-a="pop"><b>{a}</b><span>{b}</span></div>'
steps = [("استقبال القضية", "التعرف على القضية وسياقها وتحديد المشكلة"), ("تشكيل فرق التحقيق", "توزيع الطلاب وتعريف كل عضو بدوره"), ("جمع الأدلة والإفادات", "الاطلاع على المستندات واستخلاص المعلومات"), ("المناقشة والتحقق", "اختبار منطقية الاحتمالات قبل القرار"), ("إصدار القرار النهائي", "استنتاج مدعوم بالأدلة والحجج")]
st = ''.join(f'<div class="astep" data-a="up"><i>{i+1}</i><div><h5>{a}</h5><p>{b}</p></div></div>' for i, (a, b) in enumerate(steps))
S(f'''{abg()}
{ahead(K + " · آلية التنفيذ", "فريق تحقيق… وخمس محطات حتى القرار", "", w=1700)}
<div class="abs aring2" style="left:{rc[0] - 150}px;top:{rc[1] - 150}px" data-a="zoom"><div><b>فريق<br>التحقيق</b></div></div>
{rb}
<div class="abs astepbox" style="right:120px;top:240px;width:760px"><div class="astline" data-grow></div>{st}</div>
''', dom=2, dark=True, cls="ath-4")

# 5 ── CASES
cases = [("athar_p5", "راية لا تغيب", "تعزيز القيم الوطنية والانتماء", ["البحث والاستقصاء", "تحليل القرائن والاستنتاج", "التعاون والعمل الجماعي"], "الانتماء الوطني · المسؤولية · الاعتزاز بالهوية"),
         ("athar_p2", "الأثر المفقود", "الملاحظة الدقيقة والاستقصاء وحل المشكلات", ["دقة الملاحظة", "تصنيف الأدلة", "الربط المنطقي بين الأحداث"], "الأمانة · الصبر · التثبت قبل الحكم"),
         ("athar_p1", "التنمر الإلكتروني", "الوعي الرقمي والمسؤولية الاجتماعية", ["تحليل المواقف الرقمية", "التفكير الناقد", "اتخاذ القرار المسؤول"], "الاحترام · التعاطف · حماية الخصوصية")]
cc = ''
for k, (img, n, ax, sk, val) in enumerate(cases):
    cc += f'''<div class="acase" data-a="card"><div class="acimg"><div class="fp sm" style="--r:{[-4, 3, -2][k]}deg;animation-delay:{k * .7}s" data-lb="img/{img}.jpg"><img src="img/{img}.jpg" alt="{n}"></div></div>
<div class="acb"><span class="acn">قضية {k + 1:02d}</span><h4>{n}</h4><p class="acax">{ax}</p><ul>{''.join(f"<li>{x}</li>" for x in sk)}</ul><p class="acv">{val}</p></div></div>'''
S(f'''{abg()}
{ahead(K + " · ملفات القضايا التفاعلية", "ثلاث قضايا… لكلٍّ منها مهارة وقيمة", "", w=1700)}
<div class="abs acases" style="left:110px;right:110px;top:230px;bottom:60px">{cc}</div>
''', dom=2, dark=True, cls="ath-5")

# 6 ── PLAN + TEAM
phases = [("التخطيط", "الأهداف والقضايا وأدوات القياس", "قبل التنفيذ"), ("التجهيز التقني", "تهيئة المنصة والأدلة الرقمية والشاشات", "قبل التنفيذ"), ("التهيئة والتنظيم", "قواعد التحقيق وتشكيل الفرق والأدوار", "بداية التنفيذ"),
          ("تنفيذ التحقيق", "إطلاق القضايا وإدارة مراحل التحقيق", "أثناء التنفيذ"), ("المتابعة والتقويم", "ملاحظة أداء الفرق وتقييم المهارات", "أثناء التنفيذ وبعده"), ("التوثيق والتطوير", "الشواهد وتحليل النتائج والتقرير", "بعد التنفيذ")]
ph = ''.join(f'<div class="aph" data-a="up" style="--d:{i}"><span class="aphw">{w}</span><i>{i + 1:02d}</i><h5>{a}</h5><p>{b}</p></div>' for i, (a, b, w) in enumerate(phases))
team = [("محمد نصر الدين", "مدير المدرسة · المشرف العام", True), ("أحمد مدحت الأمين", "رائد النشاط · إعداد المبادرة وتنسيقها", True), ("مصطفى أحمد إسماعيل", "المسؤول التقني · تطوير المنصة", True),
        ("مكتوم فواز الشمري", "وكيل المدرسة · عضو لجنة", False), ("عمرو محمد نجم", "معلم · عضو لجنة", False), ("سلطان سمير الشمري", "معلم · عضو لجنة", False)]
tm = ''.join(f'<div class="atm{" k" if k else ""}" data-a="card"><b>{n}</b><span>{r}</span></div>' for n, r, k in team)
S(f'''{abg()}
{ahead(K + " · الخطة التشغيلية وفريق العمل", "ست مراحل… وفريق يعرف دوره", "", w=1700)}
<div class="abs aphase" style="left:110px;right:110px;top:240px"><div class="aphline" data-grow></div>{ph}</div>
<div class="abs kick" style="right:120px;top:640px;color:{AM}" data-a="up">فريق العمل</div>
<div class="abs ateam" style="left:110px;right:120px;top:690px">{tm}</div>
''', dom=2, dark=True, cls="ath-6")

# 7 ── NUMBERS
nums = [(2640, "مشاهدة لصفحات المنصة", AG), (1472, "زائرًا فريدًا تقريبًا", "#fff"), (1220, "جلسة بدأت التحقيق", AM), (550, "جلسة حلّت القضية", AO)]
nb = ''.join(f'<div class="anum" data-a="card"><b style="color:{c}" data-count="{v}" data-sep=",">{v:,}</b><span>{l}</span></div>' for v, l, c in nums)
S(f'''{abg()}
{ahead(K + " · أثر بالأرقام", "أرقام توثّق المشاركة… ومؤشرات تقيس التعلم", "", w=1700)}
<div class="abs anums" style="right:120px;top:250px;width:1000px">{nb}</div>
<div class="abs aprepost" style="right:120px;top:640px;width:1000px" data-a="up">
 <div class="kick" style="color:{AM}">قياس قبلي وبعدي لمهارات التفكير · 126 طالبًا</div>
 <div class="apb"><span>قبل</span><div><i style="background:rgba(255,255,255,.3)" data-wpx="{68.03 * 7.2:.0f}"></i></div><b>68.03%</b></div>
 <div class="apb"><span>بعد</span><div><i style="background:linear-gradient(270deg,{AM},#0E8A83)" data-wpx="{85.32 * 7.2:.0f}"></i></div><b style="color:{AM}">85.32%</b></div>
 <div class="apd">+17.29 <small>نقطة تحسن</small></div></div>
{fpage(21, 110, 300, 640, rot=-4)}
<div class="abs" style="left:110px;top:800px;width:640px;font:500 19px/1.6 Cairo;color:rgba(255,255,255,.55)" data-a="fade">أرقام الجلسات والزيارات من لوحة متابعة منصة «أثر» كما وردت في تقرير المبادرة. نتائج القياس القبلي والبعدي من شريحة «أثر» في هذا العرض.</div>
''', dom=2, dark=True, cls="ath-7")

# 8 ── KPIs + STANDARDS
kpis = ["المشاركة والوصول", "الإنجاز وإتمام المهام", "جودة التفكير والاستدلال", "التعاون والتفاعل", "اكتساب القيم التربوية", "رضا المستفيدين"]
kp = ''.join(f'<div class="akpi" data-a="pop"><i>{i + 1}</i>{k}</div>' for i, k in enumerate(kpis))
stds = [(1, "التخطيط والتنفيذ", "خطة تشغيلية وتوزيع مسؤوليات ومتابعة مراحل التنفيذ"), (1, "الأنشطة التربوية والقيم", "قضايا تعزز المسؤولية والانتماء الوطني والسلوك الإيجابي"),
        (2, "توظيف التقنية", "أدوات ومنصات رقمية لإدارة التحقيق ودعم التفاعل"), (2, "تقويم التعلم", "بطاقة تقدير لتحليل الأدلة والتفكير المنطقي والتعاون"),
        (2, "بناء خبرات التعلم", "تعلم نشط وطرح فرضيات وقرارات مبنية على الاستدلال"), (3, "التطور الشخصي والاجتماعي", "التعاون واحترام الرأي والمواطنة الرقمية والبحث الذاتي")]
DCc = {1: "#2BB3A3", 2: AO, 3: AG}; DNn = {1: "الإدارة المدرسية", 2: "التعليم والتعلم", 3: "نواتج التعلم"}
sd = ''.join(f'<div class="astd" style="--c:{DCc[d]}" data-a="card"><span>{DNn[d]}</span><h5>{t}</h5><p>{x}</p></div>' for d, t, x in stds)
S(f'''{abg()}
{ahead(K + " · القياس والمعايير", "نقيس بستة مؤشرات… ونرتبط بمعايير التقويم", "", w=1700)}
<div class="abs akpis" style="left:110px;top:250px;width:560px">{kp}</div>
<div class="abs astds" style="right:120px;top:250px;width:1080px;bottom:70px">{sd}</div>
''', dom=2, dark=True, cls="ath-8")

# 9 ── IMPACT + INNOVATION
imp = [("الأثر المعرفي", "تنمية التفكير والتحليل", "قراءة الأدلة والتمييز بين المعلومات والافتراضات والربط المنطقي"), ("الأثر المهاري", "تعزيز حل المشكلات", "دراسة المواقف واقتراح الحلول ومراجعة الفرضيات"),
       ("الأثر الاجتماعي", "التعاون والحوار", "تبادل الآراء وتوزيع الأدوار واحترام الاختلاف"), ("الأثر القيمي", "ترسيخ السلوك الإيجابي", "الأمانة والمسؤولية والانتماء والوعي بمخاطر التنمر الإلكتروني")]
ic = ''.join(f'<div class="aimp i{i}" data-a="card"><span>{a}</span><h4>{b}</h4><p>{c}</p></div>' for i, (a, b, c) in enumerate(imp))
inn = ["الطالب محقق لا متلقٍّ", "التعلم باللعب الهادف", "دمج التقنية بالتربية", "القيم في مواقف عملية"]
S(f'''{abg()}
{ahead(K + " · الأثر التربوي", "الأهم ما يتعلمه الطالب أثناء البحث عن الحقيقة", "", w=1700)}
<div class="abs aimpg" style="left:110px;right:120px;top:260px;height:560px">{ic}<div class="aimpc" data-a="zoom"><b>أثر</b></div></div>
<div class="abs row" style="left:110px;right:120px;top:870px;gap:14px;justify-content:center">{''.join(f'<span class="ainn" data-a="up">✦ {x}</span>' for x in inn)}</div>
<div class="abs" style="left:0;right:0;top:950px;text-align:center;font:600 20px Cairo;color:rgba(255,255,255,.55)" data-a="fade">جوانب التميز والابتكار في المبادرة كما وردت في التقرير</div>
''', dom=2, dark=True, cls="ath-9")

# 10 ── CHALLENGES → SUSTAINABILITY
ch = [("تفاوت قدرات الطلاب في التحليل", "قضايا متدرجة المستوى وأدلة مساندة"), ("تفاوت المشاركة داخل الفرق", "توزيع الأدوار وتدويرها بين الأعضاء"), ("محدودية وقت التحقيق", "تقسيم القضية إلى مراحل زمنية محددة"), ("صعوبة قياس المهارات والقيم", "بطاقة تقدير بمعايير سلوكية واضحة")]
cr = ''.join(f'<div class="achal" data-a="up"><div class="acq">{a}</div><i>←</i><div class="aca">{b}</div></div>' for a, b in ch)
recs = ["بنك قضايا تفاعلية بمستويات متنوعة", "تنفيذ القضايا لفصول ومجموعات إضافية", "دليل تشغيلي لنقل الخبرة", "متابعة لاحقة لاستمرار أثر المهارات", "قضايا جديدة مرتبطة بالقيم والمواطنة الرقمية", "توظيف آراء المستفيدين في التحسين"]
rc_ = ''.join(f'<div class="arec" data-a="pop"><b>{i + 1:02d}</b>{r}</div>' for i, r in enumerate(recs))
S(f'''{abg()}
{ahead(K + " · التحسين والاستدامة", "من تجربة مبتكرة… إلى ممارسة تربوية مستدامة", "", w=1700)}
<div class="abs kick" style="right:120px;top:235px;color:{AO}" data-a="up">كل تحدٍّ فرصة للتطوير</div>
<div class="abs" style="right:120px;top:285px;width:900px">{cr}</div>
<div class="abs kick" style="left:110px;top:235px;width:760px;text-align:right;color:{AM}" data-a="up">خطة التوسع والتوصيات</div>
<div class="abs arecs" style="left:110px;top:285px;width:760px">{rc_}</div>
<div class="abs kick" style="left:0;right:0;top:655px;text-align:center;color:rgba(255,255,255,.5)" data-a="fade">من صفحات التقرير · اضغط أي صفحة لتكبيرها</div>
{fpage(25, 330, 720, 360, rot=-5)}{fpage(26, 780, 705, 360, rot=2, dly=1.2)}{fpage(27, 1230, 720, 360, rot=5, dly=2.4)}
''', dom=2, dark=True, cls="ath-10")
