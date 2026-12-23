(function(){var p=location.pathname;var parts=p.split('/').filter(Boolean);
if((parts.length===4&&parts[1]==='tourism')||/-(job|scholarship)-\d+\/?$/.test(p)){
var m=document.createElement('meta');m.name='robots';m.content='noindex,follow';document.head.appendChild(m);}})();
// Continent chips + dropdowns + footer links (Mohamed 2026-12-09):
// 50 country chips meant scrolling forever to reach the last country,
// so the bar is now continents -> countries in the continent -> the
// country's sections (نظرة عامة/هجرة/عمل/دراسة/سياحة/طيران), same
// approved chip/menu style. Built from countries-nav.js so the header
// doesn't add ~52KB to every page.
(function () {
  // Fallback list (Mohamed 2026-12-10): pages published before the
  // continent nav don't load countries-nav.js and still carry the old
  // 16-country chips baked into their HTML. Embedding the list here
  // lets this file replace that old strip on EVERY page, old or new.
  var countries = window.MAZA_COUNTRIES || [{"slug": "usa", "name": "أمريكا", "flag": "🇺🇸"}, {"slug": "canada", "name": "كندا", "flag": "🇨🇦"}, {"slug": "australia", "name": "أستراليا", "flag": "🇦🇺"}, {"slug": "new-zealand", "name": "نيوزيلندا", "flag": "🇳🇿"}, {"slug": "uk", "name": "إنجلترا", "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿"}, {"slug": "germany", "name": "ألمانيا", "flag": "🇩🇪"}, {"slug": "italy", "name": "إيطاليا", "flag": "🇮🇹"}, {"slug": "spain", "name": "إسبانيا", "flag": "🇪🇸"}, {"slug": "netherlands", "name": "هولندا", "flag": "🇳🇱"}, {"slug": "portugal", "name": "البرتغال", "flag": "🇵🇹"}, {"slug": "slovenia", "name": "سلوفينيا", "flag": "🇸🇮"}, {"slug": "slovakia", "name": "سلوفاكيا", "flag": "🇸🇰"}, {"slug": "france", "name": "فرنسا", "flag": "🇫🇷"}, {"slug": "switzerland", "name": "سويسرا", "flag": "🇨🇭"}, {"slug": "ireland", "name": "أيرلندا", "flag": "🇮🇪"}, {"slug": "sweden", "name": "السويد", "flag": "🇸🇪"}, {"slug": "argentina", "name": "الأرجنتين", "flag": "🇦🇷"}, {"slug": "austria", "name": "النمسا", "flag": "🇦🇹"}, {"slug": "belgium", "name": "بلجيكا", "flag": "🇧🇪"}, {"slug": "brazil", "name": "البرازيل", "flag": "🇧🇷"}, {"slug": "bulgaria", "name": "بلغاريا", "flag": "🇧🇬"}, {"slug": "chile", "name": "تشيلي", "flag": "🇨🇱"}, {"slug": "colombia", "name": "كولومبيا", "flag": "🇨🇴"}, {"slug": "croatia", "name": "كرواتيا", "flag": "🇭🇷"}, {"slug": "cyprus", "name": "قبرص", "flag": "🇨🇾"}, {"slug": "czechia", "name": "تشيكيا", "flag": "🇨🇿"}, {"slug": "denmark", "name": "الدنمارك", "flag": "🇩🇰"}, {"slug": "egypt", "name": "مصر", "flag": "🇪🇬"}, {"slug": "estonia", "name": "إستونيا", "flag": "🇪🇪"}, {"slug": "finland", "name": "فنلندا", "flag": "🇫🇮"}, {"slug": "greece", "name": "اليونان", "flag": "🇬🇷"}, {"slug": "hungary", "name": "المجر", "flag": "🇭🇺"}, {"slug": "iceland", "name": "أيسلندا", "flag": "🇮🇸"}, {"slug": "japan", "name": "اليابان", "flag": "🇯🇵"}, {"slug": "kuwait", "name": "الكويت", "flag": "🇰🇼"}, {"slug": "latvia", "name": "لاتفيا", "flag": "🇱🇻"}, {"slug": "lithuania", "name": "ليتوانيا", "flag": "🇱🇹"}, {"slug": "luxembourg", "name": "لوكسمبورج", "flag": "🇱🇺"}, {"slug": "malaysia", "name": "ماليزيا", "flag": "🇲🇾"}, {"slug": "malta", "name": "مالطا", "flag": "🇲🇹"}, {"slug": "mexico", "name": "المكسيك", "flag": "🇲🇽"}, {"slug": "morocco", "name": "المغرب", "flag": "🇲🇦"}, {"slug": "norway", "name": "النرويج", "flag": "🇳🇴"}, {"slug": "oman", "name": "عُمان", "flag": "🇴🇲"}, {"slug": "poland", "name": "بولندا", "flag": "🇵🇱"}, {"slug": "qatar", "name": "قطر", "flag": "🇶🇦"}, {"slug": "romania", "name": "رومانيا", "flag": "🇷🇴"}, {"slug": "saudi-arabia", "name": "السعودية", "flag": "🇸🇦"}, {"slug": "scotland", "name": "اسكتلندا", "flag": "🏴󠁧󠁢󠁳󠁣󠁴󠁿"}, {"slug": "singapore", "name": "سنغافورة", "flag": "🇸🇬"}, {"slug": "south-africa", "name": "جنوب أفريقيا", "flag": "🇿🇦"}, {"slug": "south-korea", "name": "كوريا الجنوبية", "flag": "🇰🇷"}, {"slug": "thailand", "name": "تايلاند", "flag": "🇹🇭"}, {"slug": "turkey", "name": "تركيا", "flag": "🇹🇷"}, {"slug": "uae", "name": "الإمارات", "flag": "🇦🇪"}, {"slug": "china", "name": "الصين", "flag": "🇨🇳"}, {"slug": "india", "name": "الهند", "flag": "🇮🇳"}, {"slug": "indonesia", "name": "إندونيسيا", "flag": "🇮🇩"}, {"slug": "vietnam", "name": "فيتنام", "flag": "🇻🇳"}, {"slug": "philippines", "name": "الفلبين", "flag": "🇵🇭"}, {"slug": "bahrain", "name": "البحرين", "flag": "🇧🇭"}, {"slug": "peru", "name": "بيرو", "flag": "🇵🇪"}, {"slug": "ecuador", "name": "الإكوادور", "flag": "🇪🇨"}, {"slug": "uruguay", "name": "أوروجواي", "flag": "🇺🇾"}, {"slug": "bolivia", "name": "بوليفيا", "flag": "🇧🇴"}, {"slug": "paraguay", "name": "باراجواي", "flag": "🇵🇾"}, {"slug": "serbia", "name": "صربيا", "flag": "🇷🇸"}, {"slug": "bosnia", "name": "البوسنة والهرسك", "flag": "🇧🇦"}, {"slug": "albania", "name": "ألبانيا", "flag": "🇦🇱"}, {"slug": "north-macedonia", "name": "مقدونيا الشمالية", "flag": "🇲🇰"}, {"slug": "montenegro", "name": "الجبل الأسود", "flag": "🇲🇪"}, {"slug": "georgia", "name": "جورجيا", "flag": "🇬🇪"}, {"slug": "armenia", "name": "أرمينيا", "flag": "🇦🇲"}, {"slug": "azerbaijan", "name": "أذربيجان", "flag": "🇦🇿"}, {"slug": "ukraine", "name": "أوكرانيا", "flag": "🇺🇦"}, {"slug": "russia", "name": "روسيا", "flag": "🇷🇺"}, {"slug": "belarus", "name": "بيلاروسيا", "flag": "🇧🇾"}, {"slug": "wales", "name": "ويلز", "flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿"}, {"slug": "northern-ireland", "name": "أيرلندا الشمالية", "flag": "<img class='flag-img' src='https://commons.wikimedia.org/wiki/Special:FilePath/Flag_of_Northern_Ireland.svg?width=80' alt='علم أيرلندا الشمالية'>"}, {"slug": "kenya", "name": "كينيا", "flag": "🇰🇪"}];
  if (!countries.length) return;
  var bySlug = {};
  countries.forEach(function (c) { bySlug[c.slug] = c; });
  // [continent name, icon, [[group heading or '', [slugs...]], ...]]
  var CONTINENTS = [
    ['أمريكا الشمالية', '🌎', [['', ['usa', 'canada', 'mexico']]]],
    ['أمريكا الجنوبية', '🌎', [['', ['brazil', 'argentina', 'chile', 'colombia', 'peru', 'ecuador', 'uruguay', 'bolivia', 'paraguay']]]],
    ['أوروبا', '🌍', [
      ['غرب أوروبا', ['uk', 'scotland', 'wales', 'northern-ireland', 'ireland', 'france', 'germany', 'netherlands', 'belgium', 'luxembourg', 'switzerland', 'austria']],
      ['جنوب أوروبا', ['spain', 'portugal', 'italy', 'greece', 'malta', 'cyprus', 'croatia', 'slovenia', 'serbia', 'bosnia', 'albania', 'north-macedonia', 'montenegro']],
      ['شمال أوروبا', ['sweden', 'norway', 'denmark', 'finland', 'iceland', 'estonia', 'latvia', 'lithuania']],
      ['شرق أوروبا', ['poland', 'czechia', 'slovakia', 'hungary', 'bulgaria', 'romania', 'ukraine', 'russia', 'belarus', 'georgia', 'armenia', 'azerbaijan']]
    ]],
    ['الخليج العربي', '🌍', [['', ['uae', 'saudi-arabia', 'qatar', 'kuwait', 'oman', 'bahrain']]]],
    ['آسيا', '🌏', [['', ['turkey', 'japan', 'south-korea', 'singapore', 'malaysia', 'thailand', 'china', 'india', 'indonesia', 'vietnam', 'philippines']]]],
    ['أفريقيا', '🌍', [['', ['egypt', 'morocco', 'south-africa', 'kenya']]]],
    ['أوقيانوسيا', '🌏', [['', ['australia', 'new-zealand']]]]
  ];
  function countryBlock(c) {
    var s = c.slug, n = c.name;
    return '<div class="cat-country" data-country="' + s + '">' +
      '<button type="button" class="cat-item cat-country-btn" aria-haspopup="true" aria-expanded="false">' +
      '<span class="cat-item-icon">' + c.flag + '</span>' + n +
      '<span class="cat-arrow cat-country-arrow" aria-hidden="true">▾</span></button>' +
      '<div class="cat-sub">' +
      '<a class="cat-item cat-overview" href="/' + s + '/"><span class="cat-item-icon">' + c.flag + '</span>نظرة عامة على ' + n + '</a>' +
      '<a class="cat-item" href="/' + s + '/immigration/"><span class="cat-item-icon">🌍</span>هجرة ' + n + '</a>' +
      '<a class="cat-item" href="/' + s + '/jobs/"><span class="cat-item-icon">💼</span>عمل في ' + n + '</a>' +
      '<a class="cat-item" href="/' + s + '/scholarships/"><span class="cat-item-icon">🎓</span>دراسة في ' + n + '</a>' +
      '<a class="cat-item" href="/' + s + '/tourism/"><span class="cat-item-icon">🧳</span>سياحة في ' + n + '</a>' +
      '<a class="cat-item cat-flights" href="/flights/"><span class="cat-item-icon">✈️</span>احجز تذكرة طيران</a>' +
      '</div></div>';
  }
  var bar = document.querySelector('.cat-bar-inner');
  // Always (re)build unless the continent chips are already there:
  // old pages have the previous country chips baked in as children.
  if (bar && !bar.querySelector('.cat[data-continent]')) {
    var active = bar.getAttribute('data-active') || location.pathname;
    bar.innerHTML = CONTINENTS.map(function (cont) {
      var name = cont[0], icon = cont[1], groups = cont[2];
      var slugs = [];
      groups.forEach(function (g) { slugs = slugs.concat(g[1]); });
      var isActive = slugs.some(function (s) { return active.indexOf('/' + s + '/') === 0; });
      var menu = '<div class="cat-menu' + (slugs.length > 8 ? ' cat-menu-wide' : '') +
        '" role="menu" aria-label="دول ' + name + '">' +
        groups.map(function (g) {
          return (g[0] ? '<div class="cat-group">' + g[0] + '</div>' : '') +
            g[1].filter(function (s) { return bySlug[s]; })
              .map(function (s) { return countryBlock(bySlug[s]); }).join('');
        }).join('') + '</div>';
      return '<div class="cat" data-continent="' + name + '">' +
        '<button type="button" class="cat-chip' + (isActive ? ' active' : '') +
        '" aria-haspopup="true" aria-expanded="false">' +
        '<span class="cat-flag">' + icon + '</span> ' + name +
        '<span class="cat-arrow" aria-hidden="true">▾</span></button>' + menu + '</div>';
    }).join('');
    // Bring the active continent chip into view (e.g. أوروبا on Sweden).
    var activeChip = bar.querySelector('.cat-chip.active');
    if (activeChip) {
      var wrap = activeChip.parentElement;
      bar.scrollLeft = wrap.offsetLeft - (bar.clientWidth - wrap.clientWidth) / 2;
    }
    // Country row inside a continent menu expands its sections inline.
    bar.querySelectorAll('.cat-country-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var wrap = btn.parentElement;
        var menu = wrap.parentElement;
        var wasOpen = wrap.classList.contains('open-country');
        menu.querySelectorAll('.cat-country.open-country').forEach(function (w) {
          w.classList.remove('open-country');
          w.querySelector('.cat-country-btn').setAttribute('aria-expanded', 'false');
        });
        if (!wasOpen) {
          wrap.classList.add('open-country');
          btn.setAttribute('aria-expanded', 'true');
        }
      });
    });
  }
  document.querySelectorAll('.cat-scroll-btn').forEach(function (b) {
    var end = b.classList.contains('cat-scroll-end');
    b.setAttribute('aria-label', end ? 'عرض قارات أكتر' : 'الرجوع لأول القارات');
    b.title = end ? 'قارات أكتر' : 'أول القارات';
  });
  var foot = document.querySelector('.footer-countries');
  if (foot && !foot.querySelector('.footer-continent')) {
    foot.innerHTML = CONTINENTS.map(function (cont) {
      var links = [];
      cont[2].forEach(function (g) {
        g[1].forEach(function (s) {
          if (bySlug[s]) links.push('<a href="/' + s + '/">' + bySlug[s].flag + ' ' + bySlug[s].name + '</a>');
        });
      });
      return '<span class="footer-continent">' + cont[1] + ' ' + cont[0] + '</span>' + links.join('');
    }).join('');
  }
})();

