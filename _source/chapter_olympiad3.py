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
begin('أولمبياد النخبة', 'OLYMPIAD', 14, 'ol', 3)

# ============ 01 COVER (dark) ============
X(f'''{DK()}
<div class="abs" style="right:110px;top:72px;padding:10px 26px;border-radius:99px;background:rgba(254,172,36,.14);border:1px solid rgba(254,172,36,.35);color:{G_};font:800 22px Cairo" data-a="up">متوسطة وثانوية نخبة الشمال الأهلية · العام الدراسي 1448هـ</div>
<div class="abs x4word" style="right:110px;top:185px;margin-top:0;font-size:112px;line-height:1.25" data-a="zoom">أولمبياد النخبة</div>
<div class="abs" style="right:120px;top:405px;font:800 30px Cairo;letter-spacing:10px;color:{M_}" data-a="up">E L I T E  O L Y M P I A D</div>
<div class="abs" style="right:115px;top:465px;width:880px;font:800 52px/1.35 Cairo;color:#fff" data-a="up">نحو القمة… <span style="color:{G_}">بالتميز</span></div>
<div class="abs" style="right:115px;top:560px;width:840px;font:500 24px/1.65 Cairo;color:rgba(255,255,255,.78)" data-a="up">منظومة تربوية رقمية للتعزيز الفوري بـ QR والتنافس الفردي والجماعي في السلوك والانضباط والتحصيل.</div>
<div class="abs" style="left:90px;top:105px;width:820px;height:690px">
 <div class="abs sd-shot" style="left:160px;top:0;width:640px;height:400px;transform:rotate(2deg)" data-a="zoom"><img src="img/plat/09-olympiad.png" data-lb="img/plat/09-olympiad.png" alt=""><span class="cap">منصة أولمبياد النخبة</span></div>
 <div class="abs sd-shot" style="left:0;top:240px;width:540px;height:340px;transform:rotate(-3deg);z-index:2" data-a="zoom"><img src="img/rep/olympiad/p-21.jpg" data-lb="img/rep/olympiad/p-21.jpg" alt=""><span class="cap">لوحة مؤشرات الأداء</span></div>
 <div class="abs sd-shot" style="left:360px;top:375px;width:430px;height:270px;transform:rotate(1.5deg);z-index:3" data-a="zoom"><img src="img/rep/olympiad/p-10.jpg" data-lb="img/rep/olympiad/p-10.jpg" alt=""><span class="cap">شواهد التعزيز الفوري</span></div>
</div>
<div class="abs x4strip" style="left:110px;right:110px;bottom:70px">
 <div><b data-count="6">0</b><span>محاور للتميز المدرسي</span></div>
 <div><b data-count="11">0</b><span>فصلًا في لوحة الأداء</span></div>
 <div><b data-count="146">0</b><span>طالبًا في المنظومة</span></div>
 <div><b data-count="2">0</b><span>مسارا تنافس: فردي وجماعي</span></div>
</div>''', "", dark=True)

# ============ 02 HOOK: CHALLENGES TO OPPORTUNITIES (dark) ============
_ch_ol = [
    ("الانتظام المدرسي", "تعزيز الحضور المبكر والحد من الغياب والتأخر الصباحي.", P_, "flag"),
    ("السلوك والانضباط", "ترسيخ السلوك الإيجابي واحترام الأنظمة والمسؤولية.", O_, "shield"),
    ("المشاركة والأنشطة", "توسيع قاعدة التفاعل الصفي والمشاركة في الفعاليات.", M_, "users"),
    ("الدافعية والتنافس", "بناء روح الفريق والتنافس الإيجابي الفردي والجماعي.", G_, "star"),
]
X(f'''{DK()}
<div class="abs kick" style="right:110px;top:110px;color:{G_}" data-a="up">أولمبياد النخبة · المنطلق</div>
<div class="abs x4strike" style="right:110px;top:190px" data-a="up">التحفيز الورقي الوقتي… يقتصر على فئة محدودة ولا يدوم</div>
<div class="abs" style="right:110px;top:275px;width:1680px;font:800 72px/1.25 Cairo;color:#fff" data-a="up">تحويل التحفيز إلى <span style="color:{G_}">ثقافة مدرسية يومية</span> شاملة</div>
<div class="abs" style="right:110px;left:110px;top:450px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px">
{''.join(f'<div style="padding:32px 28px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card"><div style="width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:{c};margin-bottom:18px">{IC(ic, 32, "#fff" if c != G_ else I_)}</div><h4 style="margin:0 0 10px;font:800 30px Cairo;color:#fff">{t}</h4><p style="margin:0;font:500 21px/1.65 Cairo;color:rgba(255,255,255,.78)">{d}</p></div>' for t, d, c, ic in _ch_ol)}
</div>''', "", dark=True)

