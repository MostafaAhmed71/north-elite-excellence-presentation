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
begin('صدارة', 'SADARA', 25, 'sd', 3)

# ============ 01 COVER (dark) ============
X(f'''{DK()}
<div class="abs" style="right:110px;top:72px;padding:10px 26px;border-radius:99px;background:rgba(254,172,36,.14);border:1px solid rgba(254,172,36,.35);color:{G_};font:800 22px Cairo" data-a="up">متوسطة وثانوية نخبة الشمال الأهلية · العام الدراسي 1448هـ</div>
<div class="abs x4word" style="right:110px;top:175px;margin-top:0;font-size:210px;line-height:1.15" data-a="zoom">صدارة</div>
<div class="abs" style="right:120px;top:450px;font:800 32px Cairo;letter-spacing:10px;color:{M_}" data-a="up">S A D A R A</div>
<div class="abs" style="right:115px;top:510px;width:900px;font:800 54px/1.35 Cairo;color:#fff" data-a="up">نقيس المهارة… <span style="color:{G_}">لنصنع التفوق</span></div>
<div class="abs" style="right:115px;top:610px;width:850px;font:500 25px/1.65 Cairo;color:rgba(255,255,255,.78)" data-a="up">منظومة تقويم وتدريب رقمي قائمة على المهارات، تشخّص الفجوات وتوجّه التدخلات وترفع جاهزية «نافس».</div>
<div class="abs" style="left:90px;top:105px;width:820px;height:690px">
 <div class="abs sd-shot" style="left:160px;top:0;width:640px;height:400px;transform:rotate(2deg)" data-a="zoom"><img src="img/plat/sadara/home.png" data-lb="img/plat/sadara/home.png" alt=""><span class="cap">الواجهة الرئيسية</span></div>
 <div class="abs sd-shot" style="left:0;top:240px;width:540px;height:340px;transform:rotate(-3deg);z-index:2" data-a="zoom"><img src="img/plat/sadara/subjects.png" data-lb="img/plat/sadara/subjects.png" alt=""><span class="cap">تحدي المهارات · 82 مهارة</span></div>
 <div class="abs sd-shot" style="left:360px;top:375px;width:430px;height:270px;transform:rotate(1.5deg);z-index:3" data-a="zoom"><img src="img/plat/sadara/podium.png" data-lb="img/plat/sadara/podium.png" alt=""><span class="cap">لوحة الصدارة</span></div>
</div>
<div class="abs x4strip" style="left:110px;right:110px;bottom:70px">
 <div><b data-count="82">0</b><span>مهارة أساسية في 3 مواد</span></div>
 <div><b data-count="450">0</b><span>سؤالًا في بنك القراءة وحده</span></div>
 <div><b data-count="9">0</b><span>أسابيع في الخطة التنفيذية</span></div>
 <div><b data-count="10">0</b><span>شواهد موثّقة (SD-01..SD-10)</span></div>
</div>''', "", dark=True)

# ============ 02 HOOK (dark) ============
X(f'''{DK()}
<div class="abs kick" style="right:110px;top:110px;color:{G_}" data-a="up">مبادرة صدارة · التحوّل في التقويم</div>
<div class="abs x4strike" style="right:110px;top:195px" data-a="up">في التقويم التقليدي… يُختزل تعلم الطالب في درجة إجمالية واحدة</div>
<div class="abs" style="right:110px;top:290px;width:1680px;font:800 84px/1.25 Cairo;color:#fff" data-a="up">أما في <span style="color:{G_}">صدارة</span>… فنقيس <span style="color:{M_}">إتقان كل مهارة</span> بدقة</div>
<div class="abs" style="right:110px;top:470px;left:110px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px">
 <div style="padding:36px 34px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <div style="width:68px;height:68px;border-radius:20px;display:grid;place-items:center;background:{P_};margin-bottom:20px">{IC("target", 34, "#fff")}</div>
  <h4 style="margin:0 0 10px;font:800 32px Cairo;color:#fff">المهارة المستهدفة</h4>
  <p style="margin:0;font:500 22px/1.65 Cairo;color:rgba(255,255,255,.78)">حصر 82 مهارة أساسية: 19 في القراءة، 34 في الرياضيات، و29 في العلوم.</p>
 </div>
 <div style="padding:36px 34px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <div style="width:68px;height:68px;border-radius:20px;display:grid;place-items:center;background:{O_};margin-bottom:20px">{IC("layers", 34, "#fff")}</div>
  <h4 style="margin:0 0 10px;font:800 32px Cairo;color:#fff">السؤال التقويمي</h4>
  <p style="margin:0;font:500 22px/1.65 Cairo;color:rgba(255,255,255,.78)">بنك أسئلة رقمي مراجَع يربط كل سؤال بمهارة محددة ومستوى معرفي واضح.</p>
 </div>
 <div style="padding:36px 34px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <div style="width:68px;height:68px;border-radius:20px;display:grid;place-items:center;background:{G_};margin-bottom:20px">{IC("chart", 34, I_)}</div>
  <h4 style="margin:0 0 10px;font:800 32px Cairo;color:#fff">نتيجة الطالب</h4>
  <p style="margin:0;font:500 22px/1.65 Cairo;color:rgba(255,255,255,.78)">تحليل فوري يحدّد مستوى الإتقان ويوجّه التدخل العلاجي أو الإثرائي المناسب.</p>
 </div>
</div>''', "", dark=True)