// ماظا حول العالم — dark / light mode.
// The tiny inline script in <head> sets data-theme before first paint
// (saved choice first, otherwise the visitor's system preference).
// This wires the header toggle, remembers the choice, and keeps
// following system changes until the visitor makes an explicit choice.
(function () {
  var root = document.documentElement;
  var button = document.querySelector('.theme-toggle');
  var meta = document.querySelector('meta[name="theme-color"]');
  var system = window.matchMedia('(prefers-color-scheme: dark)');
  var KEY = 'maza-theme';

  function saved() {
    try {
      var value = localStorage.getItem(KEY);
      return value === 'dark' || value === 'light' ? value : null;
    } catch (e) { return null; }
  }
  function sync() {
    var dark = root.dataset.theme === 'dark';
    if (button) {
      button.setAttribute('aria-pressed', dark ? 'true' : 'false');
      button.setAttribute('aria-label', dark ? 'تفعيل الوضع النهاري' : 'تفعيل الوضع الليلي');
      button.title = dark ? 'الوضع النهاري' : 'الوضع الليلي';
    }
    if (meta) meta.setAttribute('content', dark ? '#050f1f' : '#0b1f3a');
  }
  function apply(theme, remember) {
    root.dataset.theme = theme;
    if (remember) {
      try { localStorage.setItem(KEY, theme); } catch (e) {}
    }
    sync();
  }

  if (!root.dataset.theme) apply(system.matches ? 'dark' : 'light', false);
  else sync();

  if (button) {
    button.addEventListener('click', function () {
      apply(root.dataset.theme === 'dark' ? 'light' : 'dark', true);
    });
  }
  function onSystemChange(event) {
    if (!saved()) apply(event.matches ? 'dark' : 'light', false);
  }
  if (system.addEventListener) system.addEventListener('change', onSystemChange);
  else if (system.addListener) system.addListener(onSystemChange);

  window.addEventListener('storage', function (event) {
    if (event.key === KEY && (event.newValue === 'dark' || event.newValue === 'light')) {
      apply(event.newValue, false);
    }
  });

  // Enable colour transitions only after the initial theme has painted,
  // so switching is smooth without animating the first page load.
  window.requestAnimationFrame(function () {
    window.requestAnimationFrame(function () { root.classList.add('theme-ready'); });
  });
})();

