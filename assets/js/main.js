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

// ماظا حول العالم — country category dropdowns (BestPerfectDeals-style).
// Tap/click a country chip -> its visa list drops down. Hover also opens
// on desktop. The panel is fixed-positioned under the chip by JS so the
// horizontally scrolling chip strip never clips it.
(function () {
  var cats = Array.prototype.slice.call(document.querySelectorAll('.cat'));
  var header = document.querySelector('.site-header');
  var bar = document.querySelector('.cat-bar-inner');
  var fine = window.matchMedia('(hover:hover) and (pointer:fine)');

  function place(cat) {
    var chip = cat.querySelector('.cat-chip');
    var menu = cat.querySelector('.cat-menu');
    var r = chip.getBoundingClientRect();
    var want = menu.classList.contains('cat-menu-wide') ? 330 : 272;
    var mw = Math.min(want, window.innerWidth - 20);
    var left = Math.max(10, Math.min(r.left + r.width / 2 - mw / 2,
                                     window.innerWidth - mw - 10));
    menu.style.width = mw + 'px';
    menu.style.left = left + 'px';
    menu.style.top = (header.getBoundingClientRect().bottom + 6) + 'px';
  }
  function setOpen(cat, open) {
    cat.classList.toggle('open', open);
    cat.querySelector('.cat-chip')
       .setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) place(cat);
  }
  function closeAll(except) {
    cats.forEach(function (c) { if (c !== except) setOpen(c, false); });
  }

  cats.forEach(function (cat) {
    var chip = cat.querySelector('.cat-chip');
    var timer = null;
    chip.addEventListener('click', function (e) {
      e.stopPropagation();
      var willOpen = !cat.classList.contains('open');
      closeAll(cat);
      setOpen(cat, willOpen);
    });
    cat.addEventListener('mouseenter', function () {
      if (!fine.matches) return;
      clearTimeout(timer);
      closeAll(cat);
      setOpen(cat, true);
    });
    cat.addEventListener('mouseleave', function () {
      if (!fine.matches) return;
      // small delay so the pointer can cross the gap into the panel
      timer = setTimeout(function () { setOpen(cat, false); }, 260);
    });
  });

  document.addEventListener('click', function (e) {
    if (!e.target.closest('.cat')) closeAll(null);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeAll(null);
  });
  function reglue() {
    var open = document.querySelector('.cat.open');
    if (open) place(open);
  }
  window.addEventListener('resize', reglue);
  window.addEventListener('scroll', reglue, { passive: true });
  if (bar) bar.addEventListener('scroll', reglue, { passive: true });
})();