# ============ 03 INTRODUCTION ============
_intro_pts = [
    ("تشخيص مستويات الطلاب", "أدوات تقويم رقمية حديثة تفهم مستوى كل طالب وتشخّص احتياجاته بدقة.", P_, "search"),
    ("تقويم من أجل التعلم", "الانتقال من رصد الدرجة النهائية إلى كشف إتقان المهارات والمعارف المستهدفة.", O_, "bulb"),
    ("جاهزية اختبارات «نافس»", "تدريب منظم يعزّز مهارات التفكير والفهم والتطبيق ويرفع الجاهزية الوطنية.", M_, "flag"),
    ("قرارات قائمة على البيانات", "مؤشرات وتقارير تتابع الأداء على مستوى المهارة والصف عبر فترات متتابعة.", G_, "chart"),
]
X(f'''{BL()}{H("المقدمة", "صدارة… حين يصبح القياس بداية التميز")}
<div class="abs x4quote" style="right:110px;top:255px;width:620px;height:710px" data-a="zoom"><em>“</em><b>جعل نتائج القياس أداة لفهم <span style="color:#FEAC24">الاحتياجات</span> وتوجيه التدخلات ومتابعة فاعليتها.</b><div class="x3stamp">التقويم من أجل التعلم</div></div>
<div class="abs x4pts sm" style="left:110px;top:265px;width:960px">
{''.join(f'<div style="--c:{c}" data-a="up"><i>{IC(ic, 34, "#fff")}</i><div><h5>{t}</h5><p>{d}</p></div></div>' for t, d, c, ic in _intro_pts)}
</div>''', "")

# ============ 04 VISION, MISSION & VALUES ============
_vals = [
    ("01", "الدقة", "بناء أدوات قياس واضحة تساعد على تحديد المستوى الفعلي للطالب.", P_),
    ("02", "العدالة", "إتاحة فرص متكافئة للطلاب في التقويم والتدريب والتحسين.", O_),
    ("03", "التميز", "ترسيخ ثقافة الإتقان والسعي نحو نواتج تعلم أفضل.", M_),
]
X(f'''{BL()}{H("الهوية التربوية للمبادرة", "رؤيتنا، رسالتنا، وقيمنا")}
<div class="abs sd-rv" style="left:110px;right:110px;top:245px">
 <div class="sd-rvb" data-a="zoom">
  <small>{IC("eye", 20, G_)} رؤيتنا</small>
  <p>الريادة في بناء بيئة تعليمية رقمية قائمة على التقويم الدقيق للمهارات، تسهم في تحسين نواتج التعلم، ورفع جاهزية الطلاب للاختبارات الوطنية «نافس»، وترسيخ ثقافة الإتقان والتميز المستدام.</p>
 </div>
 <div class="sd-rvb o" data-a="zoom">
  <small>{IC("flag", 20, G_)} رسالتنا</small>
  <p>توظيف التقويم الرقمي في قياس مستوى إتقان الطلاب للمهارات الأساسية، وتشخيص جوانب القوة والاحتياج، وتقديم فرص تدريب وتحسين موجهة، بما يدعم اتخاذ القرارات التعليمية المبنية على البيانات.</p>
 </div>
</div>
<div class="abs sd-vals" style="left:110px;right:110px;top:675px;bottom:80px">
{''.join(f'<div class="sd-val" style="--c:{c}" data-a="card"><b>{n}</b><h5>{t}</h5><p>{d}</p></div>' for n, t, d, c in _vals)}
</div>''', "")

# ============ 05 LIVE PLATFORM 1: HOME & 3 SUBJECTS (dark) ============
X(f'''{DK()}{H("من داخل المنصة · 1 من 4", "تجربة الطالب: تعلّم. نافس. تصدّر.", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:820px;height:515px" data-a="zoom"><img src="img/plat/sadara/home.png" data-lb="img/plat/sadara/home.png" alt=""><span class="cap">الرئيسية · هدف الأسبوع ومهمة اليوم</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:820px;height:515px" data-a="zoom"><img src="img/plat/sadara/subjects.png" data-lb="img/plat/sadara/subjects.png" alt=""><span class="cap">تحدي المهارات · 3 مواد أساسية</span></div>
<div class="abs sd-eq" style="left:110px;right:110px;bottom:70px">
 <div data-a="up"><span style="color:#7FD6CB">القراءة · 19 مهارة</span><small>التقاط الدليل وفهم ما بين السطور</small></div>
 <em>+</em>
 <div data-a="up"><span style="color:{O_}">الرياضيات · 34 مهارة</span><small>مسار المعادلات والعمليات</small></div>
 <em>+</em>
 <div data-a="up"><span style="color:{M_}">العلوم · 29 مهارة</span><small>تحليل التجربة وتفسير البيانات</small></div>
 <em>=</em>
 <div style="background:rgba(254,172,36,.14);border-color:rgba(254,172,36,.45)" data-a="up"><span style="color:{G_}">82 مهارة مستهدفة</span><small>مسارات متدرجة لكل طالب</small></div>
</div>''', "", dark=True)

# ============ 06 LIVE PLATFORM 2: LEARNING JOURNEY ============
_flow_ui = [
    ("01 · الوحدات", "units.png", "وحدات الشرح وبنك الأسئلة", "تنظيم المهارات في وحدات (450 سؤالًا في القراءة: المفردات، الفهم، النقد).", P_),
    ("02 · الدرس والأمثلة", "lesson.png", "شرح الدرس والأمثلة المحلولة", "استراتيجيات الاستنتاج وجداول العلاقات الدلالية والأخطاء الشائعة قبل الاختبار.", O_),
    ("03 · التحدي", "question.png", "تحدي المهارات التفاعلي", "أسئلة موقوتة مع زر «أحتاج تلميحًا» وتأكيد فوري للإجابة.", M_),
]
X(f'''{BL()}{H("من داخل المنصة · 2 من 4", "رحلة التعلم: من الوحدة إلى التحدي")}
<div class="abs sd-flow3" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-fc" style="--c:{c}" data-a="card"><div class="imgbox"><img src="img/plat/sadara/{im}" data-lb="img/plat/sadara/{im}" alt=""></div><span class="step">{st}</span><h5>{t}</h5><p>{d}</p></div>' for st, im, t, d, c in _flow_ui)}
</div>''', "")

