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
  function load() {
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
