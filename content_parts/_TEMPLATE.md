# Content part template — individual visa pages (mazaaroundtheworld.com)

You write ONE Python file per country: `content_parts/<slug>.py` in
`~/workspace/your_files/maza-around-world-website/`. It will be merged into
build.py by the coordinator. Do NOT edit build.py or any HTML.

## File structure (exact)

```python
# -*- coding: utf-8 -*-
# <Country> individual visa pages — fees/status verified Dec 2026.
GROUPS = [
 ("🧳 سياحة ودراسة", [
  dict(slug="visa-visitor", icon="🧳", name="فيزا الزيارة",
       title="فيزا الزيارة لكندا (TRV)",
       desc="سطر قصير يظهر في الكارت — أهم نقطة في الفيزا",
       intro="فقرة شرح: إيه هي الفيزا دي، بتسمح بإيه، أهم شرط عملي. 3-5 جمل بالمصري البسيط.",
       who="مناسبة لمين بالظبط — جملة أو جملتين.",
       specs=["مواصفة 1", "مواصفة 2", "مواصفة 3", "مواصفة 4"],
       req=["متطلب 1", "متطلب 2", "..."],
       docs=["ورقة 1", "ورقة 2", "..."],
       steps=["خطوة 1", "خطوة 2", "..."],
       fees="الرسوم الحالية بالأرقام والعملة. لو مش متأكد: راجع الموقع الرسمي لآخر تحديث للرسوم.",
       time="مدة المعالجة المعتادة.",
       source_name="IRCC (canada.ca)",
       source_url="https://www.canada.ca/...",
       videos=[]),
 ]),
 ("💼 شغل واستثمار", [ ... ]),
 ("❤️ هجرة ولم شمل", [ ... ]),
 ("🛡️ أنواع خاصة", [ ... ]),
]

STATUS_LINES = {
 "/canada/visa-visitor/": ["سطر حالة حالية 1", "سطر حالة 2"],
 # one entry per page slug above — real current status Dec 2026
}
```

## Rules (Mohamed's — non-negotiable)

- Language: simple Egyptian-flavored Arabic, easy to read, like the USA pages
  already in build.py. Visa/program official names stay in English where
  that's how people know them (Express Entry, Skilled Worker...).
- Every page: intro (إيه هي) + who (مناسبة لمين) + specs (مواصفات الفيزا،
  3-5 بنود) + req (المتطلبات، 4-6) + docs (الورق المطلوب، 4-6) + steps
  (الخطوات واحدة واحدة، 4-6) + fees + time + source_name + source_url
  (official government site) + videos.
- VERIFY fees, thresholds, caps, draw numbers and current status with web
  search (browser.search / browser.open on official pages). NEVER invent a
  fee or number. If you cannot verify, write
  "راجع الموقع الرسمي لآخر تحديث للرسوم" instead of guessing.
- STATUS_LINES: the 📌 الحالة الحالية box — is it open/closed, latest draw
  + cutoff, cap reached, deadline, fee change, program renamed/closed.
  Verified Dec 2026 facts only; if unverifiable, one line saying
  "بنرصد التحديثات الرسمية كل يوم — تابع المصدر الرسمي لآخر حالة" is
  acceptable, but try hard to find the real status first.
- If a program was renamed/closed/paused, SAY SO clearly in intro + status
  (like Spain golden visa abolished 3 Apr 2025).
- NEVER write the word "منقولة" anywhere.
- No personal photos, no invented video IDs. videos=[] unless your brief
  gives you real channel video IDs for that country.
- Python must be valid: run `python3 -c "import ast; ast.parse(open('content_parts/<slug>.py',encoding='utf-8').read())"`
  and also import it and print page count before reporting.
- Slugs: exactly as listed in your brief (path = /<country>/<slug>/).
- Group headings: use exactly "🧳 سياحة ودراسة" / "💼 شغل واستثمار" /
  "❤️ هجرة ولم شمل" / "🛡️ أنواع خاصة" — omit a group only if it would be empty.
