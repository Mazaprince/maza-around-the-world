# -*- coding: utf-8 -*-
"""
Deep apply links — Gulf/Asia (UAE, Saudi Arabia, Qatar, Kuwait, Oman, Turkey,
Japan, South Korea, Singapore, Malaysia, Thailand). Created 2026-12-10.

Audit of content_parts/<slug>.py + opportunities_extra_<slug>.py +
countries_extra_<slug>.py: 837 items (122 visa + 330 jobs + 330 scholarships
+ 44 country-visa aliases + 11 country), 670 with generic source_url depth<=1.
LINKS covers all 837 slugs. Visa -> specific visa-type/service page;
scholarships -> specific scholarship/admissions page (extracted live from the
university's own homepage links or verified flagship program page);
jobs -> pre-filtered search where the official portal supports a linkable
keyword (Work24 srcKeyword, MyCareersFuture search — both tested live),
employer careers page where the slug is employer-specific, otherwise the
official search/service page + exact keyword to type (see PATTERNS note:
Jadarat/Kawader/Nafis-style national portals are citizens-only and several
portals have no linkable keyword parameter — tested, not assumed).

Every unique URL was probed live 2026-12-10 (curl): 296x200, 1x307,
31x403 (bot-blocked official portals, e.g. Hukoomi/Jadarat — paths taken
from search-indexed official pages only), 29x000 (timeout/blocked official
sites), 14x404 found and corrected to current official pages.
where/fill/note are Arabic user-facing guidance; fill = step-by-step entry.
"""

PATTERNS = {'uae': {'portal': 'MOHRE / Dubai Careers',
         'template': None,
         'search_url': 'https://mohre.gov.ae/en/careers',
         'prefiltered': False,
         'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ MOHRE للتصاريح '
                 'ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                 'الإنجليزية في بحث جهة العمل/Dubai Careers.',
         'keyword_map': {'مطور برمجيات في دبي وأبوظبي': 'software engineer',
                         'مهندس بيانات وذكاء اصطناعي': 'data engineer',
                         'مهندس أمن سيبراني': 'cybersecurity engineer',
                         'طبيب تخصصي': 'doctor',
                         'ممرض': 'nurse',
                         'صيدلي': 'pharmacist',
                         'مدرس مدارس دولية': 'teacher',
                         'محاضر وباحث جامعي': 'lecturer',
                         'مهندس مدني وإنشاءات': 'civil engineer',
                         'مهندس كهرباء وتحكم': 'electrical engineer',
                         'مهندس ميكانيكا وتكييف': 'mechanical engineer',
                         'مهندس نفط وغاز وطاقة': 'oil gas engineer',
                         'طيران وصيانة طائرات': 'aviation engineer',
                         'إدارة فنادق وضيافة': 'hospitality manager',
                         'شيف مطبخ عالمي وعربي': 'chef',
                         'وسيط عقاري مرخص': 'real estate agent',
                         'بنوك وتمويل واستثمار': 'finance analyst',
                         'محاسب ومراجع': 'accountant',
                         'لوجستيات وموانئ وشحن': 'logistics specialist',
                         'مبيعات وتسويق إقليمي': 'sales marketing',
                         'دعم عملاء بالعربي': 'customer support Arabic',
                         'مهندس معماري وتصميم': 'architect',
                         'حاسب كميات ومدير مشاريع': 'quantity surveyor',
                         'موارد بشرية وتوظيف': 'HR recruiter',
                         'امتثال مالي وقانون شركات': 'legal compliance',
                         'إعلام وصناعة محتوى عربي': 'media content',
                         'مبيعات تجزئة فاخرة': 'retail sales',
                         'مهندس سلامة وصحة مهنية': 'security guard',
                         'باحث جامعي وتقني': 'researcher',
                         'مهندس بحري وموانئ': 'marine engineer'}},
 'saudi-arabia': {'portal': 'Jadarat (جدارة)',
                  'template': None,
                  'search_url': 'https://jadarat.sa/',
                  'prefiltered': False,
                  'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون المتقدم سعودياً) ولا بحث '
                          'عام قابل للربط؛ الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب الكلمة '
                          'الإنجليزية/العربية في بحث جهته. الرابط يرد 403 على الفحص الآلي لكنه '
                          'المنصة الرسمية المعلنة من HRDF.',
                  'keyword_map': {'مطور برمجيات في الرياض': 'software engineer',
                                  'مهندس بيانات وذكاء اصطناعي': 'data engineer',
                                  'مهندس أمن سيبراني': 'cybersecurity engineer',
                                  'طبيب تخصصي': 'doctor',
                                  'ممرض': 'nurse',
                                  'صيدلي': 'pharmacist',
                                  'مدرس مدارس أهلية ودولية': 'teacher',
                                  'محاضر وباحث جامعي': 'lecturer',
                                  'مهندس مدني ومشاريع عملاقة': 'civil engineer',
                                  'مهندس كهرباء وتحكم': 'electrical engineer',
                                  'مهندس ميكانيكا وتصنيع': 'mechanical engineer',
                                  'مهندس نفط وغاز وبتروكيماويات': 'oil gas engineer',
                                  'مهندس تعدين ومعادن': 'mining engineer',
                                  'طيران وصيانة ومطارات': 'aviation engineer',
                                  'إدارة فنادق وسياحة': 'hospitality manager',
                                  'شيف مطبخ عالمي وعربي': 'chef',
                                  'بنوك وتمويل واستثمار': 'finance analyst',
                                  'محاسب ومراجع': 'accountant',
                                  'لوجستيات وسلاسل إمداد': 'logistics specialist',
                                  'مبيعات وتسويق': 'sales marketing',
                                  'دعم عملاء ومراكز اتصال': 'customer support Arabic',
                                  'مهندس معماري وتصميم حضري': 'architect',
                                  'حاسب كميات ومدير مشاريع': 'quantity surveyor',
                                  'موارد بشرية وتوطين': 'HR recruiter',
                                  'امتثال مالي وقانون شركات': 'legal compliance',
                                  'إعلام وصناعة محتوى': 'media content',
                                  'إدارة تجزئة ومطاعم': 'retail sales',
                                  'مهندس سلامة وصحة مهنية': 'HSE engineer',
                                  'باحث جامعي وتقني': 'researcher',
                                  'مهندس تحلية ومياه': 'water desalination engineer'}},
 'qatar': {'portal': 'Hukoomi Kawader + جهات التوظيف',
           'template': None,
           'search_url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
           'prefiltered': False,
           'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي يقدم لدى الجهة '
                   '(QatarEnergy/Hamad/QF...) — روابط الجهات في LINKS حيث توفرت، وإلا صفحة التوظيف '
                   'الرسمية Hukoomi مع كلمة البحث.',
           'keyword_map': {'مهندس عمليات في قطر للطاقة QatarEnergy': 'process engineer',
                           'أخصائي سلامة HSE في قطاع الطاقة القطري': 'HSE engineer',
                           'ممرض في مؤسسة حمد الطبية': 'nurse',
                           'طبيب في مؤسسة حمد الطبية وسدرة': 'doctor',
                           'طبيب وممرض رعاية أولية PHCC': 'primary care doctor',
                           'طاقم ضيافة الخطوط القطرية': 'cabin crew',
                           'مهندس صيانة طائرات في الخطوط القطرية': 'qatar qatar airways engineer',
                           'عمليات مطار حمد الدولي': 'port logistics',
                           'وظائف مؤسسة قطر والمدينة التعليمية': 'education specialist',
                           'عضو هيئة تدريس وباحث في جامعة قطر': 'faculty professor',
                           'مدرس في مدارس قطر الدولية والخاصة': 'teacher',
                           'مهندس مدني في أشغال ومشاريع البنية التحتية': 'civil engineer',
                           'مهندس كهرباء في كهرماء': 'electrical engineer',
                           'مهندس وفني في قطر ريل والمترو': 'qatar qatar rail engineer',
                           'مدير مشاريع إنشاءات في قطر': 'construction worker',
                           'لحام وفني تصنيع في ورش ومشاريع قطر': 'welder fabricator',
                           'مطور برمجيات ومهندس بيانات في قطر': 'software engineer',
                           'مهندس اتصالات وشبكات في Ooredoo قطر': 'telecom engineer',
                           'وظائف بنوك وتمويل في الدوحة': 'finance analyst',
                           'محاسب ومدقق في شركات قطر': 'accountant',
                           'وظائف فنادق وضيافة في الدوحة ولوسيل': 'hospitality manager',
                           'شيف وطباخ محترف في مطاعم قطر': 'chef',
                           'لوجستيات وموانئ في ميناء حمد ومواني قطر': 'logistics specialist',
                           'سائق معدات ثقيلة وشاحنات في قطر': 'heavy driver',
                           'حارس أمن في منشآت قطر': 'security guard',
                           'مبيعات تجزئة في مولات الدوحة': 'sales specialist',
                           'وسيط وإداري عقارات في لوسيل واللؤلؤة': 'real estate agent',
                           'صحفي ومنتج محتوى في مؤسسات قطر الإعلامية': 'media content',
                           'باحث ذكاء اصطناعي وحوسبة في QCRI': 'researcher',
                           'عاملة وعامل منزلي بكفالة أسرة في قطر': 'domestic worker'}},
 'kuwait': {'portal': 'PAM Manpower + جهات التوظيف',
            'template': None,
            'search_url': 'https://www.manpower.gov.kw/',
            'prefiltered': False,
            'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                    'الكلمة الإنجليزية في بحث جهة العمل.',
            'keyword_map': {'مهندس بترول في شركة نفط الكويت KOC': 'petroleum engineer',
                            'مهندس مصافي في KNPC': 'refinery engineer',
                            'مهندس بتروكيماويات في EQUATE': 'chemical engineer',
                            'لحام ومركب أنابيب في مشاريع نفط الكويت': 'welder fabricator',
                            'ممرض في وزارة الصحة الكويتية': 'nurse',
                            'طبيب في مستشفيات الكويت الحكومية والخاصة': 'doctor',
                            'ممرض مستشفيات خاصة في الكويت': 'nurse',
                            'صيدلي في صيدليات ومستشفيات الكويت': 'pharmacist',
                            'مدرس في مدارس الكويت الخاصة والدولية': 'teacher',
                            'عضو هيئة تدريس في جامعة الكويت': 'faculty professor',
                            'طاقم ضيافة وموظفين الخطوط الكويتية': 'cabin crew',
                            'عمليات مطار الكويت الدولي': 'port logistics',
                            'مهندس مدني في مشاريع الكويت': 'civil engineer',
                            'فني كهرباء وميكانيكا MEP في الكويت': 'technician',
                            'عامل إنشاءات ماهر في الكويت': 'construction worker',
                            'مطور برمجيات ومهندس نظم في الكويت': 'software engineer',
                            'مهندس اتصالات في Zain وstc الكويت': 'telecom engineer',
                            'وظائف بنوك في الكويت NBK وغيره': 'banking specialist',
                            'محاسب ومدقق في شركات الكويت': 'accountant',
                            'مبيعات تجزئة في مولات الكويت': 'sales specialist',
                            'وظائف فنادق ومطاعم في الكويت': 'hospitality manager',
                            'شيف في مطاعم وفنادق الكويت': 'chef',
                            'سائق شاحنات ولوجستيات في الكويت': 'logistics specialist',
                            'حارس أمن في منشآت الكويت': 'security guard',
                            'عاملة وعامل منزلي مادة 20 في الكويت': 'domestic worker',
                            'سائق خاص لدى أسرة أو شركة في الكويت': 'heavy driver',
                            'صحفي ومنتج محتوى في إعلام الكويت': 'media content',
                            'باحث في معهد الكويت للأبحاث العلمية KISR': 'researcher',
                            'مهندس وفني صيانة صناعية في الشعيبة': 'maintenance engineer',
                            'مهندس مبيعات معدات وطاقة في الكويت': 'sales specialist'}},
 'oman': {'portal': 'MOL Oman / gov.om',
          'template': None,
          'search_url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
          'prefiltered': False,
          'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن عمل)؛ لا بحث كلمات عام قابل '
                  'للربط للأجانب، والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
          'keyword_map': {'مهندس بترول في تنمية نفط عُمان PDO': 'petroleum engineer',
                          'مهندس عمليات في مجموعة OQ': 'process engineer',
                          'مهندس غاز مسال في Oman LNG': 'oman oman lng engineer',
                          'أخصائي حفر في حقول عُمان': 'drilling specialist',
                          'لحام ومركب أنابيب في مشاريع عُمان': 'welder fabricator',
                          'ممرض في وزارة الصحة العُمانية': 'nurse',
                          'طبيب في مستشفيات عُمان الحكومية والخاصة': 'doctor',
                          'صيدلي في صيدليات ومستشفيات عُمان': 'pharmacist',
                          'فني مختبر وأشعة في عُمان': 'radiographer laboratory',
                          'مدرس في مدارس عُمان الخاصة والدولية': 'teacher',
                          'عضو هيئة تدريس في جامعة السلطان قابوس': 'faculty professor',
                          'محاضر في جامعة التقنية والعلوم التطبيقية UTAS': 'lecturer',
                          'طاقم ضيافة وموظفين الطيران العُماني': 'cabin crew',
                          'مهندس وفني صيانة طائرات في عُمان': 'aircraft engineer',
                          'مهندس مدني في مشاريع عُمان': 'civil engineer',
                          'مهندس كميات وتكاليف في عُمان': 'quantity surveyor',
                          'مهندس سلامة HSE في مشاريع عُمان': 'HSE engineer',
                          'مهندس معماري في مكاتب عُمان': 'architect',
                          'شيف في فنادق ومطاعم عُمان': 'chef',
                          'مدير أغذية ومشروبات فنادق في عُمان': 'hotel manager',
                          'أخصائي لوجستيات موانئ في عُمان': 'logistics specialist',
                          'ضابط ومهندس بحري في عُمان': 'marine engineer',
                          'وظائف بنوك عليا في عُمان': 'banking specialist',
                          'مدقق ومحاسب قانوني في شركات عُمان': 'auditor',
                          'أخصائي بيانات وأمن سيبراني في عُمان': 'data cybersecurity',
                          'مهندس اتصالات في عُمانتل وأوريدو عُمان': 'telecom engineer',
                          'مهندس طاقة متجددة وهيدروجين أخضر في عُمان': 'renewable energy engineer',
                          'عاملة وعامل منزلي في عُمان': 'domestic worker',
                          'باحث في جامعات ومراكز عُمان': 'researcher',
                          'مهندس مبيعات معدات وطاقة في عُمان': 'sales specialist'}},
 'turkey': {'portal': 'İŞKUR e-Şube Açık İş İlanları',
            'template': None,
            'search_url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
            'prefiltered': False,
            'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — اكتب الكلمة التركية في '
                    'خانة Meslek (٣ حروف على الأقل) واختر المهنة ثم İl/İlçe.',
            'keyword_map': {'مطور برمجيات في إسطنبول وأنقرة': 'yazılım mühendisi',
                            'مطور ألعاب موبايل': 'oyun geliştirici',
                            'عالم بيانات وذكاء اصطناعي': 'veri bilimci',
                            'مهندس نسيج وملابس': 'tekstil mühendisi',
                            'مهندس سيارات وكهرباء مركبات': 'otomotiv mühendisi',
                            'مهندس ميكانيكا وتصنيع': 'makine mühendisi',
                            'مهندس كهرباء وتحكم': 'elektrik mühendisi',
                            'مهندس مدني وإنشاءات': 'inşaat mühendisi',
                            'طبيب في مستشفيات خاصة وسياحة علاجية': 'doktor',
                            'ممرض في قطاع خاص': 'hemşire',
                            'طبيب أسنان وزراعة شعر': 'diş hekimi',
                            'مدرس عربي وإنجليزي ومدارس دولية': 'öğretmen',
                            'محاضر وباحث جامعي': 'öğretim görevlisi',
                            'إدارة فنادق وسياحة': 'otel yöneticisi',
                            'شيف مطبخ تركي وعالمي': 'aşçı',
                            'مبيعات عقارية بالعربي': 'emlak danışmanı',
                            'مبيعات تصدير للشرق الأوسط': 'satış uzmanı',
                            'لوجستيات وشحن دولي': 'lojistik uzmanı',
                            'محاسب وتمويل شركات': 'finans analisti',
                            'متخصص بنوك مشاركة': 'finans analisti',
                            'طيران وصيانة وخدمات أرضية': 'havacılık mühendisi',
                            'مهندس صناعات دفاعية': 'savunma mühendisi',
                            'مهندس طاقة متجددة وغاز': 'enerji mühendisi',
                            'مهندس أغذية وزراعة': 'ziraat mühendisi',
                            'مصمم ومهندس أثاث': 'mobilya tasarımcısı',
                            'دعم عملاء بالعربي': 'Arapça müşteri desteği',
                            'مترجم عربي تركي معتمد': 'Arapça tercüman',
                            'مهندس معماري': 'mimar',
                            'مهندس جودة تصنيع': 'kalite mühendisi',
                            'باحث جامعي وTÜBİTAK': 'araştırmacı'}},
 'japan': {'portal': 'Hello Work Internet Service',
           'template': None,
           'search_url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
           'prefiltered': False,
           'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                   'اليابانية في フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello Work غالباً.',
           'keyword_map': {'مسار مهنة مهندس برمجيات في اليابان — بوابة Hello Work الرسمية': 'ソフトウェアエンジニア',
                           'مسار مهنة مهندس ذكاء اصطناعي في اليابان — بوابة Hello Work الرسمية': 'AIエンジニア',
                           'مسار مهنة عالم بيانات في اليابان — بوابة Hello Work الرسمية': 'データサイエンティスト',
                           'مسار مهنة مهندس ميكانيكا في اليابان — بوابة Hello Work الرسمية': '機械技術者',
                           'مسار مهنة مهندس كهرباء وإلكترونيات في اليابان — بوابة Hello Work الرسمية': '電気技術者',
                           'مسار مهنة مهندس سيارات في اليابان — بوابة Hello Work الرسمية': '自動車技術者',
                           'مسار مهنة مهندس أشباه موصلات في اليابان — بوابة Hello Work الرسمية': '半導体技術者',
                           'مسار مهنة مهندس روبوتات في اليابان — بوابة Hello Work الرسمية': 'ロボット技術者',
                           'مسار مهنة مهندس مدني وبناء في اليابان — بوابة Hello Work الرسمية': '土木技術者',
                           'مسار مهنة عامل بناء SSW في اليابان — بوابة Hello Work الرسمية': '建設作業員',
                           'مسار مهنة عامل رعاية مسنين SSW في اليابان — بوابة Hello Work الرسمية': '介護職員',
                           'مسار مهنة ممرض في اليابان — بوابة Hello Work الرسمية': '看護師',
                           'مسار مهنة عامل تصنيع أغذية SSW في اليابان — بوابة Hello Work الرسمية': '食品技術者',
                           'مسار مهنة عامل زراعة SSW في اليابان — بوابة Hello Work الرسمية': '農業技術者',
                           'مسار مهنة عامل صيد وتربية مائية SSW في اليابان — بوابة Hello Work الرسمية': '漁業作業員',
                           'مسار مهنة عامل فنادق SSW في اليابان — بوابة Hello Work الرسمية': 'ホテルスタッフ',
                           'مسار مهنة عامل مطاعم SSW في اليابان — بوابة Hello Work الرسمية': '飲食店スタッフ',
                           'مسار مهنة عامل بناء سفن SSW في اليابان — بوابة Hello Work الرسمية': '造船技術者',
                           'مسار مهنة عامل صناعات تحويلية SSW في اليابان — بوابة Hello Work الرسمية': '製造作業員',
                           'مسار مهنة مدرس لغة إنجليزية في اليابان — بوابة Hello Work الرسمية': '教師',
                           'مسار مهنة باحث جامعي في اليابان — بوابة Hello Work الرسمية': '研究者',
                           'مسار مهنة أستاذ جامعي في اليابان — بوابة Hello Work الرسمية': '教授',
                           'مسار مهنة مترجم عربي-ياباني/إنجليزي في اليابان — بوابة Hello Work الرسمية': '翻訳 '
                                                                                                        '通訳',
                           'مسار مهنة مندوب مبيعات دولية في اليابان — بوابة Hello Work الرسمية': '営業',
                           'مسار مهنة أخصائي مالية في اليابان — بوابة Hello Work الرسمية': '金融専門職',
                           'مسار مهنة أخصائي لوجستيات في اليابان — بوابة Hello Work الرسمية': '物流専門職',
                           'مسار مهنة موظف فندق في اليابان — بوابة Hello Work الرسمية': 'ホテルスタッフ',
                           'مسار مهنة طاهي في اليابان — بوابة Hello Work الرسمية': '調理師',
                           'مسار مهنة دعم تقني في اليابان — بوابة Hello Work الرسمية': '港湾物流',
                           'مسار مهنة مطور ألعاب في اليابان — بوابة Hello Work الرسمية': 'ゲーム開発者'}},
 'south-korea': {'portal': 'Work24 (고용24)',
                 'template': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword={keyword}',
                 'search_url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do',
                 'prefiltered': True,
                 'note': 'تم اختبار srcKeyword حياً: الكلمة الكورية تظهر في نموذج البحث. أغلب '
                         'الإعلانات بالكورية ولا فلتر تأشيرة؛ تأكد من أهلية الأجانب في كل إعلان.',
                 'keyword_map': {'مسار مهنة مطور برمجيات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '소프트웨어 '
                                                                                                        '개발자',
                                 'مسار مهنة مهندس ذكاء اصطناعي E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': 'AI '
                                                                                                              '엔지니어',
                                 'مسار مهنة مهندس أشباه موصلات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '반도체 '
                                                                                                              '엔지니어',
                                 'مسار مهنة مهندس إلكترونيات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '전자 '
                                                                                                            '엔지니어',
                                 'مسار مهنة مهندس ميكانيكا E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '기계 '
                                                                                                          '엔지니어',
                                 'مسار مهنة مهندس كهرباء E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '전기 '
                                                                                                        '엔지니어',
                                 'مسار مهنة مهندس سيارات وبطاريات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '자동차 '
                                                                                                                 '엔지니어',
                                 'مسار مهنة مهندس بناء سفن E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '조선 '
                                                                                                          '엔지니어',
                                 'مسار مهنة مهندس مدني E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '토목 '
                                                                                                      '엔지니어',
                                 'مسار مهنة مهندس كيميائي E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '화학 '
                                                                                                         '엔지니어',
                                 'مسار مهنة باحث تكنولوجيا حيوية E-3 في كوريا الجنوبية — بوابة Work24 الرسمية': '연구원',
                                 'مسار مهنة باحث جامعي E-3 في كوريا الجنوبية — بوابة Work24 الرسمية': '연구원',
                                 'مسار مهنة عالم بيانات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '데이터 '
                                                                                                       '과학자',
                                 'مسار مهنة مطور ألعاب E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '게임 '
                                                                                                      '개발자',
                                 'مسار مهنة مصمم واجهات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': 'UI '
                                                                                                       'UX '
                                                                                                       '디자이너',
                                 'مسار مهنة مترجم عربي E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '아랍어 '
                                                                                                      '번역가',
                                 'مسار مهنة مندوب مبيعات دولية E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '영업 '
                                                                                                              '담당자',
                                 'مسار مهنة أخصائي تسويق E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '마케팅 '
                                                                                                        '전문가',
                                 'مسار مهنة أخصائي مالية E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '금융 '
                                                                                                        '전문가',
                                 'مسار مهنة أخصائي لوجستيات E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '물류 '
                                                                                                           '전문가',
                                 'مسار مهنة طاهي متخصص E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '요리사',
                                 'مسار مهنة مدير فندق E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '호텔 '
                                                                                                     '매니저',
                                 'مسار مهنة مرشد سياحي عربي E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '관광 '
                                                                                                           '가이드',
                                 'مسار مهنة ممرض بترخيص كوري في كوريا الجنوبية — بوابة Work24 الرسمية': '간호사',
                                 'مسار مهنة طبيب بترخيص كوري في كوريا الجنوبية — بوابة Work24 الرسمية': '의사',
                                 'مسار مهنة مدرس مدرسة دولية في كوريا الجنوبية — بوابة Work24 الرسمية': '교사',
                                 'مسار مهنة أستاذ جامعي E-1 في كوريا الجنوبية — بوابة Work24 الرسمية': '교수',
                                 'مسار مهنة مؤسس شركة ناشئة تقنية D-8-4 في كوريا الجنوبية — بوابة Work24 الرسمية': '창업자',
                                 'مسار مهنة مدير استثمار D-8 في كوريا الجنوبية — بوابة Work24 الرسمية': '투자 '
                                                                                                        '매니저',
                                 'مسار مهنة أخصائي محتوى K-culture E-7 في كوريا الجنوبية — بوابة Work24 الرسمية': '콘텐츠 '
                                                                                                                  '제작자'}},
 'singapore': {'portal': 'MyCareersFuture',
               'template': 'https://www.mycareersfuture.gov.sg/search?search={keyword}',
               'search_url': 'https://www.mycareersfuture.gov.sg/search',
               'prefiltered': True,
               'note': 'بحث مفلتر بالكلمة الإنجليزية (200 حياً). افتح الإعلان وقدم بحسابك؛ تصريح '
                       'العمل على صاحب الشغل.',
               'keyword_map': {'مسار مهنة مهندس برمجيات EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'software '
                                                                                                         'engineer',
                               'مسار مهنة مهندس ذكاء اصطناعي EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'AI '
                                                                                                              'engineer',
                               'مسار مهنة عالم بيانات EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'data '
                                                                                                       'scientist',
                               'مسار مهنة أخصائي أمن سيبراني EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'cybersecurity '
                                                                                                              'engineer',
                               'مسار مهنة مهندس سحابة EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'architect',
                               'مسار مهنة مهندس أشباه موصلات EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'semiconductor '
                                                                                                              'engineer',
                               'مسار مهنة عالم تكنولوجيا حيوية EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'biotech '
                                                                                                                'researcher',
                               'مسار مهنة محلل مالي EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'finance '
                                                                                                     'analyst',
                               'مسار مهنة أخصائي بنوك EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'banking '
                                                                                                       'specialist',
                               'مسار مهنة أخصائي فينتك EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'fintech '
                                                                                                        'specialist',
                               'مسار مهنة مدير لوجستيات EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'logistics '
                                                                                                         'specialist',
                               'مسار مهنة أخصائي سلاسل إمداد EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'supply '
                                                                                                              'chain '
                                                                                                              'planner',
                               'مسار مهنة مهندس بحري EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'maritime '
                                                                                                      'engineer',
                               'مسار مهنة مهندس طيران EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'aerospace '
                                                                                                       'engineer',
                               'مسار مهنة مهندس مدني EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'civil '
                                                                                                      'engineer',
                               'مسار مهنة مهندس ميكانيكا EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'mechanical '
                                                                                                          'engineer',
                               'مسار مهنة مهندس كهرباء EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'electrical '
                                                                                                        'engineer',
                               'مسار مهنة ممرض مسجل في سنغافورة — بوابة MyCareersFuture الرسمية': 'nurse',
                               'مسار مهنة طبيب مسجل في سنغافورة — بوابة MyCareersFuture الرسمية': 'doctor',
                               'مسار مهنة صيدلي مسجل في سنغافورة — بوابة MyCareersFuture الرسمية': 'pharmacist',
                               'مسار مهنة مدرس مدرسة دولية EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'teacher',
                               'مسار مهنة باحث جامعي EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'researcher',
                               'مسار مهنة مترجم عربي EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'Arabic '
                                                                                                      'translator '
                                                                                                      'interpreter',
                               'مسار مهنة مدير مبيعات إقليمي EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'sales '
                                                                                                              'specialist',
                               'مسار مهنة مدير تسويق EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'marketing '
                                                                                                      'specialist',
                               'مسار مهنة طاهي متخصص في سنغافورة — بوابة MyCareersFuture الرسمية': 'chef',
                               'مسار مهنة مدير فندق EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'hotel '
                                                                                                     'manager',
                               'مسار مهنة فني صيانة S Pass في سنغافورة — بوابة MyCareersFuture الرسمية': 'technician',
                               'مسار مهنة مهندس جودة EP في سنغافورة — بوابة MyCareersFuture الرسمية': 'quality '
                                                                                                      'engineer',
                               'مسار مهنة مؤسس شركة ناشئة EntrePass في سنغافورة — بوابة MyCareersFuture الرسمية': 'startup '
                                                                                                                  'founder'}},
 'malaysia': {'portal': 'MYFutureJobs (PERKESO)',
              'template': None,
              'search_url': 'https://candidates.myfuturejobs.gov.my/',
              'prefiltered': False,
              'note': 'بوابة المرشحين الرسمية المرتبطة من myfuturejobs.gov.my؛ البحث بعد التسجيل '
                      'ولا رابط كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب الكلمة الإنجليزية في '
                      'بحث الوظائف بعد الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على المنصة أولاً '
                      'غالباً.',
              'keyword_map': {'مطور برمجيات في كوالالمبور وبينانج': 'software engineer',
                              'عالم بيانات ومهندس ذكاء اصطناعي': 'data scientist',
                              'مهندس أمن سيبراني': 'cybersecurity engineer',
                              'مهندس أشباه موصلات وإلكترونيات في بينانج وكوليم': 'semiconductor '
                                                                                 'engineer',
                              'مهندس كهرباء وتحكم صناعي': 'electrical engineer',
                              'مهندس ميكانيكا وتصنيع': 'mechanical engineer',
                              'مهندس مدني وإنشاءات': 'civil engineer',
                              'ممرض في مستشفيات خاصة': 'nurse',
                              'طبيب في قطاع خاص وسياحة علاجية': 'doctor',
                              'صيدلي ومهندس أدوية': 'pharmacist',
                              'مدرس في مدارس دولية': 'teacher',
                              'محاضر وباحث جامعي': 'lecturer',
                              'محاسب ومحلل مالي وخدمات مشتركة': 'finance analyst',
                              'متخصص تمويل إسلامي': 'finance analyst',
                              'مهندس نفط وغاز وبتروكيماويات': 'oil gas engineer',
                              'متخصص لوجستيات وسلاسل إمداد': 'logistics specialist',
                              'إدارة فنادق وضيافة': 'hospitality manager',
                              'شيف مطبخ عالمي وشرق أوسطي': 'chef',
                              'مبيعات وتسويق رقمي إقليمي': 'sales marketing',
                              'دعم عملاء بالعربي والإنجليزي': 'customer support Arabic',
                              'مراجعة محتوى وعمليات منصات': 'content moderator',
                              'مهندس معماري وتصميم داخلي': 'architect',
                              'حاسب كميات ومدير مشاريع إنشاءات': 'quantity surveyor',
                              'مهندس جودة تصنيع': 'quality engineer',
                              'مخطط إنتاج وسلاسل إمداد': 'supply chain planner',
                              'توظيف وموارد بشرية إقليمية': 'HR recruiter',
                              'امتثال ومخاطر مالية': 'legal compliance',
                              'باحث علوم حيوية ومواد': 'researcher',
                              'مهندس صيانة طيران': 'aviation engineer',
                              'مهندس بحري وأوفشور': 'marine engineer'}},
 'thailand': {'portal': 'DOE Smart Job Center / ไทยมีงานทำ',
              'template': None,
              'search_url': 'https://www.doe.go.th/',
              'prefiltered': False,
              'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ لا رابط بحث مفلتر موثق. اكتب الكلمة '
                      'الإنجليزية/التايلاندية في تطبيق Smart Job Center أو قدم لدى صاحب الشغل '
                      'مباشرة؛ تصريح العمل على صاحب الشغل.',
              'keyword_map': {'مدرس إنجليزي — مدارس دولية ولغات بانكوك': 'teacher',
                              'محاضر — Chulalongkorn University': 'lecturer',
                              'باحث — Mahidol University': 'researcher',
                              'طبيب — مستشفيات دولية بانكوك': 'doctor',
                              'ممرض — مستشفيات خاصة بوكيت': 'nurse',
                              'مهندس برمجيات — شركات تقنية بانكوك': 'software engineer',
                              'عالم بيانات — بنوك وتجارة إلكترونية بانكوك': 'data scientist',
                              'مدير فندق — منتجعات بوكيت': 'hotel manager',
                              'شيف — مطاعم وفنادق بانكوك': 'chef',
                              'مدرب غوص — كوه تاو وجزر الجنوب': 'dive instructor',
                              'مشغل رحلات — شيانج ماي والشمال': 'tour operations',
                              'مهندس سيارات — مصانع رايونج والمنطقة الشرقية': 'automotive engineer',
                              'مهندس إلكترونيات — مصانع أيوثايا': 'electronics engineer',
                              'مهندس كيميائي — ماب تا بوت': 'chemical engineer',
                              'مهندس طاقة متجددة — مشاريع شمسية ورياح': 'energy engineer',
                              'مدير مشاريع بناء — أبراج وبنية بانكوك': 'construction worker',
                              'معماري — مكاتب تصميم بانكوك': 'architect',
                              'مدير لوجستيات — ميناء لايم تشابانج': 'logistics specialist',
                              'عمليات طيران — مطارات بانكوك': 'airline operations',
                              'وظائف أمم متحدة — UN ESCAP بانكوك': 'thailand un escap bangkok',
                              'باحث — Asian Institute of Technology': 'researcher',
                              'مدرس مدرسة دولية — شيانج ماي': 'teacher',
                              'أخصائي تسويق رقمي — وكالات بانكوك': 'marketing specialist',
                              'محلل مالي — بنوك وشركات بانكوك': 'finance analyst',
                              'أخصائي زراعة — إيسان والشمال الشرقي': 'agriculture specialist',
                              'تقني أغذية — مصانع ساموت براكان': 'food technologist',
                              'مترجم عربي إنجليزي — مستشفيات وشركات بانكوك': 'Arabic translator '
                                                                             'interpreter',
                              'دعم عملاء بالعربي — شركات بانكوك': 'customer support Arabic',
                              'مدرب مواي تاي — معسكرات بانكوك وبوكيت': 'Muay Thai coach',
                              'أخصائي سبا — منتجعات بوكيت وكرابي': 'spa therapist'}}}

LINKS = {('japan', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                'note': 'alias',
                                'url': 'https://www.moj.go.jp/isa/applications/status/businessmanager.html',
                                'where': 'المصدر الرسمي'},
 ('japan', 'japan'): {'fill': 'اختر نوع التأشيرة واتبع الخطوات',
                      'note': '',
                      'url': 'https://www.moj.go.jp/isa/index.html',
                      'where': 'المصدر الرسمي'},
 ('japan', 'japan-adb-jsp'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم القبول ٣- '
                                      'ارفع الشهادات وكشوف الدرجات والتوصيات وخطاب النية',
                              'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                              'url': 'https://www.adb.org/work-with-us/careers/japan-scholarship-program',
                              'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-agriculture-ssw-pathway'): {'fill': '١- اكتب «農業技術者» في خانة بحث الوظائف/المهنة '
                                                      '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                      'السيرة الذاتية والشهادات',
                                              'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                      'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                      'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                      'بخطاب إحالة من Hello Work غالباً.',
                                              'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                              'where': 'Hello Work Internet Service — ابحث: 農業技術者'},
 ('japan', 'japan-ai-engineer-pathway'): {'fill': '١- اكتب «AIエンジニア» في خانة بحث الوظائف/المهنة ٢- '
                                                  'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                  'الذاتية والشهادات',
                                          'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                  'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية في '
                                                  'フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello '
                                                  'Work غالباً.',
                                          'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                          'where': 'Hello Work Internet Service — ابحث: AIエンジニア'},
 ('japan', 'japan-apu-tuition-reduction'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                    'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات والتوصيات وخطاب النية',
                                            'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                            'url': 'https://en.apu.ac.jp/home/admissions/',
                                            'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-automotive-engineer-pathway'): {'fill': '١- اكتب «自動車技術者» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                          'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                          'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                          'بخطاب إحالة من Hello Work غالباً.',
                                                  'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                  'where': 'Hello Work Internet Service — ابحث: '
                                                           '自動車技術者'},
 ('japan', 'japan-care-worker-ssw-pathway'): {'fill': '١- اكتب «介護職員» في خانة بحث الوظائف/المهنة '
                                                      '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                      'السيرة الذاتية والشهادات',
                                              'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                      'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                      'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                      'بخطاب إحالة من Hello Work غالباً.',
                                              'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                              'where': 'Hello Work Internet Service — ابحث: 介護職員'},
 ('japan', 'japan-chef-pathway'): {'fill': '١- اكتب «調理師» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                           'والشهادات',
                                   'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ مسبقاً '
                                           '(تم اختباره) — اكتب الكلمة اليابانية في フリーワード ثم اضغط '
                                           '検索. التقديم بخطاب إحالة من Hello Work غالباً.',
                                   'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                   'where': 'Hello Work Internet Service — ابحث: 調理師'},
 ('japan', 'japan-civil-engineer-pathway'): {'fill': '١- اكتب «土木技術者» في خانة بحث الوظائف/المهنة '
                                                     '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                     'السيرة الذاتية والشهادات',
                                             'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                     'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية '
                                                     'في フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من '
                                                     'Hello Work غالباً.',
                                             'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                             'where': 'Hello Work Internet Service — ابحث: 土木技術者'},
 ('japan', 'japan-construction-worker-ssw-pathway'): {'fill': '١- اكتب «建設作業員» في خانة بحث '
                                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                              'افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'نموذج بحث رسمي؛ معامل freeWordInput '
                                                              'لا يُملأ مسبقاً (تم اختباره) — اكتب '
                                                              'الكلمة اليابانية في フリーワード ثم اضغط '
                                                              '検索. التقديم بخطاب إحالة من Hello '
                                                              'Work غالباً.',
                                                      'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                      'where': 'Hello Work Internet Service — '
                                                               'ابحث: 建設作業員'},
 ('japan', 'japan-data-scientist-pathway'): {'fill': '١- اكتب «データサイエンティスト» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                     'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية '
                                                     'في フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من '
                                                     'Hello Work غالباً.',
                                             'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                             'where': 'Hello Work Internet Service — ابحث: '
                                                      'データサイエンティスト'},
 ('japan', 'japan-electrical-engineer-pathway'): {'fill': '١- اكتب «電気技術者» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                          'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                          'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                          'بخطاب إحالة من Hello Work غالباً.',
                                                  'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                  'where': 'Hello Work Internet Service — ابحث: '
                                                           '電気技術者'},
 ('japan', 'japan-english-teacher-pathway'): {'fill': '١- اكتب «教師» في خانة بحث الوظائف/المهنة ٢- '
                                                      'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                      'السيرة الذاتية والشهادات',
                                              'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                      'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                      'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                      'بخطاب إحالة من Hello Work غالباً.',
                                              'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                              'where': 'Hello Work Internet Service — ابحث: 教師'},
 ('japan', 'japan-finance-specialist-pathway'): {'fill': '١- اكتب «金融専門職» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                         'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                         'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                         'بخطاب إحالة من Hello Work غالباً.',
                                                 'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                 'where': 'Hello Work Internet Service — ابحث: '
                                                          '金融専門職'},
 ('japan', 'japan-fishery-ssw-pathway'): {'fill': '١- اكتب «漁業作業員» في خانة بحث الوظائف/المهنة ٢- '
                                                  'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                  'الذاتية والشهادات',
                                          'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                  'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية في '
                                                  'フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello '
                                                  'Work غالباً.',
                                          'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                          'where': 'Hello Work Internet Service — ابحث: 漁業作業員'},
 ('japan', 'japan-food-manufacturing-ssw-pathway'): {'fill': '١- اكتب «食品技術者» في خانة بحث '
                                                             'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                             'افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'نموذج بحث رسمي؛ معامل freeWordInput '
                                                             'لا يُملأ مسبقاً (تم اختباره) — اكتب '
                                                             'الكلمة اليابانية في フリーワード ثم اضغط '
                                                             '検索. التقديم بخطاب إحالة من Hello '
                                                             'Work غالباً.',
                                                     'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                     'where': 'Hello Work Internet Service — ابحث: '
                                                              '食品技術者'},
 ('japan', 'japan-game-developer-pathway'): {'fill': '١- اكتب «ゲーム開発者» في خانة بحث الوظائف/المهنة '
                                                     '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                     'السيرة الذاتية والشهادات',
                                             'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                     'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية '
                                                     'في フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من '
                                                     'Hello Work غالباً.',
                                             'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                             'where': 'Hello Work Internet Service — ابحث: ゲーム開発者'},
 ('japan', 'japan-hokkaido-tuition-waiver'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://www.global.hokudai.ac.jp/admissions/',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('japan', 'japan-honjo-foundation'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                               'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                               'الدرجات والتوصيات قبل الموعد',
                                       'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                               'للجامعة (scholarships/admissions)',
                                       'url': 'https://www.hisf.or.jp/en/about/scholars/',
                                       'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('japan', 'japan-hospitality-ssw-pathway'): {'fill': '١- اكتب «ホテルスタッフ» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                      'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                      'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                      'بخطاب إحالة من Hello Work غالباً.',
                                              'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                              'where': 'Hello Work Internet Service — ابحث: '
                                                       'ホテルスタッフ'},
 ('japan', 'japan-hotel-staff-pathway'): {'fill': '١- اكتب «ホテルスタッフ» في خانة بحث الوظائف/المهنة ٢- '
                                                  'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                  'الذاتية والشهادات',
                                          'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                  'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية في '
                                                  'フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello '
                                                  'Work غالباً.',
                                          'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                          'where': 'Hello Work Internet Service — ابحث: ホテルスタッフ'},
 ('japan', 'japan-it-support-pathway'): {'fill': '١- اكتب «港湾物流» في خانة بحث الوظائف/المهنة ٢- '
                                                 'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                 'الذاتية والشهادات',
                                         'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                 'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية في '
                                                 'フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello '
                                                 'Work غالباً.',
                                         'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                         'where': 'Hello Work Internet Service — ابحث: 港湾物流'},
 ('japan', 'japan-ito-foundation'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                             'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                             'الموعد',
                                     'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                             'آلي/JS) — يبقى عاماً | تم تصحيح رابط ميت 404 إلى '
                                             'الصفحة الرسمية الحالية',
                                     'url': 'https://www.itofound.or.jp/',
                                     'where': 'موقع الجامعة الرسمي'},
 ('japan', 'japan-jasso-honors'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم القبول '
                                           '٣- ارفع الشهادات وكشوف الدرجات والتوصيات وخطاب النية',
                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                   'url': 'https://www.jasso.go.jp/en/study_j/scholarships/brochure.html',
                                   'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-jsps-invitation'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                              'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                              'وخطاب النية',
                                      'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                      'url': 'https://www.jsps.go.jp/english/e-inv/index.html',
                                      'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-jsps-postdoctoral'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                                'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                'وخطاب النية',
                                        'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                        'url': 'https://www.jsps.go.jp/english/e-fellow/index.html',
                                        'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-keio-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                               'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                               'وخطاب النية',
                                       'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                       'url': 'https://www.keio.ac.jp/en/admissions/',
                                       'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-kyoto-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                   'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                   'الدرجات والتوصيات وخطاب النية',
                                           'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم '
                                                   'تصحيح رابط ميت 404 إلى الصفحة الرسمية الحالية',
                                           'url': 'https://www.kyoto-u.ac.jp/en/education-campus',
                                           'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-kyushu-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                    'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات والتوصيات وخطاب النية',
                                            'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                            'url': 'https://www.kyushu-u.ac.jp/en/admission/',
                                            'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-logistics-specialist-pathway'): {'fill': '١- اكتب «物流専門職» في خانة بحث '
                                                           'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                           'يُملأ مسبقاً (تم اختباره) — اكتب '
                                                           'الكلمة اليابانية في フリーワード ثم اضغط 検索. '
                                                           'التقديم بخطاب إحالة من Hello Work '
                                                           'غالباً.',
                                                   'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                   'where': 'Hello Work Internet Service — ابحث: '
                                                            '物流専門職'},
 ('japan', 'japan-manufacturing-ssw-pathway'): {'fill': '١- اكتب «製造作業員» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                        'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                        'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                        'بخطاب إحالة من Hello Work غالباً.',
                                                'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                'where': 'Hello Work Internet Service — ابحث: '
                                                         '製造作業員'},
 ('japan', 'japan-matsumae-foundation'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                                  'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                  'وخطاب النية',
                                          'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                          'url': 'https://www.mars.dti.ne.jp/~matsumae/english/',
                                          'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-mechanical-engineer-pathway'): {'fill': '١- اكتب «機械技術者» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                          'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                          'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                          'بخطاب إحالة من Hello Work غالباً.',
                                                  'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                  'where': 'Hello Work Internet Service — ابحث: '
                                                           '機械技術者'},
 ('japan', 'japan-mext-college-technology'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                      'معلمين/يابانية) ٢- قدم عبر سفارة اليابان في '
                                                      'بلدك أو توصية جامعة ٣- ارفع الشهادات وخطة '
                                                      'الدراسة',
                                              'note': '',
                                              'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                              'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-japanese-studies'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                    'معلمين/يابانية) ٢- قدم عبر سفارة اليابان في '
                                                    'بلدك أو توصية جامعة ٣- ارفع الشهادات وخطة '
                                                    'الدراسة',
                                            'note': '',
                                            'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                            'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-research-embassy'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                    'معلمين/يابانية) ٢- قدم عبر سفارة اليابان في '
                                                    'بلدك أو توصية جامعة ٣- ارفع الشهادات وخطة '
                                                    'الدراسة',
                                            'note': '',
                                            'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                            'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-specialized-training'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                        'معلمين/يابانية) ٢- قدم عبر سفارة اليابان '
                                                        'في بلدك أو توصية جامعة ٣- ارفع الشهادات '
                                                        'وخطة الدراسة',
                                                'note': '',
                                                'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                                'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-teacher-training'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                    'معلمين/يابانية) ٢- قدم عبر سفارة اليابان في '
                                                    'بلدك أو توصية جامعة ٣- ارفع الشهادات وخطة '
                                                    'الدراسة',
                                            'note': '',
                                            'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                            'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-undergraduate'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                 'معلمين/يابانية) ٢- قدم عبر سفارة اليابان في بلدك '
                                                 'أو توصية جامعة ٣- ارفع الشهادات وخطة الدراسة',
                                         'note': '',
                                         'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                         'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-university-recommendation'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب '
                                                             'معلمين/يابانية) ٢- قدم عبر سفارة '
                                                             'اليابان في بلدك أو توصية جامعة ٣- '
                                                             'ارفع الشهادات وخطة الدراسة',
                                                     'note': '',
                                                     'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                                                     'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-mext-ylp'): {'fill': '١- اختر فئتك (بحث/بكالوريوس/تدريب معلمين/يابانية) ٢- قدم '
                                       'عبر سفارة اليابان في بلدك أو توصية جامعة ٣- ارفع الشهادات '
                                       'وخطة الدراسة',
                               'note': '',
                               'url': 'https://www.studyinjapan.go.jp/en/planning/scholarships/mext-scholarships/',
                               'where': 'صفحة منح MEXT الرسمية'},
 ('japan', 'japan-nagoya-g30-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                     'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                     'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                             'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                     'الرسمية للجامعة (scholarships/admissions)',
                                             'url': 'https://en.nagoya-u.ac.jp/admissions/',
                                             'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('japan', 'japan-nurse-pathway'): {'fill': '١- اكتب «看護師» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                            'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                            'والشهادات',
                                    'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ مسبقاً '
                                            '(تم اختباره) — اكتب الكلمة اليابانية في フリーワード ثم '
                                            'اضغط 検索. التقديم بخطاب إحالة من Hello Work غالباً.',
                                    'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                    'where': 'Hello Work Internet Service — ابحث: 看護師'},
 ('japan', 'japan-osaka-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                   'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                   'الدرجات والتوصيات وخطاب النية',
                                           'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم '
                                                   'تصحيح رابط ميت 404 إلى الصفحة الرسمية الحالية',
                                           'url': 'https://www.osaka-u.ac.jp/en/international/inbound/support',
                                           'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-researcher-pathway'): {'fill': '١- اكتب «研究者» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                                 'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                 'الذاتية والشهادات',
                                         'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                 'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية في '
                                                 'フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من Hello '
                                                 'Work غالباً.',
                                         'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                         'where': 'Hello Work Internet Service — ابحث: 研究者'},
 ('japan', 'japan-restaurant-ssw-pathway'): {'fill': '١- اكتب «飲食店スタッフ» في خانة بحث الوظائف/المهنة '
                                                     '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                     'السيرة الذاتية والشهادات',
                                             'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا يُملأ '
                                                     'مسبقاً (تم اختباره) — اكتب الكلمة اليابانية '
                                                     'في フリーワード ثم اضغط 検索. التقديم بخطاب إحالة من '
                                                     'Hello Work غالباً.',
                                             'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                             'where': 'Hello Work Internet Service — ابحث: '
                                                      '飲食店スタッフ'},
 ('japan', 'japan-ritsumeikan-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://en.ritsumei.ac.jp/admissions/',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('japan', 'japan-robotics-engineer-pathway'): {'fill': '١- اكتب «ロボット技術者» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                        'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                        'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                        'بخطاب إحالة من Hello Work غالباً.',
                                                'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                'where': 'Hello Work Internet Service — ابحث: '
                                                         'ロボット技術者'},
 ('japan', 'japan-rotary-yoneyama'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                              'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                              'الدرجات والتوصيات قبل الموعد',
                                      'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                              'للجامعة (scholarships/admissions)',
                                      'url': 'https://www.rotary-yoneyama.or.jp/english/scholarships',
                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('japan', 'japan-sales-international-pathway'): {'fill': '١- اكتب «営業» في خانة بحث الوظائف/المهنة '
                                                          '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                                          'وارفع السيرة الذاتية والشهادات',
                                                  'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                          'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                          'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                          'بخطاب إحالة من Hello Work غالباً.',
                                                  'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                  'where': 'Hello Work Internet Service — ابحث: '
                                                           '営業'},
 ('japan', 'japan-science-tokyo-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                        'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                        'الدرجات والتوصيات وخطاب النية',
                                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                'url': 'https://www.isct.ac.jp/en/admissions',
                                                'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-semiconductor-engineer-pathway'): {'fill': '١- اكتب «半導体技術者» في خانة بحث '
                                                             'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                             'افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'نموذج بحث رسمي؛ معامل freeWordInput '
                                                             'لا يُملأ مسبقاً (تم اختباره) — اكتب '
                                                             'الكلمة اليابانية في フリーワード ثم اضغط '
                                                             '検索. التقديم بخطاب إحالة من Hello '
                                                             'Work غالباً.',
                                                     'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                     'where': 'Hello Work Internet Service — ابحث: '
                                                              '半導体技術者'},
 ('japan', 'japan-shipbuilding-ssw-pathway'): {'fill': '١- اكتب «造船技術者» في خانة بحث الوظائف/المهنة '
                                                       '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                                       'وارفع السيرة الذاتية والشهادات',
                                               'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                       'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                       'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                       'بخطاب إحالة من Hello Work غالباً.',
                                               'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                               'where': 'Hello Work Internet Service — ابحث: '
                                                        '造船技術者'},
 ('japan', 'japan-software-engineer-pathway'): {'fill': '١- اكتب «ソフトウェアエンジニア» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                        'يُملأ مسبقاً (تم اختباره) — اكتب الكلمة '
                                                        'اليابانية في フリーワード ثم اضغط 検索. التقديم '
                                                        'بخطاب إحالة من Hello Work غالباً.',
                                                'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                'where': 'Hello Work Internet Service — ابحث: '
                                                         'ソフトウェアエンジニア'},
 ('japan', 'japan-sophia-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                                 'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                 'وخطاب النية',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                         'url': 'https://www.sophia.ac.jp/eng/admissions/',
                                         'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-tohoku-fgl-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                     'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                     'الدرجات والتوصيات وخطاب النية',
                                             'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                             'url': 'https://www.tohoku.ac.jp/en/admissions/',
                                             'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-translator-interpreter-pathway'): {'fill': '١- اكتب «翻訳 通訳» في خانة بحث '
                                                             'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                             'افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'نموذج بحث رسمي؛ معامل freeWordInput '
                                                             'لا يُملأ مسبقاً (تم اختباره) — اكتب '
                                                             'الكلمة اليابانية في フリーワード ثم اضغط '
                                                             '検索. التقديم بخطاب إحالة من Hello '
                                                             'Work غالباً.',
                                                     'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                     'where': 'Hello Work Internet Service — ابحث: '
                                                              '翻訳 通訳'},
 ('japan', 'japan-tsukuba-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                     'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                     'الدرجات والتوصيات وخطاب النية',
                                             'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                             'url': 'https://www.tsukuba.ac.jp/en/admissions/',
                                             'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-university-professor-pathway'): {'fill': '١- اكتب «教授» في خانة بحث '
                                                           'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'نموذج بحث رسمي؛ معامل freeWordInput لا '
                                                           'يُملأ مسبقاً (تم اختباره) — اكتب '
                                                           'الكلمة اليابانية في フリーワード ثم اضغط 検索. '
                                                           'التقديم بخطاب إحالة من Hello Work '
                                                           'غالباً.',
                                                   'url': 'https://www.hellowork.mhlw.go.jp/kensaku/GECA110010.do?action=initDisp&screenId=GECA110010',
                                                   'where': 'Hello Work Internet Service — ابحث: '
                                                            '教授'},
 ('japan', 'japan-utokyo-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                    'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات والتوصيات وخطاب النية',
                                            'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                            'url': 'https://www.u-tokyo.ac.jp/en/prospective-students/scholarships.html',
                                            'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'japan-waseda-tuition-waiver'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                    'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات والتوصيات وخطاب النية',
                                            'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                            'url': 'https://www.waseda.jp/inst/cie/en/',
                                            'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('japan', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                           'note': 'alias',
                           'url': 'https://www.studyinjapan.go.jp/en/',
                           'where': 'المصدر الرسمي'},
 ('japan', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                             'note': 'alias',
                             'url': 'https://www.mofa.go.jp/j_info/visit/visa/index.html',
                             'where': 'المصدر الرسمي'},
 ('japan', 'visa-business-manager'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                              'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                              'الصفحة وتابع برقم الطلب',
                                      'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                      'url': 'https://www.moj.go.jp/isa/applications/status/businessmanager.html',
                                      'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-citizenship'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة '
                                         '٣- قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم '
                                         'الطلب',
                                 'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                 'url': 'https://www.moj.go.jp/MINJI/minji78.html',
                                 'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-engineer-specialist'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                                 'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                                 'الصفحة وتابع برقم الطلب',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح '
                                                 'رابط ميت 404 إلى الصفحة الرسمية الحالية',
                                         'url': 'https://www.moj.go.jp/isa/applications/status/gijinkoku.html',
                                         'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-family'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة ٣- '
                                    'قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم الطلب',
                            'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                            'url': 'https://www.moj.go.jp/isa/applications/status/dependent.html',
                            'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-highly-skilled'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                            'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                            'وتابع برقم الطلب',
                                    'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح رابط '
                                            'ميت 404 إلى الصفحة الرسمية الحالية',
                                    'url': 'https://www.moj.go.jp/isa/applications/status/index.html',
                                    'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-intra-company'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                           'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                           'وتابع برقم الطلب',
                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح رابط '
                                           'ميت 404 إلى الصفحة الرسمية الحالية',
                                   'url': 'https://www.moj.go.jp/isa/applications/status/intracompanytransfee.html',
                                   'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-permanent-residence'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                                 'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                                 'الصفحة وتابع برقم الطلب',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                         'url': 'https://www.moj.go.jp/isa/applications/procedures/16-4.html',
                                         'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-specified-skilled'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                               'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                               'الصفحة وتابع برقم الطلب',
                                       'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                       'url': 'https://www.moj.go.jp/isa/applications/ssw/index.html',
                                       'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-student'): {'fill': '١- خد قبول مؤسسة يابانية وCOE ٢- قدم تأشيرة الطالب في '
                                     'السفارة بالجواز وCOE ٣- بعد الوصول سجل الإقامة',
                             'note': '',
                             'url': 'https://www.moj.go.jp/isa/applications/status/student.html',
                             'where': 'صفحة إقامة الطالب ISA الرسمية'},
 ('japan', 'visa-technical-intern'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                              'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                              'الصفحة وتابع برقم الطلب',
                                      'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                      'url': 'https://www.moj.go.jp/isa/applications/status/technicalinterntraining.html',
                                      'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'visa-visitor'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة ٣- '
                                     'قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم الطلب',
                             'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                             'url': 'https://www.mofa.go.jp/j_info/visit/visa/index.html',
                             'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('japan', 'work-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                          'note': 'alias | تم تصحيح رابط ميت 404 إلى الصفحة الرسمية الحالية',
                          'url': 'https://www.moj.go.jp/isa/applications/status/gijinkoku.html',
                          'where': 'المصدر الرسمي'},
 ('kuwait', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                 'note': 'alias',
                                 'url': 'https://www.kdipa.gov.kw',
                                 'where': 'المصدر الرسمي'},
 ('kuwait', 'kuwait'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات وبطاقة مدنية '
                                '٣- التجديد/النقل من نفس الخدمات أو Sahel',
                        'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة المحددة '
                                'للإقامة لا الصفحة الرئيسية',
                        'url': 'https://www.moi.gov.kw/main/eservices',
                        'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'kuwait-accountant-kuwait'): {'fill': '١- اكتب «accountant» في خانة بحث الوظائف/المهنة '
                                                  '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                  'السيرة الذاتية والشهادات',
                                          'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                  'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                  'الإنجليزية في بحث جهة العمل.',
                                          'url': 'https://www.manpower.gov.kw/',
                                          'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                   'accountant'},
 ('kuwait', 'kuwait-ack-merit'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                          'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                  'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                          'آلي/JS) — يبقى عاماً',
                                  'url': 'https://www.ack.edu.kw',
                                  'where': 'موقع الجامعة الرسمي'},
 ('kuwait', 'kuwait-airport-operations-kuwait'): {'fill': '١- اكتب «port logistics» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                          'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                          'الكلمة الإنجليزية في بحث جهة العمل.',
                                                  'url': 'https://www.manpower.gov.kw/',
                                                  'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                           'port logistics'},
 ('kuwait', 'kuwait-auk-academic-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                         'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                         'ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                         'قبل الموعد',
                                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                         'الرسمية للجامعة '
                                                         '(scholarships/admissions)',
                                                 'url': 'https://www.auk.edu.kw/admissions-aid/auk-academic-scholarship-financial-aid/',
                                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('kuwait', 'kuwait-aum-excellence'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                               'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                               'الدرجات والتوصيات قبل الموعد',
                                       'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                               'للجامعة (scholarships/admissions)',
                                       'url': 'https://www.aum.edu.kw/english/admission',
                                       'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('kuwait', 'kuwait-banking-kuwait'): {'fill': '١- اكتب «banking specialist» في خانة بحث '
                                               'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                               'وقدم وارفع السيرة الذاتية والشهادات',
                                       'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف عبر '
                                               'صاحب الشغل وتصريح PAM. اكتب الكلمة الإنجليزية في '
                                               'بحث جهة العمل.',
                                       'url': 'https://www.manpower.gov.kw/',
                                       'where': 'PAM Manpower + جهات التوظيف — ابحث: banking '
                                                'specialist'},
 ('kuwait', 'kuwait-chef-kuwait'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                            'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                            'والشهادات',
                                    'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف عبر صاحب '
                                            'الشغل وتصريح PAM. اكتب الكلمة الإنجليزية في بحث جهة '
                                            'العمل.',
                                    'url': 'https://www.manpower.gov.kw/',
                                    'where': 'PAM Manpower + جهات التوظيف — ابحث: chef'},
 ('kuwait', 'kuwait-civil-engineer-kuwait'): {'fill': '١- اكتب «civil engineer» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                      'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                      'الكلمة الإنجليزية في بحث جهة العمل.',
                                              'url': 'https://www.manpower.gov.kw/',
                                              'where': 'PAM Manpower + جهات التوظيف — ابحث: civil '
                                                       'engineer'},
 ('kuwait', 'kuwait-construction-worker-kuwait'): {'fill': '١- اكتب «construction worker» في خانة '
                                                           'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                           'التوظيف عبر صاحب الشغل وتصريح PAM. '
                                                           'اكتب الكلمة الإنجليزية في بحث جهة '
                                                           'العمل.',
                                                   'url': 'https://www.manpower.gov.kw/',
                                                   'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                            'construction worker'},
 ('kuwait', 'kuwait-domestic-worker-kuwait'): {'fill': '١- اكتب «domestic worker» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                       'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                       'الكلمة الإنجليزية في بحث جهة العمل.',
                                               'url': 'https://www.manpower.gov.kw/',
                                               'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                        'domestic worker'},
 ('kuwait', 'kuwait-driver-private-kuwait'): {'fill': '١- اكتب «heavy driver» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                      'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                      'الكلمة الإنجليزية في بحث جهة العمل.',
                                              'url': 'https://www.manpower.gov.kw/',
                                              'where': 'PAM Manpower + جهات التوظيف — ابحث: heavy '
                                                       'driver'},
 ('kuwait', 'kuwait-engineer-maintenance-kuwait'): {'fill': '١- اكتب «maintenance engineer» في '
                                                            'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                            'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                            'السيرة الذاتية والشهادات',
                                                    'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                            'التوظيف عبر صاحب الشغل وتصريح PAM. '
                                                            'اكتب الكلمة الإنجليزية في بحث جهة '
                                                            'العمل.',
                                                    'url': 'https://www.manpower.gov.kw/',
                                                    'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                             'maintenance engineer'},
 ('kuwait', 'kuwait-equate-petrochemical'): {'fill': '١- اكتب «chemical engineer» في بحث الوظائف '
                                                     '٢- افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                     'حساباً وارفع السيرة الذاتية والشهادات وقدم '
                                                     'قبل الإغلاق',
                                             'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                     'عرض عمل',
                                             'url': 'https://www.equate.com/careers/',
                                             'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                      'chemical engineer'},
 ('kuwait', 'kuwait-gust-highschool-merit'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                      'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                      'الدرجات والتوصيات وخطاب النية',
                                              'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                              'url': 'https://www.gust.edu.kw/admissions/discounts',
                                              'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('kuwait', 'kuwait-gust-internal-full'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://sdg.gust.edu.kw/sdg1.html',
                                           'where': 'موقع الجامعة الرسمي'},
 ('kuwait', 'kuwait-gust-ministry-private'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                      'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                      'الدرجات والتوصيات وخطاب النية',
                                              'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                              'url': 'https://www.gust.edu.kw/admissions/scholarship-financial-aid',
                                              'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('kuwait', 'kuwait-gust-outstanding'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                                 'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                 'وخطاب النية',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                         'url': 'https://www.gust.edu.kw/admissions/scholarship-financial-aid',
                                         'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('kuwait', 'kuwait-gust-summer-umsl'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط Apply/تقديم '
                                                 'القبول ٣- ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                 'وخطاب النية',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                         'url': 'https://www.gust.edu.kw/admissions/financial-aid-scholarships',
                                         'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('kuwait', 'kuwait-hotel-hospitality-kuwait'): {'fill': '١- اكتب «hospitality manager» في خانة '
                                                         'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                         'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                         'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                         'الكلمة الإنجليزية في بحث جهة العمل.',
                                                 'url': 'https://www.manpower.gov.kw/',
                                                 'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                          'hospitality manager'},
 ('kuwait', 'kuwait-it-software-kuwait'): {'fill': '١- اكتب «software engineer» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                   'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                   'الإنجليزية في بحث جهة العمل.',
                                           'url': 'https://www.manpower.gov.kw/',
                                           'where': 'PAM Manpower + جهات التوظيف — ابحث: software '
                                                    'engineer'},
 ('kuwait', 'kuwait-iuk-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                                'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                                'الدرجات والتوصيات قبل الموعد',
                                        'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                'للجامعة (scholarships/admissions)',
                                        'url': 'https://www.iuk.edu.kw/puc-scholarship/',
                                        'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('kuwait', 'kuwait-kilaw-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                  '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                  'وكشوف الدرجات والتوصيات قبل الموعد',
                                          'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                  'للجامعة (scholarships/admissions)',
                                          'url': 'https://kilaw.edu.kw/puc-scholarships/',
                                          'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('kuwait', 'kuwait-knpc-refinery-engineer'): {'fill': '١- اكتب «refinery engineer» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                       'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                       'الكلمة الإنجليزية في بحث جهة العمل.',
                                               'url': 'https://www.manpower.gov.kw/',
                                               'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                        'refinery engineer'},
 ('kuwait', 'kuwait-koc-petroleum-engineer'): {'fill': '١- اكتب «petroleum engineer» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                       'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                       'الكلمة الإنجليزية في بحث جهة العمل.',
                                               'url': 'https://www.manpower.gov.kw/',
                                               'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                        'petroleum engineer'},
 ('kuwait', 'kuwait-ku-cultural-scholarship'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                        'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                        'الشهادات وكشوف الدرجات',
                                                'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                        'داخل التقديم',
                                                'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                'where': 'صفحة Excellence Scholarship جامعة '
                                                         'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-arts'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم قبول '
                                                       'الدراسات العليا ثم المنحة ٣- ارفع الشهادات '
                                                       'وكشوف الدرجات',
                                               'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                       'داخل التقديم',
                                               'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                               'where': 'صفحة Excellence Scholarship جامعة الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-business'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-dentistry'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                            'قبول الدراسات العليا ثم المنحة ٣- '
                                                            'ارفع الشهادات وكشوف الدرجات',
                                                    'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                            'الكلية داخل التقديم',
                                                    'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                    'where': 'صفحة Excellence Scholarship جامعة '
                                                             'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-education'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                            'قبول الدراسات العليا ثم المنحة ٣- '
                                                            'ارفع الشهادات وكشوف الدرجات',
                                                    'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                            'الكلية داخل التقديم',
                                                    'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                    'where': 'صفحة Excellence Scholarship جامعة '
                                                             'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-engineering'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- '
                                                              'قدم قبول الدراسات العليا ثم المنحة '
                                                              '٣- ارفع الشهادات وكشوف الدرجات',
                                                      'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                              'الكلية داخل التقديم',
                                                      'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                      'where': 'صفحة Excellence Scholarship جامعة '
                                                               'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-law'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم قبول '
                                                      'الدراسات العليا ثم المنحة ٣- ارفع الشهادات '
                                                      'وكشوف الدرجات',
                                              'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                      'داخل التقديم',
                                              'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                              'where': 'صفحة Excellence Scholarship جامعة الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-life-sciences'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- '
                                                                'قدم قبول الدراسات العليا ثم '
                                                                'المنحة ٣- ارفع الشهادات وكشوف '
                                                                'الدرجات',
                                                        'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                                'الكلية داخل التقديم',
                                                        'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                        'where': 'صفحة Excellence Scholarship '
                                                                 'جامعة الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-medicine'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-pharmacy'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-public-health'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- '
                                                                'قدم قبول الدراسات العليا ثم '
                                                                'المنحة ٣- ارفع الشهادات وكشوف '
                                                                'الدرجات',
                                                        'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                                'الكلية داخل التقديم',
                                                        'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                        'where': 'صفحة Excellence Scholarship '
                                                                 'جامعة الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-science'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                          'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                          'الشهادات وكشوف الدرجات',
                                                  'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                          'داخل التقديم',
                                                  'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                  'where': 'صفحة Excellence Scholarship جامعة '
                                                           'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-msc-social-sciences'): {'fill': '١- اختر الكلية/الدرجة المذكورة '
                                                                  '٢- قدم قبول الدراسات العليا ثم '
                                                                  'المنحة ٣- ارفع الشهادات وكشوف '
                                                                  'الدرجات',
                                                          'note': 'منحة واحدة بمسارات كليات؛ '
                                                                  'اختيار الكلية داخل التقديم',
                                                          'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                          'where': 'صفحة Excellence Scholarship '
                                                                   'جامعة الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-business'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-education'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                            'قبول الدراسات العليا ثم المنحة ٣- '
                                                            'ارفع الشهادات وكشوف الدرجات',
                                                    'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                            'الكلية داخل التقديم',
                                                    'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                    'where': 'صفحة Excellence Scholarship جامعة '
                                                             'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-engineering'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- '
                                                              'قدم قبول الدراسات العليا ثم المنحة '
                                                              '٣- ارفع الشهادات وكشوف الدرجات',
                                                      'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                              'الكلية داخل التقديم',
                                                      'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                      'where': 'صفحة Excellence Scholarship جامعة '
                                                               'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-medicine'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-pharmacy'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                           'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                           'الشهادات وكشوف الدرجات',
                                                   'note': 'منحة واحدة بمسارات كليات؛ اختيار '
                                                           'الكلية داخل التقديم',
                                                   'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                   'where': 'صفحة Excellence Scholarship جامعة '
                                                            'الكويت'},
 ('kuwait', 'kuwait-ku-excellence-phd-science'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم '
                                                          'قبول الدراسات العليا ثم المنحة ٣- ارفع '
                                                          'الشهادات وكشوف الدرجات',
                                                  'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                          'داخل التقديم',
                                                  'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                                  'where': 'صفحة Excellence Scholarship جامعة '
                                                           'الكويت'},
 ('kuwait', 'kuwait-ku-faculty'): {'fill': '١- اكتب «faculty professor» في خانة بحث الوظائف/المهنة '
                                           '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                           'الذاتية والشهادات',
                                   'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف عبر صاحب '
                                           'الشغل وتصريح PAM. اكتب الكلمة الإنجليزية في بحث جهة '
                                           'العمل.',
                                   'url': 'https://www.manpower.gov.kw/',
                                   'where': 'PAM Manpower + جهات التوظيف — ابحث: faculty '
                                            'professor'},
 ('kuwait', 'kuwait-ku-high-achieving-nonk'): {'fill': '١- اختر الكلية/الدرجة المذكورة ٢- قدم قبول '
                                                       'الدراسات العليا ثم المنحة ٣- ارفع الشهادات '
                                                       'وكشوف الدرجات',
                                               'note': 'منحة واحدة بمسارات كليات؛ اختيار الكلية '
                                                       'داخل التقديم',
                                               'url': 'https://cgs.ku.edu.kw/excellence-scholarship/',
                                               'where': 'صفحة Excellence Scholarship جامعة الكويت'},
 ('kuwait', 'kuwait-kuwait-airways-cabin'): {'fill': '١- اكتب «cabin crew» في بحث الوظائف ٢- افتح '
                                                     'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً '
                                                     'وارفع السيرة الذاتية والشهادات وقدم قبل '
                                                     'الإغلاق',
                                             'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                     'عرض عمل',
                                             'url': 'https://careers.kuwaitairways.com/',
                                             'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: cabin '
                                                      'crew'},
 ('kuwait', 'kuwait-logistics-driver-kuwait'): {'fill': '١- اكتب «logistics specialist» في خانة '
                                                        'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                        'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                        'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                        'الكلمة الإنجليزية في بحث جهة العمل.',
                                                'url': 'https://www.manpower.gov.kw/',
                                                'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                         'logistics specialist'},
 ('kuwait', 'kuwait-media-journalist-kuwait'): {'fill': '١- اكتب «media content» في بحث الوظائف ٢- '
                                                        'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                        'حساباً وارفع السيرة الذاتية والشهادات '
                                                        'وقدم قبل الإغلاق',
                                                'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع '
                                                        'مقابل عرض عمل',
                                                'url': 'https://career.media.gov.kw/',
                                                'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                         'media content'},
 ('kuwait', 'kuwait-mep-technician-kuwait'): {'fill': '١- اكتب «technician» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                      'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                      'الكلمة الإنجليزية في بحث جهة العمل.',
                                              'url': 'https://www.manpower.gov.kw/',
                                              'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                       'technician'},
 ('kuwait', 'kuwait-moh-doctor-kuwait'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- '
                                                  'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                  'الذاتية والشهادات',
                                          'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                  'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                  'الإنجليزية في بحث جهة العمل.',
                                          'url': 'https://www.manpower.gov.kw/',
                                          'where': 'PAM Manpower + جهات التوظيف — ابحث: doctor'},
 ('kuwait', 'kuwait-moh-nurse-kuwait'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- '
                                                 'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                 'الذاتية والشهادات',
                                         'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف عبر '
                                                 'صاحب الشغل وتصريح PAM. اكتب الكلمة الإنجليزية في '
                                                 'بحث جهة العمل.',
                                         'url': 'https://www.manpower.gov.kw/',
                                         'where': 'PAM Manpower + جهات التوظيف — ابحث: nurse'},
 ('kuwait', 'kuwait-pharmacist-kuwait'): {'fill': '١- اكتب «pharmacist» في خانة بحث الوظائف/المهنة '
                                                  '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                  'السيرة الذاتية والشهادات',
                                          'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                  'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                  'الإنجليزية في بحث جهة العمل.',
                                          'url': 'https://www.manpower.gov.kw/',
                                          'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                   'pharmacist'},
 ('kuwait', 'kuwait-private-hospital-nurse-kuwait'): {'fill': '١- اكتب «nurse» في خانة بحث '
                                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                              'افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'لا بحث وظائف عام قابل للربط '
                                                              'للأجانب؛ التوظيف عبر صاحب الشغل '
                                                              'وتصريح PAM. اكتب الكلمة الإنجليزية '
                                                              'في بحث جهة العمل.',
                                                      'url': 'https://www.manpower.gov.kw/',
                                                      'where': 'PAM Manpower + جهات التوظيف — '
                                                               'ابحث: nurse'},
 ('kuwait', 'kuwait-researcher-kisr'): {'fill': '١- اكتب «researcher» في بحث الوظائف ٢- افتح '
                                                'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع '
                                                'السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                        'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض '
                                                'عمل',
                                        'url': 'https://www.kisr.edu.kw/en/careers-training/job-opportunities/',
                                        'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: researcher'},
 ('kuwait', 'kuwait-retail-sales-kuwait'): {'fill': '١- اكتب «sales specialist» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                    'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                    'الإنجليزية في بحث جهة العمل.',
                                            'url': 'https://www.manpower.gov.kw/',
                                            'where': 'PAM Manpower + جهات التوظيف — ابحث: sales '
                                                     'specialist'},
 ('kuwait', 'kuwait-sales-engineer-kuwait'): {'fill': '١- اكتب «sales specialist» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                      'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                      'الكلمة الإنجليزية في بحث جهة العمل.',
                                              'url': 'https://www.manpower.gov.kw/',
                                              'where': 'PAM Manpower + جهات التوظيف — ابحث: sales '
                                                       'specialist'},
 ('kuwait', 'kuwait-school-teacher-kuwait'): {'fill': '١- اكتب «teacher» في بحث الوظائف ٢- افتح '
                                                      'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً '
                                                      'وارفع السيرة الذاتية والشهادات وقدم قبل '
                                                      'الإغلاق',
                                              'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                      'عرض عمل',
                                              'url': 'https://eservices.moe.edu.kw/jobs/',
                                              'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                       'teacher'},
 ('kuwait', 'kuwait-security-guard-kuwait'): {'fill': '١- اكتب «security guard» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                      'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                      'الكلمة الإنجليزية في بحث جهة العمل.',
                                              'url': 'https://www.manpower.gov.kw/',
                                              'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                       'security guard'},
 ('kuwait', 'kuwait-welder-pipefitter-kuwait'): {'fill': '١- اكتب «welder fabricator» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ '
                                                         'التوظيف عبر صاحب الشغل وتصريح PAM. اكتب '
                                                         'الكلمة الإنجليزية في بحث جهة العمل.',
                                                 'url': 'https://www.manpower.gov.kw/',
                                                 'where': 'PAM Manpower + جهات التوظيف — ابحث: '
                                                          'welder fabricator'},
 ('kuwait', 'kuwait-zain-telecom-kuwait'): {'fill': '١- اكتب «telecom engineer» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'لا بحث وظائف عام قابل للربط للأجانب؛ التوظيف '
                                                    'عبر صاحب الشغل وتصريح PAM. اكتب الكلمة '
                                                    'الإنجليزية في بحث جهة العمل.',
                                            'url': 'https://www.manpower.gov.kw/',
                                            'where': 'PAM Manpower + جهات التوظيف — ابحث: telecom '
                                                     'engineer'},
 ('kuwait', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                            'note': 'alias',
                            'url': 'https://www.moi.gov.kw',
                            'where': 'المصدر الرسمي'},
 ('kuwait', 'tourist-visa'): {'fill': '١- اختر جنسيتك ونوع الزيارة ٢- املأ بيانات الجواز والسفر ٣- '
                                      'ادفع واطبع التأشيرة إن كنت مؤهلاً إلكترونياً',
                              'note': '',
                              'url': 'https://evisa.moi.gov.kw/',
                              'where': 'eVisa الكويت الرسمية'},
 ('kuwait', 'visa-citizenship'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                          '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات '
                                          'وبطاقة مدنية ٣- التجديد/النقل من نفس الخدمات أو Sahel',
                                  'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة '
                                          'المحددة للإقامة لا الصفحة الرئيسية',
                                  'url': 'https://www.moi.gov.kw/main/eservices',
                                  'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-domestic-article20'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                                 '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص '
                                                 'وبصمات وبطاقة مدنية ٣- التجديد/النقل من نفس '
                                                 'الخدمات أو Sahel',
                                         'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط '
                                                 'الخدمة المحددة للإقامة لا الصفحة الرئيسية',
                                         'url': 'https://www.moi.gov.kw/main/eservices',
                                         'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-family-article22'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                               '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات '
                                               'وبطاقة مدنية ٣- التجديد/النقل من نفس الخدمات أو '
                                               'Sahel',
                                       'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة '
                                               'المحددة للإقامة لا الصفحة الرئيسية',
                                       'url': 'https://www.moi.gov.kw/main/eservices',
                                       'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-long-term-residence'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                                  '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص '
                                                  'وبصمات وبطاقة مدنية ٣- التجديد/النقل من نفس '
                                                  'الخدمات أو Sahel',
                                          'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط '
                                                  'الخدمة المحددة للإقامة لا الصفحة الرئيسية',
                                          'url': 'https://www.moi.gov.kw/main/eservices',
                                          'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-partner-article19'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                                '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص '
                                                'وبصمات وبطاقة مدنية ٣- التجديد/النقل من نفس '
                                                'الخدمات أو Sahel',
                                        'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط '
                                                'الخدمة المحددة للإقامة لا الصفحة الرئيسية',
                                        'url': 'https://www.moi.gov.kw/main/eservices',
                                        'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-self-sponsored-article24'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب '
                                                       'المادة (١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد '
                                                       'الدخول فحص وبصمات وبطاقة مدنية ٣- '
                                                       'التجديد/النقل من نفس الخدمات أو Sahel',
                                               'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ '
                                                       'رابط الخدمة المحددة للإقامة لا الصفحة '
                                                       'الرئيسية',
                                               'url': 'https://www.moi.gov.kw/main/eservices',
                                               'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-student-article23'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                                '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص '
                                                'وبصمات وبطاقة مدنية ٣- التجديد/النقل من نفس '
                                                'الخدمات أو Sahel',
                                        'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط '
                                                'الخدمة المحددة للإقامة لا الصفحة الرئيسية',
                                        'url': 'https://www.moi.gov.kw/main/eservices',
                                        'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-temporary-article14'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                                  '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص '
                                                  'وبصمات وبطاقة مدنية ٣- التجديد/النقل من نفس '
                                                  'الخدمات أو Sahel',
                                          'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط '
                                                  'الخدمة المحددة للإقامة لا الصفحة الرئيسية',
                                          'url': 'https://www.moi.gov.kw/main/eservices',
                                          'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-visit-tourist'): {'fill': '١- اختر جنسيتك ونوع الزيارة ٢- املأ بيانات الجواز '
                                            'والسفر ٣- ادفع واطبع التأشيرة إن كنت مؤهلاً '
                                            'إلكترونياً',
                                    'note': '',
                                    'url': 'https://evisa.moi.gov.kw/',
                                    'where': 'eVisa الكويت الرسمية'},
 ('kuwait', 'visa-work-article17'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                             '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات '
                                             'وبطاقة مدنية ٣- التجديد/النقل من نفس الخدمات أو '
                                             'Sahel',
                                     'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة '
                                             'المحددة للإقامة لا الصفحة الرئيسية',
                                     'url': 'https://www.moi.gov.kw/main/eservices',
                                     'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'visa-work-article18'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                             '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات '
                                             'وبطاقة مدنية ٣- التجديد/النقل من نفس الخدمات أو '
                                             'Sahel',
                                     'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة '
                                             'المحددة للإقامة لا الصفحة الرئيسية',
                                     'url': 'https://www.moi.gov.kw/main/eservices',
                                     'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('kuwait', 'work-visa'): {'fill': '١- الكفيل/صاحب الشغل يبدأ إذن الدخول حسب المادة '
                                   '(١٧/١٨/١٩/٢٠/٢٢/٢٣/٢٤/١٤) ٢- بعد الدخول فحص وبصمات وبطاقة '
                                   'مدنية ٣- التجديد/النقل من نفس الخدمات أو Sahel',
                           'note': 'الإقامة بالكفالة لا بنموذج فردي مفتوح؛ رابط الخدمة المحددة '
                                   'للإقامة لا الصفحة الرئيسية',
                           'url': 'https://www.moi.gov.kw/main/eservices',
                           'where': 'خدمات MOI الإلكترونية للإقامة'},
 ('malaysia', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                   'note': 'alias',
                                   'url': 'https://mm2h.gov.my/',
                                   'where': 'المصدر الرسمي'},
 ('malaysia', 'malaysia'): {'fill': 'اختر نوع التأشيرة واتبع الخطوات',
                            'note': '',
                            'url': 'https://esd.imi.gov.my/portal/latest-news/announcement/announcement-266-ep-salary-policy-2026/',
                            'where': 'المصدر الرسمي'},
 ('malaysia', 'malaysia-architect'): {'fill': '١- اكتب «architect» في خانة بحث الوظائف/المهنة ٢- '
                                              'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                              'الذاتية والشهادات',
                                      'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                              'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                              'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                              'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. توظيف '
                                              'الأجنبي يشترط إعلان الوظيفة على المنصة أولاً '
                                              'غالباً.',
                                      'url': 'https://candidates.myfuturejobs.gov.my/',
                                      'where': 'MYFutureJobs (PERKESO) — ابحث: architect'},
 ('malaysia', 'malaysia-aviation-maintenance'): {'fill': '١- اكتب «aviation engineer» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                         'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                         'ولا رابط كلمة عام موثق (يرد 403 على '
                                                         'الفحص الآلي). اكتب الكلمة الإنجليزية في '
                                                         'بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                                         'يشترط إعلان الوظيفة على المنصة أولاً '
                                                         'غالباً.',
                                                 'url': 'https://candidates.myfuturejobs.gov.my/',
                                                 'where': 'MYFutureJobs (PERKESO) — ابحث: aviation '
                                                          'engineer'},
 ('malaysia', 'malaysia-chef'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                         'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                         'والشهادات',
                                 'note': 'بوابة المرشحين الرسمية المرتبطة من myfuturejobs.gov.my؛ '
                                         'البحث بعد التسجيل ولا رابط كلمة عام موثق (يرد 403 على '
                                         'الفحص الآلي). اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                         'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على المنصة '
                                         'أولاً غالباً.',
                                 'url': 'https://candidates.myfuturejobs.gov.my/',
                                 'where': 'MYFutureJobs (PERKESO) — ابحث: chef'},
 ('malaysia', 'malaysia-civil-engineer'): {'fill': '١- اكتب «civil engineer» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                   'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                   'رابط كلمة عام موثق (يرد 403 على الفحص الآلي). '
                                                   'اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                                   'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                   'المنصة أولاً غالباً.',
                                           'url': 'https://candidates.myfuturejobs.gov.my/',
                                           'where': 'MYFutureJobs (PERKESO) — ابحث: civil '
                                                    'engineer'},
 ('malaysia', 'malaysia-content-moderation'): {'fill': '١- اكتب «content moderator» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                       'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                       'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                       'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                       'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                       'إعلان الوظيفة على المنصة أولاً غالباً.',
                                               'url': 'https://candidates.myfuturejobs.gov.my/',
                                               'where': 'MYFutureJobs (PERKESO) — ابحث: content '
                                                        'moderator'},
 ('malaysia', 'malaysia-customer-support-arabic'): {'fill': '١- اكتب «customer support Arabic» في '
                                                            'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                            'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                            'السيرة الذاتية والشهادات',
                                                    'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                            'myfuturejobs.gov.my؛ البحث بعد '
                                                            'التسجيل ولا رابط كلمة عام موثق (يرد '
                                                            '403 على الفحص الآلي). اكتب الكلمة '
                                                            'الإنجليزية في بحث الوظائف بعد الدخول. '
                                                            'توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                            'المنصة أولاً غالباً.',
                                                    'url': 'https://candidates.myfuturejobs.gov.my/',
                                                    'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                             'customer support Arabic'},
 ('malaysia', 'malaysia-cybersecurity'): {'fill': '١- اكتب «cybersecurity engineer» في خانة بحث '
                                                  'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                  'وقدم وارفع السيرة الذاتية والشهادات',
                                          'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                  'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                                  'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                                  'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. '
                                                  'توظيف الأجنبي يشترط إعلان الوظيفة على المنصة '
                                                  'أولاً غالباً.',
                                          'url': 'https://candidates.myfuturejobs.gov.my/',
                                          'where': 'MYFutureJobs (PERKESO) — ابحث: cybersecurity '
                                                   'engineer'},
 ('malaysia', 'malaysia-data-scientist'): {'fill': '١- اكتب «data scientist» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                   'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                   'رابط كلمة عام موثق (يرد 403 على الفحص الآلي). '
                                                   'اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                                   'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                   'المنصة أولاً غالباً.',
                                           'url': 'https://candidates.myfuturejobs.gov.my/',
                                           'where': 'MYFutureJobs (PERKESO) — ابحث: data '
                                                    'scientist'},
 ('malaysia', 'malaysia-doctor'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                           'والشهادات',
                                   'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                           'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط كلمة '
                                           'عام موثق (يرد 403 على الفحص الآلي). اكتب الكلمة '
                                           'الإنجليزية في بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                           'يشترط إعلان الوظيفة على المنصة أولاً غالباً.',
                                   'url': 'https://candidates.myfuturejobs.gov.my/',
                                   'where': 'MYFutureJobs (PERKESO) — ابحث: doctor'},
 ('malaysia', 'malaysia-electrical-engineer'): {'fill': '١- اكتب «electrical engineer» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                        'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                        'ولا رابط كلمة عام موثق (يرد 403 على الفحص '
                                                        'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                        'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                        'إعلان الوظيفة على المنصة أولاً غالباً.',
                                                'url': 'https://candidates.myfuturejobs.gov.my/',
                                                'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                         'electrical engineer'},
 ('malaysia', 'malaysia-finance-accounting'): {'fill': '١- اكتب «finance analyst» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                       'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                       'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                       'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                       'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                       'إعلان الوظيفة على المنصة أولاً غالباً.',
                                               'url': 'https://candidates.myfuturejobs.gov.my/',
                                               'where': 'MYFutureJobs (PERKESO) — ابحث: finance '
                                                        'analyst'},
 ('malaysia', 'malaysia-hospitality'): {'fill': '١- اكتب «hospitality manager» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                                'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                                'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. '
                                                'توظيف الأجنبي يشترط إعلان الوظيفة على المنصة '
                                                'أولاً غالباً.',
                                        'url': 'https://candidates.myfuturejobs.gov.my/',
                                        'where': 'MYFutureJobs (PERKESO) — ابحث: hospitality '
                                                 'manager'},
 ('malaysia', 'malaysia-hr-recruiter'): {'fill': '١- اكتب «HR recruiter» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                 'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                                 'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                                 'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. '
                                                 'توظيف الأجنبي يشترط إعلان الوظيفة على المنصة '
                                                 'أولاً غالباً.',
                                         'url': 'https://candidates.myfuturejobs.gov.my/',
                                         'where': 'MYFutureJobs (PERKESO) — ابحث: HR recruiter'},
 ('malaysia', 'malaysia-islamic-finance'): {'fill': '١- اكتب «finance analyst» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                    'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                    'رابط كلمة عام موثق (يرد 403 على الفحص الآلي). '
                                                    'اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                                    'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                    'المنصة أولاً غالباً.',
                                            'url': 'https://candidates.myfuturejobs.gov.my/',
                                            'where': 'MYFutureJobs (PERKESO) — ابحث: finance '
                                                     'analyst'},
 ('malaysia', 'malaysia-lecturer'): {'fill': '١- اكتب «lecturer» في خانة بحث الوظائف/المهنة ٢- '
                                             'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                             'الذاتية والشهادات',
                                     'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                             'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط كلمة '
                                             'عام موثق (يرد 403 على الفحص الآلي). اكتب الكلمة '
                                             'الإنجليزية في بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                             'يشترط إعلان الوظيفة على المنصة أولاً غالباً.',
                                     'url': 'https://candidates.myfuturejobs.gov.my/',
                                     'where': 'MYFutureJobs (PERKESO) — ابحث: lecturer'},
 ('malaysia', 'malaysia-legal-compliance'): {'fill': '١- اكتب «legal compliance» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                     'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                     'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                     'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                     'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                     'إعلان الوظيفة على المنصة أولاً غالباً.',
                                             'url': 'https://candidates.myfuturejobs.gov.my/',
                                             'where': 'MYFutureJobs (PERKESO) — ابحث: legal '
                                                      'compliance'},
 ('malaysia', 'malaysia-logistics'): {'fill': '١- اكتب «logistics specialist» في خانة بحث '
                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                              'وقدم وارفع السيرة الذاتية والشهادات',
                                      'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                              'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                              'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                              'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. توظيف '
                                              'الأجنبي يشترط إعلان الوظيفة على المنصة أولاً '
                                              'غالباً.',
                                      'url': 'https://candidates.myfuturejobs.gov.my/',
                                      'where': 'MYFutureJobs (PERKESO) — ابحث: logistics '
                                               'specialist'},
 ('malaysia', 'malaysia-marine-offshore'): {'fill': '١- اكتب «marine engineer» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                    'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                    'رابط كلمة عام موثق (يرد 403 على الفحص الآلي). '
                                                    'اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                                    'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                    'المنصة أولاً غالباً.',
                                            'url': 'https://candidates.myfuturejobs.gov.my/',
                                            'where': 'MYFutureJobs (PERKESO) — ابحث: marine '
                                                     'engineer'},
 ('malaysia', 'malaysia-mechanical-engineer'): {'fill': '١- اكتب «mechanical engineer» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                        'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                        'ولا رابط كلمة عام موثق (يرد 403 على الفحص '
                                                        'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                        'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                        'إعلان الوظيفة على المنصة أولاً غالباً.',
                                                'url': 'https://candidates.myfuturejobs.gov.my/',
                                                'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                         'mechanical engineer'},
 ('malaysia', 'malaysia-mis-master'): {'fill': '١- اختر Master/PhD ٢- املأ بيانات الجامعة '
                                               'والبرنامج ٣- ارفع الشهادات وخطة البحث والتوصيات',
                                       'note': '',
                                       'url': 'https://biasiswa.mohe.gov.my/INTER/index.php',
                                       'where': 'منصة MIS الرسمية MOHE'},
 ('malaysia', 'malaysia-mis-phd'): {'fill': '١- اختر Master/PhD ٢- املأ بيانات الجامعة والبرنامج '
                                            '٣- ارفع الشهادات وخطة البحث والتوصيات',
                                    'note': '',
                                    'url': 'https://biasiswa.mohe.gov.my/INTER/index.php',
                                    'where': 'منصة MIS الرسمية MOHE'},
 ('malaysia', 'malaysia-mtcp'): {'fill': '١- تأكد أن بلدك مؤهل ٢- اختر البرنامج ٣- ارفع الشهادات '
                                         'وخطاب جهة العمل',
                                 'note': '',
                                 'url': 'https://mtcp.kln.gov.my/scholarship',
                                 'where': 'صفحة MTCP الرسمية'},
 ('malaysia', 'malaysia-nurse'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                          'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'بوابة المرشحين الرسمية المرتبطة من myfuturejobs.gov.my؛ '
                                          'البحث بعد التسجيل ولا رابط كلمة عام موثق (يرد 403 على '
                                          'الفحص الآلي). اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                          'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على المنصة '
                                          'أولاً غالباً.',
                                  'url': 'https://candidates.myfuturejobs.gov.my/',
                                  'where': 'MYFutureJobs (PERKESO) — ابحث: nurse'},
 ('malaysia', 'malaysia-oil-gas'): {'fill': '١- اكتب «oil gas engineer» في خانة بحث الوظائف/المهنة '
                                            '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                            'الذاتية والشهادات',
                                    'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                            'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط كلمة '
                                            'عام موثق (يرد 403 على الفحص الآلي). اكتب الكلمة '
                                            'الإنجليزية في بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                            'يشترط إعلان الوظيفة على المنصة أولاً غالباً.',
                                    'url': 'https://candidates.myfuturejobs.gov.my/',
                                    'where': 'MYFutureJobs (PERKESO) — ابحث: oil gas engineer'},
 ('malaysia', 'malaysia-pharmacist'): {'fill': '١- اكتب «pharmacist» في خانة بحث الوظائف/المهنة ٢- '
                                               'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                               'الذاتية والشهادات',
                                       'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                               'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا رابط '
                                               'كلمة عام موثق (يرد 403 على الفحص الآلي). اكتب '
                                               'الكلمة الإنجليزية في بحث الوظائف بعد الدخول. توظيف '
                                               'الأجنبي يشترط إعلان الوظيفة على المنصة أولاً '
                                               'غالباً.',
                                       'url': 'https://candidates.myfuturejobs.gov.my/',
                                       'where': 'MYFutureJobs (PERKESO) — ابحث: pharmacist'},
 ('malaysia', 'malaysia-quality-engineer'): {'fill': '١- اكتب «quality engineer» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                     'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                     'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                     'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                     'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                     'إعلان الوظيفة على المنصة أولاً غالباً.',
                                             'url': 'https://candidates.myfuturejobs.gov.my/',
                                             'where': 'MYFutureJobs (PERKESO) — ابحث: quality '
                                                      'engineer'},
 ('malaysia', 'malaysia-quantity-surveyor'): {'fill': '١- اكتب «quantity surveyor» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                      'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                      'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                      'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                      'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                      'إعلان الوظيفة على المنصة أولاً غالباً.',
                                              'url': 'https://candidates.myfuturejobs.gov.my/',
                                              'where': 'MYFutureJobs (PERKESO) — ابحث: quantity '
                                                       'surveyor'},
 ('malaysia', 'malaysia-research-assistant-apu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.apu.edu.my/scholarships-financial-aids',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-heriot-watt-malaysia'): {'fill': '١- اختر المنحة/الدرجة '
                                                                            'المذكورة في عنوان '
                                                                            'الصفحة ٢- قدم القبول '
                                                                            'أولاً إن اشترط ٣- '
                                                                            'ارفع الشهادات وكشوف '
                                                                            'الدرجات والتوصيات قبل '
                                                                            'الموعد',
                                                                    'note': 'استُخرج الرابط من '
                                                                            'روابط الصفحة الرئيسية '
                                                                            'الرسمية للجامعة '
                                                                            '(scholarships/admissions)',
                                                                    'url': 'https://www.hw.ac.uk/malaysia/study/apply/academic-calendar',
                                                                    'where': 'صفحة المنح/القبول '
                                                                             'الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-iium'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                            'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                            'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                            'والتوصيات قبل الموعد',
                                                    'note': 'استُخرج الرابط من روابط الصفحة '
                                                            'الرئيسية الرسمية للجامعة '
                                                            '(scholarships/admissions)',
                                                    'url': 'https://division.iium.edu.my/finance/scholarship/',
                                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-inti'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                            'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                            'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                            'والتوصيات قبل الموعد',
                                                    'note': 'استُخرج الرابط من روابط الصفحة '
                                                            'الرئيسية الرسمية للجامعة '
                                                            '(scholarships/admissions)',
                                                    'url': 'https://newinti.edu.my/international-students/international-scholarship/',
                                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-limkokwing'): {'fill': '١- ادخل Admissions/Scholarships '
                                                                  'من القائمة ٢- اختر المنحة '
                                                                  'المذكورة ٣- ارفع الشهادات '
                                                                  'والتوصيات قبل الموعد',
                                                          'note': 'لم يُستخرج رابط منح عميق حي من '
                                                                  'الصفحة الرئيسية (حظر آلي/JS) — '
                                                                  'يبقى عاماً',
                                                          'url': 'https://www.limkokwing.net/',
                                                          'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-mmu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.mmu.edu.my/apply-now/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-monash-malaysia'): {'fill': '١- ادخل '
                                                                       'Admissions/Scholarships من '
                                                                       'القائمة ٢- اختر المنحة '
                                                                       'المذكورة ٣- ارفع الشهادات '
                                                                       'والتوصيات قبل الموعد',
                                                               'note': 'لم يُستخرج رابط منح عميق '
                                                                       'حي من الصفحة الرئيسية (حظر '
                                                                       'آلي/JS) — يبقى عاماً',
                                                               'url': 'https://www.monash.edu.my/',
                                                               'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-msu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www3.msu.edu.my/international-application/YMsmile-scholarship2025/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-nottingham-malaysia'): {'fill': '١- اختر المنحة/الدرجة '
                                                                           'المذكورة في عنوان '
                                                                           'الصفحة ٢- قدم القبول '
                                                                           'أولاً إن اشترط ٣- ارفع '
                                                                           'الشهادات وكشوف الدرجات '
                                                                           'والتوصيات قبل الموعد',
                                                                   'note': 'استُخرج الرابط من '
                                                                           'روابط الصفحة الرئيسية '
                                                                           'الرسمية للجامعة '
                                                                           '(scholarships/admissions)',
                                                                   'url': 'https://www.nottingham.edu.my/Study/Fees-and-Scholarships/Scholarships/Scholarships-financial-assistance.aspx',
                                                                   'where': 'صفحة المنح/القبول '
                                                                            'الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-segi'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                            'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                            'ارفع الشهادات والتوصيات قبل الموعد',
                                                    'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                            'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                    'url': 'https://www.segi.edu.my/',
                                                    'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-sunway'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                              'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                              'ارفع الشهادات والتوصيات قبل الموعد',
                                                      'note': 'لم يُستخرج رابط منح عميق حي من '
                                                              'الصفحة الرئيسية (حظر آلي/JS) — يبقى '
                                                              'عاماً',
                                                      'url': 'https://university.sunway.edu.my/',
                                                      'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-taylors'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                               'عنوان الصفحة ٢- قدم القبول أولاً '
                                                               'إن اشترط ٣- ارفع الشهادات وكشوف '
                                                               'الدرجات والتوصيات قبل الموعد',
                                                       'note': 'استُخرج الرابط من روابط الصفحة '
                                                               'الرئيسية الرسمية للجامعة '
                                                               '(scholarships/admissions)',
                                                       'url': 'https://university.taylors.edu.my/en/study/scholarships-and-financial-aid/undergraduate-scholarships.html',
                                                       'where': 'صفحة المنح/القبول الرسمية '
                                                                'للجامعة'},
 ('malaysia', 'malaysia-research-assistant-ucsi'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                            'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                            'ارفع الشهادات والتوصيات قبل الموعد',
                                                    'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                            'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                    'url': 'https://www.ucsiuniversity.edu.my/',
                                                    'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-uitm'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                            'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                            'ارفع الشهادات والتوصيات قبل الموعد',
                                                    'note': 'رابط قبول محدد تم التحقق منه حياً '
                                                            '(200)؛ اختر المنحة/البرنامج المذكور '
                                                            'داخل الصفحة',
                                                    'url': 'https://www.uitm.edu.my/admissions',
                                                    'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                             'للجامعة'},
 ('malaysia', 'malaysia-research-assistant-ukm'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.ukm.my/portal/admissions/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-ums'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                           'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                           'ارفع الشهادات والتوصيات قبل الموعد',
                                                   'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                           'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                   'url': 'https://www.ums.edu.my/',
                                                   'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-unikl'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                             'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                             'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                             'والتوصيات قبل الموعد',
                                                     'note': 'استُخرج الرابط من روابط الصفحة '
                                                             'الرئيسية الرسمية للجامعة '
                                                             '(scholarships/admissions)',
                                                     'url': 'https://www.unikl.edu.my/undergraduate-admission/',
                                                     'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-unimas'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                              'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                              'اشترط ٣- ارفع الشهادات وكشوف '
                                                              'الدرجات والتوصيات قبل الموعد',
                                                      'note': 'استُخرج الرابط من روابط الصفحة '
                                                              'الرئيسية الرسمية للجامعة '
                                                              '(scholarships/admissions) | تم '
                                                              'تصحيح رابط ميت 404 إلى الصفحة '
                                                              'الرسمية الحالية',
                                                      'url': 'https://www.unimas.my/admission',
                                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-upm'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://sgs.upm.edu.my/financial_assistance_scholarships-1893',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-usm'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.usm.my/admission',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-uthm'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                            'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                            'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                            'والتوصيات قبل الموعد',
                                                    'note': 'استُخرج الرابط من روابط الصفحة '
                                                            'الرئيسية الرسمية للجامعة '
                                                            '(scholarships/admissions)',
                                                    'url': 'https://www.uthm.edu.my/en/join-us/admission',
                                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-utm'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://admission.utm.my/scholarship-and-financial-aid/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-utp'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.utp.edu.my/admissions/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-research-assistant-uum'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                           'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                           'ارفع الشهادات والتوصيات قبل الموعد',
                                                   'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                           'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                   'url': 'https://www.uum.edu.my/',
                                                   'where': 'موقع الجامعة الرسمي'},
 ('malaysia', 'malaysia-research-assistant-xiamen-malaysia'): {'fill': '١- اختر المنحة/الدرجة '
                                                                       'المذكورة في عنوان الصفحة '
                                                                       '٢- قدم القبول أولاً إن '
                                                                       'اشترط ٣- ارفع الشهادات '
                                                                       'وكشوف الدرجات والتوصيات '
                                                                       'قبل الموعد',
                                                               'note': 'استُخرج الرابط من روابط '
                                                                       'الصفحة الرئيسية الرسمية '
                                                                       'للجامعة '
                                                                       '(scholarships/admissions)',
                                                               'url': 'https://www.xmu.edu.my/admissions/scholarships-financial-aid',
                                                               'where': 'صفحة المنح/القبول الرسمية '
                                                                        'للجامعة'},
 ('malaysia', 'malaysia-research-scientist'): {'fill': '١- اكتب «researcher» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                       'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                       'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                       'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                       'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                       'إعلان الوظيفة على المنصة أولاً غالباً.',
                                               'url': 'https://candidates.myfuturejobs.gov.my/',
                                               'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                        'researcher'},
 ('malaysia', 'malaysia-sales-marketing'): {'fill': '١- اكتب «sales marketing» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                    'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                    'رابط كلمة عام موثق (يرد 403 على الفحص الآلي). '
                                                    'اكتب الكلمة الإنجليزية في بحث الوظائف بعد '
                                                    'الدخول. توظيف الأجنبي يشترط إعلان الوظيفة على '
                                                    'المنصة أولاً غالباً.',
                                            'url': 'https://candidates.myfuturejobs.gov.my/',
                                            'where': 'MYFutureJobs (PERKESO) — ابحث: sales '
                                                     'marketing'},
 ('malaysia', 'malaysia-semiconductor-engineer'): {'fill': '١- اكتب «semiconductor engineer» في '
                                                           'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                           'السيرة الذاتية والشهادات',
                                                   'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                           'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                           'ولا رابط كلمة عام موثق (يرد 403 على '
                                                           'الفحص الآلي). اكتب الكلمة الإنجليزية '
                                                           'في بحث الوظائف بعد الدخول. توظيف '
                                                           'الأجنبي يشترط إعلان الوظيفة على المنصة '
                                                           'أولاً غالباً.',
                                                   'url': 'https://candidates.myfuturejobs.gov.my/',
                                                   'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                            'semiconductor engineer'},
 ('malaysia', 'malaysia-software-developer'): {'fill': '١- اكتب «software engineer» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                       'myfuturejobs.gov.my؛ البحث بعد التسجيل ولا '
                                                       'رابط كلمة عام موثق (يرد 403 على الفحص '
                                                       'الآلي). اكتب الكلمة الإنجليزية في بحث '
                                                       'الوظائف بعد الدخول. توظيف الأجنبي يشترط '
                                                       'إعلان الوظيفة على المنصة أولاً غالباً.',
                                               'url': 'https://candidates.myfuturejobs.gov.my/',
                                               'where': 'MYFutureJobs (PERKESO) — ابحث: software '
                                                        'engineer'},
 ('malaysia', 'malaysia-supply-chain-planner'): {'fill': '١- اكتب «supply chain planner» في خانة '
                                                         'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                         'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                         'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                         'ولا رابط كلمة عام موثق (يرد 403 على '
                                                         'الفحص الآلي). اكتب الكلمة الإنجليزية في '
                                                         'بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                                         'يشترط إعلان الوظيفة على المنصة أولاً '
                                                         'غالباً.',
                                                 'url': 'https://candidates.myfuturejobs.gov.my/',
                                                 'where': 'MYFutureJobs (PERKESO) — ابحث: supply '
                                                          'chain planner'},
 ('malaysia', 'malaysia-teacher-international'): {'fill': '١- اكتب «teacher» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'بوابة المرشحين الرسمية المرتبطة من '
                                                          'myfuturejobs.gov.my؛ البحث بعد التسجيل '
                                                          'ولا رابط كلمة عام موثق (يرد 403 على '
                                                          'الفحص الآلي). اكتب الكلمة الإنجليزية في '
                                                          'بحث الوظائف بعد الدخول. توظيف الأجنبي '
                                                          'يشترط إعلان الوظيفة على المنصة أولاً '
                                                          'غالباً.',
                                                  'url': 'https://candidates.myfuturejobs.gov.my/',
                                                  'where': 'MYFutureJobs (PERKESO) — ابحث: '
                                                           'teacher'},
 ('malaysia', 'malaysia-um-gras'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                            'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                            'والتوصيات قبل الموعد',
                                    'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                            'للجامعة (scholarships/admissions)',
                                    'url': 'https://aasd.um.edu.my/financial-aid-for-undergraduate',
                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'malaysia-um-umes-phd'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                                'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                                'الدرجات والتوصيات قبل الموعد',
                                        'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                'للجامعة (scholarships/admissions)',
                                        'url': 'https://aasd.um.edu.my/financial-aid-for-undergraduate',
                                        'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('malaysia', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                              'note': 'alias',
                              'url': 'https://educationmalaysia.gov.my/',
                              'where': 'المصدر الرسمي'},
 ('malaysia', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                'note': 'alias',
                                'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                'where': 'المصدر الرسمي'},
 ('malaysia', 'visa-citizenship'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع العقد '
                                            'والمؤهل وبيانات الشركة ٣- للمرافقين Dependant Pass من '
                                            'نفس الحساب',
                                    'note': '',
                                    'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                    'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-de-rantau'): {'fill': '١- تأكد من حد الدخل والعمل عن بُعد ٢- اضغط Apply وارفع '
                                          'العقد وكشوف الدخل والتأمين ٣- ادفع وتابع',
                                  'note': '',
                                  'url': 'https://www.mdec.my/md-programmes/digital-nomad-pass',
                                  'where': 'صفحة DE Rantau Nomad Pass MDEC'},
 ('malaysia', 'visa-dependant'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع العقد والمؤهل '
                                          'وبيانات الشركة ٣- للمرافقين Dependant Pass من نفس '
                                          'الحساب',
                                  'note': '',
                                  'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                  'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-employment-pass'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع العقد '
                                                'والمؤهل وبيانات الشركة ٣- للمرافقين Dependant '
                                                'Pass من نفس الحساب',
                                        'note': '',
                                        'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                        'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-mm2h'): {'fill': '١- اختر فئة MM2H وحد الوديعة/الدخل ٢- قدم عبر وكيل '
                                     'مرخص/المنصة ٣- ارفع إثبات الملاءة والفحص والسجل الجنائي',
                             'note': '',
                             'url': 'https://www.mm2h.gov.my/',
                             'where': 'MM2H الرسمي'},
 ('malaysia', 'visa-permanent-residence'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع '
                                                    'العقد والمؤهل وبيانات الشركة ٣- للمرافقين '
                                                    'Dependant Pass من نفس الحساب',
                                            'note': '',
                                            'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                            'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-professional-visit'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع '
                                                   'العقد والمؤهل وبيانات الشركة ٣- للمرافقين '
                                                   'Dependant Pass من نفس الحساب',
                                           'note': '',
                                           'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                           'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-spouse-ltsvp'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع العقد '
                                             'والمؤهل وبيانات الشركة ٣- للمرافقين Dependant Pass '
                                             'من نفس الحساب',
                                     'note': '',
                                     'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                     'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-student'): {'fill': '١- خد قبول مؤسسة وVAL عبر EMGS ٢- ارفع الشهادات والجواز '
                                        'والفحص ٣- قدم eVisa/تأشيرة طالب ثم تصريح إقامة بعد الوصول',
                                'note': '',
                                'url': 'https://educationmalaysia.gov.my/',
                                'where': 'Education Malaysia الرسمي'},
 ('malaysia', 'visa-temporary-employment'): {'fill': '١- صاحب الشغل المسجل يقدم عبر ESD ٢- ارفع '
                                                     'العقد والمؤهل وبيانات الشركة ٣- للمرافقين '
                                                     'Dependant Pass من نفس الحساب',
                                             'note': '',
                                             'url': 'https://esd.imi.gov.my/portal/expatriates/myxpats/key-services/employment-pass/',
                                             'where': 'خدمة Employment Pass ESD/MyXpats الرسمية'},
 ('malaysia', 'visa-visitor'): {'fill': '١- اختر جنسيتك ونوع eVisa ٢- ارفع الجواز والصورة وحجز '
                                        'السفر ٣- ادفع واطبع التأشيرة',
                                'note': '',
                                'url': 'https://malaysiavisa.imi.gov.my/evisa/evisa.jsp',
                                'where': 'eVISA ماليزيا الرسمية'},
 ('malaysia', 'work-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                             'note': 'alias',
                             'url': 'https://esd.imi.gov.my/portal/latest-news/announcement/announcement-266-ep-salary-policy-2026/',
                             'where': 'المصدر الرسمي'},
 ('oman', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                               'note': 'alias',
                               'url': 'https://investoman.om',
                               'where': 'المصدر الرسمي'},
 ('oman', 'oman'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- الكفيل/الجامعة/صاحب الشغل '
                            'يقدم عبر ROP/MOL ٣- فحص طبي وبطاقة إقامة بعد الدخول',
                    'note': '',
                    'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                    'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'oman-aircraft-engineer-oman'): {'fill': '١- اكتب «aircraft engineer» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                   'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                   'والتوظيف عبر صاحب الشغل. اكتب الكلمة '
                                                   'الإنجليزية في بحث الجهة.',
                                           'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                           'where': 'MOL Oman / gov.om — ابحث: aircraft engineer'},
 ('oman', 'oman-architect-oman'): {'fill': '١- اكتب «architect» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                           'والشهادات',
                                   'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                           'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                           'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                   'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                   'where': 'MOL Oman / gov.om — ابحث: architect'},
 ('oman', 'oman-auditor-senior-oman'): {'fill': '١- اكتب «auditor» في خانة بحث الوظائف/المهنة ٢- '
                                                'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                'الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: auditor'},
 ('oman', 'oman-banking-senior-oman'): {'fill': '١- اكتب «banking specialist» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: banking specialist'},
 ('oman', 'oman-chef-oman'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                      '٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                              'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن عمل)؛ لا '
                                      'بحث كلمات عام قابل للربط للأجانب، والتوظيف عبر صاحب الشغل. '
                                      'اكتب الكلمة الإنجليزية في بحث الجهة.',
                              'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                              'where': 'MOL Oman / gov.om — ابحث: chef'},
 ('oman', 'oman-civil-engineer-oman'): {'fill': '١- اكتب «civil engineer» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: civil engineer'},
 ('oman', 'oman-data-cyber-oman'): {'fill': '١- اكتب «data cybersecurity» في خانة بحث '
                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                            'وارفع السيرة الذاتية والشهادات',
                                    'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                            'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                            'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                    'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                    'where': 'MOL Oman / gov.om — ابحث: data cybersecurity'},
 ('oman', 'oman-doctor-oman'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                        'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                        'والشهادات',
                                'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن عمل)؛ '
                                        'لا بحث كلمات عام قابل للربط للأجانب، والتوظيف عبر صاحب '
                                        'الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                'where': 'MOL Oman / gov.om — ابحث: doctor'},
 ('oman', 'oman-domestic-worker-oman'): {'fill': '١- اكتب «domestic worker» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                 'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                 'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                 'في بحث الجهة.',
                                         'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                         'where': 'MOL Oman / gov.om — ابحث: domestic worker'},
 ('oman', 'oman-drilling-specialist-oman'): {'fill': '١- اكتب «drilling specialist» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة '
                                                     'البحث عن عمل)؛ لا بحث كلمات عام قابل للربط '
                                                     'للأجانب، والتوظيف عبر صاحب الشغل. اكتب '
                                                     'الكلمة الإنجليزية في بحث الجهة.',
                                             'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                             'where': 'MOL Oman / gov.om — ابحث: drilling '
                                                      'specialist'},
 ('oman', 'oman-gutech-alumni-msc-50'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                 'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                 'قبل الموعد',
                                         'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                 '(حظر آلي/JS) — يبقى عاماً',
                                         'url': 'https://www.gutech.edu.om',
                                         'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-gutech-daad-50'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                           'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                   'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                           'آلي/JS) — يبقى عاماً',
                                   'url': 'https://www.gutech.edu.om',
                                   'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-gutech-excellence-100'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                  'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                  'قبل الموعد',
                                          'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                  '(حظر آلي/JS) — يبقى عاماً',
                                          'url': 'https://www.gutech.edu.om',
                                          'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-gutech-merit-50'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                            'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                    'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                            'آلي/JS) — يبقى عاماً',
                                    'url': 'https://www.gutech.edu.om',
                                    'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-hotel-fb-manager-oman'): {'fill': '١- اكتب «hotel manager» في خانة بحث '
                                                  'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                  'وقدم وارفع السيرة الذاتية والشهادات',
                                          'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                  'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                  'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                  'في بحث الجهة.',
                                          'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                          'where': 'MOL Oman / gov.om — ابحث: hotel manager'},
 ('oman', 'oman-hse-engineer-oman'): {'fill': '١- اكتب «HSE engineer» في خانة بحث الوظائف/المهنة '
                                              '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                              'الذاتية والشهادات',
                                      'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                              'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                              'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث '
                                              'الجهة.',
                                      'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                      'where': 'MOL Oman / gov.om — ابحث: HSE engineer'},
 ('oman', 'oman-lab-radiographer-oman'): {'fill': '١- اكتب «radiographer laboratory» في خانة بحث '
                                                  'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                  'وقدم وارفع السيرة الذاتية والشهادات',
                                          'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                  'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                  'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                  'في بحث الجهة.',
                                          'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                          'where': 'MOL Oman / gov.om — ابحث: radiographer '
                                                   'laboratory'},
 ('oman', 'oman-marine-officer-oman'): {'fill': '١- اكتب «marine engineer» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: marine engineer'},
 ('oman', 'oman-moh-nurse-oman'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                           'والشهادات',
                                   'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                           'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                           'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                   'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                   'where': 'MOL Oman / gov.om — ابحث: nurse'},
 ('oman', 'oman-ocp-buraimi-business-health'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                        'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                        'الشهادات والتوصيات قبل الموعد',
                                                'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                        'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                                'url': 'https://www.uob.edu.om/admissions/',
                                                'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                         'للجامعة'},
 ('oman', 'oman-ocp-buraimi-engineering-ai'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                       '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                       'والتوصيات قبل الموعد',
                                               'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                       'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                               'url': 'https://www.uob.edu.om/admissions/',
                                               'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                        'للجامعة'},
 ('oman', 'oman-ocp-dhofar-business-humanities'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                           'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                           'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                           'والتوصيات قبل الموعد',
                                                   'note': 'استُخرج الرابط من روابط الصفحة '
                                                           'الرئيسية الرسمية للجامعة '
                                                           '(scholarships/admissions)',
                                                   'url': 'https://www.du.edu.om/postgraduate-admission/',
                                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-dhofar-engineering-it'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://www.du.edu.om/postgraduate-admission/',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-gcet-engineering'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                 '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                 'وكشوف الدرجات والتوصيات قبل الموعد',
                                         'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                 'للجامعة (scholarships/admissions)',
                                         'url': 'https://gcet.edu.om/en/admissions/gcet-scholarships-and-discount-policy/',
                                         'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-gulf-college-business'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                      '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                      'والتوصيات قبل الموعد',
                                              'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                      'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                              'url': 'https://www.gulfcollege.edu.om/admissions/',
                                              'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                       'للجامعة'},
 ('oman', 'oman-ocp-gulf-college-it'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                                'المنحة/البرنامج المذكور داخل الصفحة',
                                        'url': 'https://www.gulfcollege.edu.om/admissions/',
                                        'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-ocp-gutech-earth-mechanical'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                        'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                        'الشهادات والتوصيات قبل الموعد',
                                                'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                        'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                'url': 'https://www.gutech.edu.om',
                                                'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-ocp-majan-business'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                               'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                               'الموعد',
                                       'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                               '(حظر آلي/JS) — يبقى عاماً',
                                       'url': 'https://www.majan.edu.om',
                                       'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-ocp-majan-it'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                         'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                 'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                         'آلي/JS) — يبقى عاماً',
                                 'url': 'https://www.majan.edu.om',
                                 'where': 'موقع الجامعة الرسمي'},
 ('oman', 'oman-ocp-nizwa-engineering'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                  '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                  'وكشوف الدرجات والتوصيات قبل الموعد',
                                          'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                  'للجامعة (scholarships/admissions)',
                                          'url': 'https://elearning.unizwa.edu.om/EduWaveHE/EduWaveHEAdmission/MainPage.aspx',
                                          'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-nizwa-it-business'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                  '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                  'وكشوف الدرجات والتوصيات قبل الموعد',
                                          'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                  'للجامعة (scholarships/admissions)',
                                          'url': 'https://elearning.unizwa.edu.om/EduWaveHE/EduWaveHEAdmission/MainPage.aspx',
                                          'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-sharqiyah-ai-cyber'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                   '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                   'وكشوف الدرجات والتوصيات قبل الموعد',
                                           'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                   'الرسمية للجامعة (scholarships/admissions)',
                                           'url': 'https://www.asu.edu.om/Page/Details/162?International '
                                                  'Undergraduate Scholarships',
                                           'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-ocp-sharqiyah-health-law-business'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                              'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                              'اشترط ٣- ارفع الشهادات وكشوف '
                                                              'الدرجات والتوصيات قبل الموعد',
                                                      'note': 'استُخرج الرابط من روابط الصفحة '
                                                              'الرئيسية الرسمية للجامعة '
                                                              '(scholarships/admissions)',
                                                      'url': 'https://www.asu.edu.om/Page/Details/162?International '
                                                             'Undergraduate Scholarships',
                                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('oman', 'oman-oman-air-cabin'): {'fill': '١- اكتب «cabin crew» في بحث الوظائف ٢- افتح الإعلان '
                                           'واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع السيرة '
                                           'الذاتية والشهادات وقدم قبل الإغلاق',
                                   'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض عمل',
                                   'url': 'https://www.omanair.com/en/careers',
                                   'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: cabin crew'},
 ('oman', 'oman-oman-lng-engineer'): {'fill': '١- اكتب «oman oman lng engineer» في خانة بحث '
                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                              'وقدم وارفع السيرة الذاتية والشهادات',
                                      'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                              'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                              'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث '
                                              'الجهة.',
                                      'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                      'where': 'MOL Oman / gov.om — ابحث: oman oman lng engineer'},
 ('oman', 'oman-omantel-telecom-oman'): {'fill': '١- اكتب «telecom engineer» في بحث الوظائف ٢- '
                                                 'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً '
                                                 'وارفع السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                         'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض '
                                                 'عمل',
                                         'url': 'https://www.omantel.om/en/about-us/careers/overview',
                                         'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: telecom '
                                                  'engineer'},
 ('oman', 'oman-oq-process-engineer'): {'fill': '١- اكتب «process engineer» في بحث الوظائف ٢- افتح '
                                                'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع '
                                                'السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                        'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض '
                                                'عمل',
                                        'url': 'https://www.oq.com/careers',
                                        'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: process '
                                                 'engineer'},
 ('oman', 'oman-pdo-petroleum-engineer'): {'fill': '١- اكتب «petroleum engineer» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                   'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                   'والتوظيف عبر صاحب الشغل. اكتب الكلمة '
                                                   'الإنجليزية في بحث الجهة.',
                                           'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                           'where': 'MOL Oman / gov.om — ابحث: petroleum engineer'},
 ('oman', 'oman-pharmacist-oman'): {'fill': '١- اكتب «pharmacist» في خانة بحث الوظائف/المهنة ٢- '
                                            'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                            'الذاتية والشهادات',
                                    'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                            'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                            'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                    'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                    'where': 'MOL Oman / gov.om — ابحث: pharmacist'},
 ('oman', 'oman-port-logistics-oman'): {'fill': '١- اكتب «logistics specialist» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: logistics specialist'},
 ('oman', 'oman-quantity-surveyor-oman'): {'fill': '١- اكتب «quantity surveyor» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                   'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                   'والتوظيف عبر صاحب الشغل. اكتب الكلمة '
                                                   'الإنجليزية في بحث الجهة.',
                                           'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                           'where': 'MOL Oman / gov.om — ابحث: quantity surveyor'},
 ('oman', 'oman-renewable-hydrogen-oman'): {'fill': '١- اكتب «renewable energy engineer» في خانة '
                                                    'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة '
                                                    'البحث عن عمل)؛ لا بحث كلمات عام قابل للربط '
                                                    'للأجانب، والتوظيف عبر صاحب الشغل. اكتب الكلمة '
                                                    'الإنجليزية في بحث الجهة.',
                                            'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                            'where': 'MOL Oman / gov.om — ابحث: renewable energy '
                                                     'engineer'},
 ('oman', 'oman-researcher-oman'): {'fill': '١- اكتب «researcher» في خانة بحث الوظائف/المهنة ٢- '
                                            'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                            'الذاتية والشهادات',
                                    'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                            'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، والتوظيف '
                                            'عبر صاحب الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                    'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                    'where': 'MOL Oman / gov.om — ابحث: researcher'},
 ('oman', 'oman-sales-engineer-oman'): {'fill': '١- اكتب «sales specialist» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: sales specialist'},
 ('oman', 'oman-school-teacher-oman'): {'fill': '١- اكتب «teacher» في خانة بحث الوظائف/المهنة ٢- '
                                                'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                'الذاتية والشهادات',
                                        'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن '
                                                'عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                'والتوظيف عبر صاحب الشغل. اكتب الكلمة الإنجليزية '
                                                'في بحث الجهة.',
                                        'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                        'where': 'MOL Oman / gov.om — ابحث: teacher'},
 ('oman', 'oman-squ-faculty'): {'fill': '١- اكتب «faculty professor» في خانة بحث الوظائف/المهنة ٢- '
                                        'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                        'والشهادات',
                                'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                        'المنحة/البرنامج المذكور داخل الصفحة',
                                'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-agriculture-marine'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                       '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                       'والتوصيات قبل الموعد',
                                               'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                       'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                               'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                               'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                        'للجامعة'},
 ('oman', 'oman-squ-msc-arts'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                         'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                 'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                         'المنحة/البرنامج المذكور داخل الصفحة',
                                 'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                 'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-business'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                             'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                             'الموعد',
                                     'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                             'المنحة/البرنامج المذكور داخل الصفحة',
                                     'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                     'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-economics'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                              'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                              'الموعد',
                                      'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                              'المنحة/البرنامج المذكور داخل الصفحة',
                                      'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                      'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-education'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                              'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                              'الموعد',
                                      'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                              'المنحة/البرنامج المذكور داخل الصفحة',
                                      'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                      'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-engineering'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                                'المنحة/البرنامج المذكور داخل الصفحة',
                                        'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                        'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-law'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر المنحة '
                                        'المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                        'المنحة/البرنامج المذكور داخل الصفحة',
                                'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-medicine'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                             'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                             'الموعد',
                                     'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                             'المنحة/البرنامج المذكور داخل الصفحة',
                                     'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                     'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-nursing'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                            'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                    'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                            'المنحة/البرنامج المذكور داخل الصفحة',
                                    'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                    'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-msc-science'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                            'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                    'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                            'المنحة/البرنامج المذكور داخل الصفحة',
                                    'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                    'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('oman', 'oman-squ-phd-support-engineering'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                        'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                        'الشهادات والتوصيات قبل الموعد',
                                                'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                        'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                                'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                                'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                         'للجامعة'},
 ('oman', 'oman-squ-phd-support-medicine'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                     '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                     'والتوصيات قبل الموعد',
                                             'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ '
                                                     'اختر المنحة/البرنامج المذكور داخل الصفحة',
                                             'url': 'https://www.squ.edu.om/About/University-Administration/Office-of-the-DVC-Postgraduate-Studies-and-Research',
                                             'where': 'صفحة القبول/الدراسات العليا الرسمية '
                                                      'للجامعة'},
 ('oman', 'oman-utas-lecturer'): {'fill': '١- اكتب «lecturer» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                          'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث عن عمل)؛ '
                                          'لا بحث كلمات عام قابل للربط للأجانب، والتوظيف عبر صاحب '
                                          'الشغل. اكتب الكلمة الإنجليزية في بحث الجهة.',
                                  'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                  'where': 'MOL Oman / gov.om — ابحث: lecturer'},
 ('oman', 'oman-welder-pipefitter-oman'): {'fill': '١- اكتب «welder fabricator» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'خدمة باحث عن عمل رسمية محددة (تفعيل حالة البحث '
                                                   'عن عمل)؛ لا بحث كلمات عام قابل للربط للأجانب، '
                                                   'والتوظيف عبر صاحب الشغل. اكتب الكلمة '
                                                   'الإنجليزية في بحث الجهة.',
                                           'url': 'https://www.mol.gov.om/manpoweralleservices/details/activate-job-seeking-status-341',
                                           'where': 'MOL Oman / gov.om — ابحث: welder fabricator'},
 ('oman', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                          'note': 'alias',
                          'url': 'https://www.rop.gov.om',
                          'where': 'المصدر الرسمي'},
 ('oman', 'tourist-visa'): {'fill': '١- اختر نوع التأشيرة حسب جنسيتك ٢- املأ بيانات الجواز والسفر '
                                    'وارفع الصورة ٣- ادفع واطبع eVisa',
                            'note': '',
                            'url': 'https://evisa.rop.gov.om/types-of-visa',
                            'where': 'أنواع eVisa عُمان الرسمية'},
 ('oman', 'visa-citizenship'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                        'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي '
                                        'وبطاقة إقامة بعد الدخول',
                                'note': '',
                                'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-domestic-worker'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                            'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي '
                                            'وبطاقة إقامة بعد الدخول',
                                    'note': '',
                                    'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                    'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-express-gcc'): {'fill': '١- اختر نوع التأشيرة حسب جنسيتك ٢- املأ بيانات الجواز '
                                        'والسفر وارفع الصورة ٣- ادفع واطبع eVisa',
                                'note': '',
                                'url': 'https://evisa.rop.gov.om/types-of-visa',
                                'where': 'أنواع eVisa عُمان الرسمية'},
 ('oman', 'visa-family-joining'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                           'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي '
                                           'وبطاقة إقامة بعد الدخول',
                                   'note': '',
                                   'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                   'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-golden-residency'): {'fill': '١- اختر مسار المستثمر/الإقامة الطويلة ٢- سجل '
                                             'الشركة/الاستثمار ٣- ارفع السجل وإثبات الاستثمار '
                                             'والجواز',
                                     'note': 'الموقع الرسمي للاستثمار؛ النموذج بعد تسجيل المستثمر',
                                     'url': 'https://investoman.om/',
                                     'where': 'Invest Oman الرسمي (الإقامة الذهبية/الاستثمار)'},
 ('oman', 'visa-investor-company'): {'fill': '١- اختر مسار المستثمر/الإقامة الطويلة ٢- سجل '
                                             'الشركة/الاستثمار ٣- ارفع السجل وإثبات الاستثمار '
                                             'والجواز',
                                     'note': 'الموقع الرسمي للاستثمار؛ النموذج بعد تسجيل المستثمر',
                                     'url': 'https://investoman.om/',
                                     'where': 'Invest Oman الرسمي (الإقامة الذهبية/الاستثمار)'},
 ('oman', 'visa-property-owner-itc'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                               'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص '
                                               'طبي وبطاقة إقامة بعد الدخول',
                                       'note': '',
                                       'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                       'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-student'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                    'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي وبطاقة '
                                    'إقامة بعد الدخول',
                            'note': '',
                            'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                            'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-temporary-work'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                           'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي '
                                           'وبطاقة إقامة بعد الدخول',
                                   'note': '',
                                   'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                   'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'visa-tourist-evisa'): {'fill': '١- اختر نوع التأشيرة حسب جنسيتك ٢- املأ بيانات الجواز '
                                          'والسفر وارفع الصورة ٣- ادفع واطبع eVisa',
                                  'note': '',
                                  'url': 'https://evisa.rop.gov.om/types-of-visa',
                                  'where': 'أنواع eVisa عُمان الرسمية'},
 ('oman', 'visa-work-employment'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- '
                                            'الكفيل/الجامعة/صاحب الشغل يقدم عبر ROP/MOL ٣- فحص طبي '
                                            'وبطاقة إقامة بعد الدخول',
                                    'note': '',
                                    'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                                    'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('oman', 'work-visa'): {'fill': '١- اختر نوع التأشيرة/الإقامة من القائمة ٢- الكفيل/الجامعة/صاحب '
                                 'الشغل يقدم عبر ROP/MOL ٣- فحص طبي وبطاقة إقامة بعد الدخول',
                         'note': '',
                         'url': 'https://www.rop.gov.om/english/dg_pr_visas.html',
                         'where': 'صفحة تأشيرات وإقامات شرطة عُمان ROP'},
 ('qatar', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                'note': 'alias',
                                'url': 'https://hukoomi.gov.qa',
                                'where': 'المصدر الرسمي'},
 ('qatar', 'qatar'): {'fill': '١- صاحب الشغل/الكفيل يقدم عبر Metrash/MOI ٢- يرفع العقد وبيانات '
                              'العامل ٣- بعد الدخول: فحص طبي وبصمات وQID',
                      'note': '',
                      'url': 'https://hukoomi.gov.qa/en/services/apply-for-issuing-instant-residence-approval',
                      'where': 'خدمة إصدار موافقة الإقامة الفورية Hukoomi'},
 ('qatar', 'qatar-accountant-qatar'): {'fill': '١- اكتب «accountant» في خانة بحث الوظائف/المهنة ٢- '
                                               'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                               'الذاتية والشهادات',
                                       'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي يقدم '
                                               'لدى الجهة (QatarEnergy/Hamad/QF...) — روابط الجهات '
                                               'في LINKS حيث توفرت، وإلا صفحة التوظيف الرسمية '
                                               'Hukoomi مع كلمة البحث.',
                                       'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                       'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                'accountant'},
 ('qatar', 'qatar-arabic-non-native-qu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                   '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                   'وكشوف الدرجات والتوصيات قبل الموعد',
                                           'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                   'الرسمية للجامعة (scholarships/admissions)',
                                           'url': 'https://www.qu.edu.qa/ar/students/admission/undergraduate',
                                           'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-ashghal-civil-engineer'): {'fill': '١- اكتب «civil engineer» في بحث الوظائف ٢- '
                                                     'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                     'حساباً وارفع السيرة الذاتية والشهادات وقدم '
                                                     'قبل الإغلاق',
                                             'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                     'عرض عمل',
                                             'url': 'https://www.ashghal.gov.qa/en/Careers/Pages/default.aspx',
                                             'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: civil '
                                                      'engineer'},
 ('qatar', 'qatar-banking-finance-qatar'): {'fill': '١- اكتب «finance analyst» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                    'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                    'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                    'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                            'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                            'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                     'finance analyst'},
 ('qatar', 'qatar-chef-qatar'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                         'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                         'والشهادات',
                                 'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي يقدم لدى '
                                         'الجهة (QatarEnergy/Hamad/QF...) — روابط الجهات في LINKS '
                                         'حيث توفرت، وإلا صفحة التوظيف الرسمية Hukoomi مع كلمة '
                                         'البحث.',
                                 'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                 'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: chef'},
 ('qatar', 'qatar-cmu-qatar-aid'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                            'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                    'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                            'المنحة/البرنامج المذكور داخل الصفحة',
                                    'url': 'https://www.qatar.cmu.edu/admission/',
                                    'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('qatar', 'qatar-construction-project-manager'): {'fill': '١- اكتب «construction worker» في خانة '
                                                           'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'Kawader للقطريين وأبناء القطريات فقط؛ '
                                                           'الأجنبي يقدم لدى الجهة '
                                                           '(QatarEnergy/Hamad/QF...) — روابط '
                                                           'الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                           'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                                   'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                                   'where': 'Hukoomi Kawader + جهات التوظيف — '
                                                            'ابحث: construction worker'},
 ('qatar', 'qatar-doha-institute-sanad'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                                   'المنحة/البرنامج المذكور داخل الصفحة',
                                           'url': 'https://www.dohainstitute.edu.qa/EN/Admissions/Pages/default.aspx',
                                           'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('qatar', 'qatar-doha-institute-tamim'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                                   'المنحة/البرنامج المذكور داخل الصفحة',
                                           'url': 'https://www.dohainstitute.edu.qa/EN/Admissions/Pages/default.aspx',
                                           'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('qatar', 'qatar-domestic-worker-qatar'): {'fill': '١- اكتب «domestic worker» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                    'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                    'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                    'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                            'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                            'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                     'domestic worker'},
 ('qatar', 'qatar-driver-heavy-qatar'): {'fill': '١- اكتب «heavy driver» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                 'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — روابط '
                                                 'الجهات في LINKS حيث توفرت، وإلا صفحة التوظيف '
                                                 'الرسمية Hukoomi مع كلمة البحث.',
                                         'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                         'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: heavy '
                                                  'driver'},
 ('qatar', 'qatar-georgetown-qatar-aid'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                   '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                   'وكشوف الدرجات والتوصيات قبل الموعد',
                                           'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                   'الرسمية للجامعة (scholarships/admissions)',
                                           'url': 'https://www.qatar.georgetown.edu/admissions/financial-aid/',
                                           'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-hamad-airport-operations'): {'fill': '١- اكتب «port logistics» في بحث الوظائف ٢- '
                                                       'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                       'حساباً وارفع السيرة الذاتية والشهادات وقدم '
                                                       'قبل الإغلاق',
                                               'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع '
                                                       'مقابل عرض عمل',
                                               'url': 'https://careers.qatarairways.com/Global/hia',
                                               'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: port '
                                                        'logistics'},
 ('qatar', 'qatar-hamad-doctor'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                           'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                           'والشهادات',
                                   'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي يقدم لدى '
                                           'الجهة (QatarEnergy/Hamad/QF...) — روابط الجهات في '
                                           'LINKS حيث توفرت، وإلا صفحة التوظيف الرسمية Hukoomi مع '
                                           'كلمة البحث.',
                                   'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                   'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: doctor'},
 ('qatar', 'qatar-hamad-nurse'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                          'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي يقدم لدى '
                                          'الجهة (QatarEnergy/Hamad/QF...) — روابط الجهات في LINKS '
                                          'حيث توفرت، وإلا صفحة التوظيف الرسمية Hukoomi مع كلمة '
                                          'البحث.',
                                  'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                  'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: nurse'},
 ('qatar', 'qatar-hbku-ma-shape'): {'fill': '١- اختر البرنامج ٢- قدم عبر بوابة القبول واطلب '
                                            'التمويل ٣- ارفع الشهادات والتوصيات',
                                    'note': '',
                                    'url': 'https://www.hbku.edu.qa/scholarship',
                                    'where': 'صفحة منح HBKU'},
 ('qatar', 'qatar-hbku-msc-stem'): {'fill': '١- اختر البرنامج ٢- قدم عبر بوابة القبول واطلب '
                                            'التمويل ٣- ارفع الشهادات والتوصيات',
                                    'note': '',
                                    'url': 'https://www.hbku.edu.qa/scholarship',
                                    'where': 'صفحة منح HBKU'},
 ('qatar', 'qatar-hbku-phd'): {'fill': '١- اختر البرنامج ٢- قدم عبر بوابة القبول واطلب التمويل ٣- '
                                       'ارفع الشهادات والتوصيات',
                               'note': '',
                               'url': 'https://www.hbku.edu.qa/scholarship',
                               'where': 'صفحة منح HBKU'},
 ('qatar', 'qatar-hotel-hospitality-qatar'): {'fill': '١- اكتب «hospitality manager» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'Kawader للقطريين وأبناء القطريات فقط؛ '
                                                      'الأجنبي يقدم لدى الجهة '
                                                      '(QatarEnergy/Hamad/QF...) — روابط الجهات في '
                                                      'LINKS حيث توفرت، وإلا صفحة التوظيف الرسمية '
                                                      'Hukoomi مع كلمة البحث.',
                                              'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                              'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                       'hospitality manager'},
 ('qatar', 'qatar-it-software-qatar'): {'fill': '١- اكتب «software engineer» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — روابط '
                                                'الجهات في LINKS حيث توفرت، وإلا صفحة التوظيف '
                                                'الرسمية Hukoomi مع كلمة البحث.',
                                        'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                        'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: software '
                                                 'engineer'},
 ('qatar', 'qatar-kahramaa-electrical'): {'fill': '١- اكتب «electrical engineer» في بحث الوظائف ٢- '
                                                  'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                  'حساباً وارفع السيرة الذاتية والشهادات وقدم قبل '
                                                  'الإغلاق',
                                          'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض '
                                                  'عمل',
                                          'url': 'https://www.km.qa/Careers/Pages/default.aspx',
                                          'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                   'electrical engineer'},
 ('qatar', 'qatar-logistics-hamad-port'): {'fill': '١- اكتب «logistics specialist» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                   'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                   'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                   'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                           'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                           'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                    'logistics specialist'},
 ('qatar', 'qatar-lusail-university-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                            'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                            'اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                                            'والتوصيات قبل الموعد',
                                                    'note': 'استُخرج الرابط من روابط الصفحة '
                                                            'الرئيسية الرسمية للجامعة '
                                                            '(scholarships/admissions)',
                                                    'url': 'https://lu.edu.qa/admissions.php',
                                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-media-journalist-qatar'): {'fill': '١- اكتب «media content» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'Kawader للقطريين وأبناء القطريات فقط؛ '
                                                     'الأجنبي يقدم لدى الجهة '
                                                     '(QatarEnergy/Hamad/QF...) — روابط الجهات في '
                                                     'LINKS حيث توفرت، وإلا صفحة التوظيف الرسمية '
                                                     'Hukoomi مع كلمة البحث.',
                                             'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                             'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                      'media content'},
 ('qatar', 'qatar-northwestern-qatar-aid'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                     'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                     'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                             'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                     'الرسمية للجامعة (scholarships/admissions)',
                                             'url': 'https://www.qatar.northwestern.edu/admissions/undergraduate/application.html',
                                             'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-ooredoo-telecom'): {'fill': '١- اكتب «telecom engineer» في بحث الوظائف ٢- افتح '
                                              'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع '
                                              'السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                      'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض عمل',
                                      'url': 'https://www.ooredoo.qa/web/en/careers/',
                                      'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: telecom '
                                               'engineer'},
 ('qatar', 'qatar-phcc-primary-care'): {'fill': '١- اكتب «primary care doctor» في بحث الوظائف ٢- '
                                                'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً '
                                                'وارفع السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                        'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض '
                                                'عمل',
                                        'url': 'https://www.phcc.gov.qa/careers',
                                        'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: primary '
                                                 'care doctor'},
 ('qatar', 'qatar-qatar-airways-cabin-crew'): {'fill': '١- اكتب «cabin crew» في بحث الوظائف ٢- '
                                                       'افتح الإعلان واقرأ الشروط والموعد ٣- أنشئ '
                                                       'حساباً وارفع السيرة الذاتية والشهادات وقدم '
                                                       'قبل الإغلاق',
                                               'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع '
                                                       'مقابل عرض عمل',
                                               'url': 'https://careers.qatarairways.com/Global/hia',
                                               'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                        'cabin crew'},
 ('qatar', 'qatar-qatar-airways-engineer'): {'fill': '١- اكتب «qatar qatar airways engineer» في '
                                                     'بحث الوظائف ٢- افتح الإعلان واقرأ الشروط '
                                                     'والموعد ٣- أنشئ حساباً وارفع السيرة الذاتية '
                                                     'والشهادات وقدم قبل الإغلاق',
                                             'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                     'عرض عمل',
                                             'url': 'https://careers.qatarairways.com/Global/hia',
                                             'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: qatar '
                                                      'qatar airways engineer'},
 ('qatar', 'qatar-qatar-foundation-education'): {'fill': '١- اكتب «education specialist» في بحث '
                                                         'الوظائف ٢- افتح الإعلان واقرأ الشروط '
                                                         'والموعد ٣- أنشئ حساباً وارفع السيرة '
                                                         'الذاتية والشهادات وقدم قبل الإغلاق',
                                                 'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع '
                                                         'مقابل عرض عمل',
                                                 'url': 'https://www.qf.org.qa/careers',
                                                 'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                          'education specialist'},
 ('qatar', 'qatar-qatar-rail-engineer'): {'fill': '١- اكتب «qatar qatar rail engineer» في خانة بحث '
                                                  'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                  'وقدم وارفع السيرة الذاتية والشهادات',
                                          'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                  'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                  'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                  'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                          'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                          'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: qatar '
                                                   'qatar rail engineer'},
 ('qatar', 'qatar-qatarenergy-hse'): {'fill': '١- اكتب «HSE engineer» في بحث الوظائف ٢- افتح '
                                              'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع '
                                              'السيرة الذاتية والشهادات وقدم قبل الإغلاق',
                                      'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض عمل',
                                      'url': 'https://careerportal.qatarenergy.qa/',
                                      'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: HSE engineer'},
 ('qatar', 'qatar-qatarenergy-process-engineer'): {'fill': '١- اكتب «process engineer» في بحث '
                                                           'الوظائف ٢- افتح الإعلان واقرأ الشروط '
                                                           'والموعد ٣- أنشئ حساباً وارفع السيرة '
                                                           'الذاتية والشهادات وقدم قبل الإغلاق',
                                                   'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع '
                                                           'مقابل عرض عمل',
                                                   'url': 'https://careerportal.qatarenergy.qa/',
                                                   'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                            'process engineer'},
 ('qatar', 'qatar-qf-education-city-aid'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                    'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                    'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                            'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                    'الرسمية للجامعة (scholarships/admissions)',
                                            'url': 'https://www.qf.org.qa/education/higher-education/financial-aid',
                                            'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-qu-faculty'): {'fill': '١- اكتب «faculty professor» في بحث الوظائف ٢- افتح '
                                         'الإعلان واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع السيرة '
                                         'الذاتية والشهادات وقدم قبل الإغلاق',
                                 'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض عمل',
                                 'url': 'https://careers.qu.edu.qa/',
                                 'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: faculty professor'},
 ('qatar', 'qatar-qu-full-msc-biomedical'): {'fill': '١- اختر المنحة المذكورة '
                                                     '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                     'القبول أولاً ثم المنحة ٣- ارفع الشهادات '
                                                     'وكشوف الدرجات',
                                             'note': '',
                                             'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                             'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-msc-computing'): {'fill': '١- اختر المنحة المذكورة '
                                                    '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                    'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات',
                                            'note': '',
                                            'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                            'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-msc-materials'): {'fill': '١- اختر المنحة المذكورة '
                                                    '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                    'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات',
                                            'note': '',
                                            'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                            'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-msc-nutrition'): {'fill': '١- اختر المنحة المذكورة '
                                                    '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                    'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                    'الدرجات',
                                            'note': '',
                                            'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                            'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-msc-pharmacy'): {'fill': '١- اختر المنحة المذكورة '
                                                   '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                   'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                   'الدرجات',
                                           'note': '',
                                           'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                           'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-msc-public-health'): {'fill': '١- اختر المنحة المذكورة '
                                                        '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- '
                                                        'قدم القبول أولاً ثم المنحة ٣- ارفع '
                                                        'الشهادات وكشوف الدرجات',
                                                'note': '',
                                                'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                                'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-bio-env'): {'fill': '١- اختر المنحة المذكورة '
                                                  '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                  'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                  'الدرجات',
                                          'note': '',
                                          'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                          'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-ce'): {'fill': '١- اختر المنحة المذكورة (بكالوريوس/ماجستير/دكتوراه '
                                             'والتخصص) ٢- قدم القبول أولاً ثم المنحة ٣- ارفع '
                                             'الشهادات وكشوف الدرجات',
                                     'note': '',
                                     'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                     'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-civil'): {'fill': '١- اختر المنحة المذكورة '
                                                '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم القبول '
                                                'أولاً ثم المنحة ٣- ارفع الشهادات وكشوف الدرجات',
                                        'note': '',
                                        'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                        'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-cs'): {'fill': '١- اختر المنحة المذكورة (بكالوريوس/ماجستير/دكتوراه '
                                             'والتخصص) ٢- قدم القبول أولاً ثم المنحة ٣- ارفع '
                                             'الشهادات وكشوف الدرجات',
                                     'note': '',
                                     'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                     'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-ee'): {'fill': '١- اختر المنحة المذكورة (بكالوريوس/ماجستير/دكتوراه '
                                             'والتخصص) ٢- قدم القبول أولاً ثم المنحة ٣- ارفع '
                                             'الشهادات وكشوف الدرجات',
                                     'note': '',
                                     'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                     'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-full-phd-health'): {'fill': '١- اختر المنحة المذكورة '
                                                 '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- قدم '
                                                 'القبول أولاً ثم المنحة ٣- ارفع الشهادات وكشوف '
                                                 'الدرجات',
                                         'note': '',
                                         'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                         'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-international-undergraduate'): {'fill': '١- اختر المنحة المذكورة '
                                                             '(بكالوريوس/ماجستير/دكتوراه والتخصص) '
                                                             '٢- قدم القبول أولاً ثم المنحة ٣- '
                                                             'ارفع الشهادات وكشوف الدرجات',
                                                     'note': '',
                                                     'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                                     'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-recruitment-excellence'): {'fill': '١- اختر المنحة المذكورة '
                                                        '(بكالوريوس/ماجستير/دكتوراه والتخصص) ٢- '
                                                        'قدم القبول أولاً ثم المنحة ٣- ارفع '
                                                        'الشهادات وكشوف الدرجات',
                                                'note': '',
                                                'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                                'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-qu-talent'): {'fill': '١- اختر المنحة المذكورة (بكالوريوس/ماجستير/دكتوراه '
                                        'والتخصص) ٢- قدم القبول أولاً ثم المنحة ٣- ارفع الشهادات '
                                        'وكشوف الدرجات',
                                'note': '',
                                'url': 'https://www.qu.edu.qa/en-us/students/admission/scholarships',
                                'where': 'صفحة منح جامعة قطر الرسمية'},
 ('qatar', 'qatar-real-estate-qatar'): {'fill': '١- اكتب «real estate agent» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — روابط '
                                                'الجهات في LINKS حيث توفرت، وإلا صفحة التوظيف '
                                                'الرسمية Hukoomi مع كلمة البحث.',
                                        'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                        'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: real '
                                                 'estate agent'},
 ('qatar', 'qatar-researcher-qcri'): {'fill': '١- اكتب «researcher» في بحث الوظائف ٢- افتح الإعلان '
                                              'واقرأ الشروط والموعد ٣- أنشئ حساباً وارفع السيرة '
                                              'الذاتية والشهادات وقدم قبل الإغلاق',
                                      'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل عرض عمل',
                                      'url': 'https://www.hbku.edu.qa/en/careers',
                                      'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: researcher'},
 ('qatar', 'qatar-retail-sales-qatar'): {'fill': '١- اكتب «sales specialist» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                 'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — روابط '
                                                 'الجهات في LINKS حيث توفرت، وإلا صفحة التوظيف '
                                                 'الرسمية Hukoomi مع كلمة البحث.',
                                         'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                         'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: sales '
                                                  'specialist'},
 ('qatar', 'qatar-school-teacher-qatar'): {'fill': '١- اكتب «teacher» في خانة بحث الوظائف/المهنة '
                                                   '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                   'السيرة الذاتية والشهادات',
                                           'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                   'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                   'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                   'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                           'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                           'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                    'teacher'},
 ('qatar', 'qatar-security-guard-qatar'): {'fill': '١- اكتب «security guard» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'Kawader للقطريين وأبناء القطريات فقط؛ الأجنبي '
                                                   'يقدم لدى الجهة (QatarEnergy/Hamad/QF...) — '
                                                   'روابط الجهات في LINKS حيث توفرت، وإلا صفحة '
                                                   'التوظيف الرسمية Hukoomi مع كلمة البحث.',
                                           'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                           'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                    'security guard'},
 ('qatar', 'qatar-tamuq-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                                'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                                'الدرجات والتوصيات قبل الموعد',
                                        'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                'للجامعة (scholarships/admissions)',
                                        'url': 'https://www.qatar.tamu.edu/students/tuition-financial-aid-and-scholarships',
                                        'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-udst-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                               'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                               'الدرجات والتوصيات قبل الموعد',
                                       'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                               'للجامعة (scholarships/admissions)',
                                       'url': 'https://www.udst.edu.qa/admissions',
                                       'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-vcuarts-qatar-aid'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                '(حظر آلي/JS) — يبقى عاماً',
                                        'url': 'https://qatar.vcu.edu',
                                        'where': 'موقع الجامعة الرسمي'},
 ('qatar', 'qatar-wcmq-aid'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                       'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                       'والتوصيات قبل الموعد',
                               'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                       '(scholarships/admissions)',
                               'url': 'https://qatar-weill.cornell.edu/current-students/student-affairs/-student-services/financial-aid-and-immigration',
                               'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('qatar', 'qatar-welder-fabricator-qatar'): {'fill': '١- اكتب «welder fabricator» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'Kawader للقطريين وأبناء القطريات فقط؛ '
                                                      'الأجنبي يقدم لدى الجهة '
                                                      '(QatarEnergy/Hamad/QF...) — روابط الجهات في '
                                                      'LINKS حيث توفرت، وإلا صفحة التوظيف الرسمية '
                                                      'Hukoomi مع كلمة البحث.',
                                              'url': 'https://hukoomi.gov.qa/en/categories/employment-and-workplace',
                                              'where': 'Hukoomi Kawader + جهات التوظيف — ابحث: '
                                                       'welder fabricator'},
 ('qatar', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                           'note': 'alias',
                           'url': 'https://hukoomi.gov.qa',
                           'where': 'المصدر الرسمي'},
 ('qatar', 'tourist-visa'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة (سياحة/ترانزيت/GCC) ٢- '
                                     'ارفع الجواز والصورة وحجز السكن/الطيران ٣- ادفع وتابع الإصدار',
                             'note': '',
                             'url': 'https://hayya.qa/',
                             'where': 'منصة Hayya الرسمية'},
 ('qatar', 'visa-citizenship'): {'fill': '١- اختر نوعك (عقار/إقامة دائمة/مستثمر) من الصفحة ٢- '
                                         'التقديم عبر MOI/Metrash أو جهة الاستثمار ٣- ارفع سند '
                                         'العقار/الترخيص والجواز',
                                 'note': 'لا نموذج عام مفتوح للجنسية/الإقامة الدائمة؛ الصفحة '
                                         'الرسمية المحددة للأنواع وشرطها',
                                 'url': 'https://hukoomi.gov.qa/en/articles/visas',
                                 'where': 'صفحة تأشيرات الدخول والإقامة Hukoomi'},
 ('qatar', 'visa-domestic-worker'): {'fill': '١- صاحب الشغل/الكفيل يقدم عبر Metrash/MOI ٢- يرفع '
                                             'العقد وبيانات العامل ٣- بعد الدخول: فحص طبي وبصمات '
                                             'وQID',
                                     'note': '',
                                     'url': 'https://hukoomi.gov.qa/en/services/apply-for-issuing-instant-residence-approval',
                                     'where': 'خدمة إصدار موافقة الإقامة الفورية Hukoomi'},
 ('qatar', 'visa-entrepreneur-executive'): {'fill': '١- اختر نوعك (عقار/إقامة دائمة/مستثمر) من '
                                                    'الصفحة ٢- التقديم عبر MOI/Metrash أو جهة '
                                                    'الاستثمار ٣- ارفع سند العقار/الترخيص والجواز',
                                            'note': 'لا نموذج عام مفتوح للجنسية/الإقامة الدائمة؛ '
                                                    'الصفحة الرسمية المحددة للأنواع وشرطها',
                                            'url': 'https://hukoomi.gov.qa/en/articles/visas',
                                            'where': 'صفحة تأشيرات الدخول والإقامة Hukoomi'},
 ('qatar', 'visa-family-residence'): {'fill': '١- الكفيل يقدم عبر Metrash/MOI براتب وسكن مؤهلين ٢- '
                                              'ارفع عقد الزواج/الميلاد مصدقاً وشهادة المرتب ٣- فحص '
                                              'طبي وQID لكل فرد',
                                      'note': '',
                                      'url': 'https://hukoomi.gov.qa/en/articles/residence-and-work-permits',
                                      'where': 'صفحة إقامة الأسرة وتصاريح العمل Hukoomi'},
 ('qatar', 'visa-family-visit'): {'fill': '١- الكفيل يقدم عبر Metrash/MOI براتب وسكن مؤهلين ٢- '
                                          'ارفع عقد الزواج/الميلاد مصدقاً وشهادة المرتب ٣- فحص طبي '
                                          'وQID لكل فرد',
                                  'note': '',
                                  'url': 'https://hukoomi.gov.qa/en/articles/residence-and-work-permits',
                                  'where': 'صفحة إقامة الأسرة وتصاريح العمل Hukoomi'},
 ('qatar', 'visa-hayya-tourist'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة (سياحة/ترانزيت/GCC) '
                                           '٢- ارفع الجواز والصورة وحجز السكن/الطيران ٣- ادفع '
                                           'وتابع الإصدار',
                                   'note': '',
                                   'url': 'https://hayya.qa/',
                                   'where': 'منصة Hayya الرسمية'},
 ('qatar', 'visa-permanent-residence'): {'fill': '١- اختر نوعك (عقار/إقامة دائمة/مستثمر) من الصفحة '
                                                 '٢- التقديم عبر MOI/Metrash أو جهة الاستثمار ٣- '
                                                 'ارفع سند العقار/الترخيص والجواز',
                                         'note': 'لا نموذج عام مفتوح للجنسية/الإقامة الدائمة؛ '
                                                 'الصفحة الرسمية المحددة للأنواع وشرطها',
                                         'url': 'https://hukoomi.gov.qa/en/articles/visas',
                                         'where': 'صفحة تأشيرات الدخول والإقامة Hukoomi'},
 ('qatar', 'visa-property-residence'): {'fill': '١- اختر نوعك (عقار/إقامة دائمة/مستثمر) من الصفحة '
                                                '٢- التقديم عبر MOI/Metrash أو جهة الاستثمار ٣- '
                                                'ارفع سند العقار/الترخيص والجواز',
                                        'note': 'لا نموذج عام مفتوح للجنسية/الإقامة الدائمة؛ '
                                                'الصفحة الرسمية المحددة للأنواع وشرطها',
                                        'url': 'https://hukoomi.gov.qa/en/articles/visas',
                                        'where': 'صفحة تأشيرات الدخول والإقامة Hukoomi'},
 ('qatar', 'visa-student'): {'fill': '١- خد قبول مؤسسة معتمدة ٢- المؤسسة/الكفيل يقدم Education '
                                     'Residence Visa عبر MOI ٣- فحص طبي وQID',
                             'note': '',
                             'url': 'https://hukoomi.gov.qa/en/articles/visas',
                             'where': 'صفحة أنواع تأشيرات الدخول Hukoomi (منها التعليم)'},
 ('qatar', 'visa-transit-gcc'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة (سياحة/ترانزيت/GCC) ٢- '
                                         'ارفع الجواز والصورة وحجز السكن/الطيران ٣- ادفع وتابع '
                                         'الإصدار',
                                 'note': '',
                                 'url': 'https://hayya.qa/',
                                 'where': 'منصة Hayya الرسمية'},
 ('qatar', 'visa-work-residence'): {'fill': '١- صاحب الشغل/الكفيل يقدم عبر Metrash/MOI ٢- يرفع '
                                            'العقد وبيانات العامل ٣- بعد الدخول: فحص طبي وبصمات '
                                            'وQID',
                                    'note': '',
                                    'url': 'https://hukoomi.gov.qa/en/services/apply-for-issuing-instant-residence-approval',
                                    'where': 'خدمة إصدار موافقة الإقامة الفورية Hukoomi'},
 ('qatar', 'work-visa'): {'fill': '١- صاحب الشغل/الكفيل يقدم عبر Metrash/MOI ٢- يرفع العقد وبيانات '
                                  'العامل ٣- بعد الدخول: فحص طبي وبصمات وQID',
                          'note': '',
                          'url': 'https://hukoomi.gov.qa/en/services/apply-for-issuing-instant-residence-approval',
                          'where': 'خدمة إصدار موافقة الإقامة الفورية Hukoomi'},
 ('saudi-arabia', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                       'note': 'alias',
                                       'url': 'https://www.pr.gov.sa/pr?id=pr_product_details_investor_residency',
                                       'where': 'المصدر الرسمي'},
 ('saudi-arabia', 'saudi-arabia'): {'fill': '١- صاحب الشغل/الكفيل يبدأ الطلب (عمل/زيارة '
                                            'عائلية/استقدام) ٢- املأ بيانات الجواز ورقم '
                                            'الطلب/الدعوة ٣- احجز بصمة/فحصاً في بلدك حسب التعليمات',
                                    'note': 'نموذج التأشيرة الموحد؛ نوع الطلب يحدده الكفيل برقم '
                                            'الطلب',
                                    'url': 'https://ksavisa.sa/',
                                    'where': 'منصة التأشيرات السعودية KSA Visa'},
 ('saudi-arabia', 'saudi-arabia-accounting-audit'): {'fill': '١- اكتب «accountant» في خانة بحث '
                                                             'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                             'افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                             'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                             'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                             'الشغل مباشرة ويكتب الكلمة '
                                                             'الإنجليزية/العربية في بحث جهته. '
                                                             'الرابط يرد 403 على الفحص الآلي لكنه '
                                                             'المنصة الرسمية المعلنة من HRDF.',
                                                     'url': 'https://jadarat.sa/',
                                                     'where': 'Jadarat (جدارة) — ابحث: accountant'},
 ('saudi-arabia', 'saudi-arabia-architect'): {'fill': '١- اكتب «architect» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                      'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                      'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                      'الكلمة الإنجليزية/العربية في بحث جهته. '
                                                      'الرابط يرد 403 على الفحص الآلي لكنه المنصة '
                                                      'الرسمية المعلنة من HRDF.',
                                              'url': 'https://jadarat.sa/',
                                              'where': 'Jadarat (جدارة) — ابحث: architect'},
 ('saudi-arabia', 'saudi-arabia-aviation'): {'fill': '١- اكتب «aviation engineer» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                     'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                     'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                     'الكلمة الإنجليزية/العربية في بحث جهته. '
                                                     'الرابط يرد 403 على الفحص الآلي لكنه المنصة '
                                                     'الرسمية المعلنة من HRDF.',
                                             'url': 'https://jadarat.sa/',
                                             'where': 'Jadarat (جدارة) — ابحث: aviation engineer'},
 ('saudi-arabia', 'saudi-arabia-chef'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- '
                                                 'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                 'الذاتية والشهادات',
                                         'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                 'المتقدم سعودياً) ولا بحث عام قابل للربط؛ الأجنبي '
                                                 'يقدم لدى صاحب الشغل مباشرة ويكتب الكلمة '
                                                 'الإنجليزية/العربية في بحث جهته. الرابط يرد 403 '
                                                 'على الفحص الآلي لكنه المنصة الرسمية المعلنة من '
                                                 'HRDF.',
                                         'url': 'https://jadarat.sa/',
                                         'where': 'Jadarat (جدارة) — ابحث: chef'},
 ('saudi-arabia', 'saudi-arabia-civil-engineer'): {'fill': '١- اكتب «civil engineer» في خانة بحث '
                                                           'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن '
                                                           'يكون المتقدم سعودياً) ولا بحث عام قابل '
                                                           'للربط؛ الأجنبي يقدم لدى صاحب الشغل '
                                                           'مباشرة ويكتب الكلمة الإنجليزية/العربية '
                                                           'في بحث جهته. الرابط يرد 403 على الفحص '
                                                           'الآلي لكنه المنصة الرسمية المعلنة من '
                                                           'HRDF.',
                                                   'url': 'https://jadarat.sa/',
                                                   'where': 'Jadarat (جدارة) — ابحث: civil '
                                                            'engineer'},
 ('saudi-arabia', 'saudi-arabia-customer-support-arabic'): {'fill': '١- اكتب «customer support '
                                                                    'Arabic» في خانة بحث '
                                                                    'الوظائف/المهنة ٢- فلتر '
                                                                    'بالمدينة ٣- افتح الإعلان وقدم '
                                                                    'وارفع السيرة الذاتية '
                                                                    'والشهادات',
                                                            'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                                    'يشترط أن يكون المتقدم '
                                                                    'سعودياً) ولا بحث عام قابل '
                                                                    'للربط؛ الأجنبي يقدم لدى صاحب '
                                                                    'الشغل مباشرة ويكتب الكلمة '
                                                                    'الإنجليزية/العربية في بحث '
                                                                    'جهته. الرابط يرد 403 على '
                                                                    'الفحص الآلي لكنه المنصة '
                                                                    'الرسمية المعلنة من HRDF.',
                                                            'url': 'https://jadarat.sa/',
                                                            'where': 'Jadarat (جدارة) — ابحث: '
                                                                     'customer support Arabic'},
 ('saudi-arabia', 'saudi-arabia-cybersecurity'): {'fill': '١- اكتب «cybersecurity engineer» في '
                                                          'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                          'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                          'السيرة الذاتية والشهادات',
                                                  'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن '
                                                          'يكون المتقدم سعودياً) ولا بحث عام قابل '
                                                          'للربط؛ الأجنبي يقدم لدى صاحب الشغل '
                                                          'مباشرة ويكتب الكلمة الإنجليزية/العربية '
                                                          'في بحث جهته. الرابط يرد 403 على الفحص '
                                                          'الآلي لكنه المنصة الرسمية المعلنة من '
                                                          'HRDF.',
                                                  'url': 'https://jadarat.sa/',
                                                  'where': 'Jadarat (جدارة) — ابحث: cybersecurity '
                                                           'engineer'},
 ('saudi-arabia', 'saudi-arabia-data-ai'): {'fill': '١- اكتب «data engineer» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                    'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                    'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                    'الكلمة الإنجليزية/العربية في بحث جهته. الرابط '
                                                    'يرد 403 على الفحص الآلي لكنه المنصة الرسمية '
                                                    'المعلنة من HRDF.',
                                            'url': 'https://jadarat.sa/',
                                            'where': 'Jadarat (جدارة) — ابحث: data engineer'},
 ('saudi-arabia', 'saudi-arabia-doctor'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- '
                                                   'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                   'السيرة الذاتية والشهادات',
                                           'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                   'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                   'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                   'الكلمة الإنجليزية/العربية في بحث جهته. الرابط '
                                                   'يرد 403 على الفحص الآلي لكنه المنصة الرسمية '
                                                   'المعلنة من HRDF.',
                                           'url': 'https://jadarat.sa/',
                                           'where': 'Jadarat (جدارة) — ابحث: doctor'},
 ('saudi-arabia', 'saudi-arabia-electrical-engineer'): {'fill': '١- اكتب «electrical engineer» في '
                                                                'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                                'بالمدينة ٣- افتح الإعلان وقدم '
                                                                'وارفع السيرة الذاتية والشهادات',
                                                        'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                                'يشترط أن يكون المتقدم سعودياً) '
                                                                'ولا بحث عام قابل للربط؛ الأجنبي '
                                                                'يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                                'الكلمة الإنجليزية/العربية في بحث '
                                                                'جهته. الرابط يرد 403 على الفحص '
                                                                'الآلي لكنه المنصة الرسمية المعلنة '
                                                                'من HRDF.',
                                                        'url': 'https://jadarat.sa/',
                                                        'where': 'Jadarat (جدارة) — ابحث: '
                                                                 'electrical engineer'},
 ('saudi-arabia', 'saudi-arabia-finance-banking'): {'fill': '١- اكتب «finance analyst» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                            'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                            'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                            'الشغل مباشرة ويكتب الكلمة '
                                                            'الإنجليزية/العربية في بحث جهته. '
                                                            'الرابط يرد 403 على الفحص الآلي لكنه '
                                                            'المنصة الرسمية المعلنة من HRDF.',
                                                    'url': 'https://jadarat.sa/',
                                                    'where': 'Jadarat (جدارة) — ابحث: finance '
                                                             'analyst'},
 ('saudi-arabia', 'saudi-arabia-hospitality-tourism'): {'fill': '١- اكتب «hospitality manager» في '
                                                                'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                                'بالمدينة ٣- افتح الإعلان وقدم '
                                                                'وارفع السيرة الذاتية والشهادات',
                                                        'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                                'يشترط أن يكون المتقدم سعودياً) '
                                                                'ولا بحث عام قابل للربط؛ الأجنبي '
                                                                'يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                                'الكلمة الإنجليزية/العربية في بحث '
                                                                'جهته. الرابط يرد 403 على الفحص '
                                                                'الآلي لكنه المنصة الرسمية المعلنة '
                                                                'من HRDF.',
                                                        'url': 'https://jadarat.sa/',
                                                        'where': 'Jadarat (جدارة) — ابحث: '
                                                                 'hospitality manager'},
 ('saudi-arabia', 'saudi-arabia-hr-recruiter'): {'fill': '١- اكتب «HR recruiter» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن '
                                                         'يكون المتقدم سعودياً) ولا بحث عام قابل '
                                                         'للربط؛ الأجنبي يقدم لدى صاحب الشغل '
                                                         'مباشرة ويكتب الكلمة الإنجليزية/العربية '
                                                         'في بحث جهته. الرابط يرد 403 على الفحص '
                                                         'الآلي لكنه المنصة الرسمية المعلنة من '
                                                         'HRDF.',
                                                 'url': 'https://jadarat.sa/',
                                                 'where': 'Jadarat (جدارة) — ابحث: HR recruiter'},
 ('saudi-arabia', 'saudi-arabia-islamic-madinah'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                            'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                            'ارفع الشهادات والتوصيات قبل الموعد',
                                                    'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                            'اختيار الجامعة خطوة داخل التقديم',
                                                    'url': 'https://studyinsaudi.gov.sa/',
                                                    'where': 'منصة Study in Saudi الموحدة — '
                                                             'الجامعة الإسلامية بالمدينة'},
 ('saudi-arabia', 'saudi-arabia-kaust-fellowship'): {'fill': '١- اختر MS/PhD والبرنامج ٢- ارفع '
                                                             'الشهادات وكشوف الدرجات وخطابات '
                                                             'التوصية ٣- التمويل تلقائي للمقبولين '
                                                             'المؤهلين',
                                                     'note': '',
                                                     'url': 'https://admissions.kaust.edu.sa/',
                                                     'where': 'قبول KAUST الرسمي'},
 ('saudi-arabia', 'saudi-arabia-kfupm-full'): {'fill': '١- اقرأ المنحة الكاملة ٢- قدم القبول من '
                                                       'apply.kfupm.edu.sa ٣- ارفع الشهادات '
                                                       'والتوصيات',
                                               'note': '',
                                               'url': 'https://www.kfupm.edu.sa/study/international-students/fees-and-scholarships',
                                               'where': 'منح KFUPM للطلبة الدوليين'},
 ('saudi-arabia', 'saudi-arabia-lecturer'): {'fill': '١- اكتب «lecturer» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                     'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                     'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                     'الكلمة الإنجليزية/العربية في بحث جهته. '
                                                     'الرابط يرد 403 على الفحص الآلي لكنه المنصة '
                                                     'الرسمية المعلنة من HRDF.',
                                             'url': 'https://jadarat.sa/',
                                             'where': 'Jadarat (جدارة) — ابحث: lecturer'},
 ('saudi-arabia', 'saudi-arabia-legal-compliance'): {'fill': '١- اكتب «legal compliance» في خانة '
                                                             'بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                                             '٣- افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                             'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                             'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                             'الشغل مباشرة ويكتب الكلمة '
                                                             'الإنجليزية/العربية في بحث جهته. '
                                                             'الرابط يرد 403 على الفحص الآلي لكنه '
                                                             'المنصة الرسمية المعلنة من HRDF.',
                                                     'url': 'https://jadarat.sa/',
                                                     'where': 'Jadarat (جدارة) — ابحث: legal '
                                                              'compliance'},
 ('saudi-arabia', 'saudi-arabia-logistics-supply'): {'fill': '١- اكتب «logistics specialist» في '
                                                             'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                             'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                             'السيرة الذاتية والشهادات',
                                                     'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                             'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                             'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                             'الشغل مباشرة ويكتب الكلمة '
                                                             'الإنجليزية/العربية في بحث جهته. '
                                                             'الرابط يرد 403 على الفحص الآلي لكنه '
                                                             'المنصة الرسمية المعلنة من HRDF.',
                                                     'url': 'https://jadarat.sa/',
                                                     'where': 'Jadarat (جدارة) — ابحث: logistics '
                                                              'specialist'},
 ('saudi-arabia', 'saudi-arabia-mechanical-engineer'): {'fill': '١- اكتب «mechanical engineer» في '
                                                                'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                                'بالمدينة ٣- افتح الإعلان وقدم '
                                                                'وارفع السيرة الذاتية والشهادات',
                                                        'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                                'يشترط أن يكون المتقدم سعودياً) '
                                                                'ولا بحث عام قابل للربط؛ الأجنبي '
                                                                'يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                                'الكلمة الإنجليزية/العربية في بحث '
                                                                'جهته. الرابط يرد 403 على الفحص '
                                                                'الآلي لكنه المنصة الرسمية المعلنة '
                                                                'من HRDF.',
                                                        'url': 'https://jadarat.sa/',
                                                        'where': 'Jadarat (جدارة) — ابحث: '
                                                                 'mechanical engineer'},
 ('saudi-arabia', 'saudi-arabia-media-content'): {'fill': '١- اكتب «media content» في خانة بحث '
                                                          'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                          'الإعلان وقدم وارفع السيرة الذاتية '
                                                          'والشهادات',
                                                  'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن '
                                                          'يكون المتقدم سعودياً) ولا بحث عام قابل '
                                                          'للربط؛ الأجنبي يقدم لدى صاحب الشغل '
                                                          'مباشرة ويكتب الكلمة الإنجليزية/العربية '
                                                          'في بحث جهته. الرابط يرد 403 على الفحص '
                                                          'الآلي لكنه المنصة الرسمية المعلنة من '
                                                          'HRDF.',
                                                  'url': 'https://jadarat.sa/',
                                                  'where': 'Jadarat (جدارة) — ابحث: media content'},
 ('saudi-arabia', 'saudi-arabia-mining-engineer'): {'fill': '١- اكتب «mining engineer» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                            'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                            'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                            'الشغل مباشرة ويكتب الكلمة '
                                                            'الإنجليزية/العربية في بحث جهته. '
                                                            'الرابط يرد 403 على الفحص الآلي لكنه '
                                                            'المنصة الرسمية المعلنة من HRDF.',
                                                    'url': 'https://jadarat.sa/',
                                                    'where': 'Jadarat (جدارة) — ابحث: mining '
                                                             'engineer'},
 ('saudi-arabia', 'saudi-arabia-nurse'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- '
                                                  'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                  'الذاتية والشهادات',
                                          'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                  'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                  'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب الكلمة '
                                                  'الإنجليزية/العربية في بحث جهته. الرابط يرد 403 '
                                                  'على الفحص الآلي لكنه المنصة الرسمية المعلنة من '
                                                  'HRDF.',
                                          'url': 'https://jadarat.sa/',
                                          'where': 'Jadarat (جدارة) — ابحث: nurse'},
 ('saudi-arabia', 'saudi-arabia-oil-gas-engineer'): {'fill': '١- اكتب «oil gas engineer» في خانة '
                                                             'بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                                             '٣- افتح الإعلان وقدم وارفع السيرة '
                                                             'الذاتية والشهادات',
                                                     'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                             'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                             'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                             'الشغل مباشرة ويكتب الكلمة '
                                                             'الإنجليزية/العربية في بحث جهته. '
                                                             'الرابط يرد 403 على الفحص الآلي لكنه '
                                                             'المنصة الرسمية المعلنة من HRDF.',
                                                     'url': 'https://jadarat.sa/',
                                                     'where': 'Jadarat (جدارة) — ابحث: oil gas '
                                                              'engineer'},
 ('saudi-arabia', 'saudi-arabia-pharmacist'): {'fill': '١- اكتب «pharmacist» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن '
                                                       'يكون المتقدم سعودياً) ولا بحث عام قابل '
                                                       'للربط؛ الأجنبي يقدم لدى صاحب الشغل مباشرة '
                                                       'ويكتب الكلمة الإنجليزية/العربية في بحث '
                                                       'جهته. الرابط يرد 403 على الفحص الآلي لكنه '
                                                       'المنصة الرسمية المعلنة من HRDF.',
                                               'url': 'https://jadarat.sa/',
                                               'where': 'Jadarat (جدارة) — ابحث: pharmacist'},
 ('saudi-arabia', 'saudi-arabia-quantity-surveyor'): {'fill': '١- اكتب «quantity surveyor» في خانة '
                                                              'بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                                              '٣- افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                              'أن يكون المتقدم سعودياً) ولا بحث '
                                                              'عام قابل للربط؛ الأجنبي يقدم لدى '
                                                              'صاحب الشغل مباشرة ويكتب الكلمة '
                                                              'الإنجليزية/العربية في بحث جهته. '
                                                              'الرابط يرد 403 على الفحص الآلي لكنه '
                                                              'المنصة الرسمية المعلنة من HRDF.',
                                                      'url': 'https://jadarat.sa/',
                                                      'where': 'Jadarat (جدارة) — ابحث: quantity '
                                                               'surveyor'},
 ('saudi-arabia', 'saudi-arabia-research-scientist'): {'fill': '١- اكتب «researcher» في خانة بحث '
                                                               'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                               'افتح الإعلان وقدم وارفع السيرة '
                                                               'الذاتية والشهادات',
                                                       'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                               'يشترط أن يكون المتقدم سعودياً) ولا '
                                                               'بحث عام قابل للربط؛ الأجنبي يقدم '
                                                               'لدى صاحب الشغل مباشرة ويكتب الكلمة '
                                                               'الإنجليزية/العربية في بحث جهته. '
                                                               'الرابط يرد 403 على الفحص الآلي '
                                                               'لكنه المنصة الرسمية المعلنة من '
                                                               'HRDF.',
                                                       'url': 'https://jadarat.sa/',
                                                       'where': 'Jadarat (جدارة) — ابحث: '
                                                                'researcher'},
 ('saudi-arabia', 'saudi-arabia-retail-operations'): {'fill': '١- اكتب «retail sales» في خانة بحث '
                                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                              'افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                              'أن يكون المتقدم سعودياً) ولا بحث '
                                                              'عام قابل للربط؛ الأجنبي يقدم لدى '
                                                              'صاحب الشغل مباشرة ويكتب الكلمة '
                                                              'الإنجليزية/العربية في بحث جهته. '
                                                              'الرابط يرد 403 على الفحص الآلي لكنه '
                                                              'المنصة الرسمية المعلنة من HRDF.',
                                                      'url': 'https://jadarat.sa/',
                                                      'where': 'Jadarat (جدارة) — ابحث: retail '
                                                               'sales'},
 ('saudi-arabia', 'saudi-arabia-safety-engineer'): {'fill': '١- اكتب «HSE engineer» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                            'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                            'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                            'الشغل مباشرة ويكتب الكلمة '
                                                            'الإنجليزية/العربية في بحث جهته. '
                                                            'الرابط يرد 403 على الفحص الآلي لكنه '
                                                            'المنصة الرسمية المعلنة من HRDF.',
                                                    'url': 'https://jadarat.sa/',
                                                    'where': 'Jadarat (جدارة) — ابحث: HSE '
                                                             'engineer'},
 ('saudi-arabia', 'saudi-arabia-sales-marketing'): {'fill': '١- اكتب «sales marketing» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'جدارة للسعوديين أساساً (HRDF: يشترط '
                                                            'أن يكون المتقدم سعودياً) ولا بحث عام '
                                                            'قابل للربط؛ الأجنبي يقدم لدى صاحب '
                                                            'الشغل مباشرة ويكتب الكلمة '
                                                            'الإنجليزية/العربية في بحث جهته. '
                                                            'الرابط يرد 403 على الفحص الآلي لكنه '
                                                            'المنصة الرسمية المعلنة من HRDF.',
                                                    'url': 'https://jadarat.sa/',
                                                    'where': 'Jadarat (جدارة) — ابحث: sales '
                                                             'marketing'},
 ('saudi-arabia', 'saudi-arabia-software-developer'): {'fill': '١- اكتب «software engineer» في '
                                                               'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                               'بالمدينة ٣- افتح الإعلان وقدم '
                                                               'وارفع السيرة الذاتية والشهادات',
                                                       'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                               'يشترط أن يكون المتقدم سعودياً) ولا '
                                                               'بحث عام قابل للربط؛ الأجنبي يقدم '
                                                               'لدى صاحب الشغل مباشرة ويكتب الكلمة '
                                                               'الإنجليزية/العربية في بحث جهته. '
                                                               'الرابط يرد 403 على الفحص الآلي '
                                                               'لكنه المنصة الرسمية المعلنة من '
                                                               'HRDF.',
                                                       'url': 'https://jadarat.sa/',
                                                       'where': 'Jadarat (جدارة) — ابحث: software '
                                                                'engineer'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-alfaisal'): {'fill': '١- أنشئ حساباً ٢- اختر '
                                                                    'الجامعة المذكورة في عنوان '
                                                                    'المنحة والبرنامج ٣- ارفع '
                                                                    'الشهادات والجواز والصورة '
                                                                    'وتابع',
                                                            'note': 'كل جامعة داخل نفس نموذج '
                                                                    'المنصة؛ اختيار الجامعة خطوة '
                                                                    'داخل التقديم',
                                                            'url': 'https://studyinsaudi.gov.sa/',
                                                            'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-bu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-iau'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-imamu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                                 'المذكورة في عنوان المنحة '
                                                                 'والبرنامج ٣- ارفع الشهادات '
                                                                 'والجواز والصورة وتابع',
                                                         'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                                 'اختيار الجامعة خطوة داخل التقديم',
                                                         'url': 'https://studyinsaudi.gov.sa/',
                                                         'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ju'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ju-jouf'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                                   'المذكورة في عنوان المنحة '
                                                                   'والبرنامج ٣- ارفع الشهادات '
                                                                   'والجواز والصورة وتابع',
                                                           'note': 'كل جامعة داخل نفس نموذج '
                                                                   'المنصة؛ اختيار الجامعة خطوة '
                                                                   'داخل التقديم',
                                                           'url': 'https://studyinsaudi.gov.sa/',
                                                           'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-kau'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-kfu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-kku'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ksu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ksu-health'): {'fill': '١- أنشئ حساباً ٢- اختر '
                                                                      'الجامعة المذكورة في عنوان '
                                                                      'المنحة والبرنامج ٣- ارفع '
                                                                      'الشهادات والجواز والصورة '
                                                                      'وتابع',
                                                              'note': 'كل جامعة داخل نفس نموذج '
                                                                      'المنصة؛ اختيار الجامعة خطوة '
                                                                      'داخل التقديم',
                                                              'url': 'https://studyinsaudi.gov.sa/',
                                                              'where': 'منصة Study in Saudi '
                                                                       'الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-mu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-nbu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-nu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-pnu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-psau'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                                'المذكورة في عنوان المنحة '
                                                                'والبرنامج ٣- ارفع الشهادات '
                                                                'والجواز والصورة وتابع',
                                                        'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                                'اختيار الجامعة خطوة داخل التقديم',
                                                        'url': 'https://studyinsaudi.gov.sa/',
                                                        'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-qu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-seu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-su'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-taibah'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                                  'المذكورة في عنوان المنحة '
                                                                  'والبرنامج ٣- ارفع الشهادات '
                                                                  'والجواز والصورة وتابع',
                                                          'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                                  'اختيار الجامعة خطوة داخل '
                                                                  'التقديم',
                                                          'url': 'https://studyinsaudi.gov.sa/',
                                                          'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-tu'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ub'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-uhb'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-uj'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-umm-al-qura'): {'fill': '١- أنشئ حساباً ٢- اختر '
                                                                       'الجامعة المذكورة في عنوان '
                                                                       'المنحة والبرنامج ٣- ارفع '
                                                                       'الشهادات والجواز والصورة '
                                                                       'وتابع',
                                                               'note': 'كل جامعة داخل نفس نموذج '
                                                                       'المنصة؛ اختيار الجامعة '
                                                                       'خطوة داخل التقديم',
                                                               'url': 'https://studyinsaudi.gov.sa/',
                                                               'where': 'منصة Study in Saudi '
                                                                        'الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-uoh'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                               'المذكورة في عنوان المنحة والبرنامج '
                                                               '٣- ارفع الشهادات والجواز والصورة '
                                                               'وتابع',
                                                       'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                               'اختيار الجامعة خطوة داخل التقديم',
                                                       'url': 'https://studyinsaudi.gov.sa/',
                                                       'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-study-in-saudi-ut'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة '
                                                              'المذكورة في عنوان المنحة والبرنامج '
                                                              '٣- ارفع الشهادات والجواز والصورة '
                                                              'وتابع',
                                                      'note': 'كل جامعة داخل نفس نموذج المنصة؛ '
                                                              'اختيار الجامعة خطوة داخل التقديم',
                                                      'url': 'https://studyinsaudi.gov.sa/',
                                                      'where': 'منصة Study in Saudi الموحدة'},
 ('saudi-arabia', 'saudi-arabia-teacher'): {'fill': '١- اكتب «teacher» في خانة بحث الوظائف/المهنة '
                                                    '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                    'السيرة الذاتية والشهادات',
                                            'note': 'جدارة للسعوديين أساساً (HRDF: يشترط أن يكون '
                                                    'المتقدم سعودياً) ولا بحث عام قابل للربط؛ '
                                                    'الأجنبي يقدم لدى صاحب الشغل مباشرة ويكتب '
                                                    'الكلمة الإنجليزية/العربية في بحث جهته. الرابط '
                                                    'يرد 403 على الفحص الآلي لكنه المنصة الرسمية '
                                                    'المعلنة من HRDF.',
                                            'url': 'https://jadarat.sa/',
                                            'where': 'Jadarat (جدارة) — ابحث: teacher'},
 ('saudi-arabia', 'saudi-arabia-water-desalination'): {'fill': '١- اكتب «water desalination '
                                                               'engineer» في خانة بحث '
                                                               'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                               'افتح الإعلان وقدم وارفع السيرة '
                                                               'الذاتية والشهادات',
                                                       'note': 'جدارة للسعوديين أساساً (HRDF: '
                                                               'يشترط أن يكون المتقدم سعودياً) ولا '
                                                               'بحث عام قابل للربط؛ الأجنبي يقدم '
                                                               'لدى صاحب الشغل مباشرة ويكتب الكلمة '
                                                               'الإنجليزية/العربية في بحث جهته. '
                                                               'الرابط يرد 403 على الفحص الآلي '
                                                               'لكنه المنصة الرسمية المعلنة من '
                                                               'HRDF.',
                                                       'url': 'https://jadarat.sa/',
                                                       'where': 'Jadarat (جدارة) — ابحث: water '
                                                                'desalination engineer'},
 ('saudi-arabia', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                  'note': 'alias',
                                  'url': 'https://studyinsaudi.gov.sa/',
                                  'where': 'المصدر الرسمي'},
 ('saudi-arabia', 'tourist-visa'): {'fill': '١- اختر جنسيتك وتأكد من الأهلية ٢- املأ بيانات الجواز '
                                            'والسفر والإقامة ٣- ادفع واطبع التأشيرة',
                                    'note': 'رابط نموذج التقديم نفسه لا بوابة عامة',
                                    'url': 'https://visa.visitsaudi.com/',
                                    'where': 'منصة eVisa السياحية الرسمية'},
 ('saudi-arabia', 'visa-dependent-residence'): {'fill': '١- صاحب الشغل/الكفيل يبدأ الطلب '
                                                        '(عمل/زيارة عائلية/استقدام) ٢- املأ بيانات '
                                                        'الجواز ورقم الطلب/الدعوة ٣- احجز '
                                                        'بصمة/فحصاً في بلدك حسب التعليمات',
                                                'note': 'نموذج التأشيرة الموحد؛ نوع الطلب يحدده '
                                                        'الكفيل برقم الطلب',
                                                'url': 'https://ksavisa.sa/',
                                                'where': 'منصة التأشيرات السعودية KSA Visa'},
 ('saudi-arabia', 'visa-family-visit'): {'fill': '١- صاحب الشغل/الكفيل يبدأ الطلب (عمل/زيارة '
                                                 'عائلية/استقدام) ٢- املأ بيانات الجواز ورقم '
                                                 'الطلب/الدعوة ٣- احجز بصمة/فحصاً في بلدك حسب '
                                                 'التعليمات',
                                         'note': 'نموذج التأشيرة الموحد؛ نوع الطلب يحدده الكفيل '
                                                 'برقم الطلب',
                                         'url': 'https://ksavisa.sa/',
                                         'where': 'منصة التأشيرات السعودية KSA Visa'},
 ('saudi-arabia', 'visa-hajj'): {'fill': '١- اختر بلد الإقامة والباقة المعتمدة لحصتك ٢- املأ '
                                         'بيانات الجواز والمرافقين ٣- ادفع عبر المنصة فقط',
                                 'note': '',
                                 'url': 'https://hajj.nusuk.sa/',
                                 'where': 'نسك حج الرسمي'},
 ('saudi-arabia', 'visa-premium-entrepreneur-realestate'): {'fill': '١- اختر رائد أعمال أو مالك '
                                                                    'عقار من منتجات الإقامة '
                                                                    'المميزة ٢- اضغط Apply ٣- ارفع '
                                                                    'الترخيص/سند العقار وإثبات '
                                                                    'الملاءة',
                                                            'note': 'رابط منتج محدد؛ منتج العقار '
                                                                    'pr_product_details_real_estate_owner_residency '
                                                                    'بنفس النمط',
                                                            'url': 'https://www.pr.gov.sa/pr?id=pr_product_details_entrepreneur_residency',
                                                            'where': 'صفحة إقامة رائد الأعمال '
                                                                     '(ومنها مالك العقار)'},
 ('saudi-arabia', 'visa-premium-investor'): {'fill': '١- اقرأ حد الاستثمار والتوظيف ٢- اضغط Apply '
                                                     '٣- ارفع رخصة الاستثمار والسجل التجاري وإثبات '
                                                     'الملاءة',
                                             'note': '',
                                             'url': 'https://www.pr.gov.sa/pr?id=pr_product_details_investor_residency',
                                             'where': 'صفحة إقامة المستثمر المميزة'},
 ('saudi-arabia', 'visa-premium-limited'): {'fill': '١- اقرأ الشروط والرسوم ٢- اضغط Apply وسجل ٣- '
                                                    'ارفع الجواز وإثبات الملاءة والسجل '
                                                    'الطبي/الجنائي',
                                            'note': '',
                                            'url': 'https://www.pr.gov.sa/pr?id=pr_product_details_limited_duration_residency',
                                            'where': 'صفحة الإقامة المميزة محدودة المدة'},
 ('saudi-arabia', 'visa-premium-talent'): {'fill': '١- اختر مسار الكفاءة/الموهبة ٢- اضغط Apply ٣- '
                                                   'ارفع المؤهل والعقد/الترشيح وإثبات الدخل',
                                           'note': '',
                                           'url': 'https://www.pr.gov.sa/pr?id=pr_product_details_special_talent_residency',
                                           'where': 'صفحة إقامة الكفاءات الخاصة'},
 ('saudi-arabia', 'visa-student'): {'fill': '١- أنشئ حساباً ٢- اختر الجامعة والبرنامج والمنحة ٣- '
                                            'ارفع الشهادات والجواز والصورة وتابع القبول ثم '
                                            'التأشيرة',
                                    'note': 'المنصة نفسها هي نموذج التقديم الموحد للمنح الحكومية',
                                    'url': 'https://studyinsaudi.gov.sa/',
                                    'where': 'منصة Study in Saudi الرسمية'},
 ('saudi-arabia', 'visa-tourist-evisa'): {'fill': '١- اختر جنسيتك وتأكد من الأهلية ٢- املأ بيانات '
                                                  'الجواز والسفر والإقامة ٣- ادفع واطبع التأشيرة',
                                          'note': 'رابط نموذج التقديم نفسه لا بوابة عامة',
                                          'url': 'https://visa.visitsaudi.com/',
                                          'where': 'منصة eVisa السياحية الرسمية'},
 ('saudi-arabia', 'visa-umrah'): {'fill': '١- اختر باقة/تصريح عمرة أو تأشيرة مؤهلة ٢- املأ بيانات '
                                          'الجواز والسفر ٣- احجز الروضة/التصاريح من نسك بعد '
                                          'الإصدار',
                                  'note': '',
                                  'url': 'https://umrah.nusuk.sa/',
                                  'where': 'نسك عمرة الرسمي'},
 ('saudi-arabia', 'visa-work-iqama'): {'fill': '١- صاحب الشغل/الكفيل يبدأ الطلب (عمل/زيارة '
                                               'عائلية/استقدام) ٢- املأ بيانات الجواز ورقم '
                                               'الطلب/الدعوة ٣- احجز بصمة/فحصاً في بلدك حسب '
                                               'التعليمات',
                                       'note': 'نموذج التأشيرة الموحد؛ نوع الطلب يحدده الكفيل برقم '
                                               'الطلب',
                                       'url': 'https://ksavisa.sa/',
                                       'where': 'منصة التأشيرات السعودية KSA Visa'},
 ('saudi-arabia', 'work-visa'): {'fill': '١- صاحب الشغل/الكفيل يبدأ الطلب (عمل/زيارة '
                                         'عائلية/استقدام) ٢- املأ بيانات الجواز ورقم الطلب/الدعوة '
                                         '٣- احجز بصمة/فحصاً في بلدك حسب التعليمات',
                                 'note': 'نموذج التأشيرة الموحد؛ نوع الطلب يحدده الكفيل برقم الطلب',
                                 'url': 'https://ksavisa.sa/',
                                 'where': 'منصة التأشيرات السعودية KSA Visa'},
 ('singapore', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                    'note': 'alias',
                                    'url': 'https://www.edb.gov.sg/en/how-we-help/global-investor-programme.html',
                                    'where': 'المصدر الرسمي'},
 ('singapore', 'singapore'): {'fill': 'اختر نوع التأشيرة واتبع الخطوات',
                              'note': '',
                              'url': 'https://www.mom.gov.sg/passes-and-permits',
                              'where': 'المصدر الرسمي'},
 ('singapore', 'singapore-aerospace-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «aerospace '
                                                                 'engineer» ٢- فلتر بالمدينة '
                                                                 'والخبرة ٣- افتح الإعلان وقدم '
                                                                 'بحسابك وارفع السيرة الذاتية',
                                                         'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                 '(200 حياً). افتح الإعلان وقدم '
                                                                 'بحسابك؛ تصريح العمل على صاحب '
                                                                 'الشغل.',
                                                         'url': 'https://www.mycareersfuture.gov.sg/search?search=aerospace+engineer',
                                                         'where': 'MyCareersFuture — بحث مفلتر: '
                                                                  'aerospace engineer'},
 ('singapore', 'singapore-ai-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «AI engineer» ٢- '
                                                          'فلتر بالمدينة والخبرة ٣- افتح الإعلان '
                                                          'وقدم بحسابك وارفع السيرة الذاتية',
                                                  'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                          'حياً). افتح الإعلان وقدم بحسابك؛ تصريح '
                                                          'العمل على صاحب الشغل.',
                                                  'url': 'https://www.mycareersfuture.gov.sg/search?search=AI+engineer',
                                                  'where': 'MyCareersFuture — بحث مفلتر: AI '
                                                           'engineer'},
 ('singapore', 'singapore-arabic-translator-pathway'): {'fill': '١- الرابط يفتح نتائج «Arabic '
                                                                'translator interpreter» ٢- فلتر '
                                                                'بالمدينة والخبرة ٣- افتح الإعلان '
                                                                'وقدم بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=Arabic+translator+interpreter',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'Arabic translator interpreter'},
 ('singapore', 'singapore-astar-graduate-academy-fellowship'): {'fill': '١- اقرأ شروط المنحة '
                                                                        'والموعد ٢- اضغط '
                                                                        'Apply/تقديم القبول ٣- '
                                                                        'ارفع الشهادات وكشوف '
                                                                        'الدرجات والتوصيات وخطاب '
                                                                        'النية',
                                                                'note': 'رابط عميق موجود أصلاً وتم '
                                                                        'الاحتفاظ به | تم تصحيح '
                                                                        'رابط ميت 404 إلى الصفحة '
                                                                        'الرسمية الحالية',
                                                                'url': 'https://www.a-star.edu.sg/scholarships',
                                                                'where': 'صفحة المنحة/القبول '
                                                                         'الرسمية المحددة'},
 ('singapore', 'singapore-astar-research-institutes-phd'): {'fill': '١- اقرأ شروط المنحة والموعد '
                                                                    '٢- اضغط Apply/تقديم القبول ٣- '
                                                                    'ارفع الشهادات وكشوف الدرجات '
                                                                    'والتوصيات وخطاب النية',
                                                            'note': 'رابط عميق موجود أصلاً وتم '
                                                                    'الاحتفاظ به | تم تصحيح رابط '
                                                                    'ميت 404 إلى الصفحة الرسمية '
                                                                    'الحالية',
                                                            'url': 'https://www.a-star.edu.sg/scholarships',
                                                            'where': 'صفحة المنحة/القبول الرسمية '
                                                                     'المحددة'},
 ('singapore', 'singapore-banking-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج «banking '
                                                                 'specialist» ٢- فلتر بالمدينة '
                                                                 'والخبرة ٣- افتح الإعلان وقدم '
                                                                 'بحسابك وارفع السيرة الذاتية',
                                                         'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                 '(200 حياً). افتح الإعلان وقدم '
                                                                 'بحسابك؛ تصريح العمل على صاحب '
                                                                 'الشغل.',
                                                         'url': 'https://www.mycareersfuture.gov.sg/search?search=banking+specialist',
                                                         'where': 'MyCareersFuture — بحث مفلتر: '
                                                                  'banking specialist'},
 ('singapore', 'singapore-biotech-scientist-pathway'): {'fill': '١- الرابط يفتح نتائج «biotech '
                                                                'researcher» ٢- فلتر بالمدينة '
                                                                'والخبرة ٣- افتح الإعلان وقدم '
                                                                'بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=biotech+researcher',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'biotech researcher'},
 ('singapore', 'singapore-chef-pathway'): {'fill': '١- الرابط يفتح نتائج «chef» ٢- فلتر بالمدينة '
                                                   'والخبرة ٣- افتح الإعلان وقدم بحسابك وارفع '
                                                   'السيرة الذاتية',
                                           'note': 'بحث مفلتر بالكلمة الإنجليزية (200 حياً). افتح '
                                                   'الإعلان وقدم بحسابك؛ تصريح العمل على صاحب '
                                                   'الشغل.',
                                           'url': 'https://www.mycareersfuture.gov.sg/search?search=chef',
                                           'where': 'MyCareersFuture — بحث مفلتر: chef'},
 ('singapore', 'singapore-civil-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «civil '
                                                             'engineer» ٢- فلتر بالمدينة والخبرة '
                                                             '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                             'السيرة الذاتية',
                                                     'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                             'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                             'تصريح العمل على صاحب الشغل.',
                                                     'url': 'https://www.mycareersfuture.gov.sg/search?search=civil+engineer',
                                                     'where': 'MyCareersFuture — بحث مفلتر: civil '
                                                              'engineer'},
 ('singapore', 'singapore-cloud-architect-pathway'): {'fill': '١- الرابط يفتح نتائج «architect» ٢- '
                                                              'فلتر بالمدينة والخبرة ٣- افتح '
                                                              'الإعلان وقدم بحسابك وارفع السيرة '
                                                              'الذاتية',
                                                      'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                              'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                              'تصريح العمل على صاحب الشغل.',
                                                      'url': 'https://www.mycareersfuture.gov.sg/search?search=architect',
                                                      'where': 'MyCareersFuture — بحث مفلتر: '
                                                               'architect'},
 ('singapore', 'singapore-cybersecurity-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                       '«cybersecurity engineer» '
                                                                       '٢- فلتر بالمدينة والخبرة '
                                                                       '٣- افتح الإعلان وقدم '
                                                                       'بحسابك وارفع السيرة '
                                                                       'الذاتية',
                                                               'note': 'بحث مفلتر بالكلمة '
                                                                       'الإنجليزية (200 حياً). '
                                                                       'افتح الإعلان وقدم بحسابك؛ '
                                                                       'تصريح العمل على صاحب '
                                                                       'الشغل.',
                                                               'url': 'https://www.mycareersfuture.gov.sg/search?search=cybersecurity+engineer',
                                                               'where': 'MyCareersFuture — بحث '
                                                                        'مفلتر: cybersecurity '
                                                                        'engineer'},
 ('singapore', 'singapore-data-scientist-pathway'): {'fill': '١- الرابط يفتح نتائج «data '
                                                             'scientist» ٢- فلتر بالمدينة والخبرة '
                                                             '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                             'السيرة الذاتية',
                                                     'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                             'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                             'تصريح العمل على صاحب الشغل.',
                                                     'url': 'https://www.mycareersfuture.gov.sg/search?search=data+scientist',
                                                     'where': 'MyCareersFuture — بحث مفلتر: data '
                                                              'scientist'},
 ('singapore', 'singapore-doctor-pathway'): {'fill': '١- الرابط يفتح نتائج «doctor» ٢- فلتر '
                                                     'بالمدينة والخبرة ٣- افتح الإعلان وقدم بحسابك '
                                                     'وارفع السيرة الذاتية',
                                             'note': 'بحث مفلتر بالكلمة الإنجليزية (200 حياً). '
                                                     'افتح الإعلان وقدم بحسابك؛ تصريح العمل على '
                                                     'صاحب الشغل.',
                                             'url': 'https://www.mycareersfuture.gov.sg/search?search=doctor',
                                             'where': 'MyCareersFuture — بحث مفلتر: doctor'},
 ('singapore', 'singapore-duke-nus-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                           'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                           'ارفع الشهادات والتوصيات قبل الموعد',
                                                   'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                   'url': 'https://www.duke-nus.edu.sg/admissions',
                                                   'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-electrical-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                  '«electrical engineer» ٢- فلتر '
                                                                  'بالمدينة والخبرة ٣- افتح '
                                                                  'الإعلان وقدم بحسابك وارفع '
                                                                  'السيرة الذاتية',
                                                          'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                  '(200 حياً). افتح الإعلان وقدم '
                                                                  'بحسابك؛ تصريح العمل على صاحب '
                                                                  'الشغل.',
                                                          'url': 'https://www.mycareersfuture.gov.sg/search?search=electrical+engineer',
                                                          'where': 'MyCareersFuture — بحث مفلتر: '
                                                                   'electrical engineer'},
 ('singapore', 'singapore-finance-analyst-pathway'): {'fill': '١- الرابط يفتح نتائج «finance '
                                                              'analyst» ٢- فلتر بالمدينة والخبرة '
                                                              '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                              'السيرة الذاتية',
                                                      'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                              'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                              'تصريح العمل على صاحب الشغل.',
                                                      'url': 'https://www.mycareersfuture.gov.sg/search?search=finance+analyst',
                                                      'where': 'MyCareersFuture — بحث مفلتر: '
                                                               'finance analyst'},
 ('singapore', 'singapore-fintech-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج «fintech '
                                                                 'specialist» ٢- فلتر بالمدينة '
                                                                 'والخبرة ٣- افتح الإعلان وقدم '
                                                                 'بحسابك وارفع السيرة الذاتية',
                                                         'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                 '(200 حياً). افتح الإعلان وقدم '
                                                                 'بحسابك؛ تصريح العمل على صاحب '
                                                                 'الشغل.',
                                                         'url': 'https://www.mycareersfuture.gov.sg/search?search=fintech+specialist',
                                                         'where': 'MyCareersFuture — بحث مفلتر: '
                                                                  'fintech specialist'},
 ('singapore', 'singapore-hotel-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «hotel manager» '
                                                            '٢- فلتر بالمدينة والخبرة ٣- افتح '
                                                            'الإعلان وقدم بحسابك وارفع السيرة '
                                                            'الذاتية',
                                                    'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                            'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                            'تصريح العمل على صاحب الشغل.',
                                                    'url': 'https://www.mycareersfuture.gov.sg/search?search=hotel+manager',
                                                    'where': 'MyCareersFuture — بحث مفلتر: hotel '
                                                             'manager'},
 ('singapore', 'singapore-insead-singapore-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                                   'اضغط Apply/تقديم القبول ٣- '
                                                                   'ارفع الشهادات وكشوف الدرجات '
                                                                   'والتوصيات وخطاب النية',
                                                           'note': 'رابط عميق موجود أصلاً وتم '
                                                                   'الاحتفاظ به',
                                                           'url': 'https://www.insead.edu/master-programmes/mba/financing/scholarships',
                                                           'where': 'صفحة المنحة/القبول الرسمية '
                                                                    'المحددة'},
 ('singapore', 'singapore-lkc-medicine-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                               'اضغط Apply/تقديم القبول ٣- ارفع '
                                                               'الشهادات وكشوف الدرجات والتوصيات '
                                                               'وخطاب النية',
                                                       'note': 'صفحة قبول/منح محددة رغم قصر المسار '
                                                               '| تم تصحيح رابط ميت 404 إلى الصفحة '
                                                               'الرسمية الحالية',
                                                       'url': 'https://www.ntu.edu.sg/medicine',
                                                       'where': 'صفحة المنحة/القبول الرسمية '
                                                                'المحددة'},
 ('singapore', 'singapore-logistics-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «logistics '
                                                                'specialist» ٢- فلتر بالمدينة '
                                                                'والخبرة ٣- افتح الإعلان وقدم '
                                                                'بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=logistics+specialist',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'logistics specialist'},
 ('singapore', 'singapore-maritime-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «maritime '
                                                                'engineer» ٢- فلتر بالمدينة '
                                                                'والخبرة ٣- افتح الإعلان وقدم '
                                                                'بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=maritime+engineer',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'maritime engineer'},
 ('singapore', 'singapore-marketing-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «marketing '
                                                                'specialist» ٢- فلتر بالمدينة '
                                                                'والخبرة ٣- افتح الإعلان وقدم '
                                                                'بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=marketing+specialist',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'marketing specialist'},
 ('singapore', 'singapore-mechanical-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                  '«mechanical engineer» ٢- فلتر '
                                                                  'بالمدينة والخبرة ٣- افتح '
                                                                  'الإعلان وقدم بحسابك وارفع '
                                                                  'السيرة الذاتية',
                                                          'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                  '(200 حياً). افتح الإعلان وقدم '
                                                                  'بحسابك؛ تصريح العمل على صاحب '
                                                                  'الشغل.',
                                                          'url': 'https://www.mycareersfuture.gov.sg/search?search=mechanical+engineer',
                                                          'where': 'MyCareersFuture — بحث مفلتر: '
                                                                   'mechanical engineer'},
 ('singapore', 'singapore-ntu-engineering-phd'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                  'url': 'https://www.ntu.edu.sg/admissions/graduate',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-ntu-mba-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                  'url': 'https://www.ntu.edu.sg/business/admissions/graduate-studies/nanyang-mba',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-ntu-nanyang-presidents'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                             'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                             'وكشوف الدرجات والتوصيات وخطاب النية',
                                                     'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                     'url': 'https://www.ntu.edu.sg/admissions/graduate/scholarships',
                                                     'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-ntu-research-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                               'اضغط Apply/تقديم القبول ٣- ارفع '
                                                               'الشهادات وكشوف الدرجات والتوصيات '
                                                               'وخطاب النية',
                                                       'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                       'url': 'https://www.ntu.edu.sg/admissions/graduate/scholarships',
                                                       'where': 'صفحة المنحة/القبول الرسمية '
                                                                'المحددة'},
 ('singapore', 'singapore-ntu-science-phd'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                      'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                      'الدرجات والتوصيات وخطاب النية',
                                              'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                              'url': 'https://www.ntu.edu.sg/admissions/graduate',
                                              'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-ntu-undergraduate-merit'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                              'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                              'وكشوف الدرجات والتوصيات وخطاب النية',
                                                      'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                      'url': 'https://www.ntu.edu.sg/admissions/undergraduate/scholarships',
                                                      'where': 'صفحة المنحة/القبول الرسمية '
                                                               'المحددة'},
 ('singapore', 'singapore-nurse-pathway'): {'fill': '١- الرابط يفتح نتائج «nurse» ٢- فلتر بالمدينة '
                                                    'والخبرة ٣- افتح الإعلان وقدم بحسابك وارفع '
                                                    'السيرة الذاتية',
                                            'note': 'بحث مفلتر بالكلمة الإنجليزية (200 حياً). افتح '
                                                    'الإعلان وقدم بحسابك؛ تصريح العمل على صاحب '
                                                    'الشغل.',
                                            'url': 'https://www.mycareersfuture.gov.sg/search?search=nurse',
                                            'where': 'MyCareersFuture — بحث مفلتر: nurse'},
 ('singapore', 'singapore-nus-computing-phd'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                        'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                        'الدرجات والتوصيات وخطاب النية',
                                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                'url': 'https://www.comp.nus.edu.sg/programmes/pg/phdcs/',
                                                'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-nus-engineering-phd'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                          'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                          'الشهادات والتوصيات قبل الموعد',
                                                  'note': 'صفحة قبول/دراسات عليا محددة رغم قصر '
                                                          'المسار',
                                                  'url': 'https://cde.nus.edu.sg/graduate/',
                                                  'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-nus-law-graduate-scholarship'): {'fill': '١- ادخل '
                                                                   'Admissions/Scholarships من '
                                                                   'القائمة ٢- اختر المنحة '
                                                                   'المذكورة ٣- ارفع الشهادات '
                                                                   'والتوصيات قبل الموعد',
                                                           'note': 'صفحة قبول/منح محددة رغم قصر '
                                                                   'المسار',
                                                           'url': 'https://law.nus.edu.sg/admissions/',
                                                           'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-nus-mba-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                  'url': 'https://mba.nus.edu.sg/admissions/scholarships/',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-nus-presidents-graduate-fellowship'): {'fill': '١- اقرأ شروط المنحة '
                                                                         'والموعد ٢- اضغط '
                                                                         'Apply/تقديم القبول ٣- '
                                                                         'ارفع الشهادات وكشوف '
                                                                         'الدرجات والتوصيات وخطاب '
                                                                         'النية',
                                                                 'note': 'رابط عميق موجود أصلاً '
                                                                         'وتم الاحتفاظ به',
                                                                 'url': 'https://www.nus.edu.sg/registrar/scholarships',
                                                                 'where': 'صفحة المنحة/القبول '
                                                                          'الرسمية المحددة'},
 ('singapore', 'singapore-nus-public-policy-scholarship'): {'fill': '١- ادخل '
                                                                    'Admissions/Scholarships من '
                                                                    'القائمة ٢- اختر المنحة '
                                                                    'المذكورة ٣- ارفع الشهادات '
                                                                    'والتوصيات قبل الموعد',
                                                            'note': 'صفحة قبول/منح محددة رغم قصر '
                                                                    'المسار',
                                                            'url': 'https://lkyspp.nus.edu.sg/admissions',
                                                            'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-nus-research-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                               'اضغط Apply/تقديم القبول ٣- ارفع '
                                                               'الشهادات وكشوف الدرجات والتوصيات '
                                                               'وخطاب النية',
                                                       'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ '
                                                               'به',
                                                       'url': 'https://www.nus.edu.sg/registrar/scholarships',
                                                       'where': 'صفحة المنحة/القبول الرسمية '
                                                                'المحددة'},
 ('singapore', 'singapore-nus-science-phd'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                      '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                      'والتوصيات قبل الموعد',
                                              'note': 'صفحة قبول/دراسات عليا محددة رغم قصر المسار',
                                              'url': 'https://www.science.nus.edu.sg/graduate/',
                                              'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-nus-undergraduate-merit'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                              'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                              'وكشوف الدرجات والتوصيات وخطاب النية',
                                                      'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ '
                                                              'به',
                                                      'url': 'https://www.nus.edu.sg/oam/scholarships',
                                                      'where': 'صفحة المنحة/القبول الرسمية '
                                                               'المحددة'},
 ('singapore', 'singapore-pharmacist-pathway'): {'fill': '١- الرابط يفتح نتائج «pharmacist» ٢- '
                                                         'فلتر بالمدينة والخبرة ٣- افتح الإعلان '
                                                         'وقدم بحسابك وارفع السيرة الذاتية',
                                                 'note': 'بحث مفلتر بالكلمة الإنجليزية (200 حياً). '
                                                         'افتح الإعلان وقدم بحسابك؛ تصريح العمل '
                                                         'على صاحب الشغل.',
                                                 'url': 'https://www.mycareersfuture.gov.sg/search?search=pharmacist',
                                                 'where': 'MyCareersFuture — بحث مفلتر: '
                                                          'pharmacist'},
 ('singapore', 'singapore-quality-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «quality '
                                                               'engineer» ٢- فلتر بالمدينة والخبرة '
                                                               '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                               'السيرة الذاتية',
                                                       'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                               'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                               'تصريح العمل على صاحب الشغل.',
                                                       'url': 'https://www.mycareersfuture.gov.sg/search?search=quality+engineer',
                                                       'where': 'MyCareersFuture — بحث مفلتر: '
                                                                'quality engineer'},
 ('singapore', 'singapore-rsis-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                       '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                       'والتوصيات قبل الموعد',
                                               'note': 'صفحة قبول/دراسات عليا محددة رغم قصر المسار',
                                               'url': 'https://www.rsis.edu.sg/education/',
                                               'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-sales-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «sales '
                                                            'specialist» ٢- فلتر بالمدينة والخبرة '
                                                            '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                            'السيرة الذاتية',
                                                    'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                            'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                            'تصريح العمل على صاحب الشغل.',
                                                    'url': 'https://www.mycareersfuture.gov.sg/search?search=sales+specialist',
                                                    'where': 'MyCareersFuture — بحث مفلتر: sales '
                                                             'specialist'},
 ('singapore', 'singapore-semiconductor-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                     '«semiconductor engineer» ٢- '
                                                                     'فلتر بالمدينة والخبرة ٣- '
                                                                     'افتح الإعلان وقدم بحسابك '
                                                                     'وارفع السيرة الذاتية',
                                                             'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                     '(200 حياً). افتح الإعلان '
                                                                     'وقدم بحسابك؛ تصريح العمل على '
                                                                     'صاحب الشغل.',
                                                             'url': 'https://www.mycareersfuture.gov.sg/search?search=semiconductor+engineer',
                                                             'where': 'MyCareersFuture — بحث '
                                                                      'مفلتر: semiconductor '
                                                                      'engineer'},
 ('singapore', 'singapore-singa-phd'): {'fill': '١- اختر الجامعة الشريكة والمشرف ٢- قدم عبر بوابة '
                                                'SINGA ٣- ارفع الشهادات وكشوف الدرجات والتوصيات',
                                        'note': '| تم تصحيح رابط ميت 404 إلى الصفحة الرسمية '
                                                'الحالية',
                                        'url': 'https://www.a-star.edu.sg/scholarships',
                                        'where': 'صفحة SINGA A*STAR الرسمية'},
 ('singapore', 'singapore-sit-postgraduate-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                                   'اضغط Apply/تقديم القبول ٣- '
                                                                   'ارفع الشهادات وكشوف الدرجات '
                                                                   'والتوصيات وخطاب النية',
                                                           'note': 'صفحة قبول/منح محددة رغم قصر '
                                                                   'المسار',
                                                           'url': 'https://www.singaporetech.edu.sg/admissions/scholarships',
                                                           'where': 'صفحة المنحة/القبول الرسمية '
                                                                    'المحددة'},
 ('singapore', 'singapore-smu-mba-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                  'url': 'https://www.smu.edu.sg/programmes/postgraduate',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-smu-postgraduate-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                                   'اضغط Apply/تقديم القبول ٣- '
                                                                   'ارفع الشهادات وكشوف الدرجات '
                                                                   'والتوصيات وخطاب النية',
                                                           'note': 'رابط عميق موجود أصلاً وتم '
                                                                   'الاحتفاظ به',
                                                           'url': 'https://www.smu.edu.sg/programmes/postgraduate',
                                                           'where': 'صفحة المنحة/القبول الرسمية '
                                                                    'المحددة'},
 ('singapore', 'singapore-smu-undergraduate-scholarship'): {'fill': '١- ادخل '
                                                                    'Admissions/Scholarships من '
                                                                    'القائمة ٢- اختر المنحة '
                                                                    'المذكورة ٣- ارفع الشهادات '
                                                                    'والتوصيات قبل الموعد',
                                                            'note': 'صفحة قبول/منح محددة رغم قصر '
                                                                    'المسار',
                                                            'url': 'https://admissions.smu.edu.sg/scholarships',
                                                            'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'singapore-software-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «software '
                                                                'engineer» ٢- فلتر بالمدينة '
                                                                'والخبرة ٣- افتح الإعلان وقدم '
                                                                'بحسابك وارفع السيرة الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=software+engineer',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'software engineer'},
 ('singapore', 'singapore-startup-founder-pathway'): {'fill': '١- الرابط يفتح نتائج «startup '
                                                              'founder» ٢- فلتر بالمدينة والخبرة '
                                                              '٣- افتح الإعلان وقدم بحسابك وارفع '
                                                              'السيرة الذاتية',
                                                      'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                              'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                              'تصريح العمل على صاحب الشغل.',
                                                      'url': 'https://www.mycareersfuture.gov.sg/search?search=startup+founder',
                                                      'where': 'MyCareersFuture — بحث مفلتر: '
                                                               'startup founder'},
 ('singapore', 'singapore-supply-chain-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                      '«supply chain planner» ٢- '
                                                                      'فلتر بالمدينة والخبرة ٣- '
                                                                      'افتح الإعلان وقدم بحسابك '
                                                                      'وارفع السيرة الذاتية',
                                                              'note': 'بحث مفلتر بالكلمة '
                                                                      'الإنجليزية (200 حياً). افتح '
                                                                      'الإعلان وقدم بحسابك؛ تصريح '
                                                                      'العمل على صاحب الشغل.',
                                                              'url': 'https://www.mycareersfuture.gov.sg/search?search=supply+chain+planner',
                                                              'where': 'MyCareersFuture — بحث '
                                                                       'مفلتر: supply chain '
                                                                       'planner'},
 ('singapore', 'singapore-suss-postgraduate-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد '
                                                                    '٢- اضغط Apply/تقديم القبول ٣- '
                                                                    'ارفع الشهادات وكشوف الدرجات '
                                                                    'والتوصيات وخطاب النية',
                                                            'note': 'صفحة قبول/منح محددة رغم قصر '
                                                                    'المسار',
                                                            'url': 'https://www.suss.edu.sg/admissions/scholarships',
                                                            'where': 'صفحة المنحة/القبول الرسمية '
                                                                     'المحددة'},
 ('singapore', 'singapore-sutd-phd-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                           'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                           'وكشوف الدرجات والتوصيات وخطاب النية',
                                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                   'url': 'https://www.sutd.edu.sg/Admissions/Graduate',
                                                   'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('singapore', 'singapore-sutd-undergraduate-scholarship'): {'fill': '١- اقرأ شروط المنحة والموعد '
                                                                     '٢- اضغط Apply/تقديم القبول '
                                                                     '٣- ارفع الشهادات وكشوف '
                                                                     'الدرجات والتوصيات وخطاب '
                                                                     'النية',
                                                             'note': 'رابط عميق موجود أصلاً وتم '
                                                                     'الاحتفاظ به',
                                                             'url': 'https://www.sutd.edu.sg/Admissions/Undergraduate',
                                                             'where': 'صفحة المنحة/القبول الرسمية '
                                                                      'المحددة'},
 ('singapore', 'singapore-teacher-international-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                    '«teacher» ٢- فلتر بالمدينة '
                                                                    'والخبرة ٣- افتح الإعلان وقدم '
                                                                    'بحسابك وارفع السيرة الذاتية',
                                                            'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                    '(200 حياً). افتح الإعلان وقدم '
                                                                    'بحسابك؛ تصريح العمل على صاحب '
                                                                    'الشغل.',
                                                            'url': 'https://www.mycareersfuture.gov.sg/search?search=teacher',
                                                            'where': 'MyCareersFuture — بحث مفلتر: '
                                                                     'teacher'},
 ('singapore', 'singapore-technician-s-pass-pathway'): {'fill': '١- الرابط يفتح نتائج «technician» '
                                                                '٢- فلتر بالمدينة والخبرة ٣- افتح '
                                                                'الإعلان وقدم بحسابك وارفع السيرة '
                                                                'الذاتية',
                                                        'note': 'بحث مفلتر بالكلمة الإنجليزية (200 '
                                                                'حياً). افتح الإعلان وقدم بحسابك؛ '
                                                                'تصريح العمل على صاحب الشغل.',
                                                        'url': 'https://www.mycareersfuture.gov.sg/search?search=technician',
                                                        'where': 'MyCareersFuture — بحث مفلتر: '
                                                                 'technician'},
 ('singapore', 'singapore-university-researcher-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                    '«researcher» ٢- فلتر بالمدينة '
                                                                    'والخبرة ٣- افتح الإعلان وقدم '
                                                                    'بحسابك وارفع السيرة الذاتية',
                                                            'note': 'بحث مفلتر بالكلمة الإنجليزية '
                                                                    '(200 حياً). افتح الإعلان وقدم '
                                                                    'بحسابك؛ تصريح العمل على صاحب '
                                                                    'الشغل.',
                                                            'url': 'https://www.mycareersfuture.gov.sg/search?search=researcher',
                                                            'where': 'MyCareersFuture — بحث مفلتر: '
                                                                     'researcher'},
 ('singapore', 'singapore-yale-nus-successor'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                         'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                         'الشهادات والتوصيات قبل الموعد',
                                                 'note': 'صفحة قبول/منح محددة رغم قصر المسار',
                                                 'url': 'https://nuscollege.nus.edu.sg/admissions/',
                                                 'where': 'موقع الجامعة الرسمي'},
 ('singapore', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                               'note': 'alias',
                               'url': 'https://www.ica.gov.sg/reside/STP/apply',
                               'where': 'المصدر الرسمي'},
 ('singapore', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                 'note': 'alias',
                                 'url': 'https://www.ica.gov.sg/enter-transit-depart/entering-singapore/visa_requirements',
                                 'where': 'المصدر الرسمي'},
 ('singapore', 'visa-citizenship'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                             'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                             'وتابع برقم الطلب',
                                     'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                     'url': 'https://www.ica.gov.sg/reside/citizenship/apply',
                                     'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-dependant-pass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                                'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                                'الصفحة وتابع برقم الطلب',
                                        'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح '
                                                'رابط ميت 404 إلى الصفحة الرسمية الحالية',
                                        'url': 'https://www.mom.gov.sg/passes-and-permits/dependants-pass',
                                        'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-employment-pass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                                 'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في '
                                                 'الصفحة وتابع برقم الطلب',
                                         'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                         'url': 'https://www.mom.gov.sg/passes-and-permits/employment-pass',
                                         'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-entrepass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                           'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                           'وتابع برقم الطلب',
                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                   'url': 'https://www.mom.gov.sg/passes-and-permits/entrepass',
                                   'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-one-pass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة '
                                          '٣- قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم '
                                          'الطلب',
                                  'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح رابط '
                                          'ميت 404 إلى الصفحة الرسمية الحالية',
                                  'url': 'https://www.mom.gov.sg/passes-and-permits/overseas-networks-expertise-pass',
                                  'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-permanent-residence'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز '
                                                     'المستندات المذكورة ٣- قدم عبر الجهة/السفارة '
                                                     'المذكورة في الصفحة وتابع برقم الطلب',
                                             'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                             'url': 'https://www.ica.gov.sg/reside/PR/apply',
                                             'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-s-pass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة '
                                        '٣- قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم '
                                        'الطلب',
                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                'url': 'https://www.mom.gov.sg/passes-and-permits/s-pass',
                                'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-student'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة '
                                         '٣- قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم '
                                         'الطلب',
                                 'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                 'url': 'https://www.ica.gov.sg/reside/STP/apply',
                                 'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-tech-pass'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                           'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                           'وتابع برقم الطلب',
                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                   'url': 'https://www.edb.gov.sg/en/how-we-help/incentives-and-schemes/tech-pass.html',
                                   'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-visitor'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات المذكورة '
                                         '٣- قدم عبر الجهة/السفارة المذكورة في الصفحة وتابع برقم '
                                         'الطلب',
                                 'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                 'url': 'https://www.ica.gov.sg/enter-transit-depart/entering-singapore/visa_requirements',
                                 'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'visa-work-permit'): {'fill': '١- اقرأ شروط هذا النوع بالضبط ٢- جهز المستندات '
                                             'المذكورة ٣- قدم عبر الجهة/السفارة المذكورة في الصفحة '
                                             'وتابع برقم الطلب',
                                     'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به | تم تصحيح '
                                             'رابط ميت 404 إلى الصفحة الرسمية الحالية',
                                     'url': 'https://www.mom.gov.sg/passes-and-permits/work-permit-for-foreign-worker/key-facts',
                                     'where': 'صفحة نوع التأشيرة الرسمية المحددة'},
 ('singapore', 'work-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                              'note': 'alias',
                              'url': 'https://www.mom.gov.sg/passes-and-permits/employment-pass',
                              'where': 'المصدر الرسمي'},
 ('south-korea', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                      'note': 'alias',
                                      'url': 'https://www.visa.go.kr/',
                                      'where': 'المصدر الرسمي'},
 ('south-korea', 'south-korea'): {'fill': 'اختر نوع التأشيرة واتبع الخطوات',
                                  'note': '',
                                  'url': 'https://www.visa.go.kr/',
                                  'where': 'المصدر الرسمي'},
 ('south-korea', 'south-korea-ai-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «AI 엔지니어» ٢- '
                                                              'فلتر بالمدينة والخبرة ٣- افتح '
                                                              'الإعلان وقدم بحسابك وارفع السيرة '
                                                              'الذاتية',
                                                      'note': 'تم اختبار srcKeyword حياً: الكلمة '
                                                              'الكورية تظهر في نموذج البحث. أغلب '
                                                              'الإعلانات بالكورية ولا فلتر تأشيرة؛ '
                                                              'تأكد من أهلية الأجانب في كل إعلان.',
                                                      'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=AI+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                      'where': 'Work24 (고용24) — بحث مفلتر: AI '
                                                               '엔지니어'},
 ('south-korea', 'south-korea-arabic-translator-pathway'): {'fill': '١- الرابط يفتح نتائج «아랍어 '
                                                                    '번역가» ٢- فلتر بالمدينة والخبرة '
                                                                    '٣- افتح الإعلان وقدم بحسابك '
                                                                    'وارفع السيرة الذاتية',
                                                            'note': 'تم اختبار srcKeyword حياً: '
                                                                    'الكلمة الكورية تظهر في نموذج '
                                                                    'البحث. أغلب الإعلانات '
                                                                    'بالكورية ولا فلتر تأشيرة؛ '
                                                                    'تأكد من أهلية الأجانب في كل '
                                                                    'إعلان.',
                                                            'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%95%84%EB%9E%8D%EC%96%B4+%EB%B2%88%EC%97%AD%EA%B0%80',
                                                            'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                     '아랍어 번역가'},
 ('south-korea', 'south-korea-automotive-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «자동차 '
                                                                      '엔지니어» ٢- فلتر بالمدينة '
                                                                      'والخبرة ٣- افتح الإعلان '
                                                                      'وقدم بحسابك وارفع السيرة '
                                                                      'الذاتية',
                                                              'note': 'تم اختبار srcKeyword حياً: '
                                                                      'الكلمة الكورية تظهر في '
                                                                      'نموذج البحث. أغلب الإعلانات '
                                                                      'بالكورية ولا فلتر تأشيرة؛ '
                                                                      'تأكد من أهلية الأجانب في كل '
                                                                      'إعلان.',
                                                              'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%9E%90%EB%8F%99%EC%B0%A8+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                              'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                       '자동차 엔지니어'},
 ('south-korea', 'south-korea-biotech-researcher-pathway'): {'fill': '١- الرابط يفتح نتائج «연구원» '
                                                                     '٢- فلتر بالمدينة والخبرة ٣- '
                                                                     'افتح الإعلان وقدم بحسابك '
                                                                     'وارفع السيرة الذاتية',
                                                             'note': 'تم اختبار srcKeyword حياً: '
                                                                     'الكلمة الكورية تظهر في نموذج '
                                                                     'البحث. أغلب الإعلانات '
                                                                     'بالكورية ولا فلتر تأشيرة؛ '
                                                                     'تأكد من أهلية الأجانب في كل '
                                                                     'إعلان.',
                                                             'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%97%B0%EA%B5%AC%EC%9B%90',
                                                             'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                      '연구원'},
 ('south-korea', 'south-korea-chef-pathway'): {'fill': '١- الرابط يفتح نتائج «요리사» ٢- فلتر '
                                                       'بالمدينة والخبرة ٣- افتح الإعلان وقدم '
                                                       'بحسابك وارفع السيرة الذاتية',
                                               'note': 'تم اختبار srcKeyword حياً: الكلمة الكورية '
                                                       'تظهر في نموذج البحث. أغلب الإعلانات '
                                                       'بالكورية ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                       'الأجانب في كل إعلان.',
                                               'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%9A%94%EB%A6%AC%EC%82%AC',
                                               'where': 'Work24 (고용24) — بحث مفلتر: 요리사'},
 ('south-korea', 'south-korea-chemical-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «화학 '
                                                                    '엔지니어» ٢- فلتر بالمدينة '
                                                                    'والخبرة ٣- افتح الإعلان وقدم '
                                                                    'بحسابك وارفع السيرة الذاتية',
                                                            'note': 'تم اختبار srcKeyword حياً: '
                                                                    'الكلمة الكورية تظهر في نموذج '
                                                                    'البحث. أغلب الإعلانات '
                                                                    'بالكورية ولا فلتر تأشيرة؛ '
                                                                    'تأكد من أهلية الأجانب في كل '
                                                                    'إعلان.',
                                                            'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%ED%99%94%ED%95%99+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                            'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                     '화학 엔지니어'},
 ('south-korea', 'south-korea-civil-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «토목 엔지니어» '
                                                                 '٢- فلتر بالمدينة والخبرة ٣- افتح '
                                                                 'الإعلان وقدم بحسابك وارفع السيرة '
                                                                 'الذاتية',
                                                         'note': 'تم اختبار srcKeyword حياً: '
                                                                 'الكلمة الكورية تظهر في نموذج '
                                                                 'البحث. أغلب الإعلانات بالكورية '
                                                                 'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                 'الأجانب في كل إعلان.',
                                                         'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%ED%86%A0%EB%AA%A9+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                         'where': 'Work24 (고용24) — بحث مفلتر: 토목 '
                                                                  '엔지니어'},
 ('south-korea', 'south-korea-data-scientist-pathway'): {'fill': '١- الرابط يفتح نتائج «데이터 과학자» '
                                                                 '٢- فلتر بالمدينة والخبرة ٣- افتح '
                                                                 'الإعلان وقدم بحسابك وارفع السيرة '
                                                                 'الذاتية',
                                                         'note': 'تم اختبار srcKeyword حياً: '
                                                                 'الكلمة الكورية تظهر في نموذج '
                                                                 'البحث. أغلب الإعلانات بالكورية '
                                                                 'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                 'الأجانب في كل إعلان.',
                                                         'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EB%8D%B0%EC%9D%B4%ED%84%B0+%EA%B3%BC%ED%95%99%EC%9E%90',
                                                         'where': 'Work24 (고용24) — بحث مفلتر: 데이터 '
                                                                  '과학자'},
 ('south-korea', 'south-korea-dgist-graduate'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                         'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                         'الشهادات والتوصيات قبل الموعد',
                                                 'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                         'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                 'url': 'https://www.dgist.ac.kr/en/',
                                                 'where': 'موقع الجامعة الرسمي'},
 ('south-korea', 'south-korea-dgist-undergraduate'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                              'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                              'ارفع الشهادات والتوصيات قبل الموعد',
                                                      'note': 'لم يُستخرج رابط منح عميق حي من '
                                                              'الصفحة الرئيسية (حظر آلي/JS) — يبقى '
                                                              'عاماً',
                                                      'url': 'https://www.dgist.ac.kr/en/',
                                                      'where': 'موقع الجامعة الرسمي'},
 ('south-korea', 'south-korea-doctor-pathway'): {'fill': '١- الرابط يفتح نتائج «의사» ٢- فلتر '
                                                         'بالمدينة والخبرة ٣- افتح الإعلان وقدم '
                                                         'بحسابك وارفع السيرة الذاتية',
                                                 'note': 'تم اختبار srcKeyword حياً: الكلمة '
                                                         'الكورية تظهر في نموذج البحث. أغلب '
                                                         'الإعلانات بالكورية ولا فلتر تأشيرة؛ تأكد '
                                                         'من أهلية الأجانب في كل إعلان.',
                                                 'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%9D%98%EC%82%AC',
                                                 'where': 'Work24 (고용24) — بحث مفلتر: 의사'},
 ('south-korea', 'south-korea-electrical-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «전기 '
                                                                      '엔지니어» ٢- فلتر بالمدينة '
                                                                      'والخبرة ٣- افتح الإعلان '
                                                                      'وقدم بحسابك وارفع السيرة '
                                                                      'الذاتية',
                                                              'note': 'تم اختبار srcKeyword حياً: '
                                                                      'الكلمة الكورية تظهر في '
                                                                      'نموذج البحث. أغلب الإعلانات '
                                                                      'بالكورية ولا فلتر تأشيرة؛ '
                                                                      'تأكد من أهلية الأجانب في كل '
                                                                      'إعلان.',
                                                              'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%A0%84%EA%B8%B0+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                              'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                       '전기 엔지니어'},
 ('south-korea', 'south-korea-electronics-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «전자 '
                                                                       '엔지니어» ٢- فلتر بالمدينة '
                                                                       'والخبرة ٣- افتح الإعلان '
                                                                       'وقدم بحسابك وارفع السيرة '
                                                                       'الذاتية',
                                                               'note': 'تم اختبار srcKeyword حياً: '
                                                                       'الكلمة الكورية تظهر في '
                                                                       'نموذج البحث. أغلب '
                                                                       'الإعلانات بالكورية ولا '
                                                                       'فلتر تأشيرة؛ تأكد من أهلية '
                                                                       'الأجانب في كل إعلان.',
                                                               'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%A0%84%EC%9E%90+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                               'where': 'Work24 (고용24) — بحث '
                                                                        'مفلتر: 전자 엔지니어'},
 ('south-korea', 'south-korea-ewha-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                        'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                        'الدرجات والتوصيات وخطاب النية',
                                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                'url': 'https://www.ewha.ac.kr/ewhaen/index.do',
                                                'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-finance-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج «금융 '
                                                                     '전문가» ٢- فلتر بالمدينة '
                                                                     'والخبرة ٣- افتح الإعلان وقدم '
                                                                     'بحسابك وارفع السيرة الذاتية',
                                                             'note': 'تم اختبار srcKeyword حياً: '
                                                                     'الكلمة الكورية تظهر في نموذج '
                                                                     'البحث. أغلب الإعلانات '
                                                                     'بالكورية ولا فلتر تأشيرة؛ '
                                                                     'تأكد من أهلية الأجانب في كل '
                                                                     'إعلان.',
                                                             'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B8%88%EC%9C%B5+%EC%A0%84%EB%AC%B8%EA%B0%80',
                                                             'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                      '금융 전문가'},
 ('south-korea', 'south-korea-game-developer-pathway'): {'fill': '١- الرابط يفتح نتائج «게임 개발자» ٢- '
                                                                 'فلتر بالمدينة والخبرة ٣- افتح '
                                                                 'الإعلان وقدم بحسابك وارفع السيرة '
                                                                 'الذاتية',
                                                         'note': 'تم اختبار srcKeyword حياً: '
                                                                 'الكلمة الكورية تظهر في نموذج '
                                                                 'البحث. أغلب الإعلانات بالكورية '
                                                                 'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                 'الأجانب في كل إعلان.',
                                                         'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B2%8C%EC%9E%84+%EA%B0%9C%EB%B0%9C%EC%9E%90',
                                                         'where': 'Work24 (고용24) — بحث مفلتر: 게임 '
                                                                  '개발자'},
 ('south-korea', 'south-korea-gist-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                        'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                        'الدرجات والتوصيات وخطاب النية',
                                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                'url': 'https://www.gist.ac.kr/en/html/sub06/0601.html',
                                                'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-gist-undergraduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                             'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                             'وكشوف الدرجات والتوصيات وخطاب النية',
                                                     'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ '
                                                             'به',
                                                     'url': 'https://www.gist.ac.kr/en/html/sub06/0601.html',
                                                     'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-gks-graduate-embassy'): {'fill': '١- اختر مسار السفارة أو الجامعة '
                                                               'والدرجة ٢- ارفع الشهادات وخطة '
                                                               'الدراسة والتوصيات ٣- تابع إعلان '
                                                               'السنة الحالية',
                                                       'note': '',
                                                       'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                       'where': 'صفحة GKS الرسمية Study in Korea'},
 ('south-korea', 'south-korea-gks-graduate-university'): {'fill': '١- اختر مسار السفارة أو الجامعة '
                                                                  'والدرجة ٢- ارفع الشهادات وخطة '
                                                                  'الدراسة والتوصيات ٣- تابع إعلان '
                                                                  'السنة الحالية',
                                                          'note': '',
                                                          'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                          'where': 'صفحة GKS الرسمية Study in '
                                                                   'Korea'},
 ('south-korea', 'south-korea-gks-rd-special'): {'fill': '١- اختر مسار السفارة أو الجامعة والدرجة '
                                                         '٢- ارفع الشهادات وخطة الدراسة والتوصيات '
                                                         '٣- تابع إعلان السنة الحالية',
                                                 'note': '',
                                                 'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                 'where': 'صفحة GKS الرسمية Study in Korea'},
 ('south-korea', 'south-korea-gks-self-financed'): {'fill': '١- اختر مسار السفارة أو الجامعة '
                                                            'والدرجة ٢- ارفع الشهادات وخطة الدراسة '
                                                            'والتوصيات ٣- تابع إعلان السنة الحالية',
                                                    'note': '',
                                                    'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                    'where': 'صفحة GKS الرسمية Study in Korea'},
 ('south-korea', 'south-korea-gks-undergraduate-embassy'): {'fill': '١- اختر مسار السفارة أو '
                                                                    'الجامعة والدرجة ٢- ارفع '
                                                                    'الشهادات وخطة الدراسة '
                                                                    'والتوصيات ٣- تابع إعلان السنة '
                                                                    'الحالية',
                                                            'note': '',
                                                            'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                            'where': 'صفحة GKS الرسمية Study in '
                                                                     'Korea'},
 ('south-korea', 'south-korea-gks-undergraduate-university'): {'fill': '١- اختر مسار السفارة أو '
                                                                       'الجامعة والدرجة ٢- ارفع '
                                                                       'الشهادات وخطة الدراسة '
                                                                       'والتوصيات ٣- تابع إعلان '
                                                                       'السنة الحالية',
                                                               'note': '',
                                                               'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                                               'where': 'صفحة GKS الرسمية Study in '
                                                                        'Korea'},
 ('south-korea', 'south-korea-hanyang-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                           'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                           'وكشوف الدرجات والتوصيات وخطاب النية',
                                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                   'url': 'https://www.hanyang.ac.kr/web/eng/admissions',
                                                   'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-hotel-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «호텔 매니저» ٢- '
                                                                'فلتر بالمدينة والخبرة ٣- افتح '
                                                                'الإعلان وقدم بحسابك وارفع السيرة '
                                                                'الذاتية',
                                                        'note': 'تم اختبار srcKeyword حياً: الكلمة '
                                                                'الكورية تظهر في نموذج البحث. أغلب '
                                                                'الإعلانات بالكورية ولا فلتر '
                                                                'تأشيرة؛ تأكد من أهلية الأجانب في '
                                                                'كل إعلان.',
                                                        'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%ED%98%B8%ED%85%94+%EB%A7%A4%EB%8B%88%EC%A0%80',
                                                        'where': 'Work24 (고용24) — بحث مفلتر: 호텔 '
                                                                 '매니저'},
 ('south-korea', 'south-korea-international-sales-pathway'): {'fill': '١- الرابط يفتح نتائج «영업 '
                                                                      '담당자» ٢- فلتر بالمدينة '
                                                                      'والخبرة ٣- افتح الإعلان '
                                                                      'وقدم بحسابك وارفع السيرة '
                                                                      'الذاتية',
                                                              'note': 'تم اختبار srcKeyword حياً: '
                                                                      'الكلمة الكورية تظهر في '
                                                                      'نموذج البحث. أغلب الإعلانات '
                                                                      'بالكورية ولا فلتر تأشيرة؛ '
                                                                      'تأكد من أهلية الأجانب في كل '
                                                                      'إعلان.',
                                                              'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%98%81%EC%97%85+%EB%8B%B4%EB%8B%B9%EC%9E%90',
                                                              'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                       '영업 담당자'},
 ('south-korea', 'south-korea-investor-manager-pathway'): {'fill': '١- الرابط يفتح نتائج «투자 매니저» '
                                                                   '٢- فلتر بالمدينة والخبرة ٣- '
                                                                   'افتح الإعلان وقدم بحسابك وارفع '
                                                                   'السيرة الذاتية',
                                                           'note': 'تم اختبار srcKeyword حياً: '
                                                                   'الكلمة الكورية تظهر في نموذج '
                                                                   'البحث. أغلب الإعلانات بالكورية '
                                                                   'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                   'الأجانب في كل إعلان.',
                                                           'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%ED%88%AC%EC%9E%90+%EB%A7%A4%EB%8B%88%EC%A0%80',
                                                           'where': 'Work24 (고용24) — بحث مفلتر: 투자 '
                                                                    '매니저'},
 ('south-korea', 'south-korea-jeonbuk-national-graduate'): {'fill': '١- ادخل '
                                                                    'Admissions/Scholarships من '
                                                                    'القائمة ٢- اختر المنحة '
                                                                    'المذكورة ٣- ارفع الشهادات '
                                                                    'والتوصيات قبل الموعد',
                                                            'note': 'لم يُستخرج رابط منح عميق حي '
                                                                    'من الصفحة الرئيسية (حظر '
                                                                    'آلي/JS) — يبقى عاماً',
                                                            'url': 'https://www.jbnu.ac.kr/eng/',
                                                            'where': 'موقع الجامعة الرسمي'},
 ('south-korea', 'south-korea-k-culture-content-pathway'): {'fill': '١- الرابط يفتح نتائج «콘텐츠 '
                                                                    '제작자» ٢- فلتر بالمدينة والخبرة '
                                                                    '٣- افتح الإعلان وقدم بحسابك '
                                                                    'وارفع السيرة الذاتية',
                                                            'note': 'تم اختبار srcKeyword حياً: '
                                                                    'الكلمة الكورية تظهر في نموذج '
                                                                    'البحث. أغلب الإعلانات '
                                                                    'بالكورية ولا فلتر تأشيرة؛ '
                                                                    'تأكد من أهلية الأجانب في كل '
                                                                    'إعلان.',
                                                            'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%BD%98%ED%85%90%EC%B8%A0+%EC%A0%9C%EC%9E%91%EC%9E%90',
                                                            'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                     '콘텐츠 제작자'},
 ('south-korea', 'south-korea-kaist-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                         'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                         'وكشوف الدرجات والتوصيات وخطاب النية',
                                                 'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                 'url': 'https://admission.kaist.ac.kr/intl-graduate/FinancialSupport/Scholarship/KAISTScholarship',
                                                 'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-kaist-kgps'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                     'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                     'الدرجات والتوصيات وخطاب النية',
                                             'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                             'url': 'https://admission.kaist.ac.kr/intl-graduate/FinancialSupport/Scholarship/KAISTScholarship',
                                             'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-kaist-undergraduate'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                              'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                              'اشترط ٣- ارفع الشهادات وكشوف '
                                                              'الدرجات والتوصيات قبل الموعد',
                                                      'note': 'استُخرج الرابط من روابط الصفحة '
                                                              'الرئيسية الرسمية للجامعة '
                                                              '(scholarships/admissions)',
                                                      'url': 'https://admission.kaist.ac.kr/kaistAdmission/images/favicon.png',
                                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('south-korea', 'south-korea-kdi-school'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                     'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                     'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                             'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                     'الرسمية للجامعة (scholarships/admissions)',
                                             'url': 'https://www.kdischool.ac.kr/admissions',
                                             'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('south-korea', 'south-korea-korea-university-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد '
                                                                    '٢- اضغط Apply/تقديم القبول ٣- '
                                                                    'ارفع الشهادات وكشوف الدرجات '
                                                                    'والتوصيات وخطاب النية',
                                                            'note': 'رابط عميق موجود أصلاً وتم '
                                                                    'الاحتفاظ به | تم تصحيح رابط '
                                                                    'ميت 404 إلى الصفحة الرسمية '
                                                                    'الحالية',
                                                            'url': 'https://graduate2.korea.ac.kr/',
                                                            'where': 'صفحة المنحة/القبول الرسمية '
                                                                     'المحددة'},
 ('south-korea', 'south-korea-kyung-hee-graduate'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                             'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                             'ارفع الشهادات والتوصيات قبل الموعد',
                                                     'note': 'لم يُستخرج رابط منح عميق حي من '
                                                             'الصفحة الرئيسية (حظر آلي/JS) — يبقى '
                                                             'عاماً',
                                                     'url': 'https://www.khu.ac.kr/eng/',
                                                     'where': 'موقع الجامعة الرسمي'},
 ('south-korea', 'south-korea-logistics-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج «물류 '
                                                                       '전문가» ٢- فلتر بالمدينة '
                                                                       'والخبرة ٣- افتح الإعلان '
                                                                       'وقدم بحسابك وارفع السيرة '
                                                                       'الذاتية',
                                                               'note': 'تم اختبار srcKeyword حياً: '
                                                                       'الكلمة الكورية تظهر في '
                                                                       'نموذج البحث. أغلب '
                                                                       'الإعلانات بالكورية ولا '
                                                                       'فلتر تأشيرة؛ تأكد من أهلية '
                                                                       'الأجانب في كل إعلان.',
                                                               'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EB%AC%BC%EB%A5%98+%EC%A0%84%EB%AC%B8%EA%B0%80',
                                                               'where': 'Work24 (고용24) — بحث '
                                                                        'مفلتر: 물류 전문가'},
 ('south-korea', 'south-korea-marketing-specialist-pathway'): {'fill': '١- الرابط يفتح نتائج «마케팅 '
                                                                       '전문가» ٢- فلتر بالمدينة '
                                                                       'والخبرة ٣- افتح الإعلان '
                                                                       'وقدم بحسابك وارفع السيرة '
                                                                       'الذاتية',
                                                               'note': 'تم اختبار srcKeyword حياً: '
                                                                       'الكلمة الكورية تظهر في '
                                                                       'نموذج البحث. أغلب '
                                                                       'الإعلانات بالكورية ولا '
                                                                       'فلتر تأشيرة؛ تأكد من أهلية '
                                                                       'الأجانب في كل إعلان.',
                                                               'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EB%A7%88%EC%BC%80%ED%8C%85+%EC%A0%84%EB%AC%B8%EA%B0%80',
                                                               'where': 'Work24 (고용24) — بحث '
                                                                        'مفلتر: 마케팅 전문가'},
 ('south-korea', 'south-korea-mechanical-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «기계 '
                                                                      '엔지니어» ٢- فلتر بالمدينة '
                                                                      'والخبرة ٣- افتح الإعلان '
                                                                      'وقدم بحسابك وارفع السيرة '
                                                                      'الذاتية',
                                                              'note': 'تم اختبار srcKeyword حياً: '
                                                                      'الكلمة الكورية تظهر في '
                                                                      'نموذج البحث. أغلب الإعلانات '
                                                                      'بالكورية ولا فلتر تأشيرة؛ '
                                                                      'تأكد من أهلية الأجانب في كل '
                                                                      'إعلان.',
                                                              'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B8%B0%EA%B3%84+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                              'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                       '기계 엔지니어'},
 ('south-korea', 'south-korea-nurse-pathway'): {'fill': '١- الرابط يفتح نتائج «간호사» ٢- فلتر '
                                                        'بالمدينة والخبرة ٣- افتح الإعلان وقدم '
                                                        'بحسابك وارفع السيرة الذاتية',
                                                'note': 'تم اختبار srcKeyword حياً: الكلمة الكورية '
                                                        'تظهر في نموذج البحث. أغلب الإعلانات '
                                                        'بالكورية ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                        'الأجانب في كل إعلان.',
                                                'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B0%84%ED%98%B8%EC%82%AC',
                                                'where': 'Work24 (고용24) — بحث مفلتر: 간호사'},
 ('south-korea', 'south-korea-posco-asia-fellowship'): {'fill': '١- ادخل Admissions/Scholarships '
                                                                'من القائمة ٢- اختر المنحة '
                                                                'المذكورة ٣- ارفع الشهادات '
                                                                'والتوصيات قبل الموعد',
                                                        'note': 'لم يُستخرج رابط منح عميق حي من '
                                                                'الصفحة الرئيسية (حظر آلي/JS) — '
                                                                'يبقى عاماً',
                                                        'url': 'https://www.postf.org/en/',
                                                        'where': 'موقع الجامعة الرسمي'},
 ('south-korea', 'south-korea-postech-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                           'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                           'وكشوف الدرجات والتوصيات وخطاب النية',
                                                   'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به '
                                                           '| تم تصحيح رابط ميت 404 إلى الصفحة '
                                                           'الرسمية الحالية',
                                                   'url': 'https://postech.ac.kr/eng/',
                                                   'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-professor-pathway'): {'fill': '١- الرابط يفتح نتائج «교수» ٢- فلتر '
                                                            'بالمدينة والخبرة ٣- افتح الإعلان وقدم '
                                                            'بحسابك وارفع السيرة الذاتية',
                                                    'note': 'تم اختبار srcKeyword حياً: الكلمة '
                                                            'الكورية تظهر في نموذج البحث. أغلب '
                                                            'الإعلانات بالكورية ولا فلتر تأشيرة؛ '
                                                            'تأكد من أهلية الأجانب في كل إعلان.',
                                                    'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B5%90%EC%88%98',
                                                    'where': 'Work24 (고용24) — بحث مفلتر: 교수'},
 ('south-korea', 'south-korea-pusan-national-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                                  'اضغط Apply/تقديم القبول ٣- ارفع '
                                                                  'الشهادات وكشوف الدرجات '
                                                                  'والتوصيات وخطاب النية',
                                                          'note': 'رابط عميق موجود أصلاً وتم '
                                                                  'الاحتفاظ به',
                                                          'url': 'https://www.pusan.ac.kr/eng/Main.do',
                                                          'where': 'صفحة المنحة/القبول الرسمية '
                                                                   'المحددة'},
 ('south-korea', 'south-korea-semiconductor-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                         '«반도체 엔지니어» ٢- فلتر '
                                                                         'بالمدينة والخبرة ٣- افتح '
                                                                         'الإعلان وقدم بحسابك '
                                                                         'وارفع السيرة الذاتية',
                                                                 'note': 'تم اختبار srcKeyword '
                                                                         'حياً: الكلمة الكورية '
                                                                         'تظهر في نموذج البحث. '
                                                                         'أغلب الإعلانات بالكورية '
                                                                         'ولا فلتر تأشيرة؛ تأكد من '
                                                                         'أهلية الأجانب في كل '
                                                                         'إعلان.',
                                                                 'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EB%B0%98%EB%8F%84%EC%B2%B4+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                                 'where': 'Work24 (고용24) — بحث '
                                                                          'مفلتر: 반도체 엔지니어'},
 ('south-korea', 'south-korea-shipbuilding-engineer-pathway'): {'fill': '١- الرابط يفتح نتائج «조선 '
                                                                        '엔지니어» ٢- فلتر بالمدينة '
                                                                        'والخبرة ٣- افتح الإعلان '
                                                                        'وقدم بحسابك وارفع السيرة '
                                                                        'الذاتية',
                                                                'note': 'تم اختبار srcKeyword '
                                                                        'حياً: الكلمة الكورية تظهر '
                                                                        'في نموذج البحث. أغلب '
                                                                        'الإعلانات بالكورية ولا '
                                                                        'فلتر تأشيرة؛ تأكد من '
                                                                        'أهلية الأجانب في كل '
                                                                        'إعلان.',
                                                                'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%A1%B0%EC%84%A0+%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4',
                                                                'where': 'Work24 (고용24) — بحث '
                                                                         'مفلتر: 조선 엔지니어'},
 ('south-korea', 'south-korea-skku-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                        'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                        'الدرجات والتوصيات وخطاب النية',
                                                'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                'url': 'https://graduate.skku.edu/graduate_eng/index.do',
                                                'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-snu-gsfs'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                   'Apply/تقديم القبول ٣- ارفع الشهادات وكشوف '
                                                   'الدرجات والتوصيات وخطاب النية',
                                           'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                           'url': 'https://en.snu.ac.kr/admission/graduate/scholarships/before_application',
                                           'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-snu-president-fellowship'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- '
                                                                   'اضغط Apply/تقديم القبول ٣- '
                                                                   'ارفع الشهادات وكشوف الدرجات '
                                                                   'والتوصيات وخطاب النية',
                                                           'note': 'رابط عميق موجود أصلاً وتم '
                                                                   'الاحتفاظ به',
                                                           'url': 'https://en.snu.ac.kr/admission/graduate/scholarships/before_application',
                                                           'where': 'صفحة المنحة/القبول الرسمية '
                                                                    'المحددة'},
 ('south-korea', 'south-korea-software-developer-pathway'): {'fill': '١- الرابط يفتح نتائج «소프트웨어 '
                                                                     '개발자» ٢- فلتر بالمدينة '
                                                                     'والخبرة ٣- افتح الإعلان وقدم '
                                                                     'بحسابك وارفع السيرة الذاتية',
                                                             'note': 'تم اختبار srcKeyword حياً: '
                                                                     'الكلمة الكورية تظهر في نموذج '
                                                                     'البحث. أغلب الإعلانات '
                                                                     'بالكورية ولا فلتر تأشيرة؛ '
                                                                     'تأكد من أهلية الأجانب في كل '
                                                                     'إعلان.',
                                                             'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%86%8C%ED%94%84%ED%8A%B8%EC%9B%A8%EC%96%B4+%EA%B0%9C%EB%B0%9C%EC%9E%90',
                                                             'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                      '소프트웨어 개발자'},
 ('south-korea', 'south-korea-sogang-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                  'url': 'https://wwwe.sogang.ac.kr/wwwe/index_new.html',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'south-korea-startup-founder-pathway'): {'fill': '١- الرابط يفتح نتائج «창업자» ٢- '
                                                                  'فلتر بالمدينة والخبرة ٣- افتح '
                                                                  'الإعلان وقدم بحسابك وارفع '
                                                                  'السيرة الذاتية',
                                                          'note': 'تم اختبار srcKeyword حياً: '
                                                                  'الكلمة الكورية تظهر في نموذج '
                                                                  'البحث. أغلب الإعلانات بالكورية '
                                                                  'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                  'الأجانب في كل إعلان.',
                                                          'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%B0%BD%EC%97%85%EC%9E%90',
                                                          'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                   '창업자'},
 ('south-korea', 'south-korea-teacher-international-pathway'): {'fill': '١- الرابط يفتح نتائج «교사» '
                                                                        '٢- فلتر بالمدينة والخبرة '
                                                                        '٣- افتح الإعلان وقدم '
                                                                        'بحسابك وارفع السيرة '
                                                                        'الذاتية',
                                                                'note': 'تم اختبار srcKeyword '
                                                                        'حياً: الكلمة الكورية تظهر '
                                                                        'في نموذج البحث. أغلب '
                                                                        'الإعلانات بالكورية ولا '
                                                                        'فلتر تأشيرة؛ تأكد من '
                                                                        'أهلية الأجانب في كل '
                                                                        'إعلان.',
                                                                'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B5%90%EC%82%AC',
                                                                'where': 'Work24 (고용24) — بحث '
                                                                         'مفلتر: 교사'},
 ('south-korea', 'south-korea-tour-guide-arabic-pathway'): {'fill': '١- الرابط يفتح نتائج «관광 가이드» '
                                                                    '٢- فلتر بالمدينة والخبرة ٣- '
                                                                    'افتح الإعلان وقدم بحسابك '
                                                                    'وارفع السيرة الذاتية',
                                                            'note': 'تم اختبار srcKeyword حياً: '
                                                                    'الكلمة الكورية تظهر في نموذج '
                                                                    'البحث. أغلب الإعلانات '
                                                                    'بالكورية ولا فلتر تأشيرة؛ '
                                                                    'تأكد من أهلية الأجانب في كل '
                                                                    'إعلان.',
                                                            'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EA%B4%80%EA%B4%91+%EA%B0%80%EC%9D%B4%EB%93%9C',
                                                            'where': 'Work24 (고용24) — بحث مفلتر: '
                                                                     '관광 가이드'},
 ('south-korea', 'south-korea-ui-ux-designer-pathway'): {'fill': '١- الرابط يفتح نتائج «UI UX '
                                                                 '디자이너» ٢- فلتر بالمدينة والخبرة '
                                                                 '٣- افتح الإعلان وقدم بحسابك '
                                                                 'وارفع السيرة الذاتية',
                                                         'note': 'تم اختبار srcKeyword حياً: '
                                                                 'الكلمة الكورية تظهر في نموذج '
                                                                 'البحث. أغلب الإعلانات بالكورية '
                                                                 'ولا فلتر تأشيرة؛ تأكد من أهلية '
                                                                 'الأجانب في كل إعلان.',
                                                         'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=UI+UX+%EB%94%94%EC%9E%90%EC%9D%B4%EB%84%88',
                                                         'where': 'Work24 (고용24) — بحث مفلتر: UI '
                                                                  'UX 디자이너'},
 ('south-korea', 'south-korea-unist-graduate'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                         'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                         'ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                         'قبل الموعد',
                                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                         'الرسمية للجامعة '
                                                         '(scholarships/admissions)',
                                                 'url': 'https://www.unist.ac.kr/unist/admissions/scholarship-info-grad.do',
                                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('south-korea', 'south-korea-unist-undergraduate'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                              'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                              'اشترط ٣- ارفع الشهادات وكشوف '
                                                              'الدرجات والتوصيات قبل الموعد',
                                                      'note': 'استُخرج الرابط من روابط الصفحة '
                                                              'الرئيسية الرسمية للجامعة '
                                                              '(scholarships/admissions)',
                                                      'url': 'https://adm-u.unist.ac.kr/admission/index.do',
                                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('south-korea', 'south-korea-university-researcher-pathway'): {'fill': '١- الرابط يفتح نتائج '
                                                                        '«연구원» ٢- فلتر بالمدينة '
                                                                        'والخبرة ٣- افتح الإعلان '
                                                                        'وقدم بحسابك وارفع السيرة '
                                                                        'الذاتية',
                                                                'note': 'تم اختبار srcKeyword '
                                                                        'حياً: الكلمة الكورية تظهر '
                                                                        'في نموذج البحث. أغلب '
                                                                        'الإعلانات بالكورية ولا '
                                                                        'فلتر تأشيرة؛ تأكد من '
                                                                        'أهلية الأجانب في كل '
                                                                        'إعلان.',
                                                                'url': 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do?srcKeyword=%EC%97%B0%EA%B5%AC%EC%9B%90',
                                                                'where': 'Work24 (고용24) — بحث '
                                                                         'مفلتر: 연구원'},
 ('south-korea', 'south-korea-ust-graduate'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                       'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                       'ارفع الشهادات وكشوف الدرجات والتوصيات قبل '
                                                       'الموعد',
                                               'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                       'الرسمية للجامعة (scholarships/admissions)',
                                               'url': 'https://admission.ust.ac.kr/admission_eng/index.do',
                                               'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('south-korea', 'south-korea-yonsei-graduate'): {'fill': '١- اقرأ شروط المنحة والموعد ٢- اضغط '
                                                          'Apply/تقديم القبول ٣- ارفع الشهادات '
                                                          'وكشوف الدرجات والتوصيات وخطاب النية',
                                                  'note': 'رابط عميق موجود أصلاً وتم الاحتفاظ به',
                                                  'url': 'https://graduate.yonsei.ac.kr/graduate_en/index.do',
                                                  'where': 'صفحة المنحة/القبول الرسمية المحددة'},
 ('south-korea', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                 'note': 'alias',
                                 'url': 'https://www.studyinkorea.go.kr/',
                                 'where': 'المصدر الرسمي'},
 ('south-korea', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                   'note': 'alias',
                                   'url': 'https://www.visa.go.kr/',
                                   'where': 'المصدر الرسمي'},
 ('south-korea', 'visa-citizenship'): {'fill': '١- اختر خدمة الإقامة (D-10/دائمة/جنسية) ٢- '
                                               'احجز/قدم إلكترونياً إن كنت مقيماً ٣- ارفع المؤهل '
                                               'والنقاط والمستندات',
                                       'note': '',
                                       'url': 'https://www.hikorea.go.kr/Main.pt',
                                       'where': 'HiKorea الرسمي لخدمات الإقامة'},
 ('south-korea', 'visa-d10-job-seeker'): {'fill': '١- اختر خدمة الإقامة (D-10/دائمة/جنسية) ٢- '
                                                  'احجز/قدم إلكترونياً إن كنت مقيماً ٣- ارفع '
                                                  'المؤهل والنقاط والمستندات',
                                          'note': '',
                                          'url': 'https://www.hikorea.go.kr/Main.pt',
                                          'where': 'HiKorea الرسمي لخدمات الإقامة'},
 ('south-korea', 'visa-d8-investor'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من القائمة '
                                               '٢- جهز مستندات النوع وقدم في السفارة/مركز '
                                               'التأشيرات ٣- تابع برقم الطلب',
                                       'note': '',
                                       'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                       'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'visa-e2-teacher'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من القائمة '
                                              '٢- جهز مستندات النوع وقدم في السفارة/مركز التأشيرات '
                                              '٣- تابع برقم الطلب',
                                      'note': '',
                                      'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                      'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'visa-e7-skilled'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من القائمة '
                                              '٢- جهز مستندات النوع وقدم في السفارة/مركز التأشيرات '
                                              '٣- تابع برقم الطلب',
                                      'note': '',
                                      'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                      'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'visa-e9-eps'): {'fill': '١- تأكد أن بلدك ضمن دول EPS وسجل لاختبار اللغة ٢- اجتز '
                                          'EPS-TOPIK والمهارات ٣- انتظر ترشيح صاحب عمل ثم E-9',
                                  'note': '',
                                  'url': 'https://www.eps.go.kr/eo/langMain.eo?langCD=en',
                                  'where': 'نظام EPS الرسمي للعمالة'},
 ('south-korea', 'visa-family'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من القائمة ٢- '
                                          'جهز مستندات النوع وقدم في السفارة/مركز التأشيرات ٣- '
                                          'تابع برقم الطلب',
                                  'note': '',
                                  'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                  'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'visa-permanent-residence'): {'fill': '١- اختر خدمة الإقامة (D-10/دائمة/جنسية) ٢- '
                                                       'احجز/قدم إلكترونياً إن كنت مقيماً ٣- ارفع '
                                                       'المؤهل والنقاط والمستندات',
                                               'note': '',
                                               'url': 'https://www.hikorea.go.kr/Main.pt',
                                               'where': 'HiKorea الرسمي لخدمات الإقامة'},
 ('south-korea', 'visa-startup-d8-4'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من '
                                                'القائمة ٢- جهز مستندات النوع وقدم في السفارة/مركز '
                                                'التأشيرات ٣- تابع برقم الطلب',
                                        'note': '',
                                        'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                        'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'visa-student'): {'fill': '١- اختر مسار GKS أو قبول جامعي ٢- ارفع الشهادات وخطة '
                                           'الدراسة ٣- بعد القبول قدم D-2 في السفارة',
                                   'note': '',
                                   'url': 'https://www.studyinkorea.go.kr/ko/plan/scholarship.do?tab=gks-tab1',
                                   'where': 'Study in Korea: منح GKS والتأشيرة'},
 ('south-korea', 'visa-visitor'): {'fill': '١- اختر رمز تأشيرتك (C-3/E-7/D-8/E-2/F) من القائمة ٢- '
                                           'جهز مستندات النوع وقدم في السفارة/مركز التأشيرات ٣- '
                                           'تابع برقم الطلب',
                                   'note': '',
                                   'url': 'https://www.visa.go.kr/openPage.do?MENU_ID=10101',
                                   'where': 'بوابة التأشيرات الكورية: أنواع التأشيرات'},
 ('south-korea', 'work-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                'note': 'alias',
                                'url': 'https://www.visa.go.kr/',
                                'where': 'المصدر الرسمي'},
 ('thailand', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                                   'note': 'alias',
                                   'url': 'https://ltr.boi.go.th/',
                                   'where': 'المصدر الرسمي'},
 ('thailand', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                              'note': 'alias',
                              'url': 'https://www.thaievisa.go.th/',
                              'where': 'المصدر الرسمي'},
 ('thailand', 'thailand'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                    'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                    'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                            'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                            'url': 'https://www.thaievisa.go.th/',
                            'where': 'Thai e-Visa: Non-B'},
 ('thailand', 'thailand-agriculture-specialist-isan'): {'fill': '١- اكتب «agriculture specialist» '
                                                                'في خانة بحث الوظائف/المهنة ٢- '
                                                                'فلتر بالمدينة ٣- افتح الإعلان '
                                                                'وقدم وارفع السيرة الذاتية '
                                                                'والشهادات',
                                                        'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                                'الحي؛ لا رابط بحث مفلتر موثق. '
                                                                'اكتب الكلمة '
                                                                'الإنجليزية/التايلاندية في تطبيق '
                                                                'Smart Job Center أو قدم لدى صاحب '
                                                                'الشغل مباشرة؛ تصريح العمل على '
                                                                'صاحب الشغل.',
                                                        'url': 'https://www.doe.go.th/',
                                                        'where': 'DOE Smart Job Center / '
                                                                 'ไทยมีงานทำ — ابحث: agriculture '
                                                                 'specialist'},
 ('thailand', 'thailand-airline-operations-bangkok'): {'fill': '١- اكتب «airline operations» في '
                                                               'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                               'بالمدينة ٣- افتح الإعلان وقدم '
                                                               'وارفع السيرة الذاتية والشهادات',
                                                       'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                               'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                               'الكلمة الإنجليزية/التايلاندية في '
                                                               'تطبيق Smart Job Center أو قدم لدى '
                                                               'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                               'صاحب الشغل.',
                                                       'url': 'https://www.doe.go.th/',
                                                       'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                                '— ابحث: airline operations'},
 ('thailand', 'thailand-ait-researcher-pathum-thani'): {'fill': '١- اكتب «researcher» في خانة بحث '
                                                                'الوظائف/المهنة ٢- فلتر بالمدينة '
                                                                '٣- افتح الإعلان وقدم وارفع السيرة '
                                                                'الذاتية والشهادات',
                                                        'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                                'الحي؛ لا رابط بحث مفلتر موثق. '
                                                                'اكتب الكلمة '
                                                                'الإنجليزية/التايلاندية في تطبيق '
                                                                'Smart Job Center أو قدم لدى صاحب '
                                                                'الشغل مباشرة؛ تصريح العمل على '
                                                                'صاحب الشغل.',
                                                        'url': 'https://www.doe.go.th/',
                                                        'where': 'DOE Smart Job Center / '
                                                                 'ไทยมีงานทำ — ابحث: researcher'},
 ('thailand', 'thailand-ait-royal-thai-government'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                              'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                              'ارفع الشهادات والتوصيات قبل الموعد',
                                                      'note': 'لم يُستخرج رابط منح عميق حي من '
                                                              'الصفحة الرئيسية (حظر آلي/JS) — يبقى '
                                                              'عاماً',
                                                      'url': 'https://ait.ac.th/',
                                                      'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-architect-bangkok'): {'fill': '١- اكتب «architect» في خانة بحث '
                                                      'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                      'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                              'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ لا '
                                                      'رابط بحث مفلتر موثق. اكتب الكلمة '
                                                      'الإنجليزية/التايلاندية في تطبيق Smart Job '
                                                      'Center أو قدم لدى صاحب الشغل مباشرة؛ تصريح '
                                                      'العمل على صاحب الشغل.',
                                              'url': 'https://www.doe.go.th/',
                                              'where': 'DOE Smart Job Center / ไทยมีงานทำ — ابحث: '
                                                       'architect'},
 ('thailand', 'thailand-asean-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                      '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                      'والتوصيات قبل الموعد',
                                              'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                      'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                              'url': 'https://www.mfa.go.th/',
                                              'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-asian-development-bank-scholarship'): {'fill': '١- اقرأ شروط المنحة '
                                                                       'والموعد ٢- اضغط '
                                                                       'Apply/تقديم القبول ٣- ارفع '
                                                                       'الشهادات وكشوف الدرجات '
                                                                       'والتوصيات وخطاب النية',
                                                               'note': 'رابط عميق موجود أصلاً وتم '
                                                                       'الاحتفاظ به',
                                                               'url': 'https://www.adb.org/work-with-us/careers/japan-scholarship-program',
                                                               'where': 'صفحة المنحة/القبول '
                                                                        'الرسمية المحددة'},
 ('thailand', 'thailand-automotive-engineer-rayong'): {'fill': '١- اكتب «automotive engineer» في '
                                                               'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                               'بالمدينة ٣- افتح الإعلان وقدم '
                                                               'وارفع السيرة الذاتية والشهادات',
                                                       'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                               'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                               'الكلمة الإنجليزية/التايلاندية في '
                                                               'تطبيق Smart Job Center أو قدم لدى '
                                                               'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                               'صاحب الشغل.',
                                                       'url': 'https://www.doe.go.th/',
                                                       'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                                '— ابحث: automotive engineer'},
 ('thailand', 'thailand-burapha-graduate-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة '
                                                                 'في عنوان الصفحة ٢- قدم القبول '
                                                                 'أولاً إن اشترط ٣- ارفع الشهادات '
                                                                 'وكشوف الدرجات والتوصيات قبل '
                                                                 'الموعد',
                                                         'note': 'استُخرج الرابط من روابط الصفحة '
                                                                 'الرئيسية الرسمية للجامعة '
                                                                 '(scholarships/admissions)',
                                                         'url': 'https://www.buu.ac.th/buu-admission/',
                                                         'where': 'صفحة المنح/القبول الرسمية '
                                                                  'للجامعة'},
 ('thailand', 'thailand-chef-bangkok'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- '
                                                 'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                                 'الذاتية والشهادات',
                                         'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ لا رابط '
                                                 'بحث مفلتر موثق. اكتب الكلمة '
                                                 'الإنجليزية/التايلاندية في تطبيق Smart Job Center '
                                                 'أو قدم لدى صاحب الشغل مباشرة؛ تصريح العمل على '
                                                 'صاحب الشغل.',
                                         'url': 'https://www.doe.go.th/',
                                         'where': 'DOE Smart Job Center / ไทยมีงานทำ — ابحث: chef'},
 ('thailand', 'thailand-chemical-engineer-map-ta-phut'): {'fill': '١- اكتب «chemical engineer» في '
                                                                  'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                                  'بالمدينة ٣- افتح الإعلان وقدم '
                                                                  'وارفع السيرة الذاتية والشهادات',
                                                          'note': 'smartjob.doe.go.th لم يستجب '
                                                                  'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                  'موثق. اكتب الكلمة '
                                                                  'الإنجليزية/التايلاندية في تطبيق '
                                                                  'Smart Job Center أو قدم لدى '
                                                                  'صاحب الشغل مباشرة؛ تصريح العمل '
                                                                  'على صاحب الشغل.',
                                                          'url': 'https://www.doe.go.th/',
                                                          'where': 'DOE Smart Job Center / '
                                                                   'ไทยมีงานทำ — ابحث: chemical '
                                                                   'engineer'},
 ('thailand', 'thailand-chiang-mai-university-scholarship'): {'fill': '١- ادخل '
                                                                      'Admissions/Scholarships من '
                                                                      'القائمة ٢- اختر المنحة '
                                                                      'المذكورة ٣- ارفع الشهادات '
                                                                      'والتوصيات قبل الموعد',
                                                              'note': 'لم يُستخرج رابط منح عميق حي '
                                                                      'من الصفحة الرئيسية (حظر '
                                                                      'آلي/JS) — يبقى عاماً',
                                                              'url': 'https://www.cmu.ac.th/',
                                                              'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-chulabhorn-graduate-institute'): {'fill': '١- اختر المنحة/الدرجة المذكورة '
                                                                  'في عنوان الصفحة ٢- قدم القبول '
                                                                  'أولاً إن اشترط ٣- ارفع الشهادات '
                                                                  'وكشوف الدرجات والتوصيات قبل '
                                                                  'الموعد',
                                                          'note': 'استُخرج الرابط من روابط الصفحة '
                                                                  'الرئيسية الرسمية للجامعة '
                                                                  '(scholarships/admissions)',
                                                          'url': 'https://www.cgi.ac.th/admissions/cgi-scholarship-1/',
                                                          'where': 'صفحة المنح/القبول الرسمية '
                                                                   'للجامعة'},
 ('thailand', 'thailand-chulalongkorn-graduate-full'): {'fill': '١- ادخل Admissions/Scholarships '
                                                                'من القائمة ٢- اختر المنحة '
                                                                'المذكورة ٣- ارفع الشهادات '
                                                                'والتوصيات قبل الموعد',
                                                        'note': 'رابط قبول محدد تم التحقق منه حياً '
                                                                '(200)؛ اختر المنحة/البرنامج '
                                                                'المذكور داخل الصفحة',
                                                        'url': 'https://www.chula.ac.th/en/admissions/',
                                                        'where': 'صفحة القبول/الدراسات العليا '
                                                                 'الرسمية للجامعة'},
 ('thailand', 'thailand-construction-manager-bangkok'): {'fill': '١- اكتب «construction worker» في '
                                                                 'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                                 'بالمدينة ٣- افتح الإعلان وقدم '
                                                                 'وارفع السيرة الذاتية والشهادات',
                                                         'note': 'smartjob.doe.go.th لم يستجب '
                                                                 'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                 'موثق. اكتب الكلمة '
                                                                 'الإنجليزية/التايلاندية في تطبيق '
                                                                 'Smart Job Center أو قدم لدى صاحب '
                                                                 'الشغل مباشرة؛ تصريح العمل على '
                                                                 'صاحب الشغل.',
                                                         'url': 'https://www.doe.go.th/',
                                                         'where': 'DOE Smart Job Center / '
                                                                  'ไทยมีงานทำ — ابحث: construction '
                                                                  'worker'},
 ('thailand', 'thailand-customer-support-arabic-bangkok'): {'fill': '١- اكتب «customer support '
                                                                    'Arabic» في خانة بحث '
                                                                    'الوظائف/المهنة ٢- فلتر '
                                                                    'بالمدينة ٣- افتح الإعلان وقدم '
                                                                    'وارفع السيرة الذاتية '
                                                                    'والشهادات',
                                                            'note': 'smartjob.doe.go.th لم يستجب '
                                                                    'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                    'موثق. اكتب الكلمة '
                                                                    'الإنجليزية/التايلاندية في '
                                                                    'تطبيق Smart Job Center أو قدم '
                                                                    'لدى صاحب الشغل مباشرة؛ تصريح '
                                                                    'العمل على صاحب الشغل.',
                                                            'url': 'https://www.doe.go.th/',
                                                            'where': 'DOE Smart Job Center / '
                                                                     'ไทยมีงานทำ — ابحث: customer '
                                                                     'support Arabic'},
 ('thailand', 'thailand-data-scientist-bangkok'): {'fill': '١- اكتب «data scientist» في خانة بحث '
                                                           'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                           'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                           'والشهادات',
                                                   'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                           'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                           'الكلمة الإنجليزية/التايلاندية في تطبيق '
                                                           'Smart Job Center أو قدم لدى صاحب الشغل '
                                                           'مباشرة؛ تصريح العمل على صاحب الشغل.',
                                                   'url': 'https://www.doe.go.th/',
                                                   'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                            'ابحث: data scientist'},
 ('thailand', 'thailand-digital-marketing-bangkok'): {'fill': '١- اكتب «marketing specialist» في '
                                                              'خانة بحث الوظائف/المهنة ٢- فلتر '
                                                              'بالمدينة ٣- افتح الإعلان وقدم وارفع '
                                                              'السيرة الذاتية والشهادات',
                                                      'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                              'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                              'الكلمة الإنجليزية/التايلاندية في '
                                                              'تطبيق Smart Job Center أو قدم لدى '
                                                              'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                              'صاحب الشغل.',
                                                      'url': 'https://www.doe.go.th/',
                                                      'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                               '— ابحث: marketing specialist'},
 ('thailand', 'thailand-dive-instructor-koh-tao'): {'fill': '١- اكتب «dive instructor» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                            'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                            'الكلمة الإنجليزية/التايلاندية في '
                                                            'تطبيق Smart Job Center أو قدم لدى '
                                                            'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                            'صاحب الشغل.',
                                                    'url': 'https://www.doe.go.th/',
                                                    'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                             'ابحث: dive instructor'},
 ('thailand', 'thailand-doctor-international-hospital-bangkok'): {'fill': '١- اكتب «doctor» في '
                                                                          'خانة بحث الوظائف/المهنة '
                                                                          '٢- فلتر بالمدينة ٣- '
                                                                          'افتح الإعلان وقدم وارفع '
                                                                          'السيرة الذاتية '
                                                                          'والشهادات',
                                                                  'note': 'smartjob.doe.go.th لم '
                                                                          'يستجب للفحص الحي؛ لا '
                                                                          'رابط بحث مفلتر موثق. '
                                                                          'اكتب الكلمة '
                                                                          'الإنجليزية/التايلاندية '
                                                                          'في تطبيق Smart Job '
                                                                          'Center أو قدم لدى صاحب '
                                                                          'الشغل مباشرة؛ تصريح '
                                                                          'العمل على صاحب الشغل.',
                                                                  'url': 'https://www.doe.go.th/',
                                                                  'where': 'DOE Smart Job Center / '
                                                                           'ไทยมีงานทำ — ابحث: '
                                                                           'doctor'},
 ('thailand', 'thailand-electronics-engineer-ayutthaya'): {'fill': '١- اكتب «electronics engineer» '
                                                                   'في خانة بحث الوظائف/المهنة ٢- '
                                                                   'فلتر بالمدينة ٣- افتح الإعلان '
                                                                   'وقدم وارفع السيرة الذاتية '
                                                                   'والشهادات',
                                                           'note': 'smartjob.doe.go.th لم يستجب '
                                                                   'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                   'موثق. اكتب الكلمة '
                                                                   'الإنجليزية/التايلاندية في '
                                                                   'تطبيق Smart Job Center أو قدم '
                                                                   'لدى صاحب الشغل مباشرة؛ تصريح '
                                                                   'العمل على صاحب الشغل.',
                                                           'url': 'https://www.doe.go.th/',
                                                           'where': 'DOE Smart Job Center / '
                                                                    'ไทยมีงานทำ — ابحث: '
                                                                    'electronics engineer'},
 ('thailand', 'thailand-english-teacher-bangkok'): {'fill': '١- اكتب «teacher» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                            'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                            'الكلمة الإنجليزية/التايلاندية في '
                                                            'تطبيق Smart Job Center أو قدم لدى '
                                                            'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                            'صاحب الشغل.',
                                                    'url': 'https://www.doe.go.th/',
                                                    'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                             'ابحث: teacher'},
 ('thailand', 'thailand-erasmus-mundus-thailand-partner'): {'fill': '١- اقرأ شروط المنحة والموعد '
                                                                    '٢- اضغط Apply/تقديم القبول ٣- '
                                                                    'ارفع الشهادات وكشوف الدرجات '
                                                                    'والتوصيات وخطاب النية',
                                                            'note': 'رابط عميق موجود أصلاً وتم '
                                                                    'الاحتفاظ به',
                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحة المنحة/القبول الرسمية '
                                                                     'المحددة'},
 ('thailand', 'thailand-finance-analyst-bangkok'): {'fill': '١- اكتب «finance analyst» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                            'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                            'الكلمة الإنجليزية/التايلاندية في '
                                                            'تطبيق Smart Job Center أو قدم لدى '
                                                            'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                            'صاحب الشغل.',
                                                    'url': 'https://www.doe.go.th/',
                                                    'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                             'ابحث: finance analyst'},
 ('thailand', 'thailand-food-technologist-samut-prakan'): {'fill': '١- اكتب «food technologist» في '
                                                                   'خانة بحث الوظائف/المهنة ٢- '
                                                                   'فلتر بالمدينة ٣- افتح الإعلان '
                                                                   'وقدم وارفع السيرة الذاتية '
                                                                   'والشهادات',
                                                           'note': 'smartjob.doe.go.th لم يستجب '
                                                                   'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                   'موثق. اكتب الكلمة '
                                                                   'الإنجليزية/التايلاندية في '
                                                                   'تطبيق Smart Job Center أو قدم '
                                                                   'لدى صاحب الشغل مباشرة؛ تصريح '
                                                                   'العمل على صاحب الشغل.',
                                                           'url': 'https://www.doe.go.th/',
                                                           'where': 'DOE Smart Job Center / '
                                                                    'ไทยมีงานทำ — ابحث: food '
                                                                    'technologist'},
 ('thailand', 'thailand-fulbright-thailand-research'): {'fill': '١- ادخل Admissions/Scholarships '
                                                                'من القائمة ٢- اختر المنحة '
                                                                'المذكورة ٣- ارفع الشهادات '
                                                                'والتوصيات قبل الموعد',
                                                        'note': 'لم يُستخرج رابط منح عميق حي من '
                                                                'الصفحة الرئيسية (حظر آلي/JS) — '
                                                                'يبقى عاماً',
                                                        'url': 'https://www.fulbrightthai.org/',
                                                        'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-hotel-manager-phuket'): {'fill': '١- اكتب «hotel manager» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ '
                                                         'لا رابط بحث مفلتر موثق. اكتب الكلمة '
                                                         'الإنجليزية/التايلاندية في تطبيق Smart '
                                                         'Job Center أو قدم لدى صاحب الشغل مباشرة؛ '
                                                         'تصريح العمل على صاحب الشغل.',
                                                 'url': 'https://www.doe.go.th/',
                                                 'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                          'ابحث: hotel manager'},
 ('thailand', 'thailand-international-school-teacher-chiang-mai'): {'fill': '١- اكتب «teacher» في '
                                                                            'خانة بحث '
                                                                            'الوظائف/المهنة ٢- '
                                                                            'فلتر بالمدينة ٣- افتح '
                                                                            'الإعلان وقدم وارفع '
                                                                            'السيرة الذاتية '
                                                                            'والشهادات',
                                                                    'note': 'smartjob.doe.go.th لم '
                                                                            'يستجب للفحص الحي؛ لا '
                                                                            'رابط بحث مفلتر موثق. '
                                                                            'اكتب الكلمة '
                                                                            'الإنجليزية/التايلاندية '
                                                                            'في تطبيق Smart Job '
                                                                            'Center أو قدم لدى '
                                                                            'صاحب الشغل مباشرة؛ '
                                                                            'تصريح العمل على صاحب '
                                                                            'الشغل.',
                                                                    'url': 'https://www.doe.go.th/',
                                                                    'where': 'DOE Smart Job Center '
                                                                             '/ ไทยมีงานทำ — ابحث: '
                                                                             'teacher'},
 ('thailand', 'thailand-japan-asean-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                            'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                            'ارفع الشهادات والتوصيات قبل الموعد',
                                                    'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                            'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                    'url': 'https://www.jica.go.jp/english/',
                                                    'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-kasetsart-international-scholarship'): {'fill': '١- ادخل '
                                                                        'Admissions/Scholarships '
                                                                        'من القائمة ٢- اختر المنحة '
                                                                        'المذكورة ٣- ارفع الشهادات '
                                                                        'والتوصيات قبل الموعد',
                                                                'note': 'لم يُستخرج رابط منح عميق '
                                                                        'حي من الصفحة الرئيسية '
                                                                        '(حظر آلي/JS) — يبقى عاماً',
                                                                'url': 'https://www.ku.ac.th/',
                                                                'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-khon-kaen-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                          'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                          'ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                          'قبل الموعد',
                                                  'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                          'الرسمية للجامعة '
                                                          '(scholarships/admissions)',
                                                  'url': 'https://www.kku.ac.th/th/admissions/scholarships/',
                                                  'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('thailand', 'thailand-kmitl-international-scholarship'): {'fill': '١- ادخل '
                                                                    'Admissions/Scholarships من '
                                                                    'القائمة ٢- اختر المنحة '
                                                                    'المذكورة ٣- ارفع الشهادات '
                                                                    'والتوصيات قبل الموعد',
                                                            'note': 'لم يُستخرج رابط منح عميق حي '
                                                                    'من الصفحة الرئيسية (حظر '
                                                                    'آلي/JS) — يبقى عاماً',
                                                            'url': 'https://www.kmitl.ac.th/',
                                                            'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-kmutt-petchra-masters'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                          'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                          'ارفع الشهادات وكشوف الدرجات والتوصيات '
                                                          'قبل الموعد',
                                                  'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                          'الرسمية للجامعة '
                                                          '(scholarships/admissions)',
                                                  'url': 'https://www.kmutt.ac.th/sfa/list-scholarships/',
                                                  'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('thailand', 'thailand-kmutt-petchra-phd'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://www.kmutt.ac.th/sfa/list-scholarships/',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('thailand', 'thailand-logistics-manager-laem-chabang'): {'fill': '١- اكتب «logistics specialist» '
                                                                   'في خانة بحث الوظائف/المهنة ٢- '
                                                                   'فلتر بالمدينة ٣- افتح الإعلان '
                                                                   'وقدم وارفع السيرة الذاتية '
                                                                   'والشهادات',
                                                           'note': 'smartjob.doe.go.th لم يستجب '
                                                                   'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                   'موثق. اكتب الكلمة '
                                                                   'الإنجليزية/التايلاندية في '
                                                                   'تطبيق Smart Job Center أو قدم '
                                                                   'لدى صاحب الشغل مباشرة؛ تصريح '
                                                                   'العمل على صاحب الشغل.',
                                                           'url': 'https://www.doe.go.th/',
                                                           'where': 'DOE Smart Job Center / '
                                                                    'ไทยมีงานทำ — ابحث: logistics '
                                                                    'specialist'},
 ('thailand', 'thailand-mae-fah-luang-scholarship'): {'fill': '١- اختر المنحة/الدرجة المذكورة في '
                                                              'عنوان الصفحة ٢- قدم القبول أولاً إن '
                                                              'اشترط ٣- ارفع الشهادات وكشوف '
                                                              'الدرجات والتوصيات قبل الموعد',
                                                      'note': 'استُخرج الرابط من روابط الصفحة '
                                                              'الرئيسية الرسمية للجامعة '
                                                              '(scholarships/admissions)',
                                                      'url': 'https://admission.mfu.ac.th/bachelor-degree/bachelor-home.html',
                                                      'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('thailand', 'thailand-mahidol-postgraduate-scholarship'): {'fill': '١- ادخل '
                                                                     'Admissions/Scholarships من '
                                                                     'القائمة ٢- اختر المنحة '
                                                                     'المذكورة ٣- ارفع الشهادات '
                                                                     'والتوصيات قبل الموعد',
                                                             'note': 'لم يُستخرج رابط منح عميق حي '
                                                                     'من الصفحة الرئيسية (حظر '
                                                                     'آلي/JS) — يبقى عاماً',
                                                             'url': 'https://mahidol.ac.th/',
                                                             'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-mhesi-scholarship-international'): {'fill': '١- اختر المنحة/الدرجة '
                                                                    'المذكورة في عنوان الصفحة ٢- '
                                                                    'قدم القبول أولاً إن اشترط ٣- '
                                                                    'ارفع الشهادات وكشوف الدرجات '
                                                                    'والتوصيات قبل الموعد',
                                                            'note': 'استُخرج الرابط من روابط '
                                                                    'الصفحة الرئيسية الرسمية '
                                                                    'للجامعة '
                                                                    '(scholarships/admissions)',
                                                            'url': 'https://www.mhesi.go.th/index.php/news-and-announce-all/announcement/81-other-announcement/12304-อว-ผนึกสถาบันอุดมศึกษาทั่วประเทศ-เปิดรับสมัครทุน-“thailand-scholarships-2569”-กว่า-200-หลักสูตร-มอบกว่า-170-ทุน-ดึงนักศึกษานานาชาติเข้ามาเรียนในไทย-ยกระดับอุดมศึกษาไทยสู่เวทีโลก.html',
                                                            'where': 'صفحة المنح/القبول الرسمية '
                                                                     'للجامعة'},
 ('thailand', 'thailand-muay-thai-coach-bangkok'): {'fill': '١- اكتب «Muay Thai coach» في خانة بحث '
                                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                            'افتح الإعلان وقدم وارفع السيرة '
                                                            'الذاتية والشهادات',
                                                    'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                            'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                            'الكلمة الإنجليزية/التايلاندية في '
                                                            'تطبيق Smart Job Center أو قدم لدى '
                                                            'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                            'صاحب الشغل.',
                                                    'url': 'https://www.doe.go.th/',
                                                    'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                             'ابحث: Muay Thai coach'},
 ('thailand', 'thailand-nida-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                     '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                     'والتوصيات قبل الموعد',
                                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                     'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                             'url': 'https://nida.ac.th/',
                                             'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-nurse-private-hospital-phuket'): {'fill': '١- اكتب «nurse» في خانة بحث '
                                                                  'الوظائف/المهنة ٢- فلتر بالمدينة '
                                                                  '٣- افتح الإعلان وقدم وارفع '
                                                                  'السيرة الذاتية والشهادات',
                                                          'note': 'smartjob.doe.go.th لم يستجب '
                                                                  'للفحص الحي؛ لا رابط بحث مفلتر '
                                                                  'موثق. اكتب الكلمة '
                                                                  'الإنجليزية/التايلاندية في تطبيق '
                                                                  'Smart Job Center أو قدم لدى '
                                                                  'صاحب الشغل مباشرة؛ تصريح العمل '
                                                                  'على صاحب الشغل.',
                                                          'url': 'https://www.doe.go.th/',
                                                          'where': 'DOE Smart Job Center / '
                                                                   'ไทยมีงานทำ — ابحث: nurse'},
 ('thailand', 'thailand-prince-songkla-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                               'القائمة ٢- اختر المنحة المذكورة ٣- '
                                                               'ارفع الشهادات والتوصيات قبل الموعد',
                                                       'note': 'لم يُستخرج رابط منح عميق حي من '
                                                               'الصفحة الرئيسية (حظر آلي/JS) — '
                                                               'يبقى عاماً',
                                                       'url': 'https://www.psu.ac.th/',
                                                       'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-renewable-energy-engineer'): {'fill': '١- اكتب «energy engineer» في خانة '
                                                              'بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                                              '٣- افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                              'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                              'الكلمة الإنجليزية/التايلاندية في '
                                                              'تطبيق Smart Job Center أو قدم لدى '
                                                              'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                              'صاحب الشغل.',
                                                      'url': 'https://www.doe.go.th/',
                                                      'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                               '— ابحث: energy engineer'},
 ('thailand', 'thailand-researcher-mahidol'): {'fill': '١- اكتب «researcher» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ لا '
                                                       'رابط بحث مفلتر موثق. اكتب الكلمة '
                                                       'الإنجليزية/التايلاندية في تطبيق Smart Job '
                                                       'Center أو قدم لدى صاحب الشغل مباشرة؛ تصريح '
                                                       'العمل على صاحب الشغل.',
                                               'url': 'https://www.doe.go.th/',
                                               'where': 'DOE Smart Job Center / ไทยมีงานทำ — ابحث: '
                                                        'researcher'},
 ('thailand', 'thailand-siit-excellent-foreign-student'): {'fill': '١- اختر المنحة/الدرجة المذكورة '
                                                                   'في عنوان الصفحة ٢- قدم القبول '
                                                                   'أولاً إن اشترط ٣- ارفع '
                                                                   'الشهادات وكشوف الدرجات '
                                                                   'والتوصيات قبل الموعد',
                                                           'note': 'استُخرج الرابط من روابط الصفحة '
                                                                   'الرئيسية الرسمية للجامعة '
                                                                   '(scholarships/admissions)',
                                                           'url': 'https://admissions.siit.tu.ac.th/',
                                                           'where': 'صفحة المنح/القبول الرسمية '
                                                                    'للجامعة'},
 ('thailand', 'thailand-software-engineer-bangkok'): {'fill': '١- اكتب «software engineer» في خانة '
                                                              'بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                                              '٣- افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                              'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                              'الكلمة الإنجليزية/التايلاندية في '
                                                              'تطبيق Smart Job Center أو قدم لدى '
                                                              'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                              'صاحب الشغل.',
                                                      'url': 'https://www.doe.go.th/',
                                                      'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                               '— ابحث: software engineer'},
 ('thailand', 'thailand-spa-therapist-phuket'): {'fill': '١- اكتب «spa therapist» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'smartjob.doe.go.th لم يستجب للفحص الحي؛ '
                                                         'لا رابط بحث مفلتر موثق. اكتب الكلمة '
                                                         'الإنجليزية/التايلاندية في تطبيق Smart '
                                                         'Job Center أو قدم لدى صاحب الشغل مباشرة؛ '
                                                         'تصريح العمل على صاحب الشغل.',
                                                 'url': 'https://www.doe.go.th/',
                                                 'where': 'DOE Smart Job Center / ไทยมีงานทำ — '
                                                          'ابحث: spa therapist'},
 ('thailand', 'thailand-suranaree-graduate-scholarship'): {'fill': '١- ادخل '
                                                                   'Admissions/Scholarships من '
                                                                   'القائمة ٢- اختر المنحة '
                                                                   'المذكورة ٣- ارفع الشهادات '
                                                                   'والتوصيات قبل الموعد',
                                                           'note': 'لم يُستخرج رابط منح عميق حي من '
                                                                   'الصفحة الرئيسية (حظر آلي/JS) — '
                                                                   'يبقى عاماً',
                                                           'url': 'https://www.sut.ac.th/',
                                                           'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-thammasat-international-scholarship'): {'fill': '١- اختر المنحة/الدرجة '
                                                                        'المذكورة في عنوان الصفحة '
                                                                        '٢- قدم القبول أولاً إن '
                                                                        'اشترط ٣- ارفع الشهادات '
                                                                        'وكشوف الدرجات والتوصيات '
                                                                        'قبل الموعد',
                                                                'note': 'استُخرج الرابط من روابط '
                                                                        'الصفحة الرئيسية الرسمية '
                                                                        'للجامعة '
                                                                        '(scholarships/admissions)',
                                                                'url': 'https://www.tuadmissions.in.th/',
                                                                'where': 'صفحة المنح/القبول '
                                                                         'الرسمية للجامعة'},
 ('thailand', 'thailand-tipp-agriculture'): {'fill': '١- اختر المجال المذكور '
                                                     '(صحة/زراعة/بيئة/تنمية) والبرنامج ٢- قدم عبر '
                                                     'جهة الترشيح في بلدك ٣- ارفع الشهادات وخطاب '
                                                     'العمل',
                                             'note': 'منحة واحدة بمجالات؛ اختيار المجال/البرنامج '
                                                     'داخل الإعلان',
                                             'url': 'https://tica-thaigov.mfa.go.th/en/page/tica-scholarships?menu=6a72fba952bc38441442b163',
                                             'where': 'صفحة منح TICA/TIPP الرسمية'},
 ('thailand', 'thailand-tipp-development'): {'fill': '١- اختر المجال المذكور '
                                                     '(صحة/زراعة/بيئة/تنمية) والبرنامج ٢- قدم عبر '
                                                     'جهة الترشيح في بلدك ٣- ارفع الشهادات وخطاب '
                                                     'العمل',
                                             'note': 'منحة واحدة بمجالات؛ اختيار المجال/البرنامج '
                                                     'داخل الإعلان',
                                             'url': 'https://tica-thaigov.mfa.go.th/en/page/tica-scholarships?menu=6a72fba952bc38441442b163',
                                             'where': 'صفحة منح TICA/TIPP الرسمية'},
 ('thailand', 'thailand-tipp-environment-climate'): {'fill': '١- اختر المجال المذكور '
                                                             '(صحة/زراعة/بيئة/تنمية) والبرنامج ٢- '
                                                             'قدم عبر جهة الترشيح في بلدك ٣- ارفع '
                                                             'الشهادات وخطاب العمل',
                                                     'note': 'منحة واحدة بمجالات؛ اختيار '
                                                             'المجال/البرنامج داخل الإعلان',
                                                     'url': 'https://tica-thaigov.mfa.go.th/en/page/tica-scholarships?menu=6a72fba952bc38441442b163',
                                                     'where': 'صفحة منح TICA/TIPP الرسمية'},
 ('thailand', 'thailand-tipp-masters-full'): {'fill': '١- اختر المجال المذكور '
                                                      '(صحة/زراعة/بيئة/تنمية) والبرنامج ٢- قدم عبر '
                                                      'جهة الترشيح في بلدك ٣- ارفع الشهادات وخطاب '
                                                      'العمل',
                                              'note': 'منحة واحدة بمجالات؛ اختيار المجال/البرنامج '
                                                      'داخل الإعلان',
                                              'url': 'https://tica-thaigov.mfa.go.th/en/page/tica-scholarships?menu=6a72fba952bc38441442b163',
                                              'where': 'صفحة منح TICA/TIPP الرسمية'},
 ('thailand', 'thailand-tipp-public-health'): {'fill': '١- اختر المجال المذكور '
                                                       '(صحة/زراعة/بيئة/تنمية) والبرنامج ٢- قدم '
                                                       'عبر جهة الترشيح في بلدك ٣- ارفع الشهادات '
                                                       'وخطاب العمل',
                                               'note': 'منحة واحدة بمجالات؛ اختيار المجال/البرنامج '
                                                       'داخل الإعلان',
                                               'url': 'https://tica-thaigov.mfa.go.th/en/page/tica-scholarships?menu=6a72fba952bc38441442b163',
                                               'where': 'صفحة منح TICA/TIPP الرسمية'},
 ('thailand', 'thailand-tour-operations-chiang-mai'): {'fill': '١- اكتب «tour operations» في خانة '
                                                               'بحث الوظائف/المهنة ٢- فلتر '
                                                               'بالمدينة ٣- افتح الإعلان وقدم '
                                                               'وارفع السيرة الذاتية والشهادات',
                                                       'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                               'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                               'الكلمة الإنجليزية/التايلاندية في '
                                                               'تطبيق Smart Job Center أو قدم لدى '
                                                               'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                               'صاحب الشغل.',
                                                       'url': 'https://www.doe.go.th/',
                                                       'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                                '— ابحث: tour operations'},
 ('thailand', 'thailand-translator-arabic-bangkok'): {'fill': '١- اكتب «Arabic translator '
                                                              'interpreter» في خانة بحث '
                                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                              'افتح الإعلان وقدم وارفع السيرة '
                                                              'الذاتية والشهادات',
                                                      'note': 'smartjob.doe.go.th لم يستجب للفحص '
                                                              'الحي؛ لا رابط بحث مفلتر موثق. اكتب '
                                                              'الكلمة الإنجليزية/التايلاندية في '
                                                              'تطبيق Smart Job Center أو قدم لدى '
                                                              'صاحب الشغل مباشرة؛ تصريح العمل على '
                                                              'صاحب الشغل.',
                                                      'url': 'https://www.doe.go.th/',
                                                      'where': 'DOE Smart Job Center / ไทยมีงานทำ '
                                                               '— ابحث: Arabic translator '
                                                               'interpreter'},
 ('thailand', 'thailand-un-escap-bangkok'): {'fill': '١- اكتب «thailand un escap bangkok» في بحث '
                                                     'الوظائف ٢- افتح الإعلان واقرأ الشروط والموعد '
                                                     '٣- أنشئ حساباً وارفع السيرة الذاتية '
                                                     'والشهادات وقدم قبل الإغلاق',
                                             'note': 'رابط جهة محددة لا بوابة عامة؛ لا تدفع مقابل '
                                                     'عرض عمل',
                                             'url': 'https://careers.un.org/',
                                             'where': 'صفحة توظيف جهة العمل الرسمية — ابحث: '
                                                      'thailand un escap bangkok'},
 ('thailand', 'thailand-university-lecturer-chulalongkorn'): {'fill': '١- اكتب «lecturer» في خانة '
                                                                      'بحث الوظائف/المهنة ٢- فلتر '
                                                                      'بالمدينة ٣- افتح الإعلان '
                                                                      'وقدم وارفع السيرة الذاتية '
                                                                      'والشهادات',
                                                              'note': 'smartjob.doe.go.th لم يستجب '
                                                                      'للفحص الحي؛ لا رابط بحث '
                                                                      'مفلتر موثق. اكتب الكلمة '
                                                                      'الإنجليزية/التايلاندية في '
                                                                      'تطبيق Smart Job Center أو '
                                                                      'قدم لدى صاحب الشغل مباشرة؛ '
                                                                      'تصريح العمل على صاحب الشغل.',
                                                              'url': 'https://www.doe.go.th/',
                                                              'where': 'DOE Smart Job Center / '
                                                                       'ไทยมีงานทำ — ابحث: '
                                                                       'lecturer'},
 ('thailand', 'thailand-vistec-scholarship'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                       '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                       'والتوصيات قبل الموعد',
                                               'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                       'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                               'url': 'https://www.vistec.ac.th/',
                                               'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'thailand-walailak-graduate-scholarship'): {'fill': '١- ادخل Admissions/Scholarships '
                                                                  'من القائمة ٢- اختر المنحة '
                                                                  'المذكورة ٣- ارفع الشهادات '
                                                                  'والتوصيات قبل الموعد',
                                                          'note': 'لم يُستخرج رابط منح عميق حي من '
                                                                  'الصفحة الرئيسية (حظر آلي/JS) — '
                                                                  'يبقى عاماً',
                                                          'url': 'https://www.wu.ac.th/',
                                                          'where': 'موقع الجامعة الرسمي'},
 ('thailand', 'tourist-visa'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                        'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                        'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                'url': 'https://www.thaievisa.go.th/',
                                'where': 'Thai e-Visa الرسمية'},
 ('thailand', 'visa-dtv'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                    'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                    'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                            'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                            'url': 'https://www.thaievisa.go.th/visa/destination-thailand-visa',
                            'where': 'صفحة DTV الرسمية'},
 ('thailand', 'visa-family-non-o'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع '
                                             'الجواز والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- '
                                             'ادفع وتابع ثم تصريح العمل/الإقامة داخل تايلاند إن '
                                             'لزم',
                                     'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                     'url': 'https://www.thaievisa.go.th/',
                                     'where': 'Thai e-Visa: Non-O أسرة'},
 ('thailand', 'visa-ltr'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                    'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                    'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                            'note': '',
                            'url': 'https://ltr.boi.go.th/',
                            'where': 'LTR Visa BOI الرسمية'},
 ('thailand', 'visa-marriage'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                         'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع '
                                         'ثم تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                 'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                 'url': 'https://www.thaievisa.go.th/',
                                 'where': 'Thai e-Visa: Non-O زواج'},
 ('thailand', 'visa-medical'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                        'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                        'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                'url': 'https://www.thaievisa.go.th/',
                                'where': 'Thai e-Visa: علاج'},
 ('thailand', 'visa-non-b-work'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع '
                                           'الجواز والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- '
                                           'ادفع وتابع ثم تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                   'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                   'url': 'https://www.thaievisa.go.th/',
                                   'where': 'Thai e-Visa: Non-B'},
 ('thailand', 'visa-permanent-residence'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- '
                                                    'ارفع الجواز والصورة وإثبات الغرض '
                                                    '(قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم تصريح '
                                                    'العمل/الإقامة داخل تايلاند إن لزم',
                                            'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                            'url': 'https://www.thaievisa.go.th/',
                                            'where': 'Thai e-Visa (الإقامة الدائمة عبر الهجرة)'},
 ('thailand', 'visa-privilege-elite'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع '
                                                'الجواز والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) '
                                                '٣- ادفع وتابع ثم تصريح العمل/الإقامة داخل تايلاند '
                                                'إن لزم',
                                        'note': '',
                                        'url': 'https://www.thailandprivilege.co.th/home',
                                        'where': 'Thailand Privilege الرسمية'},
 ('thailand', 'visa-retirement-oa'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع '
                                              'الجواز والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- '
                                              'ادفع وتابع ثم تصريح العمل/الإقامة داخل تايلاند إن '
                                              'لزم',
                                      'note': '',
                                      'url': 'https://www.mfa.go.th/en/page/non-immigrant-visa-o-a-long-stay',
                                      'where': 'صفحة Non-O-A تقاعد MFA'},
 ('thailand', 'visa-smart'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                      'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                      'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                              'note': '',
                              'url': 'https://smart-visa.boi.go.th/',
                              'where': 'SMART Visa BOI الرسمية'},
 ('thailand', 'visa-student-ed'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع '
                                           'الجواز والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- '
                                           'ادفع وتابع ثم تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                   'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                   'url': 'https://www.thaievisa.go.th/',
                                   'where': 'Thai e-Visa: ED'},
 ('thailand', 'visa-tourist'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                        'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                        'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                                'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                                'url': 'https://www.thaievisa.go.th/',
                                'where': 'Thai e-Visa الرسمية'},
 ('thailand', 'work-visa'): {'fill': '١- أنشئ حساباً واختر نوع التأشيرة بالضبط ٢- ارفع الجواز '
                                     'والصورة وإثبات الغرض (قبول/عقد/دخل/زواج) ٣- ادفع وتابع ثم '
                                     'تصريح العمل/الإقامة داخل تايلاند إن لزم',
                             'note': 'النموذج الرسمي نفسه؛ اختيار النوع داخل الحساب',
                             'url': 'https://www.thaievisa.go.th/',
                             'where': 'Thai e-Visa: Non-B'},
 ('turkey', 'investment-visa'): {'fill': '١- تأكد من حد العقار/الاستثمار الحالي ٢- اشترِ وقيّد '
                                         'العقار ٣- قدم الجنسية عبر النفوس/الهجرة بالمستندات',
                                 'note': '',
                                 'url': 'https://f.invest.gov.tr/en/investmentguide/pages/acquiring-property-and-citizenship.aspx',
                                 'where': 'دليل الاستثمار الرسمي: العقار والجنسية'},
 ('turkey', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                            'note': 'alias',
                            'url': 'https://www.goc.gov.tr/',
                            'where': 'المصدر الرسمي'},
 ('turkey', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                              'note': 'alias',
                              'url': 'https://www.evisa.gov.tr/',
                              'where': 'المصدر الرسمي'},
 ('turkey', 'turkey'): {'fill': '١- صاحب الشغل يقدم تصريح العمل عبر e-İzin ٢- للبطاقة '
                                'الفيروزية/الشركة ارفع المؤهل والترخيص ٣- تابع الموافقة ثم تأشيرة '
                                'العمل من القنصلية',
                        'note': '',
                        'url': 'https://www.csgb.gov.tr/uigm',
                        'where': 'المديرية العامة للقوى العاملة الدولية ÇSGB'},
 ('turkey', 'turkey-agriculture-food'): {'fill': '١- اكتب «ziraat mühendisi» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                 'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                 'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                         'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                         'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: ziraat '
                                                  'mühendisi'},
 ('turkey', 'turkey-architect'): {'fill': '١- اكتب «mimar» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                          'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — '
                                          'اكتب الكلمة التركية في خانة Meslek (٣ حروف على الأقل) '
                                          'واختر المهنة ثم İl/İlçe.',
                                  'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                  'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: mimar'},
 ('turkey', 'turkey-automotive-engineer'): {'fill': '١- اكتب «otomotiv mühendisi» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                    'الرابط — اكتب الكلمة التركية في خانة Meslek '
                                                    '(٣ حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                            'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                            'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                     'otomotiv mühendisi'},
 ('turkey', 'turkey-aviation'): {'fill': '١- اكتب «havacılık mühendisi» في خانة بحث الوظائف/المهنة '
                                         '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                         'الذاتية والشهادات',
                                 'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — '
                                         'اكتب الكلمة التركية في خانة Meslek (٣ حروف على الأقل) '
                                         'واختر المهنة ثم İl/İlçe.',
                                 'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                 'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: havacılık '
                                          'mühendisi'},
 ('turkey', 'turkey-chef'): {'fill': '١- اكتب «aşçı» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                     '٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                             'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — اكتب '
                                     'الكلمة التركية في خانة Meslek (٣ حروف على الأقل) واختر '
                                     'المهنة ثم İl/İlçe.',
                             'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                             'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: aşçı'},
 ('turkey', 'turkey-civil-engineer'): {'fill': '١- اكتب «inşaat mühendisi» في خانة بحث '
                                               'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                               'وقدم وارفع السيرة الذاتية والشهادات',
                                       'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط '
                                               '— اكتب الكلمة التركية في خانة Meslek (٣ حروف على '
                                               'الأقل) واختر المهنة ثم İl/İlçe.',
                                       'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                       'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: inşaat '
                                                'mühendisi'},
 ('turkey', 'turkey-customer-support-arabic'): {'fill': '١- اكتب «Arapça müşteri desteği» في خانة '
                                                        'بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                                        'افتح الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة '
                                                        'في الرابط — اكتب الكلمة التركية في خانة '
                                                        'Meslek (٣ حروف على الأقل) واختر المهنة ثم '
                                                        'İl/İlçe.',
                                                'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                                'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                         'Arapça müşteri desteği'},
 ('turkey', 'turkey-data-scientist'): {'fill': '١- اكتب «veri bilimci» في خانة بحث الوظائف/المهنة '
                                               '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                               'الذاتية والشهادات',
                                       'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط '
                                               '— اكتب الكلمة التركية في خانة Meslek (٣ حروف على '
                                               'الأقل) واختر المهنة ثم İl/İlçe.',
                                       'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                       'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: veri '
                                                'bilimci'},
 ('turkey', 'turkey-defense-engineer'): {'fill': '١- اكتب «savunma mühendisi» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                 'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                 'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                         'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                         'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: savunma '
                                                  'mühendisi'},
 ('turkey', 'turkey-dentist-hair-transplant'): {'fill': '١- اكتب «diş hekimi» في خانة بحث '
                                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                        'الإعلان وقدم وارفع السيرة الذاتية '
                                                        'والشهادات',
                                                'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة '
                                                        'في الرابط — اكتب الكلمة التركية في خانة '
                                                        'Meslek (٣ حروف على الأقل) واختر المهنة ثم '
                                                        'İl/İlçe.',
                                                'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                                'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                         'diş hekimi'},
 ('turkey', 'turkey-doctor'): {'fill': '١- اكتب «doktor» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                       'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                       'والشهادات',
                               'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — اكتب '
                                       'الكلمة التركية في خانة Meslek (٣ حروف على الأقل) واختر '
                                       'المهنة ثم İl/İlçe.',
                               'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                               'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: doktor'},
 ('turkey', 'turkey-electrical-engineer'): {'fill': '١- اكتب «elektrik mühendisi» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                    'الرابط — اكتب الكلمة التركية في خانة Meslek '
                                                    '(٣ حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                            'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                            'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                     'elektrik mühendisi'},
 ('turkey', 'turkey-energy-engineer'): {'fill': '١- اكتب «enerji mühendisi» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                        'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                        'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: enerji '
                                                 'mühendisi'},
 ('turkey', 'turkey-export-sales'): {'fill': '١- اكتب «satış uzmanı» في خانة بحث الوظائف/المهنة ٢- '
                                             'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                             'الذاتية والشهادات',
                                     'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — '
                                             'اكتب الكلمة التركية في خانة Meslek (٣ حروف على '
                                             'الأقل) واختر المهنة ثم İl/İlçe.',
                                     'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                     'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: satış uzmanı'},
 ('turkey', 'turkey-finance-accounting'): {'fill': '١- اكتب «finans analisti» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                   'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                   'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                           'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                           'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: finans '
                                                    'analisti'},
 ('turkey', 'turkey-furniture-design'): {'fill': '١- اكتب «mobilya tasarımcısı» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                 'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                 'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                         'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                         'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: mobilya '
                                                  'tasarımcısı'},
 ('turkey', 'turkey-game-developer'): {'fill': '١- اكتب «oyun geliştirici» في خانة بحث '
                                               'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                               'وقدم وارفع السيرة الذاتية والشهادات',
                                       'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط '
                                               '— اكتب الكلمة التركية في خانة Meslek (٣ حروف على '
                                               'الأقل) واختر المهنة ثم İl/İlçe.',
                                       'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                       'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: oyun '
                                                'geliştirici'},
 ('turkey', 'turkey-islamic-finance'): {'fill': '١- اكتب «finans analisti» في خانة بحث '
                                                'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                'وقدم وارفع السيرة الذاتية والشهادات',
                                        'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                        'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                        'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: finans '
                                                 'analisti'},
 ('turkey', 'turkey-katip'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) ٢- أنشئ '
                                      'حساباً واملأ التعليم واللغة وخطاب النية ٣- ارفع الشهادات '
                                      'واختر الجامعات',
                              'note': '',
                              'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                              'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-lecturer'): {'fill': '١- اكتب «öğretim görevlisi» في خانة بحث الوظائف/المهنة '
                                         '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                         'الذاتية والشهادات',
                                 'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — '
                                         'اكتب الكلمة التركية في خانة Meslek (٣ حروف على الأقل) '
                                         'واختر المهنة ثم İl/İlçe.',
                                 'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                 'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: öğretim '
                                          'görevlisi'},
 ('turkey', 'turkey-logistics'): {'fill': '١- اكتب «lojistik uzmanı» في خانة بحث الوظائف/المهنة ٢- '
                                          'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — '
                                          'اكتب الكلمة التركية في خانة Meslek (٣ حروف على الأقل) '
                                          'واختر المهنة ثم İl/İlçe.',
                                  'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                  'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: lojistik uzmanı'},
 ('turkey', 'turkey-mechanical-engineer'): {'fill': '١- اكتب «makine mühendisi» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                    'الرابط — اكتب الكلمة التركية في خانة Meslek '
                                                    '(٣ حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                            'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                            'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: makine '
                                                     'mühendisi'},
 ('turkey', 'turkey-nurse'): {'fill': '١- اكتب «hemşire» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                      'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                      'والشهادات',
                              'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في الرابط — اكتب '
                                      'الكلمة التركية في خانة Meslek (٣ حروف على الأقل) واختر '
                                      'المهنة ثم İl/İlçe.',
                              'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                              'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: hemşire'},
 ('turkey', 'turkey-quality-engineer'): {'fill': '١- اكتب «kalite mühendisi» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                 'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                 'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                         'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                         'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: kalite '
                                                  'mühendisi'},
 ('turkey', 'turkey-real-estate-sales-arabic'): {'fill': '١- اكتب «emlak danışmanı» في خانة بحث '
                                                         'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                         'الإعلان وقدم وارفع السيرة الذاتية '
                                                         'والشهادات',
                                                 'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة '
                                                         'في الرابط — اكتب الكلمة التركية في خانة '
                                                         'Meslek (٣ حروف على الأقل) واختر المهنة '
                                                         'ثم İl/İlçe.',
                                                 'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                                 'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                          'emlak danışmanı'},
 ('turkey', 'turkey-research-scientist'): {'fill': '١- اكتب «araştırmacı» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                   'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                   'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                           'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                           'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                    'araştırmacı'},
 ('turkey', 'turkey-software-developer'): {'fill': '١- اكتب «yazılım mühendisi» في خانة بحث '
                                                   'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                   'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                           'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                   'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                   'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                           'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                           'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: yazılım '
                                                    'mühendisi'},
 ('turkey', 'turkey-teacher-arabic-english'): {'fill': '١- اكتب «öğretmen» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة '
                                                       'في الرابط — اكتب الكلمة التركية في خانة '
                                                       'Meslek (٣ حروف على الأقل) واختر المهنة ثم '
                                                       'İl/İlçe.',
                                               'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                               'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                        'öğretmen'},
 ('turkey', 'turkey-textile-engineer'): {'fill': '١- اكتب «tekstil mühendisi» في خانة بحث '
                                                 'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                 'وقدم وارفع السيرة الذاتية والشهادات',
                                         'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                 'الرابط — اكتب الكلمة التركية في خانة Meslek (٣ '
                                                 'حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                         'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                         'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: tekstil '
                                                  'mühendisi'},
 ('turkey', 'turkey-tourism-hospitality'): {'fill': '١- اكتب «otel yöneticisi» في خانة بحث '
                                                    'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                    'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                            'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة في '
                                                    'الرابط — اكتب الكلمة التركية في خانة Meslek '
                                                    '(٣ حروف على الأقل) واختر المهنة ثم İl/İlçe.',
                                            'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                            'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: otel '
                                                     'yöneticisi'},
 ('turkey', 'turkey-translator-interpreter'): {'fill': '١- اكتب «Arapça tercüman» في خانة بحث '
                                                       'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                       'الإعلان وقدم وارفع السيرة الذاتية '
                                                       'والشهادات',
                                               'note': 'صفحة إعلانات مفتوحة رسمية؛ لا معامل كلمة '
                                                       'في الرابط — اكتب الكلمة التركية في خانة '
                                                       'Meslek (٣ حروف على الأقل) واختر المهنة ثم '
                                                       'İl/İlçe.',
                                               'url': 'https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx',
                                               'where': 'İŞKUR e-Şube Açık İş İlanları — ابحث: '
                                                        'Arapça tercüman'},
 ('turkey', 'turkey-tubitak-2215'): {'fill': '١- ابحث برقم البرنامج 2215 أو 2235 في BİDEB ٢- اقرأ '
                                             'الإعلان الحالي ٣- قدم عبر نظام TÜBİTAK بالمستندات',
                                     'note': 'رابط الجهة؛ الإعلان برقم البرنامج داخل الموقع',
                                     'url': 'https://www.tubitak.gov.tr/',
                                     'where': 'TÜBİTAK الرسمي (برامج 2215/2235)'},
 ('turkey', 'turkey-tubitak-2235'): {'fill': '١- ابحث برقم البرنامج 2215 أو 2235 في BİDEB ٢- اقرأ '
                                             'الإعلان الحالي ٣- قدم عبر نظام TÜBİTAK بالمستندات',
                                     'note': 'رابط الجهة؛ الإعلان برقم البرنامج داخل الموقع',
                                     'url': 'https://www.tubitak.gov.tr/',
                                     'where': 'TÜBİTAK الرسمي (برامج 2215/2235)'},
 ('turkey', 'turkey-turkiye-bachelor'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) '
                                                 '٢- أنشئ حساباً واملأ التعليم واللغة وخطاب النية '
                                                 '٣- ارفع الشهادات واختر الجامعات',
                                         'note': '',
                                         'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                                         'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-turkiye-master'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) '
                                               '٢- أنشئ حساباً واملأ التعليم واللغة وخطاب النية ٣- '
                                               'ارفع الشهادات واختر الجامعات',
                                       'note': '',
                                       'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                                       'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-turkiye-phd'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) ٢- '
                                            'أنشئ حساباً واملأ التعليم واللغة وخطاب النية ٣- ارفع '
                                            'الشهادات واختر الجامعات',
                                    'note': '',
                                    'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                                    'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-turkiye-research'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) '
                                                 '٢- أنشئ حساباً واملأ التعليم واللغة وخطاب النية '
                                                 '٣- ارفع الشهادات واختر الجامعات',
                                         'note': '',
                                         'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                                         'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-turkiye-success'): {'fill': '١- اختر البرنامج (بكالوريوس/ماجستير/دكتوراه/بحث) '
                                                '٢- أنشئ حساباً واملأ التعليم واللغة وخطاب النية '
                                                '٣- ارفع الشهادات واختر الجامعات',
                                        'note': '',
                                        'url': 'https://www.turkiyeburslari.gov.tr/scholarshipsprograms',
                                        'where': 'برامج Türkiye Bursları الرسمية'},
 ('turkey', 'turkey-university-akdeniz'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://www.akdeniz.edu.tr/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-ankara'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                  'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                  'قبل الموعد',
                                          'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                  '(حظر آلي/JS) — يبقى عاماً',
                                          'url': 'https://www.ankara.edu.tr/',
                                          'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-bahcesehir'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://applybau.com',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('turkey', 'turkey-university-bilkent'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://w3.bilkent.edu.tr/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-bogazici'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                    'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                    'والتوصيات قبل الموعد',
                                            'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                    'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                            'url': 'https://www.boun.edu.tr/',
                                            'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-dokuz-eylul'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                       '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                       'والتوصيات قبل الموعد',
                                               'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                       'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                               'url': 'https://www.deu.edu.tr/',
                                               'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-ege'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                               'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                               'الموعد',
                                       'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                               'المنحة/البرنامج المذكور داخل الصفحة',
                                       'url': 'https://international.ege.edu.tr/',
                                       'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('turkey', 'turkey-university-gazi'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                '(حظر آلي/JS) — يبقى عاماً',
                                        'url': 'https://gazi.edu.tr/',
                                        'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-hacettepe'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                     '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                     'والتوصيات قبل الموعد',
                                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                     'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                             'url': 'https://www.hacettepe.edu.tr/',
                                             'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-ibn-haldun'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://apply.ihu.edu.tr/tr/tezli-yuksek-lisans-programlari',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('turkey', 'turkey-university-istanbul'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                    'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                    'والتوصيات قبل الموعد',
                                            'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                    'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                            'url': 'https://www.istanbul.edu.tr/',
                                            'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-itU'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                               'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                               'الموعد',
                                       'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                               '(حظر آلي/JS) — يبقى عاماً',
                                       'url': 'https://www.itu.edu.tr/',
                                       'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-kadir-has'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                     '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                     'والتوصيات قبل الموعد',
                                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                     'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                             'url': 'https://www.khas.edu.tr/',
                                             'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-koc'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                               'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                               'الموعد',
                                       'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                               'المنحة/البرنامج المذكور داخل الصفحة',
                                       'url': 'https://international.ku.edu.tr/',
                                       'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('turkey', 'turkey-university-marmara'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://www.marmara.edu.tr/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-medipol'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://www.medipol.edu.tr/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-metu'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                                'المنحة/البرنامج المذكور داخل الصفحة',
                                        'url': 'https://ico.metu.edu.tr/',
                                        'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('turkey', 'turkey-university-ozyegin'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                   '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                   'وكشوف الدرجات والتوصيات قبل الموعد',
                                           'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                   'الرسمية للجامعة (scholarships/admissions)',
                                           'url': 'https://admissions.ozyegin.edu.tr/tr',
                                           'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('turkey', 'turkey-university-sabanci'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://www.sabanciuniv.edu/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-sehir-29mayis'): {'fill': '١- ادخل Admissions/Scholarships من '
                                                         'القائمة ٢- اختر المنحة المذكورة ٣- ارفع '
                                                         'الشهادات والتوصيات قبل الموعد',
                                                 'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                         'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                                 'url': 'https://www.29mayis.edu.tr/',
                                                 'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-uskudar'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                   'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                   'والتوصيات قبل الموعد',
                                           'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                   '(حظر آلي/JS) — يبقى عاماً',
                                           'url': 'https://uskudar.edu.tr/',
                                           'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'turkey-university-yeditepe'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                    'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                    'والتوصيات قبل الموعد',
                                            'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                    'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                            'url': 'https://yeditepe.edu.tr/',
                                            'where': 'موقع الجامعة الرسمي'},
 ('turkey', 'visa-citizenship-investment'): {'fill': '١- تأكد من حد العقار/الاستثمار الحالي ٢- '
                                                     'اشترِ وقيّد العقار ٣- قدم الجنسية عبر '
                                                     'النفوس/الهجرة بالمستندات',
                                             'note': '',
                                             'url': 'https://f.invest.gov.tr/en/investmentguide/pages/acquiring-property-and-citizenship.aspx',
                                             'where': 'دليل الاستثمار الرسمي: العقار والجنسية'},
 ('turkey', 'visa-citizenship-naturalization'): {'fill': '١- تأكد من حد العقار/الاستثمار الحالي ٢- '
                                                         'اشترِ وقيّد العقار ٣- قدم الجنسية عبر '
                                                         'النفوس/الهجرة بالمستندات',
                                                 'note': '',
                                                 'url': 'https://f.invest.gov.tr/en/investmentguide/pages/acquiring-property-and-citizenship.aspx',
                                                 'where': 'دليل الاستثمار الرسمي: العقار والجنسية'},
 ('turkey', 'visa-company-entrepreneur'): {'fill': '١- صاحب الشغل يقدم تصريح العمل عبر e-İzin ٢- '
                                                   'للبطاقة الفيروزية/الشركة ارفع المؤهل والترخيص '
                                                   '٣- تابع الموافقة ثم تأشيرة العمل من القنصلية',
                                           'note': '',
                                           'url': 'https://www.csgb.gov.tr/uigm',
                                           'where': 'المديرية العامة للقوى العاملة الدولية ÇSGB'},
 ('turkey', 'visa-family-residence'): {'fill': '١- اختر نوع الإقامة (طالب/قصيرة/عائلية/طويلة) ٢- '
                                               'قدم عبر e-İkamet واحجز موعداً ٣- ارفع '
                                               'القبول/الإيجار والتأمين وادفع الرسوم',
                                       'note': '',
                                       'url': 'https://www.goc.gov.tr/ikamet-izinleri',
                                       'where': 'صفحة تصاريح الإقامة Göç İdaresi'},
 ('turkey', 'visa-international-protection'): {'fill': 'اقرأ الإجراء ثم سجل لدى مديرية الهجرة في '
                                                       'محافظتك شخصياً؛ لا نموذج إلكتروني مفتوح',
                                               'note': '',
                                               'url': 'https://www.goc.gov.tr/uluslararasi-koruma',
                                               'where': 'صفحة الحماية الدولية Göç İdaresi'},
 ('turkey', 'visa-long-term-residence'): {'fill': '١- اختر نوع الإقامة (طالب/قصيرة/عائلية/طويلة) '
                                                  '٢- قدم عبر e-İkamet واحجز موعداً ٣- ارفع '
                                                  'القبول/الإيجار والتأمين وادفع الرسوم',
                                          'note': '',
                                          'url': 'https://www.goc.gov.tr/ikamet-izinleri',
                                          'where': 'صفحة تصاريح الإقامة Göç İdaresi'},
 ('turkey', 'visa-short-term-residence'): {'fill': '١- اختر نوع الإقامة (طالب/قصيرة/عائلية/طويلة) '
                                                   '٢- قدم عبر e-İkamet واحجز موعداً ٣- ارفع '
                                                   'القبول/الإيجار والتأمين وادفع الرسوم',
                                           'note': '',
                                           'url': 'https://www.goc.gov.tr/ikamet-izinleri',
                                           'where': 'صفحة تصاريح الإقامة Göç İdaresi'},
 ('turkey', 'visa-student-residence'): {'fill': '١- اختر نوع الإقامة (طالب/قصيرة/عائلية/طويلة) ٢- '
                                                'قدم عبر e-İkamet واحجز موعداً ٣- ارفع '
                                                'القبول/الإيجار والتأمين وادفع الرسوم',
                                        'note': '',
                                        'url': 'https://www.goc.gov.tr/ikamet-izinleri',
                                        'where': 'صفحة تصاريح الإقامة Göç İdaresi'},
 ('turkey', 'visa-turquoise-card'): {'fill': '١- صاحب الشغل يقدم تصريح العمل عبر e-İzin ٢- للبطاقة '
                                             'الفيروزية/الشركة ارفع المؤهل والترخيص ٣- تابع '
                                             'الموافقة ثم تأشيرة العمل من القنصلية',
                                     'note': '',
                                     'url': 'https://www.csgb.gov.tr/uigm',
                                     'where': 'المديرية العامة للقوى العاملة الدولية ÇSGB'},
 ('turkey', 'visa-visitor'): {'fill': '١- اختر جنسيتك وتاريخ السفر ٢- املأ بيانات الجواز ٣- ادفع '
                                      'وحمل eVisa',
                              'note': '',
                              'url': 'https://www.evisa.gov.tr/en/',
                              'where': 'e-Visa تركيا الرسمية'},
 ('turkey', 'visa-work-permit'): {'fill': '١- صاحب الشغل يقدم تصريح العمل عبر e-İzin ٢- للبطاقة '
                                          'الفيروزية/الشركة ارفع المؤهل والترخيص ٣- تابع الموافقة '
                                          'ثم تأشيرة العمل من القنصلية',
                                  'note': '',
                                  'url': 'https://www.csgb.gov.tr/uigm',
                                  'where': 'المديرية العامة للقوى العاملة الدولية ÇSGB'},
 ('turkey', 'work-visa'): {'fill': '١- صاحب الشغل يقدم تصريح العمل عبر e-İzin ٢- للبطاقة '
                                   'الفيروزية/الشركة ارفع المؤهل والترخيص ٣- تابع الموافقة ثم '
                                   'تأشيرة العمل من القنصلية',
                           'note': '',
                           'url': 'https://www.csgb.gov.tr/uigm',
                           'where': 'المديرية العامة للقوى العاملة الدولية ÇSGB'},
 ('uae', 'investment-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                              'note': 'alias',
                              'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/Investor-visa',
                              'where': 'المصدر الرسمي'},
 ('uae', 'study-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                         'note': 'alias',
                         'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-working-in-the-uae',
                         'where': 'المصدر الرسمي'},
 ('uae', 'tourist-visa'): {'fill': 'اختر نوع التأشيرة من الصفحة واتبع خطوات التقديم',
                           'note': 'alias',
                           'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-working-in-the-uae',
                           'where': 'المصدر الرسمي'},
 ('uae', 'uae'): {'fill': '١- صاحب الشغل يطلع تصريح عمل MOHRE ٢- ثم إقامة عبر ICP/GDRFA ٣- فحص طبي '
                          'وبصمات وهوية إماراتية؛ لا تدفع ثمن الفيزا',
                  'note': '',
                  'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-working-in-the-uae',
                  'where': 'صفحة إقامة الشغل u.ae'},
 ('uae', 'uae-accounting-audit'): {'fill': '١- اكتب «accountant» في خانة بحث الوظائف/المهنة ٢- '
                                           'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                           'الذاتية والشهادات',
                                   'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                           'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                           'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                           'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                   'url': 'https://mohre.gov.ae/en/careers',
                                   'where': 'MOHRE / Dubai Careers — ابحث: accountant'},
 ('uae', 'uae-alqasimia'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم القبول '
                                    'أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات والتوصيات قبل '
                                    'الموعد',
                            'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                    '(scholarships/admissions)',
                            'url': 'https://www.alqasimia.ac.ae/ar/AdmissionRegistration/Bachelor/Pages/TuitionScholarships.aspx',
                            'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-architect'): {'fill': '١- اكتب «architect» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                    'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                            'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                    'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر '
                                    'صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة '
                                    'العمل/Dubai Careers.',
                            'url': 'https://mohre.gov.ae/en/careers',
                            'where': 'MOHRE / Dubai Careers — ابحث: architect'},
 ('uae', 'uae-aus-chancellor'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                         'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                         'والتوصيات قبل الموعد',
                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                         '(scholarships/admissions)',
                                 'url': 'https://www.aus.edu/admissions/financial-grants-and-scholarships',
                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-aviation-pilot-maintenance'): {'fill': '١- اكتب «aviation engineer» في خانة بحث '
                                                     'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                                                     'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                                             'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب '
                                                     'ببحث قابل للربط؛ MOHRE للتصاريح ووظائف '
                                                     'الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                                                     'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث '
                                                     'جهة العمل/Dubai Careers.',
                                             'url': 'https://mohre.gov.ae/en/careers',
                                             'where': 'MOHRE / Dubai Careers — ابحث: aviation '
                                                      'engineer'},
 ('uae', 'uae-chef'): {'fill': '١- اكتب «chef» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح '
                               'الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                       'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                               'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                               'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة العمل/Dubai '
                               'Careers.',
                       'url': 'https://mohre.gov.ae/en/careers',
                       'where': 'MOHRE / Dubai Careers — ابحث: chef'},
 ('uae', 'uae-civil-engineer'): {'fill': '١- اكتب «civil engineer» في خانة بحث الوظائف/المهنة ٢- '
                                         'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                         'والشهادات',
                                 'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                         'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                         'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                         'بحث جهة العمل/Dubai Careers.',
                                 'url': 'https://mohre.gov.ae/en/careers',
                                 'where': 'MOHRE / Dubai Careers — ابحث: civil engineer'},
 ('uae', 'uae-customer-support-arabic'): {'fill': '١- اكتب «customer support Arabic» في خانة بحث '
                                                  'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                                  'وقدم وارفع السيرة الذاتية والشهادات',
                                          'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب '
                                                  'ببحث قابل للربط؛ MOHRE للتصاريح ووظائف '
                                                  'الوزارة/الاتحادية، والقطاع الخاص عبر صاحب الشغل '
                                                  'مباشرة. اكتب الكلمة الإنجليزية في بحث جهة '
                                                  'العمل/Dubai Careers.',
                                          'url': 'https://mohre.gov.ae/en/careers',
                                          'where': 'MOHRE / Dubai Careers — ابحث: customer support '
                                                   'Arabic'},
 ('uae', 'uae-cybersecurity'): {'fill': '١- اكتب «cybersecurity engineer» في خانة بحث '
                                        'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                        'وارفع السيرة الذاتية والشهادات',
                                'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                        'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                        'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                        'بحث جهة العمل/Dubai Careers.',
                                'url': 'https://mohre.gov.ae/en/careers',
                                'where': 'MOHRE / Dubai Careers — ابحث: cybersecurity engineer'},
 ('uae', 'uae-data-ai'): {'fill': '١- اكتب «data engineer» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                  'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                          'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                  'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                                  'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة العمل/Dubai '
                                  'Careers.',
                          'url': 'https://mohre.gov.ae/en/careers',
                          'where': 'MOHRE / Dubai Careers — ابحث: data engineer'},
 ('uae', 'uae-doctor'): {'fill': '١- اكتب «doctor» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                 'افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                         'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                 'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                                 'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة العمل/Dubai '
                                 'Careers.',
                         'url': 'https://mohre.gov.ae/en/careers',
                         'where': 'MOHRE / Dubai Careers — ابحث: doctor'},
 ('uae', 'uae-dubai-business-associates'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                    'اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                    'والتوصيات قبل الموعد',
                                            'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                    'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                            'url': 'https://www.dubaibusinessassociates.ae/',
                                            'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-electrical-engineer'): {'fill': '١- اكتب «electrical engineer» في خانة بحث '
                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                              'وقدم وارفع السيرة الذاتية والشهادات',
                                      'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                              'قابل للربط؛ MOHRE للتصاريح ووظائف '
                                              'الوزارة/الاتحادية، والقطاع الخاص عبر صاحب الشغل '
                                              'مباشرة. اكتب الكلمة الإنجليزية في بحث جهة '
                                              'العمل/Dubai Careers.',
                                      'url': 'https://mohre.gov.ae/en/careers',
                                      'where': 'MOHRE / Dubai Careers — ابحث: electrical engineer'},
 ('uae', 'uae-finance-banking'): {'fill': '١- اكتب «finance analyst» في خانة بحث الوظائف/المهنة ٢- '
                                          'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                          'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                          'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                          'بحث جهة العمل/Dubai Careers.',
                                  'url': 'https://mohre.gov.ae/en/careers',
                                  'where': 'MOHRE / Dubai Careers — ابحث: finance analyst'},
 ('uae', 'uae-hospitality'): {'fill': '١- اكتب «hospitality manager» في خانة بحث الوظائف/المهنة ٢- '
                                      'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                      'والشهادات',
                              'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                      'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                      'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث '
                                      'جهة العمل/Dubai Careers.',
                              'url': 'https://mohre.gov.ae/en/careers',
                              'where': 'MOHRE / Dubai Careers — ابحث: hospitality manager'},
 ('uae', 'uae-hr-recruiter'): {'fill': '١- اكتب «HR recruiter» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                       'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                       'والشهادات',
                               'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                       'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                       'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث '
                                       'جهة العمل/Dubai Careers.',
                               'url': 'https://mohre.gov.ae/en/careers',
                               'where': 'MOHRE / Dubai Careers — ابحث: HR recruiter'},
 ('uae', 'uae-khalifa-bachelor'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                           'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                           'والتوصيات قبل الموعد',
                                   'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                           'للجامعة (scholarships/admissions)',
                                   'url': 'https://www.ku.ac.ae/scholarships',
                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-khalifa-msc'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                      'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                      'والتوصيات قبل الموعد',
                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                      '(scholarships/admissions)',
                              'url': 'https://www.ku.ac.ae/scholarships',
                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-khalifa-phd'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                      'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                      'والتوصيات قبل الموعد',
                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                      '(scholarships/admissions)',
                              'url': 'https://www.ku.ac.ae/scholarships',
                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-lecturer'): {'fill': '١- اكتب «lecturer» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                   '٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                           'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                   'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر '
                                   'صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة '
                                   'العمل/Dubai Careers.',
                           'url': 'https://mohre.gov.ae/en/careers',
                           'where': 'MOHRE / Dubai Careers — ابحث: lecturer'},
 ('uae', 'uae-legal-compliance'): {'fill': '١- اكتب «legal compliance» في خانة بحث الوظائف/المهنة '
                                           '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                           'الذاتية والشهادات',
                                   'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                           'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                           'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                           'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                   'url': 'https://mohre.gov.ae/en/careers',
                                   'where': 'MOHRE / Dubai Careers — ابحث: legal compliance'},
 ('uae', 'uae-logistics-supply'): {'fill': '١- اكتب «logistics specialist» في خانة بحث '
                                           'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                           'وارفع السيرة الذاتية والشهادات',
                                   'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                           'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                           'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                           'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                   'url': 'https://mohre.gov.ae/en/careers',
                                   'where': 'MOHRE / Dubai Careers — ابحث: logistics specialist'},
 ('uae', 'uae-marine-port'): {'fill': '١- اكتب «marine engineer» في خانة بحث الوظائف/المهنة ٢- '
                                      'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                      'والشهادات',
                              'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                      'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                      'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث '
                                      'جهة العمل/Dubai Careers.',
                              'url': 'https://mohre.gov.ae/en/careers',
                              'where': 'MOHRE / Dubai Careers — ابحث: marine engineer'},
 ('uae', 'uae-mbzuai-msc'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر المنحة '
                                     'المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر آلي/JS) '
                                     '— يبقى عاماً',
                             'url': 'https://mbzuai.ac.ae/',
                             'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-mbzuai-phd'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر المنحة '
                                     'المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر آلي/JS) '
                                     '— يبقى عاماً',
                             'url': 'https://mbzuai.ac.ae/',
                             'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-mechanical-engineer'): {'fill': '١- اكتب «mechanical engineer» في خانة بحث '
                                              'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان '
                                              'وقدم وارفع السيرة الذاتية والشهادات',
                                      'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                              'قابل للربط؛ MOHRE للتصاريح ووظائف '
                                              'الوزارة/الاتحادية، والقطاع الخاص عبر صاحب الشغل '
                                              'مباشرة. اكتب الكلمة الإنجليزية في بحث جهة '
                                              'العمل/Dubai Careers.',
                                      'url': 'https://mohre.gov.ae/en/careers',
                                      'where': 'MOHRE / Dubai Careers — ابحث: mechanical engineer'},
 ('uae', 'uae-media-content'): {'fill': '١- اكتب «media content» في خانة بحث الوظائف/المهنة ٢- '
                                        'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                        'والشهادات',
                                'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                        'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                        'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                        'بحث جهة العمل/Dubai Careers.',
                                'url': 'https://mohre.gov.ae/en/careers',
                                'where': 'MOHRE / Dubai Careers — ابحث: media content'},
 ('uae', 'uae-nurse'): {'fill': '١- اكتب «nurse» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة ٣- '
                                'افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                        'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                                'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة العمل/Dubai '
                                'Careers.',
                        'url': 'https://mohre.gov.ae/en/careers',
                        'where': 'MOHRE / Dubai Careers — ابحث: nurse'},
 ('uae', 'uae-nyuad-aid'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم القبول '
                                    'أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات والتوصيات قبل '
                                    'الموعد',
                            'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                    '(scholarships/admissions)',
                            'url': 'https://nyuad.nyu.edu/en/apply.html',
                            'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-oil-gas-engineer'): {'fill': '١- اكتب «oil gas engineer» في خانة بحث الوظائف/المهنة '
                                           '٢- فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                           'الذاتية والشهادات',
                                   'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                           'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                           'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                           'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                   'url': 'https://mohre.gov.ae/en/careers',
                                   'where': 'MOHRE / Dubai Careers — ابحث: oil gas engineer'},
 ('uae', 'uae-pharmacist'): {'fill': '١- اكتب «pharmacist» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                     'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                             'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                     'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                     'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث '
                                     'جهة العمل/Dubai Careers.',
                             'url': 'https://mohre.gov.ae/en/careers',
                             'where': 'MOHRE / Dubai Careers — ابحث: pharmacist'},
 ('uae', 'uae-quantity-surveyor'): {'fill': '١- اكتب «quantity surveyor» في خانة بحث '
                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                            'وارفع السيرة الذاتية والشهادات',
                                    'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                            'قابل للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                            'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                            'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                    'url': 'https://mohre.gov.ae/en/careers',
                                    'where': 'MOHRE / Dubai Careers — ابحث: quantity surveyor'},
 ('uae', 'uae-real-estate-agent'): {'fill': '١- اكتب «real estate agent» في خانة بحث '
                                            'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                            'وارفع السيرة الذاتية والشهادات',
                                    'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                            'قابل للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                            'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                            'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                    'url': 'https://mohre.gov.ae/en/careers',
                                    'where': 'MOHRE / Dubai Careers — ابحث: real estate agent'},
 ('uae', 'uae-research-scientist'): {'fill': '١- اكتب «researcher» في خانة بحث الوظائف/المهنة ٢- '
                                             'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة '
                                             'الذاتية والشهادات',
                                     'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                             'قابل للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                             'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                             'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                     'url': 'https://mohre.gov.ae/en/careers',
                                     'where': 'MOHRE / Dubai Careers — ابحث: researcher'},
 ('uae', 'uae-retail-luxury'): {'fill': '١- اكتب «retail sales» في خانة بحث الوظائف/المهنة ٢- فلتر '
                                        'بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                        'والشهادات',
                                'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                        'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                        'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                        'بحث جهة العمل/Dubai Careers.',
                                'url': 'https://mohre.gov.ae/en/careers',
                                'where': 'MOHRE / Dubai Careers — ابحث: retail sales'},
 ('uae', 'uae-sales-marketing'): {'fill': '١- اكتب «sales marketing» في خانة بحث الوظائف/المهنة ٢- '
                                          'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                          'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                          'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                          'بحث جهة العمل/Dubai Careers.',
                                  'url': 'https://mohre.gov.ae/en/careers',
                                  'where': 'MOHRE / Dubai Careers — ابحث: sales marketing'},
 ('uae', 'uae-security-safety'): {'fill': '١- اكتب «security guard» في خانة بحث الوظائف/المهنة ٢- '
                                          'فلتر بالمدينة ٣- افتح الإعلان وقدم وارفع السيرة الذاتية '
                                          'والشهادات',
                                  'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل '
                                          'للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع '
                                          'الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة الإنجليزية في '
                                          'بحث جهة العمل/Dubai Careers.',
                                  'url': 'https://mohre.gov.ae/en/careers',
                                  'where': 'MOHRE / Dubai Careers — ابحث: security guard'},
 ('uae', 'uae-software-developer'): {'fill': '١- اكتب «software engineer» في خانة بحث '
                                             'الوظائف/المهنة ٢- فلتر بالمدينة ٣- افتح الإعلان وقدم '
                                             'وارفع السيرة الذاتية والشهادات',
                                     'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث '
                                             'قابل للربط؛ MOHRE للتصاريح ووظائف الوزارة/الاتحادية، '
                                             'والقطاع الخاص عبر صاحب الشغل مباشرة. اكتب الكلمة '
                                             'الإنجليزية في بحث جهة العمل/Dubai Careers.',
                                     'url': 'https://mohre.gov.ae/en/careers',
                                     'where': 'MOHRE / Dubai Careers — ابحث: software engineer'},
 ('uae', 'uae-teacher'): {'fill': '١- اكتب «teacher» في خانة بحث الوظائف/المهنة ٢- فلتر بالمدينة '
                                  '٣- افتح الإعلان وقدم وارفع السيرة الذاتية والشهادات',
                          'note': 'لا توجد لوحة وظائف خاصة رسمية مفتوحة للأجانب ببحث قابل للربط؛ '
                                  'MOHRE للتصاريح ووظائف الوزارة/الاتحادية، والقطاع الخاص عبر صاحب '
                                  'الشغل مباشرة. اكتب الكلمة الإنجليزية في بحث جهة العمل/Dubai '
                                  'Careers.',
                          'url': 'https://mohre.gov.ae/en/careers',
                          'where': 'MOHRE / Dubai Careers — ابحث: teacher'},
 ('uae', 'uae-uaeu-master'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر المنحة '
                                      'المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                              'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                      'المنحة/البرنامج المذكور داخل الصفحة',
                              'url': 'https://www.uaeu.ac.ae/en/admission/',
                              'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('uae', 'uae-uaeu-phd'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر المنحة '
                                   'المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                           'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر المنحة/البرنامج '
                                   'المذكور داخل الصفحة',
                           'url': 'https://www.uaeu.ac.ae/en/admission/',
                           'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('uae', 'uae-university-aau'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                         'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                         'والتوصيات قبل الموعد',
                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                         '(scholarships/admissions)',
                                 'url': 'https://aau.ac.ae/en/admission/undergraduate/financial-aid-and-scholarship',
                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-adu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                         'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                         'والتوصيات قبل الموعد',
                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                         '(scholarships/admissions)',
                                 'url': 'https://www.adu.ac.ae/admissions/scholarships-and-financial-aid',
                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-ajman'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                           'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                           'والتوصيات قبل الموعد',
                                   'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                           'للجامعة (scholarships/admissions)',
                                   'url': 'https://www.ajman.ac.ae/en/admissions',
                                   'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-birmingham-dubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                      'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                      'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                              'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                      'الرسمية للجامعة (scholarships/admissions)',
                                              'url': 'https://www.birmingham.ac.uk/dubai/study/fees/scholarships',
                                              'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-bits-dubai'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- '
                                                'اختر المنحة المذكورة ٣- ارفع الشهادات والتوصيات '
                                                'قبل الموعد',
                                        'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية '
                                                '(حظر آلي/JS) — يبقى عاماً',
                                        'url': 'https://www.bits-pilani.ac.ae/',
                                        'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-university-curtin-dubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                  '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                  'وكشوف الدرجات والتوصيات قبل الموعد',
                                          'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                                  'للجامعة (scholarships/admissions)',
                                          'url': 'https://curtindubai.ac.ae/scholarships-and-financial-aid/',
                                          'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-gmu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                         'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                         'والتوصيات قبل الموعد',
                                 'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                         '(scholarships/admissions)',
                                 'url': 'https://gmu.ac.ae/nafis-full-scholarship/',
                                 'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-hct'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                         'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                 'note': 'رابط قبول محدد تم التحقق منه حياً (200)؛ اختر '
                                         'المنحة/البرنامج المذكور داخل الصفحة',
                                 'url': 'https://www.hct.ac.ae/en/admissions/',
                                 'where': 'صفحة القبول/الدراسات العليا الرسمية للجامعة'},
 ('uae', 'uae-university-heriot-watt-dubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                       'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                       'ارفع الشهادات وكشوف الدرجات والتوصيات قبل '
                                                       'الموعد',
                                               'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                       'الرسمية للجامعة (scholarships/admissions)',
                                               'url': 'https://www.hw.ac.uk/dubai/study/apply/january-intake',
                                               'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-manipal-dubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة '
                                                   '٢- قدم القبول أولاً إن اشترط ٣- ارفع الشهادات '
                                                   'وكشوف الدرجات والتوصيات قبل الموعد',
                                           'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                   'الرسمية للجامعة (scholarships/admissions)',
                                           'url': 'https://www.manipaldubai.com/apply-for-scholarship',
                                           'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-mbru'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                          'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                          'والتوصيات قبل الموعد',
                                  'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية للجامعة '
                                          '(scholarships/admissions)',
                                  'url': 'https://www.mbru.ac.ae/scholarships/',
                                  'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-middlesex-dubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                     'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- ارفع '
                                                     'الشهادات وكشوف الدرجات والتوصيات قبل الموعد',
                                             'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                     'الرسمية للجامعة (scholarships/admissions)',
                                             'url': 'https://www.mdx.ac.ae/scholarships-and-grants',
                                             'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-rakmhsu'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- '
                                             'قدم القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف '
                                             'الدرجات والتوصيات قبل الموعد',
                                     'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                             'للجامعة (scholarships/admissions)',
                                     'url': 'https://www.rakmhsu.ac.ae/scholarship',
                                     'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-sharjah'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                             'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                             'الموعد',
                                     'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                             'آلي/JS) — يبقى عاماً',
                                     'url': 'https://www.sharjah.ac.ae/',
                                     'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-university-skyline'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                             'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل '
                                             'الموعد',
                                     'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                             'آلي/JS) — يبقى عاماً',
                                     'url': 'https://www.skylineuniversity.ac.ae/',
                                     'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-university-sorbonne-abu-dhabi'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان '
                                                        'الصفحة ٢- قدم القبول أولاً إن اشترط ٣- '
                                                        'ارفع الشهادات وكشوف الدرجات والتوصيات قبل '
                                                        'الموعد',
                                                'note': 'استُخرج الرابط من روابط الصفحة الرئيسية '
                                                        'الرسمية للجامعة (scholarships/admissions)',
                                                'url': 'https://www.sorbonne.ae/education/fees-scholarships',
                                                'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-udubai'): {'fill': '١- اختر المنحة/الدرجة المذكورة في عنوان الصفحة ٢- قدم '
                                            'القبول أولاً إن اشترط ٣- ارفع الشهادات وكشوف الدرجات '
                                            'والتوصيات قبل الموعد',
                                    'note': 'استُخرج الرابط من روابط الصفحة الرئيسية الرسمية '
                                            'للجامعة (scholarships/admissions)',
                                    'url': 'https://ud.ac.ae/scholarships-and-discounts/',
                                    'where': 'صفحة المنح/القبول الرسمية للجامعة'},
 ('uae', 'uae-university-wolongong-dubai'): {'fill': '١- ادخل Admissions/Scholarships من القائمة '
                                                     '٢- اختر المنحة المذكورة ٣- ارفع الشهادات '
                                                     'والتوصيات قبل الموعد',
                                             'note': 'لم يُستخرج رابط منح عميق حي من الصفحة '
                                                     'الرئيسية (حظر آلي/JS) — يبقى عاماً',
                                             'url': 'https://www.uowdubai.ac.ae/',
                                             'where': 'موقع الجامعة الرسمي'},
 ('uae', 'uae-university-zayed'): {'fill': '١- ادخل Admissions/Scholarships من القائمة ٢- اختر '
                                           'المنحة المذكورة ٣- ارفع الشهادات والتوصيات قبل الموعد',
                                   'note': 'لم يُستخرج رابط منح عميق حي من الصفحة الرئيسية (حظر '
                                           'آلي/JS) — يبقى عاماً',
                                   'url': 'https://www.zu.ac.ae/',
                                   'where': 'موقع الجامعة الرسمي'},
 ('uae', 'visa-citizenship-reality'): {'fill': 'اقرأ الفئات؛ لا يوجد تقديم جنسية بالاستثمار أو '
                                               'سنوات الشغل — أطول طريق عملي هو الذهبية ١٠ سنوات',
                                       'note': 'صفحة معلومات محددة بدل رابط عام؛ الجنسية بمرسوم '
                                               'استثنائي فقط',
                                       'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa',
                                       'where': 'صفحة Golden Visa (أطول إقامة متاحة بالتقديم)'},
 ('uae', 'visa-family-residence'): {'fill': '١- الكفيل المقيم يقدم عبر ICP/GDRFA ٢- ارفع عقد '
                                            'الزواج/شهادات الميلاد مصدقة وعقد الإيجار والمرتب ٣- '
                                            'فحص طبي وهوية لكل فرد بالغ',
                                    'note': '',
                                    'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/Residence-visa/residence-visa-for-family-members',
                                    'where': 'صفحة إقامة الأسرة u.ae'},
 ('uae', 'visa-golden-property'): {'fill': '١- اختر فئتك (عقار/كفاءات/مستثمر/متفوق) ٢- قدم عبر ICP '
                                           'أو GDRFA دبي ٣- ارفع سند العقار أو خطاب الترشيح/المؤهل '
                                           'والجواز والتأمين',
                                   'note': '',
                                   'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa',
                                   'where': 'صفحة Golden Visa u.ae'},
 ('uae', 'visa-golden-talent'): {'fill': '١- اختر فئتك (عقار/كفاءات/مستثمر/متفوق) ٢- قدم عبر ICP '
                                         'أو GDRFA دبي ٣- ارفع سند العقار أو خطاب الترشيح/المؤهل '
                                         'والجواز والتأمين',
                                 'note': '',
                                 'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa',
                                 'where': 'صفحة Golden Visa u.ae'},
 ('uae', 'visa-green-freelancer'): {'fill': '١- تأكد من فئتك (مهني/مستقل) وحد المرتب أو تصريح '
                                            'العمل الحر ٢- قدم بنفسك عبر ICP/GDRFA ٣- ارفع '
                                            'العقد/التصريح والمؤهل والتأمين وادفع',
                                    'note': '',
                                    'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/Investor-visa/Green-visa',
                                    'where': 'صفحة Green Visa u.ae'},
 ('uae', 'visa-green-skilled'): {'fill': '١- تأكد من فئتك (مهني/مستقل) وحد المرتب أو تصريح العمل '
                                         'الحر ٢- قدم بنفسك عبر ICP/GDRFA ٣- ارفع العقد/التصريح '
                                         'والمؤهل والتأمين وادفع',
                                 'note': '',
                                 'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/Investor-visa/Green-visa',
                                 'where': 'صفحة Green Visa u.ae'},
 ('uae', 'visa-job-seeker'): {'fill': '١- اختر Visit visa for job exploration إن ظهرت لفئتك ٢- قدم '
                                      'عبر ICP/GDRFA ببيانات الجواز والمؤهل ٣- ممنوع الشغل قبل '
                                      'تصريح عمل',
                              'note': 'صفحة النوع العام للزيارة؛ خيار استكشاف العمل داخل خدمة ICP '
                                      'حسب الجنسية والمؤهل',
                              'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/visit-visa',
                              'where': 'صفحة فيزا الزيارة u.ae (منها زيارة استكشاف العمل)'},
 ('uae', 'visa-retirement'): {'fill': '١- تأكد: ٥٥+ و١٥ سنة عمل ودخل/عقار/مدخرات بالحد المطلوب ٢- '
                                      'قدم عبر ICP/GDRFA ٣- ارفع إثبات الدخل أو العقار والتأمين',
                              'note': '',
                              'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/Residence-visa/residence-visa-for-the-retired',
                              'where': 'صفحة إقامة المتقاعدين u.ae'},
 ('uae', 'visa-student'): {'fill': '١- خد قبول الجامعة أولاً ٢- الجامعة/الكفيل يقدم عبر ICP أو '
                                   'GDRFA ٣- ارفع القبول والجواز والصورة والتأمين ثم الفحص الطبي '
                                   'والهوية',
                           'note': '',
                           'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-studying-in-the-uae',
                           'where': 'صفحة إقامة الطالب u.ae'},
 ('uae', 'visa-visitor'): {'fill': '١- اقرأ فئتك حسب الجنسية ٢- التقديم نفسه من ICP '
                                   'smartservices.icp.gov.ae أو GDRFA الإمارة أو شركة '
                                   'الطيران/الكفيل ٣- املأ بيانات الجواز والكفيل وارفع الصورة '
                                   'والجواز وادفع',
                           'note': 'لا يوجد نموذج زيارة واحد لكل الجنسيات؛ الرابط لصفحة النوع '
                                   'المحدد ومنها لجهة التقديم',
                           'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/visit-visa',
                           'where': 'صفحة فيزا الزيارة الرسمية u.ae'},
 ('uae', 'visa-work-standard'): {'fill': '١- صاحب الشغل يطلع تصريح عمل MOHRE ٢- ثم إقامة عبر '
                                         'ICP/GDRFA ٣- فحص طبي وبصمات وهوية إماراتية؛ لا تدفع ثمن '
                                         'الفيزا',
                                 'note': '',
                                 'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-working-in-the-uae',
                                 'where': 'صفحة إقامة الشغل u.ae'},
 ('uae', 'work-visa'): {'fill': '١- صاحب الشغل يطلع تصريح عمل MOHRE ٢- ثم إقامة عبر ICP/GDRFA ٣- '
                                'فحص طبي وبصمات وهوية إماراتية؛ لا تدفع ثمن الفيزا',
                        'note': '',
                        'url': 'https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/residence-visa-for-working-in-the-uae',
                        'where': 'صفحة إقامة الشغل u.ae'}}