// ماظا حول العالم — country bar scroll arrows (Mohamed's feedback: on
// desktop the chips strip looked fixed, with no visible way to reach
// the cut-off countries). Arrow buttons at both ends + edge fades;
// clicking scrolls ~half the strip width. RTL: the strip starts at
// أمريكا on the right and overflows left, so the end arrow (◀)
// scrolls toward the last countries and the start arrow (▶) back.
(function () {
  var wrap = document.querySelector('.cat-bar-wrap');
  var bar = document.querySelector('.cat-bar-inner');
  if (!wrap || !bar) return;
  var startBtn = wrap.querySelector('.cat-scroll-start');
  var endBtn = wrap.querySelector('.cat-scroll-end');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  function maxScroll() {
    return Math.max(0, bar.scrollWidth - bar.clientWidth);
  }
  // Some engines report RTL scrollLeft as positive-from-the-end
  // (starting at max, decreasing to 0); the standard model is
  // negative (0 at the start, -max at the end). Detect once, at rest.
  var reverseModel = bar.scrollLeft > 1;
  function position() {
    var max = maxScroll();
    if (max <= 1) return 0;
    var pos = reverseModel ? max - bar.scrollLeft : Math.abs(bar.scrollLeft);
    return Math.max(0, Math.min(max, pos));
  }
  function update() {
    var max = maxScroll();
    var pos = position();
    var atStart = pos <= 4;
    var atEnd = pos >= max - 4;
    wrap.classList.toggle('no-overflow', max <= 1);
    wrap.classList.toggle('at-start', atStart);
    wrap.classList.toggle('at-end', atEnd);
    if (startBtn) startBtn.disabled = atStart;
    if (endBtn) endBtn.disabled = atEnd;
  }
  function scrollStrip(toEnd) {
    var amount = Math.max(220, Math.round(bar.clientWidth / 2));
    // Toward the end (left, more countries) is a negative delta in
    // both RTL scrollLeft models; back to the start is positive.
    var delta = toEnd ? -amount : amount;
    if (bar.scrollBy) {
      bar.scrollBy({ left: delta, behavior: reduced.matches ? 'auto' : 'smooth' });
    } else {
      bar.scrollLeft += delta;
    }
  }
  if (startBtn) startBtn.addEventListener('click', function () { scrollStrip(false); });
  if (endBtn) endBtn.addEventListener('click', function () { scrollStrip(true); });
  bar.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  window.addEventListener('load', update);
  update();
  // Fonts can widen the chips after first paint; re-check shortly.
  setTimeout(update, 350);
})();