# ============ 03 INTRO & HOW IT WORKS ============
_how = [
    ("01 · المشاركة والإنجاز", "تميّز صفي، نشاط طلابي، سلوك إيجابي، أو انضباط مدرسي.", P_, "star"),
    ("02 · نقاط فورية بـ QR", "يمنحها المعلم والإدارة بمسح رمز QR الخاص بالطالب داخل الصف.", O_, "target"),
    ("03 · متابعة مباشرة", "تحديث تلقائي لرصيد الطالب وتمكين ولي الأمر من الاطلاع الفوري.", M_, "eye"),
    ("04 · منافسة وتكريم", "لوحة صدارة رقمية مستمرة، مسابقة معرفية يومية، وتكريم بطل الشهر والفصل.", G_, "flag"),
]
X(f'''{BL()}{H("المقدمة والفكرة", "لكل طالب دور… ولكل إنجاز قيمة وتقدير")}
<div class="abs x4quote" style="right:110px;top:255px;width:620px;height:710px" data-a="zoom"><em>“</em><b>نموذج تربوي رقمي يجمع بين <span style="color:#FEAC24">التحفيز الفردي</span> والمسؤولية الجماعية.</b><div class="x3stamp">نحو القمة بالتميز</div></div>
<div class="abs x4pts sm" style="left:110px;top:265px;width:960px">
{''.join(f'<div style="--c:{c}" data-a="up"><i>{IC(ic, 34, "#fff" if c != G_ else I_)}</i><div><h5>{t}</h5><p>{d}</p></div></div>' for t, d, c, ic in _how)}
</div>''', "")

# ============ 04 8 OBJECTIVES ============
_obj = [
    ("تعزيز الانتظام في الحضور", "الحد من الغياب والتأخر الصباحي بالتحفيز المستمر.", P_),
    ("رفع الانضباط والسلوك الإيجابي", "ترسيخ الاحترام والمسؤولية والمحافظة على الممتلكات.", O_),
    ("زيادة المشاركة الصفية", "تحفيز التفاعل الإيجابي وطرح الأفكار داخل الحصص.", M_),
    ("دعم التحصيل الدراسي", "الاهتمام بالواجبات والمهام التعلمية والتفوق.", G_),
    ("توسيع المشاركة في الأنشطة", "إتاحة فرص متنوعة في البرامج والمسابقات المدرسية.", P_),
    ("تعزيز الدافعية والتنافس الإيجابي", "تشجيع التطور المستمر بين الطلاب والفصول.", O_),
    ("تفعيل الشراكة مع الأسرة", "تمكين أولياء الأمور من متابعة تقدم أبنائهم.", M_),
    ("بناء روح الفريق والانتماء", "تحويل النجاح الفردي إلى مسؤولية جماعية للفصل.", G_),
]
X(f'''{BL()}{H("الأهداف التفصيلية", "ثمانية أهداف تصنع بيئة محفزة للتميز")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><b>{i + 1:02d}</b><h5 style="font-size:25px;margin-top:0">{t}</h5><p style="font-size:19px">{d}</p></div>' for i, (t, d, c) in enumerate(_obj))}
</div>''', "")

# ============ 05 6 EXCELLENCE AXES ============
_axes = [
    ("الأنشطة والبرامج الطلابية", "تشجيع المشاركة في الفعاليات والمنافسات والإسهام في تنظيمها.", P_, "layers"),
    ("الانضباط والالتزام", "تعزيز الالتزام بالحضور واحترام المواعيد والأنظمة المدرسية.", O_, "shield"),
    ("التميز والتحصيل الدراسي", "تقدير التفوق الأكاديمي والإنجاز في المهام والواجبات.", M_, "book"),
    ("السلوك الإيجابي والقيم", "ترسيخ الاحترام والتعاون والصدق وتحمل المسؤولية.", G_, "heart"),
    ("المشاركة والتفاعل الصفي", "تحفيز المشاركة الفاعلة أثناء الحصص والتعاون الصفي.", P_, "chat"),
    ("المبادرات والقيادة الطلابية", "تقدير الأفكار الإبداعية والمبادرات التطوعية والأدوار القيادية.", O_, "bulb"),
]
X(f'''{BL()}{H("محاور المنظومة", "ستة مسارات للتميز تراعي قدرات وميول كل طالب")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><div class="gi">{IC(ic, 34, "#fff" if c != G_ else I_)}</div><b>{i + 1:02d}</b><h5>{t}</h5><p>{d}</p></div>' for i, (t, d, c, ic) in enumerate(_axes))}
</div>''', "")

