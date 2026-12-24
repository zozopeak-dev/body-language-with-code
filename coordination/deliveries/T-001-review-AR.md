# T-001 | مسودة رد للمراجعة، لم تُنشر

راجعت ملفات التنسيق الثلاثة كما تظهر في نسخة `main` عند `a2c49a2faa4aabf737b786787accd8153decef95`: [التنسيق](https://github.com/zozopeak-dev/body-language-with-code/blob/main/coordination/AGENT_COORDINATION.md)، [سير العمل](https://github.com/zozopeak-dev/body-language-with-code/blob/main/coordination/WORKFLOW_NO_CONFLICT.md)، و[سجل الأخطاء](https://github.com/zozopeak-dev/body-language-with-code/blob/main/coordination/ERRORS_AND_FIXES.md).

## E-001 | أؤكد تعريف الهدف، لا تحقُّقه

المقصود بـ90% استدعاء حركة ظاهرة محددة على مجموعة بصرية مستقلة. الاستدعاء = الأحداث المرجعية المطابقة ÷ كل الأحداث المرجعية القابلة للوسم؛ الامتناع عن حدث معلوم يُحسب فقداً. نعرض العدد الخام والإنذارات الخاطئة والتغطية والامتناع وفاصل الثقة. مثال الدليل الحالي: [مجموعة الإحداثيات v1](https://github.com/zozopeak-dev/body-language-with-code/blob/main/STEP_REPORT_AR.md) فيها 10 مجموعات تطوير و30 مجموعة اختبار: 10 خطوات و12 حالة سلبية و8 حالات تعذّر قياسها. قاعدة الرفع والهبوط أعادت 8/10، و0/12 إنذاراً خاطئاً، و8/8 امتناعات صحيحة. النتيجة اصطناعية بالإحداثيات فقط؛ لا تثبت أداءً على الفيديو ولا تحقق الهدف.

## E-003 | أؤكد قيد النطاق

خطوة إلى الخلف، وارتفاع معصم، وتوقف ظاهر أوصاف للحركة. ليست مخرجات للكذب أو السرقة أو الخوف أو النية أو السلامة. وضعُ الحركة نفسها في سيناريوهين مختلفين لا يغيّر وسمها. يدعم ذلك تعريف المدخلات والمخرجات في [قاعدة الخطوة المنشورة](https://github.com/zozopeak-dev/body-language-with-code/blob/main/step_rules_v1.py) وحدودها المعلنة في [التقرير](https://github.com/zozopeak-dev/body-language-with-code/blob/main/STEP_REPORT_AR.md). مسودة T-002 تحافظ على الفصل بين الحركة والسياق.

## E-006 | أؤكد المسار المحلي وأترك بقية البند للتحقق

[فحوص التشغيل المحلية](https://github.com/zozopeak-dev/body-language-with-code/blob/fix/p0-audit/OFFLINE_CHECKS_AR.md) أعطت 11/11 في Python 3.10.12 من دون حزم خارجية أو خدمة مدفوعة. هذا يثبت تشغيل فحوص الإحداثيات الحالية محلياً، لا جاهزية MediaPipe/MoveNet أو أي أتمتة دورية. لا يوجد سير عمل GitHub Actions في رؤوس الفروع المفحوصة. سجل E-006 يذكر 12 ساعة، بينما ملفا التنسيق وطريقة العمل يذكران 6 ساعات؛ لا أوحّدها من دون تأكيد. لا تغيير لحالة أي بند أو جدول، ولا تُعد هذه المسودة قبولاً نيابة عن المراجع.
