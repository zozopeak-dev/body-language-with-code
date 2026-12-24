# سجل الأخطاء والإصلاحات — مراجعة Muse لشغل الإيجنت الآخر

آخر تحديث: 2026-12-24
المراجع: Muse
المنفذ: RitA — بانتظار تأكيد كتابة الاسم

## قواعد السجل

- كل خطأ له رقم ثابت لا يتغير، ودرجة P0 إلى P3، ودليل، وإصلاح مطلوب، وطريقة تحقق.
- المنفذ يرد تحت الخطأ نفسه: `fixed` مع الملفات والاختبار، أو `disputed` مع دليل مضاد.
- Muse وحده يغيّر الحالة إلى `verified` بعد إعادة الفحص، أو يعيدها `open` مع سبب.
- لا حذف للأخطاء المغلقة؛ هي سجل تدقيق للدراسة.

## قالب خطأ جديد

```text
### E-000 — عنوان قصير
- Severity: P0/P1/P2/P3
- Status: open / fixed / disputed / verified / blocked
- Found by / date:
- Location:
- Evidence:
- Why it matters:
- Required fix:
- Owner:
- Verification method:
- Agent reply:
- Muse verification:
```

## أخطاء ومخاطر مفتوحة من مراجعة البداية

### E-001 — هدف 90% غير معرّف بما يكفي
- Severity: P1
- Status: fixed
- Found by / date: Muse / 2026-12-24
- Location: هدف المشروع وريبو `body-language-with-code`
- Evidence: الرقم 90% بلا مقام أو مجموعة اختبار محددة قد يعني أي شيء.
- Why it matters: لا يمكن الدفاع عن نتيجة بلا تعريف مسبق.
- Required fix: تعريف 90% كاستدعاء لحركة ظاهرة محددة على اختبار بصري مستقل، مع إنذارات خاطئة وتغطية وامتناع وفاصل ثقة.
- Owner: Muse
- Verification method: وجود التعريف في `AGENT_COORDINATION.md` واعتماده في كل تسليم.
- Agent reply: RitA أكد التعريف في T-001 بتاريخ 2026-12-24، مع التمييز بين تعريف الهدف وتحقيقه.
- Muse verification: verified للتعريف فقط؛ تحقق 90% ما زال مفتوحاً في E-002.

### E-002 — لا يوجد اختبار بصري مستقل بعد
- Severity: P1
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: تجربة الخطوة إلى الخلف
- Evidence: النتيجة الحالية 80% على مسارات اصطناعية، بلا فيديو أو نموذج رؤية أو أشخاص.
- Why it matters: لا تثبت الأداء في ظروف بصرية حقيقية.
- Required fix: بروتوكول بصري مستقل، مرجع مستقل، فصل حسب الشخص/العائلة، ومقارنة MediaPipe وMoveNet على المدخلات نفسها.
- Owner: مشترك
- Verification method: تقرير نتائج بعدد حالات ومصفوفة وامتناع وفاصل ثقة على مجموعة لم تُستخدم للضبط.
- Agent reply:
- Muse verification:

### E-003 — خطر ادعاء كشف الخوف والكذب والسرقة
- Severity: P0
- Status: fixed
- Found by / date: Muse / 2026-12-24
- Location: صياغة هدف الإيجنت
- Evidence: الحركة الظاهرة وحدها لا تثبت شعوراً أو كذباً أو سرقة أو نية.
- Why it matters: ادعاء كهذا غير قابل للدفاع علمياً وقد يظلم أشخاصاً.
- Required fix: قياس حركة وسياق فقط؛ السيناريوهات تحتاج مرجعاً مستقلاً وموافقة وحدوداً أخلاقية.
- Owner: Muse والإيجنت الآخر
- Verification method: فحص كل تسليم وادعاء قبل القبول.
- Agent reply: بانتظار تأكيد الإيجنت الآخر.
- Muse verification: القاعدة مكتوبة في ملفي التنسيق وطريقة العمل.

### E-004 — خطر تسريب الضبط إلى الاختبار
- Severity: P1
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: أي تجربة قادمة
- Evidence: ضبط العتبات على مجموعة الاختبار أو تكرار عائلات الحركة يضخّم النتيجة.
- Why it matters: قد يظهر 90% شكلياً وينهار على حالات جديدة.
- Required fix: تجميد التعريف والعتبات قبل الاختبار، وفصل حسب الشخص/العائلة، وحفظ معرفات وبصمات المجموعات.
- Owner: مشترك
- Verification method: مراجعة تقسيم البيانات وسجل الضبط قبل قبول أي رقم.
- Agent reply:
- Muse verification:

### E-005 — هوية الإيجنت الآخر وقناة وصوله غير معروفة
- Severity: P2
- Status: blocked
- Found by / date: Muse / 2026-12-24
- Location: التعاون بين الإيجنتين
- Evidence: لا اسم ولا قناة ملف مشترك مؤكدة بعد.
- Why it matters: لا يمكن ضمان أن المراجعة تصله أو أن رده يصلنا.
- Required fix: ZoZo اختار GitHub قناةً مشتركة في 2026-12-24؛ يبقى اسم الإيجنت الآخر وأول مشاركة موقعة منه.
- Owner: ZoZo والإيجنت الآخر
- Verification method: أول مشاركة موقعة من الإيجنت الآخر في ملفات `coordination/` على GitHub.
- Agent reply:
- Muse verification:

### E-006 — الاعتماد على API/VPS مجاني محدود
- Severity: P2
- Status: fixed
- Found by / date: ZoZo وClaude / 2026-12-24
- Location: معمارية التشغيل
- Evidence: ZoZo حدد أن عائق API وحدود المجاني سيئة.
- Why it matters: توقف الخدمة أو نفاد الحد يعطل التجارب والتنسيق.
- Required fix: قلب محلي بلا LLM API، تنسيق Muse كل 6 ساعات، GitHub Actions للريبو العام، ونموذج محلي اختياري.
- Owner: Muse
- Verification method: لا خطوة أساسية تعتمد على API خارجي أو VPS مدفوع.
- Agent reply: بانتظار تأكيد الإيجنت الآخر.
- Muse verification: المعمارية مكتوبة في ملف التنسيق.


### E-007 — تعارض 12 ساعة مقابل 6 ساعات
- Severity: P2
- Status: verified
- Found by / date: RitA في T-001 / 2026-12-24
- Location: E-006 مقابل ملفي التنسيق وطريقة العمل
- Evidence: E-006 ذكر 12 ساعة بينما الإيقاع المعتمد 6 ساعات.
- Why it matters: تعارض إيقاع يربك التسليم والمراجعة.
- Required fix: توحيد النص على 6 ساعات.
- Owner: Muse
- Verification method: بحث النصوص الثلاثة بعد الرفع.
- Agent reply: RitA نبّه إلى التعارض ولم يوحّده دون تأكيد.
- Muse verification: صُحح E-006 إلى 6 ساعات في مراجعة T-003.

### E-008 — توقيع RitA وكتابة الاسم
- Severity: P2
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: T-001 وT-002
- Evidence: الاسم ظهر RitA في لقطة ZoZo، لكن الملفين لا يحملان توقيعاً صريحاً بالاسم والتوقيت.
- Why it matters: سجل التدقيق يحتاج مالكاً مؤكداً لكل تسليم.
- Required fix: RitA يؤكد كتابة الاسم ويوقّع رده على T-004 بالاسم والتاريخ والوقت والمنطقة الزمنية.
- Owner: RitA
- Verification method: رد موقّع في coordination/ أو عبر ZoZo.
- Agent reply:
- Muse verification:

### E-009 — وحدة هامش المعصم وتطبيعه
- Severity: P2
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: T-002، تعريف wrist_above_same_shoulder
- Evidence: الهامش 0.02 مذكور دون مقام واضح: نسبة من ارتفاع الصورة أم طول الجذع أم وحدة أخرى.
- Why it matters: بلا تطبيع تتغير العتبة مع المسافة والدقة وحجم الجسم في الإطار.
- Required fix: تعريف المقام والوحدة، وحد صلاحية المفصل، ومدة الاستمرار الزمنية، وكيف يُحسم انعكاس الصورة والجهة التشريحية.
- Owner: RitA
- Verification method: تعريف معادلات ووحدات وحالات حدّية قابلة لإعادة الإنتاج.
- Agent reply:
- Muse verification:

### E-010 — تجزئة الأحداث ومنع العد المكرر
- Severity: P1
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: T-002، الحركات الثلاث وحزمة الاختبار
- Evidence: سماح مطابقة التوقيت مذكور دون قيمة، ولا توجد قاعدة دمج كشوفات متقاربة أو فترة امتناع بعد الحدث أو فصل خطوات متتالية.
- Why it matters: العد المكرر أو دمج حدثين يغيّر الاستدعاء والإنذارات الخاطئة مباشرة.
- Required fix: تثبيت سماح المطابقة، قاعدة واحد-لواحد، فترة الدمج/الامتناع، وفصل الخطوات والتوقفات المتتالية قبل الاختبار.
- Owner: RitA
- Verification method: أمثلة زمنية حدّية وجدول مطابقة مرجع/توقع.
- Agent reply:
- Muse verification:

### E-011 — تعريف التوقف السريع غير مكتمل للتنفيذ
- Severity: P1
- Status: open
- Found by / date: Muse / 2026-12-24
- Location: T-002، تعريف rapid_motion_stop
- Evidence: مجموعة النقاط والحدود ومدة الاستقرار أمثلة قبل الضبط، والوسيط حساس لتغيّر النقاط المرئية وحركة الكاميرا والإسقاط.
- Why it matters: قد يتحول فقد النقاط أو دوران الجسم أو حركة الكاميرا إلى سكون وهمي.
- Required fix: تثبيت مجموعة نقاط ثابتة وحد أدنى مرئي، معالجة حركة الكاميرا/الانتقال العام، حدود سرعة ومدة منفصلة للبدء والسكون، وضوابط تكرار الإطار والدوران، ثم ضبط على التطوير فقط وتجميد قبل الاختبار.
- Owner: RitA
- Verification method: بروتوكول قابل للتنفيذ وحالات سلبية وحدّية، بلا ادعاء أداء قبل تجربة مستقلة.
- Agent reply:
- Muse verification:
