from typing import TYPE_CHECKING, Any
if TYPE_CHECKING:
    BASE: str = ""
    P_: str = ""; O_: str = ""; G_: str = ""; M_: str = ""; I_: str = ""; MU: str = ""
    def begin(*a: Any, **kw: Any) -> None: ...
    def X(*a: Any, **kw: Any) -> None: ...
    def end() -> None: ...
    def H(*a: Any, **kw: Any) -> str: ...
    def BL() -> str: ...
    def DK() -> str: ...
    def IC(*a: Any, **kw: Any) -> str: ...

exec(open(BASE + '/x4_kit.py', encoding='utf-8').read(), globals())
begin('قدراتي', 'QUDRATI', 21, 'qd', 3)

# ============ 01 COVER (dark) ============
X(f'''{DK()}
<div class="abs" style="right:110px;top:72px;padding:10px 26px;border-radius:99px;background:rgba(254,172,36,.14);border:1px solid rgba(254,172,36,.35);color:{G_};font:800 22px Cairo" data-a="up">متوسطة وثانوية نخبة الشمال الأهلية · العام الدراسي 1448هـ</div>
<div class="abs x4word" style="right:110px;top:175px;margin-top:0;font-size:200px;line-height:1.15" data-a="zoom">قدراتي</div>
<div class="abs" style="right:120px;top:445px;font:800 32px Cairo;letter-spacing:10px;color:{M_}" data-a="up">Q U D R A T I</div>
<div class="abs" style="right:115px;top:505px;width:890px;font:800 46px/1.4 Cairo;color:#fff" data-a="up">لكل طالب قدرات وطموح <span style="color:{G_}">يستحق الدعم</span>، ومستقبل <span style="color:#7FD6CB">يستحق الاستثمار</span></div>
<div class="abs" style="right:115px;top:645px;width:840px;font:500 24px/1.6 Cairo;color:rgba(255,255,255,.78)" data-a="up">منظومة رقمية متكاملة لبناء جاهزية طلاب المرحلة الثانوية لاختبار القدرات العامة (كمي ولفظي).</div>
<div class="abs" style="left:90px;top:105px;width:820px;height:690px">
 <div class="abs sd-shot" style="left:160px;top:0;width:640px;height:400px;transform:rotate(2deg)" data-a="zoom"><img src="img/plat/qudrati/02-student-home.jpg" data-lb="img/plat/qudrati/02-student-home.jpg" alt=""><span class="cap">لوحة الطالب الذكية</span></div>
 <div class="abs sd-shot" style="left:0;top:240px;width:540px;height:340px;transform:rotate(-3deg);z-index:2" data-a="zoom"><img src="img/plat/qudrati/01-admin-analytics.jpg" data-lb="img/plat/qudrati/01-admin-analytics.jpg" alt=""><span class="cap">تقارير الإدارة · +21.15% تحسن</span></div>
 <div class="abs sd-shot" style="left:360px;top:375px;width:430px;height:270px;transform:rotate(1.5deg);z-index:3" data-a="zoom"><img src="img/plat/qudrati/10-simulator-exam.jpg" data-lb="img/plat/qudrati/10-simulator-exam.jpg" alt=""><span class="cap">المحاكي الزمني</span></div>
</div>
<div class="abs x4strip" style="left:110px;right:110px;bottom:70px">
 <div><b data-count="5568" data-sep="1">0</b><span>سؤالًا في البنك (2,500 لفظي · 3,068 كمي)</span></div>
 <div><b data-count="9">0</b><span>مهارات تدريبية أساسية</span></div>
 <div><b data-count="2">0</b><span>مساران: كمي ولفظي</span></div>
 <div><b data-count="21.15" data-dec="2" data-suf="%">0</b><span>متوسط التحسن (التشخيصي ← المحاكي)</span></div>
</div>''', "", dark=True)

# ============ 02 HOOK & PHILOSOPHY (dark) ============
_phil = [
    ("01", "التشخيص", "اكتشاف المستوى الفعلي للطالب في المهارات الكمية واللفظية.", P_, "search"),
    ("02", "التخطيط", "تحديد المسار التدريبي الذكي المناسب وفق موعد الاختبار.", O_, "target"),
    ("03", "التدريب", "تنمية المهارات ومعالجة نقاط الضعف ودفتر الأخطاء.", M_, "bulb"),
    ("04", "التقويم", "اختبار مستوى الأداء بالمحاكي وقياس التحسن المستمر.", G_, "chart"),
]
X(f'''{DK()}
<div class="abs kick" style="right:110px;top:110px;color:{G_}" data-a="up">مبادرة قدراتي · فلسفة المبادرة</div>
<div class="abs x4strike" style="right:110px;top:190px" data-a="up">التدريب التقليدي الموحد للجميع… لا يراعي الفروق الفردية</div>
<div class="abs" style="right:110px;top:275px;width:1680px;font:800 72px/1.25 Cairo;color:#fff" data-a="up">الانتقال إلى <span style="color:{G_}">التدريب الفردي الموجّه</span> وفق احتياج كل طالب</div>
<div class="abs" style="right:110px;left:110px;top:450px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px">
{''.join(f'<div style="padding:32px 28px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);position:relative" data-a="card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:18px"><div style="width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:{c}">{IC(ic, 32, "#fff" if c != G_ else I_)}</div><b style="font:800 44px Cairo;color:rgba(255,255,255,.22)">{n}</b></div><h4 style="margin:0 0 10px;font:800 32px Cairo;color:#fff">{t}</h4><p style="margin:0;font:500 21px/1.65 Cairo;color:rgba(255,255,255,.78)">{d}</p></div>' for n, t, d, c, ic in _phil)}
</div>''', "", dark=True)

