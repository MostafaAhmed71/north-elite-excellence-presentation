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
begin('مجلة النخبة الرقمية', 'MAGAZINE', 13, 'mg', 1)

# ============ 01 COVER (dark) ============
X(f'''{DK()}
<div class="abs" style="right:110px;top:72px;padding:10px 26px;border-radius:99px;background:rgba(254,172,36,.14);border:1px solid rgba(254,172,36,.35);color:{G_};font:800 22px Cairo" data-a="up">متوسطة وثانوية نخبة الشمال الأهلية · العام الدراسي 1448هـ</div>
<div class="abs x4word" style="right:110px;top:185px;margin-top:0;font-size:108px;line-height:1.25" data-a="zoom">المجلة الرقمية</div>
<div class="abs" style="right:120px;top:395px;font:800 28px Cairo;letter-spacing:10px;color:{M_}" data-a="up">E L I T E  M A G A Z I N E</div>
<div class="abs" style="right:115px;top:455px;width:880px;font:800 52px/1.35 Cairo;color:#fff" data-a="up">نكتب الحكاية… <span style="color:{G_}">ونوثّق الإنجاز</span></div>
<div class="abs" style="right:115px;top:550px;width:840px;font:500 24px/1.65 Cairo;color:rgba(255,255,255,.78)" data-a="up">منصة إعلامية وتوثيقية تحفظ الذاكرة المؤسسية للمدرسة وتعرض الأنشطة والمبادرات وإبداعات الطلاب.</div>
<div class="abs" style="left:90px;top:105px;width:820px;height:690px">
 <div class="abs sd-shot" style="left:160px;top:0;width:640px;height:400px;transform:rotate(2deg)" data-a="zoom"><img src="img/plat/11-magazine.png" data-lb="img/plat/11-magazine.png" alt=""><span class="cap">الواجهة الرئيسية · 24,679 زائرًا</span></div>
 <div class="abs sd-shot" style="left:0;top:240px;width:540px;height:340px;transform:rotate(-3deg);z-index:2" data-a="zoom"><img src="img/plat/11-magazine-04-archive.png" data-lb="img/plat/11-magazine-04-archive.png" alt=""><span class="cap">الأرشيف الرقمي · 3 أعوام</span></div>
 <div class="abs sd-shot" style="left:360px;top:375px;width:430px;height:270px;transform:rotate(1.5deg);z-index:3" data-a="zoom"><img src="img/plat/11-magazine-03-competition.png" data-lb="img/plat/11-magazine-03-competition.png" alt=""><span class="cap">المسابقات · بعدسة وطن</span></div>
</div>
<div class="abs x4strip" style="left:110px;right:110px;bottom:70px">
 <div><b data-count="24679" data-sep="1">0</b><span>زائرًا منذ إنشاء المنصة</span></div>
 <div><b data-count="3">0</b><span>أعوام دراسية في الأرشيف</span></div>
 <div><b data-count="10">0</b><span>مكونات رئيسية للمنصة</span></div>
 <div><b data-count="8">0</b><span>شواهد رقمية مفهرسة (ش01..ش08)</span></div>
</div>''', "", dark=True)