# ============ 07 LIVE PLATFORM 3: SIMULATOR & PRE/POST (dark) ============
X(f'''{DK()}{H("من داخل المنصة · 3 من 4", "المحاكي التدريبي والقياس القبلي والبعدي", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:540px;height:730px" data-a="zoom"><img src="img/plat/sadara/simulator.png" data-lb="img/plat/sadara/simulator.png" alt=""><span class="cap">اختبارات أسبوعية + القياس القبلي والبعدي</span></div>
<div class="abs sd-shot" style="left:590px;top:245px;width:620px;height:380px" data-a="zoom"><img src="img/plat/sadara/exam.png" data-lb="img/plat/sadara/exam.png" alt=""><span class="cap">واجهة الاختبار الفعلي · مؤقت 10 د/قسم</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:450px;height:380px" data-a="zoom"><img src="img/plat/sadara/national-day.png" data-lb="img/plat/sadara/national-day.png" alt=""><span class="cap">نسخة اليوم الوطني السعودي</span></div>
<div class="abs" style="left:110px;top:660px;width:1100px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">
 <div style="padding:26px 26px;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 44px Cairo;color:{G_}">30 سؤالًا</b>
  <div style="font:600 20px/1.5 Cairo;color:rgba(255,255,255,.82);margin-top:6px">10 رياضيات · 10 علوم · 10 قراءة في كل محاكٍ أسبوعي (30 دقيقة).</div>
 </div>
 <div style="padding:26px 26px;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 44px Cairo;color:{M_}">قبلي ⇄ بعدي</b>
  <div style="font:600 20px/1.5 Cairo;color:rgba(255,255,255,.82);margin-top:6px">اختباران متكافئان داخل المنصة لقياس الفجوة ثم إثبات التحسن بدقة.</div>
 </div>
 <div style="padding:26px 26px;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 44px Cairo;color:{O_}">تفاعل وطني</b>
  <div style="font:600 20px/1.5 Cairo;color:rgba(255,255,255,.82);margin-top:6px">تصميم خاص للأسبوع الخامس (اليوم الوطني السعودي) يدمج الهوية بالتقويم.</div>
 </div>
</div>''', "", dark=True)

# ============ 08 LIVE PLATFORM 4: PROGRESS, RESULTS & PODIUM ============
X(f'''{BL()}{H("من داخل المنصة · 4 من 4", "التحليل الفردي، التقارير التفصيلية، ومنصة الصدارة")}
<div class="abs sd-shot" style="right:110px;top:245px;width:460px;height:735px;border-color:rgba(11,59,57,.14)" data-a="zoom"><img src="img/plat/sadara/progress.png" data-lb="img/plat/sadara/progress.png" alt=""><span class="cap">ملف تقدمي · الشارات والإتقان</span></div>
<div class="abs sd-shot" style="left:600px;top:245px;width:710px;height:430px;border-color:rgba(11,59,57,.14)" data-a="zoom"><img src="img/plat/sadara/podium.png" data-lb="img/plat/sadara/podium.png" alt=""><span class="cap">منصة التتويج التشجيعية (1 · 2 · 3)</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:460px;height:430px;border-color:rgba(11,59,57,.14)" data-a="zoom"><img src="img/plat/sadara/results.png" data-lb="img/plat/sadara/results.png" alt=""><span class="cap">تحليل الإجابات سؤالًا بسؤال</span></div>
<div class="abs" style="left:110px;top:705px;width:1200px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">
 <div class="sd-val" style="--c:{P_};padding:22px 26px" data-a="card"><h5 style="font-size:26px">تقارير المهارات الفردية</h5><p style="font-size:19px">نسبة إتقان كل مادة وكل محور مع توصية آلية بالمهارات المقترحة للطالب.</p></div>
 <div class="sd-val" style="--c:{O_};padding:22px 26px" data-a="card"><h5 style="font-size:26px">التحفيز والشارات</h5><p style="font-size:19px">منصة تتويج صفية ومدرسية وشارات إنجاز ترفع دافعية التدريب المستمر.</p></div>
 <div class="sd-val" style="--c:{M_};padding:22px 26px" data-a="card"><h5 style="font-size:26px">تشخيص فوري لكل سؤال</h5><p style="font-size:19px">مراجعة الأخطاء وتصحيح الفهم فور تسليم المحاكي دون انتظار.</p></div>
</div>''', "")

# ============ 09 DETAILED GOALS (6) ============
_goals = [
    ("قياس مستوى إتقان المهارات الأساسية", "تحديد المستوى الفعلي للطلاب في المهارات المستهدفة عبر أدوات تقويم رقمية مرتبطة بنواتج التعلم.", P_, "target"),
    ("تشخيص الفجوات التعلمية", "الكشف عن المهارات التي تحتاج إلى دعم، وتحديد أولويات المعالجة على مستوى الطالب والصف.", O_, "search"),
    ("تعزيز جاهزية الطلاب لاختبارات «نافس»", "إتاحة فرص تدريب منظمة على المهارات وأنماط الأسئلة المرتبطة بالمجالات الوطنية.", M_, "flag"),
    ("دعم التعلم الفردي ومراعاة الفروق", "توجيه الطلاب إلى فرص تدريب مناسبة لاحتياجاتهم التعليمية وفق نتائج التقويم.", G_, "user"),
    ("قياس التحسن في مستوى الأداء", "مقارنة نتائج القياسات المتكافئة عند تنفيذها لرصد التقدم الفعلي في إتقان المهارات.", P_, "chart"),
    ("توثيق أثر المبادرة على نواتج التعلم", "إنتاج شواهد وتقارير توضح المشاركة والإتقان والتحسن وتدعم التقويم المدرسي.", O_, "file"),
]
X(f'''{BL()}{H("الأهداف التفصيلية", "ستة أهداف تقود القياس نحو التحسن")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><div class="gi">{IC(ic, 34, "#fff" if c != G_ else I_)}</div><b>{i + 1:02d}</b><h5>{t}</h5><p>{d}</p></div>' for i, (t, d, c, ic) in enumerate(_goals))}
</div>''', "")