// ماظا حول العالم — homepage hero background slideshow (Mohamed's idea):
// six place photos crossfade every ~6 seconds. Pauses while the tab is
// hidden; visitors who prefer reduced motion keep the static first photo.
(function () {
  var hero = document.querySelector('[data-hero-slideshow]');
  if (!hero) return;
  var slides = Array.prototype.slice.call(hero.querySelectorAll('.hero-slide'));
  var dots = Array.prototype.slice.call(hero.querySelectorAll('[data-hero-dot]'));
  if (slides.length < 2) return;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  var index = 0;
  var timer = null;
  var DELAY = 6000;

  // Warm the cache for every slide up front so a crossfade never
  // lands on a blank/half-loaded background.
  slides.forEach(function (img) {
    var pre = new Image();
    pre.src = img.currentSrc || img.src;
  });

  function show(next) {
    slides[index].classList.remove('is-active');
    if (dots[index]) {
      dots[index].classList.remove('is-active');
      dots[index].setAttribute('aria-current', 'false');
    }
    index = ((next % slides.length) + slides.length) % slides.length;
    slides[index].classList.add('is-active');
    if (dots[index]) {
      dots[index].classList.add('is-active');
      dots[index].setAttribute('aria-current', 'true');
    }
  }
  function stop() {
    if (timer !== null) { clearInterval(timer); timer = null; }
  }
  function start() {
    stop();
    if (reduced.matches || document.hidden) return;
    timer = setInterval(function () { show(index + 1); }, DELAY);
  }

  dots.forEach(function (dot, i) {
    dot.addEventListener('click', function () { show(i); start(); });
  });
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) stop(); else start();
  });
  if (reduced.addEventListener) reduced.addEventListener('change', start);
  else if (reduced.addListener) reduced.addListener(start);
  start();
})();