# ============ 02 HOOK: MEMORY & TRANSFORMATION (dark) ============
_hook = [
    ("مواكبة التحول الرقمي", "تطوير آليات التوثيق المدرسي في بيئة إلكترونية موحدة.", P_, "monitor"),
    ("إبراز المواهب الطلابية", "عرض المشاركات والإنجازات العلمية والثقافية والرياضية والفنية.", O_, "star"),
    ("تعزيز التواصل مع الأسرة", "إتاحة متابعة الأنشطة والمنجزات للطلاب وأولياء الأمور والمجتمع.", M_, "users"),
    ("حفظ المنجزات واستدامتها", "بناء ذاكرة مؤسسية يسهل الرجوع إليها عند التقويم وإعداد التقارير.", G_, "layers"),
]
X(f'''{DK()}
<div class="abs kick" style="right:110px;top:110px;color:{G_}" data-a="up">مجلة النخبة الرقمية · المنطلق</div>
<div class="abs x4strike" style="right:110px;top:190px" data-a="up">التوثيق المتفرق… ينتهي فيه أثر النشاط بانتهاء يوم تنفيذه</div>
<div class="abs" style="right:110px;top:275px;width:1680px;font:800 72px/1.25 Cairo;color:#fff" data-a="up">من التوثيق المتفرق… إلى <span style="color:{G_}">ذاكرة رقمية مؤسسية</span> مستدامة</div>
<div class="abs" style="right:110px;left:110px;top:450px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px">
{''.join(f'<div style="padding:32px 28px;border-radius:30px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16)" data-a="card"><div style="width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:{c};margin-bottom:18px">{IC(ic, 32, "#fff" if c != G_ else I_)}</div><h4 style="margin:0 0 10px;font:800 28px Cairo;color:#fff">{t}</h4><p style="margin:0;font:500 21px/1.65 Cairo;color:rgba(255,255,255,.78)">{d}</p></div>' for t, d, c, ic in _hook)}
</div>''', "", dark=True)

# ============ 03 VISION & 6 OBJECTIVES ============
_goals = [
    ("تطوير جودة الإعلام المدرسي", "تقديم المحتوى بأسلوب منظم يجمع النص والصورة والفيديو والمرفقات.", P_, "pen"),
    ("بناء ذاكرة رقمية مستدامة", "تنظيم المحتوى في أرشيف إلكتروني بحسب الأعوام والفصول الدراسية.", O_, "layers"),
    ("إبراز المواهب والإبداعات", "مساحة رقمية لعرض مشاركات الطلاب ومواهبهم العلمية والفنية والرياضية.", M_, "star"),
    ("دعم المشاركة والتفاعل الرقمي", "توظيف الأقسام التفاعلية مثل سؤال الأسبوع والمسابقات والإعلانات.", G_, "chat"),
    ("دعم التقويم والتميز المدرسي", "توفير محتوى موثق يُستفاد منه كشواهد داعمة للبرامج والمبادرات.", P_, "check"),
    ("تعزيز التواصل مع أولياء الأمور", "قناة رقمية تتيح للأسرة متابعة الأنشطة والإنجازات والتعرف على جهود المدرسة.", O_, "home"),
]
X(f'''{BL()}{H("الرؤية والأهداف", "نافذة إعلامية وتوثيقية رائدة تبرز الحياة المدرسية")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><div class="gi">{IC(ic, 34, "#fff" if c != G_ else I_)}</div><b>{i + 1:02d}</b><h5>{t}</h5><p>{d}</p></div>' for i, (t, d, c, ic) in enumerate(_goals))}
</div>''', "")

# ============ 04 LIVE PLATFORM: 3 REAL SCREENS (dark) ============
_ui = [
    ("01 · الواجهة الرئيسية والقصص", "11-magazine.png", "أحدث القصص وفيديو ختام العام", "واجهة تجمع أحدث التغطيات، كلمة المدير، أولمبياد النخبة، والأذكار (24,679 زائرًا).", P_),
    ("02 · الأرشيف الرقمي", "11-magazine-04-archive.png", "تصفح 3 أعوام دراسية متتالية", "تنظيم التغطيات بحسب الأعوام 1445/1446 و1446/1447 و1447/1448 والفصول.", O_),
    ("03 · المسابقات التفاعلية", "11-magazine-03-competition.png", "مسابقة «بعدسة وطن» (اليوم الوطني 96)", "صفحات مخصصة للمسابقات الطلابية والمشاركات والمعرض الفني والفائزين.", M_),
]
X(f'''{DK()}{H("من داخل المنصة", "عشرة مكونات رقمية في واجهة مدرسية متكاملة", dk=True)}
<div class="abs sd-flow3" style="left:110px;right:110px;top:245px;bottom:85px">
{''.join(f'<div class="sd-fc" style="--c:{c}" data-a="card"><div class="imgbox"><img src="img/plat/{im}" data-lb="img/plat/{im}" alt=""></div><span class="step">{st}</span><h5>{t}</h5><p>{d}</p></div>' for st, im, t, d, c in _ui)}
</div>''', "", dark=True)

# ============ 05 EDITORIAL STRUCTURE & MULTIMEDIA ============
_ed = [
    ("الأخبار والفعاليات المدرسية", "تغطيات الزيارات والبرامج.", P_),
    ("المبادرات والمشروعات", "أولمبياد النخبة وغيرها.", O_),
    ("المناسبات والهوية الوطنية", "الفعاليات الوطنية الكبرى.", M_),
    ("المشاركات والإبداعات", "المقالات والتجارب الطلابية.", G_),
    ("إبراز المواهب الطلابية", "علميًا وثقافيًا ورياضيًا.", P_),
    ("الأنشطة الرياضية", "البطولات والتصفيات.", O_),
    ("البرامج الثقافية والقيمية", "القرآنية والتوعوية.", M_),
]
_mm = [
    ("الصور الفوتوغرافية", "لقطات معبرة عن مراحل النشاط ومشاركة الطلاب.", P_),
    ("مقاطع الفيديو", "نقل أجواء الحدث وإظهار التفاعل بصورة حيوية.", O_),
    ("النص الإخباري الموثّق", "العنوان والوصف وأبرز النتائج والسياق التربوي.", M_),
    ("الملفات والمواد المساندة", "دعم التوثيق وتسهيل الرجوع إلى الشواهد.", G_),
    ("الروابط والأرشفة الزمنية", "ربط التغطية بصفحتها المنشورة لاستمرارية الاستفادة.", P_),
]
X(f'''{BL()}{H("المحتوى والوسائط", "الهيكل التحريري (7 أقسام) ومنهجية التوثيق البصري")}
<div class="abs" style="right:110px;top:245px;width:820px;bottom:80px;display:grid;grid-template-columns:1fr 1fr;gap:14px">
{''.join(f'<div class="sd-val" style="--c:{c};padding:18px 24px;{"grid-column:span 2" if i == 6 else ""}" data-a="card"><h5 style="font-size:23px;margin-bottom:4px">{t}</h5><p style="font-size:18px">{d}</p></div>' for i, (t, d, c) in enumerate(_ed))}
</div>
<div class="abs" style="left:110px;top:245px;width:820px;bottom:80px;display:flex;flex-direction:column;gap:14px">
{''.join(f'<div class="sd-val" style="--c:{c};padding:20px 26px" data-a="card"><h5 style="font-size:23px;margin-bottom:4px">{t}</h5><p style="font-size:18px">{d}</p></div>' for t, d, c in _mm)}
</div>''', "")

# ============ 06 AUDIENCE & TEAM ============
_team = [
    ("محمد نصر الدين · مدير المدرسة", "الإشراف الإداري", "متابعة المشروع وضبط المخرجات والالتزام بالهوية المؤسسية.", P_, True),
    ("أحمد مدحت الأمين · رائد النشاط", "إدارة المشروع والتحرير والنشر", "التخطيط، استقبال المواد، الصياغة، التوثيق، الأرشفة، والمتابعة.", O_, False),
    ("المعلمون والطلاب المشاركون", "المساهمات الإعلامية والتربوية", "تقديم المواد والمشاركات والتغطيات المرتبطة بالأنشطة.", M_, False),
    ("المسؤول التقني وفق التكليف", "الدعم التقني", "متابعة الجوانب الفنية وصيانة الأعطال وتطوير الوظائف الرقمية.", G_, False),
    ("القيادة المدرسية وإدارة المشروع", "المراجعة والتقويم", "فحص جودة المحتوى المنشور وتحليل الأداء واقتراح التحسينات.", P_, False),
]
X(f'''{BL()}{H("الفريق والمستفيدون", "تكامل الأدوار… لصناعة إعلام مدرسي مستدام")}
<div class="abs sd-team" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-tm{" k" if k else ""}" style="--c:{c};grid-column:span {2 if i < 3 else 3}" data-a="card"><b style="font-size:27px">{n}</b><span>{r}</span><p>{d}</p></div>' for i, (n, r, d, c, k) in enumerate(_team))}
</div>''', "")

