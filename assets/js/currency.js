// Live USD currency strip (mazaaroundtheworld.com) — lazy, cached, fallback-safe.
// Free no-key API: open.er-api.com (ExchangeRate-API open access, daily rates).
(function () {

  // Clear format (Mohamed 2026-12-11): rewrite baked chips so every
  // chip reads «1 دولار = X <العملة>» (metals: «1 أونصة ذهب = $X»).
  document.querySelectorAll('.currency-chip').forEach(function (chip) {
    var nameEl = chip.querySelector('.cur-name'), valEl = chip.querySelector('.cur-val');
    if (!nameEl || !valEl || valEl.dataset.clear) return;
    var metal = valEl.querySelector('[data-metal]'), cur = valEl.querySelector('[data-cur]');
    var label = nameEl.textContent.replace(/^[\u{1F000}-\u{1FAFF}\u2600-\u27BF\uFE0F\s]+/u, '').trim();
    if (cur) {
      valEl.innerHTML = '1 دولار = <span data-cur="' + cur.getAttribute('data-cur') + '">' + cur.textContent + '</span> ' + label;
      nameEl.textContent = nameEl.textContent.replace(label, '').trim();
    } else if (metal) {
      var what = {'XAU':'1 أونصة ذهب','XAU_G':'1 جرام ذهب عيار 24','XAG':'1 أونصة فضة','XAG_G':'1 جرام فضة'}[metal.getAttribute('data-metal')];
      if (what) {
        valEl.innerHTML = what + ' = $<span data-metal="' + metal.getAttribute('data-metal') + '">' + metal.textContent + '</span>';
        nameEl.textContent = nameEl.textContent.replace(label, '').trim();
      }
    }
    valEl.dataset.clear = '1';
  });
  var strip = document.querySelector('.currency-strip');
  if (!strip) {
    var CUR = [['EGP','🇪🇬','جنيه مصري','54.00'],['SAR','🇸🇦','ريال سعودي','3.75'],['AED','🇦🇪','درهم إماراتي','3.673'],['KWD','🇰🇼','دينار كويتي','0.309'],['QAR','🇶🇦','ريال قطري','3.64'],['EUR','🇪🇺','يورو','0.920'],['GBP','🇬🇧','جنيه إسترليني','0.770'],['CAD','🇨🇦','دولار كندي','1.42'],['AUD','🇦🇺','دولار أسترالي','1.52'],['MAD','🇲🇦','درهم مغربي','10.15'],['TND','🇹🇳','دينار تونسي','3.09'],['DZD','🇩🇿','دينار جزائري','138.5'],['JOD','🇯🇴','دينار أردني','0.709'],['IQD','🇮🇶','دينار عراقي','1,517'],['CHF','🇨🇭','فرنك سويسري','0.852'],['SEK','🇸🇪','كرونة سويدية','10.32'],['NZD','🇳🇿','دولار نيوزيلندي','1.85'],['TRY','🇹🇷','ليرة تركية','51.03'],['OMR','🇴🇲','ريال عماني','0.384'],['BHD','🇧🇭','دينار بحريني','0.376'],['LYD','🇱🇾','دينار ليبي','6.48'],['SDG','🇸🇩','جنيه سوداني','454'],['LBP','🇱🇧','ليرة لبنانية','89,500'],['YER','🇾🇪','ريال يمني','236']];
    var chips = '<div class="currency-chip metal-chip"><span class="cur-name">🥇</span><span class="cur-val">1 أونصة ذهب = $<span data-metal="XAU">3,759</span></span><span class="cur-code">GOLD / OZ</span></div>'
      + '<div class="currency-chip metal-chip"><span class="cur-name">🥇</span><span class="cur-val">1 جرام ذهب عيار 24 = $<span data-metal="XAU_G">120.86</span></span><span class="cur-code">GOLD / GRAM</span></div>'
      + '<div class="currency-chip metal-chip"><span class="cur-name">🥈</span><span class="cur-val">1 أونصة فضة = $<span data-metal="XAG">44.96</span></span><span class="cur-code">SILVER / OZ</span></div>'
      + '<div class="currency-chip metal-chip"><span class="cur-name">🥈</span><span class="cur-val">1 جرام فضة = $<span data-metal="XAG_G">1.45</span></span><span class="cur-code">SILVER / GRAM</span></div>'
      + CUR.map(function (c) { return '<div class="currency-chip"><span class="cur-name">' + c[1] + '</span><span class="cur-val">1 دولار = <span data-cur="' + c[0] + '">' + c[3] + '</span> ' + c[2] + '</span><span class="cur-code">' + c[0] + '</span></div>'; }).join('');
    strip = document.createElement('section');
    strip.className = 'currency-strip';
    strip.setAttribute('aria-label', 'أسعار العملات والذهب والفضة مقابل الدولار');
    strip.innerHTML = '<div class="container"><h2>💱 أسعار العملات والذهب والفضة مقابل الدولار الأمريكي</h2>'
      + '<p class="currency-note"><span class="currency-updated">آخر تحديث: اليوم</span> — الأسعار استرشادية وبتتغير على مدار اليوم، وسعر البنك أو الصرافة أو محل الذهب ممكن يختلف شوية (المصنعية والضرايب مش محسوبة).</p>'
      + '<div class="currency-row">' + chips + chips + '</div></div>';
    document.body.appendChild(strip);
  }
  var row = strip.querySelector('.currency-row');
  if (row && !row.dataset.doubled && row.children.length <= 28) { row.innerHTML += row.innerHTML; row.dataset.doubled = '1'; }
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