// Jobs / scholarships filters by country + field.
(function () {
  var wrap = document.querySelector('[data-opp-filters]');
  if (!wrap) return;
  var country = 'all', field = 'all';
  var cards = Array.prototype.slice.call(document.querySelectorAll('.opp-card'));
  var empty = wrap.querySelector('.opp-empty');
  function apply() {
    var shown = 0;
    cards.forEach(function (card) {
      var ok = (country === 'all' || card.dataset.country === country) &&
               (field === 'all' || card.dataset.field === field);
      card.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    if (empty) empty.hidden = shown !== 0;
  }
  wrap.addEventListener('click', function (e) {
    var btn = e.target.closest('.opp-chip');
    if (!btn) return;
    if (btn.dataset.filterCountry !== undefined) {
      country = btn.dataset.filterCountry;
      wrap.querySelectorAll('[data-filter-country]').forEach(function (b) { b.classList.toggle('is-active', b === btn); });
    }
    if (btn.dataset.filterField !== undefined) {
      field = btn.dataset.filterField;
      wrap.querySelectorAll('[data-filter-field]').forEach(function (b) { b.classList.toggle('is-active', b === btn); });
    }
    apply();
  });
})();

// ماظا حول العالم — continent chip dropdown (Mohamed 2026-12-07 hybrid,
// continents 2026-12-09): tap/hover a continent → its countries; tap a
// country → its sections expand inline. Chip tap toggles the menu.
// Outside tap / Esc closes.
// Menu is position:fixed (the chips strip scrolls horizontally and would
// clip an absolute menu), positioned under the chip and clamped to the
// viewport so it never overlaps the ticker or runs off-screen.
(function () {
  var cats = Array.prototype.slice.call(document.querySelectorAll('.cat[data-continent]'));
  if (!cats.length) return;
  var hoverable = window.matchMedia('(hover: hover) and (pointer: fine)');
  var openCat = null;

  function chipOf(cat) { return cat.querySelector('.cat-chip'); }
  function menuOf(cat) { return cat.querySelector('.cat-menu'); }

  function position(cat) {
    var chip = chipOf(cat), menu = menuOf(cat);
    if (!chip || !menu) return;
    var r = chip.getBoundingClientRect();
    var w = Math.min(menu.classList.contains('cat-menu-wide') ? 330 : 272, window.innerWidth - 20);
    // RTL: align menu's right edge with chip's right edge, clamped.
    var left = Math.max(10, Math.min(r.right - w, window.innerWidth - w - 10));
    menu.style.width = w + 'px';
    menu.style.left = left + 'px';
    // No gap: menu overlaps the chip's bottom edge by 4px so the pointer
    // never crosses dead space moving chip → menu (Mohamed 2026-12-07:
    // menu vanished while moving down to an item).
    menu.style.top = (r.bottom - 4) + 'px';
  }
  // Hover-intent: closing is delayed ~350ms and cancelled if the pointer
  // re-enters the chip or the menu, so diagonal/slow movement is safe.
  var closeTimers = new WeakMap();
  function cancelClose(cat) {
    var t = closeTimers.get(cat);
    if (t) { clearTimeout(t); closeTimers.delete(cat); }
  }
  function scheduleClose(cat) {
    cancelClose(cat);
    closeTimers.set(cat, setTimeout(function () { close(cat); }, 350));
  }
  function open(cat) {
    cancelClose(cat);
    if (openCat && openCat !== cat) close(openCat);
    position(cat);
    cat.classList.add('open');
    var chip = chipOf(cat);
    if (chip) chip.setAttribute('aria-expanded', 'true');
    openCat = cat;
  }
  function close(cat) {
    cancelClose(cat);
    cat.classList.remove('open');
    var chip = chipOf(cat);
    if (chip) chip.setAttribute('aria-expanded', 'false');
    if (openCat === cat) openCat = null;
  }
  function closeAll() { cats.forEach(close); }

  cats.forEach(function (cat) {
    var chip = chipOf(cat);
    if (!chip) return;
    chip.addEventListener('click', function (e) {
      e.preventDefault();
      if (cat.classList.contains('open')) close(cat);
      else open(cat);
    });
    cat.addEventListener('mouseenter', function () {
      if (hoverable.matches) open(cat);
    });
    cat.addEventListener('mouseleave', function () {
      if (hoverable.matches) scheduleClose(cat);
    });
    // Pointer over the menu itself keeps it open (menu is fixed-position,
    // so listen on it directly as well as on the chip wrapper).
    var menu = menuOf(cat);
    if (menu) {
      menu.addEventListener('mouseenter', function () {
        if (hoverable.matches) { cancelClose(cat); open(cat); }
      });
      menu.addEventListener('mouseleave', function () {
        if (hoverable.matches) scheduleClose(cat);
      });
    }
    chip.addEventListener('focus', function () {
      if (hoverable.matches) open(cat);
    });
  });

  document.addEventListener('click', function (e) {
    if (openCat && !openCat.contains(e.target)) closeAll();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeAll();
  });
  var bar = document.querySelector('.cat-bar-inner');
  if (bar) bar.addEventListener('scroll', function () {
    if (openCat) position(openCat);
  }, { passive: true });
  window.addEventListener('resize', function () {
    if (openCat) position(openCat);
  });
  window.addEventListener('scroll', function () {
    if (openCat) position(openCat);
  }, { passive: true });
})();

// Sticky currency strip on every page (2026-12-08)
(function(){if(!document.querySelector('script[src*="currency.js"]')){var s=document.createElement('script');s.src='/assets/js/currency.js';s.defer=true;document.body.appendChild(s);}})();

// Compact header on scroll (Mohamed 2026-12-08)
(function(){var ticking=false;function upd(){document.body.classList.toggle('header-compact',window.scrollY>120);ticking=false;}window.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(upd);}},{passive:true});upd();})();

