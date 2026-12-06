/*
 * ماظا حول العالم — smart assistant.
 *
 * This is deliberately NOT an external AI chatbot. It searches the
 * build-time index generated from this site's own verified pages and
 * guides the visitor to the right article, so it cannot invent visa
 * facts. build.py regenerates assets/js/assistant-data.js on every
 * build; daily content/status updates therefore flow in automatically.
 */
(function (global) {
  'use strict';

  var FACEBOOK_URL = 'https://facebook.com/mazaaroundtheworld';
  var YOUTUBE_URL = 'https://youtube.com/@mazaaroundtheworld';

  var COUNTRY_ALIASES = {
    'usa': ['امريكا', 'الولايات المتحده', 'امريكي', 'امريكيه', 'usa', 'america', 'united states', 'u s a'],
    'canada': ['كندا', 'كندي', 'كنديه', 'canada', 'canadian'],
    'australia': ['استراليا', 'استرالي', 'استراليه', 'australia', 'australian'],
    'new-zealand': ['نيوزيلندا', 'نيوزيلاندا', 'نيوزلندا', 'new zealand', 'nz'],
    'uk': ['انجلترا', 'بريطانيا', 'المملكه المتحده', 'بريطاني', 'لندن', 'uk', 'england', 'britain', 'united kingdom', 'british'],
    'germany': ['المانيا', 'الماني', 'المانيه', 'germany', 'german', 'deutschland'],
    'italy': ['ايطاليا', 'ايطالي', 'ايطاليه', 'italy', 'italian'],
    'spain': ['اسبانيا', 'اسباني', 'اسبانيه', 'spain', 'spanish'],
    'netherlands': ['هولندا', 'هولندي', 'هولنديه', 'امستردام', 'netherlands', 'holland', 'dutch'],
    'portugal': ['البرتغال', 'برتغال', 'برتغالي', 'لشبونه', 'portugal', 'portuguese'],
    'slovenia': ['سلوفينيا', 'سلوفيني', 'slovenia', 'slovenian'],
    'slovakia': ['سلوفاكيا', 'سلوفاكي', 'slovakia', 'slovak']
  };

  var CONCEPTS = {
    tourist: ['سياحه', 'سياحي', 'زياره', 'زائر', 'زوار', 'اجازه', 'visit', 'visitor', 'tourist', 'tourism'],
    study: ['دراسه', 'طالب', 'طلاب', 'جامعه', 'جامعي', 'ماجستير', 'دكتوراه', 'تعليم', 'لغه', 'study', 'student', 'university', 'college'],
    work: ['شغل', 'عمل', 'وظيفه', 'وظائف', 'مهنه', 'عامل', 'عمال', 'توظيف', 'مهاره', 'مهارات', 'work', 'job', 'jobs', 'worker', 'employment', 'skilled'],
    immigration: ['هجره', 'مهاجر', 'اهاجر', 'اقامه دائمه', 'اقامه', 'استقرار', 'اعيش', 'عيشه', 'immigration', 'immigrant', 'migrate', 'residency', 'permanent residence'],
    family: ['لم شمل', 'عيله', 'عائله', 'اسره', 'زوج', 'زوجه', 'جواز', 'زواج', 'خطوبه', 'خطيب', 'خطيبه', 'اهل', 'والدين', 'والدي', 'والدتي', 'ابويا', 'امي', 'اخوات', 'اباء', 'لاباء', 'اجداد', 'لاجداد', 'اولاد', 'ابن', 'ابنه', 'لاهل', 'للوالدين', 'family', 'spouse', 'marriage', 'fiance', 'fiancee', 'parents', 'reunification'],
    investment: ['استثمار', 'مستثمر', 'فيزا ذهبيه', 'ذهبيه', 'مشروع', 'بيزنس', 'شركه', 'رياده اعمال', 'رائد اعمال', 'investment', 'investor', 'golden visa', 'business', 'entrepreneur'],
    asylum: ['لجوء', 'لاجئ', 'حمايه', 'اضطهاد', 'asylum', 'refugee', 'protection'],
    lottery: ['قرعه', 'لوتري', 'عشوائيه', 'جرين كارد', 'dv', 'lottery', 'diversity visa'],
    express: ['اكسبريس انتري', 'اكسبرس انتري', 'express entry'],
    schengen: ['شنجن', 'شنغن', 'schengen'],
    bluecard: ['بطاقه زرقاء', 'البطاقه الزرقاء', 'blue card'],
    nomad: ['رحاله رقمي', 'رحاله', 'digital nomad', 'عمل عن بعد', 'ريموت', 'remote work'],
    training: ['تدريب مهني', 'اوسبيلدونج', 'اوسبيلدونغ', 'ausbildung', 'تدريب'],
    seasonal: ['موسمي', 'موسميه', 'seasonal'],
    graduate: ['خريج', 'خريجين', 'بعد التخرج', 'graduate', 'pgwp', 'opt'],
    digital: ['رقمي', 'اونلاين', 'الكتروني', 'eta', 'evisa']
  };

  var INTENT_TERMS = {
    status: ['فتحت', 'فتح', 'قفلت', 'قفل', 'مفتوح', 'مقفول', 'حاله', 'جديد', 'اخر', 'امتي', 'امتى', 'متى', 'موعد', 'مواعيد', 'نتيجه', 'نتائج', 'سحب', 'سحوبات', 'ارقام', 'رقم قضيه', 'حاليا', 'دلوقتي', 'open', 'closed', 'status', 'latest', 'result', 'results', 'draw'],
    fees: ['رسوم', 'بكام', 'بكم', 'تكلفه', 'سعر', 'فلوس', 'يدفع', 'ادفع', 'fees', 'fee', 'cost', 'price'],
    requirements: ['متطلبات', 'شروط', 'ورق', 'مستندات', 'مطلوب', 'محتاج ايه', 'requirements', 'documents', 'eligible', 'eligibility'],
    steps: ['خطوات', 'ازاي اقدم', 'طريقه التقديم', 'اقدم ازاي', 'ابدأ ازاي', 'ابدا ازاي', 'apply', 'application', 'how to'],
    cheapest: ['ارخص', 'رخيص', 'اسهل', 'اقل تكلفه', 'باقل فلوس', 'من غير فلوس كتير', 'cheapest', 'easiest']
  };

  var STOP_WORDS = {};
  ('انا عايز عاوز اريد بدي بدي ازاي كيف ما هي هو في من الي على عن ممكن هل لو مع دي ده ايه شنو عندي لي ليا علشان عشان بعد قبل ولا او ' +
   'فيزا فيز visa visas the for to in of how can i want need a an and or is are do does with without please tell me about')
    .split(/\s+/).forEach(function (word) { STOP_WORDS[word] = true; });

  function normalize(value) {
    return String(value == null ? '' : value)
      .toLowerCase()
      .replace(/[٠-٩]/g, function (digit) { return String('٠١٢٣٤٥٦٧٨٩'.indexOf(digit)); })
      .replace(/[ً-ٰٟـ]/g, '')
      .replace(/[إأآ]/g, 'ا')
      .replace(/ة/g, 'ه')
      .replace(/ى/g, 'ي')
      .replace(/ؤ/g, 'و')
      .replace(/ئ/g, 'ي')
      .replace(/[^a-z0-9\u0621-\u064a]+/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function tokenVariants(token) {
    var variants = [token];
    if (token.length > 4 && token.indexOf('ال') === 0) variants.push(token.slice(2));
    if (token.length > 4 && 'ولب'.indexOf(token.charAt(0)) !== -1) variants.push(token.slice(1));
    if (token.length > 5 && token.slice(-2) === 'ها') variants.push(token.slice(0, -2));
    if (token.length > 5 && token.slice(-2) === 'هم') variants.push(token.slice(0, -2));
    return variants;
  }

  function tokens(value, keepStopWords) {
    var seen = {};
    var out = [];
    normalize(value).split(' ').forEach(function (token) {
      if (!token || (!keepStopWords && STOP_WORDS[token])) return;
      tokenVariants(token).forEach(function (variant) {
        if (variant && !seen[variant] && (keepStopWords || !STOP_WORDS[variant])) {
          seen[variant] = true;
          out.push(variant);
        }
      });
    });
    return out;
  }

  function tokenSet(value) {
    var set = {};
    tokens(value, true).forEach(function (token) { set[token] = true; });
    return set;
  }

  function hasPhrase(normalizedText, phrase) {
    var needle = normalize(phrase);
    if (!needle) return false;
    return (' ' + normalizedText + ' ').indexOf(' ' + needle + ' ') !== -1;
  }

  function detectCountries(normalizedQuery) {
    var found = [];
    Object.keys(COUNTRY_ALIASES).forEach(function (slug) {
      var matched = COUNTRY_ALIASES[slug].some(function (alias) {
        return hasPhrase(normalizedQuery, alias);
      });
      if (matched) found.push(slug);
    });
    return found;
  }

  function detectFromMap(normalizedQuery, map) {
    var found = [];
    Object.keys(map).forEach(function (key) {
      var matched = map[key].some(function (term) {
        return hasPhrase(normalizedQuery, term);
      });
      if (matched) found.push(key);
    });
    return found;
  }

  function conceptsForText(text) {
    return detectFromMap(normalize(text), CONCEPTS);
  }

  function prepareEntry(entry) {
    if (entry._prepared) return entry;
    var allText = [entry.t, entry.cn, entry.cat, entry.s, entry.k, entry.st, entry.u]
      .filter(Boolean).join(' ');
    entry._normTitle = normalize(entry.t);
    entry._normAll = normalize(allText);
    entry._titleTokens = tokenSet(entry.t);
    entry._keywordTokens = tokenSet([entry.k, entry.cat, entry.u].join(' '));
    entry._summaryTokens = tokenSet([entry.s, entry.st].join(' '));
    entry._concepts = conceptsForText(
      [entry.t, entry.s, entry.u].filter(Boolean).join(' '));
    entry._prepared = true;
    return entry;
  }

  function overlapScore(queryTokens, set, weight, cap) {
    var score = 0;
    queryTokens.forEach(function (token) {
      if (set[token]) score += weight;
    });
    return Math.min(score, cap);
  }

  function search(query, index, limit) {
    var entries = (index || []).map(prepareEntry);
    var normalizedQuery = normalize(query);
    var queryTokens = tokens(query, false);
    var countries = detectCountries(normalizedQuery);
    var concepts = detectFromMap(normalizedQuery, CONCEPTS);
    var intents = detectFromMap(normalizedQuery, INTENT_TERMS);
    var countryOnly = countries.length > 0 && concepts.length === 0 &&
      intents.indexOf('cheapest') === -1;

    var scored = entries.map(function (entry) {
      var score = 0;
      var countryMatch = countries.indexOf(entry.c) !== -1;

      if (countries.length) {
        if (countryMatch) score += 70;
        else if (entry.c) score -= 90;
        else score -= 18;
      }

      concepts.forEach(function (concept) {
        if (entry._concepts.indexOf(concept) !== -1) score += 38;
        else score -= 10;
      });

      score += overlapScore(queryTokens, entry._titleTokens, 17, 68);
      score += overlapScore(queryTokens, entry._keywordTokens, 6, 42);
      score += overlapScore(queryTokens, entry._summaryTokens, 2, 18);

      // Exact phrases and visa codes are strong signals (B1/B2, 189,
      // Express Entry, Chancenkarte, ...). The URL is part of keywords.
      queryTokens.forEach(function (token) {
        if (/^(?=.*\d)[a-z0-9]{2,}$/.test(token) &&
            (entry._titleTokens[token] || entry._keywordTokens[token])) {
          score += 46;
        }
      });
      if (normalizedQuery.length >= 5 && entry._normTitle.indexOf(normalizedQuery) !== -1) {
        score += 70;
      }

      // A named program in the question should beat a general country hub:
      // "Express Entry" -> its own page, "شنجن" -> the Schengen page.
      concepts.forEach(function (concept) {
        CONCEPTS[concept].forEach(function (term) {
          if (term.indexOf(' ') === -1 && term.length < 4) return;
          if (!hasPhrase(normalizedQuery, term)) return;
          if (hasPhrase(entry._normTitle, term)) score += 58;
          else if (hasPhrase(entry._normAll, term)) score += 22;
        });
      });

      if (entry.kind === 'visa') score += 9;
      else if (entry.kind === 'category') score += 6;
      else if (entry.kind === 'hub') score += 3;

      if (countryOnly && countryMatch) {
        if (entry.kind === 'hub') score += 90;
        else if (entry.kind === 'category') score += 34;
        else if (entry.kind === 'visa') score -= 12;
      }

      if (concepts.indexOf('immigration') !== -1 && countryMatch) {
        if (entry.kind === 'hub') score += 34;
        if (entry.kind === 'category' && /work-visa/.test(entry.u)) score += 28;
        var specific = concepts.some(function (concept) {
          return ['tourist', 'study', 'family', 'investment', 'asylum',
                  'lottery', 'express', 'schengen', 'nomad'].indexOf(concept) !== -1;
        });
        if (!specific) {
          if (entry.kind === 'category' && !/work-visa/.test(entry.u)) score -= 42;
          if (/(express-entry|visa-189|visa-190|visa-491|visa-smc|visa-pnp|green-list|blue-card|chancenkarte|skilled|visa-eb)/.test(entry.u)) {
            score += 24;
          }
        }
      }

      if (intents.indexOf('status') !== -1) {
        if (entry.st) score += 18;
        if (entry.kind === 'update') score += 24;
      }
      if (intents.indexOf('fees') !== -1 && /(رسم|رسوم|دولار|يورو|جنيه|كرونه|فرنك)/.test(entry._normAll)) {
        score += 10;
      }
      if (intents.indexOf('cheapest') !== -1) {
        if (/(ارخص|اقتصادي|اقل|من غير عرض|نقاط|حساب مغلق|دخل سلبي)/.test(entry._normAll)) score += 16;
        if (entry.kind === 'hub') score += 8;
      }

      return { entry: entry, score: score };
    }).filter(function (item) {
      return item.score >= 28;
    }).sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      var kindRank = { visa: 4, category: 3, hub: 2, update: 1, home: 0, static: 0 };
      return (kindRank[b.entry.kind] || 0) - (kindRank[a.entry.kind] || 0);
    });

    // One card per destination (a news update and its article share a URL),
    // and drop weak tail results that do not match the asked-for topic.
    var seenUrls = {};
    scored = scored.filter(function (item) {
      if (seenUrls[item.entry.u]) return false;
      seenUrls[item.entry.u] = true;
      return true;
    });
    if (scored.length > 1) {
      var topScore = scored[0].score;
      scored = scored.filter(function (item, index) {
        if (index === 0) return true;
        if (countries.length && item.entry.c &&
            countries.indexOf(item.entry.c) === -1) return false;
        if (!concepts.length) return true;
        var matchesTopic = item.entry._concepts.some(function (concept) {
          return concepts.indexOf(concept) !== -1;
        });
        return matchesTopic ||
          ((item.entry.kind === 'hub' || item.entry.kind === 'category') &&
           item.score >= topScore * 0.85);
      });
    }

    // Country-only questions get a deliberate, useful set: the hub first,
    // then the main category pages. The hub itself lists every visa type.
    if (countryOnly) {
      var curated = [];
      countries.forEach(function (slug) {
        var hub = entries.filter(function (e) { return e.c === slug && e.kind === 'hub'; })[0];
        if (hub) curated.push({ entry: hub, score: 999 });
        ['work-visa', 'tourist-visa', 'study-visa', 'investment-visa'].forEach(function (part) {
          var page = entries.filter(function (e) {
            return e.c === slug && e.kind === 'category' && e.u.indexOf('/' + part + '/') !== -1;
          })[0];
          if (page && curated.length < 3) curated.push({ entry: page, score: 900 - curated.length });
        });
      });
      if (curated.length) scored = curated;
    }

    return {
      query: query,
      countries: countries,
      concepts: concepts,
      intents: intents,
      countryOnly: countryOnly,
      results: scored.slice(0, limit || 3).map(function (item) {
        return { entry: item.entry, score: item.score };
      })
    };
  }

  function shortText(text, maxLength) {
    var clean = String(text || '').replace(/\s+/g, ' ').trim();
    if (clean.length <= maxLength) return clean;
    return clean.slice(0, maxLength - 1).replace(/\s+\S*$/, '') + '…';
  }

  function answer(query, index) {
    var found = search(query, index, 3);
    var results = found.results.map(function (item) { return item.entry; });

    if (!results.length) {
      return {
        text: 'معلش، ما لقيتش صفحة مطابقة لسؤالك بالظبط. جرّب تكتب اسم الدولة ونوع الفيزا، زي: «فيزا سياحة أمريكا» أو «لم شمل في كندا». وتقدر تتابعنا على فيسبوك ويوتيوب وتسأل هناك.',
        results: [],
        fallback: true,
        found: found
      };
    }

    var top = results[0];
    var text;
    if (found.intents.indexOf('cheapest') !== -1) {
      text = 'مفيش طريق واحد هو الأرخص أو الأسهل لكل الناس، لأن الاختيار بيختلف حسب مؤهلاتك وفلوسك وهدفك. دي صفحات كويسة تبدأ تقارن منها، وكل صفحة فيها المتطلبات والرسوم والخطوات:';
    } else if (found.countryOnly) {
      text = 'تمام، دي صفحة ' + top.cn + ' وأهم الطرق فيها. افتح صفحة الدولة وهتلاقي كل أنواع الفيز متقسمة ومشروحة واحدة واحدة:';
    } else if (found.intents.indexOf('status') !== -1 && top.st) {
      text = 'آخر حالة مكتوبة عندنا عن «' + top.t + '»: ' + shortText(top.st, 260) +
        ' افتح الصفحة دي عشان تشوف الحالة الحالية كاملة والشرح والخطوات:';
    } else if (found.intents.indexOf('fees') !== -1) {
      text = 'لقيت لك الصفحة المناسبة، وفيها قسم مخصوص للرسوم ومدة المعالجة. افتحها وهتلاقي الأرقام والخطوات بالتفصيل:';
    } else if (found.intents.indexOf('requirements') !== -1) {
      text = 'لقيت لك الشرح المناسب. افتح الصفحة دي وهتلاقي المتطلبات والورق المطلوب والخطوات واحدة واحدة:';
    } else if (found.intents.indexOf('steps') !== -1) {
      text = 'تمام، دي الصفحة اللي هتمشي معاك خطوة بخطوة. افتحها وهتلاقي المتطلبات والورق وطريقة التقديم بالترتيب:';
    } else {
      text = 'لقيت لك الشرح المناسب. افتح الصفحة دي وهتلاقي الحالة الحالية والمتطلبات والورق المطلوب والخطوات واحدة واحدة:';
    }

    return { text: text, results: results, fallback: false, found: found };
  }

  var api = {
    normalize: normalize,
    search: search,
    answer: answer,
    COUNTRY_ALIASES: COUNTRY_ALIASES,
    CONCEPTS: CONCEPTS
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
  global.MazaAssistant = api;

  // ------------------------------------------------------------ browser UI
  if (typeof document === 'undefined') return;

  function init() {
    var root = document.querySelector('[data-maza-assistant]');
    if (!root) return;
    var launcher = root.querySelector('.assistant-launcher');
    var panel = root.querySelector('.assistant-panel');
    var closeButton = root.querySelector('.assistant-close');
    var messages = root.querySelector('.assistant-messages');
    var form = root.querySelector('.assistant-form');
    var input = root.querySelector('.assistant-input');
    var sendButton = root.querySelector('.assistant-send');
    var chips = Array.prototype.slice.call(root.querySelectorAll('[data-assistant-question]'));
    var index = global.MAZA_ASSISTANT_INDEX || [];
    var indexPromise = null;
    var openedOnce = false;
    var busy = false;

    function loadIndex() {
      if (index.length) return Promise.resolve(index);
      if (indexPromise) return indexPromise;
      indexPromise = new Promise(function (resolve) {
        var script = document.createElement('script');
        script.src = '/assets/js/assistant-data.js';
        script.async = true;
        script.onload = function () {
          index = global.MAZA_ASSISTANT_INDEX || [];
          resolve(index);
        };
        script.onerror = function () { resolve(index); };
        document.head.appendChild(script);
      });
      return indexPromise;
    }

    root.querySelectorAll('img').forEach(function (img) {
      img.addEventListener('error', function () { img.classList.add('is-missing'); });
      if (img.complete && img.naturalWidth === 0) img.classList.add('is-missing');
    });

    function scrollMessages() {
      messages.scrollTop = messages.scrollHeight;
    }

    function addMessage(text, who) {
      var row = document.createElement('div');
      row.className = 'assistant-message assistant-message-' + who;
      if (who === 'bot') {
        var avatar = document.createElement('span');
        avatar.className = 'assistant-mini-avatar';
        avatar.setAttribute('aria-hidden', 'true');
        var img = document.createElement('img');
        img.src = '/assets/img/assistant-avatar.png?v=2';
        img.alt = '';
        img.addEventListener('error', function () { img.classList.add('is-missing'); });
        avatar.appendChild(img);
        row.appendChild(avatar);
      }
      var bubble = document.createElement('div');
      bubble.className = 'assistant-bubble';
      bubble.textContent = text;
      row.appendChild(bubble);
      messages.appendChild(row);
      scrollMessages();
      return row;
    }

    function addResultCards(results, useStatus) {
      if (!results.length) return;
      var wrap = document.createElement('div');
      wrap.className = 'assistant-results';
      results.forEach(function (entry) {
        var card = document.createElement('article');
        card.className = 'assistant-result-card';

        var meta = document.createElement('div');
        meta.className = 'assistant-result-meta';
        meta.textContent = [entry.flag, entry.cn, entry.cat].filter(Boolean).join(' · ');
        card.appendChild(meta);

        var title = document.createElement('h3');
        title.textContent = entry.t;
        card.appendChild(title);

        var summary = document.createElement('p');
        summary.textContent = shortText(useStatus && entry.st ? entry.st : entry.s, 190);
        card.appendChild(summary);

        var link = document.createElement('a');
        link.className = 'assistant-result-link';
        link.href = entry.u;
        link.textContent = 'افتح الصفحة ←';
        card.appendChild(link);
        wrap.appendChild(card);
      });
      messages.appendChild(wrap);
      scrollMessages();
    }

    function addFallbackLinks() {
      var wrap = document.createElement('div');
      wrap.className = 'assistant-fallback-links';
      var fb = document.createElement('a');
      fb.href = FACEBOOK_URL;
      fb.target = '_blank';
      fb.rel = 'noopener';
      fb.textContent = '📘 صفحة الفيسبوك';
      var yt = document.createElement('a');
      yt.href = YOUTUBE_URL;
      yt.target = '_blank';
      yt.rel = 'noopener';
      yt.textContent = '▶️ قناة اليوتيوب';
      wrap.appendChild(fb);
      wrap.appendChild(yt);
      messages.appendChild(wrap);
      scrollMessages();
    }

    function ask(question) {
      var clean = String(question || '').trim();
      if (!clean || busy) return;
      busy = true;
      sendButton.disabled = true;
      addMessage(clean, 'user');
      input.value = '';

      var typing = addMessage('ثانية واحدة، بدوّر لك في صفحات الموقع…', 'bot');
      typing.classList.add('is-typing');

      Promise.all([
        loadIndex(),
        new Promise(function (resolve) { window.setTimeout(resolve, 480); })
      ]).then(function () {
        typing.remove();
        var reply = answer(clean, index);
        addMessage(reply.text, 'bot');
        addResultCards(reply.results, reply.found.intents.indexOf('status') !== -1);
        if (reply.fallback) addFallbackLinks();
        busy = false;
        sendButton.disabled = false;
        input.focus();
      });
    }

    function setOpen(open) {
      panel.hidden = !open;
      root.classList.toggle('is-open', open);
      launcher.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) {
        loadIndex();
        if (!openedOnce) {
          openedOnce = true;
          addMessage('أهلاً بيك في ماظا حول العالم 🌍 أنا المساعد الذكي بتاع الموقع. اسألني عن أي دولة أو فيزا، وأنا أوديك للشرح الصح على طول.', 'bot');
        }
        window.setTimeout(function () { input.focus(); }, 60);
      } else {
        launcher.focus();
      }
    }

    launcher.addEventListener('click', function () {
      setOpen(panel.hidden);
    });
    launcher.addEventListener('pointerenter', loadIndex);
    launcher.addEventListener('focus', loadIndex);
    closeButton.addEventListener('click', function () { setOpen(false); });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !panel.hidden) setOpen(false);
    });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      ask(input.value);
    });
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        ask(chip.getAttribute('data-assistant-question') || chip.textContent);
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})(typeof window !== 'undefined' ? window : globalThis);
