/*
 * ماظا حول العالم — smart assistant.
 *
 * This is deliberately NOT an external AI chatbot. It searches the
 * build-time index generated from this site's own verified pages and
 * guides the visitor to the right article, so it cannot invent visa
 * facts. If nothing on the site matches, it points to a curated
 * OFFICIAL external portal (labelled external) with apply steps and
 * warnings — still no invented offers, deadlines or funding. build.py regenerates assets/js/assistant-data.js on every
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
    'uk': ['انجلترا', 'بريطانيا', 'المملكه المتحده', 'بريطاني', 'لندن', 'اسكتلندا', 'اسكوتلندا', 'ويلز', 'ايرلندا الشماليه', 'ادنبره', 'غلاسكو', 'uk', 'england', 'britain', 'united kingdom', 'british', 'scotland', 'scottish', 'wales', 'welsh', 'northern ireland', 'edinburgh', 'glasgow'],
    'germany': ['المانيا', 'الماني', 'المانيه', 'germany', 'german', 'deutschland'],
    'italy': ['ايطاليا', 'ايطالي', 'ايطاليه', 'italy', 'italian'],
    'spain': ['اسبانيا', 'اسباني', 'اسبانيه', 'spain', 'spanish'],
    'netherlands': ['هولندا', 'هولندي', 'هولنديه', 'امستردام', 'netherlands', 'holland', 'dutch'],
    'portugal': ['البرتغال', 'برتغال', 'برتغالي', 'لشبونه', 'portugal', 'portuguese'],
    'slovenia': ['سلوفينيا', 'سلوفيني', 'slovenia', 'slovenian'],
    'slovakia': ['سلوفاكيا', 'سلوفاكي', 'slovakia', 'slovak'],
    'france': ['فرنسا', 'فرنسي', 'فرنسيه', 'باريس', 'france', 'french', 'paris'],
    'switzerland': ['سويسرا', 'سويسري', 'زيورخ', 'جنيف', 'switzerland', 'swiss', 'zurich', 'geneva'],
    'ireland': ['ايرلندا', 'أيرلندا', 'ايرلندي', 'دبلن', 'ireland', 'irish', 'dublin'],
    'sweden': ['السويد', 'سويد', 'سويدي', 'ستوكهولم', 'sweden', 'swedish', 'stockholm'],
    'norway': ['النرويج', 'نرويج', 'نرويجي', 'اوسلو', 'norway', 'norwegian', 'oslo'],
    'denmark': ['الدنمارك', 'دنمارك', 'دنماركي', 'كوبنهاجن', 'denmark', 'danish', 'copenhagen'],
    'finland': ['فنلندا', 'فنلندي', 'هلسنكي', 'finland', 'finnish', 'helsinki'],
    'belgium': ['بلجيكا', 'بلجيكي', 'بروكسل', 'belgium', 'belgian', 'brussels'],
    'austria': ['النمسا', 'نمسا', 'نمساوي', 'فيينا', 'austria', 'austrian', 'vienna', 'elnamsa'],
    'japan': ['اليابان', 'يابان', 'ياباني', 'طوكيو', 'japan', 'japanese', 'tokyo', 'elyaban'],
    'south-korea': ['كوريا الجنوبيه', 'كوريا', 'كوري', 'سيول', 'south korea', 'korea', 'korean', 'seoul'],
    'singapore': ['سنغافوره', 'سنغافورة', 'singapore'],
    'malaysia': ['ماليزيا', 'ماليزي', 'كوالالمبور', 'malaysia', 'malaysian', 'kuala lumpur'],
    'turkey': ['تركيا', 'تركي', 'اسطنبول', 'انقره', 'turkey', 'turkiye', 'turkish', 'istanbul', 'torkya'],
    'uae': ['الامارات', 'امارات', 'دبي', 'ابوظبي', 'uae', 'emirates', 'dubai', 'abu dhabi', 'elemarat'],
    'saudi-arabia': ['السعوديه', 'السعودية', 'سعودي', 'الرياض', 'جده', 'saudi', 'saudi arabia', 'riyadh', 'else3odeya'],
    'qatar': ['قطر', 'قطري', 'الدوحه', 'qatar', 'doha'],
    'kuwait': ['الكويت', 'كويت', 'كويتي', 'kuwait', 'elkwait'],
    'brazil': ['البرازيل', 'برازيل', 'ساو باولو', 'brazil', 'brazilian'],
    'mexico': ['المكسيك', 'مكسيك', 'mexico', 'mexican'],
    'south-africa': ['جنوب افريقيا', 'جنوب أفريقيا', 'south africa', 'cape town', 'كيب تاون'],
    'poland': ['بولندا', 'بولندي', 'وارسو', 'poland', 'polish', 'warsaw'],
    'czechia': ['التشيك', 'تشيك', 'براغ', 'czechia', 'czech', 'prague'],
    'hungary': ['المجر', 'مجري', 'بودابست', 'hungary', 'hungarian', 'budapest'],
    'greece': ['اليونان', 'يونان', 'يوناني', 'اثينا', 'greece', 'greek', 'athens'],
    'croatia': ['كرواتيا', 'كرواتي', 'زغرب', 'croatia', 'croatian', 'zagreb'],
    'bulgaria': ['بلغاريا', 'بلغاري', 'صوفيا', 'bulgaria', 'bulgarian', 'sofia'],
    'lithuania': ['ليتوانيا', 'ليتواني', 'فيلنيوس', 'lithuania', 'lithuanian', 'vilnius'],
    'latvia': ['لاتفيا', 'لاتفي', 'ريغا', 'latvia', 'latvian', 'riga'],
    'estonia': ['استونيا', 'إستونيا', 'استوني', 'تالين', 'estonia', 'estonian', 'tallinn'],
    'iceland': ['ايسلندا', 'أيسلندا', 'ايسلندي', 'ريكيافيك', 'iceland', 'icelandic', 'reykjavik'],
    'luxembourg': ['لوكسمبورج', 'لوكسمبورغ', 'luxembourg'],
    'malta': ['مالطا', 'مالطي', 'malta', 'maltese'],
    'cyprus': ['قبرص', 'قبرصي', 'نيقوسيا', 'cyprus', 'cypriot', 'nicosia'],
    'argentina': ['الارجنتين', 'الأرجنتين', 'ارجنتيني', 'بوينس ايرس', 'argentina', 'buenos aires'],
    'chile': ['تشيلي', 'تشيلي', 'سانتياغو', 'chile', 'chilean', 'santiago'],
    'colombia': ['كولومبيا', 'كولومبي', 'بوغوتا', 'colombia', 'colombian', 'bogota'],
    'thailand': ['تايلاند', 'تايلاندي', 'بانكوك', 'thailand', 'thai', 'bangkok']
  };

  var CONCEPTS = {
    tourist: ['سياحه', 'سياحي', 'زياره', 'زائر', 'زوار', 'اجازه', 'visit', 'visitor', 'tourist', 'tourism'],
    study: ['دراسه', 'طالب', 'طلاب', 'جامعه', 'جامعي', 'ماجستير', 'دكتوراه', 'تعليم', 'لغه', 'study', 'student', 'university', 'college'],
    work: ['شغل', 'عمل', 'وظيفه', 'وظائف', 'مهنه', 'عامل', 'عمال', 'توظيف', 'مهاره', 'مهارات', 'work', 'job', 'jobs', 'worker', 'employment', 'skilled'],
    immigration: ['هجره', 'مهاجر', 'اهاجر', 'اقامه دائمه', 'اقامه', 'استقرار', 'اعيش', 'عيشه', 'انتقل', 'انتقال', 'immigration', 'immigrant', 'migrate', 'migration', 'residency', 'permanent residence', 'move to', 'moving to', 'relocate', 'relocating', 'live in', 'living in', 'settle in'],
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


  // Franco-Arabic (Arabizi): visitors often type Arabic in Latin letters
  // with digits (3=ع, 5=خ, 7=ح, 2=ء, 8=غ, 9=ص). Map common spellings to
  // the Arabic keywords the matcher already understands, then append the
  // translation to the query (original kept, so English still works).
  var FRANCO = {
    // pronouns / question words / fillers
    'ana':'انا','enta':'انت','enty':'انتي','eh':'ايه','eyh':'ايه','eih':'ايه',
    'ezay':'ازاي','ezzay':'ازاي','izzay':'ازاي','emta':'امتى','imta':'امتى',
    'feen':'فين','fen':'فين','leh':'ليه','3ashan':'عشان','ashan':'عشان',
    '3ayez':'عايز','3awez':'عايز','3ayz':'عايز','3awza':'عايزه','3ayza':'عايزه',
    '3awz':'عايز','awz':'عايز','ayez':'عايز','biddi':'بدي','badi':'بدي',
    'fe':'في','fi':'في','men':'من','min':'من','3ala':'على','ala':'على',
    'lel':'ل','w':'و','wa':'و','aw':'او','wala':'ولا','ma3a':'مع','ma3':'مع',
    '3andy':'عندي','3andi':'عندي','andy':'عندي','3omry':'عمري','omry':'عمري',
    'sana':'سنه','senin':'سنين','seneen':'سنين','khebra':'خبره','5ebra':'خبره',
    'a2dam':'اقدم','aqdam':'اقدم','ta2deem':'تقديم','taqdeem':'تقديم',
    'shoroot':'شروط','shorot':'شروط','wra2':'ورق','wara2':'ورق',
    'bekam':'بكام','bikam':'بكام','so2al':'سؤال','soal':'سؤال',
    // concepts
    'shoghl':'شغل','shoghol':'شغل','shughl':'شغل','shogl':'شغل','sheghl':'شغل',
    'wazifa':'وظيفه','wazefah':'وظيفه','wazayef':'وظائف','faras':'فرص',
    'hegra':'هجره','hijra':'هجره','hegrah':'هجره','ahager':'اهاجر','ahajir':'اهاجر',
    'seyaha':'سياحه','siyaha':'سياحه','seyahah':'سياحه','zeyara':'زياره','ziyara':'زياره',
    'derasa':'دراسه','dirasa':'دراسه','derasah':'دراسه','taleb':'طالب','talib':'طالب',
    'gam3a':'جامعه','jam3a':'جامعه','game3a':'جامعه',
    'menha':'منحه','minha':'منحه','men7a':'منحه','menah':'منح','minah':'منح',
    'magester':'ماجستير','magister':'ماجستير','master':'ماجستير','doktorah':'دكتوراه','doctorah':'دكتوراه',
    'safar':'سفر','asafer':'اسافر','asafer':'اسافر','tazkara':'تذكره','tazkera':'تذكره',
    'tazaker':'تذاكر','tayaran':'طيران','re7la':'رحله','rehla':'رحله',
    'ar5as':'ارخص','arkhas':'ارخص','rakhees':'رخيص','ra5ees':'رخيص',
    'a7san':'احسن','ahsan':'احسن','afdal':'افضل','wa2t':'وقت','waqt':'وقت',
    'shahr':'شهر','ghaly':'غالي','ghali':'غالي','asa3ar':'اسعار','as3ar':'اسعار',
    'e2ama':'اقامه','iqama':'اقامه','lam':'لم','shaml':'شمل','gawaz':'جواز',
    'zawag':'زواج','zowag':'زواج','5otoba':'خطوبه','khotoba':'خطوبه',
    'estethmar':'استثمار','istithmar':'استثمار','mashro3':'مشروع',
    'logo2':'لجوء','lojo2':'لجوء','laju2':'لجوء','2or3a':'قرعه','or3a':'قرعه','qor3a':'قرعه',
    'green':'جرين','card':'كارد','shengen':'شنجن','shenghen':'شنجن',
    'tadreeb':'تدريب','tadrib':'تدريب','mawsamy':'موسمي','mawsami':'موسمي',
    '5ereeg':'خريج','khereeg':'خريج','kharig':'خريج',
    // professions
    'nagar':'نجار','naggar':'نجار','najjar':'نجار','negara':'نجاره',
    'mohandes':'مهندس','mohandis':'مهندس','muhandis':'مهندس','mohandsa':'مهندسه',
    'handasa':'هندسه','handasah':'هندسه',
    'momareda':'ممرضه','momarida':'ممرضه','mumarrida':'ممرضه','momared':'ممرض',
    'tamreed':'تمريض','tamrid':'تمريض',
    'tabib':'طبيب','tabeeb':'طبيب','teb':'طب','tibb':'طب',
    'modares':'مدرس','mudarris':'مدرس','mo3alem':'معلم','mualim':'معلم','tadrees':'تدريس',
    'tabakh':'طباخ','taba5':'طباخ','chef':'شيف',
    'sawa2':'سواق','sawe2':'سواق','sayeq':'سائق','sa2eq':'سائق','sha7na':'شاحنه',
    'sabak':'سباك','sabbak':'سباك','laham':'لحام','la7am':'لحام',
    'mozare3':'مزارع','mozarea':'مزارع','zera3a':'زراعه','zira3a':'زراعه','hasad':'حصاد',
    'mohaseb':'محاسب','muhasib':'محاسب','mohasba':'محاسبه',
    'saydaly':'صيدلي','saydali':'صيدلي','saydala':'صيدله','saydaleya':'صيدله',
    'kahraba2y':'كهربائي','kahraba':'كهرباء','kahrabai':'كهربائي',
    'mekaniky':'ميكانيكي','mekanika':'ميكانيكا','mikaniky':'ميكانيكي',
    'mobarmeg':'مبرمج','mubarmij':'مبرمج','barmaga':'برمجه','barmaj':'برمجه',
    'komputer':'كمبيوتر','computer':'كمبيوتر','7aseb':'حاسب',
    'bana2':'بناء','banna':'بناء','moqawlat':'مقاولات','muqawalat':'مقاولات',
    'asnan':'اسنان','3elag':'علاج','tabi3y':'طبيعي','tabi3i':'طبيعي',
    'fondo2':'فندق','fonduq':'فندق','fanade2':'فنادق','deyafa':'ضيافه',
    're3aya':'رعايه','ri3aya':'رعايه','moseneen':'مسنين','musinnin':'مسنين',
    'dahhan':'دهان','dahan':'دهان','naqash':'نقاش','na2ash':'نقاش',
    'tandeef':'تنظيف','tandif':'تنظيف','nazafa':'نظافه',
    '7ares':'حارس','haris':'حارس','amn':'امن',
    'mabee3at':'مبيعات','mabi3at':'مبيعات','taswee2':'تسويق','taswiq':'تسويق',
    'ba7eth':'باحث','bahith':'باحث','ba7s':'بحث','bahs':'بحث',
    'me3mary':'معماري','mi3mari':'معماري','3emara':'عماره','imara':'عماره',
    'baytary':'بيطري','baytari':'بيطري','mo5tabar':'مختبر','mokhtabar':'مختبر',
    'ma3mal':'معمل','ta7aleel':'تحاليل','tahalil':'تحاليل',
    'ashe3a':'اشعه','ashi3a':'اشعه','sonar':'سونار',
    '7adana':'حضانه','hadana':'حضانه','atfal':'اطفال',
    '7ala2':'حلاق','halaq':'حلاق','kuwafer':'كوافير',
    '5ayat':'خياط','khayat':'خياط','5eyata':'خياطه',
    '5abaz':'خباز','khabbaz':'خباز','ma5baz':'مخبز',
    'gazar':'جزار','jazzar':'جزار','sayad':'صياد','sayyad':'صياد','sayd':'صيد',
    'mo7amy':'محامي','muhami':'محامي','qanoon':'قانون','qanun':'قانون',
    'motargem':'مترجم','mutarjim':'مترجم','targama':'ترجمه','tarjama':'ترجمه',
    'mosamem':'مصمم','musammim':'مصمم','tasmeem':'تصميم','tasmim':'تصميم',
    'mosawer':'مصور','musawwir':'مصور','tasweer':'تصوير','taswir':'تصوير',
    'nafsy':'نفسي','nafsi':'نفسي','se7a':'صحه','siha':'صحه',
    'edara':'اداره','idara':'اداره','a3mal':'اعمال','eqtesad':'اقتصاد','iqtisad':'اقتصاد',
    'tamweel':'تمويل','tamwil':'تمويل','taqa':'طاقه','ta2a':'طاقه','betrol':'بترول','naft':'نفط',
    'tayyar':'طيار','tayar':'طيار','bee2a':'بيئه','bi2a':'بيئه','mana5':'مناخ','manakh':'مناخ',
    'kemya':'كيمياء','kimya':'كيمياء','fizya':'فيزياء','a7ya2':'احياء','ahyaa':'احياء',
    'reyadeyat':'رياضيات','riyadiyat':'رياضيات','loghat':'لغات','lughat':'لغات',
    'adab':'ادب','falsafa':'فلسفه','taree5':'تاريخ','tarikh':'تاريخ',
    'madany':'مدني','madani':'مدني','ensha2at':'انشاءات','inshaat':'انشاءات',
    // countries (franco spellings)
    'amreeka':'امريكا','amerika':'امريكا','amerka':'امريكا','amrika':'امريكا',
    'kanada':'كندا','ostralya':'استراليا','ustralya':'استراليا',
    'newzelanda':'نيوزيلندا','nyozelanda':'نيوزيلندا',
    'engeltera':'انجلترا','ingiltera':'انجلترا','britanya':'بريطانيا','london':'لندن',
    'almanya':'المانيا','almania':'المانيا','faransa':'فرنسا','fransa':'فرنسا','barees':'باريس','baris':'باريس',
    'italya':'ايطاليا','etalya':'ايطاليا','espanya':'اسبانيا','isbania':'اسبانيا',
    'holanda':'هولندا','holand':'هولندا','amsterdam':'امستردام',
    'portoghal':'البرتغال','bortoghal':'البرتغال','leshbona':'لشبونه',
    'slovenya':'سلوفينيا','slovakya':'سلوفاكيا','swisra':'سويسرا','suesra':'سويسرا',
    'zurich':'زيورخ','geneva':'جنيف','irlanda':'ايرلندا','dublin':'دبلن',
    'sweed':'السويد','alsweed':'السويد','stockholm':'ستوكهولم',
    'ashtghal':'اشتغل','ashtaghal':'اشتغل','ashtagal':'اشتغل','beshtaghal':'بشتغل','bashtaghal':'بشتغل',
    'badawar':'بدور','badawwar':'بدور','badawer':'بدور','momken':'ممكن','momkin':'ممكن','mumken':'ممكن',
    'delwa2ty':'دلوقتي','delwa2ti':'دلوقتي','dilwa2ty':'دلوقتي','bokra':'بكره','bokrah':'بكره',
    'a7la':'احلى','ahla':'احلى','akbar':'اكبر','aghla':'اغلى','asra3':'اسرع','ashal':'اسهل','a2rab':'اقرب',
    'taklefa':'تكلفه','taklifa':'تكلفه','masareef':'مصاريف','masarif':'مصاريف','floos':'فلوس','feloos':'فلوس','flous':'فلوس',
    'awra2':'اوراق','ora2':'اوراق','mostanadat':'مستندات','mostanad':'مستند','shahada':'شهاده','shehada':'شهاده',
    '5ebra':'خبره','khebrety':'خبرتي','5ebrety':'خبرتي','mehnety':'مهنتي','mehnty':'مهنتي',
    'najaar':'نجار','mohands':'مهندس','mohandess':'مهندس','momarreda':'ممرضه','momarrda':'ممرضه','momarred':'ممرض',
    'modarres':'مدرس','sawaq':'سواق','sabbaak':'سباك','la77am':'لحام','mozara3':'مزارع','mo7aseb':'محاسب',
    'saydalani':'صيدلي','kahraba2i':'كهربائي','mekaniki':'ميكانيكي','mobarmaj':'مبرمج','daahhan':'دهان',
    'elshoghl':'شغل','elhegra':'هجره','elseyaha':'سياحه','elderasa':'دراسه','elmenha':'منحه',
    'shoghly':'شغلي','hegraty':'هجرتي','safary':'سفري','visa':'فيزا','feza':'فيزا','fiza':'فيزا',
    'a2rab':'اقرب','madina':'مدينه','balad':'بلد','dawla':'دوله','dawlah':'دوله','bilaad':'بلاد',
    '3a2ela':'عائله','3ela':'عيله','ahl':'اهل','walday':'والدي','waldty':'والدتي','aboya':'ابويا','ommy':'امي',
    'ezayak':'ازيك','salam':'سلام','shokran':'شكرا','law':'لو','sama7t':'سمحت','please':'لو سمحت',
    'ganob':'جنوب','janoub':'جنوب','afriqya':'افريقيا','afriqia':'افريقيا','southafrica':'جنوب افريقيا',
    'masr':'مصر','kwait':'الكويت','elkwait':'الكويت','yaban':'اليابان','elyaban':'اليابان',
    'emarat':'الامارات','elemarat':'الامارات','torkya':'تركيا','maghreb':'المغرب','elmaghreb':'المغرب',
    'saudia':'السعوديه','qatar':'قطر','ordan':'الاردن','lebnan':'لبنان','sorya':'سوريا','3eraq':'العراق',
    'tonis':'تونس','gazaer':'الجزائر','libya':'ليبيا','sodan':'السودان','yaman':'اليمن',
    // months (franco)
    'yanayer':'يناير','yanayir':'يناير','febrayer':'فبراير','fibrayir':'فبراير',
    'mares':'مارس','maris':'مارس','abrel':'ابريل','abril':'ابريل',
    'mayo':'مايو','yonyo':'يونيو','yunyu':'يونيو','yolyo':'يوليو','yulyu':'يوليو',
    'aghostos':'اغسطس','aghustus':'اغسطس','sebtember':'سبتمبر','sibtambar':'سبتمبر',
    'oktober':'اكتوبر','uktubar':'اكتوبر','november':'نوفمبر','nufambar':'نوفمبر',
    'december':'ديسمبر','disambar':'ديسمبر'
  };

  function expandFranco(query) {
    var raw = String(query == null ? '' : query);
    if (!/[a-z]/i.test(raw)) return raw;
    var extra = [];
    raw.toLowerCase().replace(/[^a-z0-9]+/g, ' ').split(' ').forEach(function (token) {
      if (!token) return;
      var cands = [token,
        token.replace(/^(el|al|lel|bel|wel|fel)/, ''),
        token.replace(/(.)\1+/g, '$1'),
        token.replace(/^(el|al|lel|bel|wel|fel)/, '').replace(/(.)\1+/g, '$1'),
        token.replace(/(y|a|ah|eh)$/, ''),
        token.replace(/2/g, ''), token.replace(/3/g, 'a'), token.replace(/7/g, 'h')];
      for (var i = 0; i < cands.length; i++) {
        if (cands[i] && FRANCO[cands[i]]) { extra.push(FRANCO[cands[i]]); return; }
      }
      if (/^\d+$/.test(token)) extra.push(token);
    });
    return extra.length ? raw + ' ' + extra.join(' ') : raw;
  }


  var OUTSIDE_COUNTRIES = {
    'البحرين':'البحرين','bahrain':'البحرين','oman':'عُمان',
    'مصر':'مصر','egypt':'مصر','masr':'مصر','المغرب':'المغرب','morocco':'المغرب','maghreb':'المغرب','elmaghreb':'المغرب',
    'تونس':'تونس','tunisia':'تونس','الجزائر':'الجزائر','algeria':'الجزائر','ليبيا':'ليبيا','libya':'ليبيا',
    'الاردن':'الأردن','jordan':'الأردن','لبنان':'لبنان','lebanon':'لبنان','سوريا':'سوريا','syria':'سوريا',
    'العراق':'العراق','iraq':'العراق','اليمن':'اليمن','yemen':'اليمن','السودان':'السودان','sudan':'السودان',
    'الصين':'الصين','china':'الصين','الهند':'الهند','india':'الهند','باكستان':'باكستان','pakistan':'باكستان',
    'روسيا':'روسيا','russia':'روسيا','اوكرانيا':'أوكرانيا','ukraine':'أوكرانيا',
    'رومانيا':'رومانيا','romania':'رومانيا',
    'صربيا':'صربيا','serbia':'صربيا',
    
    'نيجيريا':'نيجيريا','nigeria':'نيجيريا',
    'كينيا':'كينيا','kenya':'كينيا','اثيوبيا':'إثيوبيا','ethiopia':'إثيوبيا','زامبيا':'زامبيا','zambia':'زامبيا',
    'مدغشقر':'مدغشقر','madagascar':'مدغشقر','اندونيسيا':'إندونيسيا','indonesia':'إندونيسيا','الفلبين':'الفلبين','philippines':'الفلبين','فيتنام':'فيتنام','vietnam':'فيتنام',
    'ايران':'إيران','iran':'إيران','افغانستان':'أفغانستان','afghanistan':'أفغانستان'
  };
  function detectOutsideCountry(normalizedQuery, rawQuery) {
    var keys = Object.keys(OUTSIDE_COUNTRIES).sort(function(a,b){return b.length-a.length;});
    for (var i=0;i<keys.length;i++) {
      var k = normalize(keys[i]);
      if (!hasPhrase(normalizedQuery, k) && !hasPhrase(normalize(rawQuery), k)) continue;
      // Origin mention («انا من مصر عايز شغل») is not asking ABOUT that country.
      if ((hasPhrase(normalizedQuery, 'من ' + k) || hasPhrase(normalizedQuery, 'men ' + k) || hasPhrase(normalizedQuery, 'min ' + k)) &&
          !hasPhrase(normalizedQuery, 'في ' + k) && !hasPhrase(normalizedQuery, 'ل ' + k) &&
          !hasPhrase(normalizedQuery, 'fe ' + k) && !hasPhrase(normalizedQuery, 'le ' + k)) continue;
      return OUTSIDE_COUNTRIES[keys[i]];
    }
    return '';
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
    query = expandFranco(query);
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


  // Profession/field synonyms (Arabic + English). The assistant matches
  // the visitor's own profession against the site's real job/scholarship
  // pages only — it never invents an opening.
  var PROFESSIONS = {
    carpenter: ['نجار', 'نجاره', 'نجارين', 'carpenter', 'carpentry', 'joiner'],
    nurse: ['ممرض', 'ممرضه', 'تمريض', 'nurse', 'nursing'],
    doctor: ['طبيب', 'دكتور', 'طب', 'اطباء', 'doctor', 'physician', 'medical doctor'],
    engineer: ['مهندس', 'مهندسه', 'هندسه', 'engineer', 'engineering'],
    civil: ['مدني', 'انشاءات', 'civil engineer'],
    electrical: ['كهرباء', 'كهربائي', 'electrical', 'electrician'],
    mechanical: ['ميكانيكا', 'ميكانيكي', 'mechanical', 'mechanic'],
    software: ['برمجه', 'مبرمج', 'برمجيات', 'سوفتوير', 'software', 'programmer', 'developer', 'devops'],
    it: ['تقنيه معلومات', 'علوم حاسب', 'حاسب', 'كمبيوتر', 'ذكاء اصطناعي', 'بيانات', 'computer science', 'data', 'ai'],
    teacher: ['مدرس', 'مدرسه', 'معلم', 'معلمه', 'تدريس', 'teacher', 'teaching', 'lecturer', 'محاضر'],
    chef: ['طباخ', 'شيف', 'طهي', 'مطبخ', 'chef', 'cook', 'cooking'],
    driver: ['سواق', 'سائق', 'قياده', 'شاحنه', 'شاحنات', 'driver', 'truck', 'trucker'],
    plumber: ['سباك', 'سباكه', 'plumber', 'plumbing'],
    welder: ['لحام', 'لحامه', 'welder', 'welding'],
    farmer: ['مزارع', 'زراعه', 'زراعي', 'حصاد', 'farmer', 'agriculture', 'farm', 'harvest'],
    construction: ['بناء', 'عامل بناء', 'مقاولات', 'construction', 'builder'],
    accountant: ['محاسب', 'محاسبه', 'accountant', 'accounting'],
    pharmacist: ['صيدلي', 'صيدله', 'pharmacist', 'pharmacy'],
    dentist: ['اسنان', 'طبيب اسنان', 'dentist', 'dental'],
    physio: ['علاج طبيعي', 'physiotherapist', 'physiotherapy'],
    hospitality: ['فندق', 'فنادق', 'ضيافه', 'سياحه وفنادق', 'hospitality', 'hotel'],
    caregiver: ['رعايه', 'مسنين', 'مقدم رعايه', 'caregiver', 'care worker', 'healthcare assistant'],
    painter: ['دهان', 'دهانات', 'نقاش', 'painter', 'painting'],
    cleaner: ['تنظيف', 'تنضيف', 'عامل نظافه', 'cleaner', 'cleaning', 'housekeeping'],
    security: ['امن', 'حارس', 'security', 'guard'],
    sales: ['مبيعات', 'بائع', 'sales'],
    marketing: ['تسويق', 'marketing'],
    researcher: ['باحث', 'بحث', 'دكتوراه', 'researcher', 'research', 'phd', 'postdoc'],
    architect: ['معماري', 'عماره', 'architect', 'architecture'],
    veterinarian: ['بيطري', 'veterinarian', 'vet'],
    laboratory: ['مختبر', 'معمل', 'تحاليل', 'laboratory', 'lab'],
    radiology: ['اشعه', 'موجات فوق صوتيه', 'سونار', 'radiology', 'ultrasound', 'sonographer'],
    childcare: ['حضانه', 'رعايه اطفال', 'childcare', 'kindergarten'],
    hairdresser: ['حلاق', 'كوافير', 'hairdresser', 'barber'],
    tailor: ['خياط', 'خياطه', 'tailor'],
    baker: ['خباز', 'مخبز', 'baker', 'bakery'],
    butcher: ['جزار', 'butcher'],
    fisherman: ['صياد', 'صيد', 'fisherman', 'fishing'],
    lawyer: ['محامي', 'قانون', 'lawyer', 'law', 'legal'],
    translator: ['مترجم', 'ترجمه', 'translator', 'translation'],
    designer: ['مصمم', 'تصميم', 'designer', 'design'],
    photographer: ['مصور', 'تصوير', 'photographer'],
    social: ['اخصائي اجتماعي', 'خدمه اجتماعيه', 'social worker'],
    psychology: ['نفسي', 'صحه نفسيه', 'psychologist', 'psychology', 'mental health'],
    business: ['اداره اعمال', 'اداره', 'بيزنس', 'business', 'management', 'mba'],
    economics: ['اقتصاد', 'economics', 'finance', 'تمويل', 'بنوك'],
    energy: ['طاقه', 'بترول', 'نفط', 'غاز', 'energy', 'oil', 'petroleum'],
    aviation: ['طيران', 'طيار', 'aviation', 'pilot'],
    environment: ['بيئه', 'مناخ', 'environment', 'climate'],
    chemistry: ['كيمياء', 'كيميائي', 'chemistry', 'chemical'],
    physics: ['فيزياء', 'physics'],
    biology: ['احياء', 'بيولوجي', 'biology', 'genomics', 'جينوم'],
    mathematics: ['رياضيات', 'mathematics', 'math'],
    language: ['لغات', 'ادب', 'فلسفه', 'تاريخ', 'languages', 'literature', 'philosophy', 'history']
  };

  var JOB_INTENT = ['شغل', 'وظيفه', 'وظائف', 'فرصه عمل', 'فرص عمل', 'اشتغل', 'بشتغل', 'مهنتي', 'مهنه', 'خبره', 'خبرتي', 'بدور علي شغل', 'عاوز اشتغل', 'عاوزه اشتغل', 'job', 'jobs', 'work', 'career', 'profession'];
  var SCHOLARSHIP_INTENT = ['منحه', 'منح', 'scholarship', 'scholarships', 'تمويل دراسه', 'دراسه مموله', 'ماجستير ممول', 'دكتوراه مموله'];

  function detectProfessions(normalizedQuery) {
    return detectFromMap(normalizedQuery, PROFESSIONS);
  }

  // Recommend real site pages: kind jobs/scholarships detail pages only.
  // Country named -> filter to it; none named -> best matches anywhere.
  function recommend(query, index, section) {
    query = expandFranco(query);
    var normalizedQuery = normalize(query);
    var countries = detectCountries(normalizedQuery);
    var professions = detectProfessions(normalizedQuery);
    var terms = [];
    professions.forEach(function (p) {
      PROFESSIONS[p].forEach(function (t) { terms.push(normalize(t)); });
    });
    var queryTokens = tokens(query, false);

    var scored = (index || []).map(prepareEntry).filter(function (entry) {
      return entry.kind === section && entry.u.indexOf('/' + section + '/') === 0 && entry.u.split('/').length > 3;
    }).map(function (entry) {
      var score = 0;
      var exact = false;
      var titleField = normalize([entry.t, entry.field || ''].join(' '));
      terms.forEach(function (term) {
        // STRICT: profession must appear in title/field, not just body text.
        if (hasPhrase(titleField, term) ||
            (term.length >= 4 && titleField.indexOf(term) !== -1)) { score += 60; exact = true; }
      });
      score += overlapScore(queryTokens, entry._titleTokens, 10, 40);
      if (!professions.length) score += 50;
      if (entry.pay) score += 4;
      return { entry: entry, score: score, exact: exact };
    }).sort(function (a, b) { return b.score - a.score; });
    var strong = professions.length ? scored.filter(function (i){return i.exact;}) : scored.filter(function (item) { return item.score >= 40; });

    var inCountry = countries.length
      ? strong.filter(function (i) { return countries.indexOf(i.entry.c) !== -1; })
      : strong;
    return {
      countries: countries, professions: professions,
      results: inCountry.slice(0, 4).map(function (i) { return i.entry; }),
      elsewhere: !inCountry.length
        ? (function () {
            var rel = scored.filter(function (i) {
              return i.exact &&
                (!countries.length || countries.indexOf(i.entry.c) === -1);
            }).slice(0, 3).map(function (i) { return i.entry; });
            return rel;
          })() : []
    };
  }


  var MONTHS = {
    1: ['يناير', 'january', 'jan'], 2: ['فبراير', 'february', 'feb'],
    3: ['مارس', 'march', 'mar'], 4: ['ابريل', 'april', 'apr'],
    5: ['مايو', 'may'], 6: ['يونيو', 'يونيه', 'june', 'jun'],
    7: ['يوليو', 'يوليه', 'july', 'jul'], 8: ['اغسطس', 'august', 'aug'],
    9: ['سبتمبر', 'september', 'sep', 'sept'], 10: ['اكتوبر', 'october', 'oct'],
    11: ['نوفمبر', 'november', 'nov'], 12: ['ديسمبر', 'december', 'dec']
  };
  var MONTH_NAMES = ['', 'يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
    'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'];

  function detectMonth(normalizedQuery) {
    var found = 0;
    Object.keys(MONTHS).forEach(function (m) {
      if (MONTHS[m].some(function (t) { return hasPhrase(normalizedQuery, t); })) {
        found = Number(m);
      }
    });
    return found;
  }

  function detectAge(normalizedQuery) {
    var match = normalizedQuery.match(/(?:عمري|عندي|سنّي|سني|age)\s*(\d{1,2})/) ||
      normalizedQuery.match(/(\d{1,2})\s*(?:سنه|سنوات|عام|years old)/);
    if (!match) return 0;
    var age = Number(match[1]);
    return age >= 10 && age <= 80 ? age : 0;
  }

  // General seasonal guidance only — never an exact fare. Exact prices
  // come from the live search on /flights/.
  function travelAdvice(query, index) {
    query = expandFranco(query);
    var normalizedQuery = normalize(query);
    var countries = detectCountries(normalizedQuery);
    var month = detectMonth(normalizedQuery);
    var southern = countries.some(function (c) {
      return c === 'australia' || c === 'new-zealand';
    });
    var parts = [];
    if (month) {
      var peak = [6, 7, 8, 12].indexOf(month) !== -1;
      var cheap = [1, 2, 9, 10, 11].indexOf(month) !== -1;
      if (southern) { peak = [12, 1, 2].indexOf(month) !== -1; cheap = [6, 7, 8].indexOf(month) !== -1; }
      parts.push('شهر ' + MONTH_NAMES[month] + (peak
        ? ' غالبًا من أغلى الشهور للسفر (موسم ذروة وإجازات)، فالأسعار بتكون أعلى من المعتاد.'
        : cheap
          ? ' غالبًا من الشهور الأرخص للسفر لأنه بره موسم الذروة، ففرصتك في سعر كويس أعلى.'
          : ' شهر متوسط في الأسعار عادةً، لا ذروة ولا أرخص حاجة.'));
    }
    parts.push(southern
      ? 'خد بالك إن أستراليا ونيوزيلندا فصولهم معكوسة: صيفهم في ديسمبر ويناير وهو الذروة والأغلى، وشتاهم من يونيو لأغسطس أرخص عادةً.'
      : 'بشكل عام أرخص فترات السفر لأوروبا وأمريكا وكندا بتكون منتصف يناير لفبراير، وسبتمبر لنوفمبر (بره إجازات المدارس)، وأغلى فترات هي الصيف من يونيو لأغسطس وحوالين الكريسماس وراس السنة وعيد الفصح، وكمان مواسم الأعياد للوجهات العربية.');
    parts.push('نصايح بتفرق فعلًا: سافر وسط الأسبوع (التلات والأربع أرخص غالبًا من الجمعة والحد)، احجز الدولي قبلها بـ6 لـ8 أسابيع تقريبًا، وخليك مرن يوم أو اتنين حوالين معادك وقارن مطارات قريبة.');
    parts.push('دي إرشادات موسمية عامة مش أسعار مضمونة، والأسعار بتتغير كل يوم حسب شركة الطيران والمقاعد. ادخل صفحة حجز الطيران ودور بتواريخك بالظبط عشان تشوف السعر الحقيقي وتقارن:');
    var flights = (index || []).filter(function (e) { return e.u === '/flights/'; });
    return {
      text: parts.join(' '), results: flights, fallback: !flights.length,
      found: { intents: ['travel-time'], countries: countries, concepts: [] }
    };
  }


  // ------------------------------------------------ external official sources
  // Mohamed 2026-12-09: if the answer is NOT on our site, do not stop at
  // "not found" — point the visitor to the OFFICIAL external portal for
  // that country/topic, clearly labelled external, with how-to-apply
  // steps and warnings. Client-side curated list only: no live search,
  // no invented scholarship/job/deadline. Links are official government
  // (or official national agency) portals, mostly at domain level so a
  // moved inner page cannot turn into a dead deep link. The visitor
  // searches inside the portal for their profession/programme and reads
  // eligibility/deadline/fees on the official page itself.
  // [portal name in Arabic, official URL] per topic: imm / jobs / study.
  var EXTERNAL_SOURCES = {
    'usa': {name:'أمريكا', imm:['USCIS — الهجرة الأمريكية الرسمية','https://www.uscis.gov/'], jobs:['USAJOBS — وظائف الحكومة الأمريكية الرسمية','https://www.usajobs.gov/'], study:['EducationUSA — الدراسة في أمريكا رسميًا','https://educationusa.state.gov/']},
    'canada': {name:'كندا', imm:['IRCC — الهجرة الكندية الرسمية','https://www.canada.ca/en/immigration-refugees-citizenship.html'], jobs:['Job Bank — بنك الوظائف الكندي الرسمي','https://www.jobbank.gc.ca/'], study:['EduCanada — الدراسة في كندا رسميًا','https://www.educanada.ca/']},
    'australia': {name:'أستراليا', imm:['Home Affairs — الهجرة الأسترالية الرسمية','https://immi.homeaffairs.gov.au/'], jobs:['Workforce Australia — التوظيف الرسمي','https://www.workforceaustralia.gov.au/'], study:['Study Australia — الدراسة في أستراليا رسميًا','https://www.studyaustralia.gov.au/']},
    'new-zealand': {name:'نيوزيلندا', imm:['Immigration NZ الرسمية','https://www.immigration.govt.nz/'], jobs:['Careers NZ الرسمية','https://www.careers.govt.nz/'], study:['Education NZ الرسمية','https://www.enz.govt.nz/']},
    'uk': {name:'إنجلترا والمملكة المتحدة', imm:['GOV.UK — الفيز والهجرة الرسمية','https://www.gov.uk/browse/visas-immigration'], jobs:['Find a Job — وظائف الحكومة البريطانية','https://findajob.dwp.gov.uk/'], study:['Study UK — المجلس الثقافي البريطاني','https://study-uk.britishcouncil.org/']},
    'germany': {name:'ألمانيا', imm:['Make it in Germany — البوابة الحكومية','https://www.make-it-in-germany.com/en/'], jobs:['وكالة التوظيف الاتحادية الألمانية','https://www.arbeitsagentur.de/en'], study:['DAAD — منح ودراسة ألمانيا رسميًا','https://www.daad.de/en/']},
    'italy': {name:'إيطاليا', imm:['Visto per Italia — الخارجية الإيطالية','https://vistoperitalia.esteri.it/'], jobs:['وزارة العمل الإيطالية الرسمية','https://www.lavoro.gov.it/'], study:['Study in Italy — الخارجية الإيطالية','https://studyinitaly.esteri.it/']},
    'spain': {name:'إسبانيا', imm:['الخارجية الإسبانية — الفيز الرسمية','https://www.exteriores.gob.es/'], jobs:['SEPE — خدمة التوظيف الإسبانية الرسمية','https://www.sepe.es/'], study:['وزارة الجامعات الإسبانية الرسمية','https://www.universidad.gob.es/']},
    'netherlands': {name:'هولندا', imm:['IND — الهجرة الهولندية الرسمية','https://ind.nl/en'], jobs:['Werk.nl — التوظيف الرسمي الهولندي','https://www.werk.nl/'], study:['Study in NL الرسمية','https://www.studyinnl.org/']},
    'portugal': {name:'البرتغال', imm:['AIMA — الهجرة البرتغالية الرسمية','https://aima.gov.pt/'], jobs:['IEFP — التوظيف الرسمي البرتغالي','https://www.iefp.pt/'], study:['DGES — التعليم العالي البرتغالي الرسمي','https://www.dges.gov.pt/']},
    'slovenia': {name:'سلوفينيا', imm:['GOV.SI — بوابة الحكومة السلوفينية','https://www.gov.si/en/'], jobs:['خدمة التوظيف السلوفينية الرسمية','https://www.ess.gov.si/'], study:['Study in Slovenia الرسمية','https://studyinslovenia.si/']},
    'slovakia': {name:'سلوفاكيا', imm:['وزارة الداخلية السلوفاكية — الهجرة','https://www.minv.sk/'], jobs:['مكتب العمل السلوفاكي الرسمي','https://www.upsvr.gov.sk/'], study:['Study in Slovakia الرسمية','https://www.studyinslovakia.sk/']},
    'france': {name:'فرنسا', imm:['France-Visas — الفيز الفرنسية الرسمية','https://france-visas.gouv.fr/en/'], jobs:['France Travail — التوظيف الرسمي الفرنسي','https://www.francetravail.fr/'], study:['Campus France — الدراسة والمنح رسميًا','https://www.campusfrance.org/en']},
    'switzerland': {name:'سويسرا', imm:['SEM — الهجرة السويسرية الرسمية','https://www.sem.admin.ch/'], jobs:['Job-Room — التوظيف الرسمي السويسري','https://www.job-room.ch/'], study:['swissuniversities الرسمية','https://www.swissuniversities.ch/en/']},
    'ireland': {name:'أيرلندا', imm:['Irish Immigration الرسمية','https://www.irishimmigration.ie/'], jobs:['JobsIreland الرسمية','https://jobsireland.ie/'], study:['Education in Ireland الرسمية','https://www.educationinireland.com/']},
    'sweden': {name:'السويد', imm:['Migrationsverket — الهجرة السويدية','https://www.migrationsverket.se/English.html'], jobs:['Arbetsförmedlingen — التوظيف الرسمي السويدي','https://arbetsformedlingen.se/'], study:['Study in Sweden الرسمية','https://studyinsweden.se/']},
    'norway': {name:'النرويج', imm:['UDI — الهجرة النرويجية الرسمية','https://www.udi.no/en/'], jobs:['NAV Arbeidsplassen — التوظيف الرسمي النرويجي','https://arbeidsplassen.nav.no/'], study:['HKDIR — التعليم العالي النرويجي الرسمي','https://hkdir.no/']},
    'denmark': {name:'الدنمارك', imm:['New to Denmark — الهجرة الرسمية','https://www.nyidanmark.dk/en-GB'], jobs:['Work in Denmark الرسمية','https://www.workindenmark.dk/'], study:['Study in Denmark الرسمية','https://studyindenmark.dk/']},
    'finland': {name:'فنلندا', imm:['Migri — الهجرة الفنلندية الرسمية','https://migri.fi/en/home'], jobs:['Job Market Finland الرسمية','https://tyomarkkinatori.fi/en'], study:['Study in Finland الرسمية','https://www.studyinfinland.fi/']},
    'belgium': {name:'بلجيكا', imm:['مكتب الأجانب البلجيكي الرسمي','https://dofi.ibz.be/en'], jobs:['EURES — وظائف أوروبا الرسمية','https://eures.europa.eu/index_en'], study:['Study in Belgium الرسمية','https://www.studyinbelgium.be/']},
    'austria': {name:'النمسا', imm:['Migration.gv.at — الهجرة النمساوية الرسمية','https://www.migration.gv.at/en/'], jobs:['AMS — خدمة التوظيف النمساوية الرسمية','https://www.ams.at/'], study:['Study in Austria الرسمية','https://studyinaustria.at/en/']},
    'japan': {name:'اليابان', imm:['وكالة خدمات الهجرة اليابانية ISA','https://www.moj.go.jp/isa/index.html'], jobs:['Hello Work — التوظيف الرسمي الياباني','https://www.hellowork.mhlw.go.jp/'], study:['Study in Japan — منحة MEXT والحكومة','https://www.studyinjapan.go.jp/en/']},
    'south-korea': {name:'كوريا الجنوبية', imm:['Hi Korea — الهجرة الكورية الرسمية','https://www.hikorea.go.kr/'], jobs:['Work24 — التوظيف الرسمي الكوري','https://www.work24.go.kr/'], study:['Study in Korea — منحة GKS والحكومة','https://www.studyinkorea.go.kr/']},
    'singapore': {name:'سنغافورة', imm:['ICA — الهجرة السنغافورية الرسمية','https://www.ica.gov.sg/'], jobs:['MyCareersFuture — التوظيف الرسمي','https://www.mycareersfuture.gov.sg/'], study:['وزارة التعليم السنغافورية الرسمية','https://www.moe.gov.sg/']},
    'malaysia': {name:'ماليزيا', imm:['الهجرة الماليزية الرسمية','https://www.imi.gov.my/'], jobs:['MYFutureJobs — التوظيف الرسمي الماليزي','https://www.myfuturejobs.gov.my/'], study:['Education Malaysia الرسمية','https://educationmalaysia.gov.my/']},
    'turkey': {name:'تركيا', imm:['إدارة الهجرة التركية الرسمية','https://www.goc.gov.tr/'], jobs:['İŞKUR — التوظيف الرسمي التركي','https://www.iskur.gov.tr/'], study:['Türkiye Bursları — المنح التركية الرسمية','https://www.turkiyeburslari.gov.tr/']},
    'uae': {name:'الإمارات', imm:['ICP — الهوية والجنسية الإماراتية','https://icp.gov.ae/'], jobs:['وزارة الموارد البشرية الإماراتية','https://www.mohre.gov.ae/'], study:['وزارة التربية والتعليم الإماراتية','https://www.moe.gov.ae/']},
    'saudi-arabia': {name:'السعودية', imm:['وزارة الداخلية السعودية الرسمية','https://www.moi.gov.sa/'], jobs:['جدارات — التوظيف الرسمي السعودي','https://jadarat.sa/'], study:['ادرس في السعودية الرسمية','https://studyinsaudi.gov.sa/']},
    'qatar': {name:'قطر', imm:['وزارة الداخلية القطرية الرسمية','https://www.moi.gov.qa/'], jobs:['وزارة الداخلية القطرية — خدمات العمل','https://www.moi.gov.qa/'], study:['جامعة قطر — المنح الرسمية','https://www.qu.edu.qa/']},
    'kuwait': {name:'الكويت', imm:['وزارة الداخلية الكويتية الرسمية','https://www.moi.gov.kw/'], jobs:['الهيئة العامة للقوى العاملة الكويتية','https://www.manpower.gov.kw/'], study:['وزارة التعليم العالي الكويتية','https://www.mohe.edu.kw/']},
    'brazil': {name:'البرازيل', imm:['الخارجية البرازيلية — الفيز الرسمية','https://www.gov.br/mre/en'], jobs:['Emprega Brasil — التوظيف الرسمي','https://empregabrasil.mte.gov.br/'], study:['وزارة التعليم البرازيلية الرسمية','https://www.gov.br/mec/en']},
    'mexico': {name:'المكسيك', imm:['المعهد الوطني للهجرة المكسيكي','https://www.gob.mx/inm'], jobs:['Portal del Empleo — التوظيف الرسمي المكسيكي','https://www.empleo.gob.mx/'], study:['AMEXCID — منح المكسيك الرسمية','https://www.gob.mx/amexcid']},
    'south-africa': {name:'جنوب أفريقيا', imm:['DHA — الشؤون الداخلية لجنوب أفريقيا','https://www.dha.gov.za/'], jobs:['ESSA — خدمة التوظيف الرسمية لجنوب أفريقيا','https://essa.labour.gov.za/'], study:['وزارة التعليم العالي لجنوب أفريقيا','https://www.dhet.gov.za/']},
    'poland': {name:'بولندا', imm:['مكتب الأجانب البولندي الرسمي','https://www.gov.pl/web/udsc'], jobs:['Praca.gov.pl — التوظيف الرسمي البولندي','https://praca.gov.pl/'], study:['NAWA — منح بولندا الرسمية','https://nawa.gov.pl/en/']},
    'czechia': {name:'التشيك', imm:['بوابة الهجرة التشيكية الرسمية','https://ipc.gov.cz/en/'], jobs:['مكتب العمل التشيكي الرسمي','https://www.uradprace.cz/'], study:['Study in Czechia الرسمية','https://www.studyin.cz/']},
    'hungary': {name:'المجر', imm:['المديرية الوطنية للشرطة الأجانب المجرية','https://oif.gov.hu/index.php?lang=en'], jobs:['EURES — وظائف أوروبا الرسمية','https://eures.europa.eu/index_en'], study:['Stipendium Hungaricum — منح المجر الرسمية','https://stipendiumhungaricum.hu/']},
    'greece': {name:'اليونان', imm:['وزارة الهجرة اليونانية الرسمية','https://migration.gov.gr/en/'], jobs:['DYPA — التوظيف الرسمي اليوناني','https://www.dypa.gov.gr/'], study:['Study in Greece الرسمية','https://studyingreece.edu.gr/']},
    'croatia': {name:'كرواتيا', imm:['وزارة الداخلية الكرواتية الرسمية','https://mup.gov.hr/en'], jobs:['HZZ — خدمة التوظيف الكرواتية الرسمية','https://www.hzz.hr/'], study:['Study in Croatia الرسمية','https://www.studyincroatia.hr/']},
    'bulgaria': {name:'بلغاريا', imm:['وزارة الداخلية البلغارية — الهجرة','https://www.mvr.bg/en/'], jobs:['وكالة التوظيف البلغارية الرسمية','https://www.az.government.bg/en/'], study:['وزارة التعليم البلغارية الرسمية','https://mon.bg/en/']},
    'lithuania': {name:'ليتوانيا', imm:['إدارة الهجرة الليتوانية الرسمية','https://migracija.lrv.lt/en/'], jobs:['خدمة التوظيف الليتوانية الرسمية','https://uzt.lt/en/'], study:['Study in Lithuania الرسمية','https://studyin.lt/']},
    'latvia': {name:'لاتفيا', imm:['مكتب الجنسية والهجرة اللاتفي','https://www.pmlp.gov.lv/en'], jobs:['وكالة التوظيف اللاتفية الرسمية','https://www.nva.gov.lv/en'], study:['Study in Latvia الرسمية','https://www.studyinlatvia.lv/']},
    'estonia': {name:'إستونيا', imm:['الشرطة وحرس الحدود الإستونية','https://www.politsei.ee/en'], jobs:['صندوق التأمين ضد البطالة الإستوني','https://www.tootukassa.ee/en'], study:['Study in Estonia الرسمية','https://studyinestonia.ee/']},
    'iceland': {name:'أيسلندا', imm:['مديرية الهجرة الأيسلندية الرسمية','https://utl.is/index.php/en'], jobs:['مديرية العمل الأيسلندية الرسمية','https://vinnumalastofnun.is/en'], study:['Rannís — البحث والمنح الأيسلندية','https://www.rannis.is/']},
    'luxembourg': {name:'لوكسمبورج', imm:['Guichet.lu — بوابة لوكسمبورج الرسمية','https://guichet.public.lu/en.html'], jobs:['ADEM — التوظيف الرسمي في لوكسمبورج','https://adem.public.lu/en.html'], study:['جامعة لوكسمبورج الرسمية','https://www.uni.lu/en/']},
    'malta': {name:'مالطا', imm:['Identità Malta الرسمية','https://identita.gov.mt/'], jobs:['Jobsplus — التوظيف الرسمي المالطي','https://jobsplus.gov.mt/'], study:['جامعة مالطا الرسمية','https://www.um.edu.mt/']},
    'cyprus': {name:'قبرص', imm:['بوابة حكومة قبرص الرسمية','https://www.gov.cy/en/'], jobs:['خدمة التوظيف العامة القبرصية','https://www.pescps.dl.mlsi.gov.cy/'], study:['وزارة التعليم القبرصية الرسمية','https://www.moec.gov.cy/en/']},
    'argentina': {name:'الأرجنتين', imm:['الهجرة الأرجنتينية الرسمية','https://www.argentina.gob.ar/migraciones'], jobs:['Portal Empleo — التوظيف الرسمي الأرجنتيني','https://www.portalempleo.gob.ar/'], study:['وزارة التعليم الأرجنتينية الرسمية','https://www.argentina.gob.ar/educacion']},
    'chile': {name:'تشيلي', imm:['خدمة الهجرة التشيلية الرسمية','https://serviciomigraciones.cl/en/'], jobs:['BNE — بورصة التوظيف التشيلية الرسمية','https://www.bne.cl/'], study:['وكالة التعاون التشيلية AGCID','https://www.agci.cl/']},
    'colombia': {name:'كولومبيا', imm:['الخارجية الكولومبية — الفيز الرسمية','https://www.cancilleria.gov.co/en'], jobs:['خدمة التوظيف العامة الكولومبية','https://www.buscadordeempleo.gov.co/'], study:['ICETEX — منح كولومبيا الرسمية','https://web.icetex.gov.co/']},
    'thailand': {name:'تايلاند', imm:['الهجرة التايلاندية الرسمية','https://www.immigration.go.th/en/'], jobs:['إدارة التوظيف التايلاندية الرسمية','https://www.doe.go.th/en'], study:['وزارة التعليم العالي التايلاندية','https://www.mhesi.go.th/']}
  };
  var EU_SLUGS = {'germany':1,'italy':1,'spain':1,'netherlands':1,'portugal':1,'slovenia':1,'slovakia':1,'france':1,'ireland':1,'sweden':1,'denmark':1,'finland':1,'belgium':1,'austria':1,'poland':1,'czechia':1,'hungary':1,'greece':1,'croatia':1,'bulgaria':1,'lithuania':1,'latvia':1,'estonia':1,'luxembourg':1,'malta':1,'cyprus':1};
  var EXTERNAL_STEPS = {
    jobs: ['افتح اللينك الرسمي ودور جواه باسم مهنتك بالإنجليزي أو لغة البلد، واقرأ الإعلان كامل: المرتب، آخر معاد، وهل صاحب الشغل بيدعم تصريح الشغل ولا لأ.',
           'قدم من نفس الموقع الرسمي أو رابط صاحب الشغل اللي فيه، واسأل كتابة عن المرتب ودعم الفيزا قبل ما توافق على أي حاجة.'],
    study: ['افتح اللينك الرسمي ودور جواه على المنح والبرامج في مجالك، واقرأ بنفسك: نسبة التمويل بتغطي إيه بالظبط، الشروط، السن لو موجود، وآخر معاد.',
            'قدم من نفس الموقع الرسمي قبل آخر معاد، وجهز شهاداتك وترجمتها وخطاب الدافع بدري.'],
    imm: ['افتح اللينك الرسمي واختار نوع الفيزا اللي يناسب حالتك، واقرأ الشروط والورق والرسوم من الصفحة الرسمية نفسها لأنها بتتغير.',
          'قدم من القناة الرسمية اللي الموقع بيقول عليها بس، واحتفظ برقم طلبك وإيصالاتك.']
  };
  var EXTERNAL_WARN = 'خد بالك: ده مصدر خارجي رسمي مش صفحة من موقعنا، وإحنا ما نقدرش نضمن قبولك أو إن الفرصة لسه مفتوحة — اتأكد من الشروط وآخر معاد على الموقع الرسمي نفسه قبل التقديم. ماتدفعش فلوس توظيف أو تقديم لأي وسيط يعدك بقبول مضمون، واتأكد إن عنوان الموقع هو نفس الدومين الرسمي اللي في اللينك. إحنا مش محامين ولا مستشارين هجرة، بنوصلك للمصدر الرسمي بس.';
  function externalTopicFor(concepts, section) {
    if (section === 'scholarships') return 'study';
    if (section === 'jobs') return 'jobs';
    if (!concepts) return 'imm';
    if (concepts.indexOf('study') !== -1) return 'study';
    if (concepts.indexOf('work') !== -1) return 'jobs';
    return 'imm';
  }
  var OUTSIDE_EXTERNAL = {
    'المغرب': ['ANAPEC — وكالة التوظيف المغربية الرسمية','https://www.anapec.ma/'],
    'مصر': ['وزارة العمل المصرية الرسمية','https://www.manpower.gov.eg/'],
    'الأردن': ['وزارة العمل الأردنية الرسمية','https://www.mol.gov.jo/'],
    'تونس': ['ANETI — وكالة التوظيف التونسية الرسمية','https://www.emploi.nat.tn/'],
    'الجزائر': ['ANEM — وكالة التوظيف الجزائرية الرسمية','https://www.anem.dz/'],
    'البحرين': ['وزارة العمل البحرينية الرسمية','https://www.mlsw.gov.bh/'],
    'عُمان': ['وزارة العمل العُمانية الرسمية','https://www.mol.gov.om/'],
    'لبنان': ['وزارة العمل اللبنانية الرسمية','https://www.labor.gov.lb/'],
    'العراق': ['وزارة العمل والشؤون الاجتماعية العراقية','https://www.molsa.gov.iq/']
  };
  function outsideExternalFor(countryName, topic) {
    var src = OUTSIDE_EXTERNAL[countryName];
    if (!src) return []; // never invent a link for a country we have not curated
    return [{external: true, countryName: countryName, topic: topic,
      title: src[0], url: src[1], steps: EXTERNAL_STEPS[topic], warn: EXTERNAL_WARN}];
  }
  // Returns labelled external cards; never a specific invented offer.
  function externalSourcesFor(countries, topic) {
    var cards = [];
    (countries || []).slice(0, 2).forEach(function (slug) {
      var c = EXTERNAL_SOURCES[slug];
      if (!c || !c[topic]) return;
      cards.push({external: true, countryName: c.name, topic: topic,
        title: c[topic][0], url: c[topic][1],
        steps: EXTERNAL_STEPS[topic], warn: EXTERNAL_WARN});
      if (EU_SLUGS[slug] && cards.length < 3) {
        if (topic === 'jobs') cards.push({external: true, countryName: 'أوروبا', topic: topic,
          title: 'EURES — وظائف أوروبا الرسمية (المفوضية الأوروبية)',
          url: 'https://eures.europa.eu/index_en',
          steps: EXTERNAL_STEPS.jobs, warn: EXTERNAL_WARN});
        if (topic === 'study') cards.push({external: true, countryName: 'أوروبا', topic: topic,
          title: 'Erasmus+ — فرص ومنح أوروبا الرسمية',
          url: 'https://erasmus-plus.ec.europa.eu/opportunities',
          steps: EXTERNAL_STEPS.study, warn: EXTERNAL_WARN});
      }
    });
    if (!cards.length) {
      // No covered country named: official multi-country starting points.
      if (topic === 'jobs') {
        cards.push({external: true, countryName: 'أوروبا', topic: topic, title: 'EURES — وظائف أوروبا الرسمية (المفوضية الأوروبية)', url: 'https://eures.europa.eu/index_en', steps: EXTERNAL_STEPS.jobs, warn: EXTERNAL_WARN});
        cards.push({external: true, countryName: 'كندا', topic: topic, title: 'Job Bank — بنك الوظائف الكندي الرسمي', url: 'https://www.jobbank.gc.ca/', steps: EXTERNAL_STEPS.jobs, warn: EXTERNAL_WARN});
      } else if (topic === 'study') {
        cards.push({external: true, countryName: 'أوروبا', topic: topic, title: 'Erasmus+ — فرص ومنح أوروبا الرسمية', url: 'https://erasmus-plus.ec.europa.eu/opportunities', steps: EXTERNAL_STEPS.study, warn: EXTERNAL_WARN});
        cards.push({external: true, countryName: 'ألمانيا', topic: topic, title: 'DAAD — منح ودراسة ألمانيا رسميًا', url: 'https://www.daad.de/en/', steps: EXTERNAL_STEPS.study, warn: EXTERNAL_WARN});
      }
      // topic 'imm' with no country named: no card — a random country's
      // immigration portal would mislead; the reply asks for the country.
    }
    return cards.slice(0, 3);
  }

  function shortText(text, maxLength) {
    var clean = String(text || '').replace(/\s+/g, ' ').trim();
    if (clean.length <= maxLength) return clean;
    return clean.slice(0, maxLength - 1).replace(/\s+\S*$/, '') + '…';
  }

  function answer(query, index) {
    query = expandFranco(query);
    var normalizedQuery = normalize(query);
    var professions = detectProfessions(normalizedQuery);
    var wantsScholarship = SCHOLARSHIP_INTENT.some(function (t) {
      return hasPhrase(normalizedQuery, t);
    });
    var wantsJob = JOB_INTENT.some(function (t) {
      return hasPhrase(normalizedQuery, t);
    });
    var mentionsVisa = hasPhrase(normalizedQuery, 'فيزا') ||
      hasPhrase(normalizedQuery, 'visa');
    var wantsTravelTime = ['ارخص وقت', 'احسن وقت', 'افضل وقت', 'امتي اسافر',
      'امتى اسافر', 'متى اسافر', 'وقت السفر', 'cheapest time', 'best time to travel',
      'best time to fly', 'when to travel', 'when to fly'].some(function (t) {
        return hasPhrase(normalizedQuery, t);
      }) || hasPhrase(normalizedQuery, 'تذكره') || hasPhrase(normalizedQuery, 'تذاكر') || (detectMonth(normalizedQuery) &&
        ['سفر', 'السفر', 'اسافر', 'طيران', 'تذكره', 'تذاكر', 'رحله', 'غالي', 'رخيص', 'اسعار', 'travel', 'flight', 'fly', 'expensive', 'cheap']
          .some(function (t) { return hasPhrase(normalizedQuery, t); }));
    if (wantsTravelTime && !mentionsVisa) return travelAdvice(query, index);
    var outsideCountry = detectOutsideCountry(normalizedQuery, query);
    if (outsideCountry && !detectCountries(normalizedQuery).length &&
        !hasPhrase(normalizedQuery, 'تذكره') && !hasPhrase(normalizedQuery, 'طيران')) {
      return {
        text: 'بصراحة، ' + outsideCountry + ' مش من الـ50 دولة اللي الموقع بيغطيها دلوقتي، فما عندناش صفحات هجرة أو شغل أو منح ليها. دور دايمًا على موقع حكومة ' + outsideCountry + ' الرسمي نفسه قبل ما تقدم أو تدفع أي حاجة، ولو حطيت لك بوابة رسمية خارجية تحت ابدأ منها. الدول اللي بنغطيها: أمريكا، كندا، أستراليا، نيوزيلندا، إنجلترا، ألمانيا، إيطاليا، إسبانيا، هولندا، البرتغال، سلوفينيا، سلوفاكيا، فرنسا، سويسرا، أيرلندا، السويد، النرويج، الدنمارك، فنلندا، بلجيكا، النمسا، اليابان، كوريا الجنوبية، سنغافورة، ماليزيا، تركيا، الإمارات، السعودية، قطر، الكويت، البرازيل، المكسيك، جنوب أفريقيا، بولندا، التشيك، المجر، اليونان، كرواتيا، بلغاريا، ليتوانيا، لاتفيا، إستونيا، أيسلندا، لوكسمبورج، مالطا، قبرص، الأرجنتين، تشيلي، كولومبيا، وتايلاند. اسألني عن أي دولة فيهم وأنا أرشح لك المناسب. ولو عاوز تذاكر طيران لأي بلد في العالم، دي موجودة في صفحة حجز الطيران.',
        results: [], fallback: true,
        external: outsideExternalFor(outsideCountry, externalTopicFor(detectFromMap(normalizedQuery, CONCEPTS), wantsScholarship ? 'scholarships' : (wantsJob ? 'jobs' : ''))),
        found: { intents: [], countries: [], concepts: [], outsideCountry: outsideCountry }
      };
    }
    // Scotland/Wales/Northern Ireland are part of the UK: immigration
    // routes are UK-wide, so point to the UK pages and say so plainly.
    var ukPart = ['scotland','اسكتلندا','اسكوتلندا','wales','ويلز','northern ireland','ايرلندا الشماليه']
      .some(function (t) { return hasPhrase(normalizedQuery, t); });
    if (ukPart) {
      var ukFound = search(query, index, 3);
      return {
        text: 'اسكتلندا وويلز وأيرلندا الشمالية جزء من المملكة المتحدة، فطرق الهجرة والشغل ليهم هي نفس طرق إنجلترا والمملكة المتحدة كلها. دي صفحات المملكة المتحدة عندنا، فيها كل الطرق بالمتطلبات والخطوات:',
        results: ukFound.results.map(function (i) { return i.entry; }),
        fallback: !ukFound.results.length, found: ukFound
      };
    }
    // A named profession (or منحة + field) means: recommend real pages.
    // Plain visa questions keep the normal visa search.
    if ((wantsScholarship && (professions.length || detectCountries(normalizedQuery).length)) ||
        (!wantsScholarship && professions.length && (wantsJob || !mentionsVisa)) ||
        (!wantsScholarship && wantsJob && !mentionsVisa &&
         detectCountries(normalizedQuery).length)) {
      var section = wantsScholarship ? 'scholarships' : 'jobs';
      var rec = recommend(query, index, section);
      var disclaimer = ' دي فرص حقيقية من صفحات الموقع من مصادر رسمية، بس التقديم والقبول مش مضمونين لأي حد — اقرأ الشروط كويس وقدم بنفسك من المصدر الرسمي، ومحدش يطلب منك فلوس توظيف.';
      var age = detectAge(normalizedQuery);
      var ageNote = age && section === 'scholarships'
        ? ' وبما إن عمرك ' + age + ' سنة، راجع شرط السن في كل منحة قبل التقديم لأن منح كتير ليها حد أقصى للسن بيختلف من منحة للتانية.'
        : '';
      if (rec.results.length) {
        return {
          text: (section === 'jobs'
            ? 'تمام، بناءً على مهنتك دي أنسب فرص الشغل اللي عندنا على الموقع دلوقتي، بالمرتب وآخر معاد وخطوات التقديم:'
            : 'تمام، دي أنسب المنح اللي عندنا على الموقع لمجالك دلوقتي، بالتمويل وآخر معاد وخطوات التقديم:') +
            ' ولو المنحة أو الفرصة اللي بتدور عليها مش في اللي تحت، حطيت لك تحت بوابة رسمية خارجية تدور فيها بنفسك.' + disclaimer,
          results: rec.results, fallback: false,
          external: externalSourcesFor(rec.countries, externalTopicFor(null, section)).slice(0, 1),
          found: { intents: [], countries: rec.countries, concepts: [], recommend: section }
        };
      }
      if (rec.elsewhere.length) {
        return {
          text: 'بصراحة، ما عندناش دلوقتي ' +
            (section === 'jobs' ? 'فرصة شغل مطابقة لمهنتك' : 'منحة مطابقة لمجالك') +
            (rec.countries.length
              ? ' في الدولة اللي اخترتها على الموقع. دي أقرب فرص مطابقة في دول تانية:'
              : ' مطابقة تمامًا على الموقع. دي أقرب فرص لمجالك:') + ageNote + disclaimer,
          results: rec.elsewhere, fallback: false,
          external: externalSourcesFor(rec.countries, externalTopicFor(null, section)),
          found: { intents: [], countries: rec.countries, concepts: [], recommend: section }
        };
      }
      return {
        text: 'بصراحة، ما لقيتش دلوقتي ' +
          (section === 'jobs' ? 'فرصة شغل مطابقة لمهنتك' : 'منحة مطابقة لمجالك') +
          ' على الموقع. الفرص بتتحدث كل يوم، فتابع قسم ' +
          (section === 'jobs' ? 'فرص الشغل' : 'المنح') +
          ' وجرّب دولة تانية. لو تحب أوريك أقرب مجالات (مش مطابقة لمهنتك بالظبط) اكتب: وريني الأقرب. وعشان ما أسيبكش، دي بوابات رسمية خارجية تدور فيها بنفسك على مهنتك/مجالك:' + disclaimer,
        results: [], fallback: true,
        external: externalSourcesFor(rec.countries, externalTopicFor(null, section)),
        found: { intents: [], countries: rec.countries, concepts: [], recommend: section }
      };
    }

    var found = search(query, index, 3);
    var results = found.results.map(function (item) { return item.entry; });

    if (!results.length) {
      return {
        text: 'معلش، ما لقيتش صفحة مطابقة لسؤالك بالظبط على موقعنا. جرّب تكتب اسم الدولة ونوع الفيزا، زي: «فيزا سياحة أمريكا» أو «لم شمل في كندا». وعشان ما أسيبكش من غير إجابة، دي بوابات رسمية خارجية فيها المعلومة من مصدرها:',
        results: [],
        fallback: true,
        external: externalSourcesFor(found.countries, externalTopicFor(found.concepts, '')),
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
    expandFranco: expandFranco,
    search: search,
    answer: answer,
    recommend: recommend,
    PROFESSIONS: PROFESSIONS,
    COUNTRY_ALIASES: COUNTRY_ALIASES,
    CONCEPTS: CONCEPTS,
    EXTERNAL_SOURCES: EXTERNAL_SOURCES,
    externalSourcesFor: externalSourcesFor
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
    var micButton = root.querySelector('.assistant-mic');
    if (!micButton && sendButton) { // older pages without the button markup
      micButton = document.createElement('button');
      micButton.type = 'button';
      micButton.className = 'assistant-mic';
      micButton.textContent = '🎤';
      micButton.setAttribute('aria-label', 'اتكلم بالمايك بدل الكتابة');
      micButton.setAttribute('aria-pressed', 'false');
      micButton.title = 'اتكلم بدل ما تكتب';
      sendButton.parentNode.insertBefore(micButton, sendButton);
    }
    // Quick-chips section removed (Mohamed 2026-12-08): strip it from any
    // older page that still carries the markup, and label the send button
    // «إرسال» everywhere.
    // Mic language (Mohamed 2026-12-08): Arabic speech worked, English
    // speech was mangled because recognition was locked to ar-EG. Web
    // Speech takes ONE language per session, so: auto-detect from what
    // the visitor typed (mostly Latin letters -> en-US, Arabic -> ar-EG),
    // remember the choice, and show a small عربي/EN toggle next to the
    // mic to switch before speaking.
    var listening = false; var recognition = null; var finalText = ''; var recGen = 0;
    var micLang = 'ar-EG';
    try { micLang = window.localStorage.getItem('maza-mic-lang') || 'ar-EG'; } catch (e) {}
    if (micLang !== 'en-US') micLang = 'ar-EG';
    var micLangButtons = {};
    var micStatus = null;
    function micLangLabel() { return micLang === 'en-US' ? 'English (EN)' : 'عربي'; }
    function setMicLang(lang, save) {
      micLang = (lang === 'en-US') ? 'en-US' : 'ar-EG';
      if (save) { try { window.localStorage.setItem('maza-mic-lang', micLang); } catch (e) {} }
      ['ar-EG','en-US'].forEach(function (l) {
        var b = micLangButtons[l]; if (!b) return;
        var active = l === micLang;
        b.setAttribute('aria-pressed', active ? 'true' : 'false');
        b.style.background = active ? '#f7c948' : 'var(--bg,#fff)';
        b.style.color = active ? '#10233f' : 'inherit';
        b.style.borderColor = active ? '#f7c948' : 'var(--soon-border,#ccc)';
      });
      if (micStatus && !listening) micStatus.textContent = micLang === 'en-US' ? '🎤 Mic: English — tap 🎤 and speak' : '🎤 المايك: عربي — دوس 🎤 واتكلم';
    }
    if (micButton && micButton.parentNode) {
      var wrap = document.createElement('span');
      wrap.className = 'assistant-mic-lang-wrap';
      wrap.setAttribute('role','group'); wrap.setAttribute('aria-label','لغة المايك / Mic language');
      wrap.style.cssText = 'flex:0 0 auto;display:inline-flex;gap:2px';
      [['ar-EG','عربي'],['en-US','EN']].forEach(function (pair) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'assistant-mic-lang'; b.textContent = pair[1];
        b.style.cssText = 'height:46px;min-width:42px;padding:0 7px;border:1.5px solid var(--soon-border,#ccc);border-radius:999px;background:var(--bg,#fff);color:inherit;font-size:.85rem;font-weight:800;cursor:pointer';
        b.addEventListener('click', function (ev) {
          ev.preventDefault(); ev.stopPropagation();
          if (micLang === pair[0]) return;
          setMicLang(pair[0], true);
          // Explicit choice wins: clear stale transcript in the other
          // language so it cannot flip detection or pollute the question.
          if (!listening) { input.value = ''; finalText = ''; }
          if (listening) restartRecognitionInNewLang();
        });
        micLangButtons[pair[0]] = b; wrap.appendChild(b);
      });
      micButton.parentNode.insertBefore(wrap, micButton);
      micStatus = document.createElement('div');
      micStatus.className = 'assistant-mic-status';
      micStatus.setAttribute('aria-live','polite');
      micStatus.style.cssText = 'font-size:.8rem;font-weight:700;padding:2px 6px 0;opacity:.85';
      if (form && form.parentNode) form.parentNode.insertBefore(micStatus, form);
      setMicLang(micLang, false);
    }
    root.querySelectorAll('.assistant-chips').forEach(function (el) { el.remove(); });
    if (sendButton) sendButton.textContent = 'إرسال';
    var index = global.MAZA_ASSISTANT_INDEX || [];
    var indexPromise = null;
    var openedOnce = false;
    var busy = false;
    var busySince = 0;
    if (input) input.setAttribute('dir', 'auto');

    function loadIndex() {
      if (index.length) return Promise.resolve(index);
      if (indexPromise) return indexPromise;
      indexPromise = new Promise(function (resolve) {
        var done = false;
        function finish() {
          if (done) return; done = true;
          index = global.MAZA_ASSISTANT_INDEX || [];
          resolve(index);
        }
        function loadScript(src, cb) {
          var script = document.createElement('script');
          script.src = src; script.async = true;
          script.onload = function () { cb(true); };
          script.onerror = function () { cb(false); };
          document.head.appendChild(script);
        }
        var v = '?v=20261209-parts';
        loadScript('/assets/js/assistant-data-manifest.js' + v, function (ok) {
          var total = ok && global.MAZA_ASSISTANT_PARTS ? global.MAZA_ASSISTANT_PARTS : 0;
          if (!total) { finish(); return; }
          var i = 1;
          (function next() {
            if (i > total) { finish(); return; }
            loadScript('/assets/js/assistant-data-' + i + '.js' + v, function () { i += 1; next(); });
          })();
        });
        window.setTimeout(finish, 20000);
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

        if (entry.pay || entry.dl) {
          var facts = document.createElement('div');
          facts.className = 'assistant-result-facts';
          if (entry.pay) {
            var payLine = document.createElement('div');
            payLine.textContent = (entry.kind === 'scholarships' ? '🎓 التمويل: ' : '💰 المرتب: ') + entry.pay;
            facts.appendChild(payLine);
          }
          if (entry.dl) {
            var dlLine = document.createElement('div');
            dlLine.textContent = '⏰ آخر معاد: ' + entry.dl;
            facts.appendChild(dlLine);
          }
          if (entry.steps) {
            var stepsLine = document.createElement('div');
            stepsLine.textContent = '📝 التقديم: ' + entry.steps;
            facts.appendChild(stepsLine);
          }
          if (entry.src) {
            var srcLine = document.createElement('div');
            srcLine.textContent = 'المصدر: ' + entry.src;
            facts.appendChild(srcLine);
          }
          card.appendChild(facts);
        }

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

    function addExternalCards(cards) {
      if (!cards || !cards.length) return;
      var wrap = document.createElement('div');
      wrap.className = 'assistant-results assistant-external-results';
      cards.forEach(function (cardData) {
        var card = document.createElement('article');
        card.className = 'assistant-result-card';
        card.style.border = '2px dashed #f7c948';
        card.style.maxWidth = '100%';
        card.style.boxSizing = 'border-box';
        card.style.overflowWrap = 'anywhere';
        var badge = document.createElement('div');
        badge.className = 'assistant-result-meta';
        badge.style.cssText = 'display:inline-block;max-width:100%;box-sizing:border-box;white-space:normal;background:#10233f;color:#f7c948;border-radius:999px;padding:2px 10px;font-weight:800';
        badge.textContent = '🌐 مصدر رسمي خارجي — مش من صفحات موقعنا';
        card.appendChild(badge);
        var title = document.createElement('h3');
        title.textContent = cardData.title + (cardData.countryName ? ' — ' + cardData.countryName : '');
        card.appendChild(title);
        var facts = document.createElement('div');
        facts.className = 'assistant-result-facts';
        (cardData.steps || []).forEach(function (step, i) {
          var line = document.createElement('div');
          line.textContent = '📝 خطوة ' + (i + 1) + ': ' + step;
          facts.appendChild(line);
        });
        var warn = document.createElement('div');
        warn.textContent = '⚠️ ' + cardData.warn;
        facts.appendChild(warn);
        card.appendChild(facts);
        var link = document.createElement('a');
        link.className = 'assistant-result-link';
        link.href = cardData.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.textContent = 'افتح المصدر الرسمي الخارجي ↗';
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
      if (!clean) return;
      // Remember the language for the mic: Arabic script -> ar-EG, clear
      // English words -> en-US (Franco-Arabic typed in Latin letters must
      // NOT switch the mic to English, so require real English words).
      // Mic language is the explicit عربي/EN choice only; never auto-flip it.
      if (busy && Date.now() - busySince < 10000) return;
      busy = true;
      busySince = Date.now();
      sendButton.disabled = true;
      addMessage(clean, 'user');
      input.value = '';

      var typing = addMessage('ثانية واحدة، بدوّر لك في صفحات الموقع والمصادر الرسمية…', 'bot');
      typing.classList.add('is-typing');

      Promise.all([
        loadIndex(),
        new Promise(function (resolve) { window.setTimeout(resolve, 480); })
      ]).then(function () {
        typing.remove();
        var reply = answer(clean, index);
        addMessage(reply.text, 'bot');
        addResultCards(reply.results, reply.found && reply.found.intents && reply.found.intents.indexOf('status') !== -1);
        addExternalCards(reply.external);
        if (reply.fallback) addFallbackLinks();
      }).catch(function () {
        typing.remove();
        addMessage('معلش، حصلت مشكلة لحظية وأنا بدوّر. جرّب تبعت سؤالك تاني، أو اكتب اسم الدولة ونوع الفيزا زي: «هجرة إنجلترا».', 'bot');
        addFallbackLinks();
      }).then(function () {
        busy = false;
        sendButton.disabled = false;
        input.focus();
      });
      window.setTimeout(function () {
        if (busy && Date.now() - busySince >= 9000) {
          busy = false;
          sendButton.disabled = false;
        }
      }, 9500);
    }

    function setOpen(open) {
      panel.hidden = !open;
      root.classList.toggle('is-open', open);
      launcher.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) {
        loadIndex();
        if (!openedOnce) {
          openedOnce = true;
          addMessage('أهلاً بيك في ماظا حول العالم 🌍 اسألني عن أي دولة أو فيزا، أو قولّي مهنتك وخبرتك والدولة اللي عاوزها — زي «أنا نجار وعاوز شغل في كندا» — وأرشح لك أنسب فرص الشغل والمنح اللي عندنا على الموقع، ولو الحاجة مش عندنا هوصلك لبوابة رسمية خارجية تدور فيها بنفسك. 🎤 تقدر تتكلم بالمايك عربي أو English — بدّل اللغة من زرار عربي/EN جنب المايك.', 'bot');
        }
        window.setTimeout(function () { input.focus(); }, 60);
      } else {
        cancelListening();
        launcher.focus();
      }
    }


    // Voice input (Web Speech API) — tap-to-talk toggle (Mohamed
    // 2026-12-08): first tap starts listening and KEEPS listening through
    // pauses (continuous mode + auto-restart if the browser ends the
    // session on silence); it never auto-sends. Second tap stops and
    // sends what was heard, like pressing إرسال.
    // recognition/listening/finalText declared above (toggle uses them)
    var sendOnStop = false;     // second tap: stop, then ask()
    var fatalMicError = false;  // permission denied etc: do not restart
    var micRestarts = 0;
    var defaultPlaceholder = 'اكتب سؤالك أو مهنتك هنا… مثال: أنا ممرضة وعاوزة شغل';
    function setMicUi(on) {
      if (!micButton) return;
      micButton.classList.toggle('is-listening', on);
      micButton.setAttribute('aria-pressed', on ? 'true' : 'false');
      micButton.title = on
        ? (micLang === 'en-US' ? 'Listening… tap again when done to send' : 'بسمعك… دوس تاني لما تخلص عشان أبعت')
        : (micLang === 'en-US' ? 'Speak instead of typing (English)' : 'اتكلم بدل ما تكتب');
      if (micStatus) micStatus.textContent = on
        ? (micLang === 'en-US' ? '🎤 Listening in English… tap 🎤 again to send' : '🎤 بسمعك بالعربي… دوس 🎤 تاني للإرسال')
        : (micLang === 'en-US' ? '🎤 Mic: English — tap 🎤 and speak' : '🎤 المايك: عربي — دوس 🎤 واتكلم');
      input.placeholder = on
        ? (micLang === 'en-US' ? 'Listening… speak English, tap the mic again when done 🎤' : 'بسمعك… اتكلم براحتك، ودوس المايك تاني لما تخلص 🎤')
        : defaultPlaceholder;
    }
    function finishListening(send) {
      listening = false;
      sendOnStop = false;
      setMicUi(false);
      var spoken = (finalText || input.value || '').trim();
      finalText = '';
      if (send && spoken) ask(spoken);
      else input.focus();
    }
    function restartRecognitionInNewLang() {
      recGen += 1; // invalidate old session handlers
      var old = recognition; recognition = null;
      if (old) { try { old.abort(); } catch (e) {} }
      finalText = ''; input.value = '';
      setMicUi(true);
      window.setTimeout(function () {
        if (listening && !sendOnStop) {
          try { startRecognition(); } catch (e) { addMessage('المايك مش شغال دلوقتي. اكتب سؤالك هنا على طول.', 'bot'); finishListening(false); }
        }
      }, 350);
    }
    function startRecognition() {
      var SpeechRecognition = global.SpeechRecognition || global.webkitSpeechRecognition;
      var gen = ++recGen;
      var rec = new SpeechRecognition();
      recognition = rec;
      rec.lang = micLang; // en-US or ar-EG, set BEFORE start (Android)
      rec.interimResults = true;
      rec.continuous = false;
      rec.maxAlternatives = 3;
      var lastFinal = '';
      rec.onresult = function (event) {
        if (gen !== recGen) return;
        var interim = '';
        for (var i = event.resultIndex; i < event.results.length; i++) {
          var best = event.results[i][0].transcript;
          // Prefer the alternative actually in the chosen language.
          for (var a = 0; a < event.results[i].length; a++) {
            var t = event.results[i][a].transcript;
            if (micLang === 'en-US' && /[A-Za-z]/.test(t) && !/[\u0600-\u06FF]/.test(t)) { best = t; break; }
            if (micLang === 'ar-EG' && /[\u0600-\u06FF]/.test(t)) { best = t; break; }
          }
          if (event.results[i].isFinal) {
            var seg = best.trim();
            if (seg && seg !== lastFinal) { finalText = (finalText + ' ' + seg).trim(); lastFinal = seg; }
          } else interim += best;
        }
        input.value = (finalText + (interim ? ' ' + interim : '')).trim();
        input.dir = micLang === 'en-US' ? 'ltr' : 'auto';
      };
      rec.onstart = function () { if (gen === recGen) micRestarts = 0; };
      rec.onerror = function (event) { if (gen !== recGen) return;
        if (event.error === 'network' || event.error === 'audio-capture') {
          micRestarts += 1;
          if (micRestarts >= 3) {
            fatalMicError = true;
            addMessage('المايك مش شغال دلوقتي على المتصفح ده. جرّب تقفل وتفتح الصفحة، أو اكتب سؤالك هنا على طول.', 'bot');
          }
        }
        if (event.error === 'not-allowed' || event.error === 'service-not-allowed') {
          fatalMicError = true;
          addMessage('المايك مقفول للموقع ده. فعّل إذن المايك من إعدادات المتصفح (علامة القفل جنب عنوان الموقع) وجرّب تاني، أو اكتب سؤالك.', 'bot');
        }
        // 'no-speech' / 'aborted' / network hiccups: onend restarts us
        // while the user still wants to talk; nothing is sent.
      };
      rec.onend = function () { if (gen !== recGen) return;
        if (fatalMicError) { finishListening(false); return; }
        if (sendOnStop) { finishListening(true); return; }
        if (listening) {
          // Browser ended the session on a pause — restart silently so
          // Mohamed can keep talking; finalText already holds his words.
          window.setTimeout(function () {
            if (listening && !sendOnStop) {
              micRestarts = 0;
      try { startRecognition(); } catch (e) { addMessage('المايك مش شغال دلوقتي. اكتب سؤالك هنا على طول.', 'bot'); finishListening(false); }
            }
          }, 250);
          return;
        }
        finishListening(false);
      };
      rec.start();
    }
    function toggleListening() {
      var SpeechRecognition = global.SpeechRecognition || global.webkitSpeechRecognition;
      if (!SpeechRecognition) {
        addMessage('معلش، المتصفح ده مش بيدعم الكلام بالمايك. جرّب تفتح الموقع من متصفح كروم على الموبايل أو الكمبيوتر، أو اكتب سؤالك هنا على طول.', 'bot');
        input.focus();
        return;
      }
      if (listening) {
        // Second tap = done talking: stop and send.
        sendOnStop = true;
        setMicUi(false);
        if (recognition) { try { recognition.stop(); } catch (e) { finishListening(true); } }
        else finishListening(true);
        return;
      }
      // NEVER override the explicit عربي/EN toggle from stale input text.
      listening = true;
      sendOnStop = false;
      fatalMicError = false;
      finalText = (input.value || '').trim();
      // Stale text in the other language must not pollute/flip the session.
      if ((micLang === 'en-US' && /[\u0600-\u06FF]/.test(finalText)) ||
          (micLang === 'ar-EG' && finalText && !/[\u0600-\u06FF]/.test(finalText) && /[A-Za-z]{3,}/.test(finalText))) {
        finalText = ''; input.value = '';
      }
      setMicUi(true);
      micRestarts = 0;
      try { startRecognition(); } catch (e) { addMessage('المايك مش شغال دلوقتي. اكتب سؤالك هنا على طول.', 'bot'); finishListening(false); }
    }
    function cancelListening() {
      if (!listening) return;
      listening = false;
      sendOnStop = false;
      finalText = '';
      recGen += 1;
      setMicUi(false);
      if (recognition) { try { recognition.abort(); } catch (e) {} }
    }
    if (micButton) micButton.addEventListener('click', toggleListening);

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
      var typed = input.value;
      cancelListening();
      ask(typed);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})(typeof window !== 'undefined' ? window : globalThis);
