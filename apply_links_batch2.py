# -*- coding: utf-8 -*-
"""روابط تقديم عميقة — دفعة التوسع 55 إلى 77: البحرين وبيرو والإكوادور وأوروجواي وبوليفيا وباراجواي.
LINKS فيها مدخل لكل فيزا (66) وكل وظيفة (180) وكل منحة (180) = 426 مدخل.
الوظائف: بوابة التوظيف الرسمية أو صفحة الجهة مع كلمة البحث بلغة البلد في fill.
المنح: صفحة الجهة المانحة الرسمية مع كلمة البحث بالضبط في fill.
ممنوع اختراع رابط: الروابط من المصادر الرسمية الموثقة ببحث ويب 2026-12-11،
وأي صفحة عميقة غير مؤكدة اتسابت على صفحة الخدمة الرسمية مع كلمة البحث.
الاستعمال في build.py: لو (country_slug, slug) في LINKS، استبدل source_url بـ url
واعرض where/fill/note كخطوات تقديم تحت زر التقديم.
"""
PATTERNS={'bahrain': {'name': 'بوابة البحرين الوطنية — البحث عن عمل',
             'template': None,
             'service_url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
             'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
             'keyword_map': {'bapco-process-engineer': 'process engineer',
                             'alba-smelter-engineer': 'engineer',
                             'gulf-air-cabin': 'cabin crew',
                             'bahrain-airport-operations': 'operations',
                             'nurse-bahrain': 'nurse',
                             'doctor-bahrain': 'doctor',
                             'pharmacist-bahrain': 'pharmacist',
                             'lab-radiographer-bahrain': 'radiographer',
                             'school-teacher-bahrain': 'teacher',
                             'uob-faculty': 'faculty',
                             'banking-finance-bahrain': 'banking',
                             'accountant-auditor-bahrain': 'accountant',
                             'data-cyber-bahrain': 'cyber security',
                             'beyon-telecom': 'telecom engineer',
                             'civil-engineer-bahrain': 'civil engineer',
                             'quantity-surveyor-bahrain': 'quantity surveyor',
                             'hse-engineer-bahrain': 'HSE engineer',
                             'architect-bahrain': 'architect',
                             'chef-bahrain': 'chef',
                             'hotel-manager-bahrain': 'hotel manager',
                             'port-logistics-bahrain': 'logistics',
                             'marine-officer-bahrain': 'marine officer',
                             'welder-pipefitter-bahrain': 'welder',
                             'electrician-bahrain': 'electrician',
                             'sales-engineer-bahrain': 'sales engineer',
                             'customer-support-arabic-bahrain': 'customer support Arabic',
                             'domestic-worker-bahrain': 'domestic worker',
                             'researcher-bahrain': 'researcher',
                             'f1-motorsport-bahrain': 'motorsport',
                             'retail-manager-bahrain': 'retail manager'},
             'fill': 'افتح بوابة البحرين الوطنية — البحث عن عمل من LMRA Talent Portal، اعمل حساب وملف مهني، '
                     'ابحث بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'},
 'peru': {'name': 'بوابة Empleos Perú الرسمية MTPE',
          'template': None,
          'service_url': 'https://www.empleosperu.gob.pe',
          'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
          'keyword_map': {'mining-engineer-peru': 'ingeniero de minas',
                          'geologist-peru': 'geólogo',
                          'nurse-peru': 'enfermera',
                          'doctor-peru': 'médico',
                          'pharmacist-peru': 'químico farmacéutico',
                          'school-teacher-peru': 'profesor',
                          'english-teacher-peru': 'profesor de inglés',
                          'university-faculty-peru': 'docente universitario',
                          'chef-peru': 'chef',
                          'hotel-manager-peru': 'gerente de hotel',
                          'tour-guide-peru': 'guía de turismo',
                          'civil-engineer-peru': 'ingeniero civil',
                          'electrical-engineer-peru': 'ingeniero eléctrico',
                          'mechanic-peru': 'mecánico de maquinaria pesada',
                          'welder-peru': 'soldador',
                          'software-developer-peru': 'desarrollador de software',
                          'data-analyst-peru': 'analista de datos',
                          'accountant-peru': 'contador',
                          'banking-peru': 'banca y finanzas',
                          'logistics-peru': 'logística',
                          'truck-driver-peru': 'conductor de camión',
                          'agriculture-engineer-peru': 'ingeniero agrónomo',
                          'fisheries-peru': 'pesquería',
                          'textile-peru': 'industria textil',
                          'sales-peru': 'ventas',
                          'customer-support-peru': 'atención al cliente',
                          'construction-worker-peru': 'construcción',
                          'domestic-worker-peru': 'trabajadora del hogar',
                          'researcher-peru': 'investigador',
                          'airline-staff-peru': 'aerolínea'},
          'fill': 'افتح بوابة Empleos Perú الرسمية MTPE من empleosperu.gob.pe، اعمل حساب وملف مهني، ابحث '
                  'بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'},
 'ecuador': {'name': 'بوابة Encuentra Empleo الرسمية',
             'template': None,
             'service_url': 'https://encuentraempleo.trabajo.gob.ec',
             'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
             'keyword_map': {'oil-engineer-ecuador': 'ingeniero petrolero',
                             'nurse-ecuador': 'enfermera',
                             'doctor-ecuador': 'médico',
                             'pharmacist-ecuador': 'farmacéutico',
                             'school-teacher-ecuador': 'profesor',
                             'english-teacher-ecuador': 'profesor de inglés',
                             'university-faculty-ecuador': 'docente universitario',
                             'tour-guide-galapagos': 'guía naturalista Galápagos',
                             'hotel-manager-ecuador': 'gerente de hotel',
                             'chef-ecuador': 'chef',
                             'civil-engineer-ecuador': 'ingeniero civil',
                             'electrical-engineer-ecuador': 'ingeniero eléctrico',
                             'mining-engineer-ecuador': 'ingeniero de minas',
                             'software-developer-ecuador': 'desarrollador de software',
                             'data-analyst-ecuador': 'analista de datos',
                             'accountant-ecuador': 'contador',
                             'banking-ecuador': 'banca y finanzas',
                             'logistics-guayaquil': 'logística',
                             'agriculture-engineer-ecuador': 'ingeniero agrónomo',
                             'flower-industry-ecuador': 'floricultura',
                             'shrimp-industry-ecuador': 'camaronera',
                             'mechanic-ecuador': 'mecánico',
                             'welder-ecuador': 'soldador',
                             'sales-ecuador': 'ventas',
                             'customer-support-ecuador': 'atención al cliente',
                             'construction-worker-ecuador': 'construcción',
                             'domestic-worker-ecuador': 'trabajadora del hogar',
                             'researcher-ecuador': 'investigador',
                             'airline-staff-ecuador': 'aerolínea',
                             'conservation-ecuador': 'conservación ambiental'},
             'fill': 'افتح بوابة Encuentra Empleo الرسمية من encuentraempleo.trabajo.gob.ec، اعمل حساب وملف '
                     'مهني، ابحث بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'},
 'uruguay': {'name': 'بوابة Vía Trabajo الرسمية MTSS',
             'template': None,
             'service_url': 'https://viatrabajo.mtss.gub.uy',
             'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
             'keyword_map': {'software-developer-uruguay': 'desarrollador de software',
                             'data-analyst-uruguay': 'analista de datos',
                             'nurse-uruguay': 'enfermera',
                             'doctor-uruguay': 'médico',
                             'pharmacist-uruguay': 'químico farmacéutico',
                             'school-teacher-uruguay': 'docente',
                             'english-teacher-uruguay': 'profesor de inglés',
                             'university-faculty-uruguay': 'docente universitario',
                             'banking-uruguay': 'banca y finanzas',
                             'accountant-uruguay': 'contador',
                             'civil-engineer-uruguay': 'ingeniero civil',
                             'renewable-engineer-uruguay': 'energías renovables',
                             'agriculture-engineer-uruguay': 'ingeniero agrónomo',
                             'forestry-uruguay': 'forestal',
                             'logistics-montevideo': 'logística',
                             'hotel-manager-uruguay': 'gerente de hotel',
                             'chef-uruguay': 'chef',
                             'tour-guide-uruguay': 'guía de turismo',
                             'mechanic-uruguay': 'mecánico',
                             'welder-uruguay': 'soldador',
                             'electrician-uruguay': 'electricista',
                             'sales-uruguay': 'ventas',
                             'customer-support-uruguay': 'atención al cliente',
                             'construction-worker-uruguay': 'construcción',
                             'domestic-worker-uruguay': 'trabajadora doméstica',
                             'researcher-uruguay': 'investigador',
                             'airline-staff-uruguay': 'aeropuerto',
                             'public-sector-uruguay': 'llamados públicos',
                             'truck-driver-uruguay': 'chofer de camión',
                             'retail-manager-uruguay': 'gerente de tienda'},
             'fill': 'افتح بوابة Vía Trabajo الرسمية MTSS من viatrabajo.mtss.gub.uy، اعمل حساب وملف مهني، '
                     'ابحث بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'},
 'bolivia': {'name': 'وزارة العمل البوليفية الرسمية',
             'template': None,
             'service_url': 'https://www.mintrabajo.gob.bo',
             'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
             'keyword_map': {'mining-engineer-bolivia': 'ingeniero de minas',
                             'lithium-engineer-bolivia': 'litio',
                             'gas-engineer-bolivia': 'ingeniero petrolero',
                             'nurse-bolivia': 'enfermera',
                             'doctor-bolivia': 'médico',
                             'pharmacist-bolivia': 'farmacéutico',
                             'school-teacher-bolivia': 'profesor',
                             'english-teacher-bolivia': 'profesor de inglés',
                             'university-faculty-bolivia': 'docente universitario',
                             'tour-guide-uyuni': 'guía de turismo',
                             'hotel-manager-bolivia': 'gerente de hotel',
                             'chef-bolivia': 'chef',
                             'civil-engineer-bolivia': 'ingeniero civil',
                             'electrical-engineer-bolivia': 'ingeniero eléctrico',
                             'software-developer-bolivia': 'desarrollador de software',
                             'data-analyst-bolivia': 'analista de datos',
                             'accountant-bolivia': 'contador',
                             'banking-bolivia': 'banca y finanzas',
                             'logistics-bolivia': 'logística',
                             'agriculture-engineer-bolivia': 'ingeniero agrónomo',
                             'mechanic-bolivia': 'mecánico',
                             'welder-bolivia': 'soldador',
                             'sales-bolivia': 'ventas',
                             'customer-support-bolivia': 'atención al cliente',
                             'construction-worker-bolivia': 'construcción',
                             'domestic-worker-bolivia': 'trabajadora del hogar',
                             'researcher-bolivia': 'investigador',
                             'airline-staff-bolivia': 'aerolínea',
                             'truck-driver-bolivia': 'conductor de camión',
                             'textile-bolivia': 'industria textil'},
             'fill': 'افتح وزارة العمل البوليفية الرسمية من mintrabajo.gob.bo، اعمل حساب وملف مهني، ابحث '
                     'بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'},
 'paraguay': {'name': 'بوابة EmpleaPY الرسمية MTESS',
              'template': None,
              'service_url': 'https://emplea.mtess.gov.py',
              'verified': 'بحث ويب على المصدر الرسمي — 2026-12-11',
              'keyword_map': {'agriculture-engineer-paraguay': 'ingeniero agrónomo',
                              'livestock-paraguay': 'ganadería',
                              'hydroelectric-engineer-paraguay': 'ingeniero hidroeléctrico',
                              'nurse-paraguay': 'enfermera',
                              'doctor-paraguay': 'médico',
                              'pharmacist-paraguay': 'farmacéutico',
                              'school-teacher-paraguay': 'docente',
                              'english-teacher-paraguay': 'profesor de inglés',
                              'university-faculty-paraguay': 'docente universitario',
                              'software-developer-paraguay': 'desarrollador de software',
                              'data-analyst-paraguay': 'analista de datos',
                              'accountant-paraguay': 'contador',
                              'banking-paraguay': 'banca y finanzas',
                              'civil-engineer-paraguay': 'ingeniero civil',
                              'electrical-engineer-paraguay': 'ingeniero eléctrico',
                              'logistics-paraguay': 'logística',
                              'hotel-manager-paraguay': 'gerente de hotel',
                              'chef-paraguay': 'chef',
                              'tour-guide-paraguay': 'guía de turismo',
                              'mechanic-paraguay': 'mecánico',
                              'welder-paraguay': 'soldador',
                              'electrician-paraguay': 'electricista',
                              'sales-paraguay': 'ventas',
                              'customer-support-paraguay': 'atención al cliente',
                              'construction-worker-paraguay': 'construcción',
                              'domestic-worker-paraguay': 'trabajadora doméstica',
                              'researcher-paraguay': 'investigador',
                              'airline-staff-paraguay': 'aerolínea',
                              'truck-driver-paraguay': 'chofer de camión',
                              'retail-manager-paraguay': 'gerente de tienda'},
              'fill': 'افتح بوابة EmpleaPY الرسمية MTESS من emplea.mtess.gov.py، اعمل حساب وملف مهني، ابحث '
                      'بكلمة المهنة بلغة البلد وفلتر بالمدينة، وقدم من إعلان الوظيفة نفسه'}}