// Direct official apply box (Mohamed 2026-12-09): every immigration/job/
// scholarship page gets official apply link + fill-data steps + where to
// go. New builds render it in HTML (build.py apply_box); this injector
// covers already-published pages until their next rebuild, and skips
// pages that already have the box.
(function(){
  if(document.querySelector('.apply-box'))return;
  var p=location.pathname;
  var kind=/^\/jobs\/.+/.test(p)?'jobs':/^\/scholarships\/.+/.test(p)?'scholarships':null;
  if(!kind){
    var parts=p.split('/').filter(Boolean);
    if(parts.length!==2)return;
    if(['tourism','immigration','jobs','scholarships','flights','about','contact','privacy','disclaimer'].indexOf(parts[1])>=0)return;
    kind='visa';
  }
  var src=document.querySelector('.source-line a[href^="http"]');
  if(!src)return;
  var fill={
    jobs:["دوس على زرار التقديم الرسمي واتأكد إنك على موقع الجهة الرسمية أو صاحب الشغل نفسه، مش موقع وسيط شبيه","اعمل حساب ببريدك الإلكتروني الشخصي وكلمة سر قوية، واحفظ بيانات الدخول عندك انت بس","املأ الاسم وتاريخ الميلاد والجنسية زي جواز سفرك بالحرف، ورقم تليفون وبريد شغالين عشان الرد يوصلك","ارفع سيرتك الذاتية محدثة بصيغة PDF، واكتب خبرتك ومؤهلك بصدق من غير مبالغة","جاوب أسئلة الأهلية وتصريح الشغل بصراحة — الكذب فيها بيضيع الفرصة وبيعرضك للمنع","راجع كل خانة قبل الإرسال، وبعدين ابعت واحفظ رقم أو إيميل تأكيد التقديم","تابع حالة طلبك من حسابك على نفس الموقع الرسمي، وماتدفعش أي فلوس توظيف لحد — طلب الفلوس علامة نصب"],
    scholarships:["دوس على زرار التقديم الرسمي واتأكد إنك على موقع الجامعة أو الجهة المانحة الرسمي نفسه","اعمل حساب ببريدك الإلكتروني الشخصي، وابدأ بدري عشان خطابات التوصية والترجمة بتاخد وقت","املأ الاسم وتاريخ الميلاد والجنسية زي جواز سفرك بالحرف، وبيانات مؤهلك ودرجاتك زي شهاداتك بالظبط","ارفع الشهادات وكشف الدرجات والسيرة الذاتية وخطاب الدافع بصيغة PDF واضحة، ومترجمة ومصدقة لو مطلوب","اكتب خطاب الدافع بنفسك واربطه بهدفك الحقيقي، وماتنسخش كلام جاهز من الإنترنت","راجع كل خانة وكل ملف قبل الإرسال، واتأكد إنك بعت قبل آخر معاد بتوقيت بلد المنحة","احفظ رقم وإيميل تأكيد التقديم وتابع النتيجة من حسابك على نفس الموقع — وماتدفعش لحد يعدك بالقبول"],
    visa:["دوس على زرار التقديم الرسمي واتأكد إن عنوان الموقع هو الدومين الحكومي الرسمي، مش موقع شبيه بياخد رسوم زيادة","اعمل حساب ببريدك الإلكتروني الشخصي وكلمة سر قوية، وكل بياناتك تبقى عندك انت بس","املأ الاسم الأول واسم العيلة وتاريخ الميلاد والجنسية ورقم الجواز زي جواز سفرك بالحرف، من غير اختصارات","اكتب عنوانك الحالي ورقم تليفونك وبريدك صح، وسبب السفر أو الإقامة وتواريخه زي خطتك الحقيقية","ارفع الورق المطلوب بصيغة PDF أو صور واضحة، ومترجم ومصدق لو الصفحة الرسمية طالبة كده","راجع كل خانة قبل الإرسال — غلطة في رقم الجواز أو تاريخ الميلاد ممكن ترفض الطلب كله","ادفع الرسوم الرسمية بس من نفس الموقع واحتفظ بالإيصال ورقم الملف، واحجز معاد البصمات أو المقابلة لو اتطلب","تابع حالة طلبك من حسابك على الموقع الرسمي، وماتحجزش سفر نهائي قبل صدور الفيزا أو التصريح، وماتدفعش لوسيط يعدك بنتيجة مضمونة"]
  }[kind];
  var head={jobs:"🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده",scholarships:"🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده",visa:"🚀 قدم دلوقتي من اللينك الرسمي — واملأ بياناتك كده"}[kind];
  var btn={jobs:"💼 دوس هنا وقدم على الشغلانة من المصدر الرسمي ←",scholarships:"🎓 دوس هنا وقدم على المنحة من المصدر الرسمي ←",visa:"🌍 دوس هنا وابدأ التقديم من الموقع الرسمي ←"}[kind];
  var where={jobs:"التقديم أونلاين من اللينك الرسمي ده بس. لو الإعلان طالب تقديم بالحضور أو بالبريد، العنوان بيبقى مكتوب في صفحة الإعلان الرسمية نفسها — ماتروحش أي عنوان يبعتهولك وسيط.",scholarships:"التقديم أونلاين من اللينك الرسمي ده بس. لو المنحة طالبة ورق أصلي بالبريد أو بالحضور، العنوان والمواعيد بيبقوا مكتوبين في صفحة المنحة الرسمية نفسها.",visa:"التقديم من اللينك الرسمي ده. لو الإجراء محتاج حضور شخصي (سفارة أو قنصلية أو مكتب حكومي أو مركز تقديم معتمد)، احجز معادك من نفس الموقع الرسمي وخد الورق الأصلي معاك، وماتروحش أي عنوان من وسيط."}[kind];
  var box=document.createElement('section');box.className='section apply-box';
  var h=document.createElement('h2');h.textContent=head;box.appendChild(h);
  var pp=document.createElement('p');var a=document.createElement('a');
  a.className='apply-btn';a.href=src.href;a.target='_blank';a.rel='noopener';a.textContent=btn;
  pp.appendChild(a);box.appendChild(pp);
  var note=document.createElement('p');note.className='note';
  note.textContent='اللينك ده هو '+src.textContent.trim()+' — قدم منه هو بس، وماتدفعش فلوس لأي وسيط.';
  box.appendChild(note);
  var wp=document.createElement('p');var wb=document.createElement('strong');
  wb.textContent='📍 تروح فين / تقدم منين: ';wp.appendChild(wb);
  wp.appendChild(document.createTextNode(where));box.appendChild(wp);
  var h3=document.createElement('h3');h3.textContent='✍️ تملأ بياناتك إزاي واحدة واحدة';box.appendChild(h3);
  var ol=document.createElement('ol');ol.className='steps-list';
  fill.forEach(function(t){var li=document.createElement('li');li.textContent=t;ol.appendChild(li);});
  box.appendChild(ol);
  var anchor=document.querySelector('.walkthrough-box')||src.closest('.source-line');
  anchor.parentNode.insertBefore(box,anchor);
})();