# ============ 10 GOALS-KPI MATRIX ============
_mat7 = [
    ("قياس المهارات", "نسبة الطلاب الذين أتموا التقويم", "سجلات تنفيذ الاختبارات", P_),
    ("تشخيص الفجوات", "عدد المهارات التي جرى تحديد مستوى إتقانها", "تحليل النتائج حسب المهارة", O_),
    ("تعزيز جاهزية «نافس»", "نسبة إكمال التدريبات المستهدفة", "سجلات التدريب", M_),
    ("مراعاة الفروق الفردية", "نسبة الطلاب المستهدفين الذين أكملوا أنشطة الدعم", "سجلات التدخلات", G_),
    ("دعم القرار التعليمي", "عدد خطط التحسين المبنية على نتائج القياس", "خطط المعالجة والمتابعة", P_),
    ("قياس التحسن", "مقدار التغير في إتقان المهارات بين قياسين متكافئين", "مقارنة القياس القبلي والبعدي", O_),
    ("توثيق الأثر", "نسبة مؤشرات الأداء المدعومة بشواهد قابلة للتحقق", "التقارير والشواهد", M_),
]
X(f'''{BL()}{H("حوكمة المؤشرات", "مصفوفة الأهداف ومؤشرات الأداء")}
<div class="abs" style="left:110px;right:110px;top:245px">
<table class="sd-mat">
 <thead><tr><th style="width:26%">الهدف</th><th style="width:46%">مؤشر قياس الأداء</th><th style="width:28%">أداة التحقق</th></tr></thead>
 <tbody>{''.join(f'<tr class="r" style="--c:{c};--i:{i}" data-a="row"><td>{a}</td><td>{b}</td><td>{d}</td></tr>' for i, (a, b, d, c) in enumerate(_mat7))}</tbody>
</table>
</div>''', "")

# ============ 11 TARGET AUDIENCE ============
_grades = [
    ("01", "طلاب الصف الأول المتوسط", "القياس المبكر للمهارات الأساسية والتدريب عليها وبناء خط الأساس.", P_, 340),
    ("02", "طلاب الصف الثاني المتوسط", "متابعة إتقان المهارات ومعالجة جوانب الضعف عبر التدخل الموجه.", O_, 380),
    ("03", "طلاب الصف الثالث المتوسط", "التقويم والتدريب الموجه للمهارات المرتبطة باختبارات «نافس».", M_, 420),
]
X(f'''{BL()}{H("نطاق التطبيق", "الفئات المستهدفة في متوسطة نخبة الشمال الأهلية")}
<div class="abs sd-tiers" style="left:110px;right:110px;top:235px;height:430px">
{''.join(f'<div class="sd-tr" style="--c:{c};height:{h}px" data-a="card"><i>{n}</i><h5>{t}</h5><p>{d}</p></div>' for n, t, d, c, h in _grades)}
</div>
<div class="abs sd-sts" style="left:110px;right:110px;top:705px;bottom:80px">
 <div class="sd-st" style="--c:{P_}" data-a="card">
  <div class="ic">{IC("users", 34, "#fff")}</div>
  <div><h5>04 · المعلمون</h5><p>متابعة إتقان المهارات، مراجعة الأسئلة، وتنفيذ خطط الدعم والعلاج.</p></div>
 </div>
 <div class="sd-st" style="--c:{G_}" data-a="card">
  <div class="ic">{IC("home", 34, I_)}</div>
  <div><h5>05 · أولياء الأمور</h5><p>متابعة تقدم الأبناء في المهارات الأساسية ودعم جاهزيتهم للاختبارات.</p></div>
 </div>
</div>''', "")

# ============ 12 BASELINE & TARGETS (dark) ============
_targets = [
    ("نسبة مشاركة الطلاب في الاختبارات التشخيصية", "يُستخرج من أول تطبيق", "95% فأكثر", "2-2-1-1", 95),
    ("نسبة إتقان مهارات القراءة", "نتيجة القياس القبلي", "+10 نقاط مئوية على الأقل", "2-1-1-6 / 2-2-1-3", 75),
    ("نسبة إتقان مهارات الرياضيات", "نتيجة القياس القبلي", "+10 نقاط مئوية على الأقل", "2-1-1-6 / 2-2-1-3", 75),
    ("نسبة إتقان مهارات العلوم", "نتيجة القياس القبلي", "+10 نقاط مئوية على الأقل", "2-2-1-3", 75),
    ("نسبة الطلاب الذين أكملوا الدعم التعليمي", "تُحدد عند حصر المحتاجين للدعم", "85% فأكثر", "2-2-1-3", 85),
    ("نسبة الأسئلة المرتبطة بمهارات محددة", "نتيجة مراجعة بنك الأسئلة", "100%", "2-2-1-2", 100),
    ("نسبة الطلاب الحاصلين على تغذية راجعة موثقة", "نتيجة أول دورة تقويم", "90% فأكثر", "2-2-1-4", 90),
    ("تقدم المدرسة في اختبارات «نافس»", "آخر نتيجة رسمية للمدرسة", "تحسن وفق المستهدف المعتمد", "3-1-1-4..6", 88),
]
X(f'''{DK()}{H("خط الأساس والمستهدفات", "ثمانية مؤشرات تقيس الأثر بموضوعية", dk=True)}
<div class="abs sd-gauges" style="left:110px;right:110px;top:245px;bottom:80px">
{''.join(f'<div class="sd-mg" data-a="card"><div class="top"><span class="ind">{ind}</span></div><h5>{t}</h5><div class="base">خط الأساس: {b}</div><div><div class="bar"><i style="width:{w}%"></i></div><div class="trg">{trg}</div></div></div>' for t, b, trg, ind, w in _targets)}
</div>''', "", dark=True)

# ============ 13 TEAM & ORG STRUCTURE ============
_team = [
    ("محمد نصر الدين", "قائد المبادرة والإشراف المدرسي", "اعتماد خطة التنفيذ، وتوجيه فريق العمل، ومتابعة مؤشرات الأداء، والإشراف على إجراءات التحسين.", P_, True, 2),
    ("أحمد مدحت الأمين", "منسق المبادرة والمسؤول التنفيذي", "تنظيم مراحل التنفيذ، والتنسيق بين اللجان، ومتابعة مشاركة الطلاب، وتجميع الشواهد، وإعداد التقرير الختامي.", O_, False, 2),
    ("مصطفى أحمد إسماعيل", "الإدارة التقنية", "متابعة جاهزية المنصة وحسابات المستخدمين، ودعم رفع البيانات، ومعالجة المشكلات التقنية.", M_, False, 2),
    ("فريق التقويم والتحليل", "القياس وتحليل الأداء", "مراجعة أدوات القياس، وتحليل النتائج حسب المهارات، وتحديد الفجوات التعليمية، وقياس التحسن.", P_, False, 3),
    ("معلمو المواد المستهدفة", "التنفيذ التعليمي", "مراجعة الأسئلة والمهارات، وتوجيه الطلاب، وتنفيذ أنشطة الدعم، ومتابعة تقدمهم.", G_, False, 3),
]
X(f'''{BL()}{H("الهيكل التنظيمي", "فريق عمل مبادرة صدارة")}
<div class="abs sd-team" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-tm{" k" if k else ""}" style="--c:{c};grid-column:span {sp}" data-a="card"><b>{n}</b><span>{r}</span><p>{d}</p></div>' for n, r, d, c, k, sp in _team)}
</div>''', "")