# ============ 03 INTRODUCTION ============
_intro = [
    ("تطوير نواتج التعلم", "رفع الجاهزية الأكاديمية لطلاب ثانوية نخبة الشمال الأهلية لاختبار القدرات العامة.", P_, "flag"),
    ("رحلة تعليمية متكاملة", "تبدأ بالتشخيص وتحديد القوة والتحسين، ثم خطة فردية، وتستمر بمتابعة التقدم.", O_, "chart"),
    ("توظيف التقنية والبيانات", "تدريب موجه، اختبارات محاكية، وتغذية راجعة فورية تراعي الفروق الفردية.", M_, "monitor"),
    ("شراكة المعلم والإدارة والأسرة", "أدوات رقمية تدعم القرارات التربوية القائمة على البيانات وتعزز التواصل الأسري.", G_, "users"),
]
X(f'''{BL()}{H("المقدمة", "التميز الحقيقي يُقاس بالأثر في تعلم الطالب ومستقبله")}
<div class="abs x4quote" style="right:110px;top:255px;width:620px;height:710px" data-a="zoom"><em>“</em><b>بيئة تعليمية تفاعلية <span style="color:#FEAC24">مجانية</span> تتيح التدريب في أي وقت ومن أي مكان.</b><div class="x3stamp">نحو مستقبل أكثر تميزًا</div></div>
<div class="abs x4pts sm" style="left:110px;top:265px;width:960px">
{''.join(f'<div style="--c:{c}" data-a="up"><i>{IC(ic, 34, "#fff" if c != G_ else I_)}</i><div><h5>{t}</h5><p>{d}</p></div></div>' for t, d, c, ic in _intro)}
</div>''', "")

# ============ 04 NUMBERS & 8 VALUES ============
_vals = [
    ("التميز والإتقان", P_), ("الابتكار والتطوير", O_),
    ("المثابرة والطموح", M_), ("تكافؤ الفرص", G_),
    ("التحسين المستمر", P_), ("المسؤولية الذاتية", O_),
    ("الشراكة والتكامل", M_), ("الخصوصية والأمان", G_),
]
X(f'''{BL()}{H("الهوية والأرقام", "قدراتي في أرقام… والقيم الحاكمة الثماني")}
<div class="abs" style="right:110px;top:250px;width:540px;display:flex;flex-direction:column;gap:22px">
 <div class="sd-val" style="--c:{P_};padding:26px 30px" data-a="card"><h5 style="font-size:56px;margin:0">~5,000</h5><p style="font-size:22px">سؤالًا تقريبًا في البنك المصدري (تجاوز 5,568 في المنصة الحية)</p></div>
 <div class="sd-val" style="--c:{G_};padding:26px 30px" data-a="card"><h5 style="font-size:56px;margin:0;color:#C25A00">2</h5><p style="font-size:22px">مساران تدريبيان متكاملان: القسم الكمي والقسم اللفظي</p></div>
 <div class="sd-val" style="--c:{O_};padding:26px 30px" data-a="card"><h5 style="font-size:56px;margin:0">9</h5><p style="font-size:22px">مهارات تدريبية رئيسية (5 لفظية + 4 كمية)</p></div>
</div>
<div class="abs" style="left:110px;top:250px;width:1100px;bottom:85px;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(4,1fr);gap:20px">
{''.join(f'<div class="sd-val" style="--c:{c};display:flex;align-items:center;gap:18px;padding:20px 28px" data-a="card"><b style="position:static;font-size:38px;opacity:.45">{i + 1:02d}</b><h5 style="margin:0;font-size:28px">{v}</h5></div>' for i, (v, c) in enumerate(_vals))}
</div>''', "")