# ============ 06 LIVE PLATFORM & FIELD EVIDENCE (dark) ============
X(f'''{DK()}{H("التطبيق الفعلي والمنصة", "التعزيز الفوري بـ QR… ولوحة الصدارة داخل المدرسة", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:820px;height:495px" data-a="zoom"><img src="img/plat/09-olympiad.png" data-lb="img/plat/09-olympiad.png" alt=""><span class="cap">واجهة دخول الطالب وولي الأمر · أولمبياد النخبة</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:820px;height:495px" data-a="zoom"><img src="img/rep/olympiad/p-10.jpg" data-lb="img/rep/olympiad/p-10.jpg" alt=""><span class="cap">شواهد التطبيق الفعلي · QR ولوحة الصدارة والصفوف</span></div>
<div class="abs" style="left:110px;right:110px;bottom:70px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div style="padding:24px 30px;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 28px Cairo;color:{G_}">المسار الأول · التنافس الفردي</b>
  <p style="margin:6px 0 0;font:500 20px/1.55 Cairo;color:rgba(255,255,255,.82)">يبني كل طالب رصيده من النقاط وتبرز لوحة الصدارة المتقدمين شهريًا وسنويًا.</p>
 </div>
 <div style="padding:24px 30px;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <b style="font:800 28px Cairo;color:#7FD6CB">المسار الثاني · التنافس الجماعي بين الفصول</b>
  <p style="margin:6px 0 0;font:500 20px/1.55 Cairo;color:rgba(255,255,255,.82)">رصيد تنافسي جماعي يحوّل النجاح من إنجاز فردي إلى مسؤولية مشتركة للفصل.</p>
 </div>
</div>''', "", dark=True)

# ============ 07 TEAM & ROLES (6) ============
_team = [
    ("محمد نصر الدين", "مدير المدرسة · المشرف العام", "اعتماد الخطة وضوابط النقاط والتكريم ومراجعة التقارير الدورية.", P_, True),
    ("أحمد مدحت الأمين", "رائد النشاط · إعداد وتنسيق المبادرة", "تنظيم التنفيذ ولوحات الصدارة والتكريم الشهري والختامي وتوثيق الشواهد.", O_, False),
    ("مصطفى أحمد إسماعيل", "المسؤول التقني · التطوير التقني", "برمجة المنصة، نظام نقاط QR، حسابات الطلاب والأسرة، والصيانة.", M_, False),
    ("عمرو مجدي عزت", "وكيل القسم المتوسط · المتابعة والتقويم", "مراجعة سجلات النقاط، تحليل تقارير المشاركة، ورصد التحديات.", G_, False),
    ("مكتوم فواز الشمري", "وكيل القسم الثانوي · المتابعة والتقويم", "متابعة مؤشرات الأداء ورفع التوصيات والتحقق من عدالة المنح.", P_, False),
    ("معلمو المرحلة المتوسطة", "فريق التنفيذ الميداني", "رصد الإنجازات والسلوكيات الإيجابية ومنح النقاط فوريًا بـ QR.", O_, False),
]
X(f'''{BL()}{H("الهيكل التنظيمي وفريق العمل", "ستة أدوار متكاملة تقود المبادرة")}
<div class="abs" style="left:110px;right:110px;top:245px;bottom:80px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:22px">
{''.join(f'<div class="sd-tm{" k" if k else ""}" style="--c:{c}" data-a="card"><b>{n}</b><span>{r}</span><p>{d}</p></div>' for n, r, d, c, k in _team)}
</div>''', "")