# ============ 14 EXECUTIVE PLAN (9 WEEKS) ============
_plan = [
    ("التهيئة والإعداد", "الأسبوع الأول", "تجهيز بيانات الطلاب وتحديد المهارات المستهدفة وسجل التجهيز.", "المنسق والتقني", "2-1-1-4", P_),
    ("إعداد أدوات القياس", "الأسبوعان 1–2", "مراجعة بنك الأسئلة وربط كل سؤال بالمهارة وناتج التعلم.", "التقويم والمعلمون", "2-2-1-2", O_),
    ("تحديد خط الأساس", "الأسبوعان 2–3", "تنفيذ الاختبار التشخيصي واستخراج مستوى إتقان كل طالب.", "لجنة التقويم", "2-2-1-1", M_),
    ("تحليل الفجوات", "الأسبوع الثالث", "تصنيف النتائج وتحديد المهارات والطلاب الأكثر احتياجًا للدعم.", "التقويم والتحليل", "2-2-1-3", G_),
    ("تنفيذ التدخلات", "الأسابيع 4–7", "تقديم تدريبات علاجية وإثرائية موجهة وفق نتائج التشخيص.", "معلمو المواد", "2-1-1-6 / 2-2-1-3", P_),
    ("التغذية الراجعة", "بصورة مستمرة", "إبلاغ الطلاب بمستوياتهم ومواطن التحسن ومتابعة تقدمهم.", "المعلمون والمنسق", "2-2-1-4", O_),
    ("القياس البعدي", "الأسبوع الثامن", "تطبيق اختبار مكافئ للقياس القبلي ومقارنة النتائج على مستوى المهارة.", "لجنة التقويم", "2-2-1-3", M_),
    ("التوثيق والتقويم النهائي", "الأسبوع التاسع", "استخراج مؤشرات الإنجاز والتحسن وتجميع الشواهد وإعداد التقرير.", "المنسق والتوثيق", "2-2-1-3", G_),
]
X(f'''{BL()}{H("الخطة التنفيذية", "ثماني مراحل منتظمة عبر تسعة أسابيع")}
<div class="abs sd-plan" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-pl" style="--c:{c}" data-a="card"><div class="hd"><span class="wk">{wk}</span><span class="num">{i + 1:02d}</span></div><h5>{t}</h5><p>{d}</p><div class="ft"><span>{who}</span><em>{ind}</em></div></div>' for i, (t, wk, d, who, ind, c) in enumerate(_plan))}
</div>''', "")

# ============ 15 SIX PILLARS (HUB) ============
_pil_pos = [(1250, 235), (1250, 500), (1250, 765), (110, 235), (110, 500), (110, 765)]
_pil = [
    ("01", "المهارات ونواتج التعلم", "«كل سؤال يقيس مهارة محددة»", "تحديد المهارات المستهدفة في القراءة والرياضيات والعلوم وتنظيمها وفق الصفوف.", G_),
    ("02", "التقويم التشخيصي", "«نعرف نقطة البداية قبل أن نحدد الطريق»", "تطبيق قياسات تشخيصية واستخراج خط أساس يوجّه خطط الدعم والتحسن.", M_),
    ("03", "التدريب والتحسين الموجه", "«لكل احتياج فرصة للتقدم»", "توجيه الأنشطة العلاجية والإثرائية ومتابعة استجابة الطلاب وتغذيتهم الراجعة.", O_),
    ("05", "بنك الأسئلة الرقمي", "«قياس منظم يبدأ بسؤال جيد»", "مراجعة الأسئلة من حيث وضوح الصياغة وصحة الإجابة والارتباط بالمهارة.", P_),
    ("06", "تحليل الأداء والفجوات", "«من الدرجة الإجمالية إلى تفاصيل الإتقان»", "تحليل النتائج على مستوى المهارات والصفوف لتحديد أولويات التدخل.", O_),
    ("07", "قياس الأثر والتحسين المستمر", "«التقدم الحقيقي تؤكده النتائج»", "إجراء قياس بعدي مكافئ ومقارنته بخط الأساس لتطوير الممارسات التعليمية.", M_),
]
_plines = ''.join(f'<path data-draw d="M960 605 L{x + (0 if x > 900 else 540)} {y + 100}" stroke="{P_}" stroke-opacity=".28" stroke-width="3" fill="none"/>' for x, y in _pil_pos)
X(f'''{BL()}{H("المرتكزات الأساسية", "ست ركائز مترابطة لمبادرة صدارة")}
<svg class="abs" style="left:0;top:0;width:1920px;height:1080px" viewBox="0 0 1920 1080">{_plines}</svg>
<div class="abs sd-hub" style="left:810px;top:455px" data-a="zoom"><b>6</b><span>مرتكزات</span><small>للتقويم القائم على المهارات</small></div>
{''.join(f'<div class="abs sd-pil" style="left:{x}px;top:{y}px;--c:{c}" data-a="card"><div class="hd"><i>{n}</i><h5>{t}</h5></div><div class="mot">{mot}</div><p>{d}</p></div>' for (n, t, mot, d, c), (x, y) in zip(_pil, _pil_pos))}
''', "")