LINKS={('bahrain', 'visa-tourist-evisa'): {'url': 'https://www.evisa.gov.bh/',
                                     'where': 'بوابة eVisa البحرينية الرسمية — السياحة والـeVisa',
                                     'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط السياحة والـeVisa كاملة، '
                                             'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                             'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                     'note': 'التقديم أونلاين من بوابة eVisa الرسمية بس، وماتدفعش لمواقع '
                                             'وسيطة شبه رسمية.'},
 ('bahrain', 'visa-student'): {'url': 'https://www.interior.gov.bh/en/services',
                               'where': 'وزارة الداخلية البحرينية — خدمات الإقامة — إقامة الطالب',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الطالب كاملة، جهز الورق '
                                       'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                       'واحتفظ بالإيصال',
                               'note': 'منح الجامعات الخاصة تنافسية، ومنحة جامعة الخليج العالمية لجنسيات '
                                       'محددة بس.'},
 ('bahrain', 'visa-work-employment'): {'url': 'https://www.lmra.gov.bh/en/page/show/470',
                                       'where': 'هيئة تنظيم سوق العمل LMRA — الرسوم الرسمية — تصريح العمل '
                                                'LMRA',
                                       'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط تصريح العمل LMRA كاملة، '
                                               'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                               'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                       'note': 'تصريح العمل بيطلع قبل السفر من LMRA بكفالة صاحب العمل.'},
 ('bahrain', 'visa-flexible-work'): {'url': 'https://www.lmra.gov.bh/en/page/show/470',
                                     'where': 'هيئة تنظيم سوق العمل LMRA — التصريح المرن',
                                     'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط التصريح المرن كاملة، جهز '
                                             'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                             'الرسوم الرسمية واحتفظ بالإيصال',
                                     'note': 'التصريح المرن مش منتج يتباع من بره البحرين.'},
 ('bahrain', 'visa-domestic-worker'): {'url': 'https://www.lmra.gov.bh/en/page/show/470',
                                       'where': 'هيئة تنظيم سوق العمل LMRA — العامل المنزلي',
                                       'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط العامل المنزلي كاملة، جهز '
                                               'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                               'الرسوم الرسمية واحتفظ بالإيصال',
                                       'note': 'عقد مكتوب بالراتب والراحة قبل السفر أساسي.'},
 ('bahrain', 'visa-investor-company'): {'url': 'https://www.npra.gov.bh/en/services/visas-residence-permit/visa-services/e-visa/evisa1/visit-visa-three-months-investor-single-entry-/',
                                        'where': 'إدارة الجنسية والجوازات والإقامة NPRA — المستثمر وتأسيس '
                                                 'شركة',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المستثمر وتأسيس شركة '
                                                'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'فيزا المستثمر 3 شهور بـ5+25 دينار من القناة الرسمية.'},
 ('bahrain', 'visa-family-joining'): {'url': 'https://www.interior.gov.bh/en/services',
                                      'where': 'وزارة الداخلية البحرينية — خدمات الإقامة — إقامة الأسرة '
                                               'والتابعين',
                                      'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الأسرة والتابعين '
                                              'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية '
                                              'بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                      'note': 'إقامة الأسرة مرتبطة بدخل وسكن الكفيل وإقامته السارية.'},
 ('bahrain', 'visa-property-owner'): {'url': 'https://www.interior.gov.bh/en/services',
                                      'where': 'وزارة الداخلية البحرينية — الإقامة الذهبية — إقامة مالك '
                                               'العقار',
                                      'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة مالك العقار كاملة، '
                                              'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                              'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                      'note': 'حد مالك العقار للإقامة الذهبية 200 ألف دينار حسب المعلن '
                                              'رسمياً.'},
 ('bahrain', 'visa-golden-residency'): {'url': 'https://www.goldenresidency.gov.bh',
                                        'where': 'الإقامة الذهبية البحرينية الرسمية — الإقامة الذهبية',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الذهبية كاملة، '
                                                'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                                'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'البرنامج شغال من 2022 والتقديم عبر القنوات الحكومية '
                                                'الرسمية.'},
 ('bahrain', 'visa-self-sponsorship'): {'url': 'https://www.interior.gov.bh/en/services',
                                        'where': 'وزارة الداخلية البحرينية — الكفالة الذاتية — الكفالة '
                                                 'الذاتية والتقاعد',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الكفالة الذاتية والتقاعد '
                                                'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'الكفالة الذاتية لفئات محددة بدخل مثبت، مش للزيارة الطويلة.'},
 ('bahrain', 'visa-citizenship'): {'url': 'https://www.interior.gov.bh/en/services',
                                   'where': 'إدارة الجنسية والجوازات والإقامة NPRA — الجنسية البحرينية',
                                   'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية البحرينية كاملة، جهز '
                                           'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                           'الرسوم الرسمية واحتفظ بالإيصال',
                                   'note': 'مفيش جنسية بالاستثمار في البحرين.'},
 ('bahrain', 'bahrain-bapco-process-engineer'): {'url': 'https://www.bapcoenergies.com',
                                                 'where': 'Bapco Energies الرسمية — بحث وظائف الطاقة',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: process engineer '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-alba-smelter-engineer'): {'url': 'https://www.albasmelter.com',
                                                'where': 'Alba الرسمية — بحث وظائف الصناعة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: engineer وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-gulf-air-cabin'): {'url': 'https://www.gulfair.com',
                                         'where': 'طيران الخليج Gulf Air الرسمية — بحث وظائف الطيران',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: cabin crew وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-bahrain-airport-operations'): {'url': 'https://www.bahrainairport.bh',
                                                     'where': 'شركة مطار البحرين الرسمية — بحث وظائف الطيران',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: operations '
                                                             'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                             'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-nurse-bahrain'): {'url': 'https://www.moh.gov.bh',
                                        'where': 'وزارة الصحة البحرينية — بحث وظائف الصحة',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: nurse وفلتر بالمدينة، افتح '
                                                'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-doctor-bahrain'): {'url': 'https://www.nhra.bh',
                                         'where': 'الهيئة الوطنية لتنظيم المهن الصحية NHRA — بحث وظائف الصحة',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: doctor وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-pharmacist-bahrain'): {'url': 'https://www.nhra.bh',
                                             'where': 'NHRA البحرينية — بحث وظائف الصحة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: pharmacist وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-lab-radiographer-bahrain'): {'url': 'https://www.moh.gov.bh',
                                                   'where': 'وزارة الصحة البحرينية — بحث وظائف الصحة',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: radiographer '
                                                           'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                           'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                           'كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-school-teacher-bahrain'): {'url': 'https://www.moe.gov.bh',
                                                 'where': 'وزارة التربية والتعليم البحرينية — بحث وظائف '
                                                          'التعليم',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: teacher وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-uob-faculty'): {'url': 'https://www.uob.edu.bh',
                                      'where': 'جامعة البحرين الرسمية — بحث وظائف التعليم',
                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: faculty وفلتر بالمدينة، افتح '
                                              'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                              'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                              'بوظيفة مضمونة'},
 ('bahrain', 'bahrain-banking-finance-bahrain'): {'url': 'https://www.cbb.gov.bh',
                                                  'where': 'مصرف البحرين المركزي CBB — بحث وظائف البنوك '
                                                           'والتمويل',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: banking وفلتر '
                                                          'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-accountant-auditor-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                     'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث '
                                                              'وظائف المحاسبة',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: accountant '
                                                             'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                             'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-data-cyber-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                             'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                      'تقنية المعلومات',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: cyber security وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-beyon-telecom'): {'url': 'https://www.beyon.com.bh',
                                        'where': 'Beyon الرسمية — بحث وظائف الاتصالات',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: telecom engineer وفلتر '
                                                'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                'تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-civil-engineer-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                 'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                          'الإنشاءات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: civil engineer '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-quantity-surveyor-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                    'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث '
                                                             'وظائف الإنشاءات',
                                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: quantity '
                                                            'surveyor وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                            'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                            'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                            'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-hse-engineer-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                               'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                        'السلامة',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: HSE engineer وفلتر '
                                                       'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                       'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                       'المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-architect-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                            'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                     'الهندسة',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: architect وفلتر '
                                                    'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                    'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                    'تصريح الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-chef-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                       'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف الضيافة',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح '
                                               'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                               'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('bahrain', 'bahrain-hotel-manager-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                         'الضيافة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: hotel manager وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-port-logistics-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                 'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                          'اللوجستيات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: logistics وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-marine-officer-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                 'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                          'البحرية',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: marine officer '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-welder-pipefitter-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                    'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث '
                                                             'وظائف الحرف',
                                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: welder وفلتر '
                                                            'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                            'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                            'كتابة عن المرتب ودعم تصريح الشغل',
                                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                            'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-electrician-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                              'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                       'الحرف',
                                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: electrician وفلتر '
                                                      'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                      'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                      'المرتب ودعم تصريح الشغل',
                                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                      'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-sales-engineer-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                 'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                          'المبيعات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: sales engineer '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-customer-support-arabic-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                          'where': 'بوابة البحرين الوطنية — البحث عن عمل — '
                                                                   'بحث وظائف خدمة العملاء',
                                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: customer '
                                                                  'support Arabic وفلتر بالمدينة، افتح إعلان '
                                                                  'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                                  'الذاتية بلغة الإعلان واسأل كتابة عن '
                                                                  'المرتب ودعم تصريح الشغل',
                                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                  'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-domestic-worker-bahrain'): {'url': 'https://www.lmra.gov.bh/en/page/show/470',
                                                  'where': 'هيئة تنظيم سوق العمل LMRA — بحث وظائف العمل '
                                                           'المنزلي',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: domestic worker '
                                                          'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-researcher-bahrain'): {'url': 'https://www.uob.edu.bh',
                                             'where': 'جامعة البحرين الرسمية — بحث وظائف البحث',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: researcher وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-f1-motorsport-bahrain'): {'url': 'https://www.bahraingp.com',
                                                'where': 'حلبة البحرين الدولية الرسمية — بحث وظائف الرياضة '
                                                         'والفعاليات',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: motorsport وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-retail-manager-bahrain'): {'url': 'https://bh.bh/new/en/employment-jobseeking_en.html',
                                                 'where': 'بوابة البحرين الوطنية — البحث عن عمل — بحث وظائف '
                                                          'التجزئة',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: retail manager '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bahrain', 'bahrain-gulf-global-diversity-1'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — إدارة الأعمال',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-gulf-global-diversity-2'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — الهندسة',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-gulf-global-diversity-3'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — القانون',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-gulf-global-diversity-4'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — الإعلام والاتصال',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-gulf-global-diversity-5'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — تقنية المعلومات',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-gulf-global-diversity-6'): {'url': 'https://www.gulfuniversity.net/global-diversity-scholarship-program',
                                                  'where': 'جامعة الخليج — منحة التنوع العالمي — منحة التنوع '
                                                           'العالمي جامعة الخليج — العلوم المالية',
                                                  'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Global '
                                                          'Diversity Scholarship واقرأ شروط الجنسية والتغطية '
                                                          'والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                                          'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                  'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                          'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-1'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — إدارة '
                                                 'الأعمال',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-2'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — تقنية '
                                                 'المعلومات',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-3'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — '
                                                 'الهندسة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-4'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — '
                                                 'العلوم الطبية',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-5'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — '
                                                 'الفنون والتصميم',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ahlia-merit-6'): {'url': 'https://www.ahlia.edu.bh/sustainable-development-goals/sdg-1/1-3-5/',
                                        'where': 'جامعة الأهلية الرسمية — منحة الجدارة جامعة الأهلية — '
                                                 'القانون',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: merit scholarship '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ruw-merit-1'): {'url': 'https://www.ruw.edu.bh',
                                      'where': 'الجامعة الملكية للبنات الرسمية — منحة الجدارة الجامعة '
                                               'الملكية للبنات — إدارة الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ شروط '
                                              'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                              'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ruw-merit-2'): {'url': 'https://www.ruw.edu.bh',
                                      'where': 'الجامعة الملكية للبنات الرسمية — منحة الجدارة الجامعة '
                                               'الملكية للبنات — الهندسة المعمارية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ شروط '
                                              'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                              'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ruw-merit-3'): {'url': 'https://www.ruw.edu.bh',
                                      'where': 'الجامعة الملكية للبنات الرسمية — منحة الجدارة الجامعة '
                                               'الملكية للبنات — الفنون والتصميم',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ شروط '
                                              'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                              'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ruw-merit-4'): {'url': 'https://www.ruw.edu.bh',
                                      'where': 'الجامعة الملكية للبنات الرسمية — منحة الجدارة الجامعة '
                                               'الملكية للبنات — القانون',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ شروط '
                                              'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                              'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-ruw-merit-5'): {'url': 'https://www.ruw.edu.bh',
                                      'where': 'الجامعة الملكية للبنات الرسمية — منحة الجدارة الجامعة '
                                               'الملكية للبنات — تقنية المعلومات',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ شروط '
                                              'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                              'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-agu-graduate-1'): {'url': 'https://www.agu.edu.bh',
                                         'where': 'جامعة الخليج العربي الرسمية — دعم دراسات عليا جامعة '
                                                  'الخليج العربي — الطب',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-agu-graduate-2'): {'url': 'https://www.agu.edu.bh',
                                         'where': 'جامعة الخليج العربي الرسمية — دعم دراسات عليا جامعة '
                                                  'الخليج العربي — الصحة العامة',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-agu-graduate-3'): {'url': 'https://www.agu.edu.bh',
                                         'where': 'جامعة الخليج العربي الرسمية — دعم دراسات عليا جامعة '
                                                  'الخليج العربي — التربية الخاصة',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-agu-graduate-4'): {'url': 'https://www.agu.edu.bh',
                                         'where': 'جامعة الخليج العربي الرسمية — دعم دراسات عليا جامعة '
                                                  'الخليج العربي — التقنية الحيوية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-agu-graduate-5'): {'url': 'https://www.agu.edu.bh',
                                         'where': 'جامعة الخليج العربي الرسمية — دعم دراسات عليا جامعة '
                                                  'الخليج العربي — علوم البيئة',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-uob-graduate-support-1'): {'url': 'https://www.uob.edu.bh',
                                                 'where': 'جامعة البحرين الرسمية — دعم دراسات عليا جامعة '
                                                          'البحرين — الهندسة',
                                                 'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: postgraduate '
                                                         'scholarship واقرأ شروط الجنسية والتغطية والموعد، '
                                                         'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                                         'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                 'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                         'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-uob-graduate-support-2'): {'url': 'https://www.uob.edu.bh',
                                                 'where': 'جامعة البحرين الرسمية — دعم دراسات عليا جامعة '
                                                          'البحرين — العلوم',
                                                 'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: postgraduate '
                                                         'scholarship واقرأ شروط الجنسية والتغطية والموعد، '
                                                         'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                                         'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                 'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                         'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-uob-graduate-support-3'): {'url': 'https://www.uob.edu.bh',
                                                 'where': 'جامعة البحرين الرسمية — دعم دراسات عليا جامعة '
                                                          'البحرين — إدارة الأعمال',
                                                 'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: postgraduate '
                                                         'scholarship واقرأ شروط الجنسية والتغطية والموعد، '
                                                         'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                                         'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                 'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                         'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-uob-graduate-support-4'): {'url': 'https://www.uob.edu.bh',
                                                 'where': 'جامعة البحرين الرسمية — دعم دراسات عليا جامعة '
                                                          'البحرين — الطب والعلوم الصحية',
                                                 'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: postgraduate '
                                                         'scholarship واقرأ شروط الجنسية والتغطية والموعد، '
                                                         'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                                         'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                                 'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة '
                                                         'الحالية على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-rcsi-bahrain-merit-1'): {'url': 'https://www.rcsi.com/bahrain',
                                               'where': 'RCSI البحرين الرسمية — منحة جدارة RCSI البحرين — '
                                                        'الطب',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship '
                                                       'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                       'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                       'المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-rcsi-bahrain-merit-2'): {'url': 'https://www.rcsi.com/bahrain',
                                               'where': 'RCSI البحرين الرسمية — منحة جدارة RCSI البحرين — '
                                                        'التمريض',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship '
                                                       'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                       'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                       'المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-rcsi-bahrain-merit-3'): {'url': 'https://www.rcsi.com/bahrain',
                                               'where': 'RCSI البحرين الرسمية — منحة جدارة RCSI البحرين — '
                                                        'القبالة',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship '
                                                       'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                       'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                       'المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('bahrain', 'bahrain-rcsi-bahrain-merit-4'): {'url': 'https://www.rcsi.com/bahrain',
                                               'where': 'RCSI البحرين الرسمية — منحة جدارة RCSI البحرين — '
                                                        'الدراسات العليا الصحية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: scholarship '
                                                       'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                       'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                       'المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('peru', 'visa-tourist'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                            'where': 'هيئة الهجرة البيروفية Migraciones — السياحة والزيارة',
                            'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط السياحة والزيارة كاملة، جهز الورق '
                                    'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                    'واحتفظ بالإيصال',
                            'note': 'المصريين بيحتاجوا تأكيد فيزا قنصلية قبل حجز السفر لبيرو.'},
 ('peru', 'visa-student'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                            'where': 'هيئة الهجرة البيروفية Migraciones — إقامة الطالب',
                            'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الطالب كاملة، جهز الورق مترجم '
                                    'ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ '
                                    'بالإيصال',
                            'note': 'منحة تحالف المحيط الهادئ مش للمصريين، دي لجنسيات التحالف بس.'},
 ('peru', 'visa-worker-resident'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                                    'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — العامل المقيم '
                                             'Trabajador Residente',
                                    'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط العامل المقيم Trabajador '
                                            'Residente كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                            'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                    'note': 'إقامة العامل 365 يوم قابلة للتجديد بعقد رسمي.'},
 ('peru', 'visa-worker-temporary'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                                     'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — العامل المؤقت '
                                              'والمنتدب',
                                     'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط العامل المؤقت والمنتدب '
                                             'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية '
                                             'بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                     'note': 'العقد القصير صفته مؤقت، مش عامل مقيم.'},
 ('peru', 'visa-independent'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                                'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — المهني المستقل',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المهني المستقل كاملة، جهز الورق '
                                        'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'الشغل الحر محتاج صفة مناسبة وتسجيل ضريبي.'},
 ('peru', 'visa-investor'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — المستثمر Inversionista',
                             'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المستثمر Inversionista كاملة، جهز '
                                     'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                     'الرسمية واحتفظ بالإيصال',
                             'note': 'المستثمر نشاط حقيقي، ومفيش إقامة ذهبية بالعقار في بيرو.'},
 ('peru', 'visa-family-resident'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                                    'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — الأسرة المقيمة '
                                             'Familiar Residente',
                                    'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الأسرة المقيمة Familiar '
                                            'Residente كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                            'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                    'note': 'إقامة الأسرة لحد سنتين وبتسمح بالشغل.'},
 ('peru', 'visa-permanent'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                              'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — الإقامة الدائمة Permanente',
                              'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الدائمة Permanente كاملة، '
                                      'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                      'الرسوم الرسمية واحتفظ بالإيصال',
                              'note': 'الدائمة بعد 3 سنين وبشرط دخل مثبت.'},
 ('peru', 'visa-rentista'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — المتقاعد وصاحب الدخل '
                                      'Rentista',
                             'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المتقاعد وصاحب الدخل Rentista '
                                     'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                     'الرسوم الرسمية واحتفظ بالإيصال',
                             'note': 'الـrentista دخل خارجي ثابت، مش شغل محلي.'},
 ('peru', 'visa-mercosur'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — إقامة ميركوسور',
                             'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة ميركوسور كاملة، جهز الورق '
                                     'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                     'واحتفظ بالإيصال',
                             'note': 'ميركوسور لجنسيات الاتفاق بس، مش للمصريين.'},
 ('peru', 'visa-citizenship'): {'url': 'https://agenciavirtual.migraciones.gob.pe',
                                'where': 'هيئة الهجرة البيروفية — الوكالة الرقمية — الجنسية البيروفية',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية البيروفية كاملة، جهز '
                                        'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'التجنس بعد إقامة ودخل ولغة، وبقرار رسمي.'},
 ('peru', 'peru-mining-engineer-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — بحث وظائف التعدين',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero de minas وفلتر '
                                                 'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                 'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                 'تصريح الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-geologist-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — بحث وظائف التعدين',
                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: geólogo وفلتر بالمدينة، افتح '
                                           'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                           'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                           'بوظيفة مضمونة'},
 ('peru', 'peru-nurse-peru'): {'url': 'https://www.empleosperu.gob.pe',
                               'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الصحة',
                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: enfermera وفلتر بالمدينة، افتح إعلان '
                                       'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                       'كتابة عن المرتب ودعم تصريح الشغل',
                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك بوظيفة '
                                       'مضمونة'},
 ('peru', 'peru-doctor-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الصحة',
                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: médico وفلتر بالمدينة، افتح إعلان '
                                        'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                        'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك بوظيفة '
                                        'مضمونة'},
 ('peru', 'peru-pharmacist-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الصحة',
                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: químico farmacéutico وفلتر '
                                            'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                            'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                            'بوظيفة مضمونة'},
 ('peru', 'peru-school-teacher-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                        'where': 'بوابة Empleos Perú الرسمية — بحث وظائف التعليم',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor وفلتر بالمدينة، '
                                                'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-english-teacher-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — بحث وظائف التعليم',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor de inglés وفلتر '
                                                 'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                 'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                 'تصريح الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-university-faculty-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                            'where': 'بوابة Empleos Perú الرسمية — بحث وظائف التعليم',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente universitario '
                                                    'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                    'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة '
                                                    'عن المرتب ودعم تصريح الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-chef-peru'): {'url': 'https://www.empleosperu.gob.pe',
                              'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الضيافة والمطاعم',
                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح إعلان '
                                      'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                      'كتابة عن المرتب ودعم تصريح الشغل',
                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك بوظيفة '
                                      'مضمونة'},
 ('peru', 'peru-hotel-manager-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                       'where': 'بوابة Empleos Perú الرسمية — بحث وظائف السياحة',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de hotel وفلتر '
                                               'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                               'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                               'الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('peru', 'peru-tour-guide-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — بحث وظائف السياحة',
                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: guía de turismo وفلتر بالمدينة، '
                                            'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                            'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                            'بوظيفة مضمونة'},
 ('peru', 'peru-civil-engineer-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                        'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الإنشاءات',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero civil وفلتر '
                                                'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                'تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-electrical-engineer-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                             'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الطاقة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero eléctrico '
                                                     'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                     'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة '
                                                     'عن المرتب ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('peru', 'peru-mechanic-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                  'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الحرف',
                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: mecánico de maquinaria pesada '
                                          'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                          'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                          'الشغل',
                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                          'بوظيفة مضمونة'},
 ('peru', 'peru-welder-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الحرف',
                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: soldador وفلتر بالمدينة، افتح إعلان '
                                        'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                        'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك بوظيفة '
                                        'مضمونة'},
 ('peru', 'peru-software-developer-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                            'where': 'بوابة Empleos Perú الرسمية — بحث وظائف تقنية المعلومات',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: desarrollador de '
                                                    'software وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                    'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                    'كتابة عن المرتب ودعم تصريح الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-data-analyst-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                      'where': 'بوابة Empleos Perú الرسمية — بحث وظائف تقنية المعلومات',
                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: analista de datos وفلتر '
                                              'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                              'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                              'الشغل',
                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                              'بوظيفة مضمونة'},
 ('peru', 'peru-accountant-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — بحث وظائف المحاسبة',
                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: contador وفلتر بالمدينة، افتح '
                                            'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                            'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                            'بوظيفة مضمونة'},
 ('peru', 'peru-banking-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                 'where': 'بوابة Empleos Perú الرسمية — بحث وظائف البنوك',
                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: banca y finanzas وفلتر بالمدينة، '
                                         'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                         'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                         'بوظيفة مضمونة'},
 ('peru', 'peru-logistics-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — بحث وظائف اللوجستيات',
                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: logística وفلتر بالمدينة، افتح '
                                           'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                           'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                           'بوظيفة مضمونة'},
 ('peru', 'peru-truck-driver-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                      'where': 'بوابة Empleos Perú الرسمية — بحث وظائف النقل',
                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: conductor de camión وفلتر '
                                              'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                              'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                              'الشغل',
                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                              'بوظيفة مضمونة'},
 ('peru', 'peru-agriculture-engineer-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                              'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الزراعة',
                                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero agrónomo '
                                                      'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                      'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة '
                                                      'عن المرتب ودعم تصريح الشغل',
                                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                      'وسيط يعدك بوظيفة مضمونة'},
 ('peru', 'peru-fisheries-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الصيد',
                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: pesquería وفلتر بالمدينة، افتح '
                                           'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                           'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                           'بوظيفة مضمونة'},
 ('peru', 'peru-textile-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                 'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الصناعة',
                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: industria textil وفلتر بالمدينة، '
                                         'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                         'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                         'بوظيفة مضمونة'},
 ('peru', 'peru-sales-peru'): {'url': 'https://www.empleosperu.gob.pe',
                               'where': 'بوابة Empleos Perú الرسمية — بحث وظائف المبيعات',
                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: ventas وفلتر بالمدينة، افتح إعلان '
                                       'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                       'كتابة عن المرتب ودعم تصريح الشغل',
                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك بوظيفة '
                                       'مضمونة'},
 ('peru', 'peru-customer-support-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                          'where': 'بوابة Empleos Perú الرسمية — بحث وظائف خدمة العملاء',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: atención al cliente وفلتر '
                                                  'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                  'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                  'تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-construction-worker-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                             'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الإنشاءات',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: construcción وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('peru', 'peru-domestic-worker-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — بحث وظائف العمل المنزلي',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: trabajadora del hogar '
                                                 'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                 'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                 'ودعم تصريح الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('peru', 'peru-researcher-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — بحث وظائف البحث',
                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: investigador وفلتر بالمدينة، '
                                            'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                            'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                            'بوظيفة مضمونة'},
 ('peru', 'peru-airline-staff-peru'): {'url': 'https://www.empleosperu.gob.pe',
                                       'where': 'بوابة Empleos Perú الرسمية — بحث وظائف الطيران',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: aerolínea وفلتر بالمدينة، '
                                               'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                               'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('peru', 'peru-alianza-pacifico-1'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — الهندسة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-alianza-pacifico-2'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — الاقتصاد والتمويل',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-alianza-pacifico-3'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — البيئة والطاقة المتجددة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-alianza-pacifico-4'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — السياحة والضيافة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-alianza-pacifico-5'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — الإدارة العامة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-alianza-pacifico-6'): {'url': 'https://www.pronabec.gob.pe/beca-alianza-del-pacifico/',
                                       'where': 'PRONABEC — منحة تحالف المحيط الهادئ — منحة تحالف المحيط '
                                                'الهادئ في بيرو — الابتكار والذكاء الاصطناعي',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Beca Alianza del '
                                               'Pacífico واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                               'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                               'قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-1'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'الهندسة',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-2'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'العلوم',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-3'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'إدارة الأعمال',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-4'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'الحقوق',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-5'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'العلوم الاجتماعية',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-pucp-graduate-6'): {'url': 'https://www.pucp.edu.pe',
                                    'where': 'الجامعة البابوية الكاثوليكية PUCP — دعم دراسات عليا PUCP — '
                                             'التربية',
                                    'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                            'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                            'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                    'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                            'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-1'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— الطب',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-2'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— العلوم',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-3'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— الهندسة',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-4'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— الحقوق',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-5'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— الآداب',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-unmsm-graduate-6'): {'url': 'https://www.unmsm.edu.pe',
                                     'where': 'جامعة سان ماركوس الوطنية UNMSM — دراسات عليا جامعة سان ماركوس '
                                              '— التربية',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ شروط '
                                             'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                             'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-1'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'الهندسة المدنية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-2'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'هندسة التعدين',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-3'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'الهندسة الكهربائية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-4'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'الهندسة الميكانيكية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-5'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'الهندسة الكيميائية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-uni-engineering-6'): {'url': 'https://www.uni.edu.pe',
                                      'where': 'جامعة الهندسة الوطنية UNI — دعم جامعة الهندسة الوطنية UNI — '
                                               'العمارة',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-1'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'الاقتصاد',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-2'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'إدارة الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-3'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'التمويل',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-4'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'القانون',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-5'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'السياسات العامة',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('peru', 'peru-upacifico-merit-6'): {'url': 'https://www.up.edu.pe',
                                      'where': 'جامعة المحيط الهادئ UP — منحة جدارة جامعة المحيط الهادئ — '
                                               'هندسة الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('ecuador', 'visa-visitor'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                               'where': 'دليل إجراءات الإكوادور الرسمي GobEc — الزائر المؤقت والسياحة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الزائر المؤقت والسياحة كاملة، جهز '
                                       'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                       'الرسمية واحتفظ بالإيصال',
                               'note': 'أكد فيزا المصريين من القنصلية قبل حجز السفر.'},
 ('ecuador', 'visa-student'): {'url': 'https://gobec.informatica.gob.ec/mremh/tramites/concesion-visa-residencia-temporal-estudiante',
                               'where': 'GobEc — إقامة الطالب المؤقتة — إقامة الطالب المؤقتة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الطالب المؤقتة كاملة، جهز '
                                       'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                       'الرسمية واحتفظ بالإيصال',
                               'note': 'إقامة الطالب بقبول جامعي وإثبات وسائل عيش.'},
 ('ecuador', 'visa-work'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                            'where': 'دليل إجراءات الإكوادور الرسمي GobEc — إقامة الشغل المؤقتة',
                            'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الشغل المؤقتة كاملة، جهز الورق '
                                    'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                    'واحتفظ بالإيصال',
                            'note': 'إقامة الشغل بعقد رسمي وتسجيل تأميني.'},
 ('ecuador', 'visa-professional'): {'url': 'https://gobec.informatica.gob.ec/mremh/tramites/concesion-visa-residencia-temporal-profesional-tecnico-tecnologo-artesano',
                                    'where': 'GobEc — إقامة المهني والتقني — المهني والتقني والحرفي',
                                    'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المهني والتقني والحرفي '
                                            'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية '
                                            'بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                    'note': 'تسجيل الشهادة خلال 3 شهور شرط أساسي.'},
 ('ecuador', 'visa-investor'): {'url': 'https://gobec.informatica.gob.ec/mremh/tramites/concesion-visa-residencia-temporal-inversionista',
                                'where': 'GobEc — إقامة المستثمر المؤقتة — المستثمر المؤقت',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المستثمر المؤقت كاملة، جهز الورق '
                                        'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'حد الاستثمار 100 راتب أساسي موحد حسب GobEc.'},
 ('ecuador', 'visa-digital-nomad'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                     'where': 'دليل إجراءات الإكوادور الرسمي GobEc — النوماد الرقمي',
                                     'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط النوماد الرقمي كاملة، جهز '
                                             'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                             'الرسوم الرسمية واحتفظ بالإيصال',
                                     'note': 'النوماد الرقمي دخل أجنبي مثبت وتأمين صحي.'},
 ('ecuador', 'visa-family-amparo'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                     'where': 'دليل إجراءات الإكوادور الرسمي GobEc — الحماية الأسرية Amparo',
                                     'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الحماية الأسرية Amparo '
                                             'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية '
                                             'بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                     'note': 'الـamparo بقرابة مؤهلة وإثبات وسائل عيش.'},
 ('ecuador', 'visa-permanent'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                 'where': 'دليل إجراءات الإكوادور الرسمي GobEc — الإقامة الدائمة',
                                 'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الدائمة كاملة، جهز '
                                         'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                         'الرسمية واحتفظ بالإيصال',
                                 'note': 'الدائمة بعد إقامة مؤقتة مستمرة وبحدود غياب.'},
 ('ecuador', 'visa-rentista'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                'where': 'دليل إجراءات الإكوادور الرسمي GobEc — المتقاعد وصاحب الدخل '
                                         'Rentista',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المتقاعد وصاحب الدخل Rentista '
                                        'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                        'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                'note': 'الـrentista دخل خارجي ثابت، مش شغل محلي.'},
 ('ecuador', 'visa-mercosur-unasur'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                       'where': 'دليل إجراءات الإكوادور الرسمي GobEc — ميركوسور وأوناسور',
                                       'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط ميركوسور وأوناسور كاملة، '
                                               'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                               'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                       'note': 'ميركوسور وأوناسور لجنسيات الاتفاقات بس.'},
 ('ecuador', 'visa-citizenship'): {'url': 'https://gobec.informatica.gob.ec/tramites/buscar?search_api_fulltext=VISA',
                                   'where': 'دليل إجراءات الإكوادور الرسمي GobEc — الجنسية الإكوادورية',
                                   'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية الإكوادورية كاملة، '
                                           'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                           'الرسوم الرسمية واحتفظ بالإيصال',
                                   'note': 'التجنس بعد دائمة ولغة وتاريخ، وبقرار رسمي.'},
 ('ecuador', 'ecuador-oil-engineer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف النفط',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero petrolero '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-nurse-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                        'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الصحة',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: enfermera وفلتر بالمدينة، '
                                                'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-doctor-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                         'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الصحة',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: médico وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-pharmacist-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الصحة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: farmacéutico وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-school-teacher-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                 'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                          'التعليم',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-english-teacher-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                           'التعليم',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor de '
                                                          'inglés وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-university-faculty-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                     'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                              'التعليم',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente '
                                                             'universitario وفلتر بالمدينة، افتح إعلان '
                                                             'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                             'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                             'ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-tour-guide-galapagos'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف السياحة',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: guía naturalista '
                                                       'Galápagos وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                       'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                       'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-hotel-manager-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف السياحة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de hotel '
                                                        'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                        'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                        'كتابة عن المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-chef-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                       'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الضيافة',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح '
                                               'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                               'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('ecuador', 'ecuador-civil-engineer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                 'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                          'الإنشاءات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero civil '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-electrical-engineer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                      'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                               'الطاقة',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                              'eléctrico وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                              'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                              'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-mining-engineer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                           'التعدين',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero de '
                                                          'minas وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-software-developer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                     'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                              'تقنية المعلومات',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: desarrollador '
                                                             'de software وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-data-analyst-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف تقنية '
                                                        'المعلومات',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: analista de datos '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-accountant-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف المحاسبة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: contador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-banking-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                          'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف البنوك',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: banca y finanzas وفلتر '
                                                  'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                  'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                  'تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-logistics-guayaquil'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                              'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                       'اللوجستيات',
                                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: logística وفلتر '
                                                      'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                      'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                      'المرتب ودعم تصريح الشغل',
                                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                      'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-agriculture-engineer-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                       'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                                'الزراعة',
                                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                               'agrónomo وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                               'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                               'بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                               'تصريح الشغل',
                                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                               'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-flower-industry-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                           'الزراعة',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: floricultura '
                                                          'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-shrimp-industry-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                           'المصايد',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: camaronera وفلتر '
                                                          'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-mechanic-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                           'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الحرف',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: mecánico وفلتر بالمدينة، '
                                                   'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                   'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                   'الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-welder-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                         'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الحرف',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: soldador وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-sales-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                        'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف المبيعات',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: ventas وفلتر بالمدينة، افتح '
                                                'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-customer-support-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                   'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف خدمة '
                                                            'العملاء',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: atención al '
                                                           'cliente وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                           'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                           'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-construction-worker-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                      'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف '
                                                               'الإنشاءات',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: construcción '
                                                              'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                              'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                              'الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-domestic-worker-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف العمل '
                                                           'المنزلي',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: trabajadora del '
                                                          'hogar وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-researcher-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف البحث',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: investigador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-airline-staff-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف الطيران',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: aerolínea وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-conservation-ecuador'): {'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — بحث وظائف البيئة',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: conservación '
                                                       'ambiental وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                       'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                       'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('ecuador', 'ecuador-usfq-merit-1'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — الطب',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-usfq-merit-2'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — العلوم البيئية',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-usfq-merit-3'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — إدارة الأعمال',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-usfq-merit-4'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — الهندسة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-usfq-merit-5'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — العلوم الاجتماعية',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-usfq-merit-6'): {'url': 'https://www.usfq.edu.ec/es/becas-y-asistencia-financiera/asistencia-financiera',
                                       'where': 'جامعة سان فرانسيسكو دي كيتو USFQ — منحة جدارة جامعة سان '
                                                'فرانسيسكو USFQ — الضيافة والسياحة',
                                       'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                               'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                               'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                       'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                               'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-1'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'الفيزياء',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-2'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'الكيمياء',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-3'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'الرياضيات',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-4'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'العلوم البيولوجية',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-5'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'الجيولوجيا',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-yachay-graduate-6'): {'url': 'https://www.yachaytech.edu.ec',
                                            'where': 'جامعة ياتشاي تك الرسمية — دعم دراسات عليا ياتشاي تك — '
                                                     'تقنية المعلومات',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-1'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — الهندسة الكهربائية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-2'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — الهندسة الميكانيكية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-3'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — هندسة النظم',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-4'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — الجيولوجيا والنفط',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-5'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — الهندسة الكيميائية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-epn-graduate-6'): {'url': 'https://www.epn.edu.ec',
                                         'where': 'المدرسة البوليتقنية الوطنية EPN — دراسات عليا المدرسة '
                                                  'البوليتقنية EPN — العلوم',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-1'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — الطب',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-2'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — الحقوق',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-3'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — الهندسة',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-4'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — التربية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-5'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — العلوم الزراعية',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-uce-graduate-6'): {'url': 'https://www.uce.edu.ec',
                                         'where': 'جامعة الإكوادور المركزية UCE — دراسات عليا جامعة '
                                                  'الإكوادور المركزية — الاقتصاد',
                                         'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                 'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                 'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                 'الإغلاق',
                                         'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                 'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-1'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'الهندسة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-2'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'الصحة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-3'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'التربية',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-4'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'العلوم',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-5'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'إدارة الأعمال',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('ecuador', 'ecuador-globo-comun-6'): {'url': 'https://siau.senescyt.gob.ec/convocatorias',
                                        'where': 'SENESCYT — Globo Común — منح Globo Común عبر SENESCYT — '
                                                 'التقنية',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: Globo Común becas '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('uruguay', 'visa-visitor'): {'url': 'https://www.gub.uy/ministerio-interior/comunicacion/publicaciones/tipos-residencias-uruguay',
                               'where': 'إدارة الهجرة الوطنية الأوروجوايية — الزيارة والسياحة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الزيارة والسياحة كاملة، جهز الورق '
                                       'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                       'واحتفظ بالإيصال',
                               'note': 'أكد فيزا المصريين قنصلياً قبل حجز السفر.'},
 ('uruguay', 'visa-student'): {'url': 'https://www.gub.uy/ministerio-relaciones-exteriores/comunicacion/publicaciones/tipos-de-residencia',
                               'where': 'وزارة الخارجية الأوروجوايية — أنواع الإقامة — إقامة الطالب المؤقتة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الطالب المؤقتة كاملة، جهز '
                                       'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                       'الرسمية واحتفظ بالإيصال',
                               'note': 'إقامة الطالب فئة 3 لحد سنة قابلة للتجديد.'},
 ('uruguay', 'visa-temporary-worker'): {'url': 'https://www.gub.uy/ministerio-interior/comunicacion/publicaciones/tipos-residencias-uruguay',
                                        'where': 'إدارة الهجرة الوطنية الأوروجوايية — العامل والمهني المؤقت',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط العامل والمهني المؤقت '
                                                'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'الإقامة المؤقتة للمهني لحد سنتين قابلة للتمديد.'},
 ('uruguay', 'visa-temporary-business'): {'url': 'https://www.gub.uy/ministerio-relaciones-exteriores/comunicacion/publicaciones/tipos-de-residencia',
                                          'where': 'وزارة الخارجية الأوروجوايية — أنواع الإقامة — رجل '
                                                   'الأعمال والمدير المؤقت',
                                          'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط رجل الأعمال والمدير '
                                                  'المؤقت كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من '
                                                  'القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                          'note': 'فئة 2 للمديرين ورجال الأعمال لحد سنتين.'},
 ('uruguay', 'visa-temporary-artist'): {'url': 'https://www.gub.uy/ministerio-relaciones-exteriores/comunicacion/publicaciones/tipos-de-residencia',
                                        'where': 'وزارة الخارجية الأوروجوايية — أنواع الإقامة — الفنان '
                                                 'والرياضي والصحفي المؤقت',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الفنان والرياضي والصحفي '
                                                'المؤقت كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من '
                                                'القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'فئة 4 للفنانين والرياضيين والصحفيين بعقد.'},
 ('uruguay', 'visa-temporary-scholar'): {'url': 'https://www.gub.uy/ministerio-relaciones-exteriores/comunicacion/publicaciones/tipos-de-residencia',
                                         'where': 'وزارة الخارجية الأوروجوايية — أنواع الإقامة — صاحب المنحة '
                                                  'المؤقت',
                                         'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط صاحب المنحة المؤقت '
                                                 'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                 'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                         'note': 'فئة 5 لأصحاب المنح المثبتة رسمياً.'},
 ('uruguay', 'visa-family-uruguayan'): {'url': 'https://www.gub.uy/ministerio-relaciones-exteriores/comunicacion/publicaciones/tipos-de-residencia',
                                        'where': 'وزارة الخارجية الأوروجوايية — أنواع الإقامة — إقامة قريب '
                                                 'الأوروجوايي',
                                        'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة قريب الأوروجوايي '
                                                'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                        'note': 'قريب الأوروجوايي ليه دائمة مباشرة بقانون 19.254.'},
 ('uruguay', 'visa-permanent'): {'url': 'https://www.gub.uy/ministerio-interior/comunicacion/publicaciones/tipos-residencias-uruguay',
                                 'where': 'إدارة الهجرة الوطنية الأوروجوايية — الإقامة الدائمة العامة',
                                 'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الدائمة العامة كاملة، '
                                         'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                         'الرسوم الرسمية واحتفظ بالإيصال',
                                 'note': 'الدائمة مباشرة ممكنة بوسائل عيش مثبتة.'},
 ('uruguay', 'visa-mercosur'): {'url': 'https://www.gub.uy/tramites/residencia-legal-permanente-mercosur#contenido-seleccion',
                                'where': 'gub.uy — إقامة ميركوسور الدائمة — إقامة ميركوسور',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة ميركوسور كاملة، جهز الورق '
                                        'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'ميركوسور لجنسيات الاتفاق بس، مش للمصريين.'},
 ('uruguay', 'visa-rentista'): {'url': 'https://www.gub.uy/ministerio-interior/comunicacion/publicaciones/tipos-residencias-uruguay',
                                'where': 'إدارة الهجرة الوطنية الأوروجوايية — المتقاعد وصاحب الدخل',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المتقاعد وصاحب الدخل كاملة، جهز '
                                        'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'الدخل الثابت بيقوم مقام وسائل العيش للإقامة.'},
 ('uruguay', 'visa-citizenship'): {'url': 'https://www.gub.uy/ministerio-interior/comunicacion/publicaciones/tipos-residencias-uruguay',
                                   'where': 'إدارة الهجرة الوطنية الأوروجوايية — الجنسية القانونية '
                                            'الأوروجوايية',
                                   'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية القانونية '
                                           'الأوروجوايية كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من '
                                           'القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                   'note': 'الجنسية القانونية بعد استقرار فعلي سنين.'},
 ('uruguay', 'uruguay-software-developer-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف تقنية '
                                                              'المعلومات',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: desarrollador '
                                                             'de software وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-data-analyst-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف تقنية '
                                                        'المعلومات',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: analista de datos '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-nurse-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                        'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الصحة',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: enfermera وفلتر بالمدينة، '
                                                'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-doctor-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                         'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الصحة',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: médico وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-pharmacist-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الصحة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: químico farmacéutico '
                                                     'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                     'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة '
                                                     'عن المرتب ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-school-teacher-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف التعليم',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-english-teacher-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                  'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف التعليم',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor de '
                                                          'inglés وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-university-faculty-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف التعليم',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente '
                                                             'universitario وفلتر بالمدينة، افتح إعلان '
                                                             'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                             'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                             'ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-banking-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                          'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف البنوك',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: banca y finanzas وفلتر '
                                                  'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                  'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                  'تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-accountant-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف المحاسبة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: contador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-civil-engineer-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الإنشاءات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero civil '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-renewable-engineer-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الطاقة',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: energías '
                                                             'renovables وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-agriculture-engineer-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                       'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف '
                                                                'الزراعة',
                                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                               'agrónomo وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                               'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                               'بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                               'تصريح الشغل',
                                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                               'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-forestry-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                           'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الغابات',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: forestal وفلتر بالمدينة، '
                                                   'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                   'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                   'الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-logistics-montevideo'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف اللوجستيات',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: logística وفلتر '
                                                       'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                       'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                       'المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-hotel-manager-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف السياحة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de hotel '
                                                        'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                        'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                        'كتابة عن المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-chef-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                       'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الضيافة',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح '
                                               'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                               'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('uruguay', 'uruguay-tour-guide-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف السياحة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: guía de turismo وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-mechanic-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                           'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الحرف',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: mecánico وفلتر بالمدينة، '
                                                   'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                   'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                   'الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-welder-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                         'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الحرف',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: soldador وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-electrician-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                              'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الحرف',
                                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: electricista وفلتر '
                                                      'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                      'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                      'المرتب ودعم تصريح الشغل',
                                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                      'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-sales-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                        'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف المبيعات',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: ventas وفلتر بالمدينة، افتح '
                                                'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-customer-support-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                   'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف خدمة '
                                                            'العملاء',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: atención al '
                                                           'cliente وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                           'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                           'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-construction-worker-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                      'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف '
                                                               'الإنشاءات',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: construcción '
                                                              'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                              'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                              'الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-domestic-worker-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                  'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف العمل '
                                                           'المنزلي',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: trabajadora '
                                                          'doméstica وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                          'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                          'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-researcher-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف البحث',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: investigador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-airline-staff-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف الطيران',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: aeropuerto وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-public-sector-uruguay'): {'url': 'https://www.uruguayconcursa.gub.uy',
                                                'where': 'بوابة Uruguay Concursa الرسمية — بحث وظائف القطاع '
                                                         'العام',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: llamados públicos '
                                                        'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                        'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                        'كتابة عن المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-truck-driver-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف النقل',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: chofer de camión '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-retail-manager-uruguay'): {'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — بحث وظائف التجزئة',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de tienda '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('uruguay', 'uruguay-anii-national-1'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'العلوم الطبيعية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-anii-national-2'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'الهندسة والتقنية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-anii-national-3'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'العلوم الزراعية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-anii-national-4'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'العلوم الطبية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-anii-national-5'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'العلوم الاجتماعية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-anii-national-6'): {'url': 'https://anii.org.uy/formacion/posgrados-nacionales/280/areas-estrategicas/',
                                          'where': 'وكالة ANII الرسمية — منحة ANII للدراسات العليا الوطنية — '
                                                   'الإنسانيات',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                  'nacional واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                  'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                  'الشهادات المترجمة قبل الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-1'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — الطب',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-2'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — الهندسة',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-3'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — العلوم',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-4'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — الحقوق',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-5'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — العلوم الاجتماعية',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-udelar-graduate-6'): {'url': 'https://www.udelar.edu.uy',
                                            'where': 'جامعة الجمهورية Udelar — دراسات عليا Udelar شبه '
                                                     'المجانية — الزراعة',
                                            'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                    'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                    'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                    'المترجمة قبل الإغلاق',
                                            'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                    'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-1'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — الفيزياء',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-2'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — الكيمياء',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-3'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — الرياضيات',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-4'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — '
                                              'البيولوجيا',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-5'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — علوم '
                                              'الأرض',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-pedeciba-6'): {'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'PEDECIBA الرسمي — برنامج PEDECIBA للعلوم الأساسية — '
                                              'المعلوماتية',
                                     'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                             'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج '
                                             'المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                     'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على المصدر '
                                             'قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-1'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — هندسة '
                                               'البرمجيات',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-2'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — إدارة '
                                               'الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-3'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — التصميم',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-4'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — '
                                               'الاتصالات',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-5'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — الهندسة '
                                               'الإلكترونية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ort-merit-6'): {'url': 'https://www.ort.edu.uy',
                                      'where': 'جامعة ORT أوروجواي — منحة جدارة جامعة ORT أوروجواي — العمارة',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-1'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— إدارة الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-2'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— القانون',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-3'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— علم النفس',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-4'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— الهندسة',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-5'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— الاتصالات',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('uruguay', 'uruguay-ucu-merit-6'): {'url': 'https://www.ucu.edu.uy',
                                      'where': 'الجامعة الكاثوليكية UCU — منحة جدارة الجامعة الكاثوليكية UCU '
                                               '— التربية',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'visa-tourist'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                               'where': 'قنصليات بوليفيا الرسمية — الفيزا — فيزا السياحة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط فيزا السياحة كاملة، جهز الورق '
                                       'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                       'واحتفظ بالإيصال',
                               'note': 'رسم السياحة المعلن في القاهرة 50 دولار.'},
 ('bolivia', 'visa-student'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                               'where': 'قنصليات بوليفيا الرسمية — الفيزا — فيزا الطالب',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط فيزا الطالب كاملة، جهز الورق '
                                       'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                       'واحتفظ بالإيصال',
                               'note': 'رسم الطالب المعلن في القاهرة 50 دولار.'},
 ('bolivia', 'visa-objeto-trabajo'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                      'where': 'قنصليات بوليفيا الرسمية — الفيزا — هدف محدد — عمل Objeto '
                                               'Determinado',
                                      'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط هدف محدد — عمل Objeto '
                                              'Determinado كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من '
                                              'القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                      'note': 'رسم عمل الهدف المحدد المعلن في القاهرة 100 دولار.'},
 ('bolivia', 'visa-objeto-transitorio'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                          'where': 'قنصليات بوليفيا الرسمية — الفيزا — عمل مؤقت قصير',
                                          'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط عمل مؤقت قصير كاملة، '
                                                  'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                                  'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                          'note': 'العمل العابر للمهمات القصيرة بس.'},
 ('bolivia', 'visa-multiple-business'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                         'where': 'قنصليات بوليفيا الرسمية — الفيزا — الفيزا المتعددة '
                                                  'للأعمال',
                                         'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الفيزا المتعددة للأعمال '
                                                 'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                 'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                         'note': 'المتعددة سنة دخول متعدد بـ200 دولار معلنة في القاهرة.'},
 ('bolivia', 'visa-volunteer-exchange'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                          'where': 'قنصليات بوليفيا الرسمية — الفيزا — التطوع والتبادل '
                                                   'الأكاديمي',
                                          'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط التطوع والتبادل '
                                                  'الأكاديمي كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من '
                                                  'القناة الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                          'note': 'التطوع والتبادل بدعوة جهة بوليفية رسمية.'},
 ('bolivia', 'visa-family'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                              'where': 'قنصليات بوليفيا الرسمية — الفيزا — هدف محدد — أسرة',
                              'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط هدف محدد — أسرة كاملة، جهز الورق '
                                      'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                      'واحتفظ بالإيصال',
                              'note': 'رسم الأسرة المعلن في القاهرة 100 دولار.'},
 ('bolivia', 'visa-residencia-temporal'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                           'where': 'قنصليات بوليفيا الرسمية — الفيزا — الإقامة المؤقتة',
                                           'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة المؤقتة '
                                                   'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                   'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                           'note': 'المؤقتة سنة قابلة للتجديد بنشاط مثبت.'},
 ('bolivia', 'visa-residencia-permanente'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                             'where': 'قنصليات بوليفيا الرسمية — الفيزا — الإقامة الدائمة',
                                             'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الدائمة '
                                                     'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                     'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                             'note': 'الدائمة بعد إقامة مؤقتة مستمرة ودخل مثبت.'},
 ('bolivia', 'visa-humanitaria'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                   'where': 'قنصليات بوليفيا الرسمية — الفيزا — الفيزا الإنسانية',
                                   'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الفيزا الإنسانية كاملة، جهز '
                                           'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                           'الرسوم الرسمية واحتفظ بالإيصال',
                                   'note': 'الإنسانية لحالات موثقة وبتتقيم فردياً.'},
 ('bolivia', 'visa-citizenship'): {'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                   'where': 'قنصليات بوليفيا الرسمية — الفيزا — الجنسية البوليفية',
                                   'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية البوليفية كاملة، جهز '
                                           'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                           'الرسوم الرسمية واحتفظ بالإيصال',
                                   'note': 'التجنس بعد دائمة واستقرار وبقرار رسمي.'},
 ('bolivia', 'bolivia-mining-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                  'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                           'التعدين',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero de '
                                                          'minas وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-lithium-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                   'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                            'الطاقة',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: litio وفلتر '
                                                           'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                           'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                           'كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-gas-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                               'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الطاقة',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero petrolero '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-nurse-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                        'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الصحة',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: enfermera وفلتر بالمدينة، '
                                                'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-doctor-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                         'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الصحة',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: médico وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-pharmacist-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                             'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الصحة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: farmacéutico وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-school-teacher-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                 'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف التعليم',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-english-teacher-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                  'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                           'التعليم',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor de '
                                                          'inglés وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-university-faculty-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                     'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                              'التعليم',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente '
                                                             'universitario وفلتر بالمدينة، افتح إعلان '
                                                             'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                             'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                             'ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-tour-guide-uyuni'): {'url': 'https://www.mintrabajo.gob.bo',
                                           'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف السياحة',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: guía de turismo وفلتر '
                                                   'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                   'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                   'تصريح الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-hotel-manager-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف السياحة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de hotel '
                                                        'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                        'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                        'كتابة عن المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-chef-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                       'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الضيافة',
                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح '
                                               'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                               'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط يعدك '
                                               'بوظيفة مضمونة'},
 ('bolivia', 'bolivia-civil-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                 'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                          'الإنشاءات',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero civil '
                                                         'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                         'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                         'كتابة عن المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-electrical-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                      'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                               'الطاقة',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                              'eléctrico وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                              'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                              'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-software-developer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                     'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                              'تقنية المعلومات',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: desarrollador '
                                                             'de software وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-data-analyst-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                               'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف تقنية '
                                                        'المعلومات',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: analista de datos '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-accountant-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                             'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف المحاسبة',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: contador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-banking-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                          'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف البنوك',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: banca y finanzas وفلتر '
                                                  'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                  'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                  'تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-logistics-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                            'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف اللوجستيات',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: logística وفلتر '
                                                    'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                    'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                    'تصريح الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-agriculture-engineer-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                       'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                                'الزراعة',
                                                       'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                               'agrónomo وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                               'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                               'بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                               'تصريح الشغل',
                                                       'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                               'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-mechanic-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                           'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الحرف',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: mecánico وفلتر بالمدينة، '
                                                   'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                   'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                   'الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-welder-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                         'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الحرف',
                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: soldador وفلتر بالمدينة، '
                                                 'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                 'الشغل',
                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                 'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-sales-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                        'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف المبيعات',
                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: ventas وفلتر بالمدينة، افتح '
                                                'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-customer-support-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                   'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف خدمة '
                                                            'العملاء',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: atención al '
                                                           'cliente وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                           'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                           'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-construction-worker-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                      'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف '
                                                               'الإنشاءات',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: construcción '
                                                              'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                              'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                              'الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-domestic-worker-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                  'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف العمل '
                                                           'المنزلي',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: trabajadora del '
                                                          'hogar وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                          'الشروط والموعد، وقدم بسيرتك الذاتية بلغة الإعلان '
                                                          'واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-researcher-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                             'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف البحث',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: investigador وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-airline-staff-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                                'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الطيران',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: aerolínea وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-truck-driver-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                               'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف النقل',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: conductor de camión '
                                                       'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                       'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                       'كتابة عن المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-textile-bolivia'): {'url': 'https://www.mintrabajo.gob.bo',
                                          'where': 'وزارة العمل البوليفية الرسمية — بحث وظائف الصناعة',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: industria textil وفلتر '
                                                  'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                  'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                  'تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('bolivia', 'bolivia-umsa-graduate-1'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — الطب',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umsa-graduate-2'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — الهندسة',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umsa-graduate-3'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — العلوم',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umsa-graduate-4'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — الحقوق',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umsa-graduate-5'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — العلوم الاجتماعية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umsa-graduate-6'): {'url': 'https://www.umsa.bo/en/80/-/asset_publisher/EqYqDCs5RT2H/content/programa',
                                          'where': 'جامعة مايور دي سان أندريس UMSA — دراسات عليا جامعة سان '
                                                   'أندريس UMSA — الزراعة',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-1'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — الهندسة',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-2'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — العلوم الزراعية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-3'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — الطب',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-4'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — العلوم والتقنية',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-5'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — الاقتصاد',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-umss-graduate-6'): {'url': 'https://www.umss.edu.bo',
                                          'where': 'جامعة مايور دي سان سيمون UMSS — دراسات عليا جامعة سان '
                                                   'سيمون UMSS — العمارة',
                                          'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado واقرأ '
                                                  'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                  'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                  'الإغلاق',
                                          'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                  'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-1'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — إدارة الأعمال',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-2'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — الهندسة',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-3'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — القانون',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-4'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — علم النفس',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-5'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — الاتصالات',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-ucb-merit-6'): {'url': 'https://www.ucb.edu.bo',
                                      'where': 'الجامعة الكاثوليكية البوليفية UCB — منحة جدارة الجامعة '
                                               'الكاثوليكية UCB — الاقتصاد',
                                      'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط الجنسية '
                                              'والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم املأ '
                                              'نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                      'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                              'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-1'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'دراسات البكالوريوس',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-2'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'دراسات عليا',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-3'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'تبادل أساتذة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-4'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'بحث علمي',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-5'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'مدارس صيفية',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-escala-augm-6'): {'url': 'https://drici.umsa.bo/faq',
                                        'where': 'UMSA — العلاقات الدولية — برنامج ESCALA للتبادل الجامعي — '
                                                 'تبادل إداري',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: ESCALA AUGM movilidad '
                                                'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً '
                                                'لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة قبل '
                                                'الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-1'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — دراسات التنمية',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-2'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — علم الاجتماع',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-3'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — الاقتصاد',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-4'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — البيئة '
                                                    'والليثيوم',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-5'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — السياسات '
                                                    'العامة',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('bolivia', 'bolivia-cides-research-6'): {'url': 'https://www.cides.edu.bo',
                                           'where': 'CIDES-UMSA الرسمي — منح بحث CIDES-UMSA — الدراسات '
                                                    'الحضرية',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas investigación '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'visa-tourist'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                'where': 'إدارة الهجرة الوطنية الباراجوايية — الزيارة والسياحة',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الزيارة والسياحة كاملة، جهز '
                                        'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'أكد فيزا المصريين قنصلياً قبل حجز السفر.'},
 ('paraguay', 'visa-student'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                'where': 'إدارة الهجرة الوطنية الباراجوايية — إقامة الطالب',
                                'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الطالب كاملة، جهز الورق '
                                        'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                        'الرسمية واحتفظ بالإيصال',
                                'note': 'إقامة الطالب بملاءة اقتصادية مثبتة.'},
 ('paraguay', 'visa-residencia-temporal'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                            'where': 'إدارة الهجرة الوطنية الباراجوايية — الإقامة المؤقتة',
                                            'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة المؤقتة '
                                                    'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة '
                                                    'الرسمية بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                            'note': 'المؤقتة سنتين وهي الطريق الأساسي للدائمة.'},
 ('paraguay', 'visa-work-employee'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                      'where': 'إدارة الهجرة الوطنية الباراجوايية — العمل كموظف أو مهني',
                                      'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط العمل كموظف أو مهني كاملة، '
                                              'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                              'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                      'note': 'فئات الملاءة اتحدثت في 2026 وبتشمل النوماد الرقمي.'},
 ('paraguay', 'visa-investor-suace'): {'url': 'https://migraciones.gov.py/wp-content/uploads/2026/06/Residencia_Permanente_por_SUACE_Ley_6984_-_010726.pdf',
                                       'where': 'إدارة الهجرة — مستثمر SUACE — المستثمر SUACE',
                                       'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المستثمر SUACE كاملة، جهز '
                                               'الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                               'الرسوم الرسمية واحتفظ بالإيصال',
                                       'note': 'دائمة مباشرة بشهادة مستثمر SUACE.'},
 ('paraguay', 'visa-investor-pass'): {'url': 'https://migraciones.gov.py/mic-y-migraciones-lanzan-el-paraguay-investor-pass-para-promover-la-residencia-permanente-a-inversionistas-extranjeros/',
                                      'where': 'إدارة الهجرة — Investor Pass — Paraguay Investor Pass',
                                      'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط Paraguay Investor Pass '
                                              'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية '
                                              'بس وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                      'note': 'Investor Pass 2026 بحدود 70 و150 و200 ألف دولار حسب الفئة.'},
 ('paraguay', 'visa-family'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                               'where': 'إدارة الهجرة الوطنية الباراجوايية — إقامة الأسرة',
                               'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة الأسرة كاملة، جهز الورق '
                                       'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم الرسمية '
                                       'واحتفظ بالإيصال',
                               'note': 'إقامة الأسرة مؤقتة وبعدين دائمة في المعاد.'},
 ('paraguay', 'visa-permanent'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                  'where': 'إدارة الهجرة — الدائمة بتغيير الفئة — الإقامة الدائمة العامة',
                                  'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الإقامة الدائمة العامة كاملة، '
                                          'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                          'الرسوم الرسمية واحتفظ بالإيصال',
                                  'note': 'الدائمة بتتقدم في آخر 3 شهور قبل انتهاء المؤقتة.'},
 ('paraguay', 'visa-mercosur'): {'url': 'https://migraciones.gov.py/residencia-permanente-mercosur/',
                                 'where': 'إدارة الهجرة — دائمة ميركوسور — إقامة ميركوسور',
                                 'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط إقامة ميركوسور كاملة، جهز الورق '
                                         'مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع الرسوم '
                                         'الرسمية واحتفظ بالإيصال',
                                 'note': 'ميركوسور لجنسيات الاتفاق بس، مش للمصريين.'},
 ('paraguay', 'visa-rentista'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                 'where': 'إدارة الهجرة الوطنية الباراجوايية — المتقاعد وصاحب الدخل والنوماد',
                                 'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط المتقاعد وصاحب الدخل والنوماد '
                                         'كاملة، جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس '
                                         'وادفع الرسوم الرسمية واحتفظ بالإيصال',
                                 'note': 'فئات 2026 بتشمل المتقاعد والنوماد الرقمي.'},
 ('paraguay', 'visa-citizenship'): {'url': 'https://migraciones.gov.py/residencia-permanente-para-el-cambio-de-categoria-de-residente-temporal/',
                                    'where': 'إدارة الهجرة الوطنية الباراجوايية — الجنسية الباراجوايية',
                                    'fill': 'افتح صفحة المصدر الرسمي، اقرأ شروط الجنسية الباراجوايية كاملة، '
                                            'جهز الورق مترجم ومصدق لو مطلوب، وقدم من القناة الرسمية بس وادفع '
                                            'الرسوم الرسمية واحتفظ بالإيصال',
                                    'note': 'التجنس بعد دائمة واستقرار فعلي.'},
 ('paraguay', 'paraguay-agriculture-engineer-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                          'where': 'بوابة EmpleaPY الرسمية — بحث وظائف '
                                                                   'الزراعة',
                                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                                  'agrónomo وفلتر بالمدينة، افتح إعلان '
                                                                  'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                                  'الذاتية بلغة الإعلان واسأل كتابة عن '
                                                                  'المرتب ودعم تصريح الشغل',
                                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                  'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-livestock-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                               'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الزراعة',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: ganadería وفلتر '
                                                       'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                       'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                       'المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-hydroelectric-engineer-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                            'where': 'بوابة EmpleaPY الرسمية — بحث وظائف '
                                                                     'الطاقة',
                                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: '
                                                                    'ingeniero hidroeléctrico وفلتر '
                                                                    'بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                                    'الشروط والموعد، وقدم بسيرتك الذاتية '
                                                                    'بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                                    'تصريح الشغل',
                                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                    'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-nurse-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                           'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الصحة',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: enfermera وفلتر '
                                                   'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                   'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                   'تصريح الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-doctor-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                            'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الصحة',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: médico وفلتر بالمدينة، '
                                                    'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                    'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                    'الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-pharmacist-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الصحة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: farmacéutico وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-school-teacher-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                    'where': 'بوابة EmpleaPY الرسمية — بحث وظائف التعليم',
                                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente وفلتر '
                                                            'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                            'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                            'كتابة عن المرتب ودعم تصريح الشغل',
                                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                            'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-english-teacher-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                     'where': 'بوابة EmpleaPY الرسمية — بحث وظائف التعليم',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: profesor de '
                                                             'inglés وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-university-faculty-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                        'where': 'بوابة EmpleaPY الرسمية — بحث وظائف التعليم',
                                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: docente '
                                                                'universitario وفلتر بالمدينة، افتح إعلان '
                                                                'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                                'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                                'ودعم تصريح الشغل',
                                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-software-developer-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                        'where': 'بوابة EmpleaPY الرسمية — بحث وظائف تقنية '
                                                                 'المعلومات',
                                                        'fill': 'افتح المصدر الرسمي وابحث بكلمة: '
                                                                'desarrollador de software وفلتر بالمدينة، '
                                                                'افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                                'وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                                'كتابة عن المرتب ودعم تصريح الشغل',
                                                        'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-data-analyst-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                  'where': 'بوابة EmpleaPY الرسمية — بحث وظائف تقنية '
                                                           'المعلومات',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: analista de datos '
                                                          'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-accountant-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                'where': 'بوابة EmpleaPY الرسمية — بحث وظائف المحاسبة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: contador وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-banking-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                             'where': 'بوابة EmpleaPY الرسمية — بحث وظائف البنوك',
                                             'fill': 'افتح المصدر الرسمي وابحث بكلمة: banca y finanzas وفلتر '
                                                     'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                     'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                     'ودعم تصريح الشغل',
                                             'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                     'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-civil-engineer-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                    'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الإنشاءات',
                                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero civil '
                                                            'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                            'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                            'كتابة عن المرتب ودعم تصريح الشغل',
                                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                            'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-electrical-engineer-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                         'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الطاقة',
                                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: ingeniero '
                                                                 'eléctrico وفلتر بالمدينة، افتح إعلان '
                                                                 'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                                 'ودعم تصريح الشغل',
                                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                 'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-logistics-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                               'where': 'بوابة EmpleaPY الرسمية — بحث وظائف اللوجستيات',
                                               'fill': 'افتح المصدر الرسمي وابحث بكلمة: logística وفلتر '
                                                       'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                       'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                       'المرتب ودعم تصريح الشغل',
                                               'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                       'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-hotel-manager-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                   'where': 'بوابة EmpleaPY الرسمية — بحث وظائف السياحة',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de hotel '
                                                           'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                           'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                           'كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-chef-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                          'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الضيافة',
                                          'fill': 'افتح المصدر الرسمي وابحث بكلمة: chef وفلتر بالمدينة، افتح '
                                                  'إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                  'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                          'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                  'يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-tour-guide-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                'where': 'بوابة EmpleaPY الرسمية — بحث وظائف السياحة',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: guía de turismo '
                                                        'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                        'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                        'كتابة عن المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-mechanic-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                              'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الحرف',
                                              'fill': 'افتح المصدر الرسمي وابحث بكلمة: mecánico وفلتر '
                                                      'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                      'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                      'المرتب ودعم تصريح الشغل',
                                              'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                      'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-welder-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                            'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الحرف',
                                            'fill': 'افتح المصدر الرسمي وابحث بكلمة: soldador وفلتر '
                                                    'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم '
                                                    'بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم '
                                                    'تصريح الشغل',
                                            'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                    'يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-electrician-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                 'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الحرف',
                                                 'fill': 'افتح المصدر الرسمي وابحث بكلمة: electricista وفلتر '
                                                         'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                         'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                         'المرتب ودعم تصريح الشغل',
                                                 'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                         'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-sales-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                           'where': 'بوابة EmpleaPY الرسمية — بحث وظائف المبيعات',
                                           'fill': 'افتح المصدر الرسمي وابحث بكلمة: ventas وفلتر بالمدينة، '
                                                   'افتح إعلان الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                   'الذاتية بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                   'الشغل',
                                           'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي وسيط '
                                                   'يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-customer-support-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                      'where': 'بوابة EmpleaPY الرسمية — بحث وظائف خدمة '
                                                               'العملاء',
                                                      'fill': 'افتح المصدر الرسمي وابحث بكلمة: atención al '
                                                              'cliente وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                              'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية '
                                                              'بلغة الإعلان واسأل كتابة عن المرتب ودعم تصريح '
                                                              'الشغل',
                                                      'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                              'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-construction-worker-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                         'where': 'بوابة EmpleaPY الرسمية — بحث وظائف '
                                                                  'الإنشاءات',
                                                         'fill': 'افتح المصدر الرسمي وابحث بكلمة: '
                                                                 'construcción وفلتر بالمدينة، افتح إعلان '
                                                                 'الوظيفة واقرأ الشروط والموعد، وقدم بسيرتك '
                                                                 'الذاتية بلغة الإعلان واسأل كتابة عن المرتب '
                                                                 'ودعم تصريح الشغل',
                                                         'note': 'الراتب والموعد في إعلان الوظيفة نفسه — '
                                                                 'ماتدفعش لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-domestic-worker-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                     'where': 'بوابة EmpleaPY الرسمية — بحث وظائف العمل '
                                                              'المنزلي',
                                                     'fill': 'افتح المصدر الرسمي وابحث بكلمة: trabajadora '
                                                             'doméstica وفلتر بالمدينة، افتح إعلان الوظيفة '
                                                             'واقرأ الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                             'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                     'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                             'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-researcher-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                'where': 'بوابة EmpleaPY الرسمية — بحث وظائف البحث',
                                                'fill': 'افتح المصدر الرسمي وابحث بكلمة: investigador وفلتر '
                                                        'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط والموعد، '
                                                        'وقدم بسيرتك الذاتية بلغة الإعلان واسأل كتابة عن '
                                                        'المرتب ودعم تصريح الشغل',
                                                'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش لأي '
                                                        'وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-airline-staff-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                   'where': 'بوابة EmpleaPY الرسمية — بحث وظائف الطيران',
                                                   'fill': 'افتح المصدر الرسمي وابحث بكلمة: aerolínea وفلتر '
                                                           'بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                           'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                           'كتابة عن المرتب ودعم تصريح الشغل',
                                                   'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                           'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-truck-driver-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                  'where': 'بوابة EmpleaPY الرسمية — بحث وظائف النقل',
                                                  'fill': 'افتح المصدر الرسمي وابحث بكلمة: chofer de camión '
                                                          'وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ الشروط '
                                                          'والموعد، وقدم بسيرتك الذاتية بلغة الإعلان واسأل '
                                                          'كتابة عن المرتب ودعم تصريح الشغل',
                                                  'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                          'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-retail-manager-paraguay'): {'url': 'https://emplea.mtess.gov.py',
                                                    'where': 'بوابة EmpleaPY الرسمية — بحث وظائف التجزئة',
                                                    'fill': 'افتح المصدر الرسمي وابحث بكلمة: gerente de '
                                                            'tienda وفلتر بالمدينة، افتح إعلان الوظيفة واقرأ '
                                                            'الشروط والموعد، وقدم بسيرتك الذاتية بلغة '
                                                            'الإعلان واسأل كتابة عن المرتب ودعم تصريح الشغل',
                                                    'note': 'الراتب والموعد في إعلان الوظيفة نفسه — ماتدفعش '
                                                            'لأي وسيط يعدك بوظيفة مضمونة'},
 ('paraguay', 'paraguay-una-graduate-1'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — الطب',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-una-graduate-2'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — الهندسة',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-una-graduate-3'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — العلوم الزراعية',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-una-graduate-4'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — الحقوق',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-una-graduate-5'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — الاقتصاد',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-una-graduate-6'): {'url': 'https://www.pol.una.py/becasrectorado/',
                                           'where': 'الجامعة الوطنية في أسونسيون UNA — دراسات عليا الجامعة '
                                                    'الوطنية UNA — العلوم الدقيقة',
                                           'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas posgrado '
                                                   'واقرأ شروط الجنسية والتغطية والموعد، قدم طلب القبول '
                                                   'أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع الشهادات '
                                                   'المترجمة قبل الإغلاق',
                                           'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                   'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-1'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — إدارة الأعمال',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-2'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — القانون',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-3'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — علم النفس',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-4'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — الهندسة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-5'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — العلوم الصحية',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-uca-merit-6'): {'url': 'https://www.uca.edu.py',
                                        'where': 'الجامعة الكاثوليكية UCA باراجواي — منحة جدارة الجامعة '
                                                 'الكاثوليكية UCA — الفلسفة',
                                        'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas واقرأ شروط '
                                                'الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو مطلوب، ثم '
                                                'املأ نموذج المنحة وارفع الشهادات المترجمة قبل الإغلاق',
                                        'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية على '
                                                'المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-1'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'العلوم والتقنية',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-2'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'الهندسة',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-3'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'الطب والصحة',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-4'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'التربية',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-5'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'إدارة الأعمال',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-becal-outbound-6'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                             'where': 'برنامج BECAL الرسمي — منح BECAL للدراسة في الخارج — '
                                                      'الزراعة',
                                             'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: BECAL becas واقرأ '
                                                     'شروط الجنسية والتغطية والموعد، قدم طلب القبول أولاً لو '
                                                     'مطلوب، ثم املأ نموذج المنحة وارفع الشهادات المترجمة '
                                                     'قبل الإغلاق',
                                             'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                     'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-1'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — '
                                                       'الهندسة',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-2'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — '
                                                       'تقنية المعلومات',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-3'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — '
                                                       'إدارة الأعمال',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-4'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — '
                                                       'الزراعة',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-5'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — الطب',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-taiwan-paraguay-6'): {'url': 'https://becal.gov.py/v2/postulantes/',
                                              'where': 'BECAL — منح الشركاء — منح تايوان للباراجوايين — '
                                                       'العلوم',
                                              'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas Taiwán '
                                                      'Paraguay واقرأ شروط الجنسية والتغطية والموعد، قدم طلب '
                                                      'القبول أولاً لو مطلوب، ثم املأ نموذج المنحة وارفع '
                                                      'الشهادات المترجمة قبل الإغلاق',
                                              'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                      'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-1'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— العلوم الطبيعية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-2'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— الهندسة والتقنية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-3'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— العلوم الزراعية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-4'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— العلوم الطبية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-5'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— العلوم الاجتماعية',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'},
 ('paraguay', 'paraguay-conacyt-research-6'): {'url': 'https://www.conacyt.gov.py',
                                               'where': 'CONACYT باراجواي الرسمي — دعم بحث CONACYT باراجواي '
                                                        '— البيئة',
                                               'fill': 'افتح صفحة المصدر الرسمي وابحث بكلمة: becas '
                                                       'investigación واقرأ شروط الجنسية والتغطية والموعد، '
                                                       'قدم طلب القبول أولاً لو مطلوب، ثم املأ نموذج المنحة '
                                                       'وارفع الشهادات المترجمة قبل الإغلاق',
                                               'note': 'أكد أهلية جنسيتك ونسبة التغطية وموعد الدورة الحالية '
                                                       'على المصدر قبل تجهيز الورق'}}
REMAINING_GENERIC=[]