# ============ 05 LIVE PLATFORM 1: ADMIN ANALYTICS & STUDENT HOME (dark) ============
X(f'''{DK()}{H("من داخل المنصة · 1 من 4", "لوحة القيادة الإدارية وتجربة الطالب الحية", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:820px;height:505px" data-a="zoom"><img src="img/plat/qudrati/01-admin-analytics.jpg" data-lb="img/plat/qudrati/01-admin-analytics.jpg" alt=""><span class="cap">تقارير الإدارة · متابعة الالتزام ونقاط الضعف</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:820px;height:505px" data-a="zoom"><img src="img/plat/qudrati/02-student-home.jpg" data-lb="img/plat/qudrati/02-student-home.jpg" alt=""><span class="cap">الواجهة الرئيسية للطالب · الدرجة التقديرية</span></div>
<div class="abs sd-eq" style="left:110px;right:110px;bottom:70px">
 <div data-a="up"><span style="color:{G_}">+21.15%</span><small>متوسط التحسن (التشخيصي ← المحاكي)</small></div>
 <em>·</em>
 <div data-a="up"><span style="color:#7FD6CB">69.79%</span><small>متوسط القسم اللفظي (2,500 سؤال)</small></div>
 <em>·</em>
 <div data-a="up"><span style="color:{O_}">46.54%</span><small>متوسط القسم الكمي (3,068 سؤالًا)</small></div>
 <em>·</em>
 <div style="background:rgba(254,172,36,.14);border-color:rgba(254,172,36,.45)" data-a="up"><span style="color:{G_}">متابعة لحظية</span><small>حصر غير المتدربين وأضعف 3 مهارات</small></div>
</div>''', "", dark=True)

# ============ 06 LIVE PLATFORM 2: SMART STUDY PLAN ============
_plan_ui = [
    ("01 · البداية", "03-study-plan-intro.png", "أنشئ خطة تدريب حتى يوم اختبارك", "عدّاد ليوم الاختبار، هدف يومي واضح، ومراحل مرتبة من التأسيس للمراجعة.", P_),
    ("02 · المعالج الذكي", "04-study-plan-wizard.jpg", "تخصيص الموعد وساعات المذاكرة", "تحديد تاريخ الاختبار وأيام المراجعة وعدد ساعات المذاكرة اليومية (4 خطوات).", O_),
    ("03 · الخطة النشطة", "05-study-plan-active.jpg", "4 مراحل متتابعة حتى الاختبار", "التأسيس ← التدريب المكثف ← المحاكيات ← مراجعة ما قبل الاختبار.", M_),
]
X(f'''{BL()}{H("من داخل المنصة · 2 من 4", "الخطة التدريبية الذكية حتى يوم الاختبار")}
<div class="abs sd-flow3" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-fc" style="--c:{c}" data-a="card"><div class="imgbox"><img src="img/plat/qudrati/{im}" data-lb="img/plat/qudrati/{im}" alt=""></div><span class="step">{st}</span><h5>{t}</h5><p>{d}</p></div>' for st, im, t, d, c in _plan_ui)}
</div>''', "")

# ============ 07 LIVE PLATFORM 3: GUIDED TRAINING, ERROR NOTEBOOK, RULES ============
_train_ui = [
    ("01 · خريطة المهارات", "06-guided-training.jpg", "التدريب الموجه (9 مهارات)", "5 مهارات لفظية + 4 مهارات كمية مع تحديد الأولويات ونسبة الإتقان.", P_),
    ("02 · دفتر أخطائي", "07-error-notebook.jpg", "التعلم من الأخطاء حتى الإتقان", "تجميع الأخطاء حسب المهارة ومراجعتها حتى الإجابة الصحيحة مرتين متتاليتين.", O_),
    ("03 · ورقة القواعد", "08-rules-sheet.png", "مرجع رقمي شامل للقواعد", "تجميع قوانين الكمي واستراتيجيات اللفظي لتسهيل الاستيعاب والمراجعة.", G_),
]
X(f'''{BL()}{H("من داخل المنصة · 3 من 4", "التدريب الموجه، دفتر الأخطاء، وورقة القواعد")}
<div class="abs sd-flow3" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-fc" style="--c:{c}" data-a="card"><div class="imgbox"><img src="img/plat/qudrati/{im}" data-lb="img/plat/qudrati/{im}" alt=""></div><span class="step">{st}</span><h5>{t}</h5><p>{d}</p></div>' for st, im, t, d, c in _train_ui)}
</div>''', "")

# ============ 08 LIVE PLATFORM 4: SIMULATOR EXAM (dark) ============
X(f'''{DK()}{H("من داخل المنصة · 4 من 4", "الاختبار المحاكي الزمني… كالاختبار الفعلي", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:1080px;height:665px" data-a="zoom"><img src="img/plat/qudrati/10-simulator-exam.jpg" data-lb="img/plat/qudrati/10-simulator-exam.jpg" alt=""><span class="cap">واجهة الاختبار المحاكي · 48 سؤالًا · مؤقت 50 دقيقة</span></div>
<div class="abs" style="left:110px;top:245px;width:580px;bottom:105px;display:flex;flex-direction:column;gap:22px;justify-content:center">
 <div style="padding:28px 30px;border-radius:26px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 32px Cairo;color:{G_}">إدارة الوقت والتصفح</b>
  <p style="margin:8px 0 0;font:500 21px/1.6 Cairo;color:rgba(255,255,255,.82)">مؤقت زمني حقيقي، لوحة تصفح سريعة لـ 48 سؤالًا، وإمكانية وضع علامة للمراجعة.</p>
 </div>
 <div style="padding:28px 30px;border-radius:26px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 32px Cairo;color:#7FD6CB">المسودة الرقمية</b>
  <p style="margin:8px 0 0;font:500 21px/1.6 Cairo;color:rgba(255,255,255,.82)">مساحة تفاعلية لتدوين خطوات الحل الرياضي وتنمية مهارات حل المشكلات.</p>
 </div>
 <div style="padding:28px 30px;border-radius:26px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 32px Cairo;color:{O_}">قياس الأثر التراكمي</b>
  <p style="margin:8px 0 0;font:500 21px/1.6 Cairo;color:rgba(255,255,255,.82)">منحنى تطور درجات المحاكي مقارنة بالتشخيصي وتقارير قابلة للتصدير PDF/CSV.</p>
 </div>
</div>''', "", dark=True)