# ============ 07 OPERATIONAL PLAN (8 PHASES) ============
_op = [
    ("تحديد أولويات التغطية", "بداية الفصل + أسبوعيًا", "إعداد جدول النشر الأسبوعي للأنشطة والفعاليات.", "أحمد مدحت الأمين", P_),
    ("تجهيز المنصة والأدوات", "قبل التغطية", "مراجعة جاهزية المنصة وأدوات العمل وقائمة الفحص.", "إدارة المشروع والتقني", O_),
    ("جمع بيانات النشاط", "أثناء النشاط وبعده", "تجميع الصور والفيديوهات والمرفقات مع مشرف النشاط.", "أحمد مدحت الأمين", M_),
    ("التحرير والصياغة البصرية", "قبل النشر", "صياغة الخبر ومراجعة البيانات وإعداد المواد البصرية.", "أحمد مدحت الأمين", G_),
    ("التحقق وضبط الجودة", "قبل النشر", "فحص الأسماء والصور وسلامة اللغة وملاءمة المحتوى.", "إدارة المشروع", P_),
    ("النشر على المنصة", "عقب المراجعة", "إضافة الخبر والوسائط للمجلة واختبار ظهورهما.", "أحمد مدحت الأمين", O_),
    ("التصنيف والأرشفة", "عقب النشر", "ربط المحتوى بالعام والفصل الدراسي والقسم المناسب.", "أحمد مدحت الأمين", M_),
    ("المتابعة وتطوير الأداء", "دوريًا", "رصد الإحصاءات والملاحظات وتحديد أولويات التطوير.", "أحمد مدحت ومدير المدرسة", G_),
]
X(f'''{BL()}{H("الخطة التشغيلية", "ثماني خطوات منظمة من التخطيط حتى الأرشفة")}
<div class="abs sd-plan" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-pl" style="--c:{c}" data-a="card"><div class="hd"><span class="wk">{wk}</span><span class="num">{i + 1:02d}</span></div><h5>{t}</h5><p>{d}</p><div class="ft"><span>{who}</span></div></div>' for i, (t, wk, d, who, c) in enumerate(_op))}
</div>''', "")

# ============ 08 RESULTS & STATS (dark) ============
X(f'''{DK()}{H("النتائج والإحصائيات الفعلية", "رصد مباشر للوصول والتغطيات والأرشيف التراكمي", dk=True)}
<div class="abs sd-shot" style="right:110px;top:245px;width:820px;height:515px" data-a="zoom"><img src="img/rep/magazine/p-19.jpg" data-lb="img/rep/magazine/p-19.jpg" alt=""><span class="cap">مؤشر الزوار والأرشيف الفصلي</span></div>
<div class="abs sd-shot" style="left:110px;top:245px;width:820px;height:515px" data-a="zoom"><img src="img/rep/magazine/p-20.jpg" data-lb="img/rep/magazine/p-20.jpg" alt=""><span class="cap">توزيع التغطيات والتفاعل عبر الأقسام</span></div>
<div class="abs x4strip" style="left:110px;right:110px;bottom:70px">
 <div><b data-count="24679" data-sep="1">0</b><span>زائرًا منذ إنشاء المجلة</span></div>
 <div><b data-count="3">0</b><span>أعوام دراسية مؤرشفة (1445–1448هـ)</span></div>
 <div><b data-count="7">0</b><span>أقسام تحريرية نشطة</span></div>
 <div><b data-count="90" data-suf="%+">0</b><span>مستهدف تغطية الأنشطة المدرسية</span></div>
</div>''', "", dark=True)

