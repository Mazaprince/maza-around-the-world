// Live USD currency strip (mazaaroundtheworld.com) — lazy, cached, fallback-safe.
// Free no-key API: open.er-api.com (ExchangeRate-API open access, daily rates).
(function () {
  var strip = document.querySelector('.currency-strip');
  if (!strip) return;
  var KEY = 'maza-rates-v1', TTL = 6 * 60 * 60 * 1000;

  function fmt(v) {
    if (v >= 1000) return v.toLocaleString('en-US', { maximumFractionDigits: 0 });
    if (v >= 100) return v.toFixed(1);
    if (v >= 10) return v.toFixed(2);
    return v.toFixed(3).replace(/0+$/, '').replace(/\.$/, '');
  }
  function render(rates, updatedText) {
    strip.querySelectorAll('[data-cur]').forEach(function (el) {
      var v = rates[el.getAttribute('data-cur')];
      if (v) el.textContent = fmt(v);
    });
    var u = strip.querySelector('.currency-updated');
    if (u && updatedText) u.textContent = 'آخر تحديث: ' + updatedText;
  }

  // Gold & silver (free no-key api.gold-api.com, USD per troy ounce; gram = oz/31.1035)
  function renderMetals(xau, xag) {
    var vals = { XAU: xau, XAU_G: xau / 31.1034768, XAG: xag, XAG_G: xag / 31.1034768 };
    strip.querySelectorAll('[data-metal]').forEach(function (el) {
      var v = vals[el.getAttribute('data-metal')];
      if (v) el.textContent = v >= 100 ? v.toLocaleString('en-US', { maximumFractionDigits: 0 })
        : v.toFixed(2);
    });
  }
  function loadMetals() {
    try {
      var c = JSON.parse(localStorage.getItem('maza-metals-v1') || 'null');
      if (c && Date.now() - c.t < 60 * 60 * 1000) { renderMetals(c.xau, c.xag); return; }
    } catch (e) {}
    Promise.all([
      fetch('https://api.gold-api.com/price/XAU').then(function (r) { return r.json(); }),
      fetch('https://api.gold-api.com/price/XAG').then(function (r) { return r.json(); })
    ]).then(function (d) {
      if (!d[0].price || !d[1].price) return;
      renderMetals(d[0].price, d[1].price);
      try { localStorage.setItem('maza-metals-v1', JSON.stringify({ t: Date.now(), xau: d[0].price, xag: d[1].price })); } catch (e) {}
    }).catch(function () { /* keep fallback values */ });
  }
  function load() {
    loadMetals();
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (c && Date.now() - c.t < TTL && c.rates) { render(c.rates, c.updated); return; }
    } catch (e) {}
    fetch('https://open.er-api.com/v6/latest/USD')
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (!d || d.result !== 'success' || !d.rates) return;
        var updated = new Date((d.time_last_update_unix || Date.now() / 1000) * 1000)
          .toLocaleDateString('ar-EG', { day: 'numeric', month: 'long', year: 'numeric' });
        render(d.rates, updated);
        try { localStorage.setItem(KEY, JSON.stringify({ t: Date.now(), rates: d.rates, updated: updated })); } catch (e) {}
      })
      .catch(function () { /* keep server-rendered fallback values */ });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); load(); }
    }, { rootMargin: '200px' });
    io.observe(strip);
  } else { load(); }
})();
