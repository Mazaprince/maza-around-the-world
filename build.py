#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static site generator for mazaaroundtheworld.com — ماظا حول العالم.
Run: python3 build.py   (regenerates all HTML pages in this folder)
Preview: python3 -m http.server 8000  then open http://localhost:8000
"""
import os, html, json, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "ماظا حول العالم"
DOMAIN = "https://www.mazaaroundtheworld.com"
FB = "https://facebook.com/mazaaroundtheworld"
YT = "https://youtube.com/@mazaaroundtheworld"
IG = "https://instagram.com/mazaaroundtheworld"  # TEMPORARILY REMOVED from site 2026-12-06 (Mohamed fixing his Instagram; re-add icon later)
# Real brand icons (inline SVG) — Mohamed asked for the actual YouTube/Facebook logos, not emoji
YT_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
          '<rect x="1" y="4.5" width="22" height="15" rx="4" fill="#FF0000"/>'
          '<path d="M10 8.5v7l6-3.5z" fill="#fff"/></svg>')
FB_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
          '<circle cx="12" cy="12" r="11" fill="#1877F2"/>'
          '<path d="M13.6 21v-7h2.35l.35-2.75h-2.7V9.5c0-.8.22-1.34 1.37-1.34h1.46V5.7c-.25-.03-1.12-.11-2.13-.11-2.1 0-3.54 1.29-3.54 3.65v2.01H8.4V14h2.36v7z" fill="#fff"/></svg>')

NAV = [("/", "الرئيسية"), ("/usa/", "أمريكا"), ("/canada/", "كندا"),
       ("/australia/", "أستراليا"), ("/new-zealand/", "نيوزيلندا"),
       ("/germany/", "ألمانيا"), ("/sweden/", "السويد")]

VISA_TYPES = [("work-visa", "فيزا عمل", "💼"), ("tourist-visa", "فيزا سياحة", "🧳"),
              ("study-visa", "فيزا دراسة", "🎓"), ("investment-visa", "فيزا استثمار", "📈")]

def yt_embed(vid, title):
    return (f'<div class="video-card"><div class="video-frame">'
            f'<iframe src="https://www.youtube.com/embed/{vid}" title="{html.escape(title)}" '
            f'loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
            f'picture-in-picture" allowfullscreen></iframe></div>'
            f'<p class="video-title">{html.escape(title)}</p></div>')

def videos_block(videos, heading="شاهد الفيديو"):
    if not videos:
        return ""  # no video yet: no placeholder (AdSense under-construction, Mohamed 2026-12-21)
    cards = "".join(yt_embed(v, t) for v, t in videos)
    return f'<section class="section"><h2>🎬 {heading}</h2><div class="videos-grid">{cards}</div></section>'

def assistant_widget():
    # Floating smart assistant (Mohamed's spec): full MAZA logo (transparent
    # PNG, whole diameter + text visible, no crop) as the avatar. The brain in assets/js/assistant.js searches the generated
    # index of this site's own pages and links visitors to the right
    # article — no external AI, so it cannot invent visa information.
    return f'''<div class="maza-assistant" data-maza-assistant>
  <section class="assistant-panel" id="maza-assistant-panel" role="dialog" aria-modal="false" aria-labelledby="maza-assistant-title" hidden>
    <div class="assistant-header">
      <span class="assistant-header-avatar"><img src="/assets/img/assistant-avatar.png?v=2" alt="لوجو ماظا حول العالم"></span>
      <span class="assistant-header-text">
        <strong id="maza-assistant-title">مساعد ماظا حول العالم</strong>
        <small>اسألني عن فيزا أو شغل أو منحة — قولّي مهنتك</small>
      </span>
      <button type="button" class="assistant-close" aria-label="اقفل المساعد">×</button>
    </div>
    <div class="assistant-messages" aria-live="polite"></div>
    <form class="assistant-form">
      <label class="assistant-sr-only" for="maza-assistant-input">اكتب سؤالك</label>
      <input class="assistant-input" id="maza-assistant-input" type="text" dir="auto" maxlength="300" autocomplete="off" placeholder="اكتب سؤالك أو مهنتك هنا… مثال: أنا ممرضة وعاوزة شغل">
      <button class="assistant-mic" type="button" aria-label="اتكلم بالمايك بدل الكتابة" aria-pressed="false" title="اتكلم بدل ما تكتب">🎤</button>
      <button class="assistant-send" type="submit">إرسال</button>
    </form>
  </section>
  <button type="button" class="assistant-launcher" aria-label="افتح مساعد ماظا حول العالم" aria-expanded="false" aria-controls="maza-assistant-panel">
    <span class="assistant-avatar-wrap"><img src="/assets/img/assistant-avatar.png?v=2" alt=""></span>
    <span class="assistant-launcher-label">اسألني</span>
  </button>
</div>
'''

def header(active=""):
    links = "".join(
        f'<a href="{u}"{" class=active" if u == active else ""}>{t}</a>' for u, t in NAV)
    return f'''<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="/">🌍 {SITE}</a>
    <button class="nav-toggle" aria-label="فتح القائمة" onclick="document.body.classList.toggle('nav-open')">☰</button>
    <nav class="main-nav">{links}</nav>
  </div>
</header>'''

def footer():
    links = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV[1:])
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <div class="logo">🌍 {SITE}</div>
      <p>دليلك البسيط للسفر والهجرة والدراسة: أمريكا، كندا، أستراليا، نيوزيلندا، وأوروبا — خطوة بخطوة وبالمصري.</p>
      <p class="socials">
        <a href="{FB}" target="_blank" rel="noopener">{FB_SVG} فيسبوك</a>
        <a href="{YT}" target="_blank" rel="noopener">{YT_SVG} يوتيوب</a>
      </p>
    </div>
    <div><h3>الدول</h3><nav class="footer-nav">{links}</nav></div>
    <div><h3>الأقسام الرئيسية</h3><nav class="footer-nav">
      <a href="/immigration/">🌍 الهجرة — كل أنواع الفيز</a>
      <a href="/jobs/">💼 فرص العمل</a>
      <a href="/scholarships/">🎓 المنح الدراسية</a>
      <a href="/tourism/">🧳 السياحة — كل دولة بمناطقها</a>
      <a href="/about/">من نحن</a>
      <a href="/privacy/">سياسة الخصوصية</a>
      <a href="/disclaimer/">إخلاء المسؤولية</a>
      <a href="/terms/">الشروط والأحكام</a>
      <a href="/contact/">اتصل بنا</a>
      <a href="mailto:contact@mazaaroundtheworld.com">✉️ contact@mazaaroundtheworld.com</a>
      <a href="{YT}" target="_blank" rel="noopener">قناة اليوتيوب</a>
      <a href="{FB}" target="_blank" rel="noopener">صفحة الفيسبوك</a>
    </nav></div>
  </div>
  <div class="container footer-bottom">
    <p>روابط حجز قد تمنحنا عمولة دون تكلفة إضافية عليك.</p>
    <p>© 2026 {SITE} — كل المعلومات هنا للإرشاد العام، والتأكيد النهائي دايماً من الموقع الرسمي لكل دولة.</p>
  </div>
</footer>'''


def _is_thin_quota(path):
    # AdSense low-value fix 2026-12-18: templated quota detail pages
    # (tourism item pages + numbered generic job/scholarship slugs)
    # stay reachable for visitors but out of search/AdSense review.
    parts=[p for p in path.split('/') if p]
    if len(parts)==4 and parts[1]=='tourism':
        return True
    if re.search(r'-(job|scholarship)-\d+$', path.rstrip('/')):
        return True
    return False

def page(path, title, desc, body, active=""):
    extra_head = '<meta name="robots" content="noindex,follow">\n' if _is_thin_quota(path) else ""
    if path == "/":
        extra_head = "".join(
            f'<link rel="preload" as="image" href="{url}">\n'
            for _, url in HERO_SLIDES)
    full_title = f"{title} | {SITE}" if title != SITE else f"{SITE} — دليلك للسفر والهجرة"
    doc = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta name="theme-color" content="#0b1f3a">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/img/assistant-avatar.png">
<link rel="apple-touch-icon" href="/assets/img/assistant-avatar.png">
<script>(function(){{var t=null;try{{t=localStorage.getItem('maza-theme');}}catch(e){{}}if(t!=='dark'&&t!=='light'){{t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}}document.documentElement.dataset.theme=t;}})();</script>
{extra_head}<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=20261208-fix2">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7778184970497201" crossorigin="anonymous"></script>
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
  (function () {{
      var script = document.createElement("script");
      script.async = 1;
      script.setAttribute("data-cmp-ab","2");
      script.src = 'https://tpembars.com/NjE0MDQy.js?t=614042';
      document.head.appendChild(script);
  }})();
</script>
</head>
<body>
{header(active)}
<main>
{body}
</main>
{currency_strip()}{footer()}
{assistant_widget()}
<script src="/assets/js/countries-nav.js?v=20261209-50"></script>
<script src="/assets/js/main.js?v=20261210-continents"></script>
<script src="/assets/js/assistant.js?v=20261209-accuracy" defer></script>
<script src="/assets/js/currency.js?v=20261208-thin" defer></script>
</body>
</html>
'''
    doc = doc.replace("20 دولة", f"{len(ORDER)} دولة")  # country count stays current as batches land
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    return path

def _as_list(items):
    # A plain string is ONE item, never an iterable of characters —
    # iterating a str here once shredded apply-box "fill" texts into
    # one <li> per character on hundreds of pages (fixed 2026-12-26).
    if items is None:
        return []
    if isinstance(items, str):
        return [items]
    return list(items)

def ul(items, cls="check-list"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in _as_list(items)) + "</ul>"

def ol(items):
    return '<ol class="steps-list">' + "".join(f"<li>{i}</li>" for i in _as_list(items)) + "</ol>"

# ---------------------------------------------------------------- content ---
# fees/times verified Dec 2026 against official pages where noted; every visa
# page tells the reader to confirm the latest fee on the official site.

COUNTRIES = []

COUNTRIES.append(dict(
    slug="usa", name="أمريكا", flag="🇺🇸",
    grad="linear-gradient(135deg,#0b1f3a 0%,#123a6d 55%,#8c1d2f 130%)",
    tagline="الحلم الأمريكي: شغل ودراسة واستثمار في أكبر اقتصاد في العالم",
    overview="أمريكا هي الوجهة الأولى لملايين المهاجرين كل سنة. الطرق الرسمية للدخول والإقامة كتير: فيز شغل مؤقتة وإقامة دائمة عن طريق الشغل، فيزا سياحة، فيزا دراسة، وفيزا استثمار بتوصّل للجرين كارد. في القسم ده هتلاقي شرح مبسط لكل طريق: المتطلبات، الخطوات، والرسوم — وبالمصري.",
    places=["تمثال الحرية ونيويورك", "هوليوود ولوس أنجلوس", "ديزني وورلد في أورلاندو", "جراند كانيون", "لاس فيجاس", "شلالات نياجرا"],
    cost="المعيشة بتختلف جداً من ولاية لولاية: مرتب 7,000 دولار في كاليفورنيا بيسيّب حوالي 600 دولار ادخار، في فلوريدا حوالي 1,950، وفي تكساس حوالي 2,350 — شوف سلسلة فيديوهات المعيشة تحت.",
    source_name="USCIS ووزارة الخارجية الأمريكية",
    source_url="https://www.uscis.gov",
    videos=[("OmTaDecbjsc", "مرتب 7000 دولار في كاليفورنيا بيكفي ولا لأ؟"),
            ("TobYne_JgC8", "مرتب 7000 دولار في فلوريدا بيكفي ولا لأ؟"),
            ("r-kj1Q-RNIQ", "مرتب 7000 دولار في تكساس بيكفي ولا لأ؟"),
            ("Er_nYEDyAbQ", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد")],
    news=[("تنبيه USCIS جديد PA-2026-22 من 29 ديسمبر 2026 وساري فورًا: متابعة ملفك من حسابك الإلكتروني عند USCIS هي الطريقة الأسرع والأكمل، وتغيير العنوان خطوة منفصلة لازم تتعمل خلال 10 أيام من الانتقال، وUSCIS بترد على طلبات الجهات الحكومية للتحقق من حالة الهجرة أو الجنسية (مزايا وتراخيص وتحقق ناخبين) حسب القانون الأمريكي.", "/usa/immigration/"),
          ("أمريكا غيّرت عنوان التقديم على الهجرة بالبريد من 1 ديسمبر 2026، وفيه مهلة للطلبات المختومة لحد 4 يناير 2027.", "/usa/work-visa/"),
          ("مبالغ استثمار EB-5 هتزيد من 1 يناير 2027: 937,500 دولار للمنطقة المستهدفة و1,250,000 دولار للعادي، حسب تاريخ استلام I-526/I-526E.", "/usa/visa-eb5/"),
          ("المحكمة الفيدرالية ألغت قانون مدة إقامة الطلبة الجديد، والنظام القديم زي ما هو.", "/usa/study-visa/")],
    visas={
      "work-visa": dict(
        intro="فيز الشغل في أمريكا نوعين: فيز مؤقتة بتخليك تشتغل فترة محددة عند صاحب شغل معين، وفيز إقامة دائمة (جرين كارد) عن طريق الشغل. أشهر الفيز المؤقتة: H-1B للمهن التخصصية اللي محتاجة شهادة جامعية، وH-2A/H-2B للشغل الموسمي، وL-1 للنقل داخل نفس الشركة، وO-1 لأصحاب القدرات الاستثنائية. أما الإقامة الدائمة عن طريق الشغل ففئاتها EB-1 وEB-2 وEB-3 حسب المؤهل والخبرة.",
        who="للمهندسين والأطباء والمبرمجين وأصحاب المهن التخصصية، وللعمال الموسميين، وللمديرين اللي بيتنقلوا من فرع شركتهم بره أمريكا لفرعها جوّه.",
        req=["عرض شغل حقيقي من صاحب شغل أمريكي في أغلب الفئات",
             "شهادة جامعية أو خبرة معادلة للمهنة المطلوبة (خصوصاً H-1B)",
             "صاحب الشغل يقدّم التماس (Petition) لإدارة الهجرة USCIS ويتوافق عليه",
             "في H-1B فيه قرعة سنوية لأن عدد الفيز محدود، والتسجيل بيكون في مارس غالباً",
             "جواز سفر ساري ومقابلة في السفارة بعد الموافقة على الالتماس"],
        steps=["تلاقي صاحب شغل أمريكي مستعد يرعاك (Sponsor)",
               "صاحب الشغل يقدّم الالتماس لـ USCIS ويدفع رسومه",
               "بعد الموافقة، تملأ نموذج DS-160 أونلاين",
               "تحجز مقابلة في السفارة الأمريكية وتدفع رسم الفيزا",
               "تحضر المقابلة بالمستندات، ولو اتوافق عليك تستلم الفيزا وتسافر"],
        fees="رسم مقابلة الفيزا للفئات اللي بتحتاج التماس (Petition-based) 205 دولار. رسوم الالتماس نفسه بيدفعها صاحب الشغل وبتختلف حسب النوع.",
        time="بيختلف جداً حسب النوع والقرعة ومواعيد السفارة — من شهور لسنة أو أكتر في بعض فئات الإقامة الدائمة.",
        source_name="USCIS", source_url="https://www.uscis.gov",
        videos=[("Er_nYEDyAbQ", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد")]),
      "tourist-visa": dict(
        intro="فيزا السياحة الأمريكية اسمها B1/B2: الـ B1 لرحلات الشغل القصيرة زي المؤتمرات والاجتماعات، والـ B2 للسياحة وزيارة الأهل والعلاج. غالباً بتطلع فيزا واحدة مشتركة B1/B2. الفيزا دي مش للشغل ولا للإقامة، وأهم حاجة في المقابلة إنك تثبت إنك راجع بلدك بعد الزيارة.",
        who="لأي حد عايز يزور أمريكا سياحة، أو يزور أهله، أو يحضر مؤتمر، أو يتعالج — لفترة قصيرة ويرجع.",
        req=["جواز سفر ساري",
             "تعبئة نموذج DS-160 أونلاين بالكامل",
             "دفع رسم الفيزا وحجز مقابلة في السفارة",
             "إثبات روابط قوية ببلدك: شغل ثابت، أسرة، ممتلكات — عشان تقنع القنصل إنك راجع",
             "إثبات قدرة مالية على تكاليف الرحلة (كشف حساب بنكي)"],
        steps=["تملأ نموذج DS-160 من موقع وزارة الخارجية",
               "تدفع رسم الفيزا وتعمل حساب في نظام حجز المواعيد",
               "تحجز معاد المقابلة في السفارة",
               "تحضر المقابلة بجوازك والمستندات الداعمة",
               "لو اتوافق عليك، الفيزا بتتلزق في الجواز وتستلمه بعد أيام"],
        fees="رسم التقديم 185 دولار للفرد (شامل الأطفال)، غير قابل للاسترداد حتى لو اترفضت.",
        time="معاد المقابلة بيختلف من سفارة للتانية — ممكن أسابيع وممكن شهور، فاحجز بدري.",
        source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
        source_url="https://travel.state.gov",
        videos=[("VSTgspQG7FU", "نموذج السفر لأمريكا اتغير — لازم تعرف قبل 21 ديسمبر")]),
      "study-visa": dict(
        intro="فيزا الدراسة الأشهر هي F-1 للدراسة الأكاديمية (جامعة، ماجستير، لغة في معهد معتمد)، وفيه M-1 للدراسة المهنية والتقنية، وJ-1 لبرامج التبادل. لازم الأول تتقبل في مؤسسة معتمدة في نظام SEVIS وتستلم نموذج I-20، وبعدين تقدّم على الفيزا.",
        who="للطلبة اللي اتقبلوا في جامعة أو معهد معتمد في أمريكا وعايزين يدرسوا بدوام كامل.",
        req=["قبول رسمي من مؤسسة معتمدة ونموذج I-20",
             "دفع رسوم SEVIS (لفيزا F-1 غالباً 350 دولار)",
             "إثبات قدرة مالية على المصاريف والمعيشة لأول سنة",
             "تعبئة DS-160 ودفع رسم الفيزا 185 دولار",
             "إقناع القنصل إن هدفك الدراسة وإنك راجع بعد ما تخلص"],
        steps=["تقدّم للجامعات وتستلم القبول ونموذج I-20",
               "تدفع رسوم SEVIS أونلاين",
               "تملأ DS-160 وتدفع رسم الفيزا وتحجز المقابلة",
               "تحضر المقابلة بالمستندات المالية والقبول",
               "تسافر قبل بداية الدراسة بحد أقصى 30 يوم"],
        fees="رسم الفيزا 185 دولار + رسوم SEVIS. مصاريف الجامعات نفسها بتختلف جداً من جامعة للتانية.",
        time="ابدأ التقديم للجامعات قبلها بسنة تقريباً، والمقابلة ممكن تتحجز بعد استلام الـ I-20.",
        source_name="وزارة الخارجية الأمريكية وUSCIS",
        source_url="https://travel.state.gov",
        videos=[("0pLEOj8tTSw", "خبر حلو لطلبة أمريكا — المحكمة ألغت القانون الجديد")]),
      "investment-visa": dict(
        intro="أشهر طريق استثماري للإقامة في أمريكا هو برنامج EB-5: تستثمر مبلغ محدد في مشروع بيخلق وظائف للأمريكان، وفي المقابل تاخد إقامة دائمة (جرين كارد) ليك ولأسرتك. وفيه كمان فيزا E-2 للمستثمرين من دول عندها معاهدة مع أمريكا — مصر من الدول دي — ودي فيزا مؤقتة قابلة للتجديد مرتبطة بإدارة مشروعك هناك.",
        who="للمستثمرين اللي معاهم رأس مال كبير وعايزين إقامة دائمة في أمريكا ليهم ولأسرتهم عن طريق الاستثمار.",
        req=["استثمار EB-5 حسب تاريخ استلام I-526/I-526E: قبل 1 يناير 2027 مبلغ 800,000 دولار في منطقة مستهدفة (TEA) أو 1,050,000 دولار في غيرها — ومن 1 يناير 2027 مبلغ 937,500 أو 1,250,000 دولار",
             "المشروع لازم يخلق 10 وظائف بدوام كامل على الأقل",
             "إثبات مصدر الأموال بشكل قانوني وموثق",
             "تقديم نموذج I-526E (عن طريق مركز إقليمي) أو I-526 (استثمار مباشر)",
             "رسوم التقديم الحكومية زادت من 30 نوفمبر 2026: I-526E بقت 7,850 دولار"],
        steps=["تختار المشروع أو المركز الإقليمي وتدرس ملفه كويس مع محامي هجرة",
               "تحوّل مبلغ الاستثمار وتجهز ملف مصدر الأموال",
               "تقدّم نموذج I-526E أو I-526 لإدارة الهجرة",
               "بعد الموافقة تكمل إجراءات الجرين كارد المشروط",
               "بعد سنتين تقدّم نموذج I-829 لإزالة الشروط والحصول على الإقامة الدائمة الكاملة"],
        fees="مبلغ الاستثمار حسب تاريخ استلام I-526/I-526E: قبل 1 يناير 2027 مبلغ 800,000 أو 1,050,000 دولار حسب المنطقة، ومن 1 يناير 2027 مبلغ 937,500 أو 1,250,000 دولار، غير الرسوم الحكومية ورسوم المحاماة والمركز الإقليمي.",
        time="العملية بتاخد عادة من سنتين لأربع سنين حسب المشروع وبلد التقديم.",
        source_name="USCIS", source_url="https://www.uscis.gov",
        videos=[("nuDbKJ2InZQ", "رسوم فيزا الاستثمار في أمريكا زادت أكتر من الضعف")]),
    }))

COUNTRIES.append(dict(
    slug="canada", name="كندا", flag="🇨🇦",
    grad="linear-gradient(135deg,#0b1f3a 0%,#5c1220 60%,#c8102e 130%)",
    tagline="هجرة بالنقاط وفرص حقيقية للمهاجرين الجداد",
    overview="كندا من أكتر دول العالم استقبالاً للمهاجرين، ونظامها واضح ومعتمد على النقاط في أغلب برامج الإقامة الدائمة. عندك Express Entry للمهارات، وبرامج ترشيح المقاطعات PNP، وتصاريح شغل ودراسة، وفيزا زيارة. هنا شرح مبسط لكل طريق.",
    places=["شلالات نياجرا", "برج CN في تورونتو", "جبال روكي وبانف", "فانكوفر", "كيبيك القديمة", "بحيرة لويز"],
    cost="المعيشة أرخص من أمريكا في مدن كتير، بس تورونتو وفانكوفر الإيجارات فيهم عالية. الصحة العامة مجانية للمقيمين، والتعليم الحكومي للأطفال مجاني.",
    source_name="IRCC — إدارة الهجرة الكندية (canada.ca)",
    source_url="https://www.canada.ca/en/immigration-refugees-citizenship.html",
    videos=[("PgRAX3kZGZU", "كندا دعت ألفين مهاجر والدرجة نزلت"),
            ("7SGyj3ADTrQ", "أونتاريو دعت حوالي 3 آلاف مهاجر والدرجة نزلت"),
            ("3nxR9ZwF96s", "آخر أخبار سقف تصاريح الدراسة في كندا")],
    news=[("سحب Express Entry رقم 454: دعوة 1,999 مهاجر لبرنامج الترشيح الإقليمي بحد أدنى 673 نقطة.", "/canada/work-visa/"),
          ("أونتاريو عملت أول سحوبات برنامجها الجديد ودعت حوالي 3 آلاف مهاجر.", "/canada/work-visa/"),
          ("كندا حدّثت مبالغ إثبات القدرة المالية لتصاريح الدراسة من سبتمبر 2025.", "/canada/study-visa/")],
    visas={
      "work-visa": dict(
        intro="الشغل في كندا له طريقين: تصريح شغل مؤقت (Work Permit) عند صاحب شغل معين أو مفتوح في حالات معينة، أو إقامة دائمة عن طريق Express Entry (نظام النقاط للمهارات) وبرامج ترشيح المقاطعات PNP. Express Entry بيجمع 3 برامج: العمالة الماهرة الفيدرالية، الخبرة الكندية، والحرف الماهرة.",
        who="لأصحاب المهارات والخبرة اللي عايزين يشتغلوا ويعيشوا في كندا، سواء بعرض شغل أو عن طريق نظام النقاط.",
        req=["لـ Express Entry: خبرة شغل مؤهلة، واختبار لغة معتمد (IELTS أو CELPIP للإنجليزي)، ومعادلة شهادة تعليمية",
             "نقاطك بتتحسب على السن والتعليم واللغة والخبرة — وكل ما تعلى فرصتك تكبر في السحوبات",
             "لتصريح الشغل المؤقت: عرض شغل من صاحب شغل كندي، وغالباً تصريح LMIA منه",
             "إثبات قدرة مالية للاستقرار في أول فترة (لبرامج الإقامة)",
             "كشف طبي وشهادة حسن سير وسلوك عند التقديم للإقامة"],
        steps=["تجهز اختبار اللغة ومعادلة الشهادة",
               "تعمل ملف Express Entry أونلاين وتدخل مجمع المرشحين",
               "لو جاتلك دعوة تقديم (ITA) في سحب، تقدّم ملف الإقامة كامل خلال 60 يوم",
               "تبصم (Biometrics) وتعمل الكشف الطبي",
               "تستلم تأكيد الإقامة الدائمة وتسافر"],
        fees="رسوم تصريح الشغل المؤقت 155 دولار كندي، ورسوم الإقامة الدائمة بتختلف حسب البرنامج — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="Express Entry غالباً بيخلص في حوالي 6 شهور بعد الدعوة، وتصاريح الشغل بتختلف حسب بلد التقديم.",
        source_name="IRCC (canada.ca)",
        source_url="https://www.canada.ca/en/immigration-refugees-citizenship.html",
        videos=[("PgRAX3kZGZU", "كندا دعت ألفين مهاجر والدرجة نزلت"),
                ("7SGyj3ADTrQ", "أونتاريو دعت حوالي 3 آلاف مهاجر والدرجة نزلت")]),
      "tourist-visa": dict(
        intro="فيزا الزيارة الكندية (Visitor Visa / TRV) بتسمحلك تزور كندا سياحة أو زيارة أهل لفترة قصيرة، غالباً لحد 6 شهور في المرة الواحدة. التقديم أونلاين، وبعد الموافقة بتبعت جوازك عشان الفيزا تتلزق فيه. الفيزا ممكن تطلع متعددة الدخول لحد نهاية صلاحية الجواز.",
        who="لأي حد عايز يزور كندا سياحة أو يزور أهله أو يحضر مناسبة، ويرجع بلده بعد الزيارة.",
        req=["جواز سفر ساري",
             "إثبات قدرة مالية على تكاليف الرحلة (كشف حساب بنكي)",
             "إثبات روابط ببلدك: شغل، أسرة، ممتلكات",
             "خطة سفر واضحة: هتروح فين وهتقعد قد إيه",
             "بصمات (Biometrics) في مركز معتمد بعد التقديم"],
        steps=["تعمل حساب على موقع IRCC وتملأ طلب فيزا الزيارة أونلاين",
               "تدفع الرسوم وترفع المستندات",
               "تعمل البصمات في المركز المعتمد في بلدك",
               "تستنى القرار، ولو اتوافق عليك تبعت الجواز للفيزا",
               "تسافر — وضابط الحدود هو اللي بيحدد مدة الإقامة عند الوصول"],
        fees="رسم فيزا الزيارة 100 دولار كندي + 85 دولار كندي للبصمات.",
        time="بيختلف حسب بلد التقديم وضغط الطلبات — من أسابيع لشهور، فقدم بدري.",
        source_name="IRCC (canada.ca)",
        source_url="https://www.canada.ca/en/immigration-refugees-citizenship.html",
        videos=[]),
      "study-visa": dict(
        intro="تصريح الدراسة (Study Permit) هو الطريق للدراسة في جامعة أو كلية كندية معتمدة (DLI). كندا حطت سقف سنوي لعدد تصاريح الدراسة من 2024، فالقبول لوحده مش كفاية — لازم خطاب تأكيد مقاطعة (PAL) في أغلب الحالات، وإثبات قدرة مالية محدّث.",
        who="للطلبة اللي اتقبلوا في مؤسسة تعليمية كندية معتمدة وعايزين يدرسوا بدوام كامل.",
        req=["قبول رسمي من مؤسسة معتمدة (DLI) وخطاب تأكيد المقاطعة PAL لو مطلوب",
             "إثبات قدرة مالية: من 1 سبتمبر 2026 لازم تثبت 23,448 دولار كندي لمصاريف المعيشة لأول سنة (خارج كيبيك)، غير المصاريف الدراسية",
             "دفع رسوم التصريح والبصمات",
             "إقناع الضابط إن هدفك الدراسة وإنك هتلتزم بشروط التصريح",
             "كشف طبي لو مطلوب حسب بلد إقامتك"],
        steps=["تقدّم للجامعات والكليات وتستلم القبول",
               "تجهز إثبات القدرة المالية والمستندات",
               "تقدّم طلب تصريح الدراسة أونلاين على موقع IRCC",
               "تعمل البصمات وتستنى القرار",
               "تسافر وتستلم التصريح عند الوصول لكندا"],
        fees="رسم تصريح الدراسة 150 دولار كندي + 85 دولار كندي للبصمات، غير المصاريف الدراسية والمعيشة.",
        time="بيختلف حسب بلد التقديم والموسم — قدم قبل بداية الدراسة بشهور.",
        source_name="IRCC (canada.ca)",
        source_url="https://www.canada.ca/en/immigration-refugees-citizenship.html",
        videos=[("3nxR9ZwF96s", "آخر أخبار سقف تصاريح الدراسة في كندا")]),
      "investment-visa": dict(
        intro="كندا ما عندهاش برنامج فيدرالي مباشر لشراء الإقامة بالاستثمار زي زمان — البرنامج القديم اتقفل من سنين. الطرق الحالية: برنامج الشركات الناشئة (Start-up Visa) لو عندك فكرة مشروع مبتكرة ودعم من جهة معتمدة، وبرامج رواد الأعمال في المقاطعات (PNP Entrepreneur) اللي بتطلب تستثمر وتدير مشروع فعلياً في المقاطعة.",
        who="لرواد الأعمال وأصحاب المشاريع اللي عايزين يبنوا بيزنس حقيقي في كندا ويستقروا فيها.",
        req=["لبرنامج الشركات الناشئة: فكرة مبتكرة وخطاب دعم من صندوق أو حاضنة معتمدة، ومستوى لغة مقبول، وإثبات قدرة مالية للاستقرار",
             "لبرامج المقاطعات: خبرة إدارة أو ملكية مشروع، وقيمة صافية واستثمار بيختلفوا من مقاطعة للتانية",
             "خطة عمل حقيقية وقابلة للتنفيذ في كندا",
             "الالتزام بإدارة المشروع بنفسك من داخل كندا في أغلب برامج المقاطعات"],
        steps=["تحدد الطريق المناسب: شركات ناشئة ولا برنامج مقاطعة",
               "تجهز خطة العمل والمستندات المالية وخبرتك",
               "تقدّم للمقاطعة أو تحصل على خطاب الدعم",
               "بعد الترشيح أو الدعم، تقدّم ملف الإقامة الدائمة لـ IRCC",
               "تبصم وتعمل الكشف الطبي وتستلم الإقامة"],
        fees="الرسوم والمبالغ المطلوبة بتختلف جداً من برنامج للتاني — راجع الموقع الرسمي والمقاطعة اللي هتقدّم عليها لآخر تحديث.",
        time="من سنة لعدة سنين حسب البرنامج والمقاطعة.",
        source_name="IRCC (canada.ca)",
        source_url="https://www.canada.ca/en/immigration-refugees-citizenship.html",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="australia", name="أستراليا", flag="🇦🇺",
    grad="linear-gradient(135deg,#0b1f3a 0%,#0a4d4d 60%,#0e7c7b 130%)",
    tagline="هجرة مهارات بالنقاط وحياة على الشواطئ",
    overview="أستراليا بتعتمد على نظام نقاط للمهارات المطلوبة، وعندها فيز شغل برعاية صاحب شغل، وفيزا دراسة، وفيزا زيارة، وفيزا شغل وعطلة للشباب من دول معينة. كل التقديم أونلاين عن طريق حساب ImmiAccount على موقع وزارة الشؤون الداخلية.",
    places=["دار أوبرا سيدني", "الحاجز المرجاني العظيم", "طريق المحيط العظيم", "أولورو", "شاطئ بوندي", "ملبورن"],
    cost="المعيشة غالية نسبياً خصوصاً في سيدني وملبورن، بس المرتبات عالية والحد الأدنى للأجور من الأعلى في العالم.",
    source_name="وزارة الشؤون الداخلية الأسترالية (Home Affairs)",
    source_url="https://immi.homeaffairs.gov.au",
    videos=[("D-dzE7ru-B4", "أستراليا فتحت قرعة جديدة لفيزا الشغل والعطلة"),
            ("Xpbkpb1Tjc8", "تغييرات فيزا الجسر في أستراليا")],
    news=[("إصلاح في فيزا الجسر (Bridging Visa) بدأ من 5 ديسمبر 2026.", "/australia/work-visa/"),
          ("قرعة فيزا الشغل والعطلة (462) فتحت لإندونيسيا والفلبين لأول مرة.", "/australia/work-visa/")],
    visas={
      "work-visa": dict(
        intro="الشغل في أستراليا له 3 طرق رئيسية: فيزا المهارات المطلوبة Skills in Demand (482) برعاية صاحب شغل، وفيز المهارات بالنقاط (189 مستقلة، 190 بترشيح ولاية، 491 إقليمية)، وفيزا الشغل والعطلة (417/462) للشباب من دول محددة — ودي بتتفتح بالقرعة لبعض الدول زي إندونيسيا والفلبين.",
        who="لأصحاب المهن المطلوبة في أستراليا (صحة، هندسة، IT، حرف)، وللشباب المؤهلين لفيزا الشغل والعطلة.",
        req=["مهنتك تكون على قائمة المهن المطلوبة وتعمل تقييم مهارات (Skills Assessment)",
             "اختبار لغة إنجليزية بمستوى مطلوب حسب الفيزا",
             "لفيز النقاط: تجمع نقاط على السن والخبرة والتعليم واللغة وتستنى دعوة",
             "لفيزا 482: عرض شغل من صاحب شغل معتمد ورعاية رسمية",
             "كشف طبي وشهادات حسن سير وسلوك"],
        steps=["تتأكد إن مهنتك مطلوبة وتعمل تقييم المهارات",
               "تعمل اختبار اللغة وتجهز مستنداتك",
               "لفيز النقاط: تسجل اهتمامك (EOI) وتستنى الدعوة — وللرعاية: صاحب الشغل يقدّم الترشيح",
               "تقدّم طلب الفيزا أونلاين على ImmiAccount وتدفع الرسوم",
               "تعمل الكشف الطبي والبصمات لو اتطلبت وتستنى القرار"],
        fees="الرسوم بتتحدث كل سنة في يوليو وبتختلف حسب نوع الفيزا — راجع الموقع الرسمي لآخر تحديث للرسوم قبل التقديم.",
        time="بيختلف جداً: فيز الرعاية أسرع غالباً، وفيز النقاط مرتبطة بالدعوات والسقوف السنوية.",
        source_name="وزارة الشؤون الداخلية الأسترالية (Home Affairs)",
        source_url="https://immi.homeaffairs.gov.au",
        videos=[("D-dzE7ru-B4", "أستراليا فتحت قرعة جديدة لفيزا الشغل والعطلة"),
                ("Xpbkpb1Tjc8", "تغييرات فيزا الجسر في أستراليا")]),
      "tourist-visa": dict(
        intro="فيزا الزيارة الأسترالية (Visitor Visa — subclass 600) للسياحة وزيارة الأهل، وغالباً بتسمح بإقامة 3 أو 6 أو 12 شهر حسب الحالة. التقديم أونلاين بالكامل، ولازم تقنعهم إنك زائر حقيقي وراجع بلدك، وإن معاك فلوس تكفي رحلتك.",
        who="لأي حد عايز يزور أستراليا سياحة أو يزور أهله لفترة قصيرة.",
        req=["جواز سفر ساري",
             "إثبات قدرة مالية على تكاليف الرحلة والإقامة",
             "إثبات روابط ببلدك: شغل، أسرة، التزامات",
             "خطة سفر وأماكن إقامة مقترحة",
             "تأمين صحي للسفر يُنصح بيه بشدة لأن العلاج غالي"],
        steps=["تعمل حساب ImmiAccount على موقع وزارة الشؤون الداخلية",
               "تملأ طلب فيزا الزيارة 600 أونلاين وترفع المستندات",
               "تدفع رسوم التقديم",
               "تعمل بصمات أو كشف طبي لو اتطلب منك",
               "تستنى القرار بالإيميل وتسافر"],
        fees="رسم التقديم من خارج أستراليا حوالي 200 دولار أسترالي (حسب تحديث يوليو 2025) — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="غالباً من أسبوعين لشهرين حسب الحالة واكتمال المستندات.",
        source_name="وزارة الشؤون الداخلية الأسترالية (Home Affairs)",
        source_url="https://immi.homeaffairs.gov.au",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الدراسة الأسترالية (Student Visa — subclass 500) للدراسة بدوام كامل في مؤسسة مسجلة (CRICOS). لازم قبول وتأكيد تسجيل (CoE)، وتأمين صحي للطلبة (OSHC)، وإثبات قدرة مالية، وبيان يوضح إنك طالب حقيقي (Genuine Student).",
        who="للطلبة اللي اتقبلوا في جامعة أو معهد أسترالي مسجل وعايزين يدرسوا بدوام كامل.",
        req=["قبول وتأكيد تسجيل CoE من مؤسسة مسجلة CRICOS",
             "تأمين صحي للطلبة الدوليين OSHC طول فترة الدراسة",
             "إثبات قدرة مالية على المصاريف والمعيشة والسفر",
             "مستوى لغة إنجليزية مطلوب حسب الكورس",
             "بيان الطالب الحقيقي Genuine Student يشرح هدفك من الدراسة"],
        steps=["تقدّم للمؤسسات التعليمية وتستلم القبول والـ CoE",
               "تشتري التأمين الصحي OSHC وتجهز إثبات القدرة المالية",
               "تقدّم طلب فيزا 500 أونلاين على ImmiAccount",
               "تعمل الكشف الطبي والبصمات لو اتطلبت",
               "تستنى القرار وتسافر قبل بداية الكورس"],
        fees="رسم التقديم 2,500 دولار أسترالي للمتقدم الرئيسي (من يوليو 2026) — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="بيختلف حسب القطاع التعليمي واكتمال الملف — قدم بدري قبل بداية الكورس بشهور.",
        source_name="وزارة الشؤون الداخلية الأسترالية (Home Affairs)",
        source_url="https://immi.homeaffairs.gov.au",
        videos=[]),
      "investment-visa": dict(
        intro="أستراليا قفلت برنامج الاستثمار القديم (Business Innovation and Investment — 188) قدام المتقدمين الجداد من يوليو 2024. البديل الحالي هو فيزا الابتكار الوطني (National Innovation Visa — 858) لأصحاب الإنجازات الاستثنائية في مجالات زي التكنولوجيا والبحث العلمي وريادة الأعمال، ودي مش فيزا شراء إقامة بالفلوس لكن تقييم لإنجازك وتأثيرك.",
        who="لأصحاب الإنجازات الاستثنائية ورواد الأعمال والباحثين اللي يقدموا قيمة حقيقية لأستراليا.",
        req=["سجل إنجازات استثنائية معترف بيه دولياً في مجالك",
             "ترشيح من جهة أو شخص أسترالي مؤهل في نفس المجال (Nominator)",
             "تقديم تعبير عن الاهتمام EOI الأول وانتظار الدعوة",
             "إثبات إنك هتكون إضافة حقيقية لأستراليا اقتصادياً أو علمياً أو ثقافياً"],
        steps=["تجهز ملف إنجازاتك والأدلة عليها",
               "تلاقي مرشّح أسترالي مؤهل في مجالك",
               "تقدّم تعبير الاهتمام EOI وتنتظر الدعوة",
               "لو جاتلك دعوة، تقدّم طلب الفيزا 858 أونلاين",
               "تعمل الكشف الطبي والفحوصات وتستنى القرار"],
        fees="الرسوم بتتحدث سنوياً — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="مرتبط بالدعوات وتقييم الملف، وبياخد شهور غالباً.",
        source_name="وزارة الشؤون الداخلية الأسترالية (Home Affairs)",
        source_url="https://immi.homeaffairs.gov.au",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="new-zealand", name="نيوزيلندا", flag="🇳🇿",
    grad="linear-gradient(135deg,#0b1f3a 0%,#123a6d 55%,#0e7c7b 130%)",
    tagline="طبيعة خلابة وهجرة مهارات واضحة",
    overview="نيوزيلندا بلد صغير بطبيعة من أجمل ما يكون، ونظام هجرتها معتمد على الشغل عند صاحب شغل معتمد، وقائمة المهن الخضراء (Green List)، وفئة المهاجرين المهرة بالنقاط. التقديم أونلاين على موقع إدارة الهجرة النيوزيلندية.",
    places=["ميلفورد ساوند", "كوينزتاون", "برج سكاي في أوكلاند", "هوبيتون", "بحيرة تيكابو", "روتوروا"],
    cost="المعيشة غالية نسبياً خصوصاً الإيجار في أوكلاند، بس جودة الحياة عالية والطبيعة حوالينك في كل حتة.",
    source_name="إدارة الهجرة النيوزيلندية (Immigration New Zealand)",
    source_url="https://www.immigration.govt.nz",
    videos=[("QFOfwc6tGeo", "نيوزيلندا وافقت تلقائياً على 39% من اعتمادات أصحاب العمل")],
    news=[("إدارة الهجرة النيوزيلندية وافقت تلقائياً على 39% من اعتمادات أصحاب العمل في 2026 (6,766 شركة).", "/new-zealand/work-visa/")],
    visas={
      "work-visa": dict(
        intro="أشهر فيزا شغل في نيوزيلندا هي فيزا صاحب العمل المعتمد (Accredited Employer Work Visa — AEWV): تشتغل عند صاحب شغل معتمد من إدارة الهجرة. وفيه طرق للإقامة: القائمة الخضراء (Green List) للمهن المطلوبة بشدة، وفئة المهاجرين المهرة (Skilled Migrant Category) بنظام النقاط.",
        who="لأصحاب المهن المطلوبة اللي عندهم عرض شغل من صاحب شغل نيوزيلندي معتمد، أو مهنة على القائمة الخضراء.",
        req=["عرض شغل من صاحب شغل معتمد (لفيزا AEWV) وبراتب مستوفي الحد المطلوب",
             "خبرة ومؤهلات مناسبة للوظيفة",
             "مستوى لغة إنجليزية مطلوب حسب الفيزا والمهنة",
             "للقائمة الخضراء: مهنة مطلوبة + تسجيل مهني أو راتب بالحد المطلوب حسب الفئة",
             "كشف طبي وشهادة حسن سير وسلوك"],
        steps=["تلاقي وظيفة عند صاحب شغل معتمد وتتأكد من اعتماده",
               "صاحب الشغل يخلص إجراءات فحص الوظيفة (Job Check)",
               "تقدّم طلب الفيزا أونلاين على موقع إدارة الهجرة",
               "تعمل الكشف الطبي وترفع المستندات",
               "تستنى القرار وتسافر تشتغل"],
        fees="الرسوم بتختلف حسب نوع الفيزا وبتتحدث دورياً — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="فيزا AEWV غالباً بتخلص في أسابيع لو الملف كامل، وطلبات الإقامة بتاخد وقت أطول.",
        source_name="إدارة الهجرة النيوزيلندية (Immigration New Zealand)",
        source_url="https://www.immigration.govt.nz",
        videos=[("QFOfwc6tGeo", "نيوزيلندا وافقت تلقائياً على 39% من اعتمادات أصحاب العمل")]),
      "tourist-visa": dict(
        intro="فيزا الزيارة النيوزيلندية (Visitor Visa) للسياحة وزيارة الأهل، وبتسمح بإقامة لحد 6 أو 9 شهور حسب نوعها. دول كتير معفاة من الفيزا وبتحتاج بس تصريح سفر إلكتروني NZeTA، لكن أغلب الدول العربية محتاجة فيزا زيارة كاملة بتقديم أونلاين.",
        who="لأي حد عايز يزور نيوزيلندا سياحة أو يزور أهله لفترة قصيرة.",
        req=["جواز سفر ساري",
             "إثبات قدرة مالية: حوالي 1,000 دولار نيوزيلندي لكل شهر إقامة (أو 400 لو الإقامة مدفوعة مقدماً)",
             "تذكرة عودة أو فلوس تكفي لشرائها",
             "إثبات روابط ببلدك ونية حقيقية للزيارة والرجوع",
             "تأمين سفر يُنصح بيه"],
        steps=["تقدّم طلب فيزا الزيارة أونلاين على موقع إدارة الهجرة",
               "ترفع المستندات وتدفع الرسوم وضريبة الزوار IVL لو مطلوبة",
               "تعمل أشعة صدر أو كشف طبي لو اتطلب حسب مدة الإقامة وبلدك",
               "تستنى القرار بالإيميل",
               "تسافر وتستمتع بطبيعة نيوزيلندا"],
        fees="رسم فيزا الزيارة بيبدأ من حوالي 441 دولار نيوزيلندي — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="غالباً من أسبوعين لشهر لو الملف كامل.",
        source_name="إدارة الهجرة النيوزيلندية (Immigration New Zealand)",
        source_url="https://www.immigration.govt.nz",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الدراسة النيوزيلندية (Fee Paying Student Visa) للدراسة بدوام كامل في مؤسسة تعليمية معتمدة. لازم قبول، وإثبات قدرة مالية على المعيشة، وبعد التخرج ممكن تقدّم على فيزا شغل ما بعد الدراسة (Post Study Work Visa) حسب مؤهلك.",
        who="للطلبة اللي اتقبلوا في جامعة أو معهد نيوزيلندي معتمد وعايزين يدرسوا بدوام كامل.",
        req=["قبول رسمي من مؤسسة تعليمية معتمدة",
             "إثبات قدرة مالية: 20,000 دولار نيوزيلندي في السنة لمصاريف المعيشة (للدراسة الجامعية)، غير المصاريف الدراسية",
             "دفع المصاريف الدراسية أو إثبات القدرة على دفعها",
             "تأمين طبي طول فترة الدراسة",
             "نية حقيقية للدراسة والالتزام بشروط الفيزا"],
        steps=["تقدّم للمؤسسات التعليمية وتستلم القبول",
               "تجهز إثبات القدرة المالية والتأمين",
               "تقدّم طلب فيزا الدراسة أونلاين",
               "تعمل الكشف الطبي لو اتطلب",
               "تستنى القرار وتسافر قبل بداية الدراسة"],
        fees="رسم التقديم بيبدأ من حوالي 850 دولار نيوزيلندي — راجع الموقع الرسمي لآخر تحديث للرسوم.",
        time="قدم قبل بداية الدراسة بشهور، خصوصاً في مواسم الذروة.",
        source_name="إدارة الهجرة النيوزيلندية (Immigration New Zealand)",
        source_url="https://www.immigration.govt.nz",
        videos=[]),
      "investment-visa": dict(
        intro="فيزا المستثمر النشط (Active Investor Plus) هي طريق الإقامة بالاستثمار في نيوزيلندا، واتبسّطت من أبريل 2025 لفئتين: فئة النمو (Growth) باستثمار 5 مليون دولار نيوزيلندي على الأقل في استثمارات نشطة زي الصناديق المدارة أو شركات نيوزيلندية لمدة 3 سنين، وفئة التوازن (Balanced) باستثمار 10 مليون دولار نيوزيلندي لمدة 5 سنين في استثمارات أقل مخاطرة زي السندات والأسهم المدرجة.",
        who="للمستثمرين أصحاب رؤوس الأموال الكبيرة اللي عايزين إقامة في نيوزيلندا مقابل استثمار حقيقي في اقتصادها.",
        req=["استثمار 5 مليون دولار نيوزيلندي (فئة النمو) أو 10 مليون (فئة التوازن)",
             "إثبات مصدر الأموال بشكل قانوني وموثق",
             "الالتزام بمدة الاستثمار وفترات التواجد المطلوبة في نيوزيلندا",
             "فحوصات الصحة وحسن السير والسلوك",
             "مفيش اختبار لغة إنجليزية مطلوب في البرنامج ده"],
        steps=["تحدد الفئة المناسبة وتجهز ملف مصدر الأموال مع مستشار مرخص",
               "تقدّم طلب الفيزا أونلاين لإدارة الهجرة",
               "بعد الموافقة المبدئية، تنفذ الاستثمار خلال المهلة المحددة",
               "تثبت تنفيذ الاستثمار بالمستندات",
               "تستلم الإقامة وتلتزم بشروطها لحد الإقامة الدائمة"],
        fees="مبلغ الاستثمار 5 أو 10 مليون دولار نيوزيلندي حسب الفئة، غير رسوم التقديم الحكومية — راجع الموقع الرسمي لآخر تحديث.",
        time="الموافقة على الطلب بعد تقديم مستندات الاستثمار بتاخد حوالي 36 يوم عمل في المتوسط حسب إدارة الهجرة.",
        source_name="إدارة الهجرة النيوزيلندية (Immigration New Zealand)",
        source_url="https://www.immigration.govt.nz",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="germany", name="ألمانيا", flag="🇩🇪",
    grad="linear-gradient(135deg,#0b1f3a 0%,#3a3a3a 55%,#b8860b 130%)",
    tagline="أقوى اقتصاد في أوروبا وفرص للمهارات",
    overview="ألمانيا عندها نقص كبير في العمالة الماهرة، ففتحت طرق واضحة: البطاقة الزرقاء الأوروبية (EU Blue Card) لأصحاب الشهادات والمرتبات العالية، وبطاقة الفرص (Chancenkarte) للبحث عن شغل بنظام النقاط، وفيزا دراسة شبه مجانية في الجامعات الحكومية، وفيزا شنجن للسياحة.",
    places=["بوابة براندنبورغ في برلين", "قلعة نويشفانشتاين", "كاتدرائية كولونيا", "الغابة السوداء", "ميونيخ", "هامبورغ"],
    cost="المعيشة متوسطة أوروبياً: برلين وميونيخ أغلى، ومدن أصغر أرخص بكتير. الجامعات الحكومية شبه مجانية.",
    source_name="Make it in Germany — البوابة الرسمية للحكومة الألمانية",
    source_url="https://www.make-it-in-germany.com",
    videos=[],
    news=[("ألمانيا حدّثت حدود مرتبات البطاقة الزرقاء لسنة 2026: 50,700 يورو عموماً و45,934 يورو للمهن المطلوبة والخريجين الجداد.", "/germany/work-visa/")],
    visas={
      "work-visa": dict(
        intro="أشهر طريق شغل في ألمانيا هو البطاقة الزرقاء الأوروبية (EU Blue Card): لو معاك شهادة جامعية معترف بيها وعرض شغل بمرتب سنوي لا يقل عن 50,700 يورو (أرقام 2026)، أو 45,934 يورو للمهن المطلوبة زي IT والهندسة والصحة وللخريجين الجداد. وفيه بطاقة الفرص (Chancenkarte) اللي بتسمحلك تيجي تدور على شغل لمدة سنة بنظام نقاط، وفيزا العمالة الماهرة لأصحاب التدريب المهني المعترف بيه.",
        who="للمهندسين والمبرمجين والأطباء وأصحاب المهارات اللي عندهم عرض شغل في ألمانيا، أو عايزين يدوروا على شغل هناك ببطاقة الفرص.",
        req=["شهادة جامعية معترف بيها في ألمانيا أو معادلة ليها (للبطاقة الزرقاء)",
             "عرض شغل بعقد ومرتب مستوفي الحد المطلوب لسنة التقديم",
             "لبطاقة الفرص: مؤهل مهني أو جامعي معترف بيه + نقاط كافية (لغة، خبرة، سن) + إثبات قدرة مالية لفترة البحث عن شغل",
             "تأمين صحي ساري في ألمانيا",
             "جواز سفر ساري ومقابلة في السفارة أو القنصلية الألمانية"],
        steps=["تلاقي عرض شغل أو تجهز ملف بطاقة الفرص",
               "تتأكد من الاعتراف بشهادتك (قاعدة بيانات Anabin أو جهة الاعتراف)",
               "تحجز معاد في السفارة الألمانية وتجهز المستندات مترجمة",
               "تقدّم الطلب وتدفع رسوم الفيزا الوطنية",
               "تسافر وتسجل عنوانك وتستلم تصريح الإقامة"],
        fees="رسوم الفيزا الوطنية طويلة الأجل حوالي 75 يورو غالباً — راجع السفارة الألمانية في بلدك لآخر تحديث للرسوم.",
        time="بيختلف حسب السفارة واكتمال الملف — من أسابيع لشهور، فابدأ بدري.",
        source_name="Make it in Germany (make-it-in-germany.com)",
        source_url="https://www.make-it-in-germany.com",
        videos=[]),
      "tourist-visa": dict(
        intro="ألمانيا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل (Type C): بتسمحلك تقعد لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن الـ29. بتقدّم في سفارة الدولة اللي هي وجهتك الأساسية أو هتقعد فيها أطول فترة.",
        who="لأي حد عايز يزور ألمانيا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        req=["جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة",
             "تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو ساري في كل دول شنجن",
             "حجوزات طيران وفنادق أو دعوة إقامة",
             "إثبات قدرة مالية على تكاليف الرحلة (كشف حساب بنكي)",
             "إثبات روابط ببلدك: شغل، أسرة، التزامات — عشان تثبت إنك راجع"],
        steps=["تحدد وجهتك الأساسية وتحجز معاد في سفارتها أو مركز التأشيرات المعتمد",
               "تملأ استمارة طلب فيزا شنجن وتجهز المستندات",
               "تحضر المعاد وتدفع الرسوم وتعمل البصمات",
               "تستنى القرار — غالباً خلال 15 يوم وممكن يوصل 45 يوم",
               "تستلم جوازك بالفيزا وتسافر"],
        fees="رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لـ12 سنة، غير رسوم مركز التأشيرات لو قدمت عن طريقه.",
        time="قدّم قبل السفر بوقت كافي: أقصى حاجة 6 شهور قبل الرحلة، ويفضل قبلها بشهر على الأقل.",
        source_name="المفوضية الأوروبية والسفارة الألمانية",
        source_url="https://www.make-it-in-germany.com",
        videos=[]),
      "study-visa": dict(
        intro="الدراسة في ألمانيا من أرخص وأقوى الخيارات في العالم: الجامعات الحكومية شبه مجانية (رسوم فصلية بسيطة بس)، وفيه آلاف البرامج بالإنجليزي خصوصاً في الماجستير. هتحتاج قبول جامعي وحساب مجمّد (Blocked Account) يثبت قدرتك على المعيشة.",
        who="للطلبة اللي اتقبلوا في جامعة ألمانية وعايزين يدرسوا بكالوريوس أو ماجستير أو دكتوراه.",
        req=["قبول رسمي من جامعة ألمانية",
             "حساب مجمّد فيه 11,904 يورو لسنة (992 يورو في الشهر) أو منحة أو كفيل رسمي",
             "تأمين صحي ساري في ألمانيا",
             "شهاداتك مترجمة ومعترف بيها، ومستوى لغة حسب لغة الدراسة",
             "جواز سفر ساري ومقابلة في السفارة"],
        steps=["تقدّم للجامعات (غالباً عن طريق Uni-Assist) وتستلم القبول",
               "تفتح الحساب المجمّد وتحوّل المبلغ المطلوب",
               "تحجز معاد في السفارة الألمانية وتجهز المستندات",
               "تقدّم طلب فيزا الدراسة الوطنية وتدفع الرسوم",
               "تسافر وتسجل في الجامعة والمدينة وتستلم تصريح الإقامة"],
        fees="رسوم الفيزا الوطنية حوالي 75 يورو غالباً، والجامعات الحكومية رسومها الفصلية بسيطة — راجع السفارة والجامعة لآخر تحديث.",
        time="ابدأ التقديم للجامعات قبلها بسنة تقريباً، وحجز معاد السفارة ممكن ياخد وقت فاحجز بدري.",
        source_name="Make it in Germany والهيئة الألمانية للتبادل العلمي DAAD",
        source_url="https://www.make-it-in-germany.com",
        videos=[]),
      "investment-visa": dict(
        intro="ألمانيا ما عندهاش فيزا ذهبية لشراء الإقامة بالاستثمار السلبي. الطريق المتاح هو تصريح إقامة العمل الحر وريادة الأعمال (وفق المادة 21 من قانون الإقامة): تأسس مشروع حقيقي في ألمانيا له مصلحة اقتصادية وفايدة للمنطقة، وتمويله مضمون، وتديره بنفسك. مفيش حد أدنى ثابت للاستثمار في القانون، لكن المشروع لازم يكون جدي وقابل للتنفيذ.",
        who="لرواد الأعمال وأصحاب المشاريع اللي عايزين يأسسوا ويديروا بيزنس حقيقي في ألمانيا.",
        req=["خطة عمل مفصلة وواقعية للمشروع في ألمانيا",
             "إثبات تمويل كافي لتنفيذ المشروع (رأس مال أو قرض معتمد)",
             "خبرة مناسبة في مجال المشروع",
             "مصلحة اقتصادية أو حاجة إقليمية للمشروع وتأثير إيجابي متوقع على الاقتصاد",
             "تأمين صحي وإثبات قدرة على المعيشة"],
        steps=["تجهز خطة العمل ودراسة التمويل مع مستشار",
               "تقدّم طلب فيزا وطنية لغرض العمل الحر في السفارة الألمانية",
               "الملف بيتحول لغرفة التجارة والصناعة والسلطات المحلية للتقييم",
               "لو اتوافق عليك تسافر وتأسس الشركة رسمياً",
               "تستلم تصريح الإقامة وتجدد حسب نجاح المشروع"],
        fees="رسوم الفيزا والإقامة بسيطة نسبياً، والتكلفة الحقيقية هي رأس مال المشروع نفسه — راجع السفارة لآخر تحديث للرسوم.",
        time="تقييم المشروع بياخد وقت — من شهور لسنة غالباً حسب المدينة واكتمال الملف.",
        source_name="Make it in Germany (make-it-in-germany.com)",
        source_url="https://www.make-it-in-germany.com",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="sweden", name="السويد", flag="🇸🇪",
    grad="linear-gradient(135deg,#0b1f3a 0%,#14477d 55%,#b8860b 130%)",
    tagline="جودة حياة عالية وفرص في التكنولوجيا والصحة",
    overview="السويد من أعلى دول العالم في جودة الحياة، وعندها طلب على مهارات في التكنولوجيا والصحة والهندسة. تصريح الشغل مرتبط بعرض شغل وحد أدنى للمرتب، وفيه تصريح دراسة، وفيزا شنجن للسياحة، وتصريح عمل حر لأصحاب المشاريع.",
    places=["المدينة القديمة في ستوكهولم", "جوتنبرج", "الشفق القطبي في الشمال", "مالمو", "أوبسالا", "جزر الأرخبيل"],
    cost="المعيشة غالية خصوصاً السكن في ستوكهولم، بس المرتبات والخدمات العامة على مستوى عالي.",
    source_name="وكالة الهجرة السويدية (Migrationsverket)",
    source_url="https://www.migrationsverket.se",
    videos=[],
    news=[("السويد رفعت حد مرتب تصريح الشغل من يونيو 2026 لـ 90% من متوسط المرتبات (34,470 كرونة شهرياً).", "/sweden/work-visa/")],
    visas={
      "work-visa": dict(
        intro="تصريح الشغل السويدي مرتبط بعرض شغل من صاحب شغل في السويد، وصاحب الشغل هو اللي بيبدأ الإجراءات. من 1 يونيو 2026 المرتب لازم يكون على الأقل 90% من متوسط المرتبات في السويد — يعني 34,470 كرونة شهرياً حسب آخر تحديث — وكمان يكون متوافق مع الاتفاقيات الجماعية أو الممارسة المعتادة في المهنة. فيه فئات مستثناة بحد أقل (75%).",
        who="لأصحاب المهارات اللي عندهم عرض شغل حقيقي في السويد بمرتب مستوفي الحد المطلوب.",
        req=["عرض شغل رسمي من صاحب شغل سويدي",
             "مرتب شهري لا يقل عن 34,470 كرونة (90% من متوسط المرتبات، تحديث 2026) ومتوافق مع الاتفاقيات الجماعية",
             "شروط شغل وتأمينات على مستوى الاتفاقيات السويدية",
             "جواز سفر ساري",
             "صاحب الشغل يكون أعلن عن الوظيفة حسب القواعد المطلوبة"],
        steps=["تلاقي عرض شغل في السويد وتتفق على العقد",
               "صاحب الشغل يبدأ طلب تصريح الشغل أونلاين عند وكالة الهجرة",
               "تكمل بياناتك وتدفع رسوم الطلب وترفع مستنداتك",
               "تستنى القرار وتعمل بصمات وصورة لتصريح الإقامة",
               "تسافر وتسجل نفسك وتبدأ الشغل"],
        fees="رسوم طلب تصريح الشغل بيدفعها المتقدم وبتتحدث دورياً — راجع موقع وكالة الهجرة السويدية لآخر تحديث للرسوم.",
        time="بيختلف حسب اكتمال الطلب وضغط القضايا — الطلبات الكاملة بتتعالج أسرع بكتير.",
        source_name="وكالة الهجرة السويدية (Migrationsverket)",
        source_url="https://www.migrationsverket.se",
        videos=[]),
      "tourist-visa": dict(
        intro="السويد عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتقدر تتنقل بيها بين دول شنجن. لو السويد هي وجهتك الأساسية، بتقدّم في السفارة السويدية أو مركز التأشيرات المعتمد في بلدك.",
        who="لأي حد عايز يزور السويد سياحة أو يزور أهله لفترة قصيرة.",
        req=["جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة",
             "تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو",
             "حجوزات طيران وفنادق أو دعوة من مضيف في السويد",
             "إثبات قدرة مالية على تكاليف الرحلة",
             "إثبات روابط ببلدك ونية الرجوع بعد الزيارة"],
        steps=["تحجز معاد في السفارة السويدية أو مركز التأشيرات المعتمد",
               "تملأ استمارة فيزا شنجن وتجهز المستندات",
               "تحضر المعاد وتدفع الرسوم وتعمل البصمات",
               "تستنى القرار — غالباً خلال 15 يوم وممكن يوصل 45 يوم",
               "تستلم جوازك بالفيزا وتسافر"],
        fees="رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لـ12 سنة، غير رسوم مركز التأشيرات.",
        time="قدّم قبل السفر بشهر على الأقل، وأقصى حاجة 6 شهور قبل الرحلة.",
        source_name="وكالة الهجرة السويدية والمفوضية الأوروبية",
        source_url="https://www.migrationsverket.se",
        videos=[]),
      "study-visa": dict(
        intro="تصريح إقامة الدراسة في السويد للدراسة بدوام كامل في جامعة سويدية. الجامعات السويدية قوية خصوصاً في التكنولوجيا والهندسة، والبرامج بالإنجليزي كتير في الماجستير. لازم قبول ودفع أول قسط من المصاريف وإثبات قدرة مالية للمعيشة.",
        who="للطلبة اللي اتقبلوا في برنامج جامعي بدوام كامل في السويد.",
        req=["قبول رسمي في برنامج بدوام كامل ودفع القسط الأول من المصاريف الدراسية",
             "إثبات قدرة مالية للمعيشة: حوالي 10,656 كرونة في الشهر لطلبات 2026",
             "تأمين صحي شامل لو فترة الدراسة أقل من سنة",
             "جواز سفر ساري",
             "نية حقيقية للدراسة والالتزام بشروط التصريح"],
        steps=["تقدّم للجامعات عن طريق موقع universityadmissions.se",
               "تستلم القبول وتدفع القسط الأول",
               "تقدّم طلب تصريح إقامة الدراسة أونلاين عند وكالة الهجرة",
               "تعمل بصمات وصورة لتصريح الإقامة",
               "تسافر وتسجل في الجامعة والمدينة"],
        fees="رسوم طلب تصريح الدراسة والمصاريف الدراسية بتختلف حسب الجامعة والبرنامج — راجع الموقع الرسمي لآخر تحديث.",
        time="ابدأ التقديم للجامعات قبلها بسنة تقريباً، وقدم على التصريح أول ما يوصلك القبول.",
        source_name="وكالة الهجرة السويدية (Migrationsverket)",
        source_url="https://www.migrationsverket.se",
        videos=[]),
      "investment-visa": dict(
        intro="السويد ما عندهاش فيزا ذهبية للاستثمار السلبي. الطريق المتاح هو تصريح إقامة العمل الحر (Self-employed): تأسس وتدير مشروعك الخاص في السويد، ولازم تثبت إن عندك خبرة في المجال، وإن المشروع هيكون مربح ويقدر يعيّشك ويعيّش أسرتك، وإن التمويل مضمون.",
        who="لرواد الأعمال وأصحاب المشاريع اللي عايزين يأسسوا ويديروا بيزنس حقيقي في السويد بنفسهم.",
        req=["خبرة مثبتة في إدارة المشاريع وفي مجال مشروعك",
             "خطة عمل وميزانية واقعية تثبت ربحية المشروع",
             "تمويل كافي لتنفيذ المشروع وإعالة نفسك وأسرتك أول سنتين",
             "ملكية أو سيطرة فعلية على الشركة اللي هتديرها",
             "جواز سفر ساري وتأمينات مطلوبة"],
        steps=["تجهز خطة العمل والميزانيات والمستندات المالية",
               "تقدّم طلب تصريح العمل الحر أونلاين عند وكالة الهجرة",
               "الملف بيتقيّم اقتصادياً من جهات مختصة",
               "لو اتوافق عليك تسافر وتسجل شركتك رسمياً",
               "تجدد التصريح حسب أداء المشروع الفعلي"],
        fees="رسوم الطلب بتتحدث دورياً والتكلفة الأساسية هي رأس مال المشروع — راجع موقع وكالة الهجرة لآخر تحديث.",
        time="تقييم المشروع بياخد وقت طويل نسبياً — شهور غالباً.",
        source_name="وكالة الهجرة السويدية (Migrationsverket)",
        source_url="https://www.migrationsverket.se",
        videos=[]),
    }))

# ----------------------------------------------------------------- render ---
ALL_PATHS = []

def country_card(c):
    return (f'<a class="country-card" href="/{c["slug"]}/" style="background:{c["grad"]}">'
            f'<span class="country-flag">{c["flag"]}</span>'
            f'<span class="country-name">{c["name"]}</span>'
            f'<span class="country-tag">{c["tagline"]}</span>'
            f'<span class="country-more">اكتشف الطرق ←</span></a>')

def visa_cards(c):
    icons = {s: i for s, _, i in VISA_TYPES}
    names = {s: n for s, n, _ in VISA_TYPES}
    desc = {"work-visa": "المتطلبات والخطوات لفيزا الشغل",
            "tourist-visa": "إزاي تزور البلد سياحة خطوة بخطوة",
            "study-visa": "الدراسة والقبول وإثبات القدرة المالية",
            "investment-visa": "طرق الاستثمار وريادة الأعمال"}
    out = ""
    for slug, name, icon in VISA_TYPES:
        out += (f'<a class="visa-card" href="/{c["slug"]}/{slug}/">'
                f'<span class="visa-icon">{icon}</span>'
                f'<span class="visa-name">{name} {c["name"]}</span>'
                f'<span class="visa-desc">{desc[slug]}</span></a>')
    return f'<div class="visa-grid">{out}</div>'

def news_block(items, heading="📰 آخر الأخبار"):
    if not items:
        return ""
    cards = "".join(
        f'<a class="news-card" href="{u}"><p>{t}</p><span>اقرأ التفاصيل ←</span></a>'
        for t, u in items)
    return f'<section class="section"><h2>{heading}</h2><div class="news-grid">{cards}</div></section>'

def build_home():
    cards = "".join(country_card(c) for c in COUNTRIES)
    latest_videos = [("r-kj1Q-RNIQ", "مرتب 7000 دولار في تكساس بيكفي ولا لأ؟"),
                     ("TobYne_JgC8", "مرتب 7000 دولار في فلوريدا بيكفي ولا لأ؟"),
                     ("OmTaDecbjsc", "مرتب 7000 دولار في كاليفورنيا بيكفي ولا لأ؟"),
                     ("Er_nYEDyAbQ", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد"),
                     ("Xpbkpb1Tjc8", "تغييرات فيزا الجسر في أستراليا"),
                     ("3nxR9ZwF96s", "آخر أخبار سقف تصاريح الدراسة في كندا")]
    latest_news = [("تنبيه USCIS جديد PA-2026-22 من 29 ديسمبر 2026: حسابك الإلكتروني هو أسرع طريقة لمتابعة ملفك، وتغيير العنوان خطوة منفصلة.", "/usa/immigration/"),
                   ("أمريكا غيّرت عنوان التقديم على الهجرة بالبريد من 1 ديسمبر 2026.", "/usa/work-visa/"),
                   ("إصلاح في فيزا الجسر في أستراليا بدأ من 5 ديسمبر 2026.", "/australia/work-visa/"),
                   ("نيوزيلندا وافقت تلقائياً على 39% من اعتمادات أصحاب العمل في 2026.", "/new-zealand/work-visa/"),
                   ("السويد رفعت حد مرتب تصريح الشغل لـ 34,470 كرونة شهرياً من يونيو 2026.", "/sweden/work-visa/")]
    body = f'''
<section class="hero">
  <div class="container">
    <h1>🌍 {SITE}</h1>
    <p class="hero-sub">دليلك البسيط للسفر والهجرة والدراسة — أمريكا، كندا، أستراليا، نيوزيلندا، وأوروبا. كل دولة ليها قسمها: فيزا عمل، سياحة، دراسة، واستثمار، بالمتطلبات والخطوات وبالمصري.</p>
    <p class="hero-cta">
      <a class="btn btn-gold" href="#countries">اختار دولتك</a>
      <a class="btn btn-outline" href="{YT}" target="_blank" rel="noopener">{YT_SVG} شوف فيديوهاتنا</a>
      <a class="btn btn-flights" href="/flights/">✈️ احجز تذكرتك</a>
    </p>
  </div>
</section>
<section class="section container" id="countries">
  <h2>🗺️ قسم الهجرة — اختار الدولة</h2>
  <div class="countries-grid">{cards}</div>
</section>
<div class="container">
<section class="section"><h2>💼 فرص شغل و🎓 منح دراسية</h2>
<p>مش بس فيز: بنغطي فرص شغل حقيقية ومنح دراسية كاملة أو جزئية (50% على الأقل) في الـ20 دولة كلها، وفي كل المجالات: طب وتمريض وهندسة وزراعة وصناعة وتقنية وغيرها. كل فرصة متأكدين منها من المصدر الرسمي، بالمرتب أو التمويل وطريقة التقديم خطوة بخطوة.</p>
<p class="socials"><a href="/jobs/">💼 شوف فرص الشغل</a> <a href="/scholarships/">🎓 شوف المنح الدراسية</a></p></section>
{videos_block(latest_videos, "أحدث الفيديوهات")}
{news_block(latest_news)}
<section class="section follow-box">
  <h2>📲 تابعنا كل يوم</h2>
  <p>أخبار الهجرة والسفر أول بأول، وفيديوهات جديدة عن المعيشة والمرتبات في كل ولاية ودولة.</p>
  <p class="socials">
    <a href="{FB}" target="_blank" rel="noopener">{FB_SVG} صفحة الفيسبوك</a>
    <a href="{YT}" target="_blank" rel="noopener">{YT_SVG} قناة اليوتيوب</a>
  </p>
</section>
</div>'''
    ALL_PATHS.append(page("/", SITE,
        "ماظا حول العالم — دليلك العربي البسيط للسفر والهجرة والدراسة في أمريكا وكندا وأستراليا ونيوزيلندا وألمانيا والسويد: فيز عمل وسياحة ودراسة واستثمار بالمتطلبات والخطوات.",
        body, active="/"))

def build_country(c):
    places = "".join(f"<li>{p}</li>" for p in c["places"])
    body = f'''
<section class="country-hero" style="background:{c["grad"]}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>الهجرة والسفر إلى {c["name"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← {c["name"]}</nav>
  <section class="section"><h2>عن {c["name"]}</h2><p>{c["overview"]}</p></section>
  <section class="section"><h2>🧭 طرق السفر والهجرة إلى {c["name"]}</h2>{visa_cards(c)}</section>
  <section class="section two-col">
    <div><h2>📍 أشهر الأماكن</h2><ul class="check-list">{places}</ul></div>
    <div><h2>💰 المعيشة والمرتبات</h2><p>{c["cost"]}</p></div>
  </section>
  {videos_block(c["videos"], f"فيديوهات {c['name']}")}
  {news_block(c["news"], f"📰 آخر أخبار {c['name']}")}
  <p class="source-line">المصدر: <a href="{c["source_url"]}" target="_blank" rel="noopener">{c["source_name"]}</a></p>
</div>'''
    ALL_PATHS.append(page(f'/{c["slug"]}/', f'الهجرة والسفر إلى {c["name"]}',
        f'دليل {c["name"]} الكامل: فيزا عمل وسياحة ودراسة واستثمار — المتطلبات والخطوات والرسوم، وأشهر الأماكن وتكلفة المعيشة.',
        body, active=f'/{c["slug"]}/'))
    imm_body = f'''
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>🌍 هجرة {c["name"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{c["slug"]}/">{c["name"]}</a> ← هجرة {c["name"]}</nav>
  <nav class="country-tabs" aria-label="أقسام {c["name"]}">
    <a class="active" href="/{c["slug"]}/immigration/">🌍 هجرة {c["name"]}</a>
    <a href="/{c["slug"]}/jobs/">💼 عمل في {c["name"]}</a>
    <a href="/{c["slug"]}/scholarships/">🎓 دراسة في {c["name"]}</a>
    <a href="/{c["slug"]}/tourism/">🧳 سياحة في {c["name"]}</a>
  </nav>
  <section class="section"><h2>عن {c["name"]}</h2><p>{c["overview"]}</p></section>
  <section class="section"><h2>🌍 كل أنواع فيز {c["name"]}</h2>{visa_cards(c)}</section>
  {extra}
  <section class="section two-col">
    <div><h2>📍 أشهر الأماكن</h2><ul class="check-list">{places}</ul></div>
    <div><h2>💰 المعيشة والمرتبات</h2><p>{c["cost"]}</p></div>
  </section>
  {videos_block(c["videos"], f"شاهد الشرح بالفيديو — {c['name']}")}
  {news_block(c["news"], f"📰 آخر أخبار {c['name']}")}
  <p class="source-line">المصدر: <a href="{c["source_url"]}" target="_blank" rel="noopener">{c["source_name"]}</a></p>
</div>'''
    ALL_PATHS.append(page(f'/{c["slug"]}/immigration/', f'هجرة {c["name"]} — كل أنواع الفيز',
        f'كل أنواع فيز {c["name"]} مشروحة بالتفصيل: المتطلبات والورق والخطوات والرسوم والحالة الحالية.',
        imm_body, active=f'/{c["slug"]}/'))
    names = {s: n for s, n, _ in VISA_TYPES}
    for slug, name, icon in ([] if c["slug"] in ("scotland","wales","northern-ireland") else VISA_TYPES):
        v = c["visas"][slug]
        others = "".join(
            f'<a class="visa-card small" href="/{c["slug"]}/{s}/"><span class="visa-icon">{i}</span>'
            f'<span class="visa-name">{n} {c["name"]}</span></a>'
            for s, n, i in VISA_TYPES if s != slug)
        body = f'''
<section class="country-hero small-hero" style="background:{c["grad"]}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>{icon} {name} {c["name"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{c["slug"]}/">{c["name"]}</a> ← {name}</nav>
  <section class="section"><h2>إيه هي {name} {c["name"]}؟</h2><p>{v["intro"]}</p>
  <p><strong>مناسبة لمين؟</strong> {v["who"]}</p></section>
  <section class="section"><h2>✅ المتطلبات</h2>{ul(v["req"])}</section>
  <section class="section"><h2>🪜 الخطوات</h2>{ol(v["steps"])}</section>
  <section class="section fees-box">
    <h2>💵 الرسوم ومدة المعالجة</h2>
    <p><strong>الرسوم:</strong> {v["fees"]}</p>
    <p><strong>مدة المعالجة:</strong> {v["time"]}</p>
    <p class="note">الرسوم والقوانين بتتغير — راجع الموقع الرسمي لآخر تحديث قبل ما تقدّم.</p>
  </section>
  {videos_block(v["videos"])}
  <section class="section"><h2>طرق تانية في {c["name"]}</h2><div class="visa-grid">{others}</div></section>
  <p class="source-line">المصدر: <a href="{v["source_url"]}" target="_blank" rel="noopener">{v["source_name"]}</a></p>
</div>'''
        ALL_PATHS.append(page(f'/{c["slug"]}/{slug}/', f'{name} {c["name"]} — المتطلبات والخطوات',
            f'{name} {c["name"]}: إيه هي، مناسبة لمين، المتطلبات، الخطوات، الرسوم ومدة المعالجة — شرح بسيط بالمصري.',
            body, active=f'/{c["slug"]}/'))

def build_static_pages():
    body = f'''
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← سياسة الخصوصية</nav>
  <section class="section"><h1>سياسة الخصوصية</h1>
  <p>موقع {SITE} موقع معلوماتي عن السفر والهجرة والعمل والدراسة. إحنا مش بنطلب منك تسجيل حساب، ومش بنجمع بيانات شخصية عنك بشكل مباشر، ومش بنبيع أي بيانات لأي جهة.</p>
  <h2>البيانات اللي ممكن تتجمع تلقائياً</h2>
  <p>زي أغلب المواقع، ممكن تتسجل بيانات تقنية بسيطة زي نوع المتصفح والجهاز والصفحات اللي زرتها ووقت الزيارة، لأغراض إحصائية وتحسين الموقع وفهم المحتوى اللي بيفيد الناس أكتر.</p>
  <h2>إحصائيات الزيارات</h2>
  <p>بنستخدم خدمة Cloudflare Web Analytics لقياس زيارات الموقع بشكل مجمّع. الخدمة دي مصممة لقياس الزيارات من غير تتبّع الزائر عبر المواقع التانية، والأرقام اللي بنشوفها إحصائية عامة عن الصفحات والدول ومصادر الزيارة.</p>
  <h2>الإعلانات وملفات تعريف الارتباط (Cookies)</h2>
  <p>الموقع ممكن يعرض إعلانات عن طريق Google AdSense. جوجل وشركاؤها، بصفتهم جهات خارجية، ممكن يستخدموا ملفات تعريف ارتباط لعرض إعلانات بناءً على زياراتك السابقة للموقع ده أو لمواقع تانية، ولقياس أداء الإعلانات.</p>
  <p>تقدر تتحكم في الإعلانات المخصصة أو توقفها من <a href="https://adssettings.google.com" target="_blank" rel="noopener">إعدادات إعلانات جوجل</a>، وتقدر كمان تدير أو تحذف ملفات تعريف الارتباط من إعدادات متصفحك. لمزيد من التفاصيل شوف <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">سياسة جوجل للإعلانات</a> و<a href="https://policies.google.com/privacy" target="_blank" rel="noopener">سياسة خصوصية جوجل</a>.</p>
  <h2>روابط الحجز والعمولات</h2>
  <p>الموقع ممكن يحتوي على روابط حجز لخدمات سفر زي تذاكر الطيران والفنادق عن طريق شركاء زي Travelpayouts. روابط حجز قد تمنحنا عمولة دون تكلفة إضافية عليك — السعر اللي بتدفعه هو نفسه، والعمولة بتساعدنا نكمل تطوير الموقع والمحتوى المجاني. الحجز والدفع بيتموا مباشرة عند مقدم الخدمة، وبيخضعوا لشروطه وسياسة الخصوصية الخاصة بيه.</p>
  <h2>روابط وفيديوهات خارجية</h2>
  <p>الموقع فيه فيديوهات مضمّنة من يوتيوب وروابط لمواقع رسمية وصفحاتنا على فيسبوك ويوتيوب. استخدامك للخدمات دي بيخضع لسياسات الخصوصية الخاصة بيها، وإحنا مش مسؤولين عن محتوى أو سياسات المواقع الخارجية.</p>
  <h2>حماية نفسك</h2>
  <p>ما تبعتش لأي حد صور جواز سفرك أو بياناتك البنكية أو كلمات السر بدعوى التقديم على فيزا أو شغل أو منحة. التقديم الرسمي بيكون دايماً من الموقع الحكومي أو الجامعة أو جهة العمل الرسمية المذكورة في صفحاتنا.</p>
  <h2>تواصل معانا</h2>
  <p>لأي سؤال عن الخصوصية، كلمنا من صفحة <a href="/contact/">اتصل بنا</a>.</p>
  </section>
</div>'''
    ALL_PATHS.append(page("/privacy/", "سياسة الخصوصية",
        f"سياسة الخصوصية لموقع {SITE}: ملفات تعريف الارتباط، إعلانات جوجل، وإحصائيات الزيارات.", body))
    body = f'''
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← اتصل بنا</nav>
  <section class="section"><h1>اتصل بنا</h1>
  <p>عندك سؤال عن دولة معينة أو فيزا أو فرصة عمل أو منحة؟ أسرع طريقة توصّلنا بيها هي رسائل صفحة الفيسبوك — بنقرأ الرسائل والتعليقات وبنرد عليها هناك.</p>
  <p class="socials big">
    <a href="{FB}" target="_blank" rel="noopener">{FB_SVG} صفحة الفيسبوك — ابعتلنا رسالة</a>
    <a href="{YT}" target="_blank" rel="noopener">{YT_SVG} قناة اليوتيوب</a>
  </p>
  <p>أو ابعتلنا إيميل على: <a href="mailto:contact@mazaaroundtheworld.com" dir="ltr">contact@mazaaroundtheworld.com</a></p>
  <p>قبل ما تبعت، جرّب زر «اسألني» اللي تحت في الموقع أو دور في صفحة الدولة اللي تهمك — غالباً هتلاقي الإجابة بشرح مفصّل والمصدر الرسمي.</p>
  <p class="note">ملحوظة مهمة: إحنا موقع معلوماتي ومش مكتب هجرة ولا محامين ولا مستشارين مرخصين. المعلومات هنا للإرشاد العام من المصادر الرسمية، وقرارات الفيزا والقبول دايماً من الجهات الرسمية لكل دولة. وما تبعتش أبداً صور مستنداتك الشخصية أو بياناتك البنكية لأي حد.</p>
  </section>
</div>'''
    ALL_PATHS.append(page("/contact/", "اتصل بنا",
        f"تواصل مع فريق {SITE} عن طريق رسائل صفحة الفيسبوك وقناة اليوتيوب.", body))
    body = f'''
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← من نحن</nav>
  <section class="section"><h1>من نحن</h1>
  <p>{SITE} موقع وقناة وصفحة بالعربي هدفهم واحد: يوصّلوا المعلومة الصح عن الهجرة والسفر والعمل والدراسة للناس البسيطة، بلغة سهلة وخطوة بخطوة، ويحموهم من النصب والوعود الكدابة.</p>
  <h2>إحنا بنعمل إيه؟</h2>
  <p>بنفصّص كل دولة حتة حتة: كل أنواع الفيز وطرق الهجرة ولم الشمل، وفرص عمل حقيقية مفتوحة فعلاً، ومنح دراسية كاملة أو جزئية كبيرة — بالمتطلبات والورق والخطوات وطريقة التقديم.</p>
  <h2>معلوماتنا منين؟</h2>
  <p>كل معلومة عندنا مبنية على المصدر الرسمي: مواقع الحكومات والهجرة والجامعات وجهات العمل الرسمية، وبنذكر المصدر ورابطه في كل صفحة وفيديو عشان تقدر تتأكد بنفسك. ولو المعلومة اتغيرت، بنحدّث الصفحة أول بأول.</p>
  <h2>إحنا مش إيه؟</h2>
  <p>إحنا مش محامين، ومش مستشارين هجرة، ومش مكتب أو شركة تقديم، ومش جهة مرخصة لتقديم استشارات قانونية. إحنا بس بنجمع المعلومة من مصدرها الرسمي ونشرحها ببساطة. أي قرار مصيري يخص حالتك الشخصية لازم يتراجع مع الجهة الرسمية أو مختص مرخص في بلدك.</p>
  <p>تابعنا على <a href="{FB}" target="_blank" rel="noopener">صفحة الفيسبوك</a> و<a href="{YT}" target="_blank" rel="noopener">قناة اليوتيوب</a> عشان يوصلك الجديد أول بأول، ولو عندك سؤال ابعتلنا من صفحة <a href="/contact/">اتصل بنا</a>.</p>
  </section>
</div>'''
    ALL_PATHS.append(page("/about/", "من نحن",
        f"من نحن: رسالة {SITE} في توصيل معلومات الهجرة والعمل والدراسة من المصادر الرسمية وحماية الناس من النصب.", body))
    body = f'''
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← إخلاء المسؤولية</nav>
  <section class="section"><h1>إخلاء المسؤولية</h1>
  <p>المحتوى المنشور في موقع {SITE} وقنواته هدفه الإرشاد والمعلومات العامة بس، ومش استشارة قانونية ولا مهنية، ومش بديل عن الرجوع للجهات الرسمية أو لمختص مرخص.</p>
  <h2>المعلومات ممكن تتغير</h2>
  <p>قوانين الهجرة والرسوم والمواعيد وفرص العمل والمنح بتتغير باستمرار. إحنا بنبذل أقصى جهد إن المعلومة تكون صحيحة ومحدثة من المصدر الرسمي وقت النشر، لكن مفيش ضمان إنها تفضل كده. قبل أي خطوة أو دفع أي رسوم، راجع دايماً الموقع الرسمي المذكور في الصفحة.</p>
  <h2>مفيش ضمانات</h2>
  <p>إحنا مش بنضمن قبول فيزا أو وظيفة أو منحة لأي شخص، ومش بنقدّم طلبات نيابة عن حد، ومش بنطلب فلوس مقابل التقديم. قرار القبول أو الرفض بيد الجهة الرسمية وحدها حسب حالتك ومستنداتك.</p>
  <h2>احذر النصب</h2>
  <p>أي حد يطلب منك فلوس مقابل «ضمان فيزا» أو «عقد عمل مضمون» أو يطلب بياناتك البنكية أو كلمات السر، ده نصب. التقديم الرسمي بيتم من المواقع الحكومية والجامعات وجهات العمل الرسمية بس، وروابطها موجودة في صفحاتنا.</p>
  <h2>الروابط الخارجية</h2>
  <p>الموقع بيحتوي روابط لمواقع خارجية رسمية وغيرها للفائدة. إحنا مش مسؤولين عن محتوى المواقع دي أو تغييراتها.</p>
  <p>استخدامك للموقع معناه موافقتك على الشروط دي. ولو لقيت معلومة محتاجة تحديث، بلّغنا من صفحة <a href="/contact/">اتصل بنا</a>.</p>
  </section>
</div>'''
    ALL_PATHS.append(page("/disclaimer/", "إخلاء المسؤولية",
        f"إخلاء مسؤولية {SITE}: المعلومات للإرشاد العام من المصادر الرسمية ومن غير أي ضمانات قبول.", body))
    body = f'''
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← الشروط والأحكام</nav>
  <section class="section"><h1>الشروط والأحكام</h1>
  <p>أهلاً بيك في موقع {SITE}. استخدامك للموقع أو تصفحك لأي صفحة فيه معناه موافقتك على الشروط والأحكام دي. لو مش موافق على أي بند فيها، من فضلك ما تستخدمش الموقع.</p>
  <h2>طبيعة الموقع</h2>
  <p>{SITE} موقع معلوماتي بالعربي عن الهجرة والسفر والعمل والدراسة والسياحة. المحتوى المنشور عندنا هدفه الإرشاد والمعلومات العامة بس، ومش استشارة قانونية ولا مهنية، ومش بديل عن الرجوع للجهات الرسمية أو لمختص مرخص في بلدك.</p>
  <h2>إحنا مش محامين ولا مستشارين</h2>
  <p>إحنا مش محامين، ومش مستشارين هجرة، ومش مكتب أو شركة تقديم، ومش جهة مرخصة لتقديم استشارات قانونية. إحنا بنجمع المعلومة من مصدرها الرسمي — مواقع الحكومات والهجرة والجامعات وجهات العمل الرسمية — وبنشرحها بلغة بسيطة، وبنذكر المصدر ورابطه في كل صفحة عشان تقدر تتأكد بنفسك.</p>
  <h2>مفيش ضمانات ومفيش خدمة تقديم مدفوعة</h2>
  <p>إحنا مش بنضمن قبول فيزا أو وظيفة أو منحة لأي شخص، ومش بنقدّم طلبات نيابة عن حد، ومش بنطلب أي فلوس مقابل التقديم أو مقابل أي خدمة. قرار القبول أو الرفض بيد الجهة الرسمية وحدها حسب حالتك ومستنداتك والقوانين المعمول بها وقت التقديم.</p>
  <h2>المعلومات ممكن تتغير</h2>
  <p>قوانين الهجرة والرسوم والمواعيد وفرص العمل والمنح بتتغير باستمرار، والفرص اللي بنعرضها ليها مواعيد إغلاق. إحنا بنبذل أقصى جهد إن المعلومة تكون صحيحة ومحدثة من المصدر الرسمي وقت النشر، لكن مفيش ضمان إنها تفضل كده. قبل أي خطوة أو دفع أي رسوم، راجع دايماً الموقع الرسمي المذكور في الصفحة.</p>
  <h2>احذر النصب</h2>
  <p>أي حد يطلب منك فلوس مقابل «ضمان فيزا» أو «عقد عمل مضمون» أو «منحة مضمونة»، أو يطلب صور جواز سفرك أو بياناتك البنكية أو كلمات السر، ده نصب — حتى لو ادّعى إنه من فريقنا. التقديم الرسمي بيتم من المواقع الحكومية والجامعات وجهات العمل الرسمية بس، وروابطها موجودة في صفحاتنا. ما تبعتش مستنداتك الشخصية لأي حد.</p>
  <h2>استخدامك للمحتوى</h2>
  <p>المحتوى المكتوب في الموقع معمول عشان يفيدك شخصياً. تقدر تشارك روابط صفحاتنا بحرية، لكن إعادة نشر المحتوى كاملاً أو استخدامه تجارياً من غير إذن كتابي منا مش مسموح. صور المعالم والأعلام في الموقع من Wikimedia Commons وتخضع لتراخيص أصحابها، وباقي العلامات والأسماء ملك لأصحابها.</p>
  <h2>الروابط الخارجية وروابط الحجز</h2>
  <p>الموقع بيحتوي روابط لمواقع خارجية رسمية وغيرها للفائدة، وإحنا مش مسؤولين عن محتوى المواقع دي أو تغييراتها أو سياساتها. الموقع ممكن يحتوي كمان على روابط حجز لخدمات سفر قد تمنحنا عمولة دون تكلفة إضافية عليك، والحجز والدفع بيتموا مباشرة عند مقدم الخدمة وبيخضعوا لشروطه.</p>
  <h2>الإعلانات</h2>
  <p>الموقع ممكن يعرض إعلانات عن طريق Google AdSense وشركاء إعلانيين آخرين. تفاصيل ملفات تعريف الارتباط والإعلانات المخصصة وطريقة التحكم فيها موجودة في <a href="/privacy/">سياسة الخصوصية</a>.</p>
  <h2>تعديل الشروط</h2>
  <p>ممكن نحدّث الشروط والأحكام دي من وقت للتاني، والنسخة المنشورة في الصفحة دي هي النسخة المعتمدة. استمرارك في استخدام الموقع بعد أي تحديث معناه موافقتك على الشروط المعدّلة.</p>
  <h2>تواصل معانا</h2>
  <p>لأي سؤال عن الشروط دي أو عن أي معلومة في الموقع، كلمنا من صفحة <a href="/contact/">اتصل بنا</a> أو ابعتلنا إيميل على: <a href="mailto:contact@mazaaroundtheworld.com" dir="ltr">contact@mazaaroundtheworld.com</a></p>
  </section>
</div>'''
    ALL_PATHS.append(page("/terms/", "الشروط والأحكام",
        f"الشروط والأحكام لموقع {SITE}: موقع معلوماتي من المصادر الرسمية، مش محامين ولا مستشارين، ومن غير أي ضمانات قبول أو خدمة تقديم مدفوعة.", body))

def build_sitemap_robots():
    def _lm(p):
        _r = PAGE_DATES.get(p) if "PAGE_DATES" in globals() else None
        if not _r:
            return ""
        _d = max(_r["d"], _r["v"]) if _r.get("v") else _r["d"]
        return f"<lastmod>{_d}</lastmod>"
    urls = "".join(f"  <url><loc>{DOMAIN}{p}</loc>{_lm(p)}</url>\n" for p in ALL_PATHS if not _is_thin_quota(p))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                f"{urls}</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    with open(os.path.join(ROOT, "ads.txt"), "w", encoding="utf-8") as f:
        f.write("google.com, pub-7778184970497201, DIRECT, f08c47fec0942fa0\n")




COUNTRIES.append({'cost': 'المعيشة غالية خصوصاً السكن في باريس، وبره العاصمة أرخص بكتير، والخدمات العامة والصحية '
         'على مستوى عالي.',
 'flag': '🇫🇷',
 'grad': 'linear-gradient(135deg,#0a1e46 0%,#1d4e9e 55%,#b03030 130%)',
 'name': 'فرنسا',
 'news': [('فرنسا رفعت إثبات معيشة الطالب من أغسطس 2026 لـ 47% من الحد الأدنى للأجور، وبطاقة '
           'Talent للموظف المؤهل بمرتب 39,582 يورو سنوياً.',
           '/france/work-visa/')],
 'overview': 'فرنسا من أكبر اقتصادات أوروبا، وعندها طلب على كفاءات في التكنولوجيا والصحة والهندسة، '
             'ومهن ناقصة زي التمريض واللحام والبناء والزراعة بتسهل تصريح الشغل. الكفاءات العالية '
             'ليها بطاقة Talent لحد 4 سنين، والطلبة ليهم فيزا دراسة بإثبات معيشة جديد من أغسطس '
             '2026، والسياحة بفيزا شنجن قصيرة، وأصحاب المشاريع والمستثمرين ليهم فئات Talent خاصة — '
             'لكن مفيش فيزا ذهبية سلبية بشراء عقار.',
 'places': ['برج إيفل وباريس',
            'الريفييرا الفرنسية ونيس',
            'ليون',
            'مرسيليا والبحر المتوسط',
            'جبال الألب وشاموني',
            'وادي اللوار وقصوره'],
 'slug': 'france',
 'source_name': 'France-Visas — البوابة الرسمية الفرنسية',
 'source_url': 'https://france-visas.gouv.fr',
 'tagline': 'بطاقة Talent للكفاءات وجامعات قوية ومهن ناقصة بتستقدم',
 'videos': [],
 'visas': {'investment-visa': {'fees': 'رسم الفيزا الطويلة 99 يورو، غير رسوم بطاقة الإقامة وتأسيس '
                                       'الشركة، والتكلفة الأساسية هي تمويل المشروع نفسه. راجع '
                                       'الموقع الرسمي لآخر تحديث.',
                               'intro': 'فرنسا ما عندهاش فيزا ذهبية للاستثمار السلبي أو شراء عقار. '
                                        'الطرق الحقيقية هي بطاقة Talent صاحب مشروع للي عنده مشروع '
                                        'شركة بتمويل لا يقل عن 30,000 يورو وخطة مقنعة، وبطاقة '
                                        'Talent مستثمر لاستثمار 300,000 يورو على الأقل في شركة '
                                        'فرنسية، وبطاقة رائد أعمال لنشاط تجاري أو حر بيحقق دخل لا '
                                        'يقل عن الحد الأدنى للأجور. المشروع لازم يكون حقيقي وقابل '
                                        'للحياة وبيتقيّم من الجهات المختصة.',
                               'req': ['خطة عمل واقعية ودراسة سوق للمشروع',
                                       'تمويل مثبت: 30,000 يورو لصاحب المشروع أو 300,000 يورو '
                                       'للمستثمر',
                                       'مؤهل ماجستير أو خبرة معادلة لفئة صاحب المشروع',
                                       'موارد شخصية كافية لمعيشتك في فرنسا',
                                       'جواز سفر ساري وملف مالي موثق'],
                               'source_name': 'France-Visas وService-Public.fr الرسميين',
                               'source_url': 'https://france-visas.gouv.fr',
                               'steps': ['تجهز خطة العمل والتمويل والمستندات المالية',
                                         'تقدم طلب الفيزا الطويلة في القنصلية بملف المشروع كامل',
                                         'الجهات المختصة في فرنسا بتقيّم جدية المشروع',
                                         'لو اتوافق عليك تسافر وتأسس الشركة رسمياً',
                                         'تجدد الإقامة حسب نشاط المشروع الفعلي ونتائجه'],
                               'time': 'تقييم المشروع بياخد وقت، غالباً شهور — جهز ملف قوي من '
                                       'الأول.',
                               'videos': [],
                               'who': 'لرواد الأعمال والمستثمرين اللي عايزين يأسسوا ويديروا نشاط '
                                      'حقيقي في فرنسا بنفسهم.'},
           'study-visa': {'fees': 'رسم فيزا الطالب 50 يورو في دول Études en France و99 يورو في '
                                  'غيرها، وتفعيل الفيزا عند OFII بـ 100 يورو من 1 مايو 2026، غير '
                                  'رسوم Campus France والمصاريف الدراسية حسب الجامعة.',
                          'intro': 'فيزا الدراسة الطويلة VLS-TS للدراسة في جامعة أو معهد فرنسي، '
                                   'وبتشتغل كتصريح إقامة أول سنة بعد تفعيلها عند OFII. الجامعات '
                                   'الفرنسية قوية خصوصاً في الهندسة والأعمال والطب، وفيه برامج '
                                   'كتير بالإنجليزي في الماجستير. من 1 أغسطس 2026 إثبات فلوس '
                                   'المعيشة بقى 47% من الحد الأدنى للأجور، يعني 891.80 يورو شهرياً '
                                   'حسب أرقام ديسمبر 2026، بدل 615 يورو القديمة.',
                          'req': ['قبول رسمي من جامعة أو معهد فرنسي معترف بيه',
                                  'إثبات معيشة 891.80 يورو شهرياً على الأقل بمنحة أو كفيل أو حساب '
                                  'بنكي',
                                  'إتمام إجراء Campus France لو بلدك من دول Études en France ومنها '
                                  'مصر',
                                  'لغة الدراسة فرنسي أو إنجليزي حسب البرنامج والجامعة',
                                  'تأمين صحي وجواز سفر ساري'],
                          'source_name': 'Campus France وFrance-Visas الرسميين',
                          'source_url': 'https://www.campusfrance.org',
                          'steps': ['تقدم للجامعات، وغالباً عن طريق Campus France في بلدك',
                                    'تستلم القبول وتجهز إثبات الفلوس بالمبلغ الجديد',
                                    'تملأ طلب الفيزا على France-Visas وتحجز معاد القنصلية',
                                    'تحضر المعاد بملفك كامل وتدفع رسم الفيزا',
                                    'تسافر وتفعّل الفيزا عند OFII في أول 3 شهور وتسجل في الجامعة'],
                          'time': 'ابدأ قبل بداية الدراسة بشهور، خصوصاً مع إجراء Campus France '
                                  'وازدحام مواعيد الصيف.',
                          'videos': [],
                          'who': 'للطلبة اللي اتقبلوا في جامعة أو معهد فرنسي وعايزين يدرسوا '
                                 'ويعيشوا في فرنسا بشكل قانوني.'},
           'tourist-visa': {'fees': 'رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لـ 12 '
                                    'سنة، غير رسوم مركز التأشيرات.',
                            'intro': 'فرنسا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة '
                                     'الأجل: لحد 90 يوم في أي فترة 180 يوم، وتقدر تتنقل بيها بين '
                                     'دول شنجن. لو فرنسا هي وجهتك الأساسية، بتقدم في القنصلية '
                                     'الفرنسية أو مركز التأشيرات المعتمد في بلدك بعد ما تملأ الطلب '
                                     'على France-Visas.',
                            'req': ['جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة',
                                    'تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو',
                                    'حجوزات طيران وفنادق أو دعوة إقامة من مضيف في فرنسا',
                                    'إثبات قدرة مالية على تكاليف الرحلة',
                                    'إثبات روابط ببلدك ونية الرجوع بعد الزيارة'],
                            'source_name': 'France-Visas — البوابة الرسمية الفرنسية',
                            'source_url': 'https://france-visas.gouv.fr',
                            'steps': ['تملأ الطلب على موقع France-Visas الرسمي',
                                      'تحجز معاد في القنصلية أو مركز التأشيرات المعتمد',
                                      'تحضر المعاد وتدفع الرسوم وتعمل البصمات',
                                      'تستنى القرار — غالباً خلال 15 يوم وممكن يوصل 45 يوم',
                                      'تستلم جوازك بالفيزا وتسافر'],
                            'time': 'قدّم قبل السفر بوقت كافي، وأقصى حاجة 6 شهور قبل الرحلة.',
                            'videos': [],
                            'who': 'لأي حد عايز يزور فرنسا سياحة أو يزور أهله أو يحضر مؤتمر لفترة '
                                   'قصيرة ويرجع.'},
           'work-visa': {'fees': 'رسم الفيزا الطويلة 99 يورو، وتفعيل فيزا الموظف عند OFII بـ 300 '
                                 'يورو من 1 مايو 2026، غير رسوم بطاقة الإقامة. راجع الموقع الرسمي '
                                 'لآخر تحديث للرسوم.',
                         'intro': 'الشغل في فرنسا ليه طريقين أساسيين: بطاقة Talent للكفاءات '
                                  'العالية بمرتب لا يقل عن 39,582 يورو سنوياً للموظف المؤهل في '
                                  '2026 وإقامة لحد 4 سنين والأسرة معاك بحق شغل، وفيزا الموظف '
                                  'salarié العادية اللي صاحب الشغل بيطلب فيها تصريح شغل قبل ما '
                                  'تيجي. لو مهنتك في قائمة المهن الناقصة métiers en tension في '
                                  'منطقتك، اختبار سوق العمل بيتلغي والاستقدام بيبقى أسهل وأسرع.',
                         'req': ['عرض أو عقد شغل حقيقي من صاحب شغل مسجل في فرنسا',
                                 'لبطاقة Talent: ماجستير أو خبرة معادلة ومرتب 39,582 يورو سنوياً '
                                 'على الأقل',
                                 'للموظف العادي: تصريح شغل معتمد بيطلبه صاحب الشغل قبل السفر',
                                 'مرتب لا يقل عن الحد الأدنى SMIC، حوالي 1,897 يورو إجمالي شهرياً '
                                 'من ديسمبر 2026',
                                 'جواز سفر ساري ومؤهلات مناسبة للوظيفة'],
                         'source_name': 'France-Visas وService-Public.fr الرسميين',
                         'source_url': 'https://france-visas.gouv.fr',
                         'steps': ['تلاقي عرض شغل في فرنسا وتتفق على العقد والمرتب',
                                   'صاحب الشغل يطلب تصريح الشغل لو طريقك فيزا موظف عادية',
                                   'تقدم على الفيزا الطويلة على France-Visas وفي القنصلية',
                                   'تسافر وتفعّل الفيزا عند OFII أو تستخرج بطاقة Talent من '
                                   'المحافظة',
                                   'تبدأ الشغل وتتعلم فرنسي عشان التجديد والإقامة الأطول'],
                         'time': 'بطاقة Talent أسرع غالباً، واستقدام الموظف العادي بياخد من شهرين '
                                 'لأربعة شهور لو الملف كامل.',
                         'videos': [],
                         'who': 'لأصحاب المهارات والمهن اللي معاهم عرض شغل حقيقي من صاحب شغل في '
                                'فرنسا مستعد يمشي في الإجراءات.'}}})

COUNTRIES.append({'cost': 'المعيشة من الأغلى في العالم خصوصاً السكن والتأمين الصحي في زيورخ وجنيف، بس المرتبات '
         'والخدمات على مستوى عالي.',
 'flag': '🇨🇭',
 'grad': 'linear-gradient(135deg,#3a0b12 0%,#8f1220 55%,#d4a017 130%)',
 'name': 'سويسرا',
 'news': [('حصص شغل غير الأوروبيين في 2026 ثابتة: 8,500 تصريح بس (4,500 B و4,000 L) لكل سويسرا.',
           '/switzerland/visa-work-permit/'),
          ('مفيش ووركينج هوليداي مفتوح في سويسرا — اتفاقيات المهنيين الشباب مع 15 دولة بس.',
           '/switzerland/visa-working-holiday/')],
 'overview': 'سويسرا من أغلى وأجمل دول أوروبا، وجامعاتها زي ETH زيورخ وEPFL من الأقوى عالمياً، '
             'ومرتباتها عالية. لكنها مش عضو في الاتحاد الأوروبي: هي في شنجن للزيارة القصيرة، أما '
             'الشغل لغير الأوروبيين فمحكوم بحصص سنوية ضيقة (8,500 تصريح في 2026) وأولوية '
             'للسويسريين والأوروبيين. الدراسة والبحث العلمي ولم الشمل طرق حقيقية بشروط واضحة، '
             'ومفيش فيزا ذهبية ولا ووركينج هوليداي مفتوح.',
 'places': ['المدينة القديمة في برن',
            'بحيرة جنيف ونافورة جت دو',
            'قمة يونغفراو في الألب',
            'المدينة القديمة في زيورخ',
            'لوسيرن وجسر الكابيل',
            'زيرمات وجبل ماترهورن'],
 'slug': 'switzerland',
 'source_name': 'أمانة الدولة للهجرة SEM (sem.admin.ch)',
 'source_url': 'https://www.sem.admin.ch/en/entering-switzerland',
 'tagline': 'جبال وبحيرات وجامعات عالمية — بس الشغل لغير الأوروبيين بحصص ضيقة',
 'videos': [],
 'visas': {'investment-visa': {'fees': 'رسوم الطلب والتصريح بتختلف حسب الكانتون، والتكلفة الحقيقية '
                                       'هي رأس مال المشروع نفسه — راجع الموقع الرسمي لآخر تحديث.',
                               'intro': 'سويسرا ما عندهاش فيزا ذهبية لشراء الإقامة بالاستثمار '
                                        'السلبي ولا فيزا ستارت أب مخصوصة. الطريق المتاح لغير '
                                        'الأوروبيين هو إقامة العمل الحر وريادة الأعمال تحت المادة '
                                        '19: تأسس وتدير مشروع حقيقي له أثر إيجابي دائم على سوق '
                                        'العمل السويسري ومصلحة الاقتصاد ككل، بتمويل مثبت، وبيخضع '
                                        'لنفس حصص غير الأوروبيين الضيقة وموافقة الكانتون وSEM.',
                               'req': ['خطة عمل مفصلة: النشاط والسوق والوظائف والاستثمارات وتوقعات '
                                       'الإيراد والربح',
                                       'تمويل كافي ومثبت لتنفيذ المشروع والمعيشة',
                                       'خبرة ومؤهل مناسبين لإدارة النشاط',
                                       'مصلحة اقتصادية عامة وأثر إيجابي دائم على سوق العمل '
                                       'السويسري',
                                       'تأمين صحي وقدرة على دفع الضرائب والتأمينات'],
                               'source_name': 'أمانة الدولة للهجرة SEM',
                               'source_url': 'https://www.sem.admin.ch/en/faq-working',
                               'steps': ['تختار الكانتون وتجهز خطة عمل قوية بأرقام واقعية',
                                         'تقدم الطلب لسلطة الهجرة وسوق العمل في الكانتون',
                                         'الكانتون يقيم المصلحة الاقتصادية ويبعت الملف لـ SEM '
                                         'للموافقة',
                                         'بعد الموافقة تقدم على الفيزا الوطنية نوع D وتسافر تأسس '
                                         'نشاطك',
                                         'تستخرج تصريح الإقامة وتجدد حسب أداء المشروع الفعلي'],
                               'time': 'تقييم المشروع بياخد شهور غالباً — قدم ملف قوي وكامل من أول '
                                       'مرة.',
                               'videos': [],
                               'who': 'لرواد الأعمال وأصحاب المشاريع اللي هيأسسوا ويديروا بيزنس '
                                      'حقيقي في سويسرا ويخلقوا قيمة ووظائف هناك.'},
           'study-visa': {'fees': 'رسوم الفيزا وتصريح الإقامة والجامعة والتأمين بتختلف حسب '
                                  'الكانتون والجامعة — راجع الموقع الرسمي لآخر تحديث.',
                          'intro': 'إقامة الدراسة في سويسرا للدراسة في جامعة معترف بيها، وغالباً '
                                   'تصريح B بيتجدد كل سنة مع تقدمك. الجامعات الحكومية قوية عالمياً '
                                   'ورسومها أقل من أمريكا وبريطانيا، لكن المعيشة غالية جداً وإثبات '
                                   'فلوس المعيشة بيحدده الكانتون والجامعة ومفيش رقم فيدرالي واحد. '
                                   'الشغل الجزئي لغير الأوروبيين لحد 15 ساعة أسبوعياً وبعد 6 شهور '
                                   'من بداية الإقامة وبتصريح الكانتون.',
                          'req': ['قبول رسمي نهائي من مؤسسة تعليمية سويسرية معترف بيها',
                                  'إثبات فلوس كافية للرسوم والمعيشة حسب الكانتون والجامعة',
                                  'لغة دراسة كافية: ألماني أو فرنساوي أو إيطالي غالباً، وبرامج '
                                  'ماجستير كتير بالإنجليزي',
                                  'تأمين صحي ساري في سويسرا',
                                  'خطة دراسة منطقية ونية حقيقية للدراسة'],
                          'source_name': 'بوابة السلطات السويسرية ch.ch',
                          'source_url': 'https://www.ch.ch/en/foreign-nationals-in-switzerland/entry-and-stay-in-switzerland/visas-for-foreign-nationals/',
                          'steps': ['تقدم للجامعة وتاخد القبول النهائي بدري',
                                    'تجهز إثبات الفلوس والتأمين وترجمة الشهادات',
                                    'تقدم على الفيزا الوطنية نوع D في السفارة السويسرية',
                                    'الملف بيروح لسلطة الهجرة في الكانتون للموافقة',
                                    'بعد الوصول تسجل نفسك في البلدية خلال 14 يوم وتستخرج تصريح '
                                    'الإقامة'],
                          'time': 'ابدأ التقديم للجامعات قبلها بسنة تقريباً، وقدم على الفيزا أول '
                                  'ما يوصلك القبول.',
                          'videos': [],
                          'who': 'للطلبة اللي اتقبلوا في جامعة سويسرية معترف بيها ويقدروا يثبتوا '
                                 'فلوس المعيشة والتأمين.'},
           'tourist-visa': {'fees': 'رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لأقل من '
                                    '12 سنة، غير رسوم مركز التأشيرات.',
                            'intro': 'سويسرا عضو في منطقة شنجن رغم إنها مش في الاتحاد الأوروبي، '
                                     'ففيزا السياحة هي فيزا شنجن قصيرة نوع C: لحد 90 يوم في أي '
                                     'فترة 180 يوم، وتقدر تتنقل بيها بين دول شنجن. لو سويسرا وجهتك '
                                     'الأساسية تقدم في السفارة السويسرية أو مركز التأشيرات المعتمد '
                                     'في بلدك، وفيزا شنجن سارية من دولة تانية صالحة لسويسرا في مدة '
                                     'صلاحيتها.',
                            'req': ['جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة',
                                    'تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو',
                                    'حجوزات طيران وفنادق أو دعوة من مضيف في سويسرا',
                                    'إثبات قدرة مالية على تكاليف الرحلة والرجوع',
                                    'إثبات روابط ببلدك ونية الرجوع بعد الزيارة'],
                            'source_name': 'أمانة الدولة للهجرة SEM — الدخول لسويسرا',
                            'source_url': 'https://www.sem.admin.ch/en/entering-switzerland',
                            'steps': ['تحجز معاد في السفارة السويسرية أو مركز التأشيرات المعتمد',
                                      'تملأ استمارة فيزا شنجن وتجهز المستندات',
                                      'تحضر المعاد وتدفع الرسوم وتعمل البصمات',
                                      'تستنى القرار وتستلم جوازك',
                                      'تسافر وتحترم مدة الإقامة المكتوبة في الفيزا بالظبط'],
                            'time': 'القرار غالباً في حدود 15 يوم وممكن يطول لو الملف محتاج مراجعة '
                                    '— قدم قبل سفرك بوقت كافي.',
                            'videos': [],
                            'who': 'لأي حد عايز يزور سويسرا سياحة أو يزور أهله لفترة قصيرة ويرجع.'},
           'work-visa': {'fees': 'رسوم التصريح والفيزا بتختلف حسب الكانتون والحالة — راجع الموقع '
                                 'الرسمي لآخر تحديث للرسوم.',
                         'intro': 'تصريح الشغل لغير الأوروبيين في سويسرا محكوم بحصص سنوية ضيقة: '
                                  '8,500 تصريح في 2026 (4,500 تصريح إقامة B و4,000 تصريح قصير L) '
                                  'لكل البلد. عرض الشغل لوحده مش كفاية، وصاحب الشغل هو اللي بيقدم '
                                  'ويثبت إنه ملقاش مرشح مناسب من سويسرا أو الاتحاد الأوروبي، '
                                  'والمرتب لازم يكون على مستوى المعتاد في المهنة والكانتون. مفيش '
                                  'بطاقة زرقاء أوروبية لأن سويسرا مش عضو في الاتحاد الأوروبي.',
                         'req': ['عرض أو عقد شغل حقيقي من صاحب شغل سويسري',
                                 'شهادة جامعية وخبرة سنين غالباً أو تخصص نادر مثبت',
                                 'إثبات صاحب الشغل أولوية السويسريين والأوروبيين وعدم وجود مرشح '
                                 'مناسب منهم',
                                 'مرتب وشروط شغل على مستوى المعتاد في المهنة والمنطقة',
                                 'تصريح متاح ضمن حصة 2026 الضيقة'],
                         'source_name': 'أمانة الدولة للهجرة SEM',
                         'source_url': 'https://www.sem.admin.ch/en/faq-working',
                         'steps': ['تلاقي صاحب شغل سويسري مستعد يقدم لك على التصريح',
                                   'صاحب الشغل يقدم الطلب لسلطة الكانتون',
                                   'الكانتون يراجع الأولوية والمرتب والحصة ويبعت الملف لـ SEM '
                                   'للموافقة',
                                   'بعد الموافقة تقدم على الفيزا الوطنية نوع D في السفارة '
                                   'السويسرية',
                                   'بعد الوصول تسجل نفسك وتستخرج تصريح L أو B وتبدأ الشغل'],
                         'time': 'المعالجة أسابيع لشهور حسب الكانتون وتوفر الحصة — متسيبش شغلك '
                                 'الحالي قبل الموافقة الرسمية.',
                         'videos': [],
                         'who': 'للمديرين والمتخصصين وأصحاب المؤهلات العالية اللي معاهم عرض شغل '
                                'سويسري وصاحب شغل مستعد يقدم لهم.'}}})

COUNTRIES.append({'cost': 'المعيشة غالية خصوصاً السكن في دبلن، والمرتبات عالية نسبياً بس لازم تحسب الإيجار كويس قبل '
         'ما تقرر.',
 'flag': '🇮🇪',
 'grad': 'linear-gradient(135deg,#0b3d2e 0%,#169b62 55%,#ff883e 130%)',
 'name': 'أيرلندا',
 'news': [('أيرلندا رفعت مرتبات تصاريح العمل من 1 مارس 2026: المهارات الحرجة 40,904 يورو والتوظيف '
           'العام 36,605 يورو.',
           '/ireland/visa-critical-skills/'),
          ('برنامج المستثمر IIP مقفول من 15 فبراير 2023 — مفيش إقامة بالاستثمار في أيرلندا حالياً.',
           '/ireland/visa-investor/')],
 'overview': 'أيرلندا بلد ناطق بالإنجليزي وعضو في الاتحاد الأوروبي، لكنها بره منطقة شنجن ففيزتها '
             'لوحدها. عندها طلب على مهارات في الصحة والتكنولوجيا والهندسة والرعاية، وأقوى طرقها '
             'تصريح المهارات الحرجة Critical Skills بمرتب 40,904 يورو على الأقل ولم شمل فوري، '
             'وتصريح التوظيف العام، ودراسة جامعية بـ Stamp 2. خد بالك: برنامج المستثمر IIP اتقفل '
             'من فبراير 2023، وعطلة العمل مش متاحة للمصريين والعرب.',
 'places': ['دبلن وكلية ترينيتي',
            'منحدرات موهير',
            'جالواي',
            'كورك',
            'طريق الأطلسي البري',
            'قلعة بلارني'],
 'slug': 'ireland',
 'source_name': 'الهجرة الأيرلندية (irishimmigration.ie)',
 'source_url': 'https://www.irishimmigration.ie',
 'tagline': 'شغل بالإنجليزي ومهارات مطلوبة في الصحة والتكنولوجيا',
 'videos': [],
 'visas': {'investment-visa': {'fees': 'رسم طلب STEP بقيمة 350 يورو، والتمويل المطلوب 50,000 يورو '
                                       'على الأقل. برنامج المستثمر IIP مقفول ومفيش رسوم تقديم له.',
                               'intro': 'أيرلندا ما عندهاش فيزا ذهبية حالياً: برنامج المستثمر '
                                        'Immigrant Investor Programme اتقفل قدام الطلبات الجديدة '
                                        'من 15 فبراير 2023 ولسه مقفول. الطريق المتاح لرواد الأعمال '
                                        'هو برنامج STEP لشركة مبتكرة عالية النمو بتمويل 50,000 '
                                        'يورو على الأقل، وتشتغل فيها بنفسك بدوام كامل، وهو مش '
                                        'معمول للمحلات والمطاعم والأنشطة التقليدية.',
                               'req': ['مقترح شركة مبتكرة عالية النمو وخطة عمل مقنعة',
                                       'تمويل 50,000 يورو على الأقل مصدره موثق ومشروع',
                                       'سجل نظيف وحسن سيرة',
                                       'شغل بدوام كامل في شركتك في أيرلندا',
                                       'قدرة على إعالة نفسك وأسرتك من غير عبء على الدولة'],
                               'source_name': 'الهجرة الأيرلندية (irishimmigration.ie) — STEP',
                               'source_url': 'https://www.irishimmigration.ie/coming-to-work-in-ireland/what-are-my-options-for-working-in-ireland/coming-to-work-for-more-than-90-days/start-up-entrepreneur-programme-step/',
                               'steps': ['تجهز خطة العمل والتمويل الموثق',
                                         'تقدم طلب STEP بالإيميل حسب تعليمات الموقع الرسمي وتدفع '
                                         'رسم 350 يورو',
                                         'لجنة التقييم تدرس الطلبات كل 3 شهور',
                                         'لو اتوافق عليك تسافر وتسجل إقامتك وتأسس الشركة',
                                         'تجدد الإقامة حسب أداء الشركة وشروط البرنامج'],
                               'time': 'تقييم STEP كل 3 شهور، فالقرار ممكن ياخد شهور حسب دفعة '
                                       'التقييم واكتمال الملف.',
                               'videos': [],
                               'who': 'لرواد الأعمال اللي عندهم شركة مبتكرة عالية الإمكانات وتمويل '
                                      'موثق، مش للي عايز يشتري إقامة باستثمار سلبي.'},
           'study-visa': {'fees': 'فيزا دخول 60 يورو ورسم IRP بقيمة 300 يورو، غير مصاريف الكورس '
                                  'والتأمين الطبي.',
                          'intro': 'الدراسة في أيرلندا بتصريح طالب Stamp 2 لكورس بدوام كامل معتمد '
                                   'على قائمة ILEP، والجامعات الأيرلندية قوية وبرامجها بالإنجليزي. '
                                   'لازم قبول ودفع مصاريف وإثبات معيشة 10,000 يورو للسنة من يونيو '
                                   '2025، والشغل مسموح 20 ساعة أسبوعياً وقت الدراسة و40 ساعة في '
                                   'الإجازات. الأسرة عموماً مبتقدرش تنضم لطالب عادي.',
                          'req': ['قبول رسمي في كورس بدوام كامل على قائمة ILEP',
                                  'دفع مصاريف الكورس بالمبلغ المطلوب رسمياً',
                                  'إثبات معيشة 10,000 يورو للسنة الدراسية غير المصاريف',
                                  'تأمين طبي خاص ساري وقت التسجيل',
                                  'نية حقيقية للدراسة وحضور وتقدم دراسي'],
                          'source_name': 'الهجرة الأيرلندية (irishimmigration.ie)',
                          'source_url': 'https://www.irishimmigration.ie/my-situation-has-changed-since-i-arrived-in-ireland/student-permission/',
                          'steps': ['تقدم للجامعات أو الكليات المعتمدة وتاخد قبول',
                                    'تدفع المصاريف وتجهز إثبات الفلوس',
                                    'تقدم على فيزا دراسة طويلة D لو جنسيتك محتاجة فيزا',
                                    'تسافر وتسجل إقامتك وتاخد كارت IRP بـ Stamp 2',
                                    'بعد التخرج تدرس خيار Stamp 1G للبحث عن شغل حسب درجتك'],
                          'time': 'قدم على الكلية والفيزا قبل بداية الكورس بشهور — مدة المعالجة '
                                  'بتختلف حسب البلد.',
                          'videos': [],
                          'who': 'للطلبة اللي اتقبلوا في كورس بدوام كامل معتمد وعندهم القدرة '
                                 'المالية على المصاريف والمعيشة.'},
           'tourist-visa': {'fees': '60 يورو للدخول الواحد و100 يورو للدخول المتعدد، ومش بيترجع لو '
                                    'اترفضت.',
                            'intro': 'أيرلندا بره منطقة شنجن، فالمصريين والعرب اللي جنسيتهم محتاجة '
                                     'فيزا لازم يقدموا على فيزا زيارة أيرلندية قصيرة C لحد 90 يوم، '
                                     'وفيزا شنجن مش بديل عنها. ممنوع الشغل أو الإقامة الطويلة '
                                     'بفيزا الزيارة، وضابط الهجرة عند الوصول بيقرر دخولك ومدة '
                                     'قعدتك.',
                            'req': ['جواز سفر ساري',
                                    'سبب واضح للزيارة وخطة سفر منطقية',
                                    'فلوس كفاية لتكاليف الرحلة والإقامة',
                                    'روابط قوية ببلدك ونية رجوع واضحة',
                                    'حجز سكن أو دعوة من مضيف في أيرلندا'],
                            'source_name': 'الهجرة الأيرلندية (irishimmigration.ie)',
                            'source_url': 'https://www.irishimmigration.ie/coming-to-visit-ireland/how-to%20-apply-for-a-short-stay-c-visit-tourist-visa/',
                            'steps': ['تملأ طلب الفيزا أونلاين AVATS',
                                      'تدفع الرسم وتسلم جوازك ومستنداتك للسفارة أو مركز التأشيرات',
                                      'تستنى القرار',
                                      'لو اتوافق عليك تسافر وضابط الهجرة يحدد مدة إقامتك عند '
                                      'الوصول'],
                            'time': 'بيختلف حسب البلد والموسم — قدم بدري وراجع الموقع الرسمي لآخر '
                                    'تحديث.',
                            'videos': [],
                            'who': 'لأي حد عايز يزور أيرلندا سياحة أو يزور أهله لفترة قصيرة ويرجع '
                                   'بلده.'},
           'work-visa': {'fees': 'رسم تصريح العمل 1,000 يورو غالباً، وفوقه فيزا دخول 60 يورو لو '
                                 'مطلوبة ورسم IRP بقيمة 300 يورو.',
                         'intro': 'الشغل في أيرلندا لغير الأوروبيين بيكون بتصريح عمل مرتبط بعرض '
                                  'شغل حقيقي. أقوى تصريح هو Critical Skills للمهن المطلوبة بمرتب '
                                  '40,904 يورو على الأقل من مارس 2026 ولم شمل أسرة فوري وStamp 4 '
                                  'بعد 21 شهر. التصريح العام General Employment بيغطي وظايف أوسع '
                                  'بمرتب 36,605 يورو على الأقل، بس صاحب الشغل لازم يعمل اختبار سوق '
                                  'عمل الأول وأسرتك تستنى سنة شغل عموماً.',
                         'req': ['عرض شغل حقيقي من صاحب شغل في أيرلندا',
                                 'مرتب 40,904 يورو على الأقل للمهارات الحرجة أو 36,605 يورو '
                                 'للتوظيف العام من مارس 2026',
                                 'الوظيفة مؤهلة: على قائمة المهارات الحرجة أو مش على قائمة المهن '
                                 'غير المؤهلة',
                                 'اختبار سوق عمل لتصريح التوظيف العام',
                                 'تسجيل مهني أيرلندي لو مهنتك منظمة زي الطب والتمريض'],
                         'source_name': 'وزارة المشاريع والسياحة والتوظيف (enterprise.gov.ie)',
                         'source_url': 'https://enterprise.gov.ie/en/what-we-do/workplace-and-skills/employment-permits/permit-types/critical-skills-employment-permit/critical-skills-employment-permits.html',
                         'steps': ['تدور على شغل وتتأكد إن الوظيفة والمرتب مؤهلين للتصريح',
                                   'التقديم على تصريح العمل أونلاين عند وزارة المشاريع والسياحة '
                                   'والتوظيف',
                                   'بعد صدور التصريح تقدم على فيزا عمل طويلة D لو جنسيتك محتاجة '
                                   'فيزا',
                                   'تسافر وتسجل إقامتك عند الهجرة وتاخد كارت IRP',
                                   'تبدأ الشغل وتجدد أو تنقل لـ Stamp 4 حسب نوع تصريحك ومدة شغلك'],
                         'time': 'بيختلف حسب نوع التصريح واكتمال الملف واختبار سوق العمل لو مطلوب '
                                 '— راجع موقع وزارة المشاريع لآخر تحديث.',
                         'videos': [],
                         'who': 'لأصحاب المهن والخبرات اللي يقدروا يجيبوا عرض شغل حقيقي بمرتب '
                                'مستوفي الحد من صاحب شغل في أيرلندا.'}}})

# ------------------------------------------------- expansion: 16 countries --
PHOTOS = {
 "usa": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/Liberty_Island_photo_Don_Ramey_Logan.jpg/1280px-Liberty_Island_photo_Don_Ramey_Logan.jpg",
 "canada": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c5/Moraine_Lake_17092005.jpg/1280px-Moraine_Lake_17092005.jpg",
 "australia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7c/Sydney_Opera_House_-_Dec_2008.jpg/1280px-Sydney_Opera_House_-_Dec_2008.jpg",
 "new-zealand": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/da/Milford_Sound_in_Fiordland_National_Park_01.jpg/1280px-Milford_Sound_in_Fiordland_National_Park_01.jpg",
 "uk": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/97/Big_Ben_at_sunset_-_2014-10-27_17-30.jpg/1280px-Big_Ben_at_sunset_-_2014-10-27_17-30.jpg",
 "germany": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/Brandenburg_Gate_Quadriga_at_Night.jpg/1280px-Brandenburg_Gate_Quadriga_at_Night.jpg",
 "italy": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d8/Colosseum_in_Rome-April_2007-1-_copie_2B.jpg/1280px-Colosseum_in_Rome-April_2007-1-_copie_2B.jpg",
 "spain": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/74/Sagrada_Familia_March_2015-10a.jpg/1280px-Sagrada_Familia_March_2015-10a.jpg",
 "netherlands": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/37/Amsterdam_Canals_-_July_2006.jpg/1280px-Amsterdam_Canals_-_July_2006.jpg",
 "portugal": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bc/Lissabon_-_Alfama_-_Largo_Santa_Luzia_-_Streetcar_-_1.jpg/1280px-Lissabon_-_Alfama_-_Largo_Santa_Luzia_-_Streetcar_-_1.jpg",
 "slovenia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/86/Panorama_Bled_01.jpg/1280px-Panorama_Bled_01.jpg",
 "slovakia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/ce/Bratislava_Old_Town_%283706932185%29.jpg/1280px-Bratislava_Old_Town_%283706932185%29.jpg",
 "france": "https://commons.wikimedia.org/wiki/Special:FilePath/Tour_Eiffel_Wikimedia_Commons.jpg?width=1280",
 "switzerland": "https://commons.wikimedia.org/wiki/Special:FilePath/CH.VS.Zermatt_2021-10-17_Matterhorn_8726.jpg?width=1280",
 "ireland": "https://commons.wikimedia.org/wiki/Special:FilePath/Cliffs-Of-Moher-OBriens-From-South.JPG?width=1280",
 "sweden": "https://commons.wikimedia.org/wiki/Special:FilePath/Gamla_stan_September_2014_01.jpg?width=1280",
}
# Homepage hero slideshow (Mohamed's idea): Santorini + five Wikimedia
# Commons nature photos, crossfading every ~6 seconds (see main.js).
HERO_SLIDES = [
 ("سانتوريني، اليونان", "https://commons.wikimedia.org/wiki/Special:FilePath/View_of_Oia,_Santorini.jpg?width=1280"),
 ("ماترهورن، سويسرا", "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c9/CH.VS.Zermatt_2021-10-17_Matterhorn_8726.jpg/1280px-CH.VS.Zermatt_2021-10-17_Matterhorn_8726.jpg"),
 ("الرسل الاثنا عشر، أستراليا", "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7f/Twelve_apostles%2C_Victoria%2C_Australia_%2859503498%29.jpg/1280px-Twelve_apostles%2C_Victoria%2C_Australia_%2859503498%29.jpg"),
 ("بحيرة تيكابو، نيوزيلندا", "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/65/LakeTekapoNov242024_05.jpg/1280px-LakeTekapoNov242024_05.jpg"),
 ("بحيرة مورين، كندا", "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c5/Moraine_Lake_17092005.jpg/1280px-Moraine_Lake_17092005.jpg"),
 ("مضيق جيرانجر، النرويج", "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2b/Geirangerfjord_from_%C3%98rnesvingen%2C_2013_June.jpg/1280px-Geirangerfjord_from_%C3%98rnesvingen%2C_2013_June.jpg"),
]
ORDER = ["usa", "canada", "australia", "new-zealand", "uk", "germany", "italy",
         "spain", "netherlands", "portugal", "slovenia", "slovakia",
         "france", "switzerland", "ireland", "sweden"]

# Country flag images (Wikimedia Commons) — hero background of every
# country hub and visa page (Mohamed's redesign spec, Dec 2026).
FLAGS = {
 "usa": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a4/Flag_of_the_United_States.svg/1280px-Flag_of_the_United_States.svg.png",
 "canada": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cf/Flag_of_Canada.svg/1280px-Flag_of_Canada.svg.png",
 "australia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b9/Flag_of_Australia.svg/1280px-Flag_of_Australia.svg.png",
 "new-zealand": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3e/Flag_of_New_Zealand.svg/1280px-Flag_of_New_Zealand.svg.png",
 "uk": "https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_England.svg?width=1280",
 "germany": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/ba/Flag_of_Germany.svg/1280px-Flag_of_Germany.svg.png",
 "italy": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/03/Flag_of_Italy.svg/1280px-Flag_of_Italy.svg.png",
 "spain": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9a/Flag_of_Spain.svg/1280px-Flag_of_Spain.svg.png",
 "netherlands": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/20/Flag_of_the_Netherlands.svg/1280px-Flag_of_the_Netherlands.svg.png",
 "portugal": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5c/Flag_of_Portugal.svg/1280px-Flag_of_Portugal.svg.png",
 "slovenia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/Flag_of_Slovenia.svg/1280px-Flag_of_Slovenia.svg.png",
 "slovakia": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e6/Flag_of_Slovakia.svg/1280px-Flag_of_Slovakia.svg.png",
 "france": "https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_France.svg?width=1280",
 "switzerland": "https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_Switzerland.svg?width=1280",
 "ireland": "https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_Ireland.svg?width=1280",
 "sweden": "https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_Sweden.svg?width=1280",
}

# Expansion countries (Mohamed 2026-12-09: 16 -> 50, batch by batch).
# Each new country ships as countries_extra_<slug>.py (COUNTRIES/PHOTOS/FLAGS)
# + content_parts/<slug>.py + opportunities_extra_<slug>.py + tourism files.
import glob as _ce_glob, importlib as _ce_il
for _f in sorted(_ce_glob.glob(os.path.join(ROOT, "countries_extra_*.py"))):
    _m = _ce_il.import_module(os.path.splitext(os.path.basename(_f))[0])
    for _c in _m.COUNTRIES:
        if _c["slug"] not in ORDER:
            COUNTRIES.append(_c); ORDER.append(_c["slug"])
    PHOTOS.update(getattr(_m, "PHOTOS", {})); FLAGS.update(getattr(_m, "FLAGS", {}))

# Facebook Reel for the same video (cross-linking site <-> YouTube <-> Facebook)
FB_REELS = {
 "nuDbKJ2InZQ": "https://facebook.com/reel/1637383567383281/",
 "VSTgspQG7FU": "https://facebook.com/reel/1042060542258424/",
 "0pLEOj8tTSw": "https://facebook.com/reel/2379338302831559/",
 "Er_nYEDyAbQ": "https://facebook.com/reel/1021887433874074/",
 "OmTaDecbjsc": "https://facebook.com/reel/2436025913811194/",
 "TobYne_JgC8": "https://facebook.com/reel/931233069979732/",
 "r-kj1Q-RNIQ": "https://facebook.com/reel/1215900130765495/",
 "PgRAX3kZGZU": "https://facebook.com/reel/1629681748294959/",
 "7SGyj3ADTrQ": "https://facebook.com/reel/1518212770181491/",
 "3nxR9ZwF96s": "https://facebook.com/reel/1183283717986680/",
 "D-dzE7ru-B4": "https://facebook.com/reel/1189926800229339/",
 "Xpbkpb1Tjc8": "https://facebook.com/reel/1609660747600671/",
 "QFOfwc6tGeo": "https://facebook.com/reel/1133978449352736/",
}

COUNTRIES.append(dict(
    slug="uk", name="إنجلترا", flag="🏴󠁧󠁢󠁥󠁮󠁧󠁿",
    grad="linear-gradient(135deg,#0b1f3a 0%,#123a6d 55%,#8c1d2f 130%)",
    tagline="لندن والجامعات العريقة وفرص الشغل الماهرة",
    overview="بريطانيا عندها نظام هجرة بالنقاط بعد خروجها من الاتحاد الأوروبي. أهم الطرق: فيزا العامل الماهر (Skilled Worker) برعاية صاحب شغل، وفيزا الطالب، وفيزا الزيارة، وفيزا المبتكر المؤسس (Innovator Founder) لأصحاب المشاريع. كل المعلومات الرسمية على موقع GOV.UK.",
    places=["بيج بن ولندن", "عين لندن", "إدنبرة", "أكسفورد وكامبريدج", "ستونهنج", "منطقة البحيرات"],
    cost="لندن من أغلى مدن العالم في الإيجار، ومدن الشمال زي مانشستر وليدز أرخص بكتير. المرتبات عالية خصوصاً في التكنولوجيا والصحة والتمويل.",
    source_name="GOV.UK — الموقع الرسمي للحكومة البريطانية",
    source_url="https://www.gov.uk/browse/visas-immigration",
    videos=[],
    news=[("حد مرتب فيزا العامل الماهر ارتفع لـ 41,700 جنيه إسترليني سنوياً من يوليو 2025.", "/uk/work-visa/")],
    visas={
      "work-visa": dict(
        intro="فيزا العامل الماهر (Skilled Worker) هي الطريق الرئيسي للشغل في بريطانيا: لازم عرض شغل من صاحب شغل مرخص كراعٍ (Sponsor) وشهادة رعاية (Certificate of Sponsorship)، ومرتب لا يقل عن 41,700 جنيه إسترليني سنوياً أو المعدل المعتاد للمهنة أيهما أعلى (من يوليو 2025)، مع استثناءات لفئات معينة زي بعض وظائف الصحة والتعليم. وفيه فيزا الصحة والرعاية (Health and Care Worker) برسوم أقل للعاملين في القطاع الصحي.",
        who="للمهندسين والمبرمجين والأطباء والممرضين وأصحاب المهارات اللي عندهم عرض شغل من صاحب شغل بريطاني مرخص.",
        specs=["المدة: لحد 5 سنين في المرة الواحدة، قابلة للتجديد",
               "تقدر تجيب زوجتك وأولادك معاك كمرافقين",
               "بعد 5 سنين إقامة مؤهلة تقدر تقدّم على الإقامة الدائمة (ILR) بشروطها",
               "الشغل مرتبط بصاحب الشغل الراعي — تغيير الشغل محتاج رعاية جديدة"],
        req=["عرض شغل من صاحب شغل مرخص وشهادة رعاية CoS",
             "مرتب لا يقل عن 41,700 جنيه إسترليني سنوياً أو معدل المهنة أيهما أعلى (مع استثناءات محددة)",
             "الوظيفة تكون على قائمة المهن المؤهلة وبمستوى مهارة مطلوب",
             "إثبات مستوى لغة إنجليزية مطلوب (غالباً B1 على الأقل)",
             "إثبات قدرة مالية للاستقرار أول فترة (1,270 جنيه إسترليني) لو صاحب الشغل مش هيغطيها"],
        docs=["جواز سفر ساري",
              "رقم شهادة الرعاية CoS من صاحب الشغل",
              "شهادة لغة إنجليزية معتمدة أو شهادة جامعية بالإنجليزي معترف بيها",
              "كشف حساب بنكي يثبت مبلغ الاستقرار لو مطلوب",
              "شهادة خلو من الدرن (TB) لو بلد إقامتك من الدول المطلوب منها",
              "شهادات المؤهلات وترجمتها المعتمدة لو مش بالإنجليزي"],
        steps=["تلاقي وظيفة عند صاحب شغل مرخص كراعٍ في بريطانيا",
               "صاحب الشغل يصدر لك شهادة الرعاية CoS",
               "تقدّم طلب الفيزا أونلاين على GOV.UK وتدفع الرسوم ورسم الصحة IHS",
               "تعمل البصمات في مركز التأشيرات في بلدك",
               "تستنى القرار، ولو اتوافق عليك تسافر وتستلم تصريح الإقامة"],
        fees="رسم التقديم من خارج بريطانيا بيبدأ من حوالي 819 جنيه إسترليني (لحد 3 سنين) + رسم الصحة IHS بقيمة 1,035 جنيه إسترليني عن كل سنة — راجع GOV.UK لآخر تحديث للرسوم.",
        time="غالباً حوالي 3 أسابيع من خارج بريطانيا لو الملف كامل، وممكن أسرع بخدمة الأولوية المدفوعة.",
        source_name="GOV.UK — فيزا العامل الماهر",
        source_url="https://www.gov.uk/skilled-worker-visa",
        videos=[]),
      "tourist-visa": dict(
        intro="فيزا الزيارة القياسية (Standard Visitor) للسياحة وزيارة الأهل وحضور مناسبات أو اجتماعات شغل قصيرة، وبتسمح بإقامة لحد 6 شهور في المرة الواحدة غالباً. بريطانيا مش في منطقة شنجن، ففيزا شنجن ما تدخّلكش بريطانيا — لازم فيزا بريطانية لوحدها.",
        who="لأي حد عايز يزور بريطانيا سياحة أو يزور أهله أو يحضر مؤتمر، ويرجع بلده بعد الزيارة.",
        specs=["المدة: لحد 6 شهور إقامة في الزيارة الواحدة غالباً",
               "فيه اختيارات أطول صلاحية: سنتين و5 و10 سنين برسوم أعلى",
               "ممنوع الشغل أو الدراسة الطويلة بفيزا الزيارة",
               "التقديم أونلاين والبصمات في مركز التأشيرات"],
        req=["جواز سفر ساري",
             "إثبات قدرة مالية على تكاليف الرحلة والإقامة",
             "إثبات روابط ببلدك: شغل، أسرة، ممتلكات — عشان تثبت إنك راجع",
             "خطة سفر واضحة وأماكن إقامة مقترحة",
             "تاريخ سفر سابق كويس بيساعد ملفك"],
        docs=["جواز سفر ساري وجوازاتك القديمة لو فيها فيز سابقة",
              "كشف حساب بنكي لآخر 6 شهور",
              "خطاب من جهة الشغل يثبت وظيفتك ومرتبك وإجازتك",
              "حجوزات طيران وفنادق مبدئية أو دعوة من مضيف",
              "أي مستندات تثبت روابطك ببلدك (عقد إيجار، ملكية، أسرة)"],
        steps=["تملأ طلب فيزا الزيارة أونلاين على GOV.UK",
               "تدفع رسوم الفيزا وتحجز معاد البصمات",
               "ترفع المستندات أونلاين أو تسلمها في مركز التأشيرات",
               "تعمل البصمات وتسلم جوازك",
               "تستنى القرار وتستلم جوازك بالفيزا"],
        fees="رسم فيزا الزيارة 6 شهور 135 جنيه إسترليني (من أبريل 2026) — راجع GOV.UK لآخر تحديث للرسوم.",
        time="غالباً حوالي 3 أسابيع بعد البصمات، وممكن أسرع بخدمة الأولوية.",
        source_name="GOV.UK — فيزا الزيارة القياسية",
        source_url="https://www.gov.uk/standard-visitor",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الطالب (Student Visa) للدراسة في جامعة أو كلية بريطانية مرخصة. لازم قبول رسمي ورقم تأكيد القبول CAS من الجامعة، وإثبات قدرة مالية على المصاريف والمعيشة. وبعد التخرج تقدر تقدّم على فيزا الخريج (Graduate Visa) للشغل أو البحث عن شغل في بريطانيا لفترة محددة.",
        who="للطلبة اللي اتقبلوا في جامعة أو كلية بريطانية مرخصة وعايزين يدرسوا بدوام كامل.",
        specs=["المدة: طول مدة الكورس + فترة إضافية قصيرة بعدها",
               "تقدر تشتغل بدوام جزئي أثناء الدراسة بشروط محددة",
               "بعد التخرج: فيزا خريج للبقاء والشغل فترة محددة حسب مؤهلك",
               "المرافقين مسموح بيهم في حالات محددة بس (دراسات عليا بحثية غالباً)"],
        req=["قبول رسمي ورقم CAS من مؤسسة تعليمية مرخصة",
             "إثبات قدرة مالية: المصاريف الدراسية + معيشة لحد 9 شهور (1,334 جنيه إسترليني شهرياً في لندن أو 1,023 خارجها)",
             "مستوى لغة إنجليزية مطلوب حسب الكورس والجامعة",
             "دفع رسم الفيزا ورسم الصحة IHS",
             "شهادة خلو من الدرن لو مطلوبة من بلدك"],
        docs=["جواز سفر ساري",
              "رقم CAS من الجامعة وخطاب القبول",
              "كشف حساب بنكي يثبت المبلغ المطلوب لمدة 28 يوم على الأقل",
              "شهادة لغة إنجليزية معتمدة لو مطلوبة",
              "شهادات المؤهلات السابقة وترجمتها",
              "شهادة خلو من الدرن TB لو مطلوبة"],
        steps=["تقدّم للجامعات (غالباً عن طريق UCAS للبكالوريوس) وتستلم القبول",
               "تدفع العربون المطلوب وتستلم رقم CAS",
               "تجهز إثبات القدرة المالية وتقدّم طلب الفيزا أونلاين",
               "تدفع الرسوم ورسم الصحة وتعمل البصمات",
               "تسافر وتسجل في الجامعة وتستلم تصريح الإقامة"],
        fees="رسم فيزا الطالب 558 جنيه إسترليني (من أبريل 2026) + رسم صحة 776 جنيه إسترليني عن كل سنة — راجع GOV.UK لآخر تحديث للرسوم.",
        time="غالباً حوالي 3 أسابيع من خارج بريطانيا، وقدم بدري قبل بداية الدراسة.",
        source_name="GOV.UK — فيزا الطالب",
        source_url="https://www.gov.uk/student-visa",
        videos=[]),
      "investment-visa": dict(
        intro="بريطانيا قفلت فيزا المستثمر (Tier 1 Investor) من فبراير 2022، فمفيش طريق لشراء الإقامة بالاستثمار السلبي. البديل الحالي هو فيزا المبتكر المؤسس (Innovator Founder) لرواد الأعمال اللي عندهم فكرة مشروع مبتكرة وقابلة للنمو، وبيحصلوا على اعتماد (Endorsement) من جهة معتمدة. وفيه فيزا المواهب العالمية (Global Talent) لأصحاب الإنجازات الاستثنائية.",
        who="لرواد الأعمال أصحاب الأفكار المبتكرة، وأصحاب الإنجازات الاستثنائية في مجالاتهم.",
        specs=["فيزا المبتكر المؤسس: إقامة أولية 3 سنين قابلة للتجديد والطريق للإقامة الدائمة بشروط",
               "لازم اعتماد رسمي للفكرة من جهة معتمدة قبل التقديم",
               "مفيش حد أدنى ثابت للاستثمار، لكن لازم تمويل كافي لتنفيذ المشروع",
               "فيزا المواهب العالمية من غير رعاية صاحب شغل"],
        req=["فكرة مشروع مبتكرة وقابلة للتطبيق والنمو في السوق البريطاني",
             "اعتماد (Endorsement) من جهة معتمدة في بريطانيا",
             "إثبات قدرة مالية للمعيشة والاستقرار",
             "مستوى لغة إنجليزية مطلوب (B2 غالباً)",
             "دور فعلي في إدارة المشروع اليومية"],
        docs=["جواز سفر ساري",
              "خطاب الاعتماد من الجهة المعتمدة",
              "خطة عمل مفصلة للمشروع",
              "كشف حساب بنكي يثبت القدرة المالية",
              "شهادة لغة إنجليزية معتمدة",
              "شهادة خلو من الدرن لو مطلوبة"],
        steps=["تجهز فكرة المشروع وخطة العمل",
               "تقدّم للجهات المعتمدة للحصول على الاعتماد",
               "بعد الاعتماد، تقدّم طلب الفيزا أونلاين على GOV.UK",
               "تدفع الرسوم ورسم الصحة وتعمل البصمات",
               "تسافر وتأسس مشروعك وتلتزم بمتابعات الجهة المعتمدة"],
        fees="رسم فيزا المبتكر المؤسس حوالي 1,274 جنيه إسترليني + رسم الصحة السنوي — راجع GOV.UK لآخر تحديث للرسوم.",
        time="الاعتماد نفسه بياخد وقت، وبعده قرار الفيزا غالباً في حوالي 3 أسابيع من خارج بريطانيا.",
        source_name="GOV.UK — فيزا المبتكر المؤسس",
        source_url="https://www.gov.uk/innovator-founder-visa",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="italy", name="إيطاليا", flag="🇮🇹",
    grad="linear-gradient(135deg,#0b1f3a 0%,#0a4d2e 55%,#8c1d2f 130%)",
    tagline="تاريخ وأكل وشمس البحر المتوسط",
    overview="إيطاليا عضو في منطقة شنجن والاتحاد الأوروبي. الطرق: تصريح شغل برعاية صاحب شغل ضمن حصص سنوية (Decreto Flussi)، وفيزا شنجن للسياحة، وفيزا دراسة، وفيزا مستثمر بحدود واضحة. الإجراءات أطول من دول تانية فلازم صبر وتجهيز كويس.",
    places=["الكولوسيوم في روما", "قنوات فينيسيا", "برج بيزا المائل", "ساحل أمالفي", "فلورنسا", "بحيرة كومو"],
    cost="المعيشة متوسطة أوروبياً: الشمال (ميلانو) أغلى، والجنوب أرخص بكتير. الإيجار في روما وميلانو هو أكبر بند.",
    source_name="وزارة الخارجية الإيطالية وبوابة التأشيرات الرسمية",
    source_url="https://vistoperitalia.esteri.it",
    videos=[],
    news=[("إيطاليا بتفتح حصص سنوية لتصاريح الشغل (Decreto Flussi) — التقديم بيكون في مواعيد محددة وبيخلص بسرعة.", "/italy/work-visa/")],
    visas={
      "work-visa": dict(
        intro="الشغل في إيطاليا لغير الأوروبيين بيكون غالباً ضمن الحصص السنوية اللي الحكومة بتعلنها (Decreto Flussi): صاحب الشغل الإيطالي يقدّم طلب تصريح عدم ممانعة (Nulla Osta) في مواعيد محددة، وبعد الموافقة العامل يقدّم على فيزا الشغل في السفارة. وفيه البطاقة الزرقاء الأوروبية لأصحاب المهارات العالية والمرتبات العالية خارج الحصص.",
        who="للعمال وأصحاب المهارات اللي عندهم صاحب شغل إيطالي مستعد يرعاهم ضمن الحصص، ولأصحاب المهارات العالية بالبطاقة الزرقاء.",
        specs=["تصريح إقامة مرتبط بعقد الشغل، قابل للتجديد",
               "الحصص السنوية محدودة والتقديم في أيام محددة (Click Day)",
               "البطاقة الزرقاء خارج الحصص لأصحاب المؤهلات والمرتبات العالية",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الطويلة بشروطها"],
        req=["صاحب شغل إيطالي يقدّم طلب Nulla Osta ضمن الحصة السنوية",
             "عقد شغل ومرتب متوافق مع الاتفاقيات الجماعية الإيطالية",
             "سكن مناسب في إيطاليا يثبته صاحب الشغل",
             "جواز سفر ساري ومستندات مترجمة ومصدقة حسب المطلوب",
             "للبطاقة الزرقاء: شهادة جامعية وعرض شغل بمرتب عالي مستوفي الحد المطلوب"],
        docs=["جواز سفر ساري",
              "تصريح عدم الممانعة Nulla Osta بعد صدوره",
              "عقد الشغل أو عرض الشغل الرسمي",
              "شهادات المؤهلات مترجمة ومصدقة لو مطلوبة",
              "صور شخصية واستمارة طلب الفيزا الوطنية",
              "إثبات سكن في إيطاليا"],
        steps=["تلاقي صاحب شغل إيطالي مستعد يرعاك",
               "صاحب الشغل يقدّم طلب الحصة في الموعد المعلن (Click Day)",
               "بعد صدور Nulla Osta، تقدّم على فيزا الشغل في السفارة الإيطالية",
               "تسافر إيطاليا وتوقّع عقد الإقامة وتقدّم على تصريح الإقامة خلال 8 أيام",
               "تستلم تصريح الإقامة وتبدأ الشغل رسمياً"],
        fees="رسوم الفيزا الوطنية حوالي 116 يورو غالباً، غير رسوم تصريح الإقامة — راجع السفارة الإيطالية لآخر تحديث للرسوم.",
        time="الإجراءات طويلة: من شهور لسنة أو أكتر حسب الحصص وسرعة المكاتب.",
        source_name="وزارة الداخلية الإيطالية وبوابة التأشيرات الرسمية",
        source_url="https://vistoperitalia.esteri.it",
        videos=[]),
      "tourist-visa": dict(
        intro="إيطاليا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو إيطاليا وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة الإيطالية أو مركز التأشيرات المعتمد.",
        who="لأي حد عايز يزور إيطاليا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=["المدة: لحد 90 يوم في أي 180 يوم في منطقة شنجن كلها",
               "دخول مرة واحدة أو مرات متعددة حسب قرار السفارة",
               "ممنوع الشغل بفيزا السياحة",
               "التقديم قبل السفر بـ 6 شهور كحد أقصى ويفضل قبلها بشهر على الأقل"],
        req=["جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة",
             "تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو",
             "حجوزات طيران وفنادق أو دعوة إقامة",
             "إثبات قدرة مالية على تكاليف الرحلة",
             "إثبات روابط ببلدك ونية الرجوع"],
        docs=["جواز سفر ساري وجوازات قديمة لو فيها فيز",
              "استمارة طلب فيزا شنجن وصورة شخصية",
              "كشف حساب بنكي لآخر 3-6 شهور",
              "خطاب من جهة الشغل وإثبات إجازة",
              "حجوزات الطيران والفنادق وتأمين السفر"],
        steps=["تحجز معاد في السفارة الإيطالية أو مركز التأشيرات المعتمد",
               "تجهز المستندات وتملأ الاستمارة",
               "تحضر المعاد وتدفع الرسوم وتعمل البصمات",
               "تستنى القرار — غالباً خلال 15 يوم وممكن يوصل 45 يوم",
               "تستلم جوازك بالفيزا وتسافر"],
        fees="رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لـ12 سنة، غير رسوم مركز التأشيرات.",
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم الصيف.",
        source_name="وزارة الخارجية الإيطالية — بوابة التأشيرات",
        source_url="https://vistoperitalia.esteri.it",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الدراسة الإيطالية للدراسة في جامعة إيطالية معترف بيها. التقديم للجامعات بيكون غالباً عن طريق بوابة Universitaly، وبعد القبول بتقدّم على فيزا وطنية طويلة الأجل في السفارة. فيه برامج كتير بالإنجليزي خصوصاً في الماجستير، والمصاريف الدراسية في الجامعات الحكومية معقولة مقارنة بدول تانية.",
        who="للطلبة اللي اتقبلوا في جامعة إيطالية وعايزين يدرسوا بكالوريوس أو ماجستير أو دكتوراه.",
        specs=["تصريح إقامة للدراسة قابل للتجديد سنوياً مع التقدم الدراسي",
               "تقدر تشتغل بدوام جزئي لحد 20 ساعة أسبوعياً بشروط",
               "بعد التخرج ممكن تحويل الإقامة لشغل بشروط وحصص",
               "المصاريف في الجامعات الحكومية حسب دخل الأسرة غالباً"],
        req=["قبول رسمي من جامعة إيطالية عن طريق Universitaly",
             "إثبات قدرة مالية على المعيشة (حوالي 6,000 يورو في السنة كحد أدنى تقريبي — تأكد من الرقم الحالي)",
             "تأمين صحي ساري في إيطاليا",
             "شهاداتك مترجمة ومصدقة ومعادلة لو مطلوبة",
             "سكن مؤكد في إيطاليا"],
        docs=["جواز سفر ساري",
              "خطاب القبول وملخص Universitaly",
              "كشف حساب بنكي يثبت القدرة المالية",
              "تأمين صحي",
              "شهادات المؤهلات مترجمة ومصدقة",
              "إثبات سكن في إيطاليا"],
        steps=["تقدّم للجامعات على Universitaly وتستلم القبول",
               "تجهز المستندات المالية والشهادات المصدقة",
               "تحجز معاد في السفارة الإيطالية وتقدّم طلب فيزا الدراسة",
               "تسافر وتقدّم على تصريح الإقامة خلال 8 أيام من الوصول",
               "تسجل في الجامعة وتبدأ الدراسة"],
        fees="رسوم الفيزا الوطنية حوالي 50 يورو لفيزا الدراسة غالباً، غير رسوم تصريح الإقامة — راجع السفارة لآخر تحديث للرسوم.",
        time="ابدأ التقديم للجامعات بدري، وإجراءات السفارة ممكن تاخد أسابيع لشهور.",
        source_name="وزارة الخارجية الإيطالية وبوابة Universitaly",
        source_url="https://vistoperitalia.esteri.it",
        videos=[]),
      "investment-visa": dict(
        intro="فيزا المستثمر الإيطالية (Investor Visa) بتدي إقامة سنتين قابلة للتجديد 3 سنين مقابل استثمار في إيطاليا: 250,000 يورو في شركة ناشئة مبتكرة، أو 500,000 يورو في شركة إيطالية، أو مليون يورو تبرع لمشروعات عامة، أو 2 مليون يورو سندات حكومية. التقديم أونلاين الأول للحصول على تصريح عدم ممانعة، وبعدين الفيزا من السفارة، والاستثمار بيتنفذ بعد الوصول خلال مهلة محددة.",
        who="للمستثمرين اللي عايزين إقامة في إيطاليا وأوروبا مقابل استثمار حقيقي في الاقتصاد الإيطالي.",
        specs=["إقامة أولية سنتين قابلة للتجديد 3 سنين",
               "تقدر تجيب أسرتك معاك",
               "مفيش حد أدنى لأيام التواجد مطلوب للحفاظ على التصريح بنفس شروط الإقامة العادية",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الطويلة بشروطها"],
        req=["استثمار بالمبلغ المطلوب حسب الفئة اللي تختارها",
             "إثبات مصدر الأموال بشكل قانوني وموثق",
             "الأموال تكون متاحة وقابلة للتحويل لإيطاليا",
             "عدم وجود سوابق جنائية",
             "تنفيذ الاستثمار خلال 3 شهور من الوصول لإيطاليا"],
        docs=["جواز سفر ساري",
              "مستندات مصدر الأموال وكشوف حساب بنكية",
              "إثبات توفر مبلغ الاستثمار",
              "شهادة حسن سير وسلوك",
              "استمارة طلب تصريح عدم الممانعة أونلاين",
              "تأمين صحي وسكن في إيطاليا عند التقديم على الإقامة"],
        steps=["تختار فئة الاستثمار وتجهز ملف مصدر الأموال",
               "تقدّم طلب تصريح عدم الممانعة أونلاين على بوابة فيزا المستثمر",
               "بعد الموافقة، تقدّم على الفيزا في السفارة الإيطالية",
               "تسافر وتنفذ الاستثمار خلال 3 شهور",
               "تستلم تصريح الإقامة وتجدده بعد سنتين"],
        fees="مبلغ الاستثمار من 250,000 يورو حسب الفئة، غير رسوم الفيزا والإقامة — راجع البوابة الرسمية لآخر تحديث.",
        time="تصريح عدم الممانعة غالباً بيطلع في حوالي شهر لو الملف كامل.",
        source_name="وزارة الشركات والصناعة الإيطالية — بوابة فيزا المستثمر",
        source_url="https://investorvisa.mise.gov.it",
        videos=[]),
    }))

SCHENGEN_SPECS = ["المدة: لحد 90 يوم في أي 180 يوم في منطقة شنجن كلها",
                  "دخول مرة واحدة أو مرات متعددة حسب قرار السفارة",
                  "ممنوع الشغل بفيزا السياحة",
                  "التقديم قبل السفر بـ 6 شهور كحد أقصى ويفضل قبلها بشهر على الأقل"]
SCHENGEN_REQ = ["جواز سفر ساري 3 شهور على الأقل بعد نهاية الرحلة",
                "تأمين سفر طبي بتغطية لا تقل عن 30,000 يورو ساري في كل دول شنجن",
                "حجوزات طيران وفنادق أو دعوة إقامة",
                "إثبات قدرة مالية على تكاليف الرحلة (كشف حساب بنكي)",
                "إثبات روابط ببلدك: شغل، أسرة، ممتلكات — عشان تثبت إنك راجع"]
SCHENGEN_DOCS = ["جواز سفر ساري وجوازات قديمة لو فيها فيز سابقة",
                 "استمارة طلب فيزا شنجن وصورة شخصية حديثة",
                 "كشف حساب بنكي لآخر 3-6 شهور",
                 "خطاب من جهة الشغل يثبت وظيفتك ومرتبك وإجازتك",
                 "حجوزات الطيران والفنادق وتأمين السفر الطبي"]
SCHENGEN_STEPS = ["تحجز معاد في سفارة وجهتك الأساسية أو مركز التأشيرات المعتمد",
                  "تجهز المستندات وتملأ استمارة فيزا شنجن",
                  "تحضر المعاد وتدفع الرسوم وتعمل البصمات",
                  "تستنى القرار — غالباً خلال 15 يوم وممكن يوصل 45 يوم",
                  "تستلم جوازك بالفيزا وتسافر"]
SCHENGEN_FEES = "رسم فيزا شنجن 90 يورو للبالغين و45 يورو للأطفال من 6 لـ12 سنة، غير رسوم مركز التأشيرات لو قدمت عن طريقه."

COUNTRIES.append(dict(
    slug="spain", name="إسبانيا", flag="🇪🇸",
    grad="linear-gradient(135deg,#0b1f3a 0%,#7a1f1f 55%,#c8860b 130%)",
    tagline="شمس وبحر وحياة أوروبية بأسعار معقولة",
    overview="إسبانيا عضو في منطقة شنجن والاتحاد الأوروبي، ومن أكتر دول أوروبا جذباً للعيش بسبب المناخ وتكلفة المعيشة المعقولة. الطرق: تصريح شغل برعاية صاحب شغل، فيزا شنجن للسياحة، فيزا دراسة، وطرق إقامة لرواد الأعمال وأصحاب المهارات العالية. ملحوظة مهمة: الفيزا الذهبية الإسبانية اتلغت نهائياً من أبريل 2025.",
    places=["ساغرادا فاميليا في برشلونة", "قصر الحمراء في غرناطة", "مدريد", "إشبيلية", "جزر البليار", "سانتياغو دي كومبوستيلا"],
    cost="من أرخص دول أوروبا الغربية في المعيشة، خصوصاً بره مدريد وبرشلونة. الإيجار هو أكبر بند وبيزيد في المدن الكبيرة.",
    source_name="وزارة الخارجية الإسبانية وبوابة الهجرة الرسمية",
    source_url="https://www.exteriores.gob.es",
    videos=[],
    news=[("إسبانيا ألغت الفيزا الذهبية نهائياً من 3 أبريل 2025 — مفيش إقامة مقابل شراء عقار بعد كده.", "/spain/investment-visa/")],
    visas={
      "work-visa": dict(
        intro="الشغل في إسبانيا لغير الأوروبيين بيكون غالباً بتصريح إقامة وشغل برعاية صاحب شغل إسباني، وده بيخضع لوضع سوق العمل وقائمة المهن صعبة التغطية. وفيه طرق أسرع لأصحاب المهارات العالية (Profesional Altamente Cualificado) ورواد الأعمال والباحثين عن طريق وحدة الشركات الكبيرة UGE، بمرتبات وشروط محددة.",
        who="لأصحاب المهارات اللي عندهم عرض شغل في إسبانيا، خصوصاً في التكنولوجيا والصحة والهندسة.",
        specs=["تصريح إقامة وشغل أولي غالباً 4 سنين في طرق UGE، وسنة في الطريق العادي",
               "تقدر تجيب أسرتك معاك بشروط كل طريق",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الطويلة",
               "طرق UGE بتتعالج أسرع بكتير من الطريق العادي"],
        req=["عرض شغل من صاحب شغل إسباني ومرتب متوافق مع الاتفاقيات",
             "لأصحاب المهارات العالية: شهادة جامعية أو خبرة مهنية عالية ومرتب مستوفي الحد المطلوب",
             "عدم وجود سوابق جنائية في آخر 5 سنين",
             "تأمين صحي أو تسجيل في الضمان الاجتماعي عن طريق الشغل",
             "جواز سفر ساري ومستندات مترجمة ومصدقة (أبوستيل)"],
        docs=["جواز سفر ساري",
              "عقد أو عرض الشغل الرسمي",
              "شهادات المؤهلات مترجمة ومصدقة",
              "شهادة حسن سير وسلوك مصدقة",
              "شهادة طبية",
              "إثباتات صاحب الشغل المطلوبة للتصريح"],
        steps=["تلاقي عرض شغل في إسبانيا وتتفق على العقد",
               "صاحب الشغل يقدّم طلب تصريح الشغل والإقامة في إسبانيا",
               "بعد الموافقة، تقدّم على الفيزا في السفارة الإسبانية في بلدك",
               "تسافر وتسجل في الضمان الاجتماعي وتستلم بطاقة الإقامة TIE",
               "تبدأ الشغل رسمياً وتجدد التصريح حسب الطريق"],
        fees="رسوم الفيزا الوطنية والتصاريح بتتحدث دورياً — راجع السفارة الإسبانية لآخر تحديث للرسوم.",
        time="طرق UGE غالباً بتخلص في أسابيع، والطريق العادي بياخد شهور.",
        source_name="وزارة الخارجية الإسبانية وبوابة الهجرة",
        source_url="https://www.exteriores.gob.es",
        videos=[]),
      "tourist-visa": dict(
        intro="إسبانيا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو إسبانيا وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة الإسبانية أو مركز التأشيرات المعتمد (BLS غالباً).",
        who="لأي حد عايز يزور إسبانيا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=SCHENGEN_SPECS, req=SCHENGEN_REQ, docs=SCHENGEN_DOCS, steps=SCHENGEN_STEPS,
        fees=SCHENGEN_FEES,
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم الصيف.",
        source_name="وزارة الخارجية الإسبانية — بوابة التأشيرات",
        source_url="https://www.exteriores.gob.es",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الدراسة الإسبانية للدراسة بدوام كامل في جامعة أو مؤسسة تعليمية معتمدة في إسبانيا. لازم قبول رسمي وإثبات قدرة مالية على المعيشة (مرتبطة بمؤشر IPREM) وتأمين صحي. بعد التخرج فيه إمكانية تصريح بحث عن شغل أو ريادة أعمال بشروط.",
        who="للطلبة اللي اتقبلوا في جامعة أو مؤسسة تعليمية إسبانية معتمدة.",
        specs=["إقامة للدراسة قابلة للتجديد سنوياً مع التقدم الدراسي",
               "تقدر تشتغل بدوام جزئي بشروط وتصريح مسبق",
               "بعد التخرج: تصريح بحث عن شغل لمدة سنة بشروط",
               "المصاريف في الجامعات الحكومية معقولة مقارنة بدول أوروبية تانية"],
        req=["قبول رسمي من مؤسسة تعليمية معتمدة للدراسة بدوام كامل",
             "إثبات قدرة مالية على المعيشة حسب مؤشر IPREM (100% للطالب + نسب إضافية للمرافقين)",
             "تأمين صحي شامل ساري في إسبانيا",
             "شهاداتك مترجمة ومصدقة ومعادلة لو مطلوبة",
             "شهادة طبية وحسن سير وسلوك للدراسة الطويلة"],
        docs=["جواز سفر ساري",
              "خطاب القبول من الجامعة وإثبات دفع المصاريف لو مطلوب",
              "كشف حساب بنكي يثبت القدرة المالية",
              "تأمين صحي شامل",
              "شهادات المؤهلات مترجمة ومصدقة",
              "شهادة طبية وشهادة حسن سير وسلوك"],
        steps=["تقدّم للجامعات وتستلم القبول الرسمي",
               "تجهز إثبات القدرة المالية والتأمين والمستندات المصدقة",
               "تحجز معاد في السفارة الإسبانية أو مركز التأشيرات وتقدّم طلب فيزا الدراسة",
               "تسافر وتستلم بطاقة الإقامة TIE",
               "تسجل في الجامعة وتبدأ الدراسة"],
        fees="رسوم الفيزا الوطنية بتتحدث دورياً — راجع السفارة الإسبانية لآخر تحديث للرسوم.",
        time="ابدأ بدري: معاد السفارة وإجراءاتها ممكن تاخد أسابيع لشهور في الموسم.",
        source_name="وزارة الخارجية الإسبانية وبوابة الهجرة",
        source_url="https://www.exteriores.gob.es",
        videos=[]),
      "investment-visa": dict(
        intro="تنبيه مهم: الفيزا الذهبية الإسبانية اتلغت نهائياً من 3 أبريل 2025 بقانون عضوي جديد — يعني شراء عقار أو الاستثمار السلبي ما بقاش بيدي إقامة في إسبانيا. الطرق الحالية لرواد الأعمال: تصريح رائد الأعمال (Emprendedor) لمشروع مبتكر له قيمة اقتصادية، وتصريح أصحاب المهارات العالية، وتصريح الإقامة غير الربحية (No Lucrativa) للي معاهم دخل ثابت من بره إسبانيا ومش هيشتغلوا فيها.",
        who="لرواد الأعمال أصحاب المشاريع المبتكرة، ولأصحاب الدخل الثابت اللي عايزين يعيشوا في إسبانيا من غير شغل محلي.",
        specs=["الفيزا الذهبية ملغية من 3 أبريل 2025 — احذر أي حد يبيعها لك",
               "تصريح رائد الأعمال: إقامة 3 سنين قابلة للتجديد لمشروع مبتكر معتمد",
               "الإقامة غير الربحية: سنة أولى قابلة للتجديد، من غير حق الشغل في إسبانيا",
               "تقدر تجيب أسرتك معاك بشروط كل تصريح"],
        req=["لرائد الأعمال: مشروع مبتكر له قيمة اقتصادية خاصة واعتماد من الجهة المختصة (ENISA)",
             "للإقامة غير الربحية: دخل ثابت من بره إسبانيا يغطي 400% من مؤشر IPREM للمتقدم + 100% لكل مرافق",
             "تأمين صحي شامل خاص في إسبانيا",
             "عدم وجود سوابق جنائية",
             "إثبات مصدر الدخل أو تمويل المشروع بشكل موثق"],
        docs=["جواز سفر ساري",
              "خطة عمل واعتماد المشروع (لرائد الأعمال) أو إثبات الدخل الثابت (لغير الربحية)",
              "كشوف حساب بنكية ومستندات مصدر الأموال",
              "تأمين صحي شامل",
              "شهادة حسن سير وسلوك وشهادة طبية مصدقتين",
              "استمارات طلب التصريح الرسمية"],
        steps=["تحدد الطريق المناسب: رائد أعمال ولا إقامة غير ربحية",
               "تجهز ملف المشروع أو إثبات الدخل والمستندات المصدقة",
               "تقدّم الطلب (رائد الأعمال من داخل إسبانيا أو بفيزا، وغير الربحية من السفارة)",
               "تستنى القرار وتسافر أو تستلم بطاقة الإقامة TIE",
               "تلتزم بشروط التصريح وتجدده في مواعيده"],
        fees="الرسوم بتتحدث دورياً — راجع السفارة الإسبانية وبوابة الهجرة لآخر تحديث للرسوم والمبالغ المطلوبة.",
        time="تصريح رائد الأعمال غالباً بيخلص في أسابيع، والإقامة غير الربحية بتاخد شهور من السفارة.",
        source_name="وزارة الخارجية الإسبانية وبوابة الهجرة الرسمية",
        source_url="https://www.exteriores.gob.es",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="netherlands", name="هولندا", flag="🇳🇱",
    grad="linear-gradient(135deg,#0b1f3a 0%,#7a3a0b 55%,#e07b1f 130%)",
    tagline="أمستردام والتكنولوجيا وبيئة أعمال عالمية",
    overview="هولندا من أقوى اقتصادات أوروبا ومركز عالمي للتكنولوجيا والتجارة. أهم الطرق: تصريح المهاجر عالي المهارة (Highly Skilled Migrant) برعاية صاحب شغل معتمد وحد مرتب شهري، وفيزا شنجن للسياحة، وتصريح دراسة، وفيزا الشركات الناشئة لرواد الأعمال.",
    places=["قنوات أمستردام", "متحف فان جوخ", "حقول التوليب في كيوكنهوف", "روتردام", "طواحين كيندردايك", "لاهاي"],
    cost="المعيشة غالية خصوصاً الإيجار في أمستردام، بس المرتبات عالية والخدمات ممتازة والمواصلات بالعجلة أسلوب حياة.",
    source_name="دائرة الهجرة والتجنيس الهولندية (IND)",
    source_url="https://ind.nl/en",
    videos=[],
    news=[("حد مرتب المهاجر عالي المهارة في هولندا لسنة 2026: 5,942 يورو شهرياً لمن فوق 30 سنة.", "/netherlands/work-visa/")],
    visas={
      "work-visa": dict(
        intro="تصريح المهاجر عالي المهارة (Highly Skilled Migrant) هو الطريق الرئيسي للشغل في هولندا: صاحب الشغل لازم يكون راعياً معتمداً عند دائرة الهجرة IND، ومرتبك الشهري الإجمالي لازم يستوفي الحد المطلوب حسب سنك — في 2026: 5,942 يورو لمن عمره 30 سنة أو أكتر، و4,357 يورو لمن تحت 30، وحد أقل لخريجي سنة البحث عن شغل. الحدود بتتحدث كل سنة.",
        who="للمهندسين والمبرمجين وأصحاب المهارات اللي عندهم عرض شغل من شركة هولندية معتمدة كراعٍ.",
        specs=["تصريح إقامة لمدة عقد الشغل لحد 5 سنين كحد أقصى",
               "تقدر تجيب زوجتك وأولادك معاك، وزوجتك تقدر تشتغل بحرية",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الدائمة بشروطها",
               "ميزة ضريبية 30% لبعض الوافدين بشروط محددة"],
        req=["عقد شغل مع صاحب شغل معتمد كراعٍ عند IND",
             "مرتب شهري إجمالي مستوفي الحد المطلوب حسب سنك (5,942 يورو فوق 30 سنة في 2026)",
             "المرتب يتحول لحسابك البنكي شهرياً ويكون متوافق مع السوق",
             "جواز سفر ساري",
             "فحص السل (TB) لو بلدك من الدول المطلوب منها بعد الوصول"],
        docs=["جواز سفر ساري (كل الصفحات)",
              "عقد الشغل الموقّع مع الراعي المعتمد",
              "السيرة الذاتية وشهادات المؤهلات",
              "شهادة ميلاد وحالة اجتماعية مصدقة لو هتجيب أسرتك",
              "استمارات طلب تصريح الإقامة عن طريق صاحب الشغل"],
        steps=["تلاقي وظيفة عند شركة معتمدة كراعٍ عند IND",
               "صاحب الشغل يقدّم طلب تصريح الإقامة نيابة عنك",
               "تستنى قرار IND — غالباً خلال أسبوعين للرعاة المعتمدين",
               "تستلم فيزا الدخول MVV من السفارة لو مطلوبة لجنسيتك",
               "تسافر وتسجل في البلدية وتستلم بطاقة الإقامة"],
        fees="رسوم طلب التصريح بيدفعها صاحب الشغل غالباً وبتتحدث سنوياً — راجع موقع IND لآخر تحديث للرسوم والحدود.",
        time="من أسرع إجراءات أوروبا: القرار غالباً خلال أسبوعين لو الملف كامل.",
        source_name="دائرة الهجرة والتجنيس الهولندية (IND)",
        source_url="https://ind.nl/en",
        videos=[]),
      "tourist-visa": dict(
        intro="هولندا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو هولندا وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة الهولندية أو مركز التأشيرات المعتمد (VFS غالباً).",
        who="لأي حد عايز يزور هولندا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=SCHENGEN_SPECS, req=SCHENGEN_REQ, docs=SCHENGEN_DOCS, steps=SCHENGEN_STEPS,
        fees=SCHENGEN_FEES,
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم التوليب والصيف.",
        source_name="حكومة هولندا — بوابة التأشيرات الرسمية",
        source_url="https://www.netherlandsworldwide.nl/visa-the-netherlands",
        videos=[]),
      "study-visa": dict(
        intro="تصريح إقامة الدراسة في هولندا للدراسة بدوام كامل في جامعة هولندية معتمدة، والجامعة نفسها هي اللي بتقدّم طلب التصريح نيابة عنك كراعٍ معتمد. هولندا عندها برامج كتير جداً بالإنجليزي، وبعد التخرج فيه سنة بحث عن شغل (Orientation Year) للخريجين.",
        who="للطلبة اللي اتقبلوا في جامعة هولندية معتمدة وعايزين يدرسوا بدوام كامل.",
        specs=["تصريح إقامة لمدة الدراسة",
               "تقدر تشتغل بدوام جزئي بشروط وتصريح شغل من صاحب الشغل",
               "بعد التخرج: سنة بحث عن شغل (Orientation Year) بشروط",
               "برامج إنجليزية كتير في البكالوريوس والماجستير"],
        req=["قبول رسمي من جامعة هولندية معتمدة",
             "إثبات قدرة مالية على المعيشة بالمبلغ اللي بتحدده IND سنوياً",
             "دفع المصاريف الدراسية أو إثبات القدرة على دفعها",
             "تأمين صحي ساري",
             "مستوى لغة مطلوب حسب البرنامج (إنجليزي غالباً)"],
        docs=["جواز سفر ساري",
              "خطاب القبول من الجامعة",
              "إثبات القدرة المالية (كشف حساب أو منحة)",
              "شهادات المؤهلات وشهادة اللغة",
              "شهادة ميلاد مصدقة لو مطلوبة للتسجيل"],
        steps=["تقدّم للجامعات وتستلم القبول",
               "الجامعة تقدّم طلب تصريح الإقامة نيابة عنك عند IND",
               "تحوّل مبلغ إثبات القدرة المالية لو الجامعة طلبته",
               "تستلم فيزا الدخول MVV من السفارة لو مطلوبة لجنسيتك",
               "تسافر وتسجل في البلدية والجامعة وتستلم بطاقة الإقامة"],
        fees="رسوم التصريح والمصاريف الدراسية بتختلف حسب الجامعة — راجع موقع IND والجامعة لآخر تحديث.",
        time="ابدأ التقديم للجامعات قبلها بسنة تقريباً، وإجراءات التصريح غالباً أسابيع.",
        source_name="دائرة الهجرة والتجنيس الهولندية (IND)",
        source_url="https://ind.nl/en",
        videos=[]),
      "investment-visa": dict(
        intro="هولندا ما عندهاش فيزا ذهبية للاستثمار السلبي. الطريق لرواد الأعمال هو فيزا الشركات الناشئة (Startup Visa): تصريح إقامة سنة واحدة لتأسيس مشروع مبتكر بالتعاون مع ميسّر أعمال معتمد (Facilitator) في هولندا، وبعدها ممكن الانتقال لتصريح عمل حر بنظام نقاط. وفيه تصريح العمل الحر العادي بتقييم مصلحة اقتصادية هولندية.",
        who="لرواد الأعمال أصحاب الأفكار المبتكرة اللي عايزين يبنوا شركتهم الناشئة في هولندا.",
        specs=["فيزا الشركات الناشئة: إقامة سنة واحدة قابلة للانتقال لتصريح عمل حر",
               "لازم ميسّر أعمال معتمد يرافقك في أول سنة",
               "تمتلك 25% على الأقل من رأس مال الشركة",
               "تقدر تجيب أسرتك معاك بشروط"],
        req=["فكرة مشروع مبتكرة (منتج أو خدمة أو طريقة عمل جديدة)",
             "اتفاق مع ميسّر أعمال معتمد في هولندا",
             "خطة عمل خطوة بخطوة لدخول السوق الهولندي",
             "تسجيل الشركة في غرفة التجارة الهولندية KVK",
             "إثبات قدرة مالية على المعيشة من غير اعتماد على الدعم العام"],
        docs=["جواز سفر ساري",
              "خطة العمل المفصلة",
              "عقد أو اتفاق الميسّر المعتمد",
              "إثبات تسجيل الشركة أو خطوات التسجيل",
              "كشف حساب بنكي يثبت القدرة المالية"],
        steps=["تجهز فكرة المشروع وخطة العمل",
               "تلاقي ميسّر أعمال معتمد وتتفق معاه",
               "تقدّم طلب فيزا الشركات الناشئة عند IND",
               "تستنى القرار — IND بتستهدف الرد خلال 90 يوم",
               "تسافر وتسجل شركتك وتبدأ التنفيذ مع الميسّر"],
        fees="رسوم الطلب بتتحدث سنوياً — راجع موقع IND لآخر تحديث للرسوم.",
        time="قرار IND غالباً خلال 90 يوم من اكتمال الطلب.",
        source_name="دائرة الهجرة والتجنيس الهولندية (IND)",
        source_url="https://ind.nl/en",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="portugal", name="البرتغال", flag="🇵🇹",
    grad="linear-gradient(135deg,#0b1f3a 0%,#0a4d2e 55%,#8c1d2f 130%)",
    tagline="لشبونة والشمس وأشهر فيزا ذهبية في أوروبا",
    overview="البرتغال عضو في منطقة شنجن والاتحاد الأوروبي، ومشهورة بالفيزا الذهبية للاستثمار وبتكلفة معيشة معقولة ومناخ جميل. الطرق: تصريح شغل، فيزا شنجن للسياحة، فيزا دراسة، وفيزا ذهبية (ARI) عن طريق صناديق استثمار أو دعم ثقافي — شراء العقار ما بقاش مؤهل من أكتوبر 2023.",
    places=["حي ألفاما في لشبونة", "بورتو ونهر دورو", "سينترا", "جزر الأزور", "ماديرا", "شواطئ الغارف"],
    cost="من أرخص دول أوروبا الغربية، بس لشبونة وبورتو الإيجارات فيهم زادت جداً. المدن الأصغر أرخص بكتير.",
    source_name="وكالة الهجرة البرتغالية (AIMA)",
    source_url="https://aima.gov.pt",
    videos=[],
    news=[("الفيزا الذهبية البرتغالية لسه شغالة عن طريق صناديق الاستثمار 500,000 يورو — العقار اتشال من أكتوبر 2023.", "/portugal/investment-visa/")],
    visas={
      "work-visa": dict(
        intro="الشغل في البرتغال بيكون بتصريح إقامة للعمل برعاية صاحب شغل برتغالي، وفيه طرق أسرع لأصحاب المهارات العالية والتكنولوجيا. البرتغال عندها طلب في التكنولوجيا والسياحة والصحة والخدمات، ولشبونة بقت مركز شركات ناشئة مهم في أوروبا.",
        who="لأصحاب المهارات اللي عندهم عرض شغل في البرتغال، خصوصاً في التكنولوجيا والخدمات.",
        specs=["تصريح إقامة للعمل قابل للتجديد",
               "تقدر تجيب أسرتك معاك بشروط لم الشمل",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الدائمة",
               "الجنسية البرتغالية بشروطها بعد سنوات إقامة قانونية"],
        req=["عرض أو عقد شغل من صاحب شغل برتغالي",
             "مرتب متوافق مع الحد الأدنى والاتفاقيات في البرتغال",
             "عدم وجود سوابق جنائية",
             "تأمين صحي أو تسجيل في النظام الصحي عن طريق الشغل",
             "جواز سفر ساري ومستندات مترجمة ومصدقة"],
        docs=["جواز سفر ساري",
              "عقد أو عرض الشغل الرسمي",
              "شهادة حسن سير وسلوك مصدقة",
              "شهادات المؤهلات مترجمة لو مطلوبة",
              "إثبات سكن في البرتغال",
              "استمارة طلب الفيزا الوطنية"],
        steps=["تلاقي عرض شغل في البرتغال وتتفق على العقد",
               "تقدّم على فيزا الإقامة للعمل في السفارة البرتغالية",
               "تسافر وتسجل في الضمان الاجتماعي والضرائب",
               "تقدّم على تصريح الإقامة عند AIMA وتعمل البصمات",
               "تستلم بطاقة الإقامة وتبدأ الشغل رسمياً"],
        fees="رسوم الفيزا وتصريح الإقامة بتتحدث دورياً — راجع السفارة البرتغالية وAIMA لآخر تحديث للرسوم.",
        time="الإجراءات ممكن تاخد شهور — البرتغال عندها ضغط طلبات، فابدأ بدري وجهز ملف كامل.",
        source_name="وكالة الهجرة البرتغالية (AIMA)",
        source_url="https://aima.gov.pt",
        videos=[]),
      "tourist-visa": dict(
        intro="البرتغال عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو البرتغال وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة البرتغالية أو مركز التأشيرات المعتمد.",
        who="لأي حد عايز يزور البرتغال وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=SCHENGEN_SPECS, req=SCHENGEN_REQ, docs=SCHENGEN_DOCS, steps=SCHENGEN_STEPS,
        fees=SCHENGEN_FEES,
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم الصيف.",
        source_name="وزارة الخارجية البرتغالية — بوابة التأشيرات",
        source_url="https://vistos.mne.gov.pt",
        videos=[]),
      "study-visa": dict(
        intro="فيزا الدراسة البرتغالية للدراسة بدوام كامل في جامعة أو مؤسسة تعليمية معتمدة في البرتغال. المصاريف الدراسية معقولة مقارنة بدول أوروبية تانية، وفيه برامج بالإنجليزي خصوصاً في الماجستير وإدارة الأعمال.",
        who="للطلبة اللي اتقبلوا في جامعة أو مؤسسة تعليمية برتغالية معتمدة.",
        specs=["تصريح إقامة للدراسة قابل للتجديد سنوياً مع التقدم الدراسي",
               "تقدر تشتغل بدوام جزئي بشروط وإخطار الجهات المختصة",
               "بعد التخرج ممكن تحويل الإقامة لشغل بشروط",
               "مصاريف دراسية معقولة في الجامعات الحكومية"],
        req=["قبول رسمي من مؤسسة تعليمية معتمدة للدراسة بدوام كامل",
             "إثبات قدرة مالية على المعيشة والمصاريف الدراسية",
             "تأمين صحي ساري في البرتغال",
             "شهاداتك مترجمة ومصدقة ومعادلة لو مطلوبة",
             "سكن مؤكد في البرتغال"],
        docs=["جواز سفر ساري",
              "خطاب القبول من الجامعة وإثبات دفع المصاريف لو مطلوب",
              "كشف حساب بنكي يثبت القدرة المالية",
              "تأمين صحي",
              "شهادات المؤهلات مترجمة ومصدقة",
              "شهادة حسن سير وسلوك"],
        steps=["تقدّم للجامعات وتستلم القبول الرسمي",
               "تجهز إثبات القدرة المالية والمستندات المصدقة",
               "تقدّم طلب فيزا الدراسة في السفارة البرتغالية",
               "تسافر وتقدّم على تصريح الإقامة عند AIMA",
               "تسجل في الجامعة وتبدأ الدراسة"],
        fees="رسوم الفيزا وتصريح الإقامة بتتحدث دورياً — راجع السفارة البرتغالية لآخر تحديث للرسوم.",
        time="ابدأ بدري: إجراءات السفارة وAIMA ممكن تاخد شهور.",
        source_name="وكالة الهجرة البرتغالية (AIMA)",
        source_url="https://aima.gov.pt",
        videos=[]),
      "investment-visa": dict(
        intro="الفيزا الذهبية البرتغالية (ARI) لسه شغالة، لكن شراء العقار اتشال من الطرق المؤهلة من أكتوبر 2023. الطرق الحالية: استثمار 500,000 يورو على الأقل في صندوق استثمار برتغالي غير عقاري (مدة 5 سنين على الأقل و60% منه في شركات برتغالية)، أو 250,000 يورو دعم للتراث والثقافة، أو تأسيس شركة وتشغيل عمال. الإقامة بتتجدد وبتحتاج تواجد بسيط في البرتغال (7 أيام في أول سنة).",
        who="للمستثمرين اللي عايزين إقامة أوروبية في البرتغال من غير ما يعيشوا فيها طول السنة.",
        specs=["تصريح إقامة سنتين قابل للتجديد",
               "تواجد مطلوب بسيط: 7 أيام في أول سنة و14 يوم كل سنتين تجديد",
               "تقدر تجيب أسرتك معاك وتتنقل في منطقة شنجن",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الدائمة بشروطها"],
        req=["استثمار مؤهل: 500,000 يورو في صندوق غير عقاري، أو 250,000 يورو دعم ثقافي، أو شركة وتشغيل",
             "إثبات مصدر الأموال بشكل قانوني وموثق",
             "فتح حساب بنكي ورقم ضريبي في البرتغال",
             "عدم وجود سوابق جنائية",
             "الحفاظ على الاستثمار طول فترة التصريح"],
        docs=["جواز سفر ساري",
              "مستندات الاستثمار وإثبات تحويل الأموال",
              "مستندات مصدر الأموال وكشوف حساب",
              "شهادة حسن سير وسلوك مصدقة",
              "رقم ضريبي برتغالي وحساب بنكي",
              "تأمين صحي وإثبات عنوان"],
        steps=["تختار طريق الاستثمار وتجهز ملف مصدر الأموال مع محامي",
               "تفتح حساب بنكي ورقم ضريبي وتنفذ الاستثمار",
               "تقدّم طلب الفيزا الذهبية أونلاين عند AIMA",
               "تعمل البصمات في البرتغال وتستنى الموافقة",
               "تستلم بطاقة الإقامة وتجددها في مواعيدها"],
        fees="مبلغ الاستثمار من 250,000 يورو حسب الطريق، غير رسوم AIMA الحكومية — راجع الموقع الرسمي لآخر تحديث.",
        time="البرتغال عندها تراكم طلبات — المعالجة ممكن تاخد سنة أو أكتر، فخطط على مهلك.",
        source_name="وكالة الهجرة البرتغالية (AIMA)",
        source_url="https://aima.gov.pt",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="slovenia", name="سلوفينيا", flag="🇸🇮",
    grad="linear-gradient(135deg,#0b1f3a 0%,#123a6d 55%,#0e7c7b 130%)",
    tagline="بحيرة بليد وطبيعة خضراء في قلب أوروبا",
    overview="سلوفينيا دولة صغيرة في قلب أوروبا، عضو في الاتحاد الأوروبي ومنطقة شنجن، ومشهورة بطبيعتها الخضراء وبحيرة بليد. الطرق: تصريح شغل وإقامة موحد برعاية صاحب شغل، فيزا شنجن للسياحة، تصريح دراسة، وتصريح عمل حر لأصحاب المشاريع.",
    places=["بحيرة بليد", "ليوبليانا العاصمة", "كهوف بوستوينا", "جبال الألب الجوليانية", "بيران على البحر", "وادي سوتشا"],
    cost="المعيشة أرخص من دول أوروبا الغربية، وليوبليانا أغلى مدينة فيها. الإيجار معقول مقارنة بالعواصم الكبيرة.",
    source_name="وزارة الخارجية السلوفينية وبوابة الحكومة الرسمية",
    source_url="https://www.gov.si/en",
    videos=[],
    news=[],
    visas={
      "work-visa": dict(
        intro="الشغل في سلوفينيا بيكون بتصريح موحد للإقامة والشغل (Single Permit) بيقدّمه صاحب الشغل السلوفيني، وبيخضع لفحص سوق العمل في أغلب الحالات. وفيه البطاقة الزرقاء الأوروبية لأصحاب المهارات العالية والمرتبات العالية. سلوفينيا عندها طلب في الصناعة والصحة وتكنولوجيا المعلومات والنقل.",
        who="لأصحاب المهارات والعمال اللي عندهم عرض شغل من صاحب شغل سلوفيني.",
        specs=["تصريح موحد للإقامة والشغل قابل للتجديد",
               "تقدر تجيب أسرتك معاك بشروط لم الشمل",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الطويلة بشروطها",
               "عضوية شنجن بتسمح بالتنقل القصير في أوروبا"],
        req=["عرض أو عقد شغل من صاحب شغل سلوفيني",
             "مرتب متوافق مع الحد الأدنى والاتفاقيات في سلوفينيا",
             "مؤهلات مناسبة للوظيفة ومعترف بيها لو المهنة منظمة",
             "عدم وجود سوابق جنائية",
             "تأمين صحي وسكن مناسب"],
        docs=["جواز سفر ساري",
              "عقد أو عرض الشغل الرسمي",
              "شهادات المؤهلات مترجمة ومصدقة لو مطلوبة",
              "شهادة حسن سير وسلوك",
              "إثبات سكن في سلوفينيا",
              "استمارة طلب التصريح الموحد"],
        steps=["تلاقي عرض شغل في سلوفينيا وتتفق على العقد",
               "صاحب الشغل يقدّم طلب التصريح الموحد للجهات المختصة",
               "بعد الموافقة، تقدّم على فيزا الدخول في السفارة السلوفينية لو مطلوبة",
               "تسافر وتسجل عنوانك وتستلم بطاقة الإقامة",
               "تبدأ الشغل رسمياً وتجدد التصريح في مواعيده"],
        fees="رسوم التصريح والفيزا بتتحدث دورياً — راجع السفارة السلوفينية لآخر تحديث للرسوم.",
        time="الإجراءات غالباً بتاخد من شهرين لأربعة حسب اكتمال الملف.",
        source_name="حكومة سلوفينيا — بوابة gov.si الرسمية",
        source_url="https://www.gov.si/en",
        videos=[]),
      "tourist-visa": dict(
        intro="سلوفينيا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو سلوفينيا وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة السلوفينية أو مركز التأشيرات المعتمد.",
        who="لأي حد عايز يزور سلوفينيا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=SCHENGEN_SPECS, req=SCHENGEN_REQ, docs=SCHENGEN_DOCS, steps=SCHENGEN_STEPS,
        fees=SCHENGEN_FEES,
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم الصيف.",
        source_name="وزارة الخارجية السلوفينية — بوابة التأشيرات",
        source_url="https://www.gov.si/en",
        videos=[]),
      "study-visa": dict(
        intro="تصريح إقامة الدراسة في سلوفينيا للدراسة بدوام كامل في جامعة أو مؤسسة تعليمية معترف بيها. المصاريف الدراسية معقولة، وفيه برامج بالإنجليزي خصوصاً في الماجستير، وليوبليانا مدينة جامعية حيوية وآمنة.",
        who="للطلبة اللي اتقبلوا في جامعة أو مؤسسة تعليمية سلوفينية معترف بيها.",
        specs=["تصريح إقامة للدراسة قابل للتجديد سنوياً مع التقدم الدراسي",
               "تقدر تشتغل بدوام جزئي عن طريق خدمة الطلبة بشروط",
               "بعد التخرج ممكن تحويل الإقامة لشغل بشروط",
               "مصاريف دراسية معقولة مقارنة بدول أوروبية تانية"],
        req=["قبول رسمي من مؤسسة تعليمية معترف بيها للدراسة بدوام كامل",
             "إثبات قدرة مالية على المعيشة والمصاريف الدراسية",
             "تأمين صحي ساري في سلوفينيا",
             "شهاداتك مترجمة ومصدقة ومعادلة لو مطلوبة",
             "سكن مؤكد في سلوفينيا"],
        docs=["جواز سفر ساري",
              "خطاب القبول من الجامعة",
              "كشف حساب بنكي يثبت القدرة المالية",
              "تأمين صحي",
              "شهادات المؤهلات مترجمة ومصدقة",
              "شهادة حسن سير وسلوك"],
        steps=["تقدّم للجامعات وتستلم القبول الرسمي",
               "تجهز إثبات القدرة المالية والمستندات المصدقة",
               "تقدّم طلب تصريح إقامة الدراسة في السفارة السلوفينية",
               "تسافر وتسجل عنوانك وتستلم بطاقة الإقامة",
               "تسجل في الجامعة وتبدأ الدراسة"],
        fees="رسوم التصريح والمصاريف الدراسية بتختلف حسب الجامعة — راجع السفارة والجامعة لآخر تحديث.",
        time="ابدأ بدري: إجراءات التصريح ممكن تاخد شهور.",
        source_name="حكومة سلوفينيا — بوابة gov.si الرسمية",
        source_url="https://www.gov.si/en",
        videos=[]),
      "investment-visa": dict(
        intro="سلوفينيا ما عندهاش فيزا ذهبية للاستثمار السلبي. الطريق لرواد الأعمال هو تصريح إقامة العمل الحر أو تأسيس شركة وإدارتها في سلوفينيا، بشرط مشروع حقيقي ونشاط اقتصادي فعلي واستيفاء شروط الإقامة والضرائب. تأسيس الشركة نفسه سريع نسبياً، لكن تصريح الإقامة بيحتاج إثبات نشاط حقيقي ودخل.",
        who="لرواد الأعمال وأصحاب المشاريع اللي عايزين يأسسوا ويديروا بيزنس حقيقي في سلوفينيا.",
        specs=["تصريح إقامة للعمل الحر أو إدارة شركة قابل للتجديد",
               "لازم نشاط اقتصادي حقيقي ودخل مثبت للتجديد",
               "تقدر تجيب أسرتك معاك بشروط لم الشمل",
               "عضوية شنجن بتسمح بالتنقل القصير في أوروبا"],
        req=["خطة عمل واقعية لمشروع في سلوفينيا",
             "تأسيس شركة أو تسجيل نشاط حر رسمياً",
             "إثبات قدرة مالية على المعيشة وتنفيذ المشروع",
             "عدم وجود سوابق جنائية",
             "تأمين صحي وسكن مناسب"],
        docs=["جواز سفر ساري",
              "مستندات تأسيس الشركة أو تسجيل النشاط",
              "خطة العمل والمستندات المالية",
              "كشف حساب بنكي يثبت القدرة المالية",
              "شهادة حسن سير وسلوك",
              "إثبات سكن في سلوفينيا"],
        steps=["تجهز خطة العمل وتأسس الشركة بمساعدة محاسب محلي",
               "تقدّم طلب تصريح الإقامة للعمل الحر في السفارة أو الجهات المختصة",
               "تستنى القرار وتسافر",
               "تسجل عنوانك وتستلم بطاقة الإقامة وتبدأ النشاط",
               "تلتزم بالضرائب والتقارير وتجدد التصريح بأداء فعلي"],
        fees="رسوم التأسيس والتصريح بتتحدث دورياً — راجع الجهات الرسمية لآخر تحديث للرسوم.",
        time="تأسيس الشركة سريع، لكن تصريح الإقامة بياخد شهور غالباً.",
        source_name="حكومة سلوفينيا — بوابة gov.si الرسمية",
        source_url="https://www.gov.si/en",
        videos=[]),
    }))

COUNTRIES.append(dict(
    slug="slovakia", name="سلوفاكيا", flag="🇸🇰",
    grad="linear-gradient(135deg,#0b1f3a 0%,#123a6d 55%,#8c1d2f 130%)",
    tagline="براتيسلافا وجبال تاترا ومعيشة أوروبية اقتصادية",
    overview="سلوفاكيا عضو في الاتحاد الأوروبي ومنطقة شنجن، وعاصمتها براتيسلافا قريبة جداً من فيينا. الطرق: تصريح شغل وإقامة موحد برعاية صاحب شغل، فيزا شنجن للسياحة، تصريح دراسة، وتصريح عمل حر لأصحاب المشاريع. المعيشة فيها من الأرخص في منطقة اليورو.",
    places=["قلعة براتيسلافا", "جبال تاترا العالية", "المدينة القديمة في براتيسلافا", "كو شيتسه", "قلعة سبيش", "بانسكا شتيافنيتسا"],
    cost="من أرخص دول منطقة اليورو في المعيشة والإيجار، خصوصاً بره براتيسلافا. قريبة من فيينا وبودابست وبراغ للسفر.",
    source_name="وزارة الداخلية السلوفاكية وبوابة الهجرة الرسمية",
    source_url="https://www.minv.sk",
    videos=[],
    news=[],
    visas={
      "work-visa": dict(
        intro="الشغل في سلوفاكيا بيكون بتصريح إقامة مؤقتة لغرض الشغل برعاية صاحب شغل سلوفاكي، وبيخضع لتأكيد إمكانية شغل الوظيفة من مكتب العمل في أغلب الحالات. سلوفاكيا عندها طلب في الصناعة والسيارات وتكنولوجيا المعلومات والخدمات، وفيه البطاقة الزرقاء الأوروبية لأصحاب المهارات العالية.",
        who="لأصحاب المهارات والعمال اللي عندهم عرض شغل من صاحب شغل سلوفاكي.",
        specs=["تصريح إقامة مؤقتة للشغل قابل للتجديد",
               "تقدر تجيب أسرتك معاك بشروط لم الشمل",
               "بعد 5 سنين إقامة قانونية ممكن الإقامة الطويلة بشروطها",
               "عضوية شنجن بتسمح بالتنقل القصير في أوروبا"],
        req=["عرض أو عقد شغل من صاحب شغل سلوفاكي",
             "تأكيد إمكانية شغل الوظيفة من مكتب العمل لو مطلوب",
             "مرتب متوافق مع الحد الأدنى والاتفاقيات في سلوفاكيا",
             "مؤهلات مناسبة للوظيفة ومعترف بيها لو المهنة منظمة",
             "عدم وجود سوابق جنائية وتأمين صحي وسكن مناسب"],
        docs=["جواز سفر ساري",
              "عقد أو عرض الشغل الرسمي",
              "شهادات المؤهلات مترجمة ومصدقة لو مطلوبة",
              "شهادة حسن سير وسلوك",
              "إثبات سكن في سلوفاكيا",
              "استمارة طلب تصريح الإقامة"],
        steps=["تلاقي عرض شغل في سلوفاكيا وتتفق على العقد",
               "صاحب الشغل يخلص إجراءات مكتب العمل المطلوبة",
               "تقدّم طلب تصريح الإقامة في السفارة السلوفاكية أو شرطة الأجانب",
               "تسافر وتسجل عنوانك وتعمل الكشف الطبي المطلوب",
               "تستلم بطاقة الإقامة وتبدأ الشغل رسمياً"],
        fees="رسوم التصريح والفيزا بتتحدث دورياً — راجع السفارة السلوفاكية لآخر تحديث للرسوم.",
        time="الإجراءات غالباً بتاخد من شهرين لأربعة حسب اكتمال الملف.",
        source_name="وزارة الداخلية السلوفاكية — شرطة الأجانب",
        source_url="https://www.minv.sk",
        videos=[]),
      "tourist-visa": dict(
        intro="سلوفاكيا عضو في منطقة شنجن، ففيزا السياحة هي فيزا شنجن قصيرة الأجل: لحد 90 يوم في أي فترة 180 يوم، وتتنقل بيها بين دول شنجن. لو سلوفاكيا وجهتك الأساسية أو هتقعد فيها أطول فترة، بتقدّم في السفارة السلوفاكية أو مركز التأشيرات المعتمد.",
        who="لأي حد عايز يزور سلوفاكيا وأوروبا سياحة أو زيارة أهل لفترة قصيرة.",
        specs=SCHENGEN_SPECS, req=SCHENGEN_REQ, docs=SCHENGEN_DOCS, steps=SCHENGEN_STEPS,
        fees=SCHENGEN_FEES,
        time="قدّم قبل السفر بشهر على الأقل خصوصاً في موسم الصيف.",
        source_name="وزارة الخارجية السلوفاكية — بوابة التأشيرات",
        source_url="https://www.mzv.sk",
        videos=[]),
      "study-visa": dict(
        intro="تصريح إقامة الدراسة في سلوفاكيا للدراسة بدوام كامل في جامعة سلوفاكية معترف بيها. المصاريف الدراسية معقولة، وفيه برامج بالإنجليزي خصوصاً في الطب وإدارة الأعمال وتكنولوجيا المعلومات، وبراتيسلافا مدينة جامعية اقتصادية وقريبة من فيينا.",
        who="للطلبة اللي اتقبلوا في جامعة سلوفاكية معترف بيها وعايزين يدرسوا بدوام كامل.",
        specs=["تصريح إقامة للدراسة قابل للتجديد سنوياً مع التقدم الدراسي",
               "تقدر تشتغل بدوام جزئي بشروط محددة",
               "بعد التخرج ممكن تحويل الإقامة لشغل بشروط",
               "مصاريف دراسية ومعيشة من الأرخص في منطقة اليورو"],
        req=["قبول رسمي من جامعة سلوفاكية معترف بيها للدراسة بدوام كامل",
             "إثبات قدرة مالية على المعيشة والمصاريف الدراسية",
             "تأمين صحي ساري في سلوفاكيا",
             "شهاداتك مترجمة ومصدقة ومعادلة لو مطلوبة",
             "سكن مؤكد في سلوفاكيا"],
        docs=["جواز سفر ساري",
              "خطاب القبول من الجامعة",
              "كشف حساب بنكي يثبت القدرة المالية",
              "تأمين صحي",
              "شهادات المؤهلات مترجمة ومصدقة",
              "شهادة حسن سير وسلوك"],
        steps=["تقدّم للجامعات وتستلم القبول الرسمي",
               "تجهز إثبات القدرة المالية والمستندات المصدقة",
               "تقدّم طلب تصريح إقامة الدراسة في السفارة السلوفاكية",
               "تسافر وتسجل عنوانك وتعمل الكشف الطبي المطلوب",
               "تستلم بطاقة الإقامة وتسجل في الجامعة"],
        fees="رسوم التصريح والمصاريف الدراسية بتختلف حسب الجامعة — راجع السفارة والجامعة لآخر تحديث.",
        time="ابدأ بدري: إجراءات التصريح ممكن تاخد شهور.",
        source_name="وزارة الداخلية السلوفاكية — شرطة الأجانب",
        source_url="https://www.minv.sk",
        videos=[]),
      "investment-visa": dict(
        intro="سلوفاكيا ما عندهاش فيزا ذهبية للاستثمار السلبي. الطريق لرواد الأعمال هو تصريح إقامة مؤقتة لغرض العمل الحر وتأسيس شركة وإدارتها في سلوفاكيا، بشرط مشروع حقيقي ونشاط اقتصادي فعلي وإثبات دخل وربحية للتجديد. تأسيس الشركة سريع ورخيص نسبياً، لكن الإقامة مرتبطة بنشاط حقيقي.",
        who="لرواد الأعمال وأصحاب المشاريع اللي عايزين يأسسوا ويديروا بيزنس حقيقي في سلوفاكيا.",
        specs=["تصريح إقامة للعمل الحر قابل للتجديد بأداء فعلي",
               "لازم نشاط اقتصادي حقيقي ودخل مثبت للتجديد",
               "تقدر تجيب أسرتك معاك بشروط لم الشمل",
               "عضوية شنجن بتسمح بالتنقل القصير في أوروبا"],
        req=["خطة عمل واقعية لمشروع في سلوفاكيا",
             "تأسيس شركة أو تسجيل نشاط حر رسمياً",
             "إثبات قدرة مالية على المعيشة وتنفيذ المشروع",
             "عدم وجود سوابق جنائية",
             "تأمين صحي وسكن مناسب"],
        docs=["جواز سفر ساري",
              "مستندات تأسيس الشركة أو تسجيل النشاط",
              "خطة العمل والمستندات المالية",
              "كشف حساب بنكي يثبت القدرة المالية",
              "شهادة حسن سير وسلوك",
              "إثبات سكن في سلوفاكيا"],
        steps=["تجهز خطة العمل وتأسس الشركة بمساعدة محاسب محلي",
               "تقدّم طلب تصريح الإقامة للعمل الحر في السفارة أو شرطة الأجانب",
               "تستنى القرار وتسافر",
               "تسجل عنوانك وتعمل الكشف الطبي وتستلم بطاقة الإقامة",
               "تلتزم بالضرائب والتقارير وتجدد التصريح بأداء فعلي"],
        fees="رسوم التأسيس والتصريح بتتحدث دورياً — راجع الجهات الرسمية لآخر تحديث للرسوم.",
        time="تأسيس الشركة سريع، لكن تصريح الإقامة بياخد شهور غالباً.",
        source_name="وزارة الداخلية السلوفاكية — شرطة الأجانب",
        source_url="https://www.minv.sk",
        videos=[]),
    }))

# ------------------------------------------- specs/docs defaults (originals) --
DEFAULT_SPECS = {
 "work-visa": ["تصريح مرتبط بصاحب الشغل أو البرنامج اللي قدمت عليه",
               "تقدر تجيب زوجتك وأولادك معاك بشروط كل برنامج",
               "الطريق للإقامة الدائمة بيختلف حسب نوع الفيزا والبرنامج"],
 "tourist-visa": ["زيارة قصيرة للسياحة أو زيارة الأهل — ممنوع الشغل",
                  "ضابط الحدود هو اللي بيحدد مدة الإقامة عند الوصول في أغلب الدول",
                  "لازم تثبت إنك راجع بلدك بعد الزيارة"],
 "study-visa": ["دراسة بدوام كامل في مؤسسة معتمدة",
                "شغل بدوام جزئي مسموح بشروط محددة حسب الدولة",
                "بعد التخرج فيه طرق شغل وإقامة بشروط كل دولة"],
 "investment-visa": ["إقامة مقابل استثمار حقيقي موثق المصدر",
                     "تقدر تجيب أسرتك معاك بشروط البرنامج",
                     "الحفاظ على الاستثمار شرط أساسي للتجديد"],
}
DEFAULT_DOCS = {
 "work-visa": ["جواز سفر ساري", "عقد أو عرض الشغل الرسمي",
               "شهادات المؤهلات وخبراتك مترجمة لو مطلوبة",
               "شهادة لغة معتمدة لو البرنامج بيطلبها",
               "شهادة حسن سير وسلوك وكشف طبي لو مطلوبين"],
 "tourist-visa": ["جواز سفر ساري", "كشف حساب بنكي يثبت قدرتك المالية",
                  "خطاب من جهة الشغل وإثبات إجازة",
                  "حجوزات طيران وفنادق أو دعوة إقامة",
                  "تأمين سفر طبي"],
 "study-visa": ["جواز سفر ساري", "خطاب القبول من المؤسسة التعليمية",
                "إثبات القدرة المالية على المصاريف والمعيشة",
                "شهادات المؤهلات وشهادة اللغة لو مطلوبة",
                "تأمين صحي"],
 "investment-visa": ["جواز سفر ساري", "مستندات مصدر الأموال وكشوف حساب بنكية",
                     "مستندات الاستثمار نفسه",
                     "شهادة حسن سير وسلوك",
                     "تأمين صحي وإثبات سكن"],
}

# -------------------------------------- USA individual visa pages (Dec 2026) --
# Mohamed's expansion: America has ~100 visa types — every type gets its own
# page with specs/requirements/documents/steps/fees/source, grouped for the
# dropdown + hub grid. Fees verified Dec 2026 (State Dept MRV schedule +
# USCIS G-1055); every page still tells the reader to confirm on the
# official site. Other countries follow the same pattern later.
USA_VISA_GROUPS = []  # [(group_name, [page dicts])]

USA_VISA_GROUPS.append(("🧳 سياحة ودراسة", [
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
      videos=[("VSTgspQG7FU", "نموذج السفر لأمريكا اتغير — لازم تعرف قبل 21 ديسمبر")]),
 dict(slug="visa-f1", icon="🎓", name="الدراسة F-1",
      title="فيزا الدراسة F-1 لأمريكا",
      desc="جامعة أو ماجستير أو لغة في معهد معتمد + تدريب OPT بعد التخرج",
      intro="فيزا F-1 هي فيزا الدراسة الأكاديمية في أمريكا: جامعة، ماجستير، دكتوراه، أو دراسة لغة في معهد معتمد. الشرط الأساسي إنك تتقبل الأول في مؤسسة معتمدة في نظام SEVIS وتستلم نموذج I-20، وبعدين تقدم على الفيزا في السفارة. بعد التخرج ممكن تشتغل سنة تدريب عملي OPT، ولو تخصصك علمي أو تقني (STEM) ممكن تزود سنتين كمان.",
      who="للطلبة اللي اتقبلوا في جامعة أو معهد معتمد في أمريكا وعايزين يدرسوا بدوام كامل.",
      specs=["دراسة بدوام كامل في مؤسسة معتمدة في نظام SEVIS",
             "شغل جوه الحرم الجامعي لحد 20 ساعة أسبوعياً وقت الدراسة بشروط",
             "بعد التخرج: تدريب عملي OPT لمدة سنة، و+24 شهر لتخصصات STEM",
             "الزوجة والأولاد بييجوا بفيزا F-2 من غير حق شغل"],
      req=["قبول رسمي من مؤسسة معتمدة ونموذج I-20",
           "دفع رسوم SEVIS قبل المقابلة",
           "إثبات قدرة مالية على المصاريف والمعيشة لأول سنة على الأقل",
           "تعبئة DS-160 ودفع رسم الفيزا وحجز المقابلة",
           "إقناع القنصل إن هدفك الحقيقي الدراسة وإنك راجع بعد ما تخلص"],
      docs=["جواز سفر ساري ونموذج I-20 الأصلي",
            "إيصال دفع رسوم SEVIS وصفحة تأكيد DS-160",
            "كشوف حساب بنكية أو خطاب كفالة يغطي المصاريف والمعيشة",
            "شهاداتك الدراسية وكشف الدرجات مترجمة",
            "نتيجة اختبار لغة لو الجامعة طلبتها (TOEFL أو IELTS)"],
      steps=["تقدم للجامعات والمعاهد وتستلم القبول ونموذج I-20",
             "تدفع رسوم SEVIS أونلاين وتحتفظ بالإيصال",
             "تملأ DS-160 وتدفع رسم الفيزا وتحجز المقابلة",
             "تحضر المقابلة بالمستندات المالية والقبول",
             "تسافر قبل بداية الدراسة بحد أقصى 30 يوم وتسجل وصولك عند الجامعة"],
      fees="رسم الفيزا 185 دولار + رسوم SEVIS 350 دولار. مصاريف الجامعات نفسها بتختلف جداً من جامعة للتانية.",
      time="ابدأ التقديم للجامعات قبلها بسنة تقريباً، والمقابلة بتتحجز بعد استلام الـ I-20.",
      source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
      source_url="https://travel.state.gov",
      videos=[("0pLEOj8tTSw", "خبر حلو لطلبة أمريكا — المحكمة ألغت القانون الجديد")]),
 dict(slug="visa-j1", icon="🔄", name="التبادل الثقافي J-1",
      title="فيزا التبادل الثقافي J-1 لأمريكا",
      desc="تدريب، أبحاث، أو بير، شغل صيفي للطلبة وبرامج تبادل رسمية",
      intro="فيزا J-1 مخصصة لبرامج التبادل الرسمية المعتمدة من وزارة الخارجية الأمريكية: تدريب مهني (Intern/Trainee)، باحثين وأساتذة زائرين، أو بير (رعاية أطفال عند أسرة أمريكية)، معسكرات صيفية، وشغل صيفي للطلبة (Summer Work Travel). لازم جهة راعية معتمدة (Sponsor) تصدر لك نموذج DS-2019 قبل ما تقدم على الفيزا. خلي بالك: بعض فئات J-1 عليها شرط الرجوع لبلدك سنتين بعد البرنامج (قاعدة 212(e)) قبل ما تقدر تقدم على أنواع معينة من الفيز والإقامة.",
      who="للطلبة والخريجين الجداد والباحثين والمهنيين اللي داخلين برنامج تبادل معتمد لفترة محددة.",
      specs=["مرتبطة ببرنامج تبادل معتمد وجهة راعية رسمية (Sponsor)",
             "المدة بتختلف حسب الفئة: من شهور لحد 5 سنين للباحثين",
             "تأمين صحي شامل إلزامي طول فترة البرنامج بمواصفات محددة",
             "بعض الفئات عليها شرط إقامة سنتين في بلدك بعد البرنامج (212(e))",
             "الزوجة والأولاد بييجوا بفيزا J-2 وممكن يطلبوا تصريح شغل"],
      req=["قبول في برنامج تبادل معتمد ونموذج DS-2019 من الجهة الراعية",
           "دفع رسوم SEVIS قبل المقابلة (بعض الفئات الحكومية معفاة)",
           "إثبات قدرة مالية أو تمويل البرنامج حسب الفئة",
           "مستوى إنجليزي كافي للبرنامج بتثبته الجهة الراعية",
           "تأمين صحي مطابق لشروط البرنامج"],
      docs=["جواز سفر ساري ونموذج DS-2019 الأصلي",
            "إيصال دفع رسوم SEVIS وصفحة تأكيد DS-160",
            "مستندات التمويل أو كشف حساب بنكي",
            "شهاداتك وخبراتك حسب فئة البرنامج",
            "خطة التدريب DS-7002 لو فئتك تدريب مهني"],
      steps=["تلاقي برنامج تبادل وجهة راعية معتمدة وتتقبل فيه",
             "تستلم نموذج DS-2019 وتدفع رسوم SEVIS",
             "تملأ DS-160 وتدفع رسم الفيزا وتحجز المقابلة",
             "تحضر المقابلة في السفارة بالمستندات",
             "تسافر وتسجل وصولك عند الجهة الراعية في المعاد المحدد"],
      fees="رسم الفيزا 185 دولار + رسوم SEVIS 220 دولار. رسوم الجهة الراعية نفسها بتختلف جداً حسب البرنامج.",
      time="التقديم للبرامج بيبدأ قبلها بشهور، خصوصاً برامج الصيف اللي بتقفل بدري.",
      source_name="وزارة الخارجية الأمريكية — برامج التبادل (j1visa.state.gov)",
      source_url="https://j1visa.state.gov",
      videos=[]),
]))

USA_VISA_GROUPS.append(("💼 شغل واستثمار", [
 dict(slug="visa-h1b", icon="💻", name="العمل التخصصي H-1B",
      title="فيزا العمل التخصصي H-1B لأمريكا",
      desc="شغل تخصصي بشهادة جامعية عند صاحب شغل أمريكي + قرعة سنوية",
      intro="فيزا H-1B هي أشهر فيزا شغل في أمريكا: للمهن التخصصية اللي محتاجة شهادة جامعية على الأقل، زي المهندسين والمبرمجين والأطباء والمحاسبين. لازم صاحب شغل أمريكي يرعاك ويقدم التماس لإدارة الهجرة، ولأن عدد الفيز محدود (65 ألف + 20 ألف لحملة الماجستير من جامعات أمريكية) فيه تسجيل وقرعة سنوية غالباً في مارس. الفيزا بتطلع لحد 3 سنين وتتجدد لحد 6 سنين غالباً، وهي من أسرع الطرق بعدها للإقامة الدائمة عن طريق الشغل.",
      who="لأصحاب الشهادات الجامعية والمهن التخصصية اللي لقوا صاحب شغل أمريكي مستعد يرعاهم.",
      specs=["شغل تخصصي مرتبط بشهادتك عند صاحب شغل محدد — تغيير الشغل محتاج التماس جديد",
             "المدة لحد 3 سنين وتتجدد لحد 6 سنين غالباً، وتمديدات إضافية لو ملف إقامتك ماشي",
             "عدد الفيز محدود وفيه قرعة سنوية — الجامعات والجهات البحثية معفاة من القرعة",
             "الزوجة والأولاد بييجوا بفيزا H-4، والزوجة ممكن تشتغل بشروط معينة"],
      req=["عرض شغل حقيقي في مهنة تخصصية من صاحب شغل أمريكي",
           "شهادة بكالوريوس على الأقل في تخصص مرتبط بالشغل، أو خبرة معادلة موثقة",
           "صاحب الشغل يسجلك في قرعة H-1B السنوية واسمك يطلع فيها",
           "صاحب الشغل يقدم التماس I-129 لإدارة الهجرة ويتوافق عليه",
           "مرتبك لازم يكون على الأقل في مستوى الأجر السائد للمهنة والمنطقة"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "خطاب الموافقة على الالتماس I-797",
            "شهادتك الجامعية ومعادلتها الأمريكية لو شهادتك من بره أمريكا",
            "خطاب عرض الشغل وتفاصيل الوظيفة والمرتب",
            "سيرتك الذاتية وشهادات الخبرة"],
      steps=["تلاقي صاحب شغل أمريكي مستعد يرعاك",
             "صاحب الشغل يسجلك في القرعة السنوية (غالباً في مارس)",
             "لو اسمك طلع، صاحب الشغل يقدم التماس I-129 كامل",
             "بعد الموافقة تملأ DS-160 وتحجز مقابلة في السفارة",
             "تستلم الفيزا وتسافر وتبدأ الشغل في المعاد المحدد"],
      fees="رسم الفيزا في السفارة 205 دولار. رسوم التسجيل في القرعة 215 دولار، ورسوم الالتماس على صاحب الشغل (التماس I-129 حوالي 780 دولار + رسوم إضافية حسب حجم الشركة). ملحوظة: كان فيه قرار بيفرض دفع 100,000 دولار على بعض طلبات H-1B الجديدة من بره أمريكا، لكن المحاكم وقفت تحصيله لحد دلوقتي — راجع المصدر الرسمي قبل التقديم.",
      time="القرعة مرة واحدة في السنة والشغل بيبدأ غالباً من 1 أكتوبر، فالعملية كلها ممكن تاخد من 6 شهور لسنة.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[("Er_nYEDyAbQ", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد")]),
 dict(slug="visa-h2", icon="🌾", name="العمل الموسمي H-2A/H-2B",
      title="فيزا العمل الموسمي H-2A وH-2B لأمريكا",
      desc="شغل موسمي في الزراعة أو الفنادق والمطاعم والبناء",
      intro="فيز H-2 للشغل المؤقت الموسمي: الـ H-2A للشغل الزراعي (مزارع وحصاد)، والـ H-2B للشغل الموسمي غير الزراعي زي الفنادق والمطاعم والمنتجعات والبناء والتنظيف الموسمي. صاحب الشغل الأمريكي لازم يثبت الأول لوزارة العمل إنه مش لاقي عمال أمريكان للوظيفة، وياخد شهادة عمل مؤقتة، وبعدين يقدم التماس لإدارة الهجرة. الـ H-2A مالهاش سقف عددي، أما الـ H-2B فليها سقف 66 ألف فيزا في السنة متقسمة على نصين السنة.",
      who="للعمال اللي عايزين شغل موسمي مؤقت في أمريكا عند صاحب شغل محدد، ويرجعوا بلدهم بعد الموسم.",
      specs=["شغل مؤقت موسمي عند صاحب شغل واحد محدد في الالتماس",
             "المدة حسب الموسم وغالباً لحد سنة، وتتجدد بشروط لحد 3 سنين كحد أقصى",
             "لازم تكون من دولة مؤهلة في قائمة وزارة الأمن الداخلي اللي بتتحدث كل سنة",
             "الزوجة والأولاد بييجوا بفيزا H-4 من غير حق شغل",
             "صاحب الشغل ملزم بأجر عادل وسكن ومواصلات في شغل الزراعة H-2A"],
      req=["عرض شغل موسمي من صاحب شغل أمريكي معتمد",
           "صاحب الشغل ياخد شهادة عمل مؤقتة من وزارة العمل الأمريكية",
           "صاحب الشغل يقدم التماس I-129 ويتوافق عليه",
           "تكون من دولة مؤهلة لبرنامج H-2 في السنة دي",
           "تقنع القنصل إنك راجع بلدك بعد انتهاء الموسم"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "خطاب الموافقة على الالتماس I-797 ورقم الالتماس",
            "عقد أو عرض الشغل الموسمي وتفاصيله",
            "إثبات روابط ببلدك: أسرة، شغل، ممتلكات"],
      steps=["تلاقي صاحب شغل أمريكي عنده وظائف موسمية معتمدة — واحذر النصابين اللي بيطلبوا فلوس مقابل العقد",
             "صاحب الشغل يخلص شهادة العمل المؤقتة والالتماس",
             "تملأ DS-160 وتحجز مقابلة في السفارة",
             "تحضر المقابلة بالمستندات",
             "تسافر تشتغل الموسم وترجع في المعاد — الالتزام بيفتح لك الباب لمواسم جاية"],
      fees="رسم الفيزا في السفارة 205 دولار. رسوم الالتماس على صاحب الشغل، وممنوع قانوناً يخصم منك رسوم التوظيف في أغلب الحالات — أي حد يطلب منك مبلغ كبير مقابل عقد H-2 غالباً نصاب.",
      time="صاحب الشغل بيبدأ الإجراءات قبل الموسم بشهور، والمقابلة بتتحجز بعد الموافقة على الالتماس.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-l1", icon="🏢", name="النقل داخل الشركة L-1",
      title="فيزا النقل داخل الشركة L-1 لأمريكا",
      desc="تنتقل من فرع شركتك بره أمريكا لفرعها جوّه أمريكا",
      intro="فيزا L-1 للموظفين اللي بيتنقلوا من فرع شركتهم بره أمريكا لفرعها أو شركتها التابعة جوّه أمريكا: الـ L-1A للمديرين والتنفيذيين، والـ L-1B لأصحاب المعرفة المتخصصة بأنظمة ومنتجات الشركة. الشرط الأساسي إنك تكون اشتغلت في الشركة بره أمريكا سنة على الأقل من آخر 3 سنين في وظيفة إدارية أو متخصصة، وإن الشركتين مرتبطين ببعض فعلاً (أم وفروع أو شركات شقيقة). ودي كمان طريق مشهور لفتح فرع جديد في أمريكا ونقل مديره.",
      who="للمديرين والتنفيذيين وأصحاب الخبرة المتخصصة في شركات ليها فروع أو شركات مرتبطة في أمريكا.",
      specs=["L-1A للمديرين والتنفيذيين لحد 7 سنين، وL-1B للمعرفة المتخصصة لحد 5 سنين",
             "الفيزا الأولية غالباً 3 سنين، وسنة واحدة لو الفرع الأمريكي جديد",
             "الزوجة بتيجي بفيزا L-2 ومسموح لها تشتغل من غير تصريح منفصل",
             "طريق مباشر نسبياً للإقامة الدائمة EB-1C للمديرين متعددي الجنسيات"],
      req=["شغل سنة على الأقل من آخر 3 سنين في الشركة بره أمريكا",
           "علاقة مؤهلة بين الشركة الأجنبية والأمريكية (أم، فرع، شقيقة، تابعة)",
           "الشركتين شغالين فعلياً بموظفين ونشاط حقيقي",
           "وظيفتك في أمريكا إدارية/تنفيذية (L-1A) أو معرفة متخصصة (L-1B)",
           "الشركة الأمريكية تقدم التماس I-129 ويتوافق عليه"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "خطاب الموافقة على الالتماس I-797",
            "مستندات تثبت العلاقة بين الشركتين ونشاطهما",
            "خطاب من الشركة يشرح وظيفتك بره ووظيفتك في أمريكا",
            "كشوف مرتبات وإثبات سنة الشغل بره أمريكا"],
      steps=["الشركة تجهز ملف العلاقة بين الفروع ووظيفتك",
             "الشركة الأمريكية تقدم التماس I-129 لإدارة الهجرة",
             "بعد الموافقة تملأ DS-160 وتحجز مقابلة في السفارة",
             "تحضر المقابلة بالمستندات",
             "تسافر وتبدأ شغلك في الفرع الأمريكي"],
      fees="رسم الفيزا في السفارة 205 دولار. رسوم الالتماس على الشركة (حوالي 1,385 دولار + رسوم إضافية حسب حجم الشركة).",
      time="الالتماس بياخد شهور غالباً، وفيه معالجة سريعة مدفوعة بتخلص في أسابيع.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-o1", icon="🏆", name="المواهب الاستثنائية O-1",
      title="فيزا المواهب الاستثنائية O-1 لأمريكا",
      desc="لأصحاب الإنجازات الاستثنائية في العلوم والفن والرياضة والأعمال",
      intro="فيزا O-1 لأصحاب القدرة أو الإنجاز الاستثنائي اللي وصلوا لقمة مجالهم: علماء، فنانين، رياضيين، رجال أعمال، ومبدعين. لازم تثبت إنجازك بأدلة قوية زي جوائز مهمة، نشر في وسائل إعلام كبيرة، تحكيم في مسابقات أو أبحاث، عضويات مرموقة، أو مرتب عالي مقارنة بمجالك — وغالباً لازم تحقق 3 معايير على الأقل من قائمة إدارة الهجرة. لازم وكيل أو صاحب شغل أمريكي يقدم الالتماس، وفيه خطاب استشاري من جهة مختصة في مجالك.",
      who="لأصحاب الإنجازات الاستثنائية الموثقة اللي جايين يشتغلوا في مشروع أو وظيفة محددة في أمريكا.",
      specs=["مرتبطة بمشروع أو شغل محدد عند وكيل أو صاحب شغل أمريكي",
             "المدة لحد 3 سنين وتتجدد سنة بسنة حسب المشروع",
             "الزوجة والأولاد بييجوا بفيزا O-3 من غير حق شغل",
             "مفيش سقف عددي ولا قرعة — المعيار هو قوة ملف إنجازاتك"],
      req=["إنجازات استثنائية موثقة تحقق 3 معايير على الأقل من قائمة USCIS",
           "وكيل أو صاحب شغل أمريكي يقدم التماس I-129",
           "خطاب استشاري من نقابة أو جهة مختصة في مجالك",
           "عقد أو خطة عمل واضحة للي هتعمله في أمريكا",
           "أدلة منظمة: جوائز، مقالات عنك، تحكيم، عضويات، مرتبات عالية"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "خطاب الموافقة على الالتماس I-797",
            "ملف إنجازاتك: الجوائز والتغطيات الإعلامية والشهادات",
            "العقد أو خطاب الشغل في أمريكا",
            "خطابات توصية من خبراء في مجالك"],
      steps=["تجمع وتوثق أدلة إنجازاتك حسب معايير إدارة الهجرة",
             "الوكيل أو صاحب الشغل يقدم الالتماس مع الخطاب الاستشاري",
             "بعد الموافقة تملأ DS-160 وتحجز مقابلة في السفارة",
             "تحضر المقابلة بالمستندات",
             "تسافر وتبدأ مشروعك أو شغلك"],
      fees="رسم الفيزا في السفارة 205 دولار. رسوم الالتماس حوالي 1,055 دولار على الوكيل أو صاحب الشغل، غير أتعاب المحاماة اللي بتكون كبيرة غالباً لملفات O-1.",
      time="تجهيز الملف بياخد وقت، والالتماس شهور — وفيه معالجة سريعة مدفوعة.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-e2", icon="📈", name="المستثمر E-2",
      title="فيزا المستثمر E-2 لأمريكا",
      desc="تفتح أو تشتري مشروع في أمريكا وتديره — ومصر من الدول المؤهلة",
      intro="فيزا E-2 للمستثمرين من دول عندها معاهدة تجارية مع أمريكا — ومصر من الدول دي — اللي بيستثمروا مبلغ حقيقي في مشروع أمريكي ويديروه بنفسهم. مفيش حد أدنى رسمي لمبلغ الاستثمار، لكن لازم يكون مبلغ جوهري بالنسبة لنوع المشروع، ومحطوط فعلاً في خطر تجاري (مش مجرد وديعة)، والمشروع يكون شغال أو جاهز يشتغل ويخلق وظائف. الفيزا قابلة للتجديد طول ما المشروع شغال، لكنها مش إقامة دائمة ومش بتوصّل للجرين كارد مباشرة.",
      who="لرواد الأعمال والمستثمرين المصريين والعرب من دول المعاهدة اللي عايزين يفتحوا أو يشتروا مشروع في أمريكا ويديروه.",
      specs=["لازم جنسيتك تكون من دولة معاهدة — مصر مؤهلة لفيزا E-2",
             "تملك 50% على الأقل من المشروع وتتحكم في إدارته",
             "الفيزا قابلة للتجديد بلا حد أقصى طول ما المشروع شغال وناجح",
             "الزوجة بتيجي بفيزا E-2 ومسموح لها تشتغل عند أي صاحب شغل",
             "مش إقامة دائمة — لازم نية الرجوع لما ينتهي وضعك كمستثمر"],
      req=["جنسية دولة معاهدة مع أمريكا (مصر منها)",
           "استثمار مبلغ جوهري في مشروع أمريكي حقيقي — غالباً بيبدأ من حوالي 100 ألف دولار حسب نوع المشروع",
           "الفلوس تكون ملتزمة فعلياً في المشروع ومصدرها قانوني وموثق",
           "المشروع يكون نشط وبيخلق وظائف، مش استثمار هامشي",
           "خطة عمل واقعية تثبت إن المشروع هيكبر ويشغّل أمريكان"],
      docs=["جواز سفر ساري ونموذج DS-160 ونموذج DS-156E الخاص بالمستثمر",
            "مستندات تأسيس الشركة الأمريكية وملكيتك فيها",
            "إثبات تحويل واستثمار الفلوس: كشوف بنكية وعقود وإيصالات",
            "خطة عمل مفصلة بتوقعات مالية وتوظيف",
            "عقد إيجار مقر المشروع ورخصه"],
      steps=["تأسس أو تشتري المشروع في أمريكا وتستثمر المبلغ فعلياً",
             "تجهز ملف الفيزا مع محامي هجرة متخصص في E-2",
             "تقدم الملف للسفارة الأمريكية وتدفع الرسوم",
             "تحضر المقابلة وتشرح مشروعك وخطة عملك",
             "تستلم الفيزا وتسافر تدير مشروعك"],
      fees="رسم الفيزا في السفارة 315 دولار. التكلفة الحقيقية هي مبلغ الاستثمار نفسه وأتعاب المحاماة وتجهيز المشروع.",
      time="تجهيز المشروع والملف بياخد شهور، وقرار السفارة بعد المقابلة غالباً أسابيع.",
      source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
      source_url="https://travel.state.gov",
      videos=[]),
 dict(slug="visa-eb5", icon="🏙️", name="الإقامة بالاستثمار EB-5",
      title="الإقامة الدائمة عن طريق الاستثمار EB-5 في أمريكا",
      desc="جرين كارد ليك ولأسرتك مقابل استثمار بيخلق 10 وظائف",
      intro="برنامج EB-5 هو طريق الإقامة الدائمة (الجرين كارد) عن طريق الاستثمار: المبلغ بيتحدد بتاريخ استلام إدارة الهجرة لنموذج I-526 أو I-526E بتاعك — اللي يتقدم قبل 1 يناير 2027: 800,000 دولار في مشروع في منطقة مستهدفة للتوظيف (TEA) أو مشروع بنية تحتية، أو 1,050,000 دولار في غيرها. واللي يتقدم من 1 يناير 2027: 937,500 دولار في منطقة مستهدفة أو بنية تحتية، أو 1,250,000 دولار في غيرها، حسب القاعدة النهائية لوزارة الأمن الداخلي وإدارة الهجرة (السجل الفيدرالي FR Doc 2026-26241). والمشروع لازم يخلق 10 وظائف بدوام كامل على الأقل للعمال الأمريكان. أغلب الناس بتستثمر عن طريق مراكز إقليمية معتمدة بتدير المشروع، وفيه اختيار الاستثمار المباشر في مشروعك الخاص. بتاخد جرين كارد مشروط سنتين الأول، وبعدين تقدم لإزالة الشروط.",
      who="للمستثمرين اللي معاهم رأس مال كبير وعايزين إقامة دائمة في أمريكا ليهم ولزوجتهم وأولادهم تحت 21 سنة.",
      specs=["جرين كارد ليك ولزوجتك وأولادك غير المتجوزين تحت 21 سنة",
             "الاستثمار حسب تاريخ استلام I-526/I-526E: قبل 1 يناير 2027 مبلغ 800,000 دولار في منطقة مستهدفة أو 1,050,000 دولار في غيرها — ومن 1 يناير 2027 مبلغ 937,500 دولار في منطقة مستهدفة أو بنية تحتية أو 1,250,000 دولار في غيرها",
             "المشروع لازم يخلق 10 وظائف بدوام كامل على الأقل",
             "إقامة مشروطة سنتين الأول وبعدين إزالة شروط بنموذج I-829",
             "مصدر الفلوس لازم يكون قانوني وموثق بالكامل"],
      req=["مبلغ الاستثمار كامل ومتاح للتحويل",
           "توثيق مصدر الأموال ومسارها لحد المشروع",
           "اختيار مشروع أو مركز إقليمي معتمد ودراسة ملفه كويس",
           "تقديم نموذج I-526E (مركز إقليمي) أو I-526 (مباشر)",
           "عدم وجود موانع هجرة أو سوابق تمنع الإقامة"],
      docs=["جواز سفر ساري ومستندات الأسرة",
            "مستندات مصدر الأموال: عقود بيع، كشوف بنكية، إقرارات ضريبية",
            "مستندات المشروع والمركز الإقليمي واتفاقية الاستثمار",
            "شهادات ميلاد وجواز مترجمة",
            "شهادات حسن سير وسلوك وكشف طبي في مرحلة الجرين كارد"],
      steps=["تختار المشروع أو المركز الإقليمي مع محامي هجرة مستقل",
             "تحوّل مبلغ الاستثمار وتجهز ملف مصدر الأموال",
             "تقدم نموذج I-526E أو I-526 لإدارة الهجرة",
             "بعد الموافقة تكمل إجراءات الجرين كارد المشروط في السفارة أو داخل أمريكا",
             "بعد سنتين تقدم نموذج I-829 لإزالة الشروط والحصول على الإقامة الدائمة الكاملة"],
      fees="مبلغ الاستثمار حسب تاريخ استلام نموذج I-526 أو I-526E: قبل 1 يناير 2027 مبلغ 800,000 أو 1,050,000 دولار حسب المنطقة، ومن 1 يناير 2027 مبلغ 937,500 أو 1,250,000 دولار. رسوم التقديم الحكومية زادت من 30 نوفمبر 2026: نموذج I-526E بقى 7,850 دولار غير رسم صندوق النزاهة، غير رسوم المركز الإقليمي والمحاماة.",
      time="العملية كلها بتاخد عادة من سنتين لأربع سنين حسب المشروع وبلد التقديم.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[("nuDbKJ2InZQ", "رسوم فيزا الاستثمار في أمريكا زادت أكتر من الضعف")]),
 dict(slug="visa-eb123", icon="🟩", name="الإقامة عن طريق الشغل EB-1/2/3",
      title="الإقامة الدائمة عن طريق الشغل EB-1 وEB-2 وEB-3 في أمريكا",
      desc="جرين كارد بالمهارة والخبرة: قدرات استثنائية، ماجستير، أو عرض شغل",
      intro="فئات الإقامة الدائمة عن طريق الشغل ثلاث درجات: EB-1 لأصحاب القدرات الاستثنائية والأساتذة والباحثين المتميزين والمديرين متعددي الجنسيات، وEB-2 لحملة الماجستير أو البكالوريوس مع 5 سنين خبرة وأصحاب القدرة الاستثنائية — وفيها طريق المصلحة الوطنية NIW اللي تقدر تقدم فيه بنفسك من غير صاحب شغل — وEB-3 للمهنيين والعمال المهرة وغير المهرة بعرض شغل. أغلب فئات EB-2 وEB-3 بتحتاج شهادة عمل PERM من وزارة العمل الأول، وكل الفئات مرتبطة بنشرة الفيز الشهرية (Visa Bulletin) حسب بلد ميلادك.",
      who="للمهنيين وأصحاب الخبرات اللي عايزين إقامة دائمة في أمريكا عن طريق مهارتهم أو عرض شغل حقيقي.",
      specs=["جرين كارد ليك ولزوجتك وأولادك تحت 21 سنة",
             "EB-1A وEB-2 NIW تقدر تقدم فيهم بنفسك من غير صاحب شغل",
             "أغلب EB-2 وEB-3 محتاجة شهادة عمل PERM وعرض شغل دائم",
             "الانتظار بيختلف حسب الفئة وبلد الميلاد في نشرة الفيز الشهرية",
             "تاريخ أولويتك بيتحجز من يوم تقديم شهادة العمل أو الالتماس"],
      req=["مؤهل وخبرة مناسبين للفئة: قدرة استثنائية، ماجستير، أو عرض شغل",
           "شهادة عمل PERM لمعظم فئات EB-2 وEB-3 (صاحب الشغل بيقدمها)",
           "التماس I-140 من صاحب الشغل أو منك في حالات التقديم الذاتي",
           "الوظيفة تكون دائمة وبدوام كامل والمرتب في المستوى السائد",
           "تاريخ أولويتك يوصل دوره في نشرة الفيز"],
      docs=["جواز سفر ساري وشهادات المؤهلات معادلتها",
            "شهادات خبرة مفصلة من أصحاب شغلك السابقين",
            "مستندات الإنجازات لفئات القدرة الاستثنائية والمصلحة الوطنية",
            "عرض الشغل الدائم ومستندات صاحب الشغل المالية",
            "شهادات ميلاد وجواز وشهادات حسن سير وسلوك في مرحلة الجرين كارد"],
      steps=["تحدد الفئة المناسبة: EB-1 أو EB-2/NIW أو EB-3",
             "صاحب الشغل يعمل إعلانات التوظيف ويقدم شهادة العمل PERM لو مطلوبة",
             "تقديم التماس I-140 لإدارة الهجرة (وفيه معالجة سريعة مدفوعة)",
             "تستنى دورك في نشرة الفيز الشهرية حسب تاريخ الأولوية",
             "تكمل إجراءات الجرين كارد في السفارة أو بتعديل الوضع داخل أمريكا"],
      fees="رسم التماس I-140 حوالي 715 دولار + رسم برنامج اللجوء على صاحب الشغل أو عليك في التقديم الذاتي، ورسم فيزا الهجرة في السفارة 345 دولار للفرد. شهادة العمل PERM نفسها من غير رسم حكومي لكن إعلاناتها على صاحب الشغل.",
      time="من سنة لعدة سنين حسب الفئة وبلد الميلاد وزحمة نشرة الفيز — فئات EB-3 لغير المهرة انتظارها طويل غالباً.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
]))

USA_VISA_GROUPS.append(("❤️ هجرة ولم شمل", [
 dict(slug="visa-k1", icon="💍", name="الخطوبة K-1",
      title="فيزا الخطوبة K-1 لأمريكا",
      desc="خطيبك أو خطيبتك أمريكية الجنسية؟ تدخل وتتجوزوا في 90 يوم",
      intro="فيزا K-1 لخطيب أو خطيبة المواطن الأمريكي: تدخل أمريكا بفيزا مؤقتة ولازم الجواز يتم خلال 90 يوم من الدخول، وبعدين تقدم على تعديل الوضع للحصول على الجرين كارد من داخل أمريكا. الشرط الأساسي إنكم تكونوا اتقابلتوا وجهاً لوجه مرة على الأقل في آخر سنتين قبل التقديم، وإن الطرفين أحرار قانوناً للجواز. الفيزا دي للمواطنين الأمريكان بس — المقيم الدائم ما يقدرش يقدم K-1 لخطيبته.",
      who="للمخطوبين لمواطنين أمريكان وعايزين يتجوزوا ويعيشوا في أمريكا.",
      specs=["لازم الجواز يتم خلال 90 يوم من دخول أمريكا — مفيش تمديد",
             "بعد الجواز بتقدم تعديل وضع I-485 للجرين كارد المشروط سنتين",
             "أولادك تحت 21 سنة بييجوا معاك بفيزا K-2",
             "لو الجواز ما تمش في 90 يوم لازم تغادر أمريكا"],
      req=["الطرف الأمريكي مواطن (مش مقيم دائم) وحر قانوناً للجواز",
           "مقابلة وجهاً لوجه مرة على الأقل في آخر سنتين",
           "نية حقيقية للجواز خلال 90 يوم من الدخول",
           "المواطن الأمريكي يقدم التماس I-129F ويتوافق عليه",
           "إثبات علاقة حقيقية: صور، محادثات، زيارات، خطط جواز"],
      docs=["جواز سفر ساري وشهادة ميلاد مترجمة",
            "إثبات المقابلة الشخصية: أختام سفر، صور مع بعض، حجوزات",
            "مستندات العلاقة: محادثات ومكالمات وهدايا وزيارات",
            "شهادات حسن سير وسلوك وكشف طبي معتمد",
            "إقرار كفالة مالية من الطرف الأمريكي"],
      steps=["المواطن الأمريكي يقدم التماس I-129F لإدارة الهجرة",
             "بعد الموافقة الملف بيتحول للسفارة في بلدك",
             "تملأ نموذج DS-160 وتدفع الرسوم وتحجز المقابلة",
             "تعمل الكشف الطبي وتحضر المقابلة بمستندات العلاقة",
             "تسافر أمريكا وتتجوزوا خلال 90 يوم وتقدموا تعديل الوضع"],
      fees="رسم التماس I-129F حوالي 675 دولار، ورسم الفيزا في السفارة 265 دولار، وبعد الجواز رسم تعديل الوضع I-485 حوالي 1,440 دولار، غير الكشف الطبي.",
      time="العملية كلها غالباً من سنة لسنة ونص حسب ضغط إدارة الهجرة والسفارة.",
      source_name="USCIS ووزارة الخارجية الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-marriage", icon="👫", name="الجواز CR-1/IR-1",
      title="فيزا الجواز CR-1 وIR-1 لأمريكا",
      desc="متجوز مواطن أو مقيم أمريكي؟ طريقك للجرين كارد خطوة بخطوة",
      intro="لو متجوز مواطن أمريكي، طريقك هو فيزا الجواز: CR-1 لو جوازكم أقل من سنتين (جرين كارد مشروط سنتين)، وIR-1 لو جوازكم عدى سنتين (جرين كارد 10 سنين على طول). أزواج المواطنين الأمريكان من فئة الأقارب المباشرين، يعني مفيش طابور انتظار لرقم فيزا. أما أزواج المقيمين الدائمين ففئتهم F2A ومرتبطة بنشرة الفيز الشهرية. العملية بتبدأ بالتماس I-130 وبعدين مركز الفيز الوطني NVC وبعدين مقابلة في السفارة.",
      who="لأزواج وزوجات المواطنين الأمريكان والمقيمين الدائمين اللي عايزين يعيشوا مع بعض في أمريكا.",
      specs=["زوج المواطن الأمريكي: قريب مباشر من غير طابور أرقام فيز",
             "CR-1 لو الجواز أقل من سنتين: إقامة مشروطة سنتين وبعدين إزالة شروط",
             "IR-1 لو الجواز سنتين أو أكتر: جرين كارد 10 سنين مباشرة",
             "زوج المقيم الدائم فئته F2A وانتظارها حسب نشرة الفيز",
             "الجواز لازم يكون حقيقي ومثبت بأدلة حياة مشتركة"],
      req=["جواز قانوني ساري والطرفين أحرار وقت الجواز",
           "الطرف الأمريكي يقدم التماس I-130 ويتوافق عليه",
           "إثبات علاقة جواز حقيقية مش جواز مصلحة",
           "كفالة مالية Affidavit of Support بدخل كافي من الطرف الأمريكي",
           "كشف طبي وشهادات حسن سير وسلوك"],
      docs=["قسيمة الجواز مترجمة وشهادات ميلاد الطرفين",
            "أدلة الحياة المشتركة: صور، حسابات مشتركة، عقد سكن، أولاد",
            "مستندات الكفالة المالية وإقرارات ضرائب الطرف الأمريكي",
            "شهادات حسن سير وسلوك من كل بلد عشت فيها",
            "صور شخصية وجواز سفر ساري"],
      steps=["الطرف الأمريكي يقدم التماس I-130 لإدارة الهجرة",
             "بعد الموافقة الملف بيروح مركز الفيز الوطني NVC",
             "ترفع المستندات والكفالة المالية أونلاين وتدفع الرسوم",
             "يتحدد معاد مقابلة في السفارة وتعمل الكشف الطبي",
             "تستلم فيزا الهجرة وتسافر — الجرين كارد بيوصلك بالبريد بعد الدخول"],
      fees="رسم التماس I-130 حوالي 675 دولار ورقي أو 625 أونلاين، ورسم فيزا الهجرة 325 دولار للفرد، ورسم مراجعة الكفالة المالية 120 دولار، غير الكشف الطبي ورسم إصدار الجرين كارد.",
      time="أزواج المواطنين غالباً من سنة لسنة ونص، وأزواج المقيمين أطول حسب نشرة الفيز.",
      source_name="USCIS ووزارة الخارجية الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-parents", icon="👨‍👩‍👦", name="لم شمل الأهل IR-5",
      title="لم شمل الأهل IR-5 لأمريكا",
      desc="ابنك أو بنتك مواطن أمريكي فوق 21 سنة؟ يقدر يجيبك تعيش معاه",
      intro="لو ابنك أو بنتك مواطن أمريكي وعمره 21 سنة أو أكتر، يقدر يقدم لك على إقامة دائمة في أمريكا بفئة IR-5. الأهل من فئة الأقارب المباشرين، يعني مفيش طابور انتظار لرقم فيزا — العملية بتمشي على طول من التماس I-130 لمركز الفيز الوطني لمقابلة السفارة. كل أب وأم ليهم التماس منفصل ورسوم منفصلة، ولازم الابن أو البنت يثبت دخل كافي للكفالة المالية أو يجيب كفيل مشارك.",
      who="لآباء وأمهات المواطنين الأمريكان اللي عمرهم 21 سنة أو أكتر وعايزين يعيشوا مع أولادهم في أمريكا.",
      specs=["قريب مباشر: مفيش طابور أرقام فيز ولا انتظار سنين",
             "كل أب وأم ليهم التماس I-130 منفصل",
             "جرين كارد 10 سنين من أول يوم دخول",
             "الإخوة والأخوات ما بيجوش مع الأهل — ليهم فئة منفصلة F4"],
      req=["الابن أو البنت مواطن أمريكي وعمره 21 سنة أو أكتر",
           "إثبات علاقة الأبوة بشهادة ميلاد الابن أو البنت",
           "كفالة مالية بدخل كافي من الابن أو كفيل مشارك",
           "كشف طبي وشهادات حسن سير وسلوك للأهل",
           "التماس I-130 منفصل لكل أب وأم"],
      docs=["شهادة ميلاد الابن أو البنت تثبت العلاقة، مترجمة",
            "جواز سفر الأهل وشهادات ميلادهم",
            "مستندات الكفالة المالية وإقرارات ضرائب الابن",
            "شهادات حسن سير وسلوك وكشف طبي معتمد",
            "قسيمة جواز الأهل لو متجوزين"],
      steps=["الابن أو البنت يقدم التماس I-130 لكل أب وأم",
             "بعد الموافقة الملف بيروح مركز الفيز الوطني NVC",
             "رفع المستندات والكفالة المالية ودفع الرسوم أونلاين",
             "مقابلة في السفارة وكشف طبي للأهل",
             "استلام فيزا الهجرة والسفر — الجرين كارد بييجي بالبريد"],
      fees="رسم التماس I-130 حوالي 675 دولار لكل أب أو أم، ورسم فيزا الهجرة 325 دولار للفرد، ورسم مراجعة الكفالة 120 دولار، غير الكشف الطبي.",
      time="غالباً من سنة لسنة ونص من تقديم الالتماس لحد السفر.",
      source_name="USCIS ووزارة الخارجية الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-family", icon="👪", name="لم شمل العيلة F1-F4",
      title="لم شمل العيلة F1 وF2A وF2B وF3 وF4 لأمريكا",
      desc="إخوة وأبناء بالغين وأزواج مقيمين — الفئات وطوابير الانتظار",
      intro="فئات لم شمل العيلة اللي ليها طابور انتظار سنوي هي: F1 الأبناء غير المتجوزين فوق 21 سنة للمواطنين، وF2A أزواج وأولاد المقيمين الدائمين تحت 21 سنة، وF2B الأبناء غير المتجوزين فوق 21 سنة للمقيمين، وF3 الأبناء المتجوزين للمواطنين، وF4 إخوة وأخوات المواطنين. كل فئة ليها عدد فيز محدود كل سنة، وتاريخ أولويتك بيتحجز يوم تقديم التماس I-130، وبتتابع دورك في نشرة الفيز الشهرية (Visa Bulletin) حسب فئتك وبلد ميلادك.",
      who="لأقارب المواطنين والمقيمين الدائمين في أمريكا: إخوة، أبناء بالغين، وأزواج وأولاد المقيمين.",
      specs=["F2A أسرع فئة غالباً: أزواج وأولاد المقيمين تحت 21 سنة",
             "F4 إخوة المواطنين أطول طابور — انتظار ممكن يوصل لسنين طويلة",
             "تاريخ الأولوية هو تاريخ تقديم I-130 وبيحدد دورك في الطابور",
             "الجواز أو الطلاق أو بلوغ الأولاد 21 سنة ممكن يغيّر فئتك أو يلغيها",
             "متابعة نشرة الفيز الشهرية أساسية لمعرفة دورك"],
      req=["قريبك في أمريكا مواطن أو مقيم دائم حسب الفئة",
           "تقديم التماس I-130 لحجز تاريخ الأولوية بدري",
           "إثبات علاقة القرابة بمستندات رسمية مترجمة",
           "كفالة مالية بدخل كافي عند وصول دورك",
           "الحفاظ على الحالة اللي دخلت بيها الفئة (زي عدم الجواز في F1 وF2B)"],
      docs=["شهادات ميلاد تثبت علاقة القرابة، مترجمة",
            "جواز سفر ساري وشهادات ميلاد وجواز حسب الحالة",
            "مستندات الكفالة المالية عند مرحلة مركز الفيز الوطني",
            "شهادات حسن سير وسلوك وكشف طبي",
            "إثبات جنسية أو إقامة قريبك في أمريكا"],
      steps=["قريبك يقدم التماس I-130 ويحجز تاريخ أولويتك",
             "تتابع نشرة الفيز الشهرية لحد ما تاريخك يقرب",
             "الملف بيتحول لمركز الفيز الوطني وترفع المستندات والكفالة",
             "مقابلة في السفارة وكشف طبي",
             "استلام فيزا الهجرة والسفر لأمريكا"],
      fees="رسم التماس I-130 حوالي 675 دولار، ورسم فيزا الهجرة 325 دولار للفرد، ورسم مراجعة الكفالة 120 دولار، غير الكشف الطبي.",
      time="بيختلف جداً حسب الفئة وبلد الميلاد: F2A أسرعهم، وF3 وF4 انتظارهم سنين طويلة — تابع نشرة الفيز الشهرية لآخر تحديث.",
      source_name="USCIS ووزارة الخارجية الأمريكية — نشرة الفيز الشهرية",
      source_url="https://travel.state.gov",
      videos=[]),
 dict(slug="visa-dv-lottery", icon="🎰", name="قرعة الهجرة DV",
      title="قرعة الهجرة الأمريكية DV Lottery — الجرين كارد العشوائي",
      desc="مواعيد الفتح والقفل، النتيجة، أرقام القضايا وخطوات ما بعد الفوز",
      intro="قرعة الهجرة الأمريكية (Diversity Visa Lottery) بتوزع حوالي 55 ألف جرين كارد كل سنة بالقرعة على مواطني دول نسبة هجرتها لأمريكا قليلة — ومصر من الدول المؤهلة عادة. التسجيل بيفتح مرة واحدة في السنة غالباً في أكتوبر ونوفمبر، والنتيجة بتظهر في مايو اللي بعده على الموقع الرسمي بس. ومن قرعة DV-2027 بقى فيه رسم تسجيل رمزي 1 دولار وصورة جواز سفر مطلوبة مع التسجيل. الفوز في القرعة مش معناه الجرين كارد مضمون: لازم تكمل نموذج DS-260 وتعدي المقابلة والكشف الطبي، وعدد الفائزين أكبر من عدد الفيز، فالسرعة في التقديم بعد الفوز مهمة جداً.",
      who="لأي حد من دولة مؤهلة معاه ثانوية عامة أو خبرة شغل مؤهلة وعايز فرصة إقامة دائمة في أمريكا.",
      specs=["التسجيل على الموقع الرسمي dvprogram.state.gov بس، وبرسم رمزي 1 دولار من قرعة DV-2027",
             "حوالي 55 ألف فيزا هجرة كل سنة بتتوزع بالقرعة",
             "شرط التعليم: ثانوية عامة على الأقل، أو سنتين خبرة في مهنة مؤهلة آخر 5 سنين",
             "رقم قضيتك (Case Number) بيحدد معاد مقابلتك حسب نشرة الفيز",
             "الفوز مش ضمان: لازم مقابلة وكشف طبي واكتمال العدد قبل نهاية السنة المالية"],
      req=["جنسية دولة مؤهلة في سنة التقديم (مصر مؤهلة عادة)",
           "ثانوية عامة على الأقل أو خبرة شغل مؤهلة سنتين",
           "صورة شخصية بالمواصفات الدقيقة المطلوبة — أغلب الرفض من الصورة",
           "تسجيل واحد بس لكل شخص — التسجيل المكرر بيلغيك",
           "الاحتفاظ برقم التأكيد بعد التسجيل عشان تشوف النتيجة"],
      docs=["جواز سفر ساري عند مرحلة المقابلة",
            "شهادة الثانوية أو إثبات خبرة الشغل المؤهلة، مترجمة",
            "شهادة ميلاد وقسيمة جواز وشهادات ميلاد الأولاد",
            "شهادات حسن سير وسلوك وكشف طبي معتمد",
            "إثبات قدرة مالية أو كفالة حسب طلب السفارة"],
      steps=["تسجل في فترة فتح القرعة على الموقع الرسمي بس وتحتفظ برقم التأكيد",
             "تشوف النتيجة في مايو على نفس الموقع برقم التأكيد",
             "لو فزت، تملأ نموذج DS-260 أونلاين بسرعة",
             "تتابع نشرة الفيز لحد ما رقم قضيتك يبقى دوره في المقابلات",
             "تعمل الكشف الطبي وتحضر المقابلة وتدفع رسم الفيزا 330 دولار"],
      fees="رسم التسجيل 1 دولار بس على الموقع الرسمي من قرعة DV-2027 — أي حد يطلب مبلغ أكبر أو يسجلك من موقع تاني نصاب. لو فزت ووصلت للمقابلة، رسم فيزا الهجرة 330 دولار للفرد غير الكشف الطبي.",
      time="التسجيل في الخريف غالباً، والنتيجة في مايو، والمقابلات من أكتوبر لسبتمبر اللي بعده حسب رقم القضية.",
      source_name="وزارة الخارجية الأمريكية — برنامج قرعة الهجرة",
      source_url="https://dvprogram.state.gov",
      videos=[]),
]))

USA_VISA_GROUPS.append(("🛡️ أنواع خاصة", [
 dict(slug="asylum", icon="🛡️", name="اللجوء",
      title="اللجوء في أمريكا — الحماية من الاضطهاد",
      desc="مين يستحق اللجوء، مهلة السنة، والمقابلة وتصريح الشغل",
      intro="اللجوء حماية قانونية للي موجودين داخل أمريكا أو على حدودها وخايفين يرجعوا بلدهم بسبب اضطهاد بسبب العرق أو الدين أو الجنسية أو الرأي السياسي أو الانتماء لفئة اجتماعية معينة. الطلب بيتقدم بنموذج I-589، وغالباً لازم يتقدم خلال سنة واحدة من دخول أمريكا إلا في ظروف استثنائية. فيه طريقين: لجوء إيجابي عند مكتب لجوء تابع لإدارة الهجرة لو وضعك قانوني، ولجوء دفاعي قدام قاضي هجرة لو إنت في إجراءات ترحيل. بعد سنة من منح اللجوء تقدر تقدم على الجرين كارد.",
      who="للي داخل أمريكا أو على حدودها وعندهم خوف حقيقي وموثق من الاضطهاد في بلدهم للأسباب القانونية المحددة.",
      specs=["الطلب غالباً لازم يتقدم خلال سنة من دخول أمريكا",
             "تصريح الشغل ممكن بعد 150 يوم من تقديم الطلب بشروط",
             "بعد سنة من منح اللجوء تقدر تقدم على الإقامة الدائمة",
             "الزوجة والأولاد تحت 21 سنة ممكن يدخلوا في طلبك",
             "اللجوء مش طريق هجرة اقتصادية — لازم اضطهاد موثق بالأدلة"],
      req=["وجودك داخل أمريكا أو عند منفذ دخول أمريكي",
           "خوف حقيقي من اضطهاد بسبب عرق أو دين أو جنسية أو رأي سياسي أو فئة اجتماعية",
           "تقديم نموذج I-589 خلال سنة من الدخول غالباً",
           "أدلة تدعم قصتك: مستندات، شهادات، تقارير عن بلدك",
           "حضور البصمات والمقابلة أو جلسات المحكمة في مواعيدها"],
      docs=["نموذج I-589 مكتمل بدقة وبمساعدة محامي هجرة غالباً",
            "بيان شخصي مفصل بقصتك وأسباب خوفك",
            "أدلة: صور، مستندات رسمية، تقارير طبية أو صحفية، شهادات شهود",
            "تقارير منظمات حقوقية عن أوضاع بلدك",
            "هوية وجواز سفر ومستندات الأسرة"],
      steps=["تستشير محامي هجرة متخصص في اللجوء فوراً",
             "تقدم نموذج I-589 قبل ما تعدي سنة على دخولك",
             "تعمل البصمات وتستنى معاد المقابلة أو جلسة المحكمة",
             "تقدم طلب تصريح شغل بعد 150 يوم لو مستوفي الشروط",
             "تحضر المقابلة أو الجلسة وتقدم أدلتك — والقرار ممكن ياخد وقت طويل"],
      fees="رسوم جديدة رمزية اتفرضت على طلبات اللجوء وتصاريح الشغل المرتبطة بيها من 2025 — راجع الموقع الرسمي لآخر تحديث للرسوم. التكلفة الأكبر غالباً أتعاب المحامي.",
      time="قوائم انتظار المقابلات والمحاكم طويلة وبتختلف من مدينة للتانية — ممكن توصل لسنين.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-u", icon="🤝", name="ضحايا الجرائم U",
      title="فيزا ضحايا الجرائم U في أمريكا",
      desc="حماية وإقامة لضحايا جرائم معينة ساعدوا الشرطة في التحقيق",
      intro="فيزا U حماية لضحايا جرائم معينة وقعت داخل أمريكا — زي العنف الأسري والاعتداء والخطف والابتزاز — اللي عانوا ضرر جسدي أو نفسي كبير وساعدوا الشرطة أو جهات التحقيق في القضية. الشرط الأساسي شهادة من جهة إنفاذ القانون (نموذج I-918 Supplement B) تثبت إنك ضحية ومتعاون. الفيزا ليها سقف 10 آلاف في السنة للمتقدمين الرئيسيين، ففيه قائمة انتظار، لكن اللي بيتحط على القائمة بياخد حماية وتصريح شغل مؤقت غالباً. بعد 3 سنين إقامة مستمرة بوضع U تقدر تقدم على الجرين كارد.",
      who="لضحايا جرائم مؤهلة داخل أمريكا اللي تعاونوا مع الشرطة أو النيابة في التحقيق أو المحاكمة.",
      specs=["لازم شهادة تعاون من جهة إنفاذ قانون أمريكية (Supplement B)",
             "سقف 10,000 فيزا سنوياً للمتقدمين الرئيسيين وقائمة انتظار طويلة",
             "الوضع لمدة 4 سنين غالباً مع تصريح شغل",
             "بعد 3 سنين إقامة مستمرة تقدر تقدم على الجرين كارد",
             "الزوجة والأولاد ممكن يدخلوا كمشتقين بشروط"],
      req=["كنت ضحية جريمة مؤهلة وقعت داخل أمريكا",
           "عانيت ضرر جسدي أو نفسي كبير بسبب الجريمة",
           "عندك معلومات عن الجريمة وساعدت أو بتساعد جهات التحقيق",
           "شهادة Supplement B موقعة من جهة إنفاذ القانون",
           "الجريمة خالفت قوانين أمريكية أو وقعت في أمريكا"],
      docs=["نموذج I-918 وشهادة Supplement B الأصلية",
            "بيان شخصي مفصل باللي حصل لك",
            "تقارير شرطة ومحاضر ومستندات القضية",
            "تقارير طبية أو نفسية عن الضرر",
            "هوية ومستندات الأسرة المشتقة"],
      steps=["تبلغ الشرطة وتتعاون في التحقيق وتطلب شهادة Supplement B",
             "تقدم نموذج I-918 لإدارة الهجرة مع الأدلة",
             "تعمل البصمات وتستنى قرار قائمة الانتظار أو الفيزا",
             "تستلم تصريح الشغل ووضع U لما يتوافق عليك",
             "بعد 3 سنين تقدم على الجرين كارد لو مستوفي الشروط"],
      fees="نموذج I-918 نفسه من غير رسوم تقديم. ممكن تكون فيه رسوم جانبية لبعض النماذج المصاحبة — راجع الموقع الرسمي لآخر تحديث.",
      time="قائمة الانتظار طويلة بسبب السقف السنوي — القرار النهائي ممكن ياخد سنين، والحماية المؤقتة بتيجي قبلها غالباً.",
      source_name="USCIS — إدارة الهجرة الأمريكية",
      source_url="https://www.uscis.gov",
      videos=[]),
 dict(slug="visa-transit", icon="✈️", name="العبور والطاقم C وD",
      title="فيزا العبور C وفيزا طاقم الطيران والسفن D لأمريكا",
      desc="ترانزيت في مطار أمريكي أو شغل على طيارة أو سفينة",
      intro="فيزا C-1 للعبور الفوري من أمريكا في طريقك لبلد تالتة — أمريكا ما عندهاش عبور من غير فيزا، فحتى لو ترانزيت ساعات في مطار أمريكي غالباً محتاج فيزا عبور أو فيزا سياحة. وفيزا D لأفراد طاقم الطيارات والسفن اللي بيشتغلوا على وسيلة نقل داخلة أمريكا، وغالباً بتطلع مجمعة C1/D. الطاقم لازم يغادر مع وسيلته أو في المعاد المحدد، وممنوع يشتغل شغل تاني على الأرض.",
      who="للمسافرين اللي رحلتهم بتعدي على مطار أمريكي ترانزيت، ولأفراد طاقم الطيران والملاحة البحرية.",
      specs=["C-1 عبور فوري ومباشر لبلد تالتة — مش زيارة ولا سياحة",
             "D لطاقم الطيارات والسفن أثناء الخدمة بس",
             "الطاقم بيقعد فترة قصيرة محددة ولازم يغادر في معاده",
             "فيزا السياحة B1/B2 بتغطي العبور كمان لو معاك"],
      req=["لـ C-1: تذكرة مؤكدة لبلد تالتة ونية عبور فوري",
           "لـ D: شغل فعلي كفرد طاقم على طيارة أو سفينة داخلة أمريكا",
           "جواز سفر ساري وتعبئة DS-160",
           "إثبات إنك هتغادر أمريكا في المعاد المحدد",
           "خطاب من شركة الطيران أو الملاحة للطاقم"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "حجز طيران مؤكد لوجهتك النهائية للعبور",
            "خطاب جهة الشغل وبطاقة الطاقم لأفراد الطاقم",
            "فيزا أو إقامة بلد الوجهة لو مطلوبة"],
      steps=["تملأ DS-160 وتدفع رسم الفيزا",
             "تحجز مقابلة في السفارة الأمريكية",
             "تحضر المقابلة بمستندات السفر أو الشغل",
             "تستلم الفيزا وتسافر حسب خط رحلتك أو جدول خدمتك"],
      fees="رسم الفيزا 185 دولار لفئات العبور والطاقم C-1 وD.",
      time="معاد المقابلة بيختلف من سفارة للتانية — قدم بدري قبل سفرك.",
      source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
      source_url="https://travel.state.gov",
      videos=[]),
 dict(slug="visa-special", icon="🎥", name="الإعلام والمنظمات I وG",
      title="فيزا الإعلام I وفيزا المنظمات الدولية G لأمريكا",
      desc="صحفيين وإعلاميين وموظفين منظمات دولية زي الأمم المتحدة",
      intro="فيزا I للإعلاميين والصحفيين اللي جايين أمريكا في مهمة إعلامية لوسيلة إعلام أجنبية: مراسلين، مصورين، وفرق إنتاج أخبار ووثائقيات. وفيزا G لموظفين الحكومات الأجنبية والمنظمات الدولية المعتمدة في أمريكا زي الأمم المتحدة والبنك الدولي وصندوق النقد، وعائلاتهم. الفئتين مرتبطين بالمهمة الرسمية نفسها، ومدة الإقامة حسب المهمة، والشغل بره نطاق المهمة ممنوع.",
      who="للصحفيين والإعلاميين في مهام رسمية، ولموظفين المنظمات الدولية والحكومات الأجنبية المعتمدين في أمريكا.",
      specs=["I للإعلاميين في مهمة لوسيلة إعلام أجنبية — مش لصناع محتوى مستقلين غالباً",
             "G لموظفين منظمات دولية وحكومات أجنبية معتمدة وعائلاتهم",
             "الإقامة مرتبطة بمدة المهمة الرسمية",
             "الزوجة والأولاد بييجوا معاك بنفس الفئة غالباً"],
      req=["لـ I: عقد أو تكليف من وسيلة إعلام أجنبية ومهمة إعلامية محددة",
           "لـ G: اعتماد رسمي من منظمة دولية أو حكومة أجنبية",
           "جواز سفر ساري وتعبئة DS-160",
           "إثبات طبيعة المهمة ومدتها في أمريكا",
           "خطاب رسمي من جهة الشغل أو المنظمة"],
      docs=["جواز سفر ساري وصفحة تأكيد DS-160",
            "خطاب تكليف من وسيلة الإعلام أو المنظمة الدولية",
            "بطاقة صحفية أو إثبات اعتماد رسمي",
            "تفاصيل المهمة ومدتها ومكانها"],
      steps=["تجهز خطاب التكليف أو الاعتماد الرسمي",
             "تملأ DS-160 وتدفع الرسوم لو مطلوبة",
             "تحجز مقابلة في السفارة الأمريكية",
             "تحضر المقابلة بالمستندات الرسمية",
             "تستلم الفيزا وتسافر لمهمتك"],
      fees="رسم فيزا الإعلام I حوالي 185 دولار، وفيز G الرسمية غالباً معفاة من رسم المقابلة — راجع الموقع الرسمي لآخر تحديث للرسوم.",
      time="معاد المقابلة بيختلف من سفارة للتانية، والمهام الرسمية العاجلة ممكن تطلب تعجيل.",
      source_name="وزارة الخارجية الأمريكية (travel.state.gov)",
      source_url="https://travel.state.gov",
      videos=[]),
]))

# --------------------------------- individual visa pages: all countries --
# Mohamed's expansion (Dec 2026): every country dissected visa by visa,
# same template as the USA. USA data lives above (USA_VISA_GROUPS); the
# other 15 countries live in content_parts/<slug>.py (GROUPS +
# STATUS_LINES), loaded by load_content_parts() at build time and merged
# into VISA_GROUPS / STATUS. To update a status line daily: edit STATUS
# below (USA + category pages) or STATUS_LINES in the country's part file.
VISA_GROUPS = {"usa": USA_VISA_GROUPS}  # slug -> [(group_name, [page dicts])]

def load_content_parts():
    import importlib.util
    parts_dir = os.path.join(ROOT, "content_parts")
    if not os.path.isdir(parts_dir):
        return
    for s in ORDER:
        if s == "usa":
            continue
        path = os.path.join(parts_dir, f"{s}.py")
        if not os.path.exists(path):
            continue
        spec = importlib.util.spec_from_file_location(f"content_part_{s}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        VISA_GROUPS[s] = mod.GROUPS
        STATUS.update(getattr(mod, "STATUS_LINES", {}))

def dropdown_items(slug):
    # Grouped individual-visa items for a country's category dropdown.
    out = ""
    for group, pages in VISA_GROUPS.get(slug, []):
        out += f'<div class="cat-group">{group}</div>'
        for p in pages:
            out += (f'<a class="cat-item" href="/{slug}/{p["slug"]}/">'
                    f'<span class="cat-item-icon">{p["icon"]}</span>'
                    f'<span>{p["name"]}</span></a>')
    return out

def all_visas_section(c):
    # "كل أنواع فيز [الدولة]" grouped grid on the country hub page.
    slug = c["slug"]
    if slug == "usa":
        intro = ('أمريكا عندها عشرات أنواع الفيز، وكل نوع ليه صفحته لوحده هنا: '
                 'الحالة الحالية، المواصفات، المتطلبات، الورق المطلوب، والخطوات واحدة واحدة.')
    else:
        intro = (f'{c["name"]} عندها أنواع فيز كتير، وكل نوع ليه صفحته لوحده هنا: '
                 'الحالة الحالية، المواصفات، المتطلبات، الورق المطلوب، والخطوات واحدة واحدة.')
    out = (f'<section class="section" id="all-{slug}-visas">'
           f'<h2>{c["flag"]} كل أنواع فيز {c["name"]} بالتفصيل</h2>'
           f'<p>{intro}</p>')
    for group, pages in VISA_GROUPS.get(slug, []):
        cards = "".join(
            f'<a class="visa-card small" href="/{slug}/{p["slug"]}/">'
            f'<span class="visa-icon">{p["icon"]}</span>'
            f'<span class="visa-name">{p["name"]}</span>'
            f'<span class="visa-desc">{p["desc"]}</span></a>' for p in pages)
        out += f'<h3 class="visa-group-title">{group}</h3><div class="visa-grid">{cards}</div>'
    return out + '</section>'

def build_individual_pages(c):
    # One page per individual visa type, same template as category pages
    # (flag hero, specs/requirements/documents/steps/fees/video/source);
    # the page() wrapper adds the live status box, last-updated line and
    # country updates feed automatically.
    slug = c["slug"]
    for group, pages in VISA_GROUPS.get(slug, []):
        for p in pages:
            others = "".join(
                f'<a class="visa-card small" href="/{slug}/{q["slug"]}/">'
                f'<span class="visa-icon">{q["icon"]}</span>'
                f'<span class="visa-name">{q["name"]}</span></a>'
                for q in pages if q["slug"] != p["slug"])
            body = f'''
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>{p["icon"]} {p["title"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{slug}/">{c["name"]}</a> ← {p["name"]}</nav>
  <section class="section"><h2>إيه هي {p["title"]}؟</h2><p>{p["intro"]}</p>
  <p><strong>مناسبة لمين؟</strong> {p["who"]}</p></section>
  <section class="section"><h2>📌 مواصفات الفيزا</h2>{ul(p["specs"], "spec-list")}</section>
  <section class="section"><h2>✅ المتطلبات</h2>{ul(p["req"])}</section>
  <section class="section"><h2>🗂️ الورق المطلوب</h2>{ul(p["docs"], "doc-list")}</section>
  <section class="section"><h2>🪜 الخطوات واحدة واحدة</h2>{ol(p["steps"])}</section>
  <section class="section fees-box">
    <h2>💵 الرسوم ومدة المعالجة</h2>
    <p><strong>الرسوم:</strong> {p["fees"]}</p>
    <p><strong>مدة المعالجة:</strong> {p["time"]}</p>
    <p class="note">الرسوم والقوانين بتتغير — راجع الموقع الرسمي لآخر تحديث قبل ما تقدّم.</p>
  </section>
  {videos_block(p["videos"])}
  {apply_box(p, "visa", slug, p["slug"], f'/{slug}/{p["slug"]}/')}
  {walkthrough_block(f'/{slug}/{p["slug"]}/')}
  <section class="section"><h2>فيز تانية في نفس المجموعة ({group})</h2><div class="visa-grid">{others}</div>
  <p><a href="/{slug}/#all-{slug}-visas">{c["flag"]} شوف كل أنواع فيز {c["name"]}</a></p></section>
  <p class="source-line">المصدر: <a href="{p["source_url"]}" target="_blank" rel="noopener">{p["source_name"]}</a></p>
</div>'''
            ALL_PATHS.append(page(f'/{slug}/{p["slug"]}/', f'{p["title"]} — المتطلبات والخطوات',
                f'{p["title"]}: الحالة الحالية، إيه هي، مناسبة لمين، مواصفات الفيزا، المتطلبات، الورق المطلوب، الخطوات واحدة واحدة، الرسوم ومدة المعالجة — شرح بسيط بالمصري.',
                body, active=f'/{slug}/'))

# ------------------------------------ practical walkthrough videos --
# Mohamed (Dec 2026): every visa page gets a "شرح عملي بالفيديو" block —
# a video walking through the ACTUAL official application screen by
# screen ("اكتب اسمك هنا، دوس هنا، قدم هنا"), which writing alone can't
# show. Produced gradually (most-searched visas first); when a video is
# published, add ONE entry here and re-run build.py:
#   "/usa/visa-b1-b2/": {"youtube": "<video id or URL>", "facebook": "<reel URL>"},
# Pages without an entry show the "coming soon" subscribe/follow block.
WALKTHROUGH = {
    "/usa/visa-b1-b2/": {"youtube": "https://www.youtube.com/watch?v=djEwGD_kN1I",
                         "facebook": "https://facebook.com/reel/1503920954950864/"},
    "/usa/visa-dv-lottery/": {"youtube": "https://www.youtube.com/watch?v=6GoHIHi5a2E",
                              "facebook": "https://facebook.com/reel/1017360497503097/"},
    "/canada/visa-express-entry/": {"youtube": "https://www.youtube.com/watch?v=MOh71qO2DQg",
                                    "facebook": "https://facebook.com/reel/1662608858604744/"},
    "/australia/visa-189/": {"youtube": "https://www.youtube.com/watch?v=18mrxa66jHI",
                             "facebook": "https://facebook.com/reel/1213272041128736/"},
    "/canada/visa-visitor/": {"youtube": "https://www.youtube.com/watch?v=0RVW8pufFqc",
                              "facebook": "https://facebook.com/reel/2254636408814512/"},
    "/scholarships/gates-cambridge-2027/": {"youtube": "https://www.youtube.com/watch?v=tU7AcxAK9mk",
                              "facebook": "https://facebook.com/reel/1738917177825580/"},
    "/jobs/canada-carpenter-surrey-2026/": {"youtube": "https://www.youtube.com/watch?v=7VsrzBbXgZk",
                              "facebook": "https://facebook.com/reel/2271522140061138/"},
    "/germany/visa-chancenkarte/": {"youtube": "https://www.youtube.com/watch?v=j0QqRCcnIj4",
                              "facebook": "https://facebook.com/reel/1715921063282206/"},
    "/jobs/usa-landscape-laborer-colorado-h2b/": {"youtube": "https://www.youtube.com/watch?v=EnkuwBt2gVM",
                              "facebook": "https://facebook.com/reel/2376898529730527/"},
    "/scholarships/usa-global-ugrad-exchange-2027/": {"youtube": "https://www.youtube.com/watch?v=VvBpEKE20jI",
                              "facebook": "https://facebook.com/reel/1694703062091591/"},
    "/usa/visa-f1/": {"youtube": "https://www.youtube.com/watch?v=rb-ZniLwA60",
                              "facebook": "https://facebook.com/reel/5832158590341680/"},
    "/jobs/canada-chef-windsor-2026/": {"youtube": "https://www.youtube.com/watch?v=g_2_pm3E0K0",
                              "facebook": "https://facebook.com/reel/1476097544498713/"},
    "/scholarships/canada-york-pise-2027/": {"youtube": "https://www.youtube.com/watch?v=cuXQUToH_Fw",
                              "facebook": "https://facebook.com/reel/1914917089649565/"},
    "/canada/visa-study-permit/": {"youtube": "https://www.youtube.com/watch?v=vaxB2iUslkM",
                              "facebook": "https://facebook.com/reel/1181815527715142/"},
    "/jobs/australia-griffith-bioinformatics-research-fellow-2027/": {"youtube": "https://www.youtube.com/watch?v=HNoUWfiWvUI",
                              "facebook": "https://facebook.com/reel/934276459676387/"},
    "/scholarships/australia-sydney-rtp-research/": {"youtube": "https://www.youtube.com/watch?v=MtBP5pHM0ys",
                              "facebook": "https://facebook.com/reel/2401272800617981/"},
    "/australia/visa-500/": {"youtube": "https://www.youtube.com/watch?v=7Lx2zW-76SI"},
    "/jobs/germany-jena-linguistics-doctoral-2027/": {"youtube": "https://www.youtube.com/watch?v=KiP7_XfUCRs",
                              "facebook": "https://facebook.com/reel/1726314452174858/"},
    "/scholarships/germany-diw-economics-phd-2027/": {"youtube": "https://www.youtube.com/watch?v=LaXojGQLmvg"},
    "/germany/visa-blue-card/": {"youtube": "https://www.youtube.com/watch?v=MBifnRk5i0U"},
    "/jobs/uk-gosh-senior-cardiac-physiologist-2026/": {"youtube": "https://www.youtube.com/watch?v=48AtQaKHK-Y"},
    "/scholarships/uk-weidenfeld-hoffmann-oxford/": {"youtube": "https://www.youtube.com/watch?v=kbkWMFIizyQ"},
    "/jobs/new-zealand-international-midwife/": {"youtube": "https://www.youtube.com/watch?v=aIaZj7D_wwE",
                              "facebook": "https://facebook.com/reel/1972832153687475/"},
    "/scholarships/new-zealand-auckland-doctoral/": {"youtube": "https://www.youtube.com/watch?v=l398zply1-U"},
    "/jobs/spain-jaen-researcher-computer-science-2026/": {"youtube": "https://www.youtube.com/watch?v=aiul1MQrVvU",
                              "facebook": "https://facebook.com/reel/1866400677999499/"},
    "/scholarships/spain-esade-talent-scholarships-mres-2027/": {"youtube": "https://www.youtube.com/watch?v=U59WT4Nk3tk"},
    "/spain/visa-nomad/": {"youtube": "https://www.youtube.com/watch?v=j895errzY3s"},
    "/scholarships/portugal-hygieia-erasmus-mundus-health-wellbeing/": {"youtube": "https://www.youtube.com/watch?v=ghGIXMzGuW4"},
    "/jobs/portugal-porto-nereus-research-grant-2026/": {"youtube": "https://www.youtube.com/watch?v=AdfePHxVJi4",
                              "facebook": "https://facebook.com/reel/1738020934471957/"},
    "/scholarships/netherlands-radboud-scholarship/": {"youtube": "https://www.youtube.com/watch?v=A2a55-i75MU",
                              "facebook": "https://facebook.com/reel/2490169028433091/"},
    "/jobs/usa-uc-san-diego-project-scientist-internet-measurement-2026/": {"youtube": "https://www.youtube.com/watch?v=lTCCUKaFPss"},
    "/scholarships/usa-yale-need-based-scholarship-2027/": {"youtube": "https://www.youtube.com/watch?v=_vFQutjOTnk"},
    "/egypt/passport-renewal/": {"youtube": "https://www.youtube.com/watch?v=rnyqi3XaSDg"},
    "/egypt/visa-tourist-evisa/": {"youtube": "https://www.youtube.com/watch?v=IMSuBmSCM74"},
    "/jobs/egypt-egyptair-marketing-specialist-a43-2026/": {"youtube": "https://www.youtube.com/watch?v=MW0fy6E3gOI"},
    "/scholarships/egypt-kayan-university-full-scholarship-2026/": {"youtube": "https://www.youtube.com/watch?v=KfPebHKZgoA"},
    "/canada/asylum/": {"youtube": "https://www.youtube.com/watch?v=ys_1TwmtWps"},
    "/usa/asylum/": {"youtube": "https://www.youtube.com/watch?v=6SXqPBaT2vo"},
}

def _yt_id(value):
    v = (value or "").strip()
    for marker in ("youtu.be/", "youtube.com/shorts/", "youtube.com/watch?v=",
                   "youtube.com/embed/"):
        if marker in v:
            return v.split(marker, 1)[1].split("?")[0].split("&")[0].split("/")[0]
    return v

def walkthrough_block(path):
    w = WALKTHROUGH.get(path) or {}
    yt = _yt_id(w.get("youtube", ""))
    fb = (w.get("facebook") or "").strip()
    head = '<h2>🎬 شرح عملي بالفيديو: التقديم خطوة بخطوة على الموقع الرسمي</h2>'
    if yt:
        fb_link = (f'<a class="fb-link" href="{fb}" target="_blank" rel="noopener">'
                   f'{FB_SVG} شوف نفس الفيديو على فيسبوك</a>' if fb else "")
        return (f'<section class="section walkthrough-box">{head}'
                f'<p class="video-intro">شوف التقديم عملي خطوة بخطوة على الموقع الرسمي — '
                f'شاشة شاشة: تكتب إيه فين، وتدوس فين، وتقدم إزاي 👇</p>'
                f'<div class="videos-grid"><div class="video-card"><div class="video-frame">'
                f'<iframe src="https://www.youtube.com/embed/{yt}" '
                f'title="شرح عملي بالفيديو: التقديم خطوة بخطوة على الموقع الرسمي" '
                f'loading="lazy" allow="accelerometer; autoplay; clipboard-write; '
                f'encrypted-media; picture-in-picture" allowfullscreen></iframe></div>'
                f'{fb_link}</div></div></section>')
    return ""  # no video yet: no placeholder (AdSense under-construction, Mohamed 2026-12-21)


# --------------------------------- direct official apply box (all pages) --
# Mohamed 2026-12-09: every immigration/job/scholarship page in ALL
# countries must end with a direct official apply link + how to fill the
# data step by step + where to go, not general info only. Per-page data
# may override via apply_url / apply_where / fill_steps keys; otherwise
# source_url is the official link and the fill guide is the concrete
# field-by-field default below.

# Deep apply links (Mohamed 2026-12-10): every apply button must open the
# specific item/form/service, not a general portal. Overrides live in
# apply_links_*.py modules: LINKS[(country_slug, page_slug)] =
# {url, where, fill, note}; PATTERNS = official-portal pre-filtered
# search templates {domain, template, keyword_map}. apply_box() consults
# them; build also emits assets/js/apply-deep-links.js so main.js can
# upgrade already-published pages without pushing every HTML file.
import glob as _al_glob, importlib as _al_il
DEEP_LINKS = {}
DEEP_PATTERNS = []
for _m in sorted(_al_glob.glob('apply_links_*.py')):
    _mod = _al_il.import_module(_m[:-3])
    DEEP_LINKS.update(getattr(_mod, 'LINKS', {}) or {})
    _pats = getattr(_mod, 'PATTERNS', []) or []
    DEEP_PATTERNS.extend(_pats.values() if isinstance(_pats, dict) else _pats)
APPLY_DEEP_JS = {}  # path -> {url, where, fill, note}

def _deep_override(item, kind, country_slug, page_slug):
    if country_slug and page_slug:
        ov = DEEP_LINKS.get((country_slug, page_slug))
        if ov:
            return ov
    # pattern fallback: pre-filtered official search for this occupation
    src = (item.get("apply_url") or item.get("source_url") or "")
    title = (item.get("title") or item.get("name") or "")
    field = item.get("field") or ""
    for pat in DEEP_PATTERNS:
        if pat.get("domain") and pat["domain"] in src:
            kw = None
            for ar, en in sorted((pat.get("keyword_map") or {}).items(), key=lambda kv: -len(kv[0])):
                if ar in title or ar in field:
                    kw = en; break
            if not kw:
                continue
            from urllib.parse import quote_plus
            _cc = (pat.get("country_map") or pat.get("country_codes") or {}).get(country_slug, country_slug or "")
            url = pat["template"].replace("{keyword}", quote_plus(kw))\
                .replace("{country}", str(_cc))\
                .replace("{country_code}", str(_cc))
            return {"url": url,
                    "where": pat.get("where", "التقديم أونلاين من نتائج البحث الرسمية دي — اختار الإعلان المناسب وافتحه وقدم من جواه."),
                    "fill": pat.get("fill"),
                    "note": pat.get("note", "اللينك بيفتح بحث البوابة الرسمية مفلتر على مهنتك ودولتك — اختار إعلان بعينه وقدم من صفحته.")}
    return None

def apply_box(item, kind="visa", country_slug=None, page_slug=None, path=None):
    url = (item.get("apply_url") or item.get("source_url") or "").strip()
    name = item.get("source_name") or "المصدر الرسمي"
    where = (item.get("apply_where") or "").strip()
    _ov = _deep_override(item, kind, country_slug, page_slug)
    _note = ""
    if _ov and _ov.get("url"):
        url = _ov["url"].strip()
        if _ov.get("where"):
            where = _ov["where"].strip()
        _note = (_ov.get("note") or "").strip()
        if path:
            _jsfill = _ov.get("fill") or item.get("fill_steps") or []
            if isinstance(_jsfill, str):
                _jsfill = [_jsfill]
            APPLY_DEEP_JS[path] = {"url": url, "where": where,
                                   "fill": _jsfill,
                                   "note": _note}
    if not url:
        return ""
    if kind == "jobs":
        head = "🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده"
        btn = "💼 دوس هنا وقدم على الشغلانة من المصدر الرسمي"
        default_where = "التقديم أونلاين من اللينك الرسمي ده بس. لو الإعلان طالب تقديم بالحضور أو بالبريد، العنوان بيبقى مكتوب في صفحة الإعلان الرسمية نفسها — ماتروحش أي عنوان يبعتهولك وسيط."
        default_fill = [
            "دوس على زرار التقديم الرسمي اللي تحت واتأكد إنك على موقع الجهة الرسمية أو صاحب الشغل نفسه، مش موقع وسيط شبيه",
            "اعمل حساب ببريدك الإلكتروني الشخصي وكلمة سر قوية، واحفظ بيانات الدخول عندك انت بس",
            "املأ الاسم وتاريخ الميلاد والجنسية زي جواز سفرك بالحرف، ورقم تليفون وبريد شغالين عشان الرد يوصلك",
            "ارفع سيرتك الذاتية محدثة بصيغة PDF، واكتب خبرتك ومؤهلك بصدق من غير مبالغة",
            "جاوب أسئلة الأهلية وتصريح الشغل بصراحة — الكذب فيها بيضيع الفرصة وبيعرضك للمنع",
            "راجع كل خانة قبل الإرسال، وبعدين ابعت واحفظ رقم أو إيميل تأكيد التقديم",
            "تابع حالة طلبك من حسابك على نفس الموقع الرسمي، وماتدفعش أي فلوس توظيف لحد — طلب الفلوس علامة نصب",
        ]
    elif kind == "scholarships":
        head = "🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده"
        btn = "🎓 دوس هنا وقدم على المنحة من المصدر الرسمي"
        default_where = "التقديم أونلاين من اللينك الرسمي ده بس. لو المنحة طالبة ورق أصلي بالبريد أو بالحضور، العنوان والمواعيد بيبقوا مكتوبين في صفحة المنحة الرسمية نفسها."
        default_fill = [
            "دوس على زرار التقديم الرسمي اللي تحت واتأكد إنك على موقع الجامعة أو الجهة المانحة الرسمي نفسه",
            "اعمل حساب ببريدك الإلكتروني الشخصي، وابدأ بدري عشان خطابات التوصية والترجمة بتاخد وقت",
            "املأ الاسم وتاريخ الميلاد والجنسية زي جواز سفرك بالحرف، وبيانات مؤهلك ودرجاتك زي شهاداتك بالظبط",
            "ارفع الشهادات وكشف الدرجات والسيرة الذاتية وخطاب الدافع بصيغة PDF واضحة، ومترجمة ومصدقة لو مطلوب",
            "اكتب خطاب الدافع بنفسك واربطه بهدفك الحقيقي، وماتنسخش كلام جاهز من الإنترنت",
            "راجع كل خانة وكل ملف قبل الإرسال، واتأكد إنك بعت قبل آخر معاد بتوقيت بلد المنحة",
            "احفظ رقم وإيميل تأكيد التقديم وتابع النتيجة من حسابك على نفس الموقع — وماتدفعش لحد يعدك بالقبول",
        ]
    else:
        head = "🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده"
        btn = "🌍 دوس هنا وابدأ التقديم من الموقع الرسمي"
        default_where = "التقديم من اللينك الرسمي ده. لو الإجراء محتاج حضور شخصي (سفارة أو قنصلية أو مكتب حكومي أو مركز تقديم معتمد)، احجز معادك من نفس الموقع الرسمي وخد الورق الأصلي معاك، وماتروحش أي عنوان من وسيط."
        default_fill = [
            "دوس على زرار التقديم الرسمي اللي تحت واتأكد إن عنوان الموقع هو الدومين الحكومي الرسمي، مش موقع شبيه بياخد رسوم زيادة",
            "اعمل حساب ببريدك الإلكتروني الشخصي وكلمة سر قوية، وكل بياناتك تبقى عندك انت بس",
            "املأ الاسم الأول واسم العيلة وتاريخ الميلاد والجنسية ورقم الجواز زي جواز سفرك بالحرف، من غير اختصارات",
            "اكتب عنوانك الحالي ورقم تليفونك وبريدك صح، وسبب السفر أو الإقامة وتواريخه زي خطتك الحقيقية",
            "ارفع الورق المطلوب بصيغة PDF أو صور واضحة، ومترجم ومصدق لو الصفحة الرسمية طالبة كده",
            "راجع كل خانة قبل الإرسال — غلطة في رقم الجواز أو تاريخ الميلاد ممكن ترفض الطلب كله",
            "ادفع الرسوم الرسمية بس من نفس الموقع واحتفظ بالإيصال ورقم الملف، واحجز معاد البصمات أو المقابلة لو اتطلب",
            "تابع حالة طلبك من حسابك على الموقع الرسمي، وماتحجزش سفر نهائي قبل صدور الفيزا أو التصريح، وماتدفعش لوسيط يعدك بنتيجة مضمونة",
        ]
    if _ov:
        # Per-page overrides (e.g. DV Lottery while registration is closed)
        if _ov.get("btn"):
            btn = _ov["btn"]
        if _ov.get("head"):
            head = _ov["head"]
    fill = (_ov.get("fill") if _ov else None) or item.get("fill_steps") or default_fill
    if isinstance(fill, str):
        fill = [fill]
    where_html = f'<p><strong>📍 تروح فين / تقدم منين:</strong> {where or default_where}</p>'
    return (f'<section class="section apply-box"><h2>{head}</h2>'
            f'<p><a class="apply-btn" href="{url}" target="_blank" rel="noopener">{btn} ←</a></p>'
            f'<p class="note">اللينك ده بيفتح {name} على الحاجة نفسها على طول — قدم منه هو بس، وماتدفعش فلوس لأي وسيط.{(" " + _note) if _note else ""}</p>'
            f'{where_html}'
            f'<h3>✍️ تملأ بياناتك إزاي واحدة واحدة</h3>{ol(fill)}</section>')

# ------------------------------------------------------- rendering (final) --
def social_icons(cls="social-icons"):
    return (f'<span class="{cls}">'
            f'<a href="{YT}" target="_blank" rel="noopener" aria-label="يوتيوب" title="يوتيوب">{YT_SVG}</a>'
            f'<a href="{FB}" target="_blank" rel="noopener" aria-label="فيسبوك" title="فيسبوك">{FB_SVG}</a></span>')

def ticker(limit=6):
    # Breaking-news bar (Mohamed's spec): slim red bar at the very top of
    # every page — "عاجل" badge + the latest UPDATES headlines scrolling
    # by, each headline a link straight to its article page. Driven by
    # UPDATES (newest first), so the daily workflow refreshes it with no
    # extra work: add one UPDATES line + re-run build.py. It sits ABOVE
    # the header and both stick while scrolling (Mohamed 2026-12-08):
    # ticker at top:0, header right below it — see --ticker-h in style.css.
    # The headline
    # list is duplicated once for a seamless CSS loop (duplicate hidden
    # from assistive tech and keyboard focus).
    items = UPDATES[:limit]
    if not items:
        return ""
    flags = {c["slug"]: c["flag"] for c in COUNTRIES}
    def group(hidden=False):
        parts = []
        for _date, slug, title, _text, link in items:
            flag = flags.get(slug, "🌍")
            tab = ' tabindex="-1"' if hidden else ""
            parts.append(f'<a class="ticker-item" href="{link}"{tab}>{flag} {html.escape(title)}</a>'
                         f'<span class="ticker-sep" aria-hidden="true">◆</span>')
        aria = ' aria-hidden="true"' if hidden else ""
        return f'<span class="ticker-group"{aria}>{"".join(parts)}</span>'
    # scroll speed ~55px/s whatever the headline lengths are
    dur = max(25, min(70, round(sum(len(u[2]) for u in items) * 0.19)))
    return (f'<div class="ticker" role="region" aria-label="آخر الأخبار والتحديثات">'
            f'<span class="ticker-badge"><span class="ticker-dot" aria-hidden="true"></span>عاجل</span>'
            f'<div class="ticker-viewport"><div class="ticker-track" '
            f'style="animation-duration:{dur}s">{group()}{group(hidden=True)}</div></div></div>\n')

def header(active=""):
    # Country chips across the top. Mohamed 2026-12-07 (hybrid): tapping/
    # hovering a country opens a small menu with نظرة عامة + the 3 sections
    # (هجرة/عمل/دراسة); the country gateway page with its 3 cards stays.
    # Dropdown behaviour lives in assets/js/main.js.
    chips = ''  # built by main.js from assets/js/countries-nav.js (50-country header was 52KB/page)
    return ticker() + f'''<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="/">🌍 {SITE}</a>
    <nav class="top-links">
      <a class="top-home{' active' if active == '/' else ''}" href="/">الرئيسية</a>
      <a class="top-contact" href="/contact/">اتصل بنا</a>
      {social_icons()}
      <button type="button" class="theme-toggle" aria-label="تبديل الوضع الليلي والنهاري" aria-pressed="false" title="الوضع الليلي / النهاري"><span class="theme-toggle-icon" aria-hidden="true"></span></button>
    </nav>
  </div>
  <nav class="cat-bar" aria-label="الدول">
    <div class="container cat-bar-wrap at-start">
      <button type="button" class="cat-scroll-btn cat-scroll-start" aria-label="الرجوع لأول الدول" title="أول الدول" disabled><span aria-hidden="true">▶</span></button>
      <div class="cat-bar-inner" data-active="{active}">{chips}</div>
      <button type="button" class="cat-scroll-btn cat-scroll-end" aria-label="عرض دول أكتر" title="دول أكتر"><span aria-hidden="true">◀</span></button>
    </div>
  </nav>
</header>'''

def footer():
    links = ''  # built by main.js from countries-nav.js
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <div class="logo">🌍 {SITE}</div>
      <p>دليلك البسيط للسفر والهجرة والدراسة: أمريكا، كندا، أستراليا، نيوزيلندا، وأوروبا — خطوة بخطوة وبالمصري.</p>
      <p class="socials">
        <a href="{FB}" target="_blank" rel="noopener">{FB_SVG} فيسبوك</a>
        <a href="{YT}" target="_blank" rel="noopener">{YT_SVG} يوتيوب</a>
      </p>
    </div>
    <div><h3>الدول</h3><nav class="footer-nav footer-countries">{links}</nav></div>
    <div><h3>الأقسام الرئيسية</h3><nav class="footer-nav">
      <a href="/immigration/">🌍 الهجرة — كل أنواع الفيز</a>
      <a href="/jobs/">💼 فرص العمل</a>
      <a href="/scholarships/">🎓 المنح الدراسية</a>
      <a href="/flights/">✈️ تذاكر الطيران</a>
      <a href="/about/">من نحن</a>
      <a href="/privacy/">سياسة الخصوصية</a>
      <a href="/disclaimer/">إخلاء المسؤولية</a>
      <a href="/terms/">الشروط والأحكام</a>
      <a href="/contact/">اتصل بنا</a>
      <a href="mailto:contact@mazaaroundtheworld.com">✉️ contact@mazaaroundtheworld.com</a>
      <a href="{YT}" target="_blank" rel="noopener">قناة اليوتيوب</a>
      <a href="{FB}" target="_blank" rel="noopener">صفحة الفيسبوك</a>
    </nav></div>
  </div>
  <div class="container footer-bottom">
    <p>روابط حجز قد تمنحنا عمولة دون تكلفة إضافية عليك.</p>
    <p>© 2026 {SITE} — كل المعلومات هنا للإرشاد العام، والتأكيد النهائي دايماً من الموقع الرسمي لكل دولة. صور المعالم والأعلام من Wikimedia Commons.</p>
  </div>
</footer>'''

# Live currency strip (Mohamed 2026-12-08): USD base vs Arab + world currencies.
# Server-rendered fallback values (8 Dec 2026, open.er-api.com); currency.js
# lazy-updates from the free no-key API with a 6h localStorage cache.
CURRENCIES = [
    ("EGP","🇪🇬","جنيه مصري","54.00"), ("SAR","🇸🇦","ريال سعودي","3.75"),
    ("AED","🇦🇪","درهم إماراتي","3.673"), ("KWD","🇰🇼","دينار كويتي","0.309"),
    ("QAR","🇶🇦","ريال قطري","3.64"), ("EUR","🇪🇺","يورو","0.920"),
    ("GBP","🇬🇧","جنيه إسترليني","0.770"), ("CAD","🇨🇦","دولار كندي","1.42"),
    ("AUD","🇦🇺","دولار أسترالي","1.52"), ("MAD","🇲🇦","درهم مغربي","10.15"),
    ("TND","🇹🇳","دينار تونسي","3.09"), ("DZD","🇩🇿","دينار جزائري","138.5"),
    ("JOD","🇯🇴","دينار أردني","0.709"), ("IQD","🇮🇶","دينار عراقي","1,517"),
    ("CHF","🇨🇭","فرنك سويسري","0.852"), ("SEK","🇸🇪","كرونة سويدية","10.32"),
    ("NZD","🇳🇿","دولار نيوزيلندي","1.85"), ("TRY","🇹🇷","ليرة تركية","51.03"),
    ("OMR","🇴🇲","ريال عماني","0.384"), ("BHD","🇧🇭","دينار بحريني","0.376"),
    ("LYD","🇱🇾","دينار ليبي","6.48"), ("SDG","🇸🇩","جنيه سوداني","454"),
    ("LBP","🇱🇧","ليرة لبنانية","89,500"), ("YER","🇾🇪","ريال يمني","236"),
]

def currency_strip():
    chips = "".join(
        f'<div class="currency-chip"><span class="cur-name">{flag}</span>'
        f'<span class="cur-val">1 دولار = <span data-cur="{code}">{val}</span> {name}</span>'
        f'<span class="cur-code">{code}</span></div>'
        for code, flag, name, val in CURRENCIES)
    metals = (
        '<div class="currency-chip metal-chip"><span class="cur-name">🥇</span>'
        '<span class="cur-val">1 أونصة ذهب = $<span data-metal="XAU">3,759</span></span>'
        '<span class="cur-code">GOLD / OZ</span></div>'
        '<div class="currency-chip metal-chip"><span class="cur-name">🥇</span>'
        '<span class="cur-val">1 جرام ذهب عيار 24 = $<span data-metal="XAU_G">120.86</span></span>'
        '<span class="cur-code">GOLD / GRAM</span></div>'
        '<div class="currency-chip metal-chip"><span class="cur-name">🥈</span>'
        '<span class="cur-val">1 أونصة فضة = $<span data-metal="XAG">44.96</span></span>'
        '<span class="cur-code">SILVER / OZ</span></div>'
        '<div class="currency-chip metal-chip"><span class="cur-name">🥈</span>'
        '<span class="cur-val">1 جرام فضة = $<span data-metal="XAG_G">1.45</span></span>'
        '<span class="cur-code">SILVER / GRAM</span></div>')
    return f'''<section class="currency-strip" aria-label="أسعار العملات والذهب والفضة مقابل الدولار">
  <div class="container">
    <h2>💱 أسعار العملات والذهب والفضة مقابل الدولار الأمريكي</h2>
    <p class="currency-note"><span class="currency-updated">آخر تحديث: {SITE_UPDATED}</span> — الأسعار استرشادية وبتتغير على مدار اليوم، وسعر البنك أو الصرافة أو محل الذهب ممكن يختلف شوية (المصنعية والضرايب مش محسوبة).</p>
    <div class="currency-row">{metals}{chips}{metals}{chips}</div>
  </div>
</section>
'''

def videos_block(videos, heading="شاهد الشرح بالفيديو"):
    if not videos:
        return ""  # no video yet: no placeholder (AdSense under-construction, Mohamed 2026-12-21)
    cards = ""
    for v in videos:
        vid, title = v[0], v[1]
        fb = FB_REELS.get(vid)
        fb_link = (f'<a class="fb-link" href="{fb}" target="_blank" rel="noopener">{FB_SVG} شوف نفس الفيديو على فيسبوك</a>'
                   if fb else "")
        cards += (f'<div class="video-card"><div class="video-frame">'
                  f'<iframe src="https://www.youtube.com/embed/{vid}" title="{html.escape(title)}" '
                  f'loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
                  f'picture-in-picture" allowfullscreen></iframe></div>'
                  f'<p class="video-title">{html.escape(title)}</p>{fb_link}</div>')
    return (f'<section class="section"><h2>🎬 {heading}</h2>'
            f'<p class="video-intro">تقدر تشوف الخطوات وتسمعها واحدة بواحدة في الفيديو ده 👇</p>'
            f'<div class="videos-grid">{cards}</div></section>')

def country_card(c):
    photo = PHOTOS.get(c["slug"], "")
    style = (f"background-image:linear-gradient(180deg,rgba(6,20,40,.15),rgba(6,20,40,.82)),url('{photo}')"
             if photo else f"background:{c['grad']}")
    return (f'<a class="country-card" href="/{c["slug"]}/" style="{style}">'
            f'<span class="country-flag">{c["flag"]}</span>'
            f'<span class="country-name">{c["name"]}</span>'
            f'<span class="country-tag">{c["tagline"]}</span>'
            f'<span class="country-more">اكتشف الطرق ←</span></a>')

def hero_style(c):
    # Country flag as the hero background (Mohamed's spec), with a dark
    # navy overlay so the flag stays clearly visible while the Arabic
    # headline remains perfectly readable.
    flag = FLAGS.get(c["slug"], "")
    if flag:
        return (f"background-image:linear-gradient(180deg,rgba(6,20,40,.42),rgba(6,20,40,.70)),"
                f"url('{flag}');background-size:cover;background-position:center")
    photo = PHOTOS.get(c["slug"], "")
    if photo:
        return (f"background-image:linear-gradient(180deg,rgba(6,20,40,.35),rgba(6,20,40,.78)),"
                f"url('{photo}');background-size:cover;background-position:center")
    return f"background:{c['grad']}"

# Continents (Mohamed 2026-12-09): nav + homepage group the 50 countries
# by continent so nobody scrolls 50 chips to reach the last country.
# Keep in sync with CONTINENTS in assets/js/main.js.
CONTINENTS = [
    ("أمريكا الشمالية", "🌎", ["usa", "canada", "mexico"]),
    ("أمريكا الجنوبية", "🌎", ["brazil", "argentina", "chile", "colombia", "peru", "ecuador", "uruguay", "bolivia", "paraguay"]),
    ("أوروبا", "🌍", ["uk", "scotland", "wales", "northern-ireland", "ireland", "france", "germany", "netherlands",
     "belgium", "luxembourg", "switzerland", "austria", "spain", "portugal",
     "italy", "greece", "malta", "cyprus", "croatia", "slovenia", "sweden",
     "norway", "denmark", "finland", "iceland", "estonia", "latvia",
     "lithuania", "poland", "czechia", "slovakia", "hungary", "bulgaria",
     "romania", "serbia", "bosnia", "albania",
     "north-macedonia", "montenegro", "georgia", "armenia", "azerbaijan",
     "ukraine", "russia", "belarus"]),
    ("الخليج العربي", "🌍", ["uae", "saudi-arabia", "qatar", "kuwait", "oman", "bahrain"]),
    ("آسيا", "🌏", ["turkey", "japan", "south-korea", "singapore",
     "malaysia", "thailand", "china", "india", "indonesia",
     "vietnam", "philippines"]),
    ("أفريقيا", "🌍", ["egypt", "morocco", "south-africa", "kenya"]),
    ("أوقيانوسيا", "🌏", ["australia", "new-zealand"]),
]

def build_home():
    by_slug = {c["slug"]: c for c in COUNTRIES}
    cards = "".join(
        f'<h3 class="continent-heading">{icon} {name}</h3>'
        f'<div class="countries-grid">'
        + "".join(country_card(by_slug[s]) for s in slugs if s in by_slug)
        + "</div>"
        for name, icon, slugs in CONTINENTS)
    latest_videos = [("r-kj1Q-RNIQ", "مرتب 7000 دولار في تكساس بيكفي ولا لأ؟"),
                     ("TobYne_JgC8", "مرتب 7000 دولار في فلوريدا بيكفي ولا لأ؟"),
                     ("OmTaDecbjsc", "مرتب 7000 دولار في كاليفورنيا بيكفي ولا لأ؟"),
                     ("Er_nYEDyAbQ", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد"),
                     ("Xpbkpb1Tjc8", "تغييرات فيزا الجسر في أستراليا"),
                     ("3nxR9ZwF96s", "آخر أخبار سقف تصاريح الدراسة في كندا")]
    latest_news = [("تنبيه USCIS جديد PA-2026-22 من 29 ديسمبر 2026: حسابك الإلكتروني هو أسرع طريقة لمتابعة ملفك، وتغيير العنوان خطوة منفصلة.", "/usa/immigration/"),
                   ("أمريكا غيّرت عنوان التقديم على الهجرة بالبريد من 1 ديسمبر 2026.", "/usa/work-visa/"),
                   ("إصلاح في فيزا الجسر في أستراليا بدأ من 5 ديسمبر 2026.", "/australia/work-visa/"),
                   ("نيوزيلندا وافقت تلقائياً على 39% من اعتمادات أصحاب العمل في 2026.", "/new-zealand/work-visa/"),
                   ("إسبانيا ألغت الفيزا الذهبية نهائياً من 3 أبريل 2025.", "/spain/investment-visa/")]
    hero_slides = "".join(
        f'<img class="hero-slide{" is-active" if i == 0 else ""}" src="{url}" alt="" aria-hidden="true" loading="eager" decoding="async"{" fetchpriority=\"high\"" if i == 0 else ""}>'
        for i, (_, url) in enumerate(HERO_SLIDES))
    hero_dots = "".join(
        f'<button type="button" class="hero-dot{" is-active" if i == 0 else ""}" data-hero-dot="{i}" aria-label="خلفية {label}" aria-current="{"true" if i == 0 else "false"}"></button>'
        for i, (label, _) in enumerate(HERO_SLIDES))
    body = f'''
<section class="hero" data-hero-slideshow>
  <div class="hero-slides" aria-hidden="true">{hero_slides}</div>
  <div class="container hero-content">
    <h1>🌍 {SITE}</h1>
    <p class="hero-sub">اختار الدولة اللي عايزها، وجواها هتلاقي 4 أقسام: <strong>🌍 هجرة</strong> بكل أنواع فيزها، <strong>💼 عمل</strong> بفرص الشغل المتاحة فيها، و<strong>🎓 دراسة</strong> بالمنح الدراسية اللي فيها، و<strong>🧳 سياحة</strong> بكل ولاية ومنطقة وأحلى أماكنها وأكلها — كله مشروح بالتفصيل وبالمصري، ومن المصدر الرسمي على طول.</p>
    <p class="hero-cta">
      <a class="btn btn-gold" href="#countries">اختار دولتك</a>
      <a class="btn btn-outline" href="{YT}" target="_blank" rel="noopener">{YT_SVG} شوف فيديوهاتنا</a>
      <a class="btn btn-flights" href="/flights/">✈️ احجز تذكرتك</a>
    </p>
    <div class="hero-stats">
      <span>🗺️ 80 دولة بجميع فيزها</span><span>🧭 كل الطرق مشروحة بالتفصيل</span><span>🆕 تحديثات يومية من المصادر الرسمية</span><span>💼 فرص شغل حقيقية</span><span>🎓 منح كاملة وجزئية</span><span>🧳 سياحة بكل المناطق</span>
    </div>
    <div class="hero-dots" role="group" aria-label="خلفيات الصفحة الرئيسية">{hero_dots}</div>
  </div>
</section>
<section class="section container" id="countries">
  <h2>🗺️ اختار الدولة</h2>
  <p>الدول متقسمة بالقارات عشان توصل بسرعة: اختار القارة، وبعدين الدولة، وجواها هتلاقي هجرتها بكل فيزها، فرص العمل المتاحة فيها، المنح الدراسية اللي فيها، وسياحتها منطقة منطقة بأحلى الأماكن والأكل.</p>
  {cards}
</section>
<div class="container">
{videos_block(latest_videos, "أحدث الفيديوهات")}
{news_block(latest_news)}
<section class="section follow-box">
  <h2>📲 تابعنا كل يوم</h2>
  <p>أخبار الهجرة والسفر أول بأول، وفيديوهات جديدة عن المعيشة والمرتبات في كل ولاية ودولة. اشترك وتابعنا عشان يوصلك كل جديد.</p>
  <p class="socials">
    <a href="{FB}" target="_blank" rel="noopener">{FB_SVG} صفحة الفيسبوك</a>
    <a href="{YT}" target="_blank" rel="noopener">{YT_SVG} قناة اليوتيوب</a>
  </p>
</section>
</div>'''
    ALL_PATHS.append(page("/", SITE,
        "ماظا حول العالم — دليلك العربي البسيط للسفر والهجرة والدراسة في أمريكا وكندا وأستراليا ونيوزيلندا وإنجلترا وألمانيا وإيطاليا وإسبانيا وهولندا والبرتغال وسلوفينيا وسلوفاكيا: فيز عمل وسياحة ودراسة واستثمار بالمتطلبات والخطوات.",
        body, active="/"))

def build_country(c):
    places = "".join(f"<li>{p}</li>" for p in c["places"])
    extra = all_visas_section(c) if c["slug"] in VISA_GROUPS else ""
    body = f'''
<section class="country-hero gateway-hero" style="{hero_style(c)}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>{c["flag"]} {c["name"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← {c["name"]}</nav>
  <section class="section country-sections"><h2>عايز إيه في {c["name"]}؟ اختار قسم</h2>
  <div class="main-cards">
    <a class="main-card main-card-immigration" href="/{c["slug"]}/immigration/"><span class="main-card-icon">🌍</span><span class="main-card-title">هجرة {c["name"]}</span><span class="main-card-desc">كل أنواع فيز {c["name"]} مشروحة بالتفصيل: المتطلبات والورق والخطوات والحالة الحالية.</span><span class="main-card-more">شوف فيز {c["name"]} ←</span></a>
    <a class="main-card main-card-jobs" href="/{c["slug"]}/jobs/"><span class="main-card-icon">💼</span><span class="main-card-title">عمل في {c["name"]}</span><span class="main-card-desc">كل فرص العمل المتاحة حالياً في {c["name"]} بجميع أقسامها، بالمرتب وشروط الأجانب وطريقة التقديم القانونية.</span><span class="main-card-more">شوف فرص عمل {c["name"]} ←</span></a>
    <a class="main-card main-card-scholarships" href="/{c["slug"]}/scholarships/"><span class="main-card-icon">🎓</span><span class="main-card-title">دراسة في {c["name"]}</span><span class="main-card-desc">كل المنح الدراسية في {c["name"]}، كاملة وجزئية، بشروط الأهلية وآخر معاد وطريقة التقديم.</span><span class="main-card-more">شوف منح {c["name"]} ←</span></a>
    <a class="main-card main-card-tourism" href="/{c["slug"]}/tourism/"><span class="main-card-icon">🧳</span><span class="main-card-title">سياحة في {c["name"]}</span><span class="main-card-desc">اكتشف {c["name"]} منطقة منطقة: أحلى الأماكن والأكل المشهور وايه اللي يتعمل وأحسن وقت للزيارة.</span><span class="main-card-more">اكتشف سياحة {c["name"]} ←</span></a>
  </div></section>
</div>'''
    ALL_PATHS.append(page(f'/{c["slug"]}/', f'الهجرة والسفر إلى {c["name"]}',
        f'دليل {c["name"]} الكامل: فيزا عمل وسياحة ودراسة واستثمار — المتطلبات والورق والخطوات والرسوم، وأشهر الأماكن وتكلفة المعيشة.',
        body, active=f'/{c["slug"]}/'))
    imm_body = f'''
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container"><div class="country-hero-flag">{c["flag"]}</div>
  <h1>🌍 هجرة {c["name"]}</h1><p>{c["tagline"]}</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{c["slug"]}/">{c["name"]}</a> ← هجرة {c["name"]}</nav>
  <nav class="country-tabs" aria-label="أقسام {c["name"]}">
    <a class="active" href="/{c["slug"]}/immigration/">🌍 هجرة {c["name"]}</a>
    <a href="/{c["slug"]}/jobs/">💼 عمل في {c["name"]}</a>
    <a href="/{c["slug"]}/scholarships/">🎓 دراسة في {c["name"]}</a>
    <a href="/{c["slug"]}/tourism/">🧳 سياحة في {c["name"]}</a>
  </nav>
  <section class="section"><h2>عن {c["name"]}</h2><p>{c["overview"]}</p></section>
  <section class="section"><h2>🌍 كل أنواع فيز {c["name"]}</h2>{visa_cards(c)}</section>
  {extra}
  <section class="section two-col">
    <div><h2>📍 أشهر الأماكن</h2><ul class="check-list">{places}</ul></div>
    <div><h2>💰 المعيشة والمرتبات</h2><p>{c["cost"]}</p></div>
  </section>
  {videos_block(c["videos"], f"شاهد الشرح بالفيديو — {c['name']}")}
  {news_block(c["news"], f"📰 آخر أخبار {c['name']}")}
  <p class="source-line">المصدر: <a href="{c["source_url"]}" target="_blank" rel="noopener">{c["source_name"]}</a></p>
</div>'''
    ALL_PATHS.append(page(f'/{c["slug"]}/immigration/', f'هجرة {c["name"]} — كل أنواع الفيز',
        f'كل أنواع فيز {c["name"]} مشروحة بالتفصيل: المتطلبات والورق والخطوات والرسوم والحالة الحالية.',
        imm_body, active=f'/{c["slug"]}/'))
    for slug, name, icon in ([] if c["slug"] in ("scotland","wales","northern-ireland") else VISA_TYPES):
        v = c["visas"][slug]
        specs = v.get("specs") or DEFAULT_SPECS[slug]
        docs = v.get("docs") or DEFAULT_DOCS[slug]
        others = "".join(
            f'<a class="visa-card small" href="/{c["slug"]}/{s}/"><span class="visa-icon">{i}</span>'
            f'<span class="visa-name">{n} {c["name"]}</span></a>'
            for s, n, i in VISA_TYPES if s != slug)
        body = f'''
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container">
    <div class="country-hero-flag">{c["flag"]}</div>
    <h1>{icon} {name} {c["name"]}</h1>
    <p>{c["tagline"]}</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{c["slug"]}/">{c["name"]}</a> ← {name}</nav>
  <section class="section"><h2>إيه هي {name} {c["name"]}؟</h2><p>{v["intro"]}</p>
  <p><strong>مناسبة لمين؟</strong> {v["who"]}</p></section>
  <section class="section"><h2>📌 مواصفات الفيزا</h2>{ul(specs, "spec-list")}</section>
  <section class="section"><h2>✅ المتطلبات</h2>{ul(v["req"])}</section>
  <section class="section"><h2>🗂️ الورق المطلوب</h2>{ul(docs, "doc-list")}</section>
  <section class="section"><h2>🪜 الخطوات واحدة واحدة</h2>{ol(v["steps"])}</section>
  <section class="section fees-box">
    <h2>💵 الرسوم ومدة المعالجة</h2>
    <p><strong>الرسوم:</strong> {v["fees"]}</p>
    <p><strong>مدة المعالجة:</strong> {v["time"]}</p>
    <p class="note">الرسوم والقوانين بتتغير — راجع الموقع الرسمي لآخر تحديث قبل ما تقدّم.</p>
  </section>
  {videos_block(v["videos"])}
  {apply_box(v, "visa", c["slug"], slug, f'/{c["slug"]}/{slug}/')}
  {walkthrough_block(f'/{c["slug"]}/{slug}/')}
  <section class="section"><h2>طرق تانية في {c["name"]}</h2><div class="visa-grid">{others}</div></section>
  <p class="source-line">المصدر: <a href="{v["source_url"]}" target="_blank" rel="noopener">{v["source_name"]}</a></p>
</div>'''
        ALL_PATHS.append(page(f'/{c["slug"]}/{slug}/', f'{name} {c["name"]} — المتطلبات والخطوات',
            f'{name} {c["name"]}: إيه هي، مناسبة لمين، مواصفات الفيزا، المتطلبات، الورق المطلوب، الخطوات واحدة واحدة، الرسوم ومدة المعالجة — شرح بسيط بالمصري.',
            body, active=f'/{c["slug"]}/'))
    if c["slug"] in VISA_GROUPS and c["slug"] not in ("scotland","wales","northern-ireland"):
        build_individual_pages(c)


# ------------------------------------------------------- living site layer --
# Daily workflow: news update -> add an entry to UPDATES (newest first),
# update/add the explanation page, make the video, link page <-> video.
# The breaking-news ticker at the top of every page reads the latest 6
# UPDATES entries automatically — no separate ticker step needed.
# Individual visa pages can be added anytime as siblings of the 4 category
# pages, e.g. /usa/visa-b1-b2/, /usa/visa-h1b/ — no restructuring needed.
import datetime as _dt
_AR_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
_today = _dt.date.today()
SITE_UPDATED = f"{_today.day} {_AR_MONTHS[_today.month-1]} {_today.year}"  # auto-refreshes at every build (Mohamed 2026-12-11)

UPDATES = [  # (date, country_slug, title, text, link)
 ("19 ديسمبر 2026", "usa", "عاجل: اللوتري الأمريكي DV-2027 اتوقف تاني",
  "محكمة الاستئناف الفيدرالية للدائرة التاسعة أصدرت 18 ديسمبر 2026 وقفًا إداريًا مؤقتًا لأمر المحكمة الأدنى الصادر 14 ديسمبر في قضية Kuznetsova v. Rubio، اللي كان ملزم وزارة الخارجية تعلن مواعيد تسجيل DV-2027 قبل 28 ديسمبر وتفتح التسجيل 30 يوم قبل 31 ديسمبر 2026. المواعيد دي ما بقتش ملزمة دلوقتي، والتسجيل لسه ما فتحش ووزارة الخارجية ما أعلنتش مواعيد رسمية. المدعون يردوا لحد 8 يناير 2027 والحكومة لحد 12 يناير 2027 وبعدها المحكمة تقرر الوقف يكمل ولا لأ — ده وقف مؤقت مش إلغاء نهائي. اللي قدم قبل كده مفيش تقديم أصلًا لسه، واللي مستني ما يدفعش لأي حد ولا يبعت صورة جوازه: لما التسجيل يفتح رسميًا هيكون فيه رسم 1 دولار ورفع صورة صفحة بيانات وتوقيع جواز سفر ساري، والتقديم من dvprogram.state.gov بس. المصدر: وزارة الخارجية الأمريكية ومحكمة الاستئناف الفيدرالية للدائرة التاسعة.",
  "/usa/visa-dv-lottery/"),
 ("18 ديسمبر 2026", "usa", "أمريكا غيّرت قاعدة السفر بتصريح السفر المسبق",
  "إدارة الهجرة الأمريكية USCIS أصدرت 18 ديسمبر 2026 توجيه PA-2026-21 ساري فورًا على الطلبات المعلقة أو المقدمة من 18 ديسمبر: السفر بره أمريكا بتصريح سفر مسبق Advance Parole بأي أساس أو بتصريح سفر TPS بقى بيتحسب مغادرة لأغراض منع الدخول بسبب الإقامة غير القانونية، للمغادرات من 14 أغسطس 2026. اللي أقام بدون وضع قانوني أكتر من 180 يوم وأقل من سنة وغادر ممكن يتعرض لمنع 3 سنين، وسنة أو أكتر منع 10 سنين. اللي سافر قبل 14 أغسطس 2026 على القاعدة القديمة. تصريح السفر لوحده مش بيحميك — راجع محامي هجرة قبل أي سفر لو عندك أيام إقامة بدون وضع قانوني. المصدر الرسمي: USCIS Policy Manual Volume 8 Part O.",
  "/usa/asylum/"),
 ("18 ديسمبر 2026", "egypt", "تطبيق مصري بالخارج للخدمات القنصلية",
  "تطبيق مصري بالخارج شغال تجريبيًا في 17 بعثة في 12 دولة من 21 أكتوبر 2026 لحجز ومتابعة الخدمات القنصلية، والتأشيرة السياحية الإلكترونية لمصر دخول واحد 30 دولار ومتعدد 65 دولار من البوابة الرسمية، وتأشيرة الوصول 30 دولار كاش وختم سيناء مجاني لأقل من 15 يوم في منتجعات شرم ودهب ونويبع وطابا.", "/egypt/visa-tourist-evisa/"),
 ("18 ديسمبر 2026", "usa", "الجنسية الأمريكية N-400 اتغيرت وI-131 نسخة جديدة",
  "نسخة N-400 الجديدة 01/30/26 بتطلب حسابات السوشيال ميديا لآخر 5 سنين، ومن 19 يناير 2027 مش هيتقبل غيرها؛ اللي قدم وملفه شغال ما يقدمش من جديد، واللي بدأ مسودة قبل 17 ديسمبر يبدأ من جديد. ونموذج السفر I-131 نسخة 04/22/26 هي الوحيدة المقبولة من 21 ديسمبر 2026. و64,716 تأشيرة H-2B إضافية للسنة المالية 2027 فوق حد 66,000.", "/usa/immigration/"),
 ("18 ديسمبر 2026", "canada", "كندا: سقف تصاريح دراسة 2027 هو 403,000",
  "سقف 2027: لحد 403,000 تصريح دراسة (150,000 وصول جديد + 253,000 تمديد)، وطلبات PAL/TAL بحد أقصى 309,670.", "/canada/visa-study-permit/"),
 ("18 ديسمبر 2026", "australia", "أستراليا: تسجيل الشغل والعطلة وقرعة 462 وفيزا الجسر",
  "تسجيل السنة التانية والتالتة لفيزا الشغل والعطلة 417/462 بـ25 دولار أسترالي، وشغل محدد 120 يوم بدل 88 للسنة التانية. وقرعة 462 اتوسعت لإندونيسيا والفلبين. وإصلاح فيزا الجسر من 5 ديسمبر 2026: طلب الجسر المرتبط بفيزا بتتمنح من بره أستراليا بس غير صالح من الأساس.", "/australia/work-visa/"),
 ("18 ديسمبر 2026", "uk", "إنجلترا: الاستقرار للعامل الماهر وHC 791",
  "تغييرات HC 791 على طريق الاستقرار لفيزا العامل الماهر من 27 يناير 2027 — راجع صفحة الفيزا والمصدر الرسمي GOV.UK قبل أي خطوة.", "/uk/visa-skilled-worker/"),
 ("18 ديسمبر 2026", "netherlands", "هولندا: حدود مرتب المهاجر عالي المهارة 2027",
  "حدود 2027: 6,168 يورو شهريًا، و4,523 يورو لمن تحت 30 سنة، و3,241 يورو لخريجي سنة البحث — حسب الجريدة الرسمية الهولندية.", "/netherlands/visa-hsm/"),
 ("5 ديسمبر 2026", "australia", "إصلاح في فيزا الجسر في أستراليا",
  "تغييرات جديدة في فيزا الجسر (Bridging Visa) بدأت من 5 ديسمبر 2026.", "/australia/work-visa/"),
 ("5 ديسمبر 2026", "usa", "أمريكا غيّرت عنوان التقديم على الهجرة بالبريد",
  "إدارة الهجرة الأمريكية غيّرت عناوين التقديم بالبريد من 1 ديسمبر 2026، مع مهلة للطلبات المختومة لحد 4 يناير 2027.", "/usa/work-visa/"),
 ("4 ديسمبر 2026", "new-zealand", "نيوزيلندا: اعتماد تلقائي لأصحاب العمل",
  "إدارة الهجرة النيوزيلندية وافقت تلقائياً على 39% من اعتمادات أصحاب العمل في 2026 (6,766 شركة).", "/new-zealand/work-visa/"),
 ("4 ديسمبر 2026", "canada", "كندا: آخر أخبار سقف تصاريح الدراسة",
  "متابعة لسقف تصاريح الدراسة الكندي وتأثيره على الطلبة الجداد.", "/canada/study-visa/"),
 ("3 ديسمبر 2026", "usa", "سلسلة المعيشة: كاليفورنيا وفلوريدا وتكساس",
  "مرتب 7,000 دولار بيكفي فين أكتر؟ مقارنة كاملة بين 3 ولايات أمريكية.", "/usa/"),
 ("2 ديسمبر 2026", "usa", "نموذج السفر I-131 اتغير",
  "نسخة جديدة من نموذج طلب وثائق السفر، ومن 21 ديسمبر 2026 مش هيتقبل غيرها.", "/usa/tourist-visa/"),
 ("1 ديسمبر 2026", "australia", "قرعة فيزا الشغل والعطلة 462",
  "التسجيل فتح لحاملي جواز إندونيسيا والفلبين لأول مرة.", "/australia/work-visa/"),
 ("1 ديسمبر 2026", "usa", "رسوم فيزا الاستثمار EB-5 زادت",
  "رسوم التقديم الحكومية زادت أكتر من الضعف من 30 نوفمبر 2026.", "/usa/investment-visa/"),
 ("24 ديسمبر 2026", "usa", "مبالغ استثمار EB-5 هتزيد من 1 يناير 2027",
  "حسب القاعدة النهائية لوزارة الأمن الداخلي وإدارة الهجرة الأمريكية (السجل الفيدرالي FR Doc 2026-26241): من 1 يناير 2027 مبلغ الاستثمار في منطقة مستهدفة للتوظيف (TEA) أو مشروع بنية تحتية هيبقى 937,500 دولار بدل 800,000، والمبلغ العادي 1,250,000 دولار بدل 1,050,000. المبلغ اللي يمشي على أي مستثمر بيتحدد بتاريخ استلام إدارة الهجرة لنموذج I-526 أو I-526E بتاعه: اللي استلامه قبل 1 يناير 2027 على المبالغ القديمة، واللي من 1 يناير 2027 على المبالغ الجديدة.", "/usa/visa-eb5/"),
]

def updates_block(country=None, limit=6, heading="🆕 آخر التحديثات"):
    items = [u for u in UPDATES if country is None or u[1] == country][:limit]
    if not items:
        return (f'<section class="section"><h2>{heading}</h2>'
                f'<div class="soon-box">بنرصد أخبار الفيز والتحديثات الرسمية كل يوم — '
                f'أي تغيير جديد هيظهر هنا أول بأول، وتابعه بالفيديو على '
                f'<a href="{YT}" target="_blank" rel="noopener">قناة اليوتيوب</a> و'
                f'<a href="{FB}" target="_blank" rel="noopener">صفحة الفيسبوك</a>.</div></section>')
    cards = "".join(
        f'<a class="news-card update-card" href="{u[4]}"><span class="update-date">📅 {u[0]}</span>'
        f'<p><strong>{u[2]}</strong></p><p>{u[3]}</p><span>اقرأ التفاصيل ←</span></a>'
        for u in items)
    return f'<section class="section"><h2>{heading}</h2><div class="news-grid">{cards}</div></section>'

# ------------------------------------------- live status box (Mohamed) --
# "الحالة الحالية" box at the TOP of every visa page (all countries):
# is registration open/closed, exact dates, draw/cutoff numbers, caps,
# deadlines, fee changes. ONE place to update daily: edit the lines for a
# path below, bump STATUS_UPDATED, re-run build.py. Verified 5 Dec 2026
# against official sources (State Dept Visa Bulletin Dec 2026, USCIS,
# dvprogram.state.gov reporting); unverifiable items say "تابع المصدر
# الرسمي" instead of guessing.
STATUS_UPDATED = SITE_UPDATED  # auto-refreshes at every build
STATUS = {
 # --- USA individual visa pages ---
 "/usa/visa-b1-b2/": ["التقديم مفتوح طول السنة، والرسم الحالي 185 دولار للفرد.",
   "مواعيد المقابلات بتختلف من سفارة للتانية وممكن تطول — احجز بدري وتابع نظام حجز المواعيد الرسمي."],
 "/usa/visa-f1/": ["التقديم مفتوح طول السنة بعد القبول واستلام I-20 — رسوم SEVIS 350 دولار ورسم الفيزا 185 دولار.",
   "المحكمة الفيدرالية ألغت قانون مدة إقامة الطلبة الجديد، والنظام القديم (مدة الدراسة) شغال زي ما هو."],
 "/usa/visa-j1/": ["البرامج بتفتح وتقفل حسب الجهة الراعية والموسم — برامج الصيف بتقفل بدري.",
   "الرسوم الحالية: SEVIS 220 دولار + رسم الفيزا 185 دولار."],
 "/usa/visa-h1b/": ["التسجيل في قرعة H-1B للسنة المالية الجديدة بيكون غالباً في مارس، ورسم التسجيل 215 دولار.",
   "قرار دفع 100,000 دولار على بعض طلبات H-1B الجديدة من بره أمريكا: المحاكم وقفت تحصيله حتى الآن — تابع USCIS قبل أي تقديم."],
 "/usa/visa-h2/": ["جديد: 64,716 تأشيرة H-2B إضافية للسنة المالية 2027 فوق الحد الأساسي 66,000 (46,716 للعمال الراجعين و18,000 من غير شرط الرجوع لشغل يبدأ مايو–سبتمبر 2027) — التقديم عن طريق صاحب عمل أمريكي بس.", "H-2A الزراعية من غير سقف عددي، أما H-2B فسقفها الأساسي 66 ألف فيزا في السنة وبتقفل بسرعة لما العدد يكمل.",
   "اتأكد إن بلدك موجودة في قائمة الدول المؤهلة الحالية عند وزارة الأمن الداخلي قبل ما تبدأ — تابع المصدر الرسمي لآخر تحديث عن اكتمال السقف."],
 "/usa/visa-l1/": ["التقديم مفتوح طول السنة من غير قرعة ولا سقف عددي، ورسم الفيزا الحالي 205 دولار."],
 "/usa/visa-o1/": ["التقديم مفتوح طول السنة من غير سقف عددي — المعيار هو قوة ملف إنجازاتك، ورسم الفيزا الحالي 205 دولار."],
 "/usa/visa-e2/": ["مصر من الدول المؤهلة لفيزا E-2، ومفيش حد أدنى رسمي لمبلغ الاستثمار.",
   "رسم الفيزا الحالي 315 دولار، والتقديم عن طريق السفارة بعد تجهيز المشروع والملف."],
 "/usa/visa-eb5/": ["جديد: مبالغ استثمار EB-5 هتزيد من 1 يناير 2027 حسب القاعدة النهائية لوزارة الأمن الداخلي وإدارة الهجرة (السجل الفيدرالي FR Doc 2026-26241): منطقة مستهدفة (TEA) أو بنية تحتية 937,500 دولار بدل 800,000، والعادي 1,250,000 دولار بدل 1,050,000. المبلغ اللي يمشي عليك بيتحدد بتاريخ استلام نموذج I-526 أو I-526E.",
   "رسوم التقديم الحكومية زادت من 30 نوفمبر 2026: نموذج I-526E بقى 7,850 دولار غير رسم صندوق النزاهة.",
   "نشرة فيز ديسمبر 2026: كل فئات EB-5 متاحة فوراً (Current) لمصر وأغلب الدول."],
 "/usa/visa-eb123/": ["نشرة فيز ديسمبر 2026 لمصر وأغلب الدول (تواريخ الإجراء النهائي): EB-1 متاحة فوراً (Current)، EB-2 واصلة لتاريخ أولوية 1 أبريل 2025، EB-3 واصلة 15 يونيو 2024، والعمال الآخرون 1 يونيو 2022.",
   "وزارة الخارجية حذرت رسمياً إن ممكن يحصل تراجع في التواريخ في الشهور الجاية — تابع نشرة الفيز الشهرية."],
 "/usa/visa-k1/": ["التقديم مفتوح طول السنة ومن غير طابور أرقام فيز.",
   "الرسوم الحالية: التماس I-129F حوالي 675 دولار + رسم الفيزا 265 دولار."],
 "/usa/visa-marriage/": ["أزواج المواطنين الأمريكان من غير طابور انتظار — العملية ماشية على طول.",
   "أزواج المقيمين الدائمين (F2A): نشرة فيز ديسمبر 2026 واصلة لتاريخ أولوية 22 نوفمبر 2026، يعني شبه فورية حالياً، مع تحذير رسمي من تراجع محتمل."],
 "/usa/visa-parents/": ["الأهل أقارب مباشرين ومن غير طابور أرقام فيز — العملية ماشية عادي من الالتماس للمقابلة."],
 "/usa/visa-family/": ["نشرة فيز ديسمبر 2026 لمصر وأغلب الدول (تواريخ الإجراء النهائي): F1 واصلة 22 يناير 2021، F2A واصلة 22 نوفمبر 2026، F2B واصلة 22 أغسطس 2020، F3 واصلة 22 أكتوبر 2015، F4 واصلة 22 أكتوبر 2012.",
   "لو تاريخ أولويتك قبل تاريخ فئتك، دورك وصل وملفك بيتحرك. وزارة الخارجية حذرت إن ممكن يحصل تراجع في الشهور الجاية — تابع نشرة الفيز الشهرية أول بأول."],
 "/usa/visa-dv-lottery/": ["⚠️ عاجل 19 ديسمبر 2026: تسجيل قرعة DV-2027 لسه ما فتحش. محكمة الاستئناف الفيدرالية للدائرة التاسعة وقفت مؤقتًا في 18 ديسمبر 2026 أمر المحكمة الأدنى (14 ديسمبر، Kuznetsova v. Rubio) اللي كان ملزم وزارة الخارجية تعلن المواعيد قبل 28 ديسمبر وتفتح التسجيل 30 يوم قبل 31 ديسمبر — المواعيد دي مجمدة دلوقتي. الردود لحد 8 و12 يناير 2027 وبعدها المحكمة تقرر؛ ده وقف مؤقت مش إلغاء نهائي، ووزارة الخارجية ما أعلنتش أي مواعيد رسمية.",
   "مفيش فائزين ولا نتائج لقرعة DV-2027 حتى الآن، ونشرة فيز ديسمبر 2026 مفيهاش أرقام قضايا DV — أي رسالة أو موقع يقولك إنك كسبت DV-2027 نصب.",
   "جديد من DV-2027: رسم تسجيل 1 دولار وصورة جواز سفر مطلوبة مع التسجيل.",
   "أول ما التسجيل يفتح رسمياً هنعلن هنا فوراً — والتسجيل هيكون على dvprogram.state.gov بس."],
 "/usa/asylum/": ["⚠️ جديد 18 ديسمبر 2026 (USCIS PA-2026-21، ساري فورًا على الطلبات المعلقة أو المقدمة من 18 ديسمبر): السفر بتصريح Advance Parole أو تصريح سفر TPS بقى مغادرة لأغراض منع 3/10 سنين بسبب الإقامة غير القانونية، للمغادرات من 14 أغسطس 2026؛ اللي سافر قبل كده على القاعدة القديمة. ما تسافرش قبل ما تراجع أيامك بدون وضع قانوني مع محامي هجرة.",
   "طلبات اللجوء بتتقدم عادي، لكن قوائم انتظار المقابلات والمحاكم طويلة وبتختلف من مدينة للتانية.",
   "رسوم رمزية جديدة اتفرضت على طلبات اللجوء وتصاريح الشغل المرتبطة بيها من 2025 — تابع المصدر الرسمي لآخر تحديث."],
 "/usa/visa-u/": ["السقف السنوي 10,000 فيزا للمتقدمين الرئيسيين وقائمة الانتظار طويلة.",
   "الحماية المؤقتة وتصريح الشغل بييجوا غالباً قبل القرار النهائي بفترة."],
 "/usa/visa-transit/": ["التقديم مفتوح طول السنة، ورسم فيزا العبور والطاقم الحالي 185 دولار."],
 "/usa/visa-special/": ["التقديم مفتوح طول السنة حسب المهمة الرسمية — رسم فيزا الإعلام I حوالي 185 دولار، وفيز G الرسمية غالباً معفاة من رسم المقابلة."],
 # --- USA category pages ---
 "/usa/work-visa/": ["التسجيل في قرعة H-1B بيكون غالباً في مارس، ورسم التسجيل 215 دولار.",
   "إدارة الهجرة غيّرت عناوين التقديم بالبريد من 1 ديسمبر 2026، مع مهلة للطلبات المختومة لحد 4 يناير 2027.",
   'كل نوع فيزا شغل ليه صفحة لوحده بالتفصيل — شوف قسم "كل أنواع فيز أمريكا" في <a href="/usa/">صفحة أمريكا</a>.'],
 "/usa/tourist-visa/": ["رسم فيزا السياحة الحالي 185 دولار، والتقديم مفتوح طول السنة.",
   "نموذج وثائق السفر I-131 اتغير، ومن 21 ديسمبر 2026 مش هيتقبل غير النسخة الجديدة."],
 "/usa/study-visa/": ["المحكمة الفيدرالية ألغت قانون مدة إقامة الطلبة الجديد، والنظام القديم شغال.",
   "الرسوم الحالية: SEVIS 350 دولار لفيزا F-1 + رسم الفيزا 185 دولار."],
 "/usa/investment-visa/": ["مبالغ استثمار EB-5 هتزيد من 1 يناير 2027: 937,500 دولار للمنطقة المستهدفة أو البنية التحتية و1,250,000 دولار للعادي، والمبلغ بيتحدد بتاريخ استلام I-526/I-526E (السجل الفيدرالي FR Doc 2026-26241).",
   "رسوم EB-5 الحكومية زادت من 30 نوفمبر 2026 (I-526E بقى 7,850 دولار).",
   "مصر مؤهلة لفيزا المستثمر E-2، ونشرة فيز ديسمبر 2026: فئات EB-5 متاحة فوراً لمصر وأغلب الدول."],
 # --- other countries: verified highlights ---
 "/canada/work-visa/": ["آخر سحوبات Express Entry: رقم 456 يوم 26 نوفمبر 2026 لفئة STEM (600 دعوة، حد أدنى 547 نقطة)، وقبله رقم 455 للفرنساوي (6,000 دعوة، 401 نقطة).",
   "أونتاريو عملت أول سحوبات برنامجها الجديد يوم 1 ديسمبر 2026 ودعت 2,972 مهاجر."],
 "/canada/study-visa/": ["سقف 2027: لحد 403,000 تصريح دراسة (150,000 وصول جديد + 253,000 تمديد)، وطلبات PAL/TAL بحد أقصى 309,670.", "سقف تصاريح الدراسة الكندي شغال، وإثبات مصاريف المعيشة المطلوب 23,448 دولار كندي من سبتمبر 2026 (خارج كيبيك)."],
 "/canada/tourist-visa/": ["الرسوم الحالية: فيزا الزيارة 100 دولار كندي + البصمات 85 دولار كندي، والتقديم أونلاين طول السنة."],
 "/australia/work-visa/": ["إصلاح في فيزا الجسر (Bridging Visa) بدأ من 5 ديسمبر 2026: طلبات الجسر المرتبطة بفيزا بتتمنح من بره أستراليا بس بقت غير صالحة من الأساس.",
   "تسجيل قرعة فيزا الشغل والعطلة 462 فتح 1 ديسمبر 2026، وإندونيسيا والفلبين دخلوا القرعة لأول مرة."],
 "/australia/study-visa/": ["رسم فيزا الدراسة الحالي 2,500 دولار أسترالي للمتقدم الرئيسي من يوليو 2026، ومن أكتوبر 2026 أغلب الطلبة لازم يقدموا من بره أستراليا."],
 "/new-zealand/work-visa/": ["إدارة الهجرة وافقت تلقائياً على 39% من اعتمادات أصحاب العمل في 2026 (6,766 شركة) — اتأكد من اعتماد صاحب الشغل قبل ما تدفع أي فلوس.",
   "شرط الحد الأدنى للأجر (Median Wage) اتشال من فيزا AEWV من مارس 2025، والمرتب لازم يكون بسعر السوق."],
 "/uk/work-visa/": ["حد المرتب العام لفيزا العامل الماهر 41,700 جنيه إسترليني سنوياً مع استثناءات حسب المهنة، وقائمتا Immigration Salary List وTemporary Shortage List مقرر ينتهوا 31 ديسمبر 2026 — تابع GOV.UK لآخر تحديث."],
 "/germany/work-visa/": ["حد مرتب البطاقة الزرقاء الأوروبية في ألمانيا لسنة 2026 حوالي 50,700 يورو، و45,934 يورو للمهن المطلوبة والخريجين الجداد."],
 "/netherlands/work-visa/": ["حدود مرتب المهاجر عالي المهارة 2027: 6,168 يورو شهريًا، و4,523 يورو لمن تحت 30 سنة، و3,241 يورو لخريجي سنة البحث.", "حد 2026 كان 5,942 يورو شهرياً و4,357 لمن تحت 30 سنة."],
 "/portugal/investment-visa/": ["الفيزا الذهبية البرتغالية شغالة عن طريق صناديق استثمار من 500,000 يورو، وطريق شراء العقارات اتشال."],
 "/spain/investment-visa/": ["⚠️ إسبانيا ألغت الفيزا الذهبية نهائياً من 3 أبريل 2025 — أي حد يعرضها عليك دلوقتي بيبيع لك وهم."],
}

def status_block(path):
    slug = path.strip("/").split("/")[0]
    c = next((x for x in COUNTRIES if x["slug"] == slug), None)
    lines = STATUS.get(path)
    if not lines:
        name = c["name"] if c else "الدولة دي"
        lines = [f"بنرصد تحديثات {name} الرسمية كل يوم — أي تغيير في القوانين أو الرسوم أو المواعيد أو السحوبات هيظهر هنا أول بأول."]
    items = "".join(f"<li>{l}</li>" for l in lines)
    src = (f' — تابع المصدر الرسمي: <a href="{c["source_url"]}" target="_blank" rel="noopener">{c["source_name"]}</a>'
           if c else "")
    return (f'<section class="status-box"><h2>📌 الحالة الحالية</h2>'
            f'<ul class="status-list">{items}</ul>'
            f'<p class="status-updated">آخر تحديث للحالة: {STATUS_UPDATED}{src}</p></section>')


# --------------------------------------- jobs + scholarships (2026-12-06) --
# Mohamed: site covers 3 things — visas, REAL verified jobs, scholarships
# >=50%. Rotate all 12 countries, all fields. Every entry verified against
# official source; never invent salary/funding/deadline.
OPPORTUNITIES = [
 dict(section="jobs", slug="canada-chef-windsor-2026", flag="🇨🇦", country="كندا", country_slug="canada",
  field="ضيافة ومطاعم", title="مطلوب شيف في كندا براتب 37 دولاراً كندياً في الساعة",
  summary="وظيفة شيف واحدة دائمة بدوام كامل في موقع العمل بمدينة ويندزور في مقاطعة أونتاريو، من 32 إلى 44 ساعة أسبوعياً والبداية في أقرب وقت. صاحب العمل يقبل مرشحين آخرين معهم تصريح عمل كندي ساري أو من غيره، لكن تقييم أثر سوق العمل (LMIA) لسه تحت المراجعة وتصريح العمل مش مضمون. الإعلان معروض حتى 21 ديسمبر 2026.",
  pay="37 دولاراً كندياً في الساعة — من 32 إلى 44 ساعة أسبوعياً",
  deadline="21 ديسمبر 2026", verified="9 ديسمبر 2026",
  eligibility=["وظيفة واحدة دائمة بدوام كامل في موقع العمل في ويندزور، أونتاريو","شيفتات صباحية ونهارية ومسائية وليلية وشغل في الويك إند، بمواعيد مرنة","البداية في أقرب وقت ممكن","التقديم مفتوح للمواطنين والمقيمين وكمان مرشحين آخرين مع أو من غير تصريح عمل كندي ساري","في مزايا أخرى مذكورة في الإعلان الرسمي — راجع تفاصيلها هناك"],
  requirements=["راجع شروط ومهام الوظيفة كاملة في الإعلان الرسمي قبل التقديم","جهّز سيرة ذاتية واضحة بخبرتك كشيف","اسأل صاحب العمل بوضوح عن حالة تقييم أثر سوق العمل قبل أي خطوة"],
  steps=["افتح إعلان بنك الوظائف الحكومي الكندي الرسمي قبل 21 ديسمبر 2026","راجع الشروط والمهام كلها في الإعلان نفسه","اتبع تعليمات التقديم المكتوبة في الإعلان (زر إظهار طريقة التقديم)","اسأل بوضوح عن حالة الـLMIA — هو مطلوب ولسه تحت المراجعة ومش معتمد","لو اتقبلت وجت موافقة LMIA إيجابية، صاحب الشغل يبعتلك نسختها وعقد الشغل وخطاب العرض","قدم بعدها على تصريح عمل مرتبط بصاحب الشغل بالورق ده","ممنوع صاحب الشغل أو أي وسيط ياخد منك رسوم توظيف — أي حد يطلب فلوس عشان الشغلانة دي نصب"],
  source_name="بنك الوظائف الحكومي الكندي (Job Bank)", source_url="https://www.jobbank.gc.ca/jobsearch/jobpostingtfw/50258075",
  warn="⚠️ دي مش كفالة فيزا مضمونة: الـLMIA لسه تحت المراجعة، والتقديم لوحده ما يديكش حق السفر أو الشغل في كندا. وبنك الوظائف نفسه بيحذر إنه ما يضمنش صحة الإعلان 100% لأنه منشور من صاحب الشغل مباشرة — ما تدفعش فلوس لأي حد."),
 dict(section="scholarships", slug="canada-york-pise-2027", flag="🇨🇦", country="كندا", country_slug="canada",
  field="كل المجالات — بكالوريوس", title="منحة في كندا بـ45,000 دولار كندي كل سنة",
  summary="منحة رئيس جامعة يورك للتميز الدولي (PISE) للطلاب الدوليين المتقدمين من الثانوية لدراسة البكالوريوس بدوام كامل بداية من خريف 2027: 45,000 دولار كندي كل سنة قابلة للتجديد حتى 3 سنين كمان، يعني 180,000 دولار في 4 سنين. آخر معاد لطلب الطالب 27 يناير 2027، وترشيح المدرسة 4 فبراير 2027.",
  pay="45,000 دولار كندي كل سنة — قابلة للتجديد حتى 180,000 دولار كندي في 4 سنين (بتغطي أغلب أو كل المصاريف الدراسية، والمعيشة زيادة على الطالب)",
  deadline="طلب الطالب: 27 يناير 2027 الساعة 11:59 بالليل بتوقيت شرق كندا — ترشيح المدرسة: 4 فبراير 2027", verified="9 ديسمبر 2026",
  eligibility=["طالب دولي متقدم من الثانوية لدراسة البكالوريوس بدوام كامل في جامعة يورك","البداية في خريف 2027","تفوق دراسي استثنائي","قيادة وخدمة مجتمع وأنشطة إضافية، أو تميز في الفنون أو الرياضة","عدد المنح محدود والقبول مش مضمون"],
  requirements=["ملف أكاديمي قوي بجد — مش درجات بس","أدلة على القيادة وخدمة المجتمع أو التميز في الفنون أو الرياضة","ترشيح رسمي من مدرستك الثانوية","طلب منحة منفصل عن طلب قبول الجامعة"],
  steps=["قدم الأول على بكالوريوس جامعة يورك لخريف 2027 وخد الرقم المرجعي لطلبك","قدم طلب المنحة لوحده — طلب منفصل، ومش لازم يجيلك عرض قبول من الجامعة عشان تقدم عليها","ابعت طلب الطالب قبل 27 يناير 2027 الساعة 11:59 بالليل بتوقيت شرق كندا","كلم مدرستك من بدري عشان ترشحك رسمياً — آخر معاد لترشيح المدرسة 4 فبراير 2027","ما تستناش لآخر لحظة في أي خطوة من الخطوتين"],
  source_name="جامعة يورك الرسمية (York University)", source_url="https://futurestudents.yorku.ca/financing-your-degree/scholarships-bursaries",
  warn="⚠️ المنحة بتغطي أغلب أو كل المصاريف الدراسية بس تكاليف المعيشة زيادة عليك، والقبول مش مضمون لأن عددها محدود. التقديم من موقع الجامعة الرسمي بس — ممنوع تدفع فلوس لأي حد يوعدك بالقبول، ده نصب."),
 dict(section="jobs", slug="canada-carpenter-surrey-2026", flag="🇨🇦", country="كندا", country_slug="canada",
  field="نجارة وإنشاءات", title="مطلوب 6 نجارين في كندا براتب 38.50 دولار في الساعة",
  summary="وظيفة نجار دائمة بدوام كامل في مدينة ساري بمقاطعة بريتيش كولومبيا، 6 أماكن، من غير شهادة جامعية، وخبرة من سنتين لأقل من 3 سنين. التقديم مفتوح للأجانب حتى 11 ديسمبر 2026، وتصريح العمل مرتبط بموافقة LMIA اللي لسه قيد المراجعة.",
  pay="38.50 دولار كندي في الساعة — 40 ساعة أسبوعياً (حوالي 6,673 دولار كندي شهرياً قبل الضريبة)",
  deadline="11 ديسمبر 2026", verified="6 ديسمبر 2026",
  eligibility=["خبرة نجارة من سنتين لأقل من 3 سنين","إنجليزي","من غير شهادة جامعية أو دبلومة","قدرة على حمل أوزان تقيلة والشغل واقف ومتحرك","التقديم مفتوح للمواطنين والمقيمين وكمان مرشحين من بره كندا مع أو من غير تصريح عمل ساري"],
  requirements=["قراءة المخططات والرسومات","قياس وقطع وتشكيل وتجميع الخشب والمواد البديلة","ترميم وإصلاح المباني الخشبية","الإشراف على عمال وتدريب متدربين عند الحاجة"],
  steps=["افتح إعلان بنك الوظائف الحكومي الكندي الرسمي قبل 11 ديسمبر 2026","اعمل حساب باحث عن عمل وفعّل حساب Plus عشان تقدر ترفع سيرتك الذاتية وتقدم مباشرة","ابعت سيرة ذاتية واضحة فيها خبرة النجارة والمخططات والترميم والإشراف","لو اتقبلت، صاحب الشغل لازم يجيب موافقة LMIA إيجابية الأول — وهي لسه قيد المراجعة ومش مضمونة","بعد الموافقة، صاحب الشغل يبعتلك نسخة LMIA ورقم الملف وعقد الشغل وخطاب العرض","قدم على تصريح عمل مرتبط بصاحب الشغل من بره كندا بالورق ده وخطابات الخبرة","ممنوع صاحب الشغل أو أي وسيط ياخد منك فلوس توظيف — ده ضد القانون الكندي"],
  source_name="بنك الوظائف الحكومي الكندي (Job Bank)", source_url="https://www.jobbank.gc.ca/jobsearch/jobposting/50441213",
  warn="⚠️ دي مش كفالة فيزا مضمونة: الـLMIA لسه قيد المراجعة، والتقديم لوحده ما يديكش حق السفر أو الشغل في كندا. وبنك الوظائف نفسه بيحذر إنه ما يضمنش صحة الإعلان 100% لأنه منشور من صاحب الشغل مباشرة — ما تدفعش فلوس لأي حد."),
 dict(section="scholarships", slug="gates-cambridge-2027", flag="🏴󠁧󠁢󠁥󠁮󠁧󠁿", country="إنجلترا", country_slug="uk",
  field="كل المجالات — دراسات عليا", title="منحة كاملة 100% في جامعة كامبريدج بإنجلترا",
  summary="منحة Gates Cambridge بتغطي تكلفة الدراسة كاملة في جامعة كامبريدج للدراسات العليا، حوالي 70 منحة كل سنة، ومتاحة لمواطني أي دولة بره إنجلترا بما فيهم الدول العربية. آخر معاد حسب الكورس: 8 ديسمبر 2026 أو 6 يناير 2027.",
  pay="تمويل كامل 100%: رسوم الجامعة كاملة + بدل معيشة 23,152 جنيه إسترليني في السنة + تذاكر طيران + رسوم الفيزا والتأمين الصحي",
  deadline="8 ديسمبر 2026 أو 6 يناير 2027 حسب الكورس (11:59 بالليل بتوقيت إنجلترا)", verified="6 ديسمبر 2026",
  eligibility=["مواطن أي دولة بره المملكة المتحدة — الدول العربية مؤهلة","متقدم لكورس دراسات عليا مؤهل في كامبريدج: دكتوراه أو ماجستير سنة واحدة بدوام كامل","مش للبكالوريوس ولا MBA ولا كورسات جزئية (غير الدكتوراه)","مفيش حد أدنى رسمي للمعدل، بس التميز الأكاديمي أساسي","إنجليزي قوي حسب متطلبات قبول كامبريدج"],
  requirements=["تميز أكاديمي واضح","سبب مقنع لاختيار الكورس وخططك بعده","التزام بتحسين حياة الآخرين","قدرة على القيادة","خطابا توصية أكاديمية + خطاب توصية إضافي خاص بالمنحة"],
  steps=["اختار كورس دراسات عليا مؤهل في جامعة كامبريدج","شوف معاد تقديم الكورس ومعاد تمويله في دليل كورسات كامبريدج واشتغل على الأقرب","قدم من بوابة التقديم للدراسات العليا الرسمية في كامبريدج","املأ قسم قبول الكورس وقسم الكلية وقسم منحة Gates Cambridge في جزء التمويل","جاوب أسئلة المنحة الأربعة: التميز الأكاديمي، ليه الكورس ده، خدمة الآخرين، القيادة","لو دكتوراه، جهّز مقترح البحث المطلوب","اتأكد إن التقديم وكل خطابات التوصية اتبعتوا قبل 11:59 بالليل بتوقيت إنجلترا في معادك"],
  source_name="منحة Gates Cambridge الرسمية", source_url="https://www.gatescambridge.org/apply/how-to-apply/",
  warn="⚠️ المعاد قريب جداً لبعض الكورسات (8 ديسمبر 2026) — لو كورسك معاده كده وملفك مش جاهز، ركّز على كورس معاده 6 يناير 2027 أو جهّز نفسك للسنة الجاية. المنحة ما بتغطيش رسم تقديم الجامعة نفسه."),
]

from opportunities_data import SEED_OPPORTUNITIES
OPPORTUNITIES.extend(SEED_OPPORTUNITIES)
import glob as _opp_glob, importlib as _opp_il
for _m in sorted(_opp_glob.glob('opportunities_extra_*.py')):
    OPPORTUNITIES.extend(_opp_il.import_module(_m[:-3]).OPPORTUNITIES)

# Mohamed 2026-12-18 audit: remove expired (see removed_expired.py)
from removed_expired import REMOVED_EXPIRED
OPPORTUNITIES = [o for o in OPPORTUNITIES if f"{o['section']}/{o['slug']}" not in REMOVED_EXPIRED]

# AdSense Option A consolidation (Mohamed 2026-12-18 'اوك شيل'):
# keep only REAL dated opportunities (deadline date today/future) or
# verified-today site-first pages; generic evergreen quota pages removed
# (redirect stubs to country hubs generated by consolidation script).
import datetime as _cdt
_AR_M = {"يناير":1,"فبراير":2,"مارس":3,"أبريل":4,"ابريل":4,"مايو":5,"يونيو":6,
         "يوليو":7,"أغسطس":8,"اغسطس":8,"سبتمبر":9,"أكتوبر":10,"اكتوبر":10,
         "نوفمبر":11,"ديسمبر":12}
def _opp_dates(text):
    out=[]
    for d,m,y in re.findall(r"(\d{1,2})\s+("+"|".join(_AR_M)+r")\s+(202\d)", str(text)):
        try: out.append(_cdt.date(int(y),_AR_M[m],int(d)))
        except ValueError: pass
    return out
_CONSOLIDATION_TODAY = _cdt.date(2026,12,18)
REMOVED_GENERIC_OPPS = [o for o in OPPORTUNITIES
    if not ((_opp_dates(o.get("deadline","")) and max(_opp_dates(o["deadline"])) >= _CONSOLIDATION_TODAY)
            or "18 ديسمبر 2026" in str(o.get("verified","")))]
OPPORTUNITIES = [o for o in OPPORTUNITIES if o not in REMOVED_GENERIC_OPPS]

def build_opportunities():
    for section, hub_title, icon, intro in [
        ("jobs", "فرص العمل", "💼",
         "فرص شغل حقيقية بنراجعها من المصدر الرسمي قبل النشر: المرتب، الشروط، هل الأجانب يقدروا يقدموا قانونياً وطريق تصريح العمل بصراحة، وطريقة التقديم خطوة بخطوة. بنلف على الـ80 دولة كلها — وفي كل المجالات: طب وتمريض وهندسة وزراعة وصناعة وتقنية وحرف وغيرها."),
        ("scholarships", "منح دراسية", "🎓",
         "منح دراسية كاملة أو 80% أو 50% على الأقل، من جامعات وحكومات رسمية: مين يقدر يقدم، التمويل بيغطي إيه بالظبط، آخر معاد، وطريقة التقديم خطوة بخطوة. بنلف على الـ80 دولة كلها وفي كل المجالات: طب وهندسة وزراعة وتقنية وإدارة وغيرها.")]:
        items = [o for o in OPPORTUNITIES if o["section"] == section]
        countries_f = sorted({(o["country_slug"], o["flag"]+" "+o["country"]) for o in items})
        fields_f = sorted({o["field"] for o in items})
        filter_html = ('<div class="opp-filters" data-opp-filters>'
          '<div class="opp-filter-row"><span class="opp-filter-label">الدولة:</span>'
          '<button type="button" class="opp-chip is-active" data-filter-country="all">كل الدول</button>'
          + "".join(f'<button type="button" class="opp-chip" data-filter-country="{cs}">{cn}</button>' for cs, cn in countries_f)
          + '</div><div class="opp-filter-row"><span class="opp-filter-label">المجال:</span>'
          '<button type="button" class="opp-chip is-active" data-filter-field="all">كل المجالات</button>'
          + "".join(f'<button type="button" class="opp-chip" data-filter-field="{f}">{f}</button>' for f in fields_f)
          + '</div><p class="opp-empty" hidden>مفيش نتائج مطابقة للفلتر ده دلوقتي — جرّب دولة أو مجال تاني، وبنضيف فرص جديدة كل يوم.</p></div>')
        cards = "".join(
            f'<a class="news-card update-card opp-card" data-country="{o["country_slug"]}" data-field="{o["field"]}" href="/{section}/{o["slug"]}/">'
            f'<span class="update-date">{o["flag"]} {o["country"]} — {o["field"]}</span>'
            f'<p><strong>{o["title"]}</strong></p><p>{o["pay"]}</p>'
            f'<p>⏰ آخر معاد: {o["deadline"]}</p><span>اقرأ التفاصيل وطريقة التقديم ←</span></a>'
            for o in items)
        body = f"""
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← {hub_title}</nav>
  <section class="section"><h1>{icon} {hub_title}</h1><p>{intro}</p>
  <p class="note">كل فرصة هنا متأكدين منها من المصدر الرسمي وتاريخ التأكد مكتوب في صفحتها. ما تدفعش فلوس لأي وسيط عشان وظيفة أو منحة — التقديم الرسمي من اللينك اللي في الصفحة.</p>
  {filter_html}
  <div class="news-grid">{cards}</div></section>
</div>"""
        ALL_PATHS.append(page(f"/{section}/", hub_title, intro[:200], body, active=f"/{section}/"))
        for o in items:
            body = f"""
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{section}/">{hub_title}</a> ← {o["country"]}</nav>
  <section class="section"><h1>{o["flag"]} {o["title"]}</h1>
  <p class="page-updated">🕐 آخر تأكد من المصدر الرسمي: {o["verified"]}</p>
  <p>{o["summary"]}</p>
  <h2>{'💰 المرتب' if section=='jobs' else '💰 التمويل'}</h2><p><strong>{o["pay"]}</strong></p>
  <h2>⏰ آخر معاد للتقديم</h2><p><strong>{o["deadline"]}</strong></p>
  <h2>✅ مين يقدر يقدم</h2>{ul(o["eligibility"])}
  <h2>📋 المتطلبات</h2>{ul(o["requirements"])}
  <h2>🧭 طريقة التقديم خطوة بخطوة</h2>{ol(o["steps"])}
  <p class="note">{o["warn"]}</p>
  {apply_box(o, section, o["country_slug"], o["slug"], f'/{section}/{o["slug"]}/')}
  {walkthrough_block(f'/{section}/{o["slug"]}/')}
  <p class="source-line">المصدر الرسمي: <a href="{o["source_url"]}" target="_blank" rel="noopener">{o["source_name"]}</a> — قدم من اللينك الرسمي ده بس.</p>
  </section>
</div>"""
            ALL_PATHS.append(page(f'/{section}/{o["slug"]}/', o["title"], o["summary"][:200], body, active=f"/{section}/"))


def opp_card(o):
    return (f'<a class="news-card update-card opp-card" data-country="{o["country_slug"]}" data-field="{o["field"]}" href="/{o["section"]}/{o["slug"]}/">'
            f'<span class="update-date">{o["flag"]} {o["country"]} — {o["field"]}</span>'
            f'<p><strong>{o["title"]}</strong></p><p>{o["pay"]}</p>'
            f'<p>⏰ آخر معاد: {o["deadline"]}</p><span>اقرأ التفاصيل وطريقة التقديم ←</span></a>')

def country_opportunities_preview(c, section):
    items = [o for o in OPPORTUNITIES if o["section"] == section and o["country_slug"] == c["slug"]]
    icon, label = ("💼", f'فرص العمل في {c["name"]}') if section == "jobs" else ("🎓", f'المنح الدراسية في {c["name"]}')
    if items:
        inner = f'<div class="news-grid">{"".join(opp_card(o) for o in items)}</div>'
    else:
        inner = (f'<div class="soon-box"><p>لسه بنجهّز أول {"فرص عمل" if section=="jobs" else "منح دراسية"} حقيقية ومتأكد منها من المصدر الرسمي في {c["name"]} — جاي قريباً. '
                 f'تابعنا وهننشرها هنا أول ما تجهز، وشوف في نفس الوقت <a href="/{section}/">كل {"فرص العمل" if section=="jobs" else "المنح الدراسية"} في الـ20 دولة</a>.</p></div>')
    return (f'<section class="section" id="{section}-{c["slug"]}"><h2>{icon} {label}</h2>{inner}'
            f'<p class="socials"><a href="/{c["slug"]}/{section}/">{icon} ادخل قسم {label} ←</a></p></section>')

def build_country_opportunity_pages():
    for slug in ORDER:
        c = next(x for x in COUNTRIES if x["slug"] == slug)
        for section in ("jobs", "scholarships"):
            icon, label = ("💼", f'فرص العمل في {c["name"]}') if section == "jobs" else ("🎓", f'المنح الدراسية في {c["name"]}')
            items = [o for o in OPPORTUNITIES if o["section"] == section and o["country_slug"] == slug]
            if not items:
                continue  # Option A: empty country section -> redirect stub to global hub
            fields_f = sorted({o["field"] for o in items})
            filter_html = ""
            if items:
                filter_html = ('<div class="opp-filters" data-opp-filters><div class="opp-filter-row">'
                    '<span class="opp-filter-label">المجال:</span>'
                    '<button type="button" class="opp-chip is-active" data-filter-field="all">كل المجالات</button>'
                    + "".join(f'<button type="button" class="opp-chip" data-filter-field="{f}">{f}</button>' for f in fields_f)
                    + '</div><p class="opp-empty" hidden>مفيش نتائج في المجال ده دلوقتي.</p></div>')
                inner = filter_html + f'<div class="news-grid">{"".join(opp_card(o) for o in items)}</div>'
            else:
                inner = (f'<div class="soon-box"><p>جاي قريباً — بنراجع دلوقتي أول {"فرص عمل" if section=="jobs" else "منح دراسية"} في {c["name"]} من المصادر الرسمية، وهننشرها هنا بالمرتب أو التمويل وطريقة التقديم خطوة بخطوة أول ما نتأكد منها.</p>'
                         f'<p class="socials"><a href="/{section}/">شوف كل {"فرص العمل" if section=="jobs" else "المنح الدراسية"} في الـ20 دولة</a> '
                         f'<a href="{YT}" target="_blank" rel="noopener">{YT_SVG} اشترك في اليوتيوب</a></p></div>')
            body = f"""
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container"><div class="country-hero-flag">{c["flag"]}</div>
  <h1>{icon} {label}</h1><p>{c["tagline"]}</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{slug}/">{c["name"]}</a> ← {label}</nav>
  <nav class="country-tabs" aria-label="أقسام {c["name"]}">
    <a href="/{slug}/immigration/">🌍 هجرة {c["name"]}</a>
    <a class="{'active' if section=='jobs' else ''}" href="/{slug}/jobs/">💼 عمل في {c["name"]}</a>
    <a class="{'active' if section=='scholarships' else ''}" href="/{slug}/scholarships/">🎓 دراسة في {c["name"]}</a>
    <a href="/{slug}/tourism/">🧳 سياحة في {c["name"]}</a>
  </nav>
  <section class="section"><h2>{icon} {label}</h2>
  <p>{'فرص شغل حقيقية في ' + c["name"] + ' بنراجعها من المصدر الرسمي: المرتب، الشروط، هل الأجانب يقدروا يقدموا قانونياً وطريق تصريح العمل بصراحة، وطريقة التقديم خطوة بخطوة. كل المجالات: طب وتمريض وهندسة وزراعة وصناعة وتقنية وحرف وغيرها.' if section=='jobs' else 'منح دراسية في ' + c["name"] + ' كاملة أو 80% أو 50% على الأقل، من جامعات وحكومات رسمية: مين يقدر يقدم، التمويل بيغطي إيه، آخر معاد، وطريقة التقديم خطوة بخطوة. كل المجالات.'}</p>
  {inner}</section>
</div>"""
            ALL_PATHS.append(page(f"/{slug}/{section}/", label,
                f"{label}: {'فرص شغل حقيقية بالمرتب وطريقة التقديم القانونية' if section=='jobs' else 'منح كاملة وجزئية بشروط الأهلية وطريقة التقديم'} في {c['name']} من المصدر الرسمي.",
                body, active=f"/{section}/"))

def build_immigration_hub():
    ordered = [next(c for c in COUNTRIES if c["slug"] == s) for s in ORDER]
    cards = "".join(country_card(c) for c in ordered)
    body = f'''
<section class="country-hero" style="background:linear-gradient(135deg,#0b1f3a,#14508c)">
  <div class="container">
    <div class="country-hero-flag">🌍</div>
    <h1>قسم الهجرة</h1>
    <p>كل أنواع الفيز في 20 دولة، مفصّصة حتة حتة ومشروحة بالتفصيل من المصدر الرسمي.</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← الهجرة</nav>
  <section class="section"><h2>🌍 الهجرة والسفر — اختار الدولة</h2>
  <p>دوس على أي دولة وهتلاقي كل طرقها: فيزا عمل، سياحة وزيارة، دراسة، هجرة بالنقاط، لم شمل وجواز وخطوبة، استثمار وريادة أعمال، وأي فيزا خاصة البلد عاملاها — كل واحدة ليها صفحتها بالمواصفات والمتطلبات والورق المطلوب والخطوات واحدة واحدة والرسوم والحالة الحالية أول بأول.</p>
  <div class="countries-grid">{cards}</div></section>
  <section class="section"><h2>أقسام الموقع التانية</h2>
  <div class="main-cards">
    <a class="main-card main-card-jobs" href="/jobs/"><span class="main-card-icon">💼</span><span class="main-card-title">فرص العمل</span><span class="main-card-desc">فرص شغل حقيقية بالمرتب وطريقة التقديم القانونية في الـ20 دولة.</span><span class="main-card-more">شوف فرص العمل ←</span></a>
    <a class="main-card main-card-scholarships" href="/scholarships/"><span class="main-card-icon">🎓</span><span class="main-card-title">المنح الدراسية</span><span class="main-card-desc">منح كاملة وجزئية 50% على الأقل في الـ20 دولة وكل المجالات.</span><span class="main-card-more">شوف المنح الدراسية ←</span></a>
  </div></section>
</div>'''
    ALL_PATHS.append(page("/immigration/", "قسم الهجرة — كل أنواع الفيز في 20 دولة",
        "قسم الهجرة في ماظا حول العالم: كل أنواع الفيز في أمريكا وكندا وأستراليا ونيوزيلندا وإنجلترا وألمانيا وإيطاليا وإسبانيا وهولندا والبرتغال وسلوفينيا وسلوفاكيا، بالمتطلبات والورق والخطوات.",
        body, active="/immigration/"))


# ------------------------------------------------------------- tourism --
# Mohamed 2026-12-08: tourism for ALL 16 countries, each split into its
# states/provinces/regions. Phase 1: USA all 50 states + top 6 regions
# for each other country; remaining regions added in later phases.
from tourism_usa_a import REGIONS as _USA_A
from tourism_usa_b import REGIONS as _USA_B
from tourism_world_a import REGIONS as _WORLD_A
from tourism_world_b import REGIONS as _WORLD_B
from tourism_details_a import DETAILS as _DET_A
from tourism_details_b import DETAILS as _DET_B
from tourism_images import IMAGES as _IMG_BASE
import glob as _glob, importlib as _il
TOURISM_DETAILS = {**_DET_A, **_DET_B}
TOURISM_IMAGES = dict(_IMG_BASE)
for _f in sorted(_glob.glob(os.path.join(ROOT, "tourism_details_*.py"))):
    _m = os.path.splitext(os.path.basename(_f))[0]
    if _m in ("tourism_details_a", "tourism_details_b"): continue
    TOURISM_DETAILS.update(_il.import_module(_m).DETAILS)
for _f in sorted(_glob.glob(os.path.join(ROOT, "tourism_images_*.py"))):
    _m = os.path.splitext(os.path.basename(_f))[0]
    TOURISM_IMAGES.update(_il.import_module(_m).IMAGES)
TOURISM = {"usa": _USA_A + _USA_B}
TOURISM.update(_WORLD_A); TOURISM.update(_WORLD_B)
for _f in sorted(_glob.glob(os.path.join(ROOT, "tourism_regions_extra_*.py"))):
    TOURISM.update(_il.import_module(os.path.splitext(os.path.basename(_f))[0]).REGIONS)
TOURISM_UNIT = {"usa":"ولاية","canada":"مقاطعة","australia":"ولاية","new-zealand":"منطقة","uk":"منطقة","germany":"ولاية","italy":"منطقة","spain":"منطقة","netherlands":"مقاطعة","portugal":"منطقة","slovenia":"منطقة","slovakia":"منطقة","france":"منطقة","switzerland":"منطقة","ireland":"منطقة","sweden":"منطقة"}
# total real regions per country (for honest phase reporting on hubs)
TOURISM_TOTAL = {"usa":50,"canada":13,"australia":8,"new-zealand":16,"uk":4,"germany":16,"italy":20,"spain":19,"netherlands":12,"portugal":20,"slovenia":12,"slovakia":8,"france":13,"switzerland":26,"ireland":4,"sweden":21}

def _flights_box(country_name=""):
    return (f'<section class="section"><h2>✈️ تذاكر الطيران</h2><div class="soon-box">'
            f'<p>قارن أسعار تذاكر الطيران من بلدك لأي بلد{(" لرحلتك إلى " + country_name) if country_name else ""} — اختار مدينة المغادرة والوصول والتاريخ، وهنفتحلك نتائج البحث والأسعار على طول.</p>'
            f'<p><a class="btn btn-gold" href="/flights/">✈️ دور على تذاكر طيران من بلدك لأي بلد ←</a></p></div></section>')

# --------------------------------------------------------------- flights --
# Mohamed 2026-12-08: /flights/ search form -> Aviasales (Travelpayouts
# marker 614042). Booking/payment happen at the airline/booking site.
_FLIGHT_ORIGINS = [("القاهرة", "CAI"), ("الرياض", "RUH"), ("دبي", "DXB"),
    ("الدوحة", "DOH"), ("الكويت", "KWI"), ("عمّان", "AMM"), ("بيروت", "BEY"),
    ("الدار البيضاء", "CMN"), ("تونس", "TUN"), ("الجزائر", "ALG"), ("بغداد", "BGW")]
_FLIGHT_DESTS = _FLIGHT_ORIGINS + [("نيويورك", "JFK"), ("لوس أنجلوس", "LAX"),
    ("ميامي", "MIA"), ("شيكاغو", "ORD"), ("تورونتو", "YYZ"), ("فانكوفر", "YVR"),
    ("لندن", "LHR"), ("باريس", "CDG"), ("فرانكفورت", "FRA"), ("أمستردام", "AMS"),
    ("مدريد", "MAD"), ("روما", "FCO"), ("لشبونة", "LIS"), ("سيدني", "SYD"),
    ("أوكلاند", "AKL"), ("زيورخ", "ZRH"), ("دبلن", "DUB"), ("ستوكهولم", "ARN"),
    ("فيينا", "VIE"), ("براتيسلافا", "BTS"), ("ليوبليانا", "LJU")]

def build_flights():
    def _opts(cities, selected):
        return "".join(
            f'<option value="{code}"{" selected" if code == selected else ""}>{name} ({code})</option>'
            for name, code in cities)
    body = """
<section class="country-hero" style="background:linear-gradient(135deg,#0b1f3a,#14508c)">
  <div class="container">
    <div class="country-hero-flag">✈️</div>
    <h1>حجز تذاكر طيران</h1>
    <p>قارن الأسعار من أي مدينة في العالم لأي مدينة في العالم: اكتب اسم مدينة المغادرة والوصول (بالعربي أو الإنجليزي) واختار من الاقتراحات، واختار التاريخ، ودوس بحث وهنفتحلك النتائج والأسعار من شركات الطيران ومواقع الحجز على طول.</p>
  </div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← تذاكر الطيران</nav>
  <section class="section"><h2>✈️ دور على رحلتك</h2>
  <form id="flights-form" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;align-items:end;background:rgba(20,80,140,.08);border:1px solid rgba(20,80,140,.25);border-radius:14px;padding:18px">
    <label>من أي مدينة / مطار في العالم — اكتب اسم المدينة
      <span style="display:block;position:relative;margin-top:6px">
        <input id="flight-from-text" type="text" autocomplete="off" required placeholder="e.g. Egypt, Cairo, Orlando, Tokyo" value="Cairo (CAI)" style="display:block;width:100%;padding:10px;border-radius:8px;box-sizing:border-box">
        <input id="flight-from" type="hidden" value="CAI">
        <span id="flight-from-list" role="listbox" style="display:none;position:absolute;inset-inline:0;top:100%;z-index:60;background:var(--card,#fff);color:inherit;border:1px solid rgba(128,128,128,.4);border-radius:10px;max-height:320px;overflow:auto;box-shadow:0 10px 30px rgba(0,0,0,.25);text-align:start"></span>
      </span>
    </label>
    <label>إلى أي مدينة / مطار في العالم — اكتب اسم المدينة
      <span style="display:block;position:relative;margin-top:6px">
        <input id="flight-to-text" type="text" autocomplete="off" required placeholder="e.g. Canada, New York, Alexandria, Tokyo" value="New York (NYC)" style="display:block;width:100%;padding:10px;border-radius:8px;box-sizing:border-box">
        <input id="flight-to" type="hidden" value="NYC">
        <span id="flight-to-list" role="listbox" style="display:none;position:absolute;inset-inline:0;top:100%;z-index:60;background:var(--card,#fff);color:inherit;border:1px solid rgba(128,128,128,.4);border-radius:10px;max-height:320px;overflow:auto;box-shadow:0 10px 30px rgba(0,0,0,.25);text-align:start"></span>
      </span>
    </label>
    <label>تاريخ المغادرة
      <input type="date" id="flight-depart" required style="display:block;width:100%;margin-top:6px;padding:10px;border-radius:8px">
    </label>
    <label>تاريخ الرجوع (اختياري — سيبه فاضي لو ذهاب بس)
      <input type="date" id="flight-return" style="display:block;width:100%;margin-top:6px;padding:10px;border-radius:8px">
    </label>
    <label>عدد المسافرين
      <select id="flight-pax" style="display:block;width:100%;margin-top:6px;padding:10px;border-radius:8px">
        <option value="1" selected>مسافر واحد</option><option value="2">2 مسافرين</option>
        <option value="3">3 مسافرين</option><option value="4">4 مسافرين</option>
        <option value="5">5 مسافرين</option><option value="6">6 مسافرين</option>
        <option value="7">7 مسافرين</option><option value="8">8 مسافرين</option>
        <option value="9">9 مسافرين</option>
      </select>
    </label>
    <button type="submit" class="btn btn-gold" style="padding:12px 18px;border:0;cursor:pointer">🔍 ابحث وقارن الأسعار</button>
  </form>
  <p id="flights-error" class="note" role="alert" style="color:#b03030"></p>
  <p>ازاي بيشتغل البحث؟ إحنا بنبعتك لصفحة نتائج البحث عند شريك الحجز (Aviasales)، وهناك هتشوف الأسعار من شركات طيران ومواقع حجز كتير وتقارن بينها. <strong>الحجز والدفع بيتموا عند شركة الطيران أو موقع الحجز نفسه</strong>، مش عندنا — احنا مش شركة طيران ولا وكالة سفر، احنا بس بنساعدك توصل لأحسن سعر. روابط الحجز قد تمنحنا عمولة دون تكلفة إضافية عليك، والسعر اللي بتدفعه هو نفسه.</p>
  </section>
  <section class="section"><h2>💡 نصايح قبل ما تحجز</h2>
  <ul>
    <li><strong>احجز بدري:</strong> كل ما حجزت بدري، خصوصاً قبل السفر بشهرين أو تلاتة، غالباً هتلاقي أسعار أحسن — والأسعار بتولّع في المواسم والأعياد.</li>
    <li><strong>قارن أيام مختلفة:</strong> جرّب تقدّم أو تأخّر يوم أو اتنين، وأيام وسط الأسبوع غالباً أرخص من الويك إند.</li>
    <li><strong>انتبه للشنط:</strong> اتأكد التذكرة شاملة شنطة مسجلة ولا شنطة يد بس، لأن إضافة الشنط بعدين ممكن تزود السعر كتير.</li>
    <li><strong>انتبه للترانزيت:</strong> شوف عدد محطات التوقف ومدة الانتظار بين الرحلات، ومحطة ترانزيت طويلة أوي أو قصيرة أوي ممكن تتعبك أو تضيّع عليك الرحلة اللي بعدها.</li>
    <li><strong>فيزا الترانزيت:</strong> بعض دول الترانزيت بتطلب فيزا ترانزيت حتى لو مش هتخرج من المطار، حسب جنسيتك ودولة التوقف — اتأكد من الموقع الرسمي أو شركة الطيران قبل الحجز.</li>
    <li><strong>راجع الاسم والتواريخ:</strong> قبل الدفع، اتأكد اسمك مكتوب زي جواز السفر بالظبط، وإن تواريخ الذهاب والرجوع صح.</li>
  </ul>
  <p class="note">الأسعار اللي هتشوفها عند شريك الحجز بتتغير حسب اليوم والموسم وتوفر المقاعد، والتأكيد النهائي للسعر وشروط التذكرة (الشنط، التغيير، الاسترداد) بيكون عند شركة الطيران أو موقع الحجز وقت الدفع.</p>
  </section>
</div>
<script>window.AIRPORT_LANG='ar';</script>
<script src="/assets/js/airports.js?v=20261208"></script>
<script src="/assets/js/airport-search.js?v=20261208e"></script>
<script>
(function () {
  var form = document.getElementById('flights-form');
  setupAirportInput(document.getElementById('flight-from-text'), document.getElementById('flight-from'), document.getElementById('flight-from-list'));
  setupAirportInput(document.getElementById('flight-to-text'), document.getElementById('flight-to'), document.getElementById('flight-to-list'));
  if (!form) return;
  function ddmm(v) { var p = v.split('-'); return p[2] + p[1]; }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var from = resolveAirport(document.getElementById('flight-from-text'), document.getElementById('flight-from'));
    var to = resolveAirport(document.getElementById('flight-to-text'), document.getElementById('flight-to'));
    var depart = document.getElementById('flight-depart').value;
    var ret = document.getElementById('flight-return').value;
    var pax = document.getElementById('flight-pax').value;
    var err = document.getElementById('flights-error');
    err.textContent = '';
    if (!from || !to) { err.textContent = 'اكتب اسم المدينة واختارها من الاقتراحات اللي هتظهر تحتها.'; return; }
    if (from === to) { err.textContent = 'اختار مدينة وصول مختلفة عن مدينة المغادرة.'; return; }
    if (!depart) { err.textContent = 'اختار تاريخ المغادرة الأول.'; return; }
    if (ret && ret < depart) { err.textContent = 'تاريخ الرجوع لازم يكون بعد تاريخ المغادرة.'; return; }
    var url = 'https://www.aviasales.com/search/' + from + ddmm(depart) + to +
              (ret ? ddmm(ret) : '') + pax + '?marker=614042';
    window.open(url, '_blank', 'noopener');
  });
})();
</script>"""
    ALL_PATHS.append(page("/flights/", "حجز تذاكر طيران — قارن الأسعار من بلدك لأي بلد",
        "دور على تذاكر طيران وقارن الأسعار من القاهرة والرياض ودبي والدوحة ومدن عربية كتير لأمريكا وكندا وأوروبا وأستراليا ونيوزيلندا، والحجز والدفع عند شركة الطيران أو موقع الحجز.",
        body, active="/flights/"))


def _tourism_tabs(c, active_tourism=True):
    return f"""<nav class="country-tabs" aria-label="أقسام {c['name']}">
    <a href="/{c['slug']}/immigration/">🌍 هجرة {c['name']}</a>
    <a href="/{c['slug']}/jobs/">💼 عمل في {c['name']}</a>
    <a href="/{c['slug']}/scholarships/">🎓 دراسة في {c['name']}</a>
    <a class="{'active' if active_tourism else ''}" href="/{c['slug']}/tourism/">🧳 سياحة في {c['name']}</a>
  </nav>"""

def _photo_card(href, item):
    im = TOURISM_IMAGES.get(item.get("img_slug", item["slug"]), {})
    img = (f'<img src="{im["img"]}" alt="{html.escape(item["name"])}" loading="lazy" decoding="async" width="800" height="600" onerror="this.remove()">'
           if im.get("img") else "")
    price = item.get("price","")
    desc = item.get("desc","")
    return (f'<article class="photo-card">{img}<span class="photo-card-body">'
            f'<h3>{item["name"]}</h3><p>{item["tagline"]}</p>'
            + (f'<p>{desc}</p>' if desc else "")
            + (f'<p><strong>💰 الأسعار تقريبًا:</strong> {price} (تقريبية وبتتغير حسب الموسم — أكد من المكان الرسمي قبل ما تروح)</p>' if price else "")
            + '</span></article>')

def _detail_page(c, slug, r, item, kind):
    im = TOURISM_IMAGES.get(item.get("img_slug", item["slug"]), {})
    icon = {"places":"📍","food":"🍽️","activities":"🎯"}[kind]
    kind_ar = {"places":"أحلى الأماكن","food":"الأكل المشهور","activities":"ايه اللي يتعمل هناك"}[kind]
    credit = (f'<p class="img-credit">📷 الصورة: <a href="{im["src"]}" target="_blank" rel="noopener">Wikimedia Commons</a>'
              f'{" — " + html.escape(im["artist"]) if im.get("artist") else ""} ({html.escape(im.get("lic",""))})</p>') if im.get("img") else ""
    hero = (f'<figure class="detail-hero"><img src="{im["img"]}" alt="{html.escape(item["name"])}" loading="eager" decoding="async" width="800" height="600" onerror="this.remove()">{credit}</figure>') if im.get("img") else ""
    eat_label = {"places":"🍽️ كل واشرب ايه هناك","food":"📍 تتاكل فين","activities":"🍽️ كل واشرب ايه حوالين النشاط"}[kind]
    body = f"""
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container"><div class="country-hero-flag">{c["flag"]}</div>
  <h1>{icon} {item["name"]}</h1><p>{item["tagline"]} — {r["name"]}، {c["name"]}</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{slug}/">{c["name"]}</a> ← <a href="/{slug}/tourism/">سياحة {c["name"]}</a> ← <a href="/{slug}/tourism/{r["slug"]}/">{r["name"]}</a> ← {item["name"]}</nav>
  {_tourism_tabs(c)}
  {hero}
  <section class="section"><h2>عن {item["name"]}</h2><p>{item["desc"]}</p></section>
  <section class="section"><div class="info-box">
    <p><strong>📍 العنوان / المنطقة:</strong> {item["location"]}</p>
    <p><strong>💰 الأسعار التقريبية:</strong> {item["price"]}</p>
    <p><strong>{eat_label}:</strong> {item["eat"]}</p>
    <p><strong>🗓️ أحسن وقت:</strong> {item["best"]}</p>
  </div>
  <p class="note">الأسعار تقريبية للإرشاد وبتتغير حسب الموسم والمكان، اتأكد قبل ما تروح.</p></section>
  <section class="section"><h2>💡 نصايح عملية</h2>{ul(item["tips"])}</section>
  {_flights_box(c["name"])}
  <section class="section"><h2>{kind_ar} التانية في {r["name"]}</h2>
  <p><a href="/{slug}/tourism/{r["slug"]}/">🧳 ارجع لدليل {r["name"]} كله: الأماكن والأكل بالصور</a></p></section>
</div>"""
    ALL_PATHS.append(page(f"/{slug}/tourism/{r['slug']}/{item['slug']}/",
        f"{item['name']} — {r['name']}، {c['name']}",
        f"{item['name']} في {r['name']} ({c['name']}): {item['tagline']} — العنوان والأسعار التقريبية والأكل والنصايح.",
        body, active=f"/{slug}/"))

def _activities(det, r):
    if det.get("activities"): return det["activities"]
    out=[]
    for i, txt in enumerate(r["do"]):
        place = det["places"][i % len(det["places"])]
        out.append({"slug": f"activity-{i+1}", "img_slug": f"{r['slug']}-activity-{i+1}",
            "name": txt.split(" (")[0][:80], "tagline": txt, "desc": txt + f" دي من أحلى الحاجات اللي تتعمل في {r['name']}، وبتديك صورة حقيقية عن روح المكان وناسه. خد وقتك فيها وما تستعجلش، لأن تفاصيلها الصغيرة هي اللي بتخلي الرحلة تتحكي بعد ما ترجع.",
            "location": f"{r['name']}، وخصوصًا حوالين {place['name']}",
            "price": "التكلفة بتختلف حسب النشاط والموسم، غالبًا من مجانًا لحد تذكرة أو جولة مدفوعة تقريبًا، اتأكد من الأسعار قبل ما تروح",
            "eat": "جرّب الأكل المشهور في المنطقة وانت هناك، هتلاقيه مفصل بالصور والأسعار في دليل المنطقة",
            "tips": r["tips"], "best": r["best"]})
    return out

# Option A: rich region tourism pages kept for priority + Europe;
# other countries merge regions into the country tourism hub page.
TOURISM_REGION_KEEP = {"egypt","usa","canada","australia","new-zealand","uk",
 "scotland","wales","northern-ireland","germany","italy","spain","netherlands",
 "portugal","france","ireland","switzerland","sweden","norway","denmark",
 "finland","iceland","austria","belgium","poland","czechia","hungary",
 "greece","croatia","slovenia","slovakia","romania","bulgaria","serbia",
 "bosnia","montenegro","albania","north-macedonia","estonia","latvia",
 "lithuania","malta","cyprus","luxembourg","ukraine","belarus","russia","turkey"}

def build_tourism():
    ordered = [next(c for c in COUNTRIES if c["slug"] == s) for s in ORDER]
    cards = "".join(
        f'<a class="news-card" href="/{c["slug"]}/tourism/"><p>{c["flag"]} سياحة {c["name"]}</p>'
        f'<p>{len(TOURISM.get(c["slug"],[]))} {TOURISM_UNIT.get(c["slug"], "منطقة")} ومنطقة بأحلى الأماكن والأكل</p><span>اكتشف ←</span></a>'
        for c in ordered)
    body = f"""
<section class="country-hero" style="background:linear-gradient(135deg,#063a3a,#0e7a6d)">
  <div class="container"><div class="country-hero-flag">🧳</div>
  <h1>قسم السياحة</h1><p>اكتشف 20 دولة منطقة منطقة: أحلى الأماكن، الأكل المشهور، وايه اللي يتعمل في كل مكان — وأمريكا بخمسين ولاية كاملة.</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← السياحة</nav>
  <section class="section"><h2>🧳 اختار الدولة</h2><div class="news-grid">{cards}</div></section>
  {_flights_box()}
</div>"""
    ALL_PATHS.append(page("/tourism/", "قسم السياحة — كل دولة بمناطقها",
        "سياحة 20 دولة منطقة منطقة: أحلى الأماكن والأكل المشهور وأحسن وقت للزيارة، وأمريكا بخمسين ولاية كاملة.",
        body, active="/tourism/"))
    for c in ordered:
        slug = c["slug"]; regions = TOURISM.get(slug, []); unit = TOURISM_UNIT.get(slug, "منطقة")
        if slug in TOURISM_REGION_KEEP:
            rcards = "".join(
                f'<a class="news-card" href="/{slug}/tourism/{r["slug"]}/"><p>{c["flag"]} <span class="notranslate" translate="no">{r["name"]}</span></p>'
                f'<p>أهم مدينة: {r["capital"]}</p><p>{r["intro"]}</p><span>اكتشف <span class="notranslate" translate="no">{r["name"]}</span> ←</span></a>'
                for r in regions)
        else:
            rcards = "".join(
                f'<article class="news-card"><p>{c["flag"]} <span class="notranslate" translate="no">{r["name"]}</span></p>'
                f'<p>أهم مدينة: {r["capital"]}</p><p>{r["intro"]}</p>'
                f'<p><strong>📍 أحلى الأماكن:</strong> {"، ".join(r["places"][:5])}</p>'
                f'<p><strong>🍽️ الأكل المشهور:</strong> {"، ".join(r["food"][:5])}</p>'
                f'<p><strong>🗓️ أحسن وقت:</strong> {r["best"]}</p></article>'
                for r in regions)
        total = TOURISM_TOTAL.get(slug, len(regions))
        more = (f'<p class="note">دي أهم {len(regions)} مناطق في {c["name"]} دلوقتي، وبنكمل باقي مناطقها ({total} إجمالاً) تباعاً بنفس التفصيل.</p>'
                if len(regions) < total else f'<p class="note">كل {total} {unit} في {c["name"]} موجودة هنا بالتفصيل.</p>')
        body = f"""
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container"><div class="country-hero-flag">{c["flag"]}</div>
  <h1>🧳 السياحة في {c["name"]}</h1><p>{c["tagline"]}</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{slug}/">{c["name"]}</a> ← سياحة {c["name"]}</nav>
  {_tourism_tabs(c)}
  <section class="section"><h2>🧳 اكتشف {c["name"]} {unit} {unit}</h2>
  <p>كل {unit} ليها صفحتها: أحلى الأماكن اللي تتزار، الأكل المشهور اللي لازم تجربه، ايه اللي يتعمل هناك، وأحسن وقت للزيارة ونصايح عملية.</p>
  {more}<div class="news-grid">{rcards}</div></section>
  {_flights_box(c["name"])}
  <section class="section"><h2>أقسام {c["name"]} التانية</h2><div class="main-cards">
    <a class="main-card main-card-immigration" href="/{slug}/immigration/"><span class="main-card-icon">🌍</span><span class="main-card-title">هجرة {c["name"]}</span><span class="main-card-desc">كل أنواع الفيز بالمتطلبات والخطوات.</span><span class="main-card-more">شوف الفيز ←</span></a>
    <a class="main-card main-card-jobs" href="/{slug}/jobs/"><span class="main-card-icon">💼</span><span class="main-card-title">عمل في {c["name"]}</span><span class="main-card-desc">فرص شغل حقيقية بالمرتب والتقديم.</span><span class="main-card-more">شوف الفرص ←</span></a>
    <a class="main-card main-card-scholarships" href="/{slug}/scholarships/"><span class="main-card-icon">🎓</span><span class="main-card-title">دراسة في {c["name"]}</span><span class="main-card-desc">منح كاملة وجزئية بشروطها.</span><span class="main-card-more">شوف المنح ←</span></a>
  </div></section>
</div>"""
        ALL_PATHS.append(page(f"/{slug}/tourism/", f"السياحة في {c['name']} — كل المناطق",
            f"دليل سياحة {c['name']} {unit} {unit}: أحلى الأماكن والأكل المشهور وأحسن وقت للزيارة ونصايح عملية.",
            body, active=f"/{slug}/"))
        for r in (regions if slug in TOURISM_REGION_KEEP else []):
            det = TOURISM_DETAILS.get((slug, r["slug"]))
            if det:
                places_html = (f'<section class="section"><h2>📍 أحلى الأماكن في {r["name"]} بالصور والشرح والأسعار التقريبية</h2>'
                               f'<div class="photo-grid">' + "".join(_photo_card(f"/{slug}/tourism/{r['slug']}/{i['slug']}/", i) for i in det["places"]) + '</div></section>')
                food_html = (f'<section class="section"><h2>🍽️ الأكل المشهور في {r["name"]} بالصور والأسعار التقريبية</h2>'
                             f'<div class="photo-grid">' + "".join(_photo_card(f"/{slug}/tourism/{r['slug']}/{i['slug']}/", i) for i in det["food"]) + '</div></section>'
                             f'<section class="section"><h2>🎯 ايه اللي يتعمل هناك بالصور والشرح</h2>'
                             f'<div class="photo-grid">' + "".join(_photo_card(f"/{slug}/tourism/{r['slug']}/{i['slug']}/", i) for i in _activities(det, r)) + '</div></section>')
            else:
                places_html = f'<section class="section"><h2>📍 أحلى الأماكن في {r["name"]}</h2>{ul(r["places"])}</section>'
                food_html = (f'<section class="section two-col"><div><h2>🍽️ الأكل المشهور</h2>{ul(r["food"])}</div>'
                             f'<div><h2>🎯 ايه اللي يتعمل هناك</h2>{ul(r["do"])}</div></section>')
            others = "".join(f'<a class="visa-card small" href="/{slug}/tourism/{o["slug"]}/"><span class="visa-icon">🧳</span><span class="visa-name notranslate" translate="no">{o["name"]}</span></a>'
                             for o in [x for x in regions if x["slug"] != r["slug"]][:24])
            body = f"""
<section class="country-hero small-hero" style="{hero_style(c)}">
  <div class="container"><div class="country-hero-flag">{c["flag"]}</div>
  <h1>🧳 السياحة في <span class="notranslate" translate="no">{r["name"]}</span> — {c["name"]}</h1><p>أهم مدينة: {r["capital"]}</p></div>
</section>
<div class="container">
  <nav class="breadcrumb"><a href="/">الرئيسية</a> ← <a href="/{slug}/">{c["name"]}</a> ← <a href="/{slug}/tourism/">سياحة {c["name"]}</a> ← {r["name"]}</nav>
  {_tourism_tabs(c)}
  <section class="section"><h2>عن {r["name"]}</h2><p>{r["intro"]}</p>
  <p><strong>🗓️ أحسن وقت للزيارة:</strong> {r["best"]}</p></section>
  {places_html}
  {food_html}
  <section class="section"><h2>💡 نصايح عملية</h2>{ul(r["tips"])}</section>
  {_flights_box(c["name"])}
  <section class="section"><h2>مناطق تانية في {c["name"]}</h2><div class="visa-grid">{others}</div></section>
  <section class="section"><h2>عايز تعيش أو تشتغل أو تدرس في {c["name"]}؟</h2>
  <p><a href="/{slug}/immigration/">🌍 هجرة {c["name"]} بكل الفيز</a> · <a href="/{slug}/jobs/">💼 فرص عمل في {c["name"]}</a> · <a href="/{slug}/scholarships/">🎓 منح دراسة في {c["name"]}</a></p></section>
</div>"""
            ALL_PATHS.append(page(f"/{slug}/tourism/{r['slug']}/", f"السياحة في {r['name']} — {c['name']}",
                f"السياحة في {r['name']} في {c['name']}: أحلى الأماكن والأكل المشهور وايه اللي يتعمل وأحسن وقت للزيارة ونصايح عملية.",
                body, active=f"/{slug}/"))
            # Option A: single-item tourism detail pages merged into the
            # rich region page above (photos, explanation, food, approx
            # prices); redirect stubs point old URLs to the region page.

# ----------------------------------------- smart assistant search index --
# Mohamed's floating assistant searches ONLY this site's verified pages.
# build_assistant_index() runs on every build, so new visa pages, daily
# UPDATES and STATUS lines flow into the assistant automatically.
def _assistant_clean(value):
    if isinstance(value, (list, tuple)):
        value = " ".join(str(v) for v in value)
    text = html.unescape(str(value or ""))
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def _assistant_short(value, limit=230):
    text = _assistant_clean(value)
    if len(text) <= limit:
        return text
    return text[:limit - 1].rsplit(" ", 1)[0].rstrip(" ،؛:") + "…"

def _assistant_first_sentence(value, limit=230):
    text = _assistant_clean(value)
    parts = re.split(r"(?<=[.!؟])\s+", text, maxsplit=1)
    return _assistant_short(parts[0] if parts else text, limit)

def build_assistant_index():
    entries = []

    def add(title, url, country_slug, country_name, flag, category,
            summary, keywords, kind, extra=None):
        entry = {
            "t": _assistant_clean(title),
            "u": url,
            "c": country_slug or "",
            "cn": country_name or "",
            "flag": (flag if flag and not flag.startswith("<") else "🏳️"),
            "cat": _assistant_clean(category),
            "s": _assistant_short(summary, 240),
            "k": _assistant_short(keywords, 1500),
            "st": _assistant_short(" ".join(STATUS.get(url, [])), 560),
            "kind": kind,
        }
        if extra:
            entry.update(extra)
        entries.append(entry)

    add("ماظا حول العالم — دليلك للسفر والهجرة", "/", "", "كل الدول", "🌍",
        "الصفحة الرئيسية",
        "20 دولة مفصّصة فيزا فيزا: عمل وسياحة ودراسة وهجرة ولم شمل واستثمار، بالمتطلبات والورق والخطوات واحدة واحدة.",
        "الرئيسية الدول الهجرة السفر الفيز أرخص أسهل طريقة مقارنة", "home")

    category_labels = {
        "work-visa": "💼 شغل",
        "tourist-visa": "🧳 سياحة وزيارة",
        "study-visa": "🎓 دراسة",
        "investment-visa": "📈 استثمار",
    }
    by_slug = {c["slug"]: c for c in COUNTRIES}
    for slug in ORDER:
        c = by_slug[slug]
        add(f'الهجرة والسفر إلى {c["name"]}', f'/{slug}/', slug, c["name"],
            c["flag"], "نظرة عامة على الدولة",
            f'{c["tagline"]}. {_assistant_first_sentence(c["overview"], 180)}',
            " ".join([slug, c["name"], c["tagline"], c["overview"],
                      " ".join(c["places"]), c["cost"], c["source_name"],
                      "هجرة سفر إقامة معيشة مرتبات كل أنواع الفيز"]),
            "hub")

        for visa_slug, visa_name, _icon in VISA_TYPES:
            v = c["visas"][visa_slug]
            url = f'/{"uk" if slug in ("scotland","wales","northern-ireland") else slug}/{visa_slug}/'
            add(f'{visa_name} {c["name"]}', url, slug, c["name"], c["flag"],
                category_labels[visa_slug],
                _assistant_first_sentence(v["intro"]),
                " ".join([visa_slug, visa_name, v["intro"], v["who"],
                          " ".join(v.get("specs") or []),
                          " ".join(v["req"]),
                          " ".join(v.get("docs") or []),
                          " ".join(v["steps"]), v["fees"], v["time"],
                          v["source_name"]]),
                "category")

        for group, pages in VISA_GROUPS.get(slug, []):
            for p in pages:
                url = f'/{"uk" if slug in ("scotland","wales","northern-ireland") else slug}/{p["slug"]}/'
                add(p["title"], url, slug, c["name"], c["flag"], group,
                    p["desc"],
                    " ".join([p["slug"], p["name"], p["title"], p["desc"],
                              p["intro"], p["who"],
                              " ".join(p["specs"]), " ".join(p["req"]),
                              " ".join(p["docs"]), " ".join(p["steps"]),
                              p["fees"], p["time"], p["source_name"]]),
                    "visa")

    add("قسم الهجرة — كل أنواع الفيز في 20 دولة", "/immigration/", "", "كل الدول", "🌍", "🌍 الهجرة",
        "كل أنواع الفيز في أمريكا وكندا وأستراليا ونيوزيلندا وإنجلترا وألمانيا وإيطاليا وإسبانيا وهولندا والبرتغال وسلوفينيا وسلوفاكيا: عمل وسياحة ودراسة وهجرة ولم شمل واستثمار.",
        "هجرة فيز كل أنواع الفيز الدول قسم الهجرة", "immigration")
    add("فرص شغل حقيقية في 20 دولة", "/jobs/", "", "كل الدول", "💼", "💼 فرص شغل",
        "فرص شغل حقيقية متأكد منها من المصدر الرسمي في أمريكا وكندا وأستراليا ونيوزيلندا وإنجلترا وألمانيا وإيطاليا وإسبانيا وهولندا والبرتغال وسلوفينيا وسلوفاكيا، كل المجالات طب وتمريض وهندسة وزراعة وصناعة وتقنية، بالمرتب وطريقة التقديم.",
        "فرص شغل وظائف عمل مرتب تقديم أجانب تصريح عمل كفالة", "jobs")
    add("منح دراسية كاملة وجزئية", "/scholarships/", "", "كل الدول", "🎓", "🎓 منح دراسية",
        "منح دراسية كاملة أو 80% أو 50% على الأقل في الـ20 دولة، كل المجالات، بشروط الأهلية وطريقة التقديم وآخر معاد من المصدر الرسمي.",
        "منح دراسية منحة كاملة ممولة دراسة ماجستير دكتوراه تقديم", "scholarships")
    for o in OPPORTUNITIES:
        add(o["title"], f'/{o["section"]}/{o["slug"]}/', o["country_slug"], o["country"], o["flag"],
            "💼 فرص شغل" if o["section"]=="jobs" else "🎓 منح دراسية",
            o["summary"], " ".join([o["title"],o["country"],o["field"],o["pay"],o["deadline"]," ".join(o["eligibility"])," ".join(o["steps"]),o["source_name"]]),
            o["section"],
            extra={"pay": _assistant_short(o.get("pay",""), 160),
                   "dl": _assistant_short(o.get("deadline",""), 120),
                   "field": _assistant_clean(o.get("field","")),
                   "steps": _assistant_short(" • ".join((o.get("steps") or [])[:3]), 340),
                   "src": _assistant_clean(o.get("source_name",""))})
    for slug in ORDER:
        c = by_slug[slug]
        add(f'هجرة {c["name"]} — كل أنواع الفيز', f'/{slug}/immigration/', slug, c["name"], c["flag"], "🌍 الهجرة",
            f'كل أنواع فيز {c["name"]} مشروحة بالتفصيل بالمتطلبات والورق والخطوات.',
            f'هجرة فيز {c["name"]} كل أنواع الفيز', "immigration")
        add(f'فرص العمل في {c["name"]}', f'/{slug}/jobs/', slug, c["name"], c["flag"], "💼 فرص شغل",
            f'فرص شغل حقيقية في {c["name"]} بالمرتب وطريقة التقديم القانونية من المصدر الرسمي.',
            f'فرص عمل شغل وظائف {c["name"]} مرتب تقديم', "jobs")
        add(f'المنح الدراسية في {c["name"]}', f'/{slug}/scholarships/', slug, c["name"], c["flag"], "🎓 منح دراسية",
            f'منح دراسية كاملة وجزئية في {c["name"]} بشروط الأهلية وآخر معاد وطريقة التقديم.',
            f'منح دراسية منحة ممولة {c["name"]} دراسة تقديم', "scholarships")
        add(f'السياحة في {c["name"]} — كل المناطق', f'/{slug}/tourism/', slug, c["name"], c["flag"], "🧳 سياحة",
            f'دليل سياحة {c["name"]} منطقة منطقة: أحلى الأماكن والأكل المشهور وأحسن وقت للزيارة.',
            f'سياحة سفر رحلة أماكن أكل {c["name"]} مناطق ولايات', "tourism")
        for r in TOURISM.get(slug, []):
            add(f'السياحة في {r["name"]} — {c["name"]}', f'/{slug}/tourism/{r["slug"]}/', slug, c["name"], c["flag"], "🧳 سياحة",
                r["intro"], " ".join([r["name"], r["capital"], r["intro"], " ".join(r["places"]), " ".join(r["food"]), " ".join(r["do"]), r["best"], "سياحة سفر أماكن أكل رحلة"]), "tourism")
            # Option A: single-item tourism entries merged into region/hub pages
    add("قسم السياحة — كل دولة بمناطقها", "/tourism/", "", "كل الدول", "🧳", "🧳 سياحة",
        "سياحة 20 دولة منطقة منطقة: أمريكا بخمسين ولاية، وكندا وأستراليا وأوروبا بأحلى الأماكن والأكل المشهور وأحسن وقت للزيارة.",
        "سياحة سفر رحلات أماكن أكل تذاكر طيران كل الدول مناطق", "tourism")
    add("حجز تذاكر طيران — قارن الأسعار من بلدك لأي بلد", "/flights/", "", "كل الدول", "✈️", "✈️ تذاكر الطيران",
        "دور على تذاكر طيران وقارن الأسعار من القاهرة والرياض ودبي ومدن عربية كتير لأمريكا وكندا وأوروبا وأستراليا، والحجز والدفع عند شركة الطيران أو موقع الحجز.",
        "تذاكر طيران حجز طيران أسعار رحلات سفر مطار شركة طيران ترانزيت شنط", "flights")
    add("اتصل بنا", "/contact/", "", "ماظا حول العالم", "🌍", "تواصل",
        "تواصل مع ماظا حول العالم عن طريق رسائل صفحة الفيسبوك وقناة اليوتيوب.",
        "اتصل بنا تواصل فيسبوك يوتيوب سؤال رسالة", "static")
    add("من نحن", "/about/", "", "ماظا حول العالم", "🌍", "الموقع",
        "رسالة ماظا حول العالم: معلومات الهجرة والعمل والدراسة من المصادر الرسمية وحماية الناس من النصب، ومش محامين ولا مستشارين.",
        "من نحن عن الموقع رسالة هدف نصب مصادر رسمية", "static")
    add("إخلاء المسؤولية", "/disclaimer/", "", "ماظا حول العالم", "🌍", "الموقع",
        "المعلومات للإرشاد العام من المصادر الرسمية، من غير ضمانات قبول، وراجع الجهة الرسمية قبل أي خطوة.",
        "إخلاء مسؤولية شروط ضمان نصب استشارة قانونية", "static")
    add("سياسة الخصوصية", "/privacy/", "", "ماظا حول العالم", "🌍", "الموقع",
        "سياسة الخصوصية لموقع ماظا حول العالم.",
        "خصوصية بيانات كوكيز إعلانات", "static")
    add("الشروط والأحكام", "/terms/", "", "ماظا حول العالم", "🌍", "الموقع",
        "الشروط والأحكام لموقع ماظا حول العالم: موقع معلوماتي من المصادر الرسمية، مش محامين ولا مستشارين، ومن غير ضمانات قبول.",
        "شروط أحكام استخدام الموقع ضمان نصب", "static")

    for date, slug, title, text, link in UPDATES:
        c = by_slug.get(slug, {})
        entries.append({
            "t": _assistant_clean(title),
            "u": link,
            "c": slug,
            "cn": c.get("name", ""),
            "flag": c.get("flag", "🌍"),
            "cat": "🆕 آخر التحديثات",
            "s": _assistant_short(text, 240),
            "k": _assistant_short(" ".join([date, title, text, "جديد آخر تحديث خبر عاجل"]), 900),
            "st": _assistant_short(text, 560),
            "kind": "update",
        })

    # Split index into <=1.2MB parts: GitHub snapshot push rejects >~2MiB bodies,
    # and the index grows with every country (50-country target).
    jsdir = os.path.join(ROOT, "assets", "js")
    os.makedirs(jsdir, exist_ok=True)
    for _e in entries:
        for _k in ("t", "s", "k", "st"):
            if _e.get(_k):
                _e[_k] = _e[_k].replace("20 دولة", f"{len(ORDER)} دولة")
    parts, cur, cur_size = [], [], 0
    for e in entries:
        blob = json.dumps(e, ensure_ascii=False, separators=(",", ":"))
        size = len(blob.encode("utf-8")) + 1
        if cur and cur_size + size > 1200000:
            parts.append(cur); cur, cur_size = [], 0
        cur.append(blob); cur_size += size
    if cur:
        parts.append(cur)
    for i, part in enumerate(parts, 1):
        with open(os.path.join(jsdir, f"assistant-data-{i}.js"), "w", encoding="utf-8") as f:
            f.write("// Generated by build.py — do not edit by hand.\n")
            f.write("window.MAZA_ASSISTANT_INDEX=(window.MAZA_ASSISTANT_INDEX||[]).concat([")
            f.write(",".join(part))
            f.write("]);\n")
    # remove stale higher-numbered parts from earlier larger builds
    n = len(parts) + 1
    while os.path.exists(os.path.join(jsdir, f"assistant-data-{n}.js")):
        os.remove(os.path.join(jsdir, f"assistant-data-{n}.js")); n += 1
    with open(os.path.join(jsdir, "assistant-data-manifest.js"), "w", encoding="utf-8") as f:
        f.write("// Generated by build.py — do not edit by hand.\n")
        f.write(f"window.MAZA_ASSISTANT_PARTS={len(parts)};\n")
    with open(os.path.join(jsdir, "assistant-data.js"), "w", encoding="utf-8") as f:
        f.write("// Generated by build.py — index is split into assistant-data-N.js parts; see assistant-data-manifest.js\n")
    return len(entries)

_page = page

# ---- per-page "آخر تحديث" registry (Mohamed 2026-12-26) -------------------
# Every page carries the UK-page stamp wording:
#   🕐 آخر تحديث للصفحة: <date> — بنراجع القوانين والرسوم من المصدر الرسمي باستمرار.
# The date is REAL per page: page_dates.json stores a hash of each page's own
# generated body plus two dates per page:
#   "d" = last CONTENT-CHANGE date (moves to the build day ONLY when the
#         page's content actually changed — hash differs).
#   "v" = last VERIFIED date, set ONLY by verify_site_stamps.py after it has
#         fetched the live page and confirmed HTTP 200 + stamp rendered + no
#         char-by-char <li> bug. A page that FAILS verification never gets "v".
# The displayed stamp = max(d, v): it means "we checked/changed this page on
# this date and its info is current" (Mohamed clarification 2026-12-26).
# First-run seeding of "d" uses the latest UPDATES entry linked to the page,
# else the existing built file's mtime (its last real generation). The daily
# all-80 audit flow runs verify_site_stamps.py (live pass) -> rebuild -> push,
# so stamps stay truthful: changed pages bump via the hash, verified pages
# bump via "v", failed pages keep their old stamp and get reported.
import hashlib as _hl
import json as _json
_PAGE_DATES_FILE = os.path.join(ROOT, "page_dates.json")
try:
    with open(_PAGE_DATES_FILE, encoding="utf-8") as _pf:
        PAGE_DATES = _json.load(_pf)
except Exception:
    PAGE_DATES = {}

def _ar_fmt(iso):
    _y, _m, _d = iso.split("-")
    return f"{int(_d)} {_AR_MONTHS[int(_m) - 1]} {_y}"

def _seed_date(path):
    best = None
    for _u in UPDATES:
        if _u[4] == path:
            try:
                _p = _u[0].split()
                _iso = f"{_p[2]}-{_AR_MONTHS.index(_p[1]) + 1:02d}-{int(_p[0]):02d}"
                if best is None or _iso > best:
                    best = _iso
            except Exception:
                pass
    if best:
        return best
    _out = (os.path.join(ROOT, path.strip("/"), "index.html") if path != "/"
            else os.path.join(ROOT, "index.html"))
    try:
        return _dt.date.fromtimestamp(os.path.getmtime(_out)).isoformat()
    except Exception:
        return _today.isoformat()

def _page_updated_iso(path, body):
    _h = _hl.sha1(body.encode("utf-8")).hexdigest()
    _rec = PAGE_DATES.get(path) or {}
    _v = _rec.get("v")  # last verified date, owned by verify_site_stamps.py
    if _rec.get("h") == _h:
        _d = _rec["d"]
    elif not _rec:
        _d = _seed_date(path)
    else:
        _d = _today.isoformat()
    _new = {"h": _h, "d": _d}
    if _v:
        _new["v"] = _v
    PAGE_DATES[path] = _new
    # Stamp semantics: latest of (content changed, verified live) — see header.
    return max(_d, _v) if _v else _d

def _save_page_dates():
    with open(_PAGE_DATES_FILE, "w", encoding="utf-8") as _pf:
        _json.dump(PAGE_DATES, _pf, ensure_ascii=False, sort_keys=True, indent=0)

def page(path, title, desc, body, active=""):
    _upd_iso = _page_updated_iso(path, body)
    _stamp = (f'<p class="page-updated">🕐 آخر تحديث للصفحة: {_ar_fmt(_upd_iso)}'
              f' — بنراجع القوانين والرسوم من المصدر الرسمي باستمرار.</p>')
    if path == "/":
        body = body.replace('<section class="section follow-box">',
                            updates_block(None, 6) + '<section class="section follow-box">')
    elif path.count("/") == 2 and path.strip("/") in ORDER:  # country hub /usa/
        slug = path.strip("/")
        body = body.replace('<p class="source-line">',
                            updates_block(slug, 4, "🆕 آخر تحديثات " +
                                          next(c["name"] for c in COUNTRIES if c["slug"] == slug))
                            + '<p class="source-line">')
    elif path.count("/") == 3 and path.strip("/").split("/")[0] in ORDER:  # visa page
        slug = path.strip("/").split("/")[0]
        body = body.replace('</nav>\n  <section class="section"><h2>إيه هي',
                            f'</nav>\n  {_stamp}\n  {status_block(path)}\n  <section class="section"><h2>إيه هي')
        body = body.replace('<p class="source-line">',
                            updates_block(slug, 4, "🆕 آخر تحديثات " +
                                          next(c["name"] for c in COUNTRIES if c["slug"] == slug))
                            + '<p class="source-line">')
    if 'class="page-updated"' not in body:  # every other page type: stamp before the footer
        body = body + '\n  ' + _stamp
    return _page(path, title, desc, body, active)

if __name__ == "__main__":
    load_content_parts()
    COUNTRIES[:] = [c for c in COUNTRIES if c["slug"] in ORDER]
    _nav = [{"slug": s, "name": next(c["name"] for c in COUNTRIES if c["slug"] == s),
             "flag": next(c["flag"] for c in COUNTRIES if c["slug"] == s)} for s in ORDER]
    with open(os.path.join(ROOT, "assets", "js", "countries-nav.js"), "w", encoding="utf-8") as _f:
        _f.write("// Generated by build.py — do not edit by hand.\nwindow.MAZA_COUNTRIES=")
        json.dump(_nav, _f, ensure_ascii=False, separators=(",", ":"))
        _f.write(";\n")
    assistant_entries = build_assistant_index()
    build_home()
    build_immigration_hub()
    for s in ORDER:
        build_country(next(c for c in COUNTRIES if c["slug"] == s))
    build_static_pages()
    build_opportunities()
    build_country_opportunity_pages()
    build_tourism()
    build_flights()
    build_sitemap_robots()
    _save_page_dates()
    with open(os.path.join(ROOT, "assets", "js", "apply-deep-links.js"), "w", encoding="utf-8") as _f:
        _f.write("// Generated by build.py — deep apply links per page path.\nwindow.MAZA_DEEP_LINKS=")
        json.dump(APPLY_DEEP_JS, _f, ensure_ascii=False, separators=(",", ":"))
        _f.write(";\n")
    print(f"Built {len(ALL_PATHS)} pages + {assistant_entries} assistant index entries + {len(APPLY_DEEP_JS)} deep apply links")