# ============ 09 DETAILED GOALS (8) ============
_goals = [
    ("تنمية المهارات الكمية واللفظية", "رفع مستوى الإتقان في مسارَي القدرات العامة.", P_, "target"),
    ("معالجة الفجوات المعرفية والمهارية", "عبر التدريب الفردي الموجّه.", O_, "search"),
    ("إدارة الوقت والتعامل مع الاختبارات", "من خلال الاختبارات المحاكية الزمنية.", M_, "refresh"),
    ("تعزيز التعلم الذاتي والمستمر", "إتاحة التدريب في أي وقت ومكان.", G_, "bulb"),
    ("تعزيز الدافعية والثقة بالنفس", "عبر التدرج والإنجاز والمسابقات.", P_, "star"),
    ("توظيف التحول الرقمي", "في تطوير العملية التعليمية والتقويمية.", O_, "monitor"),
    ("بناء خطط تدريبية فردية", "تراعي مستوى واحتياجات كل طالب.", M_, "layers"),
    ("دعم مستهدفات التميز المدرسي", "ورفع مؤشرات نواتج التعلم.", G_, "flag"),
]
X(f'''{BL()}{H("الأهداف التفصيلية", "ثمانية أهداف استراتيجية لمبادرة قدراتي")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><div class="gi">{IC(ic, 32, "#fff" if c != G_ else I_)}</div><b>{i + 1:02d}</b><h5 style="font-size:25px">{t}</h5><p style="font-size:19px">{d}</p></div>' for i, (t, d, c, ic) in enumerate(_goals))}
</div>''', "")

# ============ 10 TARGET AUDIENCE ============
_hs = [
    ("01", "الصف الأول الثانوي", "التأسيس المبكر وتنمية المهارات الأساسية.", P_, 330),
    ("02", "الصف الثاني الثانوي", "التدريب المكثف وتطوير المهارات الكمية واللفظية.", O_, 370),
    ("03", "الصف الثالث الثانوي", "رفع الجاهزية للاختبار والتدريب على المحاكيات ومعالجة الضعف.", M_, 410),
]
X(f'''{BL()}{H("الفئة المستهدفة", "تدرّج مسارات المرحلة الثانوية والمستفيدين")}
<div class="abs sd-tiers" style="left:110px;right:110px;top:235px;height:420px">
{''.join(f'<div class="sd-tr" style="--c:{c};height:{h}px" data-a="card"><i>{n}</i><h5>{t}</h5><p>{d}</p></div>' for n, t, d, c, h in _hs)}
</div>
<div class="abs" style="left:110px;right:110px;top:695px;bottom:80px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">
 <div class="sd-st" style="--c:{P_}" data-a="card"><div class="ic">{IC("users", 30, "#fff")}</div><div><h5 style="font-size:24px">المعلمون</h5><p style="font-size:18px">الاستفادة من التقارير وتوجيه الخطط العلاجية والإثرائية.</p></div></div>
 <div class="sd-st" style="--c:{O_}" data-a="card"><div class="ic">{IC("chart", 30, "#fff")}</div><div><h5 style="font-size:24px">إدارة المدرسة</h5><p style="font-size:18px">متابعة مؤشرات الأداء وقياس التحسن واتخاذ القرارات.</p></div></div>
 <div class="sd-st" style="--c:{G_}" data-a="card"><div class="ic">{IC("home", 30, I_)}</div><div><h5 style="font-size:24px">أولياء الأمور</h5><p style="font-size:18px">متابعة المستوى التدريبي وتعزيز دور الأسرة.</p></div></div>
</div>''', "")