- name: short Arabic name for dropdown/card (e.g. "العامل الماهر Skilled Worker").
- title: full page title (e.g. "فيزا العامل الماهر Skilled Worker لإنجلترا").
- desc: one short line for the card.

## Example (real USA page, for tone/length)

dict(slug="visa-b1-b2", icon="🧳", name="السياحة والأعمال B1/B2",
     title="فيزا السياحة والأعمال B1/B2 لأمريكا",
     desc="زيارة سياحة أو شغل قصير — إزاي تقنع القنصل إنك راجع",
     intro="دي أشهر فيزا أمريكية على الإطلاق: الـ B1 لرحلات الشغل القصيرة زي الاجتماعات والمؤتمرات والتفاوض، والـ B2 للسياحة وزيارة الأهل والعلاج. غالباً بتطلع فيزا واحدة مشتركة اسمها B1/B2. الفيزا دي مش للشغل ولا للإقامة، ومدة صلاحيتها حاجة ومدة قعدتك في كل مرة حاجة تانية خالص: ضابط الحدود في المطار هو اللي بيحدد هتقعد قد إيه، وغالباً لحد 6 شهور في المرة الواحدة.",
     who="لأي حد عايز يزور أمريكا سياحة، أو يزور أهله، أو يحضر مؤتمر أو اجتماع شغل، أو يتعالج — لفترة قصيرة ويرجع بلده.",
     specs=["فيزا زيارة مؤقتة — ممنوع الشغل أو الدراسة بدوام كامل بيها",
            "ضابط الحدود بيحدد مدة الإقامة في كل دخول، وغالباً لحد 6 شهور",
            "ممكن تطلع متعددة الدخول بصلاحية سنين حسب جنسيتك وملفك",
            "أهم شرط عملي: تقنع القنصل إن عندك روابط قوية ببلدك وإنك راجع"],
     req=["جواز سفر ساري",
          "تعبئة نموذج DS-160 أونلاين بالكامل وبمعلومات صحيحة 100%",
          "دفع رسم الفيزا وحجز مقابلة في السفارة الأمريكية",
          "روابط قوية ببلدك: شغل ثابت، أسرة، ممتلكات، التزامات",
          "قدرة مالية واضحة على تكاليف الرحلة من غير ما تشتغل هناك"],
     docs=["جواز سفر ساري وصورة شخصية بالمواصفات المطلوبة",
           "صفحة تأكيد نموذج DS-160 وإيصال دفع الرسوم",
           "كشف حساب بنكي حديث يبين حركتك المالية",
           "خطاب من جهة الشغل فيه مرتبك وإجازتك المعتمدة",
           "خطة سفر مبدئية: هتروح فين وهتقعد فين وقد إيه"],
     steps=["تملأ نموذج DS-160 من موقع وزارة الخارجية الأمريكية",
            "تعمل حساب في نظام حجز المواعيد وتدفع رسم الفيزا",
            "تحجز معاد المقابلة في السفارة",
            "تحضر المقابلة بجوازك ومستنداتك وتجاوب بصراحة واختصار",
            "لو اتوافق عليك، الفيزا بتتلزق في الجواز وتستلمه بعد أيام"],
     fees="رسم التقديم 185 دولار للفرد شامل الأطفال، ومش بيترجع حتى لو اترفضت.",
     time="معاد المقابلة بيختلف من سفارة للتانية — ممكن أسابيع وممكن شهور، فقدم واحجز بدري.",
     source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
     source_url="https://travel.state.gov",
     videos=[("VSTgspQG7FU", "نموذج السفر لأمريكا اتغير — لازم تعرف قبل 21 ديسمبر")])

STATUS_LINES example:
"/usa/visa-b1-b2/": ["التقديم مفتوح طول السنة، والرسم الحالي 185 دولار للفرد.",
  "مواعيد المقابلات بتختلف من سفارة للتانية وممكن تطول — احجز بدري وتابع نظام حجز المواعيد الرسمي."]