# ============ 09 IMPACT (6) ============
_imp = [
    ("الطلاب", "مساحة رقمية لنشر الإنتاج الطلابي وإبراز المواهب.", "المقالات والتجارب المنشورة بأسماء الطلاب", P_),
    ("المعلمون", "إبراز الجهود والممارسات التعليمية والأنشطة المشرف عليها.", "تغطيات البرامج والحصص والمبادرات", O_),
    ("القيادة المدرسية", "مرجع رقمي يساعد على متابعة ما نُشر من برامج وإنجازات.", "أرشيف المجلة وروابط التغطيات", M_),
    ("أولياء الأمور", "الاطلاع على الأنشطة والإنجازات المدرسية بيسر.", "الصفحات العامة المنشورة والاستطلاعات", G_),
    ("التقويم المدرسي", "تسهيل الاستدلال على الممارسات والبرامج بشواهد رقمية.", "الروابط المؤرشفة المطابقة للسجلات", P_),
    ("استدامة التوثيق", "حفظ المحتوى عبر فترات متعددة وتقليل تشتت الشواهد.", "الأرشيف الزمني للمجلة", O_),
]
X(f'''{BL()}{H("الأثر التربوي والمؤسسي", "قيمة مضافة لكل شريك في العملية التعليمية")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><b>{i + 1:02d}</b><h5 style="margin-top:0">{t}</h5><p style="margin-bottom:10px">{d}</p><small style="font:700 17px Cairo;color:{c if c != G_ else "#C25A00"}">الشاهد: {ev}</small></div>' for i, (t, d, ev, c) in enumerate(_imp))}
</div>''', "")

# ============ 10 EVIDENCE INDEX (ش01..ش08) ============
_evs = [
    ("ش01", "الأرشيف الإلكتروني للمجلة", "التنظيم الزمني وحفظ الإنجازات", P_),
    ("ش02", "انطلاق فعاليات أولمبياد النخبة", "توثيق المبادرات والمنافسات", O_),
    ("ش03", "مهرجان العلوم والابتكار", "الأنشطة العلمية والإبداع", M_),
    ("ش04", "تصفيات بطولة السباحة الحرة", "الأنشطة الرياضية", G_),
    ("ش05", "مبادرة اقرأ وارتقِ ورتّل", "البرامج القيمية والتربوية", P_),
    ("ش06", "زيارة متحف للماضي أثر", "التعلم خارج الصف", O_),
    ("ش07", "الذكاء الصناعي والتكنولوجيا", "الإنتاج التحريري الطلابي", M_),
    ("ش08", "أرامكو السعودية: عملاق الطاقة", "المشاركات المعرفية الطلابية", G_),
]
X(f'''{BL()}{H("فهرس الشواهد والمرفقات", "ثمانية شواهد رقمية موثّقة ومرتبطة بمجالات الاستدلال")}
<div class="abs sd-evg" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="sd-ev" style="--c:{c}" data-a="card"><span class="code">{code}</span><h5>{t}</h5><p>{d}</p></div>' for code, t, d, c in _evs)}
</div>''', "")

# ============ 11 CHALLENGES & DEVELOPMENT (7) ============
_chl = [
    ("تصنيف التغطيات حسب المجال", "إعادة تصنيف المحتوى المنشور بدقة وفق المجالات."),
    ("مراجعة الأعوام المؤرشفة", "مراجعة السجلات وأرشفة المواد المتاحة في الأرشيف التاريخي."),
    ("لوحة الإحصاءات التفصيلية", "تطوير لوحة تقارير دورية لعدد الزيارات والمنشورات."),
    ("قياس رضا المستفيدين", "تطبيق استبانات إلكترونية للطلاب والأسرة فصليًا."),
    ("انتظام التوثيق بالموعد", "ربط النشر بخطة النشاط لتغطية 90%+ من البرامج."),
    ("استمرارية التحديث والتشغيل", "إعداد دليل تشغيلي وتحديد مسؤول بديل ونسخ احتياطية."),
    ("ضبط جودة الوسائط والمحتوى", "اعتماد قائمة مراجعة قبل النشر لضمان الجودة والخصوصية."),
]
X(f'''{BL()}{H("التحديات وخطة التطوير", "سبع مبادرات تحسينية لضمان الجودة والاستدامة")}
<div class="abs x4ch" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="c" style="{"grid-column:span 2" if i == 6 else ""}" data-a="card"><div class="p" style="padding:16px 20px"><small><i>{i + 1:02d}</i> التحدي</small><b style="font-size:22px">{a}</b></div><div class="s" style="padding:16px 20px"><small>{IC("check", 18, M_, 3)} الإجراء التطويري</small><p style="font-size:18px">{b}</p></div></div>' for i, (a, b) in enumerate(_chl))}
</div>''', "")