# ============ 11 STUDENT JOURNEY & 6 DIFFERENTIATORS ============
_j6 = [
    ("اكتشاف المستوى وتحديد الهدف", P_), ("تحليل الأداء وتحديد الاحتياجات", O_),
    ("بناء الخطة التدريبية الذكية", M_), ("التدريب الموجّه وتنمية المهارات", G_),
    ("معالجة الأخطاء وتعزيز الإتقان", P_), ("قياس التقدم والتحسين المستمر", O_),
]
_diff = [
    ("01", "تجربة تدريبية فردية", P_), ("02", "تعلم قائم على الإتقان", M_),
    ("03", "تطوير قائم على البيانات", O_), ("04", "دورة تحسين مستمرة", G_),
    ("05", "مرونة الوصول والتدريب", P_), ("06", "خصوصية البيانات", M_),
]
X(f'''{BL()}{H("رحلة المتعلم ومزايا المنصة", "ست محطات للرحلة… وست ركائز للتميّز")}
<div class="abs" style="left:110px;right:110px;top:245px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px">
{''.join(f'<div class="sd-ms" style="--c:{c};padding:22px 16px" data-a="card"><small>محطة {i + 1:02d}</small><h5 style="font-size:22px;margin:10px 0 0">{t}</h5></div>' for i, (t, c) in enumerate(_j6))}
</div>
<div class="abs" style="right:110px;top:480px;font:800 34px Cairo;color:#055E5B" data-a="up">ما الذي يميّز «قدراتي»؟</div>
<div class="abs" style="left:110px;right:110px;top:545px;bottom:85px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:20px">
{''.join(f'<div class="sd-val" style="--c:{c};display:flex;align-items:center;gap:18px;padding:24px 30px" data-a="card"><b style="position:static;font-size:44px;opacity:.35">{n}</b><h5 style="margin:0;font-size:28px">{t}</h5></div>' for n, t, c in _diff)}
</div>''', "")

# ============ 12 14 EDUCATIONAL TOOLS ============
_tools = [
    ("بنك الأسئلة والاختبار التشخيصي", "~5,000+ سؤال في 9 مهارات كمية ولفظية + تحديد المستوى الأولي وكشف الفجوات.", P_),
    ("خريطة الإتقان والتدريب الموجّه", "عرض مستوى الأداء بصريًا في كل مهارة وتخصيص جلسات وفق احتياج الطالب.", O_),
    ("دفتر الأخطاء الذكي والخطة الذكية", "مراجعة الأخطاء حتى الإجابة الصحيحة مرتين متتاليتين + جدول فردي لموعد الاختبار.", M_),
    ("الاختبارات المحاكية والمسودة الرقمية", "اختبارات كمية ولفظية محددة بزمن + مساحة تفاعلية لتدوين خطوات الحل الرياضي.", G_),
    ("ورقة القواعد والتغذية الراجعة", "مرجع رقمي للقوانين والمفاهيم + توضيح فوري لاستراتيجيات الحل والأخطاء الشائعة.", P_),
    ("المسابقات والأهداف اليومية", "مهام تدريبية يومية واختبارات تنافسية تعزّز الدافعية والمثابرة.", O_),
    ("لوحات الأداء وتقارير أولياء الأمور", "عرض مؤشرات التقدم والإتقان للمدرسة + تقارير فردية قابلة للمشاركة مع الأسرة.", M_),
]
X(f'''{BL()}{H("الأدوات والخصائص التعليمية", "أربع عشرة أداة رقمية في منظومة واحدة")}
<div class="abs" style="left:110px;right:110px;top:245px;bottom:80px;display:grid;grid-template-columns:repeat(2,1fr);gap:18px">
{''.join(f'<div class="sd-val" style="--c:{c};padding:22px 28px;{"grid-column:span 2" if i == 6 else ""}" data-a="card"><h5 style="font-size:25px;margin-bottom:6px">{t}</h5><p style="font-size:19px">{d}</p></div>' for i, (t, d, c) in enumerate(_tools))}
</div>''', "")

# ============ 13 ROLES & RESPONSIBILITIES (8) ============
_roles = [
    ("مدير المدرسة", "الإشراف العام، اعتماد خطة التنفيذ، متابعة مؤشرات الأداء، ودعم الاستدامة.", P_, True),
    ("رائد النشاط", "تنسيق التنفيذ، تنظيم المسابقات، تحفيز الطلاب، توثيق الشواهد، وإعداد التقارير.", O_, False),
    ("معلمو الرياضيات", "متابعة الأداء في المهارات الكمية، تحليل الضعف، وتقديم الدعم العلاجي والإثرائي.", M_, False),
    ("معلمو اللغة العربية", "متابعة الأداء في المهارات اللفظية، تحليل النتائج، وتقديم الدعم التعليمي.", G_, False),
    ("الموجه الطلابي", "متابعة المتعثرين، تعزيز الدافعية، ودعم الالتزام بالخطط والتواصل مع الأسرة.", P_, False),
    ("المسؤول التقني", "متابعة كفاءة المنصة، إدارة المشكلات التقنية، وتطوير الخصائص وأمن البيانات.", O_, False),
    ("الطالب", "إجراء الاختبارات التشخيصية، الالتزام بالخطة التدريبية، ومراجعة الأخطاء.", M_, False),
    ("أولياء الأمور", "تشجيع الأبناء على التدريب، متابعة تقارير الأداء، ودعم الالتزام بالخطط.", G_, False),
]
X(f'''{BL()}{H("الحوكمة والأدوار", "الأدوار والمسؤوليات في تنفيذ مبادرة قدراتي")}
<div class="abs" style="left:110px;right:110px;top:245px;bottom:80px;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:20px">
{''.join(f'<div class="sd-tm{" k" if k else ""}" style="--c:{c};padding:24px 24px" data-a="card"><b style="font-size:27px">{n}</b><p style="font-size:19px;margin-top:10px">{d}</p></div>' for n, d, c, k in _roles)}
</div>''', "")