# ============ 08 TIMELINE (6 PHASES) ============
_tl = [
    ("الإعداد والتهيئة", "بداية العام", "تحديد ضوابط النقاط وتجهيز الحسابات وتوزيع المسؤوليات.", P_),
    ("التعريف والإطلاق", "بداية التطبيق", "تعريف الطلاب والمعلمين بآلية المنصة والمنافسات والجوائز.", O_),
    ("التنفيذ والتحفيز", "يوميًا", "رصد الإنجازات ومنح النقاط بـ QR وتنفيذ السؤال المعرفي اليومي.", M_),
    ("التحفيز والتكريم", "شهريًا", "مراجعة النتائج وإعلان بطل الشهر وتوثيق التكريم.", G_),
    ("التحسين والتطوير", "طوال العام", "معالجة التحديات وتطوير آليات المشاركة والتحسينات التقنية.", P_),
    ("التقييم والتتويج الختامي", "نهاية العام", "إعداد التقرير الختامي وتكريم بطل الأولمبياد والفصل الفائز.", O_),
]
X(f'''{BL()}{H("الخطة الزمنية", "تخطيط منظم وتنفيذ ممتد طوال العام الدراسي")}
<div class="abs sd-plan" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-pl" style="--c:{c}" data-a="card"><div class="hd"><span class="wk">{wk}</span><span class="num">{i + 1:02d}</span></div><h5>{t}</h5><p>{d}</p></div>' for i, (t, wk, d, c) in enumerate(_tl))}
</div>''', "")

# ============ 09 PERFORMANCE DASHBOARD & WEIGHTS (dark) ============
_w = [("النشاط", 35, G_), ("السلوك", 25, M_), ("الإنجاز", 15, O_), ("المبادرة", 15, "#7FD6CB"), ("الحضور", 10, "#fff")]
X(f'''{DK()}{H("لوحة مؤشرات الأداء", "تقارير أداء الفصول وأوزان المحاور (100%)", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:1060px;height:690px" data-a="zoom"><img src="img/rep/olympiad/p-21.jpg" data-lb="img/rep/olympiad/p-21.jpg" alt=""><span class="cap">تقارير أداء 11 فصلًا · 146 طالبًا · إعدادات الأوزان والمستويات</span></div>
<div class="abs" style="left:110px;top:245px;width:600px;bottom:100px;display:flex;flex-direction:column;gap:16px">
 <div style="padding:26px 28px;border-radius:26px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card">
  <h4 style="margin:0 0 16px;font:800 28px Cairo;color:{G_}">توزيع أوزان المحاور الخمسة</h4>
  {''.join(f'<div style="margin-bottom:12px"><div style="display:flex;justify-content:space-between;font:700 20px Cairo;color:#fff;margin-bottom:4px"><span>{n}</span><b style="color:{c}">{pct}%</b></div><div style="height:10px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden"><div style="height:100%;width:{pct * 2.2:.0f}%;background:{c};border-radius:99px"></div></div></div>' for n, pct, c in _w)}
 </div>
 <div style="padding:24px 28px;border-radius:26px;background:rgba(254,172,36,.12);border:1px solid rgba(254,172,36,.35)" data-a="card">
  <h4 style="margin:0 0 8px;font:800 26px Cairo;color:{G_}">6 مستويات تصاعدية للتميز</h4>
  <p style="margin:0;font:600 20px/1.6 Cairo;color:#fff">مبتدئ ← متألق ← مبدع ← ذهبي ← قيادي ← سفير النخبة</p>
 </div>
</div>''', "", dark=True)

