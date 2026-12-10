// Continent chips + dropdowns + footer links (Mohamed 2026-12-09):
// 50 country chips meant scrolling forever to reach the last country,
// so the bar is now continents -> countries in the continent -> the
// country's sections (نظرة عامة/هجرة/عمل/دراسة/سياحة/طيران), same
// approved chip/menu style. Built from countries-nav.js so the header
// doesn't add ~52KB to every page.
(function () {
  var countries = window.MAZA_COUNTRIES || [];
  if (!countries.length) return;
  var bySlug = {};
  countries.forEach(function (c) { bySlug[c.slug] = c; });
  // [continent name, icon, [[group heading or '', [slugs...]], ...]]
  var CONTINENTS = [
    ['أمريكا الشمالية', '🌎', [['', ['usa', 'canada', 'mexico']]]],
    ['أمريكا الجنوبية', '🌎', [['', ['brazil', 'argentina', 'chile', 'colombia']]]],
    ['أوروبا', '🌍', [
      ['غرب أوروبا', ['uk', 'ireland', 'france', 'germany', 'netherlands', 'belgium', 'luxembourg', 'switzerland', 'austria']],
      ['جنوب أوروبا', ['spain', 'portugal', 'italy', 'greece', 'malta', 'cyprus', 'croatia', 'slovenia']],
      ['شمال أوروبا', ['scotland', 'sweden', 'norway', 'denmark', 'finland', 'iceland', 'estonia', 'latvia', 'lithuania']],
      ['شرق أوروبا', ['poland', 'czechia', 'slovakia', 'hungary', 'bulgaria', 'romania']]
    ]],
    ['الخليج العربي', '🌍', [['', ['uae', 'saudi-arabia', 'qatar', 'kuwait', 'oman']]]],
    ['آسيا', '🌏', [['', ['turkey', 'japan', 'south-korea', 'singapore', 'malaysia', 'thailand']]]],
    ['أفريقيا', '🌍', [['', ['egypt', 'morocco', 'south-africa']]]],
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
  if (bar && !bar.children.length) {
    var active = bar.getAttribute('data-active') || '';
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
  var foot = document.querySelector('.footer-countries');
  if (foot && !foot.children.length) {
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