# ============ 14 TIMELINE (13 PHASES) ============
_tl = [
    ("01 · الإعداد والتخطيط", "الأسبوع 1", "إدارة المدرسة ورائد النشاط"),
    ("02 · التجهيز التقني", "الأسبوع 1", "المسؤول التقني"),
    ("03 · التعريف والإعلان", "الأسبوع 2", "رائد النشاط"),
    ("04 · التهيئة والتفعيل", "الأسبوع 2", "رائد النشاط والتقني"),
    ("05 · القياس القبلي", "الأسبوع 3", "المعلمون والطلاب"),
    ("06 · تحليل الاحتياجات", "الأسبوع 3", "المعلمون"),
    ("07 · بناء الخطط التدريبية", "الأسبوع 4", "المعلمون والطلاب"),
    ("08 · التدريب والتطوير", "مستمرة", "الطلاب والمعلمون"),
    ("09 · التحفيز والمنافسة", "شهريًا", "رائد النشاط"),
    ("10 · المتابعة والتقويم", "أسبوعيًا", "المعلمون والموجه"),
    ("11 · الشراكة الأسرية", "شهريًا", "المعلمون والموجه"),
    ("12 · القياس البعدي", "نهاية الدورة", "المعلمون والطلاب"),
    ("13 · قياس الأثر", "نهاية الفصل", "الإدارة ورائد النشاط"),
]
X(f'''{BL()}{H("الخطة التنفيذية", "ثلاث عشرة مرحلة من التهيئة حتى قياس الأثر")}
<div class="abs" style="left:110px;right:110px;top:245px;bottom:80px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">
{''.join(f'<div class="sd-pl" style="--c:{[P_, O_, M_, G_][i % 4]};padding:18px 20px;{"grid-column:span 2" if i == 12 else ""}" data-a="card"><div class="hd" style="padding-left:30px;margin-bottom:6px"><span class="wk" style="font-size:16px">{wk}</span></div><h5 style="font-size:22px;margin:0 0 6px">{t}</h5><div class="ft" style="padding-top:6px;font-size:16px"><span>{who}</span></div></div>' for i, (t, wk, who) in enumerate(_tl))}
</div>''', "")

# ============ 15 KPIs (dark) ============
_kpis = [
    ("تفعيل حسابات الطلاب", "بداية التنفيذ", "100%", 100),
    ("إكمال الاختبار التشخيصي", "بداية الدورة", "90% فأكثر", 90),
    ("المشاركة الأسبوعية", "أسبوعيًا", "80% فأكثر", 80),
    ("بناء الخطط التدريبية", "شهريًا", "90% فأكثر", 90),
    ("الالتزام بالخطة التدريبية", "أسبوعيًا", "80% فأكثر", 80),
    ("التحسن في الأداء العام", "نهاية الدورة", "+10 نقاط مئوية فأكثر", 85),
    ("إتقان المهارات الكمية واللفظية", "شهريًا", "80% فأكثر لكل مسار", 80),
    ("التواصل مع أولياء الأمور والرضا", "شهريًا / فصليًا", "90%+ طلاب/معلمون · 85%+ أسرة", 90),
]
X(f'''{DK()}{H("مؤشرات الأداء الرئيسية (KPIs)", "قياس موضوعي للمشاركة والإتقان والرضا", dk=True)}
<div class="abs sd-gauges" style="left:110px;right:110px;top:245px;bottom:80px">
{''.join(f'<div class="sd-mg" data-a="card"><div class="top"><span class="ind">{freq}</span></div><h5>{t}</h5><div><div class="bar"><i style="width:{w}%"></i></div><div class="trg">{trg}</div></div></div>' for t, freq, trg, w in _kpis)}
</div>''', "", dark=True)