# ============ 16 PILLARS-INDICATORS MATRIX ============
_mat13 = [
    ("المهارات ونواتج التعلم", "حصر التغطية الأولية", "100%", "2-2-1-2", "مصفوفة المهارات", P_),
    ("بنك الأسئلة", "نتائج المراجعة الأولية", "100%", "2-2-1-2", "سجل مراجعة الأسئلة", O_),
    ("التقويم التشخيصي", "نسبة المشاركة عند بدء التطبيق", "95% فأكثر", "2-2-1-1", "نتائج القياس القبلي", M_),
    ("تحليل الأداء", "نسبة المهارات المحللة قبل استكمال التحليل", "100%", "2-2-1-3", "تقارير تحليل النتائج", G_),
    ("التدريب والتحسين", "مستوى المشاركة عند بدء التدخل", "85% فأكثر", "2-2-1-3", "خطط الدعم وسجلات التدريب", P_),
    ("قياس الأثر", "نتائج القياس القبلي", "زيادة 10 نقاط مئوية", "2-2-1-3", "المقارنة القبلية والبعدية", O_),
]
X(f'''{BL()}{H("الارتباط بمؤشرات التقويم", "مصفوفة ربط المرتكزات بمؤشرات التقويم المدرسي")}
<div class="abs" style="left:110px;right:110px;top:245px">
<table class="sd-mat">
 <thead><tr><th style="width:20%">المرتكز</th><th style="width:26%">خط الأساس</th><th style="width:17%">المستهدف</th><th style="width:14%">المؤشر</th><th style="width:23%">الشاهد المطلوب</th></tr></thead>
 <tbody>{''.join(f'<tr class="r" style="--c:{c};--i:{i}" data-a="row"><td>{a}</td><td>{b}</td><td><b>{t}</b></td><td><span class="bdg">{ind}</span></td><td>{e}</td></tr>' for i, (a, b, t, ind, e, c) in enumerate(_mat13))}</tbody>
</table>
</div>''', "")

# ============ 17 PRE/POST METHODOLOGY ============
_meth = [
    ("تحديد المهارات ومعايير الإتقان", "تحديد مستوى الإتقان المطلوب لكل مهارة قبل بدء القياس.", P_, "target"),
    ("القياس القبلي وتحديد خط الأساس", "قياس مستوى الطلاب الفعلي قبل التدخل التعليمي.", M_, "chart"),
    ("تحليل الفجوات التعليمية", "تحليل النتائج على مستوى الطالب والمهارة والصف الدراسي.", O_, "search"),
    ("التدخل التعليمي الموجه", "تنفيذ أنشطة تحسين وعلاج وإثراء متدرجة وموجهة.", G_, "bulb"),
    ("القياس البعدي", "إعادة قياس المهارات بأدوات متكافئة مع القياس القبلي.", P_, "refresh"),
    ("تحليل التحسن وقياس الأثر", "رصد مقدار التقدم الفعلي وتحديد مدى تحقق المستهدفات.", O_, "check"),
]
X(f'''{BL()}{H("منهجية القياس القبلي والبعدي", "ست مراحل متكاملة لقياس الأثر")}
<svg class="abs" style="left:110px;right:110px;top:375px;width:1700px;height:120px" viewBox="0 0 1700 120"><path data-draw d="M1550 60 C1380 15, 1280 105, 1130 60 C980 15, 880 105, 730 60 C580 15, 480 105, 330 60 L150 60" stroke="{M_}" stroke-width="5" stroke-dasharray="10 10" fill="none"/></svg>
<div class="abs sd-meth" style="left:110px;right:110px;top:270px;bottom:100px">
{''.join(f'<div class="sd-ms" style="--c:{c}" data-a="card"><div class="ico">{IC(ic, 34, "#fff" if c != G_ else I_)}</div><small>المرحلة {i + 1:02d}</small><h5>{t}</h5><p>{d}</p></div>' for i, (t, d, c, ic) in enumerate(_meth))}
</div>''', "")

# ============ 18 PERFORMANCE LEVELS (dark) ============
_lvls = [
    ("أقل من 50%", "احتياج مرتفع", "دعم علاجي مكثف", "معالجة المهارات الأساسية غير المتقنة بتدريبات قصيرة متدرجة.", "#EF6B6B", 460),
    ("50% إلى <70%", "احتياج متوسط", "تدريب علاجي موجه", "تقليص الفجوات وتحسين مستوى الإتقان ومعالجة الأخطاء الشائعة.", O_, 520),
    ("70% إلى <80%", "قريب من الإتقان", "تدريب تعزيزي", "الوصول إلى معيار الإتقان عبر مراجعات مركزة واختبارات قصيرة.", G_, 580),
    ("80% فأكثر", "متقن", "أنشطة إثرائية وتحديات", "تعميق الفهم والمحافظة على التميز عبر أسئلة تفكير عليا.", M_, 640),
]
X(f'''{DK()}{H("تحليل الفجوات التعليمية", "تصنيف مستويات الأداء لتوجيه التدخلات", dk=True)}
<div class="abs sd-lvl" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-lv" style="--c:{c};height:{h}px" data-a="card"><div class="pct">{p}</div><h4>{t}</h4><span class="act">{act}</span><p>{d}</p></div>' for p, t, act, d, c, h in _lvls)}
</div>''', "", dark=True)

# ============ 19 INTERVENTION PLAN ============
_intv = [
    ("الطلاب ذوو الاحتياج المرتفع", "تدريبات قصيرة متدرجة وإعادة شرح المهارات", "بعد التحليل القبلي · معلم المادة", "خطة علاجية وسجل متابعة", "#C84B4B"),
    ("الطلاب ذوو الاحتياج المتوسط", "مجموعات دعم وتدريبات موجهة للأخطاء الشائعة", "مرحلة التدريب · معلم المادة", "أوراق عمل ونتائج تدريبات", O_),
    ("الطلاب القريبون من الإتقان", "مراجعات مركزة واختبارات تدريبية قصيرة", "مرحلة التعزيز · معلم المادة", "نتائج التدريب", G_),
    ("الطلاب المتقنون", "أسئلة تفكير عليا وأنشطة إثرائية", "مرحلة الإثراء · معلم المادة", "نماذج أعمال الطلاب", M_),
    ("جميع الفئات", "قياس بعدي مكافئ ومقارنة مستوى التقدم", "نهاية التدخل · لجنة التقويم", "تقرير التحسن", P_),
]
X(f'''{BL()}{H("خطة التدخلات التعليمية", "مسارات دعم متدرجة لكل مستوى إتقان")}
<div class="abs sd-intv" style="left:110px;right:110px;top:245px;bottom:80px">
{''.join(f'<div class="sd-iv" style="--c:{c}" data-a="card"><b>{f}</b><span>{act}</span><small>{w}</small><em>{ev}</em></div>' for f, act, w, ev, c in _intv)}
</div>''', "")