// Tourism photo dedup (Mohamed 2026-12-09): swap tourism card/hero images
// to the unique photo for each detail page (tourism-dedup.js), so no
// tourism photo repeats anywhere. No-op once HTML carries them natively.
(function(){
  if(location.pathname.indexOf('/tourism/')<0)return;
  var s=document.createElement('script');s.src='/assets/js/tourism-dedup.js';s.defer=true;
  s.onload=function(){
    var map=window.TOURISM_DEDUP||{};
    var here=map[location.pathname];
    if(here){
      var hero=document.querySelector('.detail-hero img');
      if(hero&&hero.src!==here[0])hero.src=here[0];
      var credit=document.querySelector('.img-credit a');
      if(credit&&here[1])credit.href=here[1];
    }
    document.querySelectorAll('.photo-card').forEach(function(card){
      var entry=map[new URL(card.href).pathname];
      if(!entry)return;
      var img=card.querySelector('img');
      if(img&&img.src!==entry[0])img.src=entry[0];
    });
  };
  document.body.appendChild(s);
})();

// Deep apply links (Mohamed 2026-12-10): upgrade the apply box on
// already-published pages to the specific item/form link + its own
// fill steps (apply-deep-links.js, generated by build.py from
// apply_links_*.py). New HTML already carries them; this is a no-op
// when the button already points at the deep URL.
(function(){
  var s=document.createElement('script');s.src='/assets/js/apply-deep-links.js';s.defer=true;
  s.onload=function(){
    var map=window.MAZA_DEEP_LINKS||{};
    var here=map[location.pathname];
    if(!here||!here.url)return;
    var box=document.querySelector('.apply-box');
    if(!box)return;
    var a=box.querySelector('.apply-btn');
    if(a&&a.href!==here.url)a.href=here.url;
    if(here.where){
      box.querySelectorAll('p').forEach(function(p){
        if(p.textContent.indexOf('تروح فين')>=0){
          p.innerHTML='<strong>📍 تروح فين / تقدم منين:</strong> ';
          p.appendChild(document.createTextNode(here.where));
        }
      });
    }
    if(here.fill&&here.fill.length){
      var ol=box.querySelector('ol');
      if(ol){ol.innerHTML='';here.fill.forEach(function(t){var li=document.createElement('li');li.textContent=t;ol.appendChild(li);});}
    }
    if(here.note){
      var note=box.querySelector('.note');
      if(note&&note.textContent.indexOf(here.note)<0)note.textContent+=' '+here.note;
    }
  };
  document.body.appendChild(s);
})();