# ============ 12 RECOMMENDATIONS (6) ============
_recs = [
    ("استكمال تصنيف المحتوى", "توزيع التغطيات على المجالات العلمية والثقافية والرياضية والتربوية والمجتمعية.", P_),
    ("توحيد معايير النشر", "اعتماد نموذج يضمن سلامة اللغة ودقة المعلومات وجودة الوسائط والخصوصية.", O_),
    ("تعزيز المشاركة الطلابية", "تخصيص مساحة دورية لنشر المقالات والتجارب والمشروعات الإبداعية.", M_),
    ("تطوير لوحة مؤشرات الأداء", "تقارير تفصيلية لأعداد المنشورات والزيارات وانتظام النشر والأرشفة.", G_),
    ("قياس رضا المستفيدين", "استطلاعات دورية للطلاب وأولياء الأمور وتحليلها لاتخاذ قرارات تطويرية.", P_),
    ("ضمان الاستدامة التشغيلية", "تحديد مسؤوليات النشر والمتابعة وإعداد دليل تشغيلي ونسخ احتياطية.", O_),
]
X(f'''{BL()}{H("التوصيات", "ست توصيات لتعزيز الأثر والاستدامة")}
<div class="abs x3goals x4goals" style="left:110px;right:110px;top:245px;bottom:80px;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">
{''.join(f'<div class="gl" style="--c:{c}" data-a="card"><b>{i + 1:02d}</b><h5 style="margin-top:0">{t}</h5><p>{d}</p></div>' for i, (t, d, c) in enumerate(_recs))}
</div>''', "")

# ============ 13 CONCLUSION + SIGNATURES (dark) ============
X(f'''{DK()}
<div class="abs" style="left:110px;top:220px;width:600px">
 <div class="sd-shot" style="width:600px;height:380px" data-a="zoom"><img src="img/plat/11-magazine.png" data-lb="img/plat/11-magazine.png" alt=""><span class="cap">مجلة النخبة الرقمية · الإدارة المدرسية</span></div>
 <div style="margin-top:24px;padding:24px 28px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);text-align:center" data-a="up">
  <div style="font:800 32px Cairo;color:{G_}">نكتب الحكاية… ونوثّق الإنجاز</div>
  <div style="font:500 20px/1.6 Cairo;color:rgba(255,255,255,.78);margin-top:6px">متوسطة وثانوية نخبة الشمال الأهلية · 1448هـ</div>
 </div>
</div>
<div class="abs kick" style="right:110px;top:115px;color:{G_}" data-a="up">مجلة النخبة الرقمية · الخاتمة</div>
<div class="abs" style="right:110px;top:160px;width:1050px;font:800 54px/1.45 Cairo;color:#fff" data-a="up">لأن كل إنجاز يستحق أن <span style="color:{G_}">يُروى</span>… وكل أثر يستحق أن <span style="color:#7FD6CB">يبقى</span></div>
<div class="abs x4cl" style="right:110px;top:375px;width:1040px">
 <p data-a="up">لم تكن مجلة النخبة الرقمية مجرد مساحة إلكترونية لنشر الأخبار والصور؛ بل تجربة مدرسية تعيد تقديم النشاط الطلابي بصورة منظمة تحفظ لحظاته وتبرز إبداعاته.</p>
 <p data-a="up">فالقيمة الأعمق للمشروع هي <b>تحويل الإنجازات</b> من أحداث تنتهي بانتهاء تنفيذها إلى <b>محتوى موثق</b> يمكن الرجوع إليه والبناء عليه.</p>
</div>
<div class="abs row" style="right:110px;bottom:90px;gap:22px">
 <div class="x4sign" data-a="card"><span>مدير المدرسة</span><b>محمد نصر الدين</b><em>مدير متوسطة وثانوية نخبة الشمال الأهلية</em></div>
 <div class="x4sign" data-a="card"><span>معدّ التقرير</span><b>أحمد مدحت الأمين</b><em>رائد النشاط بمتوسطة وثانوية نخبة الشمال الأهلية</em></div>
</div>''', "", dark=True)

end()