# ============ 20 EVIDENCE MATRIX SD-01..SD-10 ============
_evs = [
    ("SD-01", "خطة المبادرة والجدول الزمني", "وضوح أهداف التنفيذ ومراحل المتابعة", "2-1-1-4", P_),
    ("SD-02", "مصفوفة المهارات وبنك الأسئلة", "ارتباط أدوات القياس بالمهارات ونواتج التعلم", "2-2-1-2", O_),
    ("SD-03", "نتائج الاختبار التشخيصي", "تحديد خط الأساس ومستوى الأداء الأولي", "2-2-1-1", M_),
    ("SD-04", "تقرير تحليل الفجوات", "تحليل النتائج وتحديد الاحتياجات التعليمية", "2-2-1-3", G_),
    ("SD-05", "خطة التدخلات وسجلات التدريب", "توظيف نتائج التشخيص في التحسين", "2-1-1-6 / 2-2-1-3", P_),
    ("SD-06", "سجل التغذية الراجعة والمتابعة", "متابعة تقدم الطلاب وتوجيههم", "2-2-1-4", O_),
    ("SD-07", "نتائج القياس البعدي", "إعادة قياس المهارات بأدوات متكافئة", "2-2-1-2", M_),
    ("SD-08", "تقرير مقارنة النتائج", "حساب مقدار التحسن ومدى تحقق المستهدفات", "2-2-1-3", G_),
    ("SD-09", "بطاقات نتائج «نافس» الرسمية", "مقارنة الأداء الوطني بنتائج المدرسة السابقة", "3-1-1-4..6", P_),
    ("SD-10", "التقرير الختامي والتوصيات", "توثيق نتائج المبادرة وتحديد فرص التحسين", "2-2-1-3", O_),
]
X(f'''{BL()}{H("حوكمة التوثيق", "مصفوفة الشواهد المعتمدة (SD-01 إلى SD-10)")}
<div class="abs sd-evg" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-ev" style="--c:{c}" data-a="card"><span class="code">{code}</span><h5>{t}</h5><p>{d}</p><div class="ind">مؤشر {ind}</div></div>' for code, t, d, ind, c in _evs)}
</div>''', "")

# ============ 21 CHALLENGES 1-4 ============
_ch1 = [
    ("نقص الأسئلة لبعض المهارات", "استكمال بنك الأسئلة ومراجعة ارتباطها بالمهارات", "التقويم ومعلمو المواد", "تغطية 100% من المهارات"),
    ("ضعف مشاركة بعض الطلاب", "متابعة الغياب وتوفير فرص تعويض مناسبة", "منسق المبادرة", "مشاركة 95% فأكثر"),
    ("تفاوت مستويات الإتقان", "تصنيف الطلاب وتقديم تدخلات علاجية وإثرائية متمايزة", "معلمو المواد", "إكمال 85%+ من الدعم"),
    ("المشكلات التقنية أثناء الاختبارات", "فحص الجاهزية وتوثيق الأعطال وإعادة المحاولة", "المسؤول التقني", "معالجة 90% خلال يومين"),
]
X(f'''{BL()}{H("إدارة المخاطر · 1 من 2", "التحديات المحتملة والإجراءات الوقائية")}
<div class="abs x4ch" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(2,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="c" data-a="card"><div class="p"><small><i>{i + 1:02d}</i> التحدي</small><b>{a}</b></div><div class="s"><small>{IC("check", 20, M_, 3)} الإجراء الوقائي</small><p>{b}</p><div class="m"><span>{c}</span><em>{d}</em></div></div></div>' for i, (a, b, c, d) in enumerate(_ch1))}
</div>''', "")

# ============ 22 CHALLENGES 5-8 ============
_ch2 = [
    ("عدم تكافؤ القياس القبلي والبعدي", "اعتماد جدول مواصفات موحد ومراجعة الاختبارين قبل التطبيق", "لجنة التقويم", "مراجعة 100% من النماذج"),
    ("عدم اكتمال تنفيذ التدخلات", "متابعة خطة المعالجة أسبوعيًا ومعالجة أسباب التعثر", "معلمو المواد والمنسق", "إكمال 85%+ من التدخلات"),
    ("نقص توثيق الشواهد", "استخدام سجل موحد للشواهد ومراجعته دوريًا", "لجنة التوثيق", "اكتمال 100% من الشواهد"),
    ("مخاطر خصوصية بيانات الطلاب", "تقييد الوصول للبيانات وإخفاء هويات الطلاب عند النشر", "الإدارة والتقني", "صفر إفصاح غير مصرح به"),
]
X(f'''{BL()}{H("إدارة المخاطر · 2 من 2", "ضمان الجودة وحوكمة البيانات")}
<div class="abs x4ch" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(2,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="c" data-a="card"><div class="p"><small><i>{i + 5:02d}</i> التحدي</small><b>{a}</b></div><div class="s"><small>{IC("check", 20, M_, 3)} الإجراء الوقائي</small><p>{b}</p><div class="m"><span>{c}</span><em>{d}</em></div></div></div>' for i, (a, b, c, d) in enumerate(_ch2))}
</div>''', "")