// Last-updated auto-refresh + visitor local clock (Mohamed 2026-12-11).
(function(){
  var today=new Date().toLocaleDateString('ar-EG-u-nu-latn',{day:'numeric',month:'long',year:'numeric'});
  document.querySelectorAll('.page-updated,.status-updated,.currency-updated').forEach(function(el){
    el.textContent=el.textContent.replace(/\d+\s+\S+\s+\d{4}/,today);
  });
  if(document.querySelector('.visitor-clock'))return;
  // Locale-aware (Mohamed 2026-12-11): Arabic visitor sees Arabic,
  // foreign visitor sees their own language (English fallback).
  // Original first style (Mohamed 2026-12-11): clock emoji + label, then weekday, date, time.
  var lang=(navigator.language||'en').toLowerCase();
  var isAr=lang.indexOf('ar')===0;
  var locale=isAr?'ar-EG-u-nu-latn':(navigator.language||'en-US');
  var bar=document.createElement('div');
  bar.className='visitor-clock';
  bar.setAttribute('role','timer');
  bar.setAttribute('aria-label',isAr?'الوقت والتاريخ دلوقتي':'Current local time and date');
  bar.setAttribute('dir',isAr?'rtl':'ltr');
  bar.innerHTML='<span class="clock-label" aria-hidden="true">\uD83D\uDD50 '+(isAr?'ساعة بلدك:':'Your local time:')+'</span>'
    +'<span class="clock-date"></span><span class="clock-sep" aria-hidden="true">|</span><span class="clock-time"></span>';
  var ticker=document.querySelector('.ticker');
  if(ticker&&ticker.parentNode)ticker.parentNode.insertBefore(bar,ticker.nextSibling);
  else document.body.insertBefore(bar,document.body.firstChild);
  var tEl=bar.querySelector('.clock-time'),dEl=bar.querySelector('.clock-date');
  function tick(){
    var now=new Date();
    dEl.textContent=now.toLocaleDateString(locale,{weekday:'long',day:'numeric',month:'long',year:'numeric'});
    tEl.textContent=now.toLocaleTimeString(locale,{hour:'numeric',minute:'2-digit',second:'2-digit'});
  }
  tick();setInterval(tick,1000);
})();

/* AdSense reserved places (2026-12-23): two containers per page —
   top of main content + end of main content. Empty = collapsed via CSS
   (no visible box before approval). Auto Ads can use the page as-is;
   manual units later get their data-ad-slot inserted here. */
(function(){
  if(document.querySelector('.maza-ad-slot'))return;
  var main=document.querySelector('main');if(!main)return;
  function slot(name){
    var d=document.createElement('div');
    d.className='maza-ad-slot';d.setAttribute('data-ad-place',name);
    d.setAttribute('aria-label','إعلان');
    return d;
  }
  var top=slot('top'),bottom=slot('bottom');
  if(main.firstChild)main.insertBefore(top,main.firstChild);else main.appendChild(top);
  main.appendChild(bottom);
})();