# ============ 16 STANDARDS ALIGNMENT 1 (ADMIN & LEARNING) ============
_std1 = [
    ("الإدارة المدرسية · التخطيط", "تخطيط ومتابعة التنفيذ وتحقيق الأهداف", "خطة تنفيذية ومؤشرات أداء وتقارير متابعة دورية", "الخطة التنفيذية وتقارير المتابعة", P_),
    ("الإدارة المدرسية · القيادة", "تقديم البرامج الإثرائية والتهيئة للقدرات", "التدريب على القدرات والمسابقات الطلابية", "سجلات التدريب والمسابقات", O_),
    ("الإدارة المدرسية · المجتمع", "تعزيز مشاركة الأسرة في تعلم الأبناء", "إعداد تقارير أداء الطلاب ومشاركتها مع الأسرة", "التقارير وسجلات التواصل", M_),
    ("الإدارة المدرسية · التطوير", "دعم خطط التحسين المدرسي", "معالجة الفجوات وفق نتائج القياس", "الخطط العلاجية وتقارير التحسن", G_),
    ("التعليم والتعلم · بناء الخبرات", "تكافؤ الفرص، الفروق الفردية، التعلم الإلكتروني والعددي", "تدريب مجاني، خطط فردية، ومحاكيات رقمية", "سجلات الحسابات، الخطط الفردية، صور المنصة", P_),
]
X(f'''{BL()}{H("الارتباط بمعايير التقويم · 1 من 2", "مواءمة قدراتي مع الإدارة المدرسية وبناء خبرات التعلم")}
<div class="abs" style="left:110px;right:110px;top:245px">
<table class="sd-mat">
 <thead><tr><th style="width:24%">المجال والمعيار</th><th style="width:24%">جانب الارتباط</th><th style="width:28%">آلية الدعم</th><th style="width:24%">الشواهد المقترحة</th></tr></thead>
 <tbody>{''.join(f'<tr class="r" style="--c:{c};--i:{i}" data-a="row"><td>{a}</td><td>{b}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, d, e, c) in enumerate(_std1))}</tbody>
</table>
</div>''', "")

# ============ 17 STANDARDS ALIGNMENT 2 (EVALUATION & OUTCOMES) ============
_std2 = [
    ("بناء خبرات التعلم", "التفكير العليا، المهارات الرقمية، الدافعية", "أسئلة الاستدلال والتحليل والمسابقات والأهداف اليومية", "نماذج الأسئلة وشواهد التفاعل", P_),
    ("تقويم التعلم", "تنويع أدوات التقويم", "الاختبارات التشخيصية والتدريبية والمحاكية", "نماذج الاختبارات والنتائج", O_),
    ("تقويم التعلم", "تحليل النتائج والتغذية الراجعة", "خرائط المهارات وتوضيح الاستراتيجيات والأخطاء", "تقارير التحليل ونماذج التغذية", M_),
    ("نواتج التعلم · التحصيل", "دعم نتائج متقدمة في القدرات العامة", "التدريب الكمي واللفظي والمحاكيات الزمنية", "النتائج الرسمية لاختبار القدرات", G_),
    ("نواتج التعلم · التحصيل", "دعم تقدم مستوى الأداء", "متابعة التحسن بين القياسات التدريبية", "التقارير المقارنة والنتائج", P_),
    ("نواتج التعلم · التطور الشخصي", "تعزيز الاتجاهات الإيجابية والاستقلالية", "الخطط الفردية ودفتر الأخطاء والأهداف اليومية", "استبانات الطلاب وتقارير الالتزام", O_),
]
X(f'''{BL()}{H("الارتباط بمعايير التقويم · 2 من 2", "مواءمة قدراتي مع تقويم التعلم ونواتج التعلم")}
<div class="abs" style="left:110px;right:110px;top:245px">
<table class="sd-mat">
 <thead><tr><th style="width:24%">المجال والمعيار</th><th style="width:24%">جانب الارتباط</th><th style="width:28%">آلية الدعم</th><th style="width:24%">الشواهد المقترحة</th></tr></thead>
 <tbody>{''.join(f'<tr class="r" style="--c:{c};--i:{i}" data-a="row"><td>{a}</td><td>{b}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, d, e, c) in enumerate(_std2))}</tbody>
</table>
</div>''', "")

# ============ 18 OUTCOMES & IMPACT (8) ============
_imp = [
    ("ارتفاع مستوى إتقان المهارات الكمية واللفظية", P_),
    ("تحسن مستوى جاهزية الطلاب لاختبار القدرات العامة", O_),
    ("تقليص الفجوات التعليمية بين الطلاب", M_),
    ("تعزيز مهارات التعلم الذاتي وإدارة الوقت", G_),
    ("ارتفاع مستوى الدافعية والمثابرة", P_),
    ("زيادة فاعلية البرامج العلاجية والإثرائية", O_),
    ("تعزيز مشاركة الأسرة في متابعة الأداء الأكاديمي", M_),
    ("دعم تحقيق مستهدفات التميز المدرسي", G_),
]
X(f'''{BL()}{H("المخرجات والأثر المستهدف", "ثماني نتائج تطويرية وأثر تعليمي مستدام")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c};justify-content:center" data-a="card"><b>{i + 1:02d}</b><h5 style="font-size:27px;margin-top:0">{t}</h5></div>' for i, (t, c) in enumerate(_imp))}
</div>''', "")

