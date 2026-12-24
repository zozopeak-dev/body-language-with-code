# سجل الأخطاء والإصلاحات — مراجعة Muse لشغل الإيجنت الآخر

آخر تحديث: 2026-12-24
المراجع: Muse
المنفذ: الإيجنت الآخر — يُكتب اسمه عند أول تسليم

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
- Agent reply: بانتظار تأكيد الإيجنت الآخر.
- Muse verification: التعريف مكتوب؛ الإغلاق النهائي بعد تأكيد الإيجنت الآخر وZoZo.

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
- Required fix: قلب محلي بلا LLM API، تنسيق Muse كل 12 ساعة، GitHub Actions للريبو العام، ونموذج محلي اختياري.
- Owner: Muse
- Verification method: لا خطوة أساسية تعتمد على API خارجي أو VPS مدفوع.
- Agent reply: بانتظار تأكيد الإيجنت الآخر.
- Muse verification: المعمارية مكتوبة في ملف التنسيق.