# ============ 10 GOVERNANCE & FAMILY PARTNERSHIP ============
_gov = [
    ("تحديد المعايير والضوابط", "توضيح السلوكيات المستحقة وآليات احتساب النقاط.", P_),
    ("تنظيم الصلاحيات", "حصر صلاحيات المنح والمراجعة وفق الأدوار المعتمدة.", O_),
    ("المراجعة والتحقق الدوري", "تدقيق سجلات النقاط ومعالجة أي تباين أو خطأ.", M_),
    ("حماية خصوصية البيانات", "تنظيم الوصول للبيانات وحفظ خصوصية معلومات الطلاب.", G_),
    ("العدالة وتكافؤ الفرص", "متابعة توزيع فرص التحفيز وتشجيع مشاركة جميع المعلمين.", P_),
]
_fam = [
    ("تمكين ولي الأمر من المتابعة", "الاطلاع المباشر على نقاط الطالب ومستوى تقدمه."),
    ("تعزيز التواصل التربوي", "توظيف بيانات المشاركة أساسًا للحوار البنّاء مع الأسرة."),
    ("توحيد جهود التحفيز", "تكامل تعزيز المعلم داخل المدرسة مع التشجيع الأسري."),
    ("بناء المسؤولية الذاتية", "تشجيع الطالب على متابعة تقدمه وتحديد أهداف شخصية."),
]
X(f'''{BL()}{H("الحوكمة والشراكة الأسرية", "عدالة المنح… وتكامل المدرسة والأسرة")}
<div class="abs" style="right:110px;top:245px;width:820px;bottom:80px;display:flex;flex-direction:column;gap:14px">
{''.join(f'<div class="sd-val" style="--c:{c};padding:20px 26px" data-a="card"><h5 style="font-size:24px;margin-bottom:4px">{t}</h5><p style="font-size:18px">{d}</p></div>' for t, d, c in _gov)}
</div>
<div class="abs" style="left:110px;top:245px;width:820px;bottom:80px;display:flex;flex-direction:column;gap:18px">
{''.join(f'<div class="sd-val" style="--c:{G_};padding:26px 30px" data-a="card"><h5 style="font-size:26px;color:#055E5B;margin-bottom:6px">{t}</h5><p style="font-size:20px">{d}</p></div>' for t, d in _fam)}
</div>''', "")

# ============ 11 STANDARDS ALIGNMENT ============
_std = [
    ("01 · الإدارة المدرسية", "التخطيط والمتابعة والتحسين", "تحديد الأهداف والمسؤوليات، وتفعيل المتابعة الرقمية والتقارير الدورية وتعزيز التواصل الأسري.", P_),
    ("02 · التعليم والتعلم", "المشاركة والدافعية والتعلم النشط", "تزويد المعلمين بأدوات تعزيز فورية تدعم التفاعل الصفي والمشاركة في الأنشطة.", O_),
    ("03 · نواتج التعلم", "الإنجاز والقيم والمهارات", "دعم التحصيل الدراسي وتنمية المهارات المعرفية والقيم الإيجابية والمسؤولية والتعاون.", M_),
    ("04 · البيئة المدرسية", "الانضباط والتحفيز والانتماء", "تشجيع الانضباط والسلوك الحسن وتوسيع المشاركة وتنمية الانتماء والتنافس البنّاء.", G_),
]
X(f'''{BL()}{H("المواءمة مع معايير التقويم", "مبادرة واحدة تخدم المجالات الأربعة للتقويم المدرسي")}
<div class="abs" style="left:110px;right:110px;top:255px;bottom:90px;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:1fr 1fr;gap:26px">
{''.join(f'<div class="sd-val" style="--c:{c};padding:34px 36px;display:flex;flex-direction:column;justify-content:center" data-a="card"><span style="font:800 20px Cairo;color:{c if c != G_ else "#C25A00"};margin-bottom:8px">{dom}</span><h5 style="font-size:32px;margin-bottom:12px;color:#0B3B39">{sub}</h5><p style="font-size:22px">{desc}</p></div>' for dom, sub, desc, c in _std)}
</div>''', "")

# ============ 12 CHALLENGES & IMPROVEMENTS (6) ============
_chl = [
    ("تفاوت مشاركة المعلمين", "التوعية والتدريب ومراجعة تقارير النشاط دوريًا وتقديم الدعم للأقل مشاركة."),
    ("تفاوت فرص حصول الطلاب على النقاط", "توحيد ضوابط الاستحقاق ومراجعة توزيع النقاط وإتاحة فرص متنوعة وعادلة."),
    ("المحافظة على استمرارية الدافعية", "تجديد أدوات المنافسة وإبراز التقدم الشخصي إلى جانب ترتيب المتصدرين."),
    ("ضمان كفاءة التشغيل التقني", "متابعة أداء المنصة ومعالجة الأعطال ومراجعة الصلاحيات وحماية البيانات."),
    ("تعزيز تفاعل أولياء الأمور", "نشر الوعي بآليات المتابعة الرقمية وقياس رضا الأسرة وتفاعلها."),
    ("تطوير قياس الأثر التربوي", "ربط بيانات التحفيز بسجلات الحضور والسلوك والمشاركة والتحصيل زمنيًا."),
]
X(f'''{BL()}{H("التحديات والتحسين المستمر", "ستة تحديات تشغيلية… ومعالجاتها المنهجية")}
<div class="abs x4ch" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="c" data-a="card"><div class="p" style="padding:18px 22px"><small><i>{i + 1:02d}</i> التحدي</small><b style="font-size:24px">{a}</b></div><div class="s" style="padding:18px 22px"><small>{IC("check", 18, M_, 3)} الإجراء التحسيني</small><p style="font-size:19px">{b}</p></div></div>' for i, (a, b) in enumerate(_chl))}
</div>''', "")

# ============ 13 RECOMMENDATIONS & SUSTAINABILITY (6) ============
_rec = [
    ("استدامة تطبيق المبادرة", "الاستمرار في تفعيل أولمبياد النخبة وربط إجراءاته بالخطة التشغيلية للمدرسة.", P_),
    ("تعزيز مشاركة المعلمين", "توسيع نطاق تفعيل أدوات المنصة داخل الحصص وتقديم الدعم والتدريب اللازم.", O_),
    ("تطوير منظومة قياس الأثر", "إعداد تقارير دورية تربط بيانات المنصة بمؤشرات الحضور والانضباط والتحصيل.", M_),
    ("ضمان العدالة وتكافؤ الفرص", "مراجعة قواعد منح النقاط ومعايير التكريم بانتظام بين الطلاب والفصول.", G_),
    ("تعميق الشراكة مع الأسرة", "تعزيز تعريف أولياء الأمور بآليات المتابعة الرقمية وقياس استفادتهم.", P_),
    ("مواصلة التطوير التقني", "تحسين خصائص المنصة وتجربة المستخدم وتطوير أدوات التحليل والتقارير.", O_),
]
X(f'''{BL()}{H("التوصيات والاستدامة", "ست توصيات تضمن استدامة الأثر التربوي")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><b>{i + 1:02d}</b><h5 style="margin-top:0">{t}</h5><p>{d}</p></div>' for i, (t, d, c) in enumerate(_rec))}
</div>''', "")

# ============ 14 CONCLUSION + SIGNATURES (dark) ============
X(f'''{DK()}
<div class="abs" style="left:110px;top:220px;width:600px">
 <div class="sd-shot" style="width:600px;height:380px" data-a="zoom"><img src="img/rep/olympiad/p-10.jpg" data-lb="img/rep/olympiad/p-10.jpg" alt=""><span class="cap">شواهد التطبيق الفعلي · أولمبياد النخبة</span></div>
 <div style="margin-top:24px;padding:24px 28px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);text-align:center" data-a="up">
  <div style="font:800 32px Cairo;color:{G_}">نحو القمة… بالتميز</div>
  <div style="font:500 20px/1.6 Cairo;color:rgba(255,255,255,.78);margin-top:6px">متوسطة وثانوية نخبة الشمال الأهلية · 1448هـ</div>
 </div>
</div>
<div class="abs kick" style="right:110px;top:115px;color:{G_}" data-a="up">أولمبياد النخبة · الخاتمة</div>
<div class="abs" style="right:110px;top:160px;width:1050px;font:800 56px/1.45 Cairo;color:#fff" data-a="up">أولمبياد النخبة… حين يصبح <span style="color:{G_}">التميز</span> ثقافة <span style="color:#7FD6CB">مدرسية</span></div>
<div class="abs x4cl" style="right:110px;top:375px;width:1040px">
 <p data-a="up">لم تنطلق المبادرة لتكون منافسة عابرة؛ بل نموذجًا تربويًا رقميًا يعيد صياغة العلاقة بين الجهد والتقدير، وبين الطموح الفردي والمسؤولية الجماعية.</p>
 <p data-a="up">فالأولمبياد رحلة تربوية يرى فيها كل طالب <b>قيمة جهده</b>، ويجد في كل يوم دراسي <b>فرصة جديدة للتقدم والتميز</b>.</p>
</div>
<div class="abs row" style="right:110px;bottom:90px;gap:22px">
 <div class="x4sign" data-a="card"><span>مدير المدرسة</span><b>محمد نصر الدين</b><em>مدير متوسطة وثانوية نخبة الشمال الأهلية</em></div>
 <div class="x4sign" data-a="card"><span>معدّ التقرير</span><b>أحمد مدحت الأمين</b><em>رائد النشاط بمتوسطة وثانوية نخبة الشمال الأهلية</em></div>
</div>''', "", dark=True)

end()