# ============ 19 RECOMMENDATIONS (8) ============
_recs = [
    ("دمج المنصة ضمن البرامج التعليمية والتطويرية للمدرسة.", P_),
    ("تشجيع جميع طلاب المرحلة الثانوية على الاستفادة المنتظمة.", O_),
    ("تخصيص أوقات دورية لمتابعة تقدم الطلاب.", M_),
    ("استثمار نتائج الاختبارات في بناء الخطط العلاجية والإثرائية.", G_),
    ("تحديث بنك الأسئلة ومراجعة جودته بصورة مستمرة.", P_),
    ("تنظيم مسابقات دورية وتكريم المتميزين والأكثر تحسنًا.", O_),
    ("تعزيز مشاركة أولياء الأمور في متابعة الخطط التدريبية.", M_),
    ("إجراء دراسات دورية لقياس فاعلية المبادرة وأثرها التعليمي.", G_),
]
X(f'''{BL()}{H("التوصيات", "ثماني توصيات لاستثمار المنصة وتعظيم أثرها")}
<div class="abs" style="left:110px;right:110px;top:245px;bottom:80px;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(4,1fr);gap:18px">
{''.join(f'<div class="sd-val" style="--c:{c};display:flex;align-items:center;gap:20px;padding:22px 28px" data-a="card"><b style="position:static;font-size:40px;opacity:.4">{i + 1:02d}</b><h5 style="margin:0;font-size:24px;color:#0B3B39">{t}</h5></div>' for i, (t, c) in enumerate(_recs))}
</div>''', "")

# ============ 20 SUSTAINABILITY MATRIX (10 DIMENSIONS) ============
_sust = [
    ("المؤسسية", "إدراج المبادرة ضمن الخطة التشغيلية", "سنويًا", P_),
    ("التعليمية", "استمرار البرامج العلاجية والإثرائية", "طوال العام", O_),
    ("التقنية", "صيانة المنصة وتطوير خصائصها", "مستمرة", M_),
    ("المحتوى", "تحديث بنك الأسئلة ومراجعة جودته", "شهريًا", G_),
    ("البشرية", "تدريب المعلمين وتهيئة الطلاب الجدد", "كل فصل", P_),
    ("التحفيز", "تنظيم المسابقات وتكريم الأكثر تحسنًا", "شهريًا", O_),
    ("الشراكة الأسرية", "مشاركة تقارير الأداء مع أولياء الأمور", "شهريًا", M_),
    ("القياس", "متابعة مؤشرات الأداء وتحليل النتائج", "أسبوعيًا/شهريًا", G_),
    ("التطويرية", "دراسة التغذية الراجعة وتنفيذ التحسين", "فصليًا", P_),
    ("البيانات", "النسخ الاحتياطي وحماية الخصوصية", "دوريًا", O_),
]
X(f'''{BL()}{H("مصفوفة الاستدامة", "عشرة أبعاد تضمن استمرارية مبادرة قدراتي")}
<div class="abs sd-evg" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-ev" style="--c:{c}" data-a="card"><span class="code">{freq}</span><h5>الاستدامة {t}</h5><p>{d}</p></div>' for t, d, freq, c in _sust)}
</div>''', "")

# ============ 21 CONCLUSION + SIGNATURES (dark) ============
X(f'''{DK()}
<div class="abs" style="left:110px;top:220px;width:600px">
 <div class="sd-shot" style="width:600px;height:380px" data-a="zoom"><img src="img/plat/qudrati/02-student-home.jpg" data-lb="img/plat/qudrati/02-student-home.jpg" alt=""><span class="cap">منصة قدراتي · ثانوية نخبة الشمال</span></div>
 <div style="margin-top:24px;padding:24px 28px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);text-align:center" data-a="up">
  <div style="font:800 30px Cairo;color:{G_}">لكل خطأ فرصة للتعلم… ولكل إنجاز دافع نحو التميز</div>
  <div style="font:500 20px/1.6 Cairo;color:rgba(255,255,255,.78);margin-top:6px">متوسطة وثانوية نخبة الشمال الأهلية · 1448هـ</div>
 </div>
</div>
<div class="abs kick" style="right:110px;top:115px;color:{G_}" data-a="up">مبادرة قدراتي · الخاتمة</div>
<div class="abs" style="right:110px;top:160px;width:1050px;font:800 56px/1.45 Cairo;color:#fff" data-a="up">قدراتي… استثمار في <span style="color:{G_}">القدرات</span> وصناعة <span style="color:#7FD6CB">للمستقبل</span></div>
<div class="abs x4cl" style="right:110px;top:375px;width:1040px">
 <p data-a="up">ليست المبادرة مجرد منصة للتدريب؛ بل منظومة تعليمية متكاملة تنطلق من احتياجات الطالب، وتراعي فروقه الفردية، وتوفّر له فرصة عادلة للتطور نحو التعلم الذاتي.</p>
 <p data-a="up">ففي نخبة الشمال لا نكتفي بإعداد الطالب للاختبار، بل نسعى إلى <b>إعداده للمستقبل</b>، ومنح كل طالب فرصة تحقيق أفضل ما لديه.</p>
</div>
<div class="abs row" style="right:110px;bottom:90px;gap:22px">
 <div class="x4sign" data-a="card"><span>مدير المدرسة</span><b>محمد نصر الدين</b><em>مدير متوسطة وثانوية نخبة الشمال الأهلية</em></div>
 <div class="x4sign" data-a="card"><span>معدّ التقرير</span><b>أحمد مدحت الأمين</b><em>رائد النشاط بمتوسطة وثانوية نخبة الشمال الأهلية</em></div>
</div>''', "", dark=True)

end()