# ============ 23 RECOMMENDATIONS BOARD ============
_rpos = [(1210, 225), (1210, 480), (1210, 735), (110, 735), (110, 480), (110, 225)]
_rrot = [-1.1, 0.7, -0.5, 1.0, -0.8, 0.6]
_ric = ['layers', 'search', 'target', 'user', 'flag', 'file']
_recs = [
    ("استكمال بنك الأسئلة المرتبط بالمهارات", "مراجعة تغطية القراءة والرياضيات والعلوم واستكمال الأسئلة الناقصة وجودة الصياغة.", P_),
    ("اعتماد القياس التشخيصي أساسًا للتخطيط", "توظيف نتائج القياس القبلي في تحديد الاحتياجات وتوجيه التدريبات بدل الدرجات الإجمالية.", O_),
    ("تعزيز فاعلية التدخلات الموجهة", "توفير أنشطة علاجية وإثرائية متدرجة تتناسب مع مستويات الإتقان ومتابعة نتائجها.", M_),
    ("تطوير متابعة التقدم الفردي", "توثيق مستوى كل طالب قبل التدخل وبعده لتحديد مقدار التحسن في المهارات.", P_),
    ("تعزيز جاهزية الطلاب للاختبارات الوطنية", "مواصلة التدريب على مهارات «نافس» والاستفادة من نتائج المدرسة الرسمية.", O_),
    ("توحيد إجراءات قياس الأثر والتوثيق", "اعتماد أدوات قياس متكافئة ومصفوفات موحدة وسجلات واضحة لضمان دقة المقارنات.", G_),
]
_cx, _cy = 960, 640
_lines = ''.join(f'<path data-draw d="M{_cx} {_cy} L{x + (0 if x > 900 else 600)} {y + 95}" stroke="{O_}" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="{x + (0 if x > 900 else 600)}" cy="{y + 95}" r="9" fill="{O_}"/>' for x, y in _rpos)
X(f'''{BL()}{H("التوصيات وخطة التحسين", "ست توصيات… لاستمرار التفوق")}
<svg class="abs" style="left:0;top:0;width:1920px;height:1080px" viewBox="0 0 1920 1080">{_lines}</svg>
<div class="abs x4hubr" style="left:{_cx - 150}px;top:{_cy - 150}px" data-a="zoom"><i></i><b data-count="6">6</b><span>توصيات</span><small>للتحسين المستقبلي</small></div>
{''.join(f'<div class="abs x4rc" style="left:{x}px;top:{y}px;--c:{c};--rot:{_rrot[i]}deg" data-a="card"><em class="pin"></em><div class="hd"><i>{IC(_ric[i], 30, "#fff" if c != G_ else I_)}</i><small>التوصية {i + 1:02d}</small></div><h5>{a}</h5><p>{b}</p></div>' for i, ((a, b, c), (x, y)) in enumerate(zip(_recs, _rpos)))}
''', "")

# ============ 24 SUSTAINABILITY (5 DIMENSIONS) ============
_sust = [
    ("الاستدامة المؤسسية", "اعتماد مسؤوليات واضحة وإدراج دورات القياس والتحسين ضمن خطة المدرسة ومراجعة المؤشرات دوريًا.", P_, "home", 430),
    ("الاستدامة التعليمية", "استمرار قياس المهارات الأساسية وتحديث التدريبات العلاجية والإثرائية وفق نتائج الطلاب.", M_, "book", 475),
    ("الاستدامة التقنية", "المحافظة على جاهزية المنصة وتحديث بيانات الطلاب وبنك الأسئلة ومراجعة جودة الأدوات الرقمية.", O_, "monitor", 520),
    ("الاستدامة التقويمية", "إنشاء سجل منظم للشواهد والتقارير يسمح بالرجوع للدورات السابقة ومتابعة تطور الأداء عبر الفترات.", G_, "chart", 565),
    ("الاستدامة التوثيقية", "تطوير نطاق المبادرة وفق نتائج تقويم فاعليتها مع إمكانية زيادة المهارات والتدريبات والفئات.", P_, "layers", 610),
]
X(f'''{BL()}{H("الاستدامة والتوسع المستقبلي", "خمسة أبعاد تضمن استمرارية الأثر")}
<div class="abs sd-sust" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-su" style="--c:{c};height:{h}px" data-a="card"><div class="ic">{IC(ic, 32, "#fff" if c != G_ else I_)}</div><h5>{t}</h5><p>{d}</p></div>' for t, d, c, ic, h in _sust)}
</div>''', "")

# ============ 25 CONCLUSION + SIGNATURES (dark) ============
X(f'''{DK()}
<div class="abs" style="left:110px;top:220px;width:600px">
 <div class="sd-shot" style="width:600px;height:380px" data-a="zoom"><img src="img/plat/sadara/home.png" data-lb="img/plat/sadara/home.png" alt=""><span class="cap">منصة صدارة الرقمية</span></div>
 <div style="margin-top:24px;padding:24px 28px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);text-align:center" data-a="up">
  <div style="font:800 32px Cairo;color:{G_}">نقيس المهارة… لنصنع التفوق</div>
  <div style="font:500 20px/1.6 Cairo;color:rgba(255,255,255,.78);margin-top:6px">متوسطة وثانوية نخبة الشمال الأهلية · 1448هـ</div>
 </div>
</div>
<div class="abs kick" style="right:110px;top:115px;color:{G_}" data-a="up">مبادرة صدارة · الخاتمة</div>
<div class="abs" style="right:110px;top:160px;width:1050px;font:800 58px/1.45 Cairo;color:#fff" data-a="up">صدارة… حين يتحول <span style="color:{G_}">القياس</span> إلى طريق <span style="color:#7FD6CB">للتميز</span></div>
<div class="abs x4cl" style="right:110px;top:375px;width:1040px">
 <p data-a="up">نقلّت «صدارة» التقويم المدرسي من مجرد رصد الدرجات إلى منظومة متكاملة لقياس المهارات، وتشخيص الاحتياجات، وتوجيه التدخلات التعلمية، ومتابعة تقدم المتعلمين.</p>
 <p data-a="up">فصناعة التفوق تبدأ من <b>فهم مستوى الطالب</b>، وتنمو <b>بتلبية احتياجه</b>، وتكتمل <b>بإثبات تقدمه</b> بشواهد ونتائج موثقة.</p>
</div>
<div class="abs row" style="right:110px;bottom:90px;gap:22px">
 <div class="x4sign" data-a="card"><span>مدير المدرسة</span><b>محمد نصر الدين</b><em>مدير متوسطة وثانوية نخبة الشمال الأهلية</em></div>
 <div class="x4sign" data-a="card"><span>معدّ التقرير</span><b>أحمد مدحت الأمين</b><em>رائد النشاط بمتوسطة وثانوية نخبة الشمال الأهلية</em></div>
</div>''', "", dark=True)

end()
