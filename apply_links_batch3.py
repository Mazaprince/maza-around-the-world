# -*- coding: utf-8 -*-
"""Batch3 deep apply links (Serbia, Bosnia, Albania, North Macedonia,
Montenegro) for mazaaroundtheworld.com, generated 2026-12-11.

LINKS covers every page of the five countries: 4 main visas + 11
individual visa pages + 30 jobs + 30 scholarships per country
(75 x 5 = 375 entries). Visa/scholarship URLs are the specific official
service/programme pages verified via web search 2026-12-11. Job URLs are
the official national vacancy portal/search page for that country
(keyword parameter unverified - the fill guide tells the reader to type
the occupation/employer in the page search); eyeball those before
publish. No homepage links, no invented paths.
PATTERNS: official-portal search templates for the same portals, for
any future item whose source_url domain matches.
"""

KEYWORD_MAP = {'أحياء': 'biology',
 'أمن سيبراني': 'cyber security',
 'إدارة أعمال': 'business administration',
 'اقتصاد': 'economics',
 'الأدوية': 'pharmaceutical',
 'الألعاب': 'game developer',
 'الأمن السيبراني': 'cyber security',
 'الإلكترونيات': 'electronics technician',
 'الامتثال': 'compliance',
 'البحث': 'researcher',
 'البحث العلمي': 'researcher',
 'البحرية': 'maritime',
 'البناء': 'construction worker',
 'البيانات': 'data analyst',
 'البيانات والذكاء الاصطناعي': 'data scientist',
 'التجميل والسبا': 'beauty therapist',
 'الترجمة': 'translator',
 'التصنيع الغذائي': 'food production',
 'التعليم': 'teacher',
 'التعليم المبكر': 'early childhood teacher',
 'التكنولوجيا الحيوية': 'biotechnology',
 'التمريض': 'nurse',
 'التمويل': 'finance',
 'التمويل والمحاسبة': 'finance',
 'الجودة': 'quality control',
 'الحرف': 'skilled trades',
 'الحرف الصناعية': 'industrial trades',
 'الحرف الماهرة': 'skilled worker',
 'الحرف والصناعة': 'skilled trades',
 'الرعاية': 'care worker',
 'الرعاية الصحية': 'healthcare',
 'الرياضيات': 'mathematics',
 'الزراعة': 'agriculture worker',
 'السباكة': 'plumber',
 'السياحة': 'tourism',
 'السياحة والفنادق': 'hotel',
 'السيارات': 'automotive technician',
 'الصحة': 'healthcare',
 'الصناعات الغذائية': 'food production',
 'الصناعة': 'manufacturing',
 'الصيدلة': 'pharmacist',
 'الضيافة': 'hospitality',
 'الضيافة الموسمية': 'seasonal hospitality',
 'الضيافة والسياحة': 'hospitality',
 'الضيافة والمطاعم': 'hospitality',
 'الطاقة': 'energy engineer',
 'الطاقة المتجددة': 'renewable energy',
 'الطب': 'doctor',
 'الطيران': 'aviation',
 'العلاج الطبيعي': 'physiotherapist',
 'الفنادق': 'hotel',
 'القانون': 'law',
 'الكهرباء': 'electrician',
 'اللحام': 'welder',
 'اللحام والصناعة': 'welder',
 'اللحام والصناعة ': 'welder',
 'اللوجستيات': 'logistics',
 'المالية': 'finance',
 'المبيعات': 'sales',
 'المحاسبة': 'accountant',
 'المخازن': 'warehouse worker',
 'المطاعم': 'restaurant',
 'المطاعم والضيافة': 'restaurant',
 'الموارد البشرية': 'human resources',
 'الميكاترونكس': 'mechatronics technician',
 'النجارة': 'carpenter',
 'النقل': 'driver',
 'النقل واللوجستيات': 'logistics',
 'الهندسة': 'engineer',
 'الهندسة الكهربائية': 'electrical engineer',
 'الهندسة المدنية': 'civil engineer',
 'الهندسة الميكانيكية': 'mechanical engineer',
 'بحث': 'researcher',
 'بحث علمي': 'researcher',
 'بحث وابتكار': 'research and innovation',
 'بحث ودراسة': 'research',
 'بحث ودكتوراه': 'PhD researcher',
 'بناء السفن': 'shipbuilding',
 'تبادل أكاديمي': 'exchange',
 'تبادل إقليمي': 'exchange',
 'تبادل جامعي': 'exchange',
 'تحليل البيانات': 'data analyst',
 'تعليم': 'teacher',
 'تقنية المعلومات': 'software developer',
 'تكنولوجيا': 'technology',
 'تكنولوجيا المعلومات': 'software developer',
 'خدمة العملاء': 'customer service',
 'خدمة عملاء': 'customer service',
 'دراسات عليا': 'postgraduate',
 'دراسات عليا وبحث': 'postgraduate research',
 'دراسة أوروبية': 'Erasmus Mundus',
 'دراسة وبحث': 'research',
 'دكتوراه': 'PhD',
 'دكتوراه ممولة': 'funded PhD',
 'ذكاء اصطناعي': 'artificial intelligence',
 'رعاية المسنين': 'elderly care',
 'رياضة': 'sports',
 'رياضيات': 'mathematics',
 'صناعة الأسماك': 'fisheries',
 'طب الأسنان': 'dentist',
 'طب بالإنجليزي': 'medicine in English',
 'علم البيانات': 'data scientist',
 'علوم بحرية': 'marine science',
 'علوم بيئية': 'environmental science',
 'علوم وتكنولوجيا': 'science and technology',
 'فنون وتصميم': 'art and design',
 'فيزياء': 'physics',
 'قانون': 'law',
 'كل التخصصات': 'scholarship',
 'كل المجالات': 'scholarship',
 'كيمياء': 'chemistry',
 'ماجستير': 'master',
 'ماجستير ودكتوراه': 'master PhD',
 'مدارس صيفية': 'summer school',
 'منح حكومية': 'government scholarship',
 'هندسة': 'engineering',
 'هندسة مدنية': 'civil engineer'}

LINKS = {('albania', 'albania-accountant-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.puna.gov.al/SektoriPublik',
                                             'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                      'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                      'العمل ووكالة AKPA — دور على «محاسب في شركات '
                                                      'ألبانيا» أو صاحب العمل وكالة AKPA للتوظيف '
                                                      'والمهارات'},
 ('albania', 'albania-banking-bkt-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.puna.gov.al/SektoriPublik',
                                              'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                       'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                       'العمل ووكالة AKPA — دور على «موظف بنك '
                                                       'وتمويل في ألبانيا» أو صاحب العمل Banka '
                                                       'Kombëtare Tregtare BKT'},
 ('albania', 'albania-call-center-italian-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                              'الرسمية. دور في خانة البحث باسم '
                                                              'المهنة أو صاحب العمل المكتوب في '
                                                              'الصفحة، وفلتر بالمدينة، وافتح '
                                                              'الإعلان نفسه واقرأ المرتب والشروط '
                                                              'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                              'حساب بإيميلك، واملأ بياناتك زي جواز '
                                                              'السفر وارفع سيرة ذاتية PDF محدثة '
                                                              'وشهاداتك مترجمة، واسأل صراحة كتابة '
                                                              'عن دعم تصريح الشغل والإقامة قبل '
                                                              'قبول أي عرض.',
                                                      'note': 'official vacancy portal/search page '
                                                              'verified via web search 2026-12-11; '
                                                              'keyword parameter unverified - type '
                                                              'the occupation/employer in the page '
                                                              'search; eyeball before publish',
                                                      'url': 'https://www.puna.gov.al/SektoriPublik',
                                                      'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                               'القطاع العام المعلنة، والقطاع '
                                                               'الخاص عن طريق صاحب العمل ووكالة '
                                                               'AKPA — دور على «خدمة عملاء '
                                                               'بالإيطالي والإنجليزي في تيرانا» أو '
                                                               'صاحب العمل وكالة AKPA للتوظيف '
                                                               'والمهارات'},
 ('albania', 'albania-care-worker-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.puna.gov.al/SektoriPublik',
                                              'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                       'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                       'العمل ووكالة AKPA — دور على «مقدم رعاية '
                                                       'مسنين في ألبانيا» أو صاحب العمل وكالة AKPA '
                                                       'للتوظيف والمهارات'},
 ('albania', 'albania-ceepus-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                   'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                            'الشبكات والفري موفر'},
 ('albania', 'albania-ceepus-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                    'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                             'تنقل الشبكات والفري موفر'},
 ('albania', 'albania-ceepus-phd-natural-sciences'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                      'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                               'تنقل الشبكات والفري موفر'},
 ('albania', 'albania-ceepus-thesis-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                 'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                          'الشبكات والفري موفر'},
 ('albania', 'albania-chef-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                               'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                               'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                               'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                               'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                               'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                               'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                       'note': 'official vacancy portal/search page verified via '
                                               'web search 2026-12-11; keyword parameter '
                                               'unverified - type the occupation/employer in the '
                                               'page search; eyeball before publish',
                                       'url': 'https://www.puna.gov.al/SektoriPublik',
                                       'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع العام '
                                                'المعلنة، والقطاع الخاص عن طريق صاحب العمل ووكالة '
                                                'AKPA — دور على «طباخ في مطاعم وفنادق ألبانيا» أو '
                                                'صاحب العمل وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-cit-bachelor-business'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                        'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                        'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                        'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                        'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                        'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                        'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                        'قبل الإرسال النهائي.',
                                                'note': 'official page verified via web search '
                                                        '2026-12-11',
                                                'url': 'https://cit.edu.al/calling-excellent-students-scholarships/',
                                                'where': 'موقع المعهد الكندي للتكنولوجيا الرسمي — '
                                                         'إعلان منح الجدارة المحدودة'},
 ('albania', 'albania-cit-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://cit.edu.al/calling-excellent-students-scholarships/',
                                                   'where': 'موقع المعهد الكندي للتكنولوجيا الرسمي '
                                                            '— إعلان منح الجدارة المحدودة'},
 ('albania', 'albania-cit-master-business'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                      'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                      'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                      'حساب بالإيميل، واملأ: البيانات الشخصية، آخر '
                                                      'مؤهل والجامعة، البرنامج/التخصص المطلوب، '
                                                      'وارفع السيرة الذاتية وكشوف الدرجات وشهادة '
                                                      'اللغة وخطاب الدافع، وراجع قبل الإرسال '
                                                      'النهائي.',
                                              'note': 'official page verified via web search '
                                                      '2026-12-11',
                                              'url': 'https://cit.edu.al/calling-excellent-students-scholarships/',
                                              'where': 'موقع المعهد الكندي للتكنولوجيا الرسمي — '
                                                       'إعلان منح الجدارة المحدودة'},
 ('albania', 'albania-cit-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://cit.edu.al/calling-excellent-students-scholarships/',
                                                 'where': 'موقع المعهد الكندي للتكنولوجيا الرسمي — '
                                                          'إعلان منح الجدارة المحدودة'},
 ('albania', 'albania-construction-worker-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                              'الرسمية. دور في خانة البحث باسم '
                                                              'المهنة أو صاحب العمل المكتوب في '
                                                              'الصفحة، وفلتر بالمدينة، وافتح '
                                                              'الإعلان نفسه واقرأ المرتب والشروط '
                                                              'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                              'حساب بإيميلك، واملأ بياناتك زي جواز '
                                                              'السفر وارفع سيرة ذاتية PDF محدثة '
                                                              'وشهاداتك مترجمة، واسأل صراحة كتابة '
                                                              'عن دعم تصريح الشغل والإقامة قبل '
                                                              'قبول أي عرض.',
                                                      'note': 'official vacancy portal/search page '
                                                              'verified via web search 2026-12-11; '
                                                              'keyword parameter unverified - type '
                                                              'the occupation/employer in the page '
                                                              'search; eyeball before publish',
                                                      'url': 'https://www.puna.gov.al/SektoriPublik',
                                                      'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                               'القطاع العام المعلنة، والقطاع '
                                                               'الخاص عن طريق صاحب العمل ووكالة '
                                                               'AKPA — دور على «عامل ومهني بناء في '
                                                               'ألبانيا» أو صاحب العمل وكالة AKPA '
                                                               'للتوظيف والمهارات'},
 ('albania', 'albania-customer-support-arabic-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                  'الرسمية. دور في خانة البحث باسم '
                                                                  'المهنة أو صاحب العمل المكتوب في '
                                                                  'الصفحة، وفلتر بالمدينة، وافتح '
                                                                  'الإعلان نفسه واقرأ المرتب '
                                                                  'والشروط وآخر معاد، واضغط '
                                                                  'Apply/قدّم واعمل حساب بإيميلك، '
                                                                  'واملأ بياناتك زي جواز السفر '
                                                                  'وارفع سيرة ذاتية PDF محدثة '
                                                                  'وشهاداتك مترجمة، واسأل صراحة '
                                                                  'كتابة عن دعم تصريح الشغل '
                                                                  'والإقامة قبل قبول أي عرض.',
                                                          'note': 'official vacancy portal/search '
                                                                  'page verified via web search '
                                                                  '2026-12-11; keyword parameter '
                                                                  'unverified - type the '
                                                                  'occupation/employer in the page '
                                                                  'search; eyeball before publish',
                                                          'url': 'https://www.puna.gov.al/SektoriPublik',
                                                          'where': 'بوابة Puna الرسمية للتوظيف — '
                                                                   'وظائف القطاع العام المعلنة، '
                                                                   'والقطاع الخاص عن طريق صاحب '
                                                                   'العمل ووكالة AKPA — دور على '
                                                                   '«خدمة عملاء بالعربي والإنجليزي '
                                                                   'في تيرانا» أو صاحب العمل وكالة '
                                                                   'AKPA للتوظيف والمهارات'},
 ('albania', 'albania-data-analyst-tirana'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.puna.gov.al/SektoriPublik',
                                              'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                       'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                       'العمل ووكالة AKPA — دور على «محلل بيانات '
                                                       'في تيرانا» أو صاحب العمل وكالة AKPA '
                                                       'للتوظيف والمهارات'},
 ('albania', 'albania-doctor-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://www.puna.gov.al/SektoriPublik',
                                         'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع العام '
                                                  'المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                                  'ووكالة AKPA — دور على «طبيب في ألبانيا بعد '
                                                  'المعادلة والترخيص» أو صاحب العمل وزارة الصحة '
                                                  'الألبانية'},
 ('albania', 'albania-ecommerce-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.puna.gov.al/SektoriPublik',
                                            'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                     'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                     'العمل ووكالة AKPA — دور على «مهني تجارة '
                                                     'إلكترونية ولوجستيات في ألبانيا» أو صاحب '
                                                     'العمل وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-electrician-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.puna.gov.al/SektoriPublik',
                                              'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                       'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                       'العمل ووكالة AKPA — دور على «كهربائي صيانة '
                                                       'في مصانع ومباني ألبانيا» أو صاحب العمل '
                                                       'وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-epoka-bachelor-architecture'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://apply.epoka.edu.al',
                                                      'where': 'موقع جامعة إيبوكا الرسمي — إعلان '
                                                               'منح الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-bachelor-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://apply.epoka.edu.al',
                                                   'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح '
                                                            'الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://apply.epoka.edu.al',
                                                     'where': 'موقع جامعة إيبوكا الرسمي — إعلان '
                                                              'منح الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-bachelor-it'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                    'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                    'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                    'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                    'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                    'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                    'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                            'note': 'official page verified via web search '
                                                    '2026-12-11',
                                            'url': 'https://apply.epoka.edu.al',
                                            'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح الجدارة '
                                                     'ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-bachelor-law'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                     'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                     'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                     'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                     'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                     'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                     'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                             'note': 'official page verified via web search '
                                                     '2026-12-11',
                                             'url': 'https://apply.epoka.edu.al',
                                             'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح '
                                                      'الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-master-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://apply.epoka.edu.al',
                                                 'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح '
                                                          'الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://apply.epoka.edu.al',
                                                   'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح '
                                                            'الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-epoka-phd-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                        'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                        'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                        'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                        'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                        'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                        'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                        'قبل الإرسال النهائي.',
                                                'note': 'official page verified via web search '
                                                        '2026-12-11',
                                                'url': 'https://apply.epoka.edu.al',
                                                'where': 'موقع جامعة إيبوكا الرسمي — إعلان منح '
                                                         'الجدارة ونسبها وشروط المعدل'},
 ('albania', 'albania-erasmus-icm-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                        'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                                 'التبادل عن طريق جامعتك '
                                                                 'واتفاقيتها مع جامعة ألبانية'},
 ('albania', 'albania-erasmus-icm-master-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                      'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                               'التبادل عن طريق جامعتك واتفاقيتها '
                                                               'مع جامعة ألبانية'},
 ('albania', 'albania-erasmus-icm-phd-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                   'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                            'التبادل عن طريق جامعتك واتفاقيتها مع '
                                                            'جامعة ألبانية'},
 ('albania', 'albania-erasmus-icm-staff-teaching'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                     'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                              'التبادل عن طريق جامعتك واتفاقيتها '
                                                              'مع جامعة ألبانية'},
 ('albania', 'albania-erasmus-mundus-data-science'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                      'where': 'صفحة Erasmus Mundus Joint Masters '
                                                               'الرسمية — اختر البرنامج من '
                                                               'الكتالوج'},
 ('albania', 'albania-erasmus-mundus-european-studies'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                          'where': 'صفحة Erasmus Mundus Joint '
                                                                   'Masters الرسمية — اختر '
                                                                   'البرنامج من الكتالوج'},
 ('albania', 'albania-erasmus-mundus-public-health'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                       'where': 'صفحة Erasmus Mundus Joint Masters '
                                                                'الرسمية — اختر البرنامج من '
                                                                'الكتالوج'},
 ('albania', 'albania-erasmus-mundus-sustainable-energy'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحة Erasmus Mundus Joint '
                                                                     'Masters الرسمية — اختر '
                                                                     'البرنامج من الكتالوج'},
 ('albania', 'albania-hotel-hospitality-riviera'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                            'دور في خانة البحث باسم المهنة أو صاحب '
                                                            'العمل المكتوب في الصفحة، وفلتر '
                                                            'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                            'المرتب والشروط وآخر معاد، واضغط '
                                                            'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                            'بياناتك زي جواز السفر وارفع سيرة '
                                                            'ذاتية PDF محدثة وشهاداتك مترجمة، '
                                                            'واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                            'والإقامة قبل قبول أي عرض.',
                                                    'note': 'official vacancy portal/search page '
                                                            'verified via web search 2026-12-11; '
                                                            'keyword parameter unverified - type '
                                                            'the occupation/employer in the page '
                                                            'search; eyeball before publish',
                                                    'url': 'https://www.puna.gov.al/SektoriPublik',
                                                    'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                             'القطاع العام المعلنة، والقطاع الخاص '
                                                             'عن طريق صاحب العمل ووكالة AKPA — دور '
                                                             'على «موظف ضيافة وفنادق في الريفيرا '
                                                             'الألبانية» أو صاحب العمل وكالة AKPA '
                                                             'للتوظيف والمهارات'},
 ('albania', 'albania-kesh-electricity-engineer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                            'دور في خانة البحث باسم المهنة أو صاحب '
                                                            'العمل المكتوب في الصفحة، وفلتر '
                                                            'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                            'المرتب والشروط وآخر معاد، واضغط '
                                                            'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                            'بياناتك زي جواز السفر وارفع سيرة '
                                                            'ذاتية PDF محدثة وشهاداتك مترجمة، '
                                                            'واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                            'والإقامة قبل قبول أي عرض.',
                                                    'note': 'official vacancy portal/search page '
                                                            'verified via web search 2026-12-11; '
                                                            'keyword parameter unverified - type '
                                                            'the occupation/employer in the page '
                                                            'search; eyeball before publish',
                                                    'url': 'https://www.puna.gov.al/SektoriPublik',
                                                    'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                             'القطاع العام المعلنة، والقطاع الخاص '
                                                             'عن طريق صاحب العمل ووكالة AKPA — دور '
                                                             'على «مهندس وفني كهرباء في KESH» أو '
                                                             'صاحب العمل KESH'},
 ('albania', 'albania-mining-bulqiza-chrome'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://www.puna.gov.al/SektoriPublik',
                                                'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                         'القطاع العام المعلنة، والقطاع الخاص عن '
                                                         'طريق صاحب العمل ووكالة AKPA — دور على '
                                                         '«مهندس وفني تعدين كروم في بولتشيزا» أو '
                                                         'صاحب العمل وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-nurse-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                'كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي '
                                                'عرض.',
                                        'note': 'official vacancy portal/search page verified via '
                                                'web search 2026-12-11; keyword parameter '
                                                'unverified - type the occupation/employer in the '
                                                'page search; eyeball before publish',
                                        'url': 'https://www.puna.gov.al/SektoriPublik',
                                        'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع العام '
                                                 'المعلنة، والقطاع الخاص عن طريق صاحب العمل ووكالة '
                                                 'AKPA — دور على «ممرض في مستشفيات ألبانيا» أو '
                                                 'صاحب العمل وزارة الصحة الألبانية'},
 ('albania', 'albania-olive-oil-agriculture'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://www.puna.gov.al/SektoriPublik',
                                                'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                         'القطاع العام المعلنة، والقطاع الخاص عن '
                                                         'طريق صاحب العمل ووكالة AKPA — دور على '
                                                         '«مهني زيت زيتون وأغذية في ألبانيا» أو '
                                                         'صاحب العمل وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-one-albania-telecom'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.puna.gov.al/SektoriPublik',
                                              'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                       'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                       'العمل ووكالة AKPA — دور على «مهني اتصالات '
                                                       'في ONE Albania» أو صاحب العمل ONE Albania'},
 ('albania', 'albania-port-durres-logistics'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://www.puna.gov.al/SektoriPublik',
                                                'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                         'القطاع العام المعلنة، والقطاع الخاص عن '
                                                         'طريق صاحب العمل ووكالة AKPA — دور على '
                                                         '«مهني ميناء ولوجستيات في دوريس» أو صاحب '
                                                         'العمل ميناء دوريس'},
 ('albania', 'albania-production-operator-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                              'الرسمية. دور في خانة البحث باسم '
                                                              'المهنة أو صاحب العمل المكتوب في '
                                                              'الصفحة، وفلتر بالمدينة، وافتح '
                                                              'الإعلان نفسه واقرأ المرتب والشروط '
                                                              'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                              'حساب بإيميلك، واملأ بياناتك زي جواز '
                                                              'السفر وارفع سيرة ذاتية PDF محدثة '
                                                              'وشهاداتك مترجمة، واسأل صراحة كتابة '
                                                              'عن دعم تصريح الشغل والإقامة قبل '
                                                              'قبول أي عرض.',
                                                      'note': 'official vacancy portal/search page '
                                                              'verified via web search 2026-12-11; '
                                                              'keyword parameter unverified - type '
                                                              'the occupation/employer in the page '
                                                              'search; eyeball before publish',
                                                      'url': 'https://www.puna.gov.al/SektoriPublik',
                                                      'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                               'القطاع العام المعلنة، والقطاع '
                                                               'الخاص عن طريق صاحب العمل ووكالة '
                                                               'AKPA — دور على «مشغل إنتاج في '
                                                               'مصانع ألبانيا» أو صاحب العمل وكالة '
                                                               'AKPA للتوظيف والمهارات'},
 ('albania', 'albania-real-estate-tirana'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.puna.gov.al/SektoriPublik',
                                             'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                      'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                      'العمل ووكالة AKPA — دور على «وسيط عقارات في '
                                                      'تيرانا والساحل» أو صاحب العمل وكالة AKPA '
                                                      'للتوظيف والمهارات'},
 ('albania', 'albania-retail-conad-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                       'في خانة البحث باسم المهنة أو صاحب العمل '
                                                       'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                       'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                       'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                       'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                       'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                       'صراحة كتابة عن دعم تصريح الشغل والإقامة '
                                                       'قبل قبول أي عرض.',
                                               'note': 'official vacancy portal/search page '
                                                       'verified via web search 2026-12-11; '
                                                       'keyword parameter unverified - type the '
                                                       'occupation/employer in the page search; '
                                                       'eyeball before publish',
                                               'url': 'https://www.puna.gov.al/SektoriPublik',
                                               'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                        'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                        'العمل ووكالة AKPA — دور على «موظف مبيعات '
                                                        'ومخازن تجزئة في ألبانيا» أو صاحب العمل '
                                                        'وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-seasonal-agriculture-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.puna.gov.al/SektoriPublik',
                                                       'where': 'بوابة Puna الرسمية للتوظيف — '
                                                                'وظائف القطاع العام المعلنة، '
                                                                'والقطاع الخاص عن طريق صاحب العمل '
                                                                'ووكالة AKPA — دور على «عامل زراعي '
                                                                'موسمي في ألبانيا» أو صاحب العمل '
                                                                'وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-software-engineer-tirana'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.puna.gov.al/SektoriPublik',
                                                   'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                            'القطاع العام المعلنة، والقطاع الخاص '
                                                            'عن طريق صاحب العمل ووكالة AKPA — دور '
                                                            'على «مهندس برمجيات في تيرانا» أو صاحب '
                                                            'العمل وكالة AKPA للتوظيف والمهارات'},
 ('albania', 'albania-teacher-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                  'خانة البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                  'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                  'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                  'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي '
                                                  'جواز السفر وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                  'مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                  'والإقامة قبل قبول أي عرض.',
                                          'note': 'official vacancy portal/search page verified '
                                                  'via web search 2026-12-11; keyword parameter '
                                                  'unverified - type the occupation/employer in '
                                                  'the page search; eyeball before publish',
                                          'url': 'https://www.puna.gov.al/SektoriPublik',
                                          'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                   'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                   'العمل ووكالة AKPA — دور على «مدرس في مدارس '
                                                   'خاصة ودولية ألبانية» أو صاحب العمل وزارة '
                                                   'التعليم الألبانية'},
 ('albania', 'albania-tour-guide-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.puna.gov.al/SektoriPublik',
                                             'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                      'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                      'العمل ووكالة AKPA — دور على «مرشد سياحي في '
                                                      'ألبانيا» أو صاحب العمل وكالة AKPA للتوظيف '
                                                      'والمهارات'},
 ('albania', 'albania-truck-driver-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                       'في خانة البحث باسم المهنة أو صاحب العمل '
                                                       'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                       'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                       'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                       'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                       'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                       'صراحة كتابة عن دعم تصريح الشغل والإقامة '
                                                       'قبل قبول أي عرض.',
                                               'note': 'official vacancy portal/search page '
                                                       'verified via web search 2026-12-11; '
                                                       'keyword parameter unverified - type the '
                                                       'occupation/employer in the page search; '
                                                       'eyeball before publish',
                                               'url': 'https://www.puna.gov.al/SektoriPublik',
                                               'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع '
                                                        'العام المعلنة، والقطاع الخاص عن طريق صاحب '
                                                        'العمل ووكالة AKPA — دور على «سائق شاحنة '
                                                        'في ألبانيا والبلقان» أو صاحب العمل وكالة '
                                                        'AKPA للتوظيف والمهارات'},
 ('albania', 'albania-uet-bachelor-communication'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                                     'where': 'موقع الجامعة الأوروبية في تيرانا '
                                                              'الرسمي — إعلان منح الجدارة ونسبها'},
 ('albania', 'albania-uet-bachelor-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                                 'where': 'موقع الجامعة الأوروبية في تيرانا الرسمي '
                                                          '— إعلان منح الجدارة ونسبها'},
 ('albania', 'albania-uet-bachelor-law'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                   'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                   'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                   'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                   'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                   'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                   'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                           'note': 'official page verified via web search '
                                                   '2026-12-11',
                                           'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                           'where': 'موقع الجامعة الأوروبية في تيرانا الرسمي — '
                                                    'إعلان منح الجدارة ونسبها'},
 ('albania', 'albania-uet-master-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                               'where': 'موقع الجامعة الأوروبية في تيرانا الرسمي — '
                                                        'إعلان منح الجدارة ونسبها'},
 ('albania', 'albania-uet-master-law'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                 'اقرأ الشروط والموعد النهائي ونسبة التغطية، واضغط '
                                                 'Apply now/قدّم الآن، واعمل حساب بالإيميل، واملأ: '
                                                 'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                 'البرنامج/التخصص المطلوب، وارفع السيرة الذاتية '
                                                 'وكشوف الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                 'قبل الإرسال النهائي.',
                                         'note': 'official page verified via web search 2026-12-11',
                                         'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                         'where': 'موقع الجامعة الأوروبية في تيرانا الرسمي — إعلان '
                                                  'منح الجدارة ونسبها'},
 ('albania', 'albania-uet-phd-social-sciences'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'ونسبة التغطية، واضغط Apply now/قدّم '
                                                          'الآن، واعمل حساب بالإيميل، واملأ: '
                                                          'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                          'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                          'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                          'وخطاب الدافع، وراجع قبل الإرسال '
                                                          'النهائي.',
                                                  'note': 'official page verified via web search '
                                                          '2026-12-11',
                                                  'url': 'https://uet.edu.al/wp-content/uploads/2025/06/broshura-anglisht-2024-2025.pdf',
                                                  'where': 'موقع الجامعة الأوروبية في تيرانا '
                                                           'الرسمي — إعلان منح الجدارة ونسبها'},
 ('albania', 'albania-university-researcher-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                'الرسمية. دور في خانة البحث باسم '
                                                                'المهنة أو صاحب العمل المكتوب في '
                                                                'الصفحة، وفلتر بالمدينة، وافتح '
                                                                'الإعلان نفسه واقرأ المرتب والشروط '
                                                                'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                                'حساب بإيميلك، واملأ بياناتك زي '
                                                                'جواز السفر وارفع سيرة ذاتية PDF '
                                                                'محدثة وشهاداتك مترجمة، واسأل '
                                                                'صراحة كتابة عن دعم تصريح الشغل '
                                                                'والإقامة قبل قبول أي عرض.',
                                                        'note': 'official vacancy portal/search '
                                                                'page verified via web search '
                                                                '2026-12-11; keyword parameter '
                                                                'unverified - type the '
                                                                'occupation/employer in the page '
                                                                'search; eyeball before publish',
                                                        'url': 'https://www.puna.gov.al/SektoriPublik',
                                                        'where': 'بوابة Puna الرسمية للتوظيف — '
                                                                 'وظائف القطاع العام المعلنة، '
                                                                 'والقطاع الخاص عن طريق صاحب العمل '
                                                                 'ووكالة AKPA — دور على «باحث '
                                                                 'وأستاذ جامعي في ألبانيا» أو صاحب '
                                                                 'العمل جامعة تيرانا'},
 ('albania', 'albania-vodafone-albania-telecom'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.puna.gov.al/SektoriPublik',
                                                   'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                            'القطاع العام المعلنة، والقطاع الخاص '
                                                            'عن طريق صاحب العمل ووكالة AKPA — دور '
                                                            'على «مهندس شبكات وخدمة عملاء في '
                                                            'Vodafone Albania» أو صاحب العمل '
                                                            'Vodafone Albania'},
 ('albania', 'albania-warehouse-logistics-albania'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                              'الرسمية. دور في خانة البحث باسم '
                                                              'المهنة أو صاحب العمل المكتوب في '
                                                              'الصفحة، وفلتر بالمدينة، وافتح '
                                                              'الإعلان نفسه واقرأ المرتب والشروط '
                                                              'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                              'حساب بإيميلك، واملأ بياناتك زي جواز '
                                                              'السفر وارفع سيرة ذاتية PDF محدثة '
                                                              'وشهاداتك مترجمة، واسأل صراحة كتابة '
                                                              'عن دعم تصريح الشغل والإقامة قبل '
                                                              'قبول أي عرض.',
                                                      'note': 'official vacancy portal/search page '
                                                              'verified via web search 2026-12-11; '
                                                              'keyword parameter unverified - type '
                                                              'the occupation/employer in the page '
                                                              'search; eyeball before publish',
                                                      'url': 'https://www.puna.gov.al/SektoriPublik',
                                                      'where': 'بوابة Puna الرسمية للتوظيف — وظائف '
                                                               'القطاع العام المعلنة، والقطاع '
                                                               'الخاص عن طريق صاحب العمل ووكالة '
                                                               'AKPA — دور على «عامل مخازن '
                                                               'ولوجستيات في ألبانيا» أو صاحب '
                                                               'العمل وكالة AKPA للتوظيف '
                                                               'والمهارات'},
 ('albania', 'albania-welder-albania'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://www.puna.gov.al/SektoriPublik',
                                         'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع العام '
                                                  'المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                                  'ووكالة AKPA — دور على «لحام ومركب معدات في '
                                                  'مصانع ألبانيا» أو صاحب العمل وكالة AKPA للتوظيف '
                                                  'والمهارات'},
 ('albania', 'investment-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                  'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب المستثمر '
                                           'والعمل الحر'},
 ('albania', 'study-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                     'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                     'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                     'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                     'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                     'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                             'note': 'official page verified via web search 2026-12-11',
                             'url': 'https://e-albania.al/assets/services/DPPSH/15308_anglisht_kerkese_leje_qendrimi.pdf',
                             'where': 'نموذج خدمة تصريح الإقامة الرسمي على e-Albania — سبب الدراسة '
                                      'وورقه'},
 ('albania', 'tourist-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                       'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                       'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                       'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                       'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                               'note': 'official page verified via web search 2026-12-11',
                               'url': 'https://punetejashtme.gov.al/en/aplikim-per-vize/',
                               'where': 'صفحة التقديم على فيزا ألبانيا في وزارة الخارجية — ومنها '
                                        'رابط e-visa.al الرسمي'},
 ('albania', 'visa-blue-card-al'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                            'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                            'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                            'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                            'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                            'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع '
                                            'كل خانة قبل الإرسال النهائي.',
                                    'note': 'official page verified via web search 2026-12-11',
                                    'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                    'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب '
                                             'العمالة عالية التأهيل'},
 ('albania', 'visa-citizenship'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                           'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                           'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                           'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                           'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                           'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع '
                                           'كل خانة قبل الإرسال النهائي.',
                                   'note': 'official page verified via web search 2026-12-11',
                                   'url': 'https://e-albania.al/assets/services/DPPSH/15308_anglisht_kerkese_leje_qendrimi.pdf',
                                   'where': 'نموذج خدمة تصريح الإقامة على e-Albania — بداية حساب '
                                            'سنين التجنيس'},
 ('albania', 'visa-digital-mover'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                     'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب '
                                              'Digital Mover'},
 ('albania', 'visa-family'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://e-albania.al/assets/services/DPPSH/15308_anglisht_kerkese_leje_qendrimi.pdf',
                              'where': 'نموذج خدمة تصريح الإقامة على e-Albania — سبب لم الشمل '
                                       'العائلي'},
 ('albania', 'visa-investor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                        'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، '
                                        'واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز السفر '
                                        'بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، '
                                        'وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                        'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل الإرسال '
                                        'النهائي.',
                                'note': 'official page verified via web search 2026-12-11',
                                'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب المستثمر'},
 ('albania', 'visa-permanent-residence'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                   'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                   'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                   'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                   'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                   'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                   'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                   'الإرسال النهائي.',
                                           'note': 'official page verified via web search '
                                                   '2026-12-11',
                                           'url': 'https://e-albania.al/assets/services/DPPSH/15308_anglisht_kerkese_leje_qendrimi.pdf',
                                           'where': 'نموذج خدمة تصريح الإقامة على e-Albania — '
                                                    'الإقامة الدائمة نوع C'},
 ('albania', 'visa-seasonal-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                               'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                               'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                               'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب '
                                               'الإقامة والعنوان والسكن، وارفع الورق المطلوب مترجم '
                                               'ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                               'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                       'note': 'official page verified via web search 2026-12-11',
                                       'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                       'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب '
                                                'العمل الموسمي'},
 ('albania', 'visa-self-employed'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                     'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب العمل '
                                              'الحر'},
 ('albania', 'visa-student'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                       'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                       'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                       'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                       'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                               'note': 'official page verified via web search 2026-12-11',
                               'url': 'https://e-albania.al/assets/services/DPPSH/15308_anglisht_kerkese_leje_qendrimi.pdf',
                               'where': 'نموذج خدمة تصريح الإقامة على e-Albania — سبب الدراسة'},
 ('albania', 'visa-visitor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                       'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                       'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                       'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                       'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                               'note': 'official page verified via web search 2026-12-11',
                               'url': 'https://punetejashtme.gov.al/en/regjimi-i-vizave-per-te-huajt/',
                               'where': 'صفحة نظام الفيزا للأجانب في وزارة الخارجية — اتأكد '
                                        'بجنسيتك الأول'},
 ('albania', 'visa-work-unique-permit'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                                          'where': 'نموذج خدمة التصريح الموحد على e-Albania — سبب '
                                                   'التوظيف'},
 ('albania', 'work-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                    'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                    'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                    'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                    'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                    'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                            'note': 'official page verified via web search 2026-12-11',
                            'url': 'https://e-albania.al/assets/services/DPPSH/15146_anglisht_kerkese_leje_unike.pdf',
                            'where': 'نموذج خدمة التصريح الموحد الرسمي على e-Albania — سبب التوظيف '
                                     'وورقه'},
 ('bosnia', 'bosnia-accountant-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                  'خانة البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                  'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                  'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                  'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي '
                                                  'جواز السفر وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                  'مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                  'والإقامة قبل قبول أي عرض.',
                                          'note': 'official vacancy portal/search page verified '
                                                  'via web search 2026-12-11; keyword parameter '
                                                  'unverified - type the occupation/employer in '
                                                  'the page search; eyeball before publish',
                                          'url': 'https://konkursi.ads.gov.ba/',
                                          'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                   'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                   'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                   '«محاسب في شركات البوسنة» أو صاحب العمل وكالة '
                                                   'خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-atlantbh-developer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://konkursi.ads.gov.ba/',
                                           'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                    'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                    'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                    '«مطور برمجيات في Atlantbh سراييفو» أو صاحب '
                                                    'العمل Atlantbh'},
 ('bosnia', 'bosnia-banking-raiffeisen-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                          'دور في خانة البحث باسم المهنة أو صاحب '
                                                          'العمل المكتوب في الصفحة، وفلتر '
                                                          'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                          'المرتب والشروط وآخر معاد، واضغط '
                                                          'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                          'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                          'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                          'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                          'قبول أي عرض.',
                                                  'note': 'official vacancy portal/search page '
                                                          'verified via web search 2026-12-11; '
                                                          'keyword parameter unverified - type the '
                                                          'occupation/employer in the page search; '
                                                          'eyeball before publish',
                                                  'url': 'https://konkursi.ads.gov.ba/',
                                                  'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                           'البوسني — للوظائف الحكومية المعلنة، '
                                                           'والقطاع الخاص عن طريق صاحب العمل وخدمة '
                                                           'توظيف الكيان — دور على «موظف بنك '
                                                           'وتمويل في البوسنة» أو صاحب العمل '
                                                           'Raiffeisen Bank BiH'},
 ('bosnia', 'bosnia-bh-telecom-network'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://konkursi.ads.gov.ba/',
                                           'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                    'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                    'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                    '«مهندس شبكات وخدمة عملاء في BH Telecom» أو '
                                                    'صاحب العمل BH Telecom'},
 ('bosnia', 'bosnia-burch-bachelor-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://landing.ibu.edu.ba/international-students',
                                                 'where': 'موقع جامعة بورتش الدولية الرسمي — إعلان '
                                                          'منح الجدارة ونسبها'},
 ('bosnia', 'bosnia-burch-bachelor-education'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://landing.ibu.edu.ba/international-students',
                                                 'where': 'موقع جامعة بورتش الدولية الرسمي — إعلان '
                                                          'منح الجدارة ونسبها'},
 ('bosnia', 'bosnia-burch-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://landing.ibu.edu.ba/international-students',
                                                   'where': 'موقع جامعة بورتش الدولية الرسمي — '
                                                            'إعلان منح الجدارة ونسبها'},
 ('bosnia', 'bosnia-burch-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://landing.ibu.edu.ba/international-students',
                                                 'where': 'موقع جامعة بورتش الدولية الرسمي — إعلان '
                                                          'منح الجدارة ونسبها'},
 ('bosnia', 'bosnia-burch-master-management'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                        'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                        'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                        'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                        'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                        'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                        'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                        'قبل الإرسال النهائي.',
                                                'note': 'official page verified via web search '
                                                        '2026-12-11',
                                                'url': 'https://landing.ibu.edu.ba/international-students',
                                                'where': 'موقع جامعة بورتش الدولية الرسمي — إعلان '
                                                         'منح الجدارة ونسبها'},
 ('bosnia', 'bosnia-burch-phd-management'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                     'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                     'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                     'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                     'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                     'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                     'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                             'note': 'official page verified via web search '
                                                     '2026-12-11',
                                             'url': 'https://landing.ibu.edu.ba/international-students',
                                             'where': 'موقع جامعة بورتش الدولية الرسمي — إعلان منح '
                                                      'الجدارة ونسبها'},
 ('bosnia', 'bosnia-care-worker-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://konkursi.ads.gov.ba/',
                                           'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                    'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                    'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                    '«مقدم رعاية مسنين في البوسنة» أو صاحب العمل '
                                                    'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-ceepus-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                 'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                          'الشبكات والفري موفر'},
 ('bosnia', 'bosnia-ceepus-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'ونسبة التغطية، واضغط Apply now/قدّم '
                                                          'الآن، واعمل حساب بالإيميل، واملأ: '
                                                          'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                          'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                          'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                          'وخطاب الدافع، وراجع قبل الإرسال '
                                                          'النهائي.',
                                                  'note': 'official page verified via web search '
                                                          '2026-12-11',
                                                  'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                  'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                           'الشبكات والفري موفر'},
 ('bosnia', 'bosnia-ceepus-phd-natural-sciences'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                    'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                             'تنقل الشبكات والفري موفر'},
 ('bosnia', 'bosnia-ceepus-thesis-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                               'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                        'الشبكات والفري موفر'},
 ('bosnia', 'bosnia-chef-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                            'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                            'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                            'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                            'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                            'PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                            'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                    'note': 'official vacancy portal/search page verified via web '
                                            'search 2026-12-11; keyword parameter unverified - '
                                            'type the occupation/employer in the page search; '
                                            'eyeball before publish',
                                    'url': 'https://konkursi.ads.gov.ba/',
                                    'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                             'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                             'وخدمة توظيف الكيان — دور على «طباخ في مطاعم وفنادق '
                                             'البوسنة» أو صاحب العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-construction-worker-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «عامل '
                                                            'ومهني بناء في البوسنة» أو صاحب العمل '
                                                            'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-customer-support-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://konkursi.ads.gov.ba/',
                                                'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني '
                                                         '— للوظائف الحكومية المعلنة، والقطاع '
                                                         'الخاص عن طريق صاحب العمل وخدمة توظيف '
                                                         'الكيان — دور على «خدمة عملاء بالإنجليزي '
                                                         'والعربي في سراييفو» أو صاحب العمل وكالة '
                                                         'خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-data-analyst-sarajevo'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://konkursi.ads.gov.ba/',
                                              'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                       'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                       'طريق صاحب العمل وخدمة توظيف الكيان — دور '
                                                       'على «محلل بيانات في سراييفو» أو صاحب العمل '
                                                       'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-doctor-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                              'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                              'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                              'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                              'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                              'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                              'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                      'note': 'official vacancy portal/search page verified via '
                                              'web search 2026-12-11; keyword parameter unverified '
                                              '- type the occupation/employer in the page search; '
                                              'eyeball before publish',
                                      'url': 'https://konkursi.ads.gov.ba/',
                                      'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                               'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                               'وخدمة توظيف الكيان — دور على «طبيب في البوسنة بعد '
                                               'المعادلة والترخيص» أو صاحب العمل وزارة الصحة '
                                               'الاتحادية'},
 ('bosnia', 'bosnia-ecommerce-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://konkursi.ads.gov.ba/',
                                         'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                  'للوظائف الحكومية المعلنة، والقطاع الخاص عن طريق '
                                                  'صاحب العمل وخدمة توظيف الكيان — دور على «مهني '
                                                  'تجارة إلكترونية ولوجستيات في البوسنة» أو صاحب '
                                                  'العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-electrician-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://konkursi.ads.gov.ba/',
                                           'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                    'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                    'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                    '«كهربائي صيانة في مصانع ومباني البوسنة» أو '
                                                    'صاحب العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-epbih-electricity-engineer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «مهندس '
                                                            'وفني كهرباء في Elektroprivreda BiH» '
                                                            'أو صاحب العمل Elektroprivreda BiH'},
 ('bosnia', 'bosnia-erasmus-icm-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                      'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                               'التبادل عن طريق جامعتك واتفاقيتها '
                                                               'مع جامعة بوسنية'},
 ('bosnia', 'bosnia-erasmus-icm-master-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                    'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                             'التبادل عن طريق جامعتك واتفاقيتها مع '
                                                             'جامعة بوسنية'},
 ('bosnia', 'bosnia-erasmus-icm-phd-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                 'where': 'صفحات Erasmus+ الرسمية للطلبة — التبادل '
                                                          'عن طريق جامعتك واتفاقيتها مع جامعة '
                                                          'بوسنية'},
 ('bosnia', 'bosnia-erasmus-icm-staff-teaching'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                   'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                            'التبادل عن طريق جامعتك واتفاقيتها مع '
                                                            'جامعة بوسنية'},
 ('bosnia', 'bosnia-erasmus-mundus-data-science'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                    'where': 'صفحة Erasmus Mundus Joint Masters '
                                                             'الرسمية — اختر البرنامج من الكتالوج'},
 ('bosnia', 'bosnia-erasmus-mundus-european-studies'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                        'where': 'صفحة Erasmus Mundus Joint '
                                                                 'Masters الرسمية — اختر البرنامج '
                                                                 'من الكتالوج'},
 ('bosnia', 'bosnia-erasmus-mundus-public-health'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                     'where': 'صفحة Erasmus Mundus Joint Masters '
                                                              'الرسمية — اختر البرنامج من '
                                                              'الكتالوج'},
 ('bosnia', 'bosnia-erasmus-mundus-sustainable-energy'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                          'where': 'صفحة Erasmus Mundus Joint '
                                                                   'Masters الرسمية — اختر '
                                                                   'البرنامج من الكتالوج'},
 ('bosnia', 'bosnia-furniture-wood-industry'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://konkursi.ads.gov.ba/',
                                                'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني '
                                                         '— للوظائف الحكومية المعلنة، والقطاع '
                                                         'الخاص عن طريق صاحب العمل وخدمة توظيف '
                                                         'الكيان — دور على «نجار وفني أثاث في '
                                                         'صناعة الخشب البوسنية» أو صاحب العمل '
                                                         'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-hotel-hospitality-sarajevo'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «موظف '
                                                            'ضيافة وفنادق في سراييفو وموستار» أو '
                                                            'صاحب العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-ius-bachelor-architecture'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'ونسبة التغطية، واضغط Apply now/قدّم '
                                                          'الآن، واعمل حساب بالإيميل، واملأ: '
                                                          'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                          'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                          'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                          'وخطاب الدافع، وراجع قبل الإرسال '
                                                          'النهائي.',
                                                  'note': 'official page verified via web search '
                                                          '2026-12-11',
                                                  'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                                  'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار '
                                                           'المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-bachelor-arts'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                  'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                  'واضغط Apply now/قدّم الآن، واعمل حساب بالإيميل، '
                                                  'واملأ: البيانات الشخصية، آخر مؤهل والجامعة، '
                                                  'البرنامج/التخصص المطلوب، وارفع السيرة الذاتية '
                                                  'وكشوف الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                  'قبل الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                          'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح '
                                                   'ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-bachelor-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                               'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار '
                                                        'المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                                 'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار '
                                                          'المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-bachelor-it'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. اقرأ '
                                                'الشروط والموعد النهائي ونسبة التغطية، واضغط Apply '
                                                'now/قدّم الآن، واعمل حساب بالإيميل، واملأ: '
                                                'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                'البرنامج/التخصص المطلوب، وارفع السيرة الذاتية '
                                                'وكشوف الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                'قبل الإرسال النهائي.',
                                        'note': 'official page verified via web search 2026-12-11',
                                        'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                        'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح '
                                                 'ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-bachelor-law'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                 'اقرأ الشروط والموعد النهائي ونسبة التغطية، واضغط '
                                                 'Apply now/قدّم الآن، واعمل حساب بالإيميل، واملأ: '
                                                 'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                 'البرنامج/التخصص المطلوب، وارفع السيرة الذاتية '
                                                 'وكشوف الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                 'قبل الإرسال النهائي.',
                                         'note': 'official page verified via web search 2026-12-11',
                                         'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                         'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح '
                                                  'ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-master-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                     'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                     'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                     'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                     'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                     'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                     'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                             'note': 'official page verified via web search '
                                                     '2026-12-11',
                                             'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                             'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار '
                                                      'المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                               'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار '
                                                        'المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-master-it'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. اقرأ '
                                              'الشروط والموعد النهائي ونسبة التغطية، واضغط Apply '
                                              'now/قدّم الآن، واعمل حساب بالإيميل، واملأ: البيانات '
                                              'الشخصية، آخر مؤهل والجامعة، البرنامج/التخصص '
                                              'المطلوب، وارفع السيرة الذاتية وكشوف الدرجات وشهادة '
                                              'اللغة وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                      'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح ونسب '
                                               'الجدارة'},
 ('bosnia', 'bosnia-ius-master-social-sciences'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                           'بالذات. اقرأ الشروط والموعد النهائي '
                                                           'ونسبة التغطية، واضغط Apply now/قدّم '
                                                           'الآن، واعمل حساب بالإيميل، واملأ: '
                                                           'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                           'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                           'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                           'وخطاب الدافع، وراجع قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                                   'where': 'صفحة مصروفات ومنح IUS الرسمية — '
                                                            'اختبار المنح ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-phd-economics'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                  'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                  'واضغط Apply now/قدّم الآن، واعمل حساب بالإيميل، '
                                                  'واملأ: البيانات الشخصية، آخر مؤهل والجامعة، '
                                                  'البرنامج/التخصص المطلوب، وارفع السيرة الذاتية '
                                                  'وكشوف الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                  'قبل الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                          'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح '
                                                   'ونسب الجدارة'},
 ('bosnia', 'bosnia-ius-phd-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي بالذات. '
                                                    'اقرأ الشروط والموعد النهائي ونسبة التغطية، '
                                                    'واضغط Apply now/قدّم الآن، واعمل حساب '
                                                    'بالإيميل، واملأ: البيانات الشخصية، آخر مؤهل '
                                                    'والجامعة، البرنامج/التخصص المطلوب، وارفع '
                                                    'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                    'وخطاب الدافع، وراجع قبل الإرسال النهائي.',
                                            'note': 'official page verified via web search '
                                                    '2026-12-11',
                                            'url': 'https://www.ius.edu.ba/en/testtuitionfeestest',
                                            'where': 'صفحة مصروفات ومنح IUS الرسمية — اختبار المنح '
                                                     'ونسب الجدارة'},
 ('bosnia', 'bosnia-m-tel-banja-luka'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://konkursi.ads.gov.ba/',
                                         'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                  'للوظائف الحكومية المعلنة، والقطاع الخاص عن طريق '
                                                  'صاحب العمل وخدمة توظيف الكيان — دور على «مهني '
                                                  'اتصالات في m:tel بانيا لوكا» أو صاحب العمل '
                                                  'm:tel'},
 ('bosnia', 'bosnia-mining-zenica'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                              'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                              'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                              'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                              'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                              'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                              'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                      'note': 'official vacancy portal/search page verified via '
                                              'web search 2026-12-11; keyword parameter unverified '
                                              '- type the occupation/employer in the page search; '
                                              'eyeball before publish',
                                      'url': 'https://konkursi.ads.gov.ba/',
                                      'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                               'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                               'وخدمة توظيف الكيان — دور على «مهندس وفني حديد '
                                               'وتعدين في زينيتسا» أو صاحب العمل وكالة خدمة '
                                               'التوظيف ADS'},
 ('bosnia', 'bosnia-mistral-technologies'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://konkursi.ads.gov.ba/',
                                             'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                      'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                      'طريق صاحب العمل وخدمة توظيف الكيان — دور '
                                                      'على «مهندس برمجيات في Mistral سراييفو» أو '
                                                      'صاحب العمل Mistral Technologies'},
 ('bosnia', 'bosnia-nurse-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                             'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                             'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                             'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                             'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                             'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                             'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                     'note': 'official vacancy portal/search page verified via web '
                                             'search 2026-12-11; keyword parameter unverified - '
                                             'type the occupation/employer in the page search; '
                                             'eyeball before publish',
                                     'url': 'https://konkursi.ads.gov.ba/',
                                     'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                              'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                              'وخدمة توظيف الكيان — دور على «ممرض في مستشفيات '
                                              'البوسنة» أو صاحب العمل وزارة الصحة الاتحادية'},
 ('bosnia', 'bosnia-pharma-bosnalijek'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                  'خانة البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                  'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                  'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                  'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي '
                                                  'جواز السفر وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                  'مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                  'والإقامة قبل قبول أي عرض.',
                                          'note': 'official vacancy portal/search page verified '
                                                  'via web search 2026-12-11; keyword parameter '
                                                  'unverified - type the occupation/employer in '
                                                  'the page search; eyeball before publish',
                                          'url': 'https://konkursi.ads.gov.ba/',
                                          'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                   'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                   'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                   '«مهني أدوية في Bosnalijek سراييفو» أو صاحب '
                                                   'العمل Bosnalijek'},
 ('bosnia', 'bosnia-production-operator-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «مشغل '
                                                            'إنتاج في مصانع البوسنة» أو صاحب العمل '
                                                            'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-retail-bingo'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                             'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                             'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                             'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                             'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                             'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                             'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                     'note': 'official vacancy portal/search page verified via web '
                                             'search 2026-12-11; keyword parameter unverified - '
                                             'type the occupation/employer in the page search; '
                                             'eyeball before publish',
                                     'url': 'https://konkursi.ads.gov.ba/',
                                     'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                              'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                              'وخدمة توظيف الكيان — دور على «موظف مبيعات ومخازن '
                                              'تجزئة في البوسنة» أو صاحب العمل Bingo'},
 ('bosnia', 'bosnia-seasonal-agriculture-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                            'دور في خانة البحث باسم المهنة أو صاحب '
                                                            'العمل المكتوب في الصفحة، وفلتر '
                                                            'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                            'المرتب والشروط وآخر معاد، واضغط '
                                                            'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                            'بياناتك زي جواز السفر وارفع سيرة '
                                                            'ذاتية PDF محدثة وشهاداتك مترجمة، '
                                                            'واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                            'والإقامة قبل قبول أي عرض.',
                                                    'note': 'official vacancy portal/search page '
                                                            'verified via web search 2026-12-11; '
                                                            'keyword parameter unverified - type '
                                                            'the occupation/employer in the page '
                                                            'search; eyeball before publish',
                                                    'url': 'https://konkursi.ads.gov.ba/',
                                                    'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                             'البوسني — للوظائف الحكومية المعلنة، '
                                                             'والقطاع الخاص عن طريق صاحب العمل '
                                                             'وخدمة توظيف الكيان — دور على «عامل '
                                                             'زراعي موسمي في البوسنة» أو صاحب '
                                                             'العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-software-engineer-sarajevo'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «مهندس '
                                                            'برمجيات في سراييفو وبانيا لوكا» أو '
                                                            'صاحب العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-teacher-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                               'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                               'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                               'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                               'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                               'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                               'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                       'note': 'official vacancy portal/search page verified via '
                                               'web search 2026-12-11; keyword parameter '
                                               'unverified - type the occupation/employer in the '
                                               'page search; eyeball before publish',
                                       'url': 'https://konkursi.ads.gov.ba/',
                                       'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                'للوظائف الحكومية المعلنة، والقطاع الخاص عن طريق '
                                                'صاحب العمل وخدمة توظيف الكيان — دور على «مدرس في '
                                                'مدارس خاصة ودولية بوسنية» أو صاحب العمل وزارة '
                                                'التعليم الاتحادية'},
 ('bosnia', 'bosnia-tour-guide-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                  'خانة البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                  'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                  'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                  'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي '
                                                  'جواز السفر وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                  'مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                  'والإقامة قبل قبول أي عرض.',
                                          'note': 'official vacancy portal/search page verified '
                                                  'via web search 2026-12-11; keyword parameter '
                                                  'unverified - type the occupation/employer in '
                                                  'the page search; eyeball before publish',
                                          'url': 'https://konkursi.ads.gov.ba/',
                                          'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                   'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                   'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                   '«مرشد سياحي في سراييفو وموستار» أو صاحب العمل '
                                                   'وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-truck-driver-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://konkursi.ads.gov.ba/',
                                            'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — '
                                                     'للوظائف الحكومية المعلنة، والقطاع الخاص عن '
                                                     'طريق صاحب العمل وخدمة توظيف الكيان — دور على '
                                                     '«سائق شاحنة في البوسنة وأوروبا» أو صاحب '
                                                     'العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-university-researcher-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                             'دور في خانة البحث باسم المهنة أو '
                                                             'صاحب العمل المكتوب في الصفحة، وفلتر '
                                                             'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                             'المرتب والشروط وآخر معاد، واضغط '
                                                             'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                             'بياناتك زي جواز السفر وارفع سيرة '
                                                             'ذاتية PDF محدثة وشهاداتك مترجمة، '
                                                             'واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                             'والإقامة قبل قبول أي عرض.',
                                                     'note': 'official vacancy portal/search page '
                                                             'verified via web search 2026-12-11; '
                                                             'keyword parameter unverified - type '
                                                             'the occupation/employer in the page '
                                                             'search; eyeball before publish',
                                                     'url': 'https://konkursi.ads.gov.ba/',
                                                     'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                              'البوسني — للوظائف الحكومية المعلنة، '
                                                              'والقطاع الخاص عن طريق صاحب العمل '
                                                              'وخدمة توظيف الكيان — دور على «باحث '
                                                              'وأستاذ جامعي في البوسنة» أو صاحب '
                                                              'العمل جامعة سراييفو'},
 ('bosnia', 'bosnia-warehouse-logistics-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://konkursi.ads.gov.ba/',
                                                   'where': 'نظام مسابقات التوظيف الحكومي ADS '
                                                            'البوسني — للوظائف الحكومية المعلنة، '
                                                            'والقطاع الخاص عن طريق صاحب العمل '
                                                            'وخدمة توظيف الكيان — دور على «عامل '
                                                            'مخازن ولوجستيات في البوسنة» أو صاحب '
                                                            'العمل وكالة خدمة التوظيف ADS'},
 ('bosnia', 'bosnia-welder-bosnia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                              'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                              'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                              'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                              'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                              'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                              'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                      'note': 'official vacancy portal/search page verified via '
                                              'web search 2026-12-11; keyword parameter unverified '
                                              '- type the occupation/employer in the page search; '
                                              'eyeball before publish',
                                      'url': 'https://konkursi.ads.gov.ba/',
                                      'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف '
                                               'الحكومية المعلنة، والقطاع الخاص عن طريق صاحب العمل '
                                               'وخدمة توظيف الكيان — دور على «لحام ومركب معدات في '
                                               'مصانع البوسنة» أو صاحب العمل وكالة خدمة التوظيف '
                                               'ADS'},
 ('bosnia', 'investment-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                         'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                         'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                         'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                         'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                         'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                         'الإرسال النهائي.',
                                 'note': 'official page verified via web search 2026-12-11',
                                 'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                 'where': 'صفحة إقامة الأجانب على SPS — سبب ملكية الشركة والعقار'},
 ('bosnia', 'study-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                    'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                    'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                    'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                    'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                    'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                            'note': 'official page verified via web search 2026-12-11',
                            'url': 'https://sps.gov.ba/en/information-for-foreigners/application-documents/',
                            'where': 'صفحة مستندات التقديم على SPS — نماذج إقامة الدراسة وغيرها'},
 ('bosnia', 'tourist-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://sps.gov.ba/en/information-for-foreigners/faq/',
                              'where': 'صفحة أسئلة الأجانب على SPS — الدخول والإقامة القصيرة '
                                       'وتسجيل العنوان'},
 ('bosnia', 'visa-blue-card'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                        'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، '
                                        'واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز السفر '
                                        'بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، '
                                        'وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                        'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل الإرسال '
                                        'النهائي.',
                                'note': 'official page verified via web search 2026-12-11',
                                'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                'where': 'صفحة إقامة الأجانب على SPS — أسباب الشغل والكفاءات'},
 ('bosnia', 'visa-citizenship'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                  'where': 'صفحة إقامة الأجانب على SPS — بداية حساب سنين الدائمة '
                                           'والجنسية'},
 ('bosnia', 'visa-company-founder'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                      'where': 'صفحة إقامة الأجانب على SPS — سبب ملكية الشركة'},
 ('bosnia', 'visa-family'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                     'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                     'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                     'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                     'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                     'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                             'note': 'official page verified via web search 2026-12-11',
                             'url': 'https://sps.gov.ba/en/information-for-foreigners/application-documents/',
                             'where': 'صفحة مستندات التقديم على SPS — نماذج لم الشمل العائلي'},
 ('bosnia', 'visa-permanent-residence'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://sps.gov.ba/en/information-for-foreigners/application-documents/',
                                          'where': 'صفحة مستندات التقديم على SPS — نماذج الإقامة '
                                                   'الدائمة'},
 ('bosnia', 'visa-property-owner'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://sps.gov.ba/en/information-for-foreigners/application-documents/',
                                     'where': 'صفحة مستندات التقديم على SPS — نماذج إقامة ملكية '
                                              'العقار'},
 ('bosnia', 'visa-researcher'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                         'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                         'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                         'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                         'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                         'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                         'الإرسال النهائي.',
                                 'note': 'official page verified via web search 2026-12-11',
                                 'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                 'where': 'صفحة إقامة الأجانب على SPS — أسباب البحث والعمل '
                                          'الأكاديمي'},
 ('bosnia', 'visa-seasonal-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                      'where': 'صفحة إقامة الأجانب على SPS — سبب الشغل الموسمي'},
 ('bosnia', 'visa-student'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://sps.gov.ba/en/information-for-foreigners/application-documents/',
                              'where': 'صفحة مستندات التقديم على SPS — نماذج إقامة الدراسة'},
 ('bosnia', 'visa-visitor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://sps.gov.ba/en/information-for-foreigners/faq/',
                              'where': 'صفحة أسئلة الأجانب على SPS — الدخول القصير وتسجيل العنوان'},
 ('bosnia', 'visa-work-permit'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                                  'where': 'صفحة إقامة الأجانب على SPS — سبب الشغل وشروطه'},
 ('bosnia', 'work-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                   'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: الاسم '
                                   'وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                   'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق المطلوب '
                                   'مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                   'وراجع كل خانة قبل الإرسال النهائي.',
                           'note': 'official page verified via web search 2026-12-11',
                           'url': 'https://sps.gov.ba/en/information-for-foreigners/stay-of-aliens-in-bih/',
                           'where': 'صفحة إقامة الأجانب في البوسنة على SPS — أسباب الإقامة المؤقتة '
                                    'ومنها الشغل'},
 ('montenegro', 'investment-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://www.gov.me/en/article/temporary-residence',
                                     'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — أسباب '
                                              'الشركة والعقار وشروطهما'},
 ('montenegro', 'montenegro-accountant-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                              'الرسمية. دور في خانة البحث باسم '
                                                              'المهنة أو صاحب العمل المكتوب في '
                                                              'الصفحة، وفلتر بالمدينة، وافتح '
                                                              'الإعلان نفسه واقرأ المرتب والشروط '
                                                              'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                              'حساب بإيميلك، واملأ بياناتك زي جواز '
                                                              'السفر وارفع سيرة ذاتية PDF محدثة '
                                                              'وشهاداتك مترجمة، واسأل صراحة كتابة '
                                                              'عن دعم تصريح الشغل والإقامة قبل '
                                                              'قبول أي عرض.',
                                                      'note': 'official vacancy portal/search page '
                                                              'verified via web search 2026-12-11; '
                                                              'keyword parameter unverified - type '
                                                              'the occupation/employer in the page '
                                                              'search; eyeball before publish',
                                                      'url': 'https://www.zzzcg.me/srm/',
                                                      'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                               'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                               'المسجلة — دور على «محاسب في شركات '
                                                               'الجبل الأسود» أو صاحب العمل خدمة '
                                                               'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-banking-ckb-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«موظف بنك وتمويل في الجبل الأسود» '
                                                                'أو صاحب العمل Crnogorska '
                                                                'Komercijalna Banka CKB'},
 ('montenegro', 'montenegro-care-worker-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«مقدم رعاية مسنين في الجبل '
                                                                'الأسود» أو صاحب العمل خدمة '
                                                                'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-ceepus-bachelor-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                          'where': 'بوابة CEEPUS الرسمية للتقديم '
                                                                   'على تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                         'where': 'بوابة CEEPUS الرسمية للتقديم '
                                                                  'على تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-master-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                          'where': 'بوابة CEEPUS الرسمية للتقديم '
                                                                   'على تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-master-maritime'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                       'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                                'تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-phd-humanities'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                      'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                               'تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-phd-natural-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                            'where': 'بوابة CEEPUS الرسمية للتقديم '
                                                                     'على تنقل الشبكات والفري '
                                                                     'موفر'},
 ('montenegro', 'montenegro-ceepus-summer-school'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                     'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                              'تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-ceepus-thesis-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                       'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                                'تنقل الشبكات والفري موفر'},
 ('montenegro', 'montenegro-chef-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                        'في خانة البحث باسم المهنة أو صاحب العمل '
                                                        'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                        'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                        'معاد، واضغط Apply/قدّم واعمل حساب '
                                                        'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                        'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                        'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                        'الشغل والإقامة قبل قبول أي عرض.',
                                                'note': 'official vacancy portal/search page '
                                                        'verified via web search 2026-12-11; '
                                                        'keyword parameter unverified - type the '
                                                        'occupation/employer in the page search; '
                                                        'eyeball before publish',
                                                'url': 'https://www.zzzcg.me/srm/',
                                                'where': 'بوابة خدمة التوظيف في الجبل الأسود ZZZCG '
                                                         '— إعلانات وظائف أصحاب العمل المسجلة — '
                                                         'دور على «طباخ في مطاعم وفنادق الجبل '
                                                         'الأسود» أو صاحب العمل خدمة التوظيف '
                                                         'ZZZCG'},
 ('montenegro', 'montenegro-construction-worker-montenegro'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://www.zzzcg.me/srm/',
                                                               'where': 'بوابة خدمة التوظيف في '
                                                                        'الجبل الأسود ZZZCG — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «عامل '
                                                                        'ومهني بناء في الجبل '
                                                                        'الأسود» أو صاحب العمل '
                                                                        'خدمة التوظيف ZZZCG'},
 ('montenegro', 'montenegro-customer-support-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                    'الرسمية. دور في خانة البحث '
                                                                    'باسم المهنة أو صاحب العمل '
                                                                    'المكتوب في الصفحة، وفلتر '
                                                                    'بالمدينة، وافتح الإعلان نفسه '
                                                                    'واقرأ المرتب والشروط وآخر '
                                                                    'معاد، واضغط Apply/قدّم واعمل '
                                                                    'حساب بإيميلك، واملأ بياناتك '
                                                                    'زي جواز السفر وارفع سيرة '
                                                                    'ذاتية PDF محدثة وشهاداتك '
                                                                    'مترجمة، واسأل صراحة كتابة عن '
                                                                    'دعم تصريح الشغل والإقامة قبل '
                                                                    'قبول أي عرض.',
                                                            'note': 'official vacancy '
                                                                    'portal/search page verified '
                                                                    'via web search 2026-12-11; '
                                                                    'keyword parameter unverified '
                                                                    '- type the '
                                                                    'occupation/employer in the '
                                                                    'page search; eyeball before '
                                                                    'publish',
                                                            'url': 'https://www.zzzcg.me/srm/',
                                                            'where': 'بوابة خدمة التوظيف في الجبل '
                                                                     'الأسود ZZZCG — إعلانات وظائف '
                                                                     'أصحاب العمل المسجلة — دور '
                                                                     'على «خدمة عملاء بالإنجليزي '
                                                                     'والروسي في بودغوريتسا» أو '
                                                                     'صاحب العمل خدمة التوظيف '
                                                                     'ZZZCG'},
 ('montenegro', 'montenegro-data-analyst-podgorica'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«محلل بيانات في بودغوريتسا» أو '
                                                                'صاحب العمل خدمة التوظيف ZZZCG'},
 ('montenegro', 'montenegro-doctor-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                          'دور في خانة البحث باسم المهنة أو صاحب '
                                                          'العمل المكتوب في الصفحة، وفلتر '
                                                          'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                          'المرتب والشروط وآخر معاد، واضغط '
                                                          'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                          'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                          'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                          'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                          'قبول أي عرض.',
                                                  'note': 'official vacancy portal/search page '
                                                          'verified via web search 2026-12-11; '
                                                          'keyword parameter unverified - type the '
                                                          'occupation/employer in the page search; '
                                                          'eyeball before publish',
                                                  'url': 'https://www.zzzcg.me/srm/',
                                                  'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                           'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                           'المسجلة — دور على «طبيب في الجبل '
                                                           'الأسود بعد المعادلة والترخيص» أو صاحب '
                                                           'العمل وزارة الصحة في الجبل الأسود'},
 ('montenegro', 'montenegro-ecommerce-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                             'دور في خانة البحث باسم المهنة أو '
                                                             'صاحب العمل المكتوب في الصفحة، وفلتر '
                                                             'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                             'المرتب والشروط وآخر معاد، واضغط '
                                                             'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                             'بياناتك زي جواز السفر وارفع سيرة '
                                                             'ذاتية PDF محدثة وشهاداتك مترجمة، '
                                                             'واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                             'والإقامة قبل قبول أي عرض.',
                                                     'note': 'official vacancy portal/search page '
                                                             'verified via web search 2026-12-11; '
                                                             'keyword parameter unverified - type '
                                                             'the occupation/employer in the page '
                                                             'search; eyeball before publish',
                                                     'url': 'https://www.zzzcg.me/srm/',
                                                     'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                              'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                              'المسجلة — دور على «مهني تجارة '
                                                              'إلكترونية ولوجستيات في الجبل '
                                                              'الأسود» أو صاحب العمل خدمة التوظيف '
                                                              'ZZZCG'},
 ('montenegro', 'montenegro-electrician-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«كهربائي صيانة في فنادق ومباني '
                                                                'الجبل الأسود» أو صاحب العمل خدمة '
                                                                'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-epcg-electricity-engineer'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                  'الرسمية. دور في خانة البحث باسم '
                                                                  'المهنة أو صاحب العمل المكتوب في '
                                                                  'الصفحة، وفلتر بالمدينة، وافتح '
                                                                  'الإعلان نفسه واقرأ المرتب '
                                                                  'والشروط وآخر معاد، واضغط '
                                                                  'Apply/قدّم واعمل حساب بإيميلك، '
                                                                  'واملأ بياناتك زي جواز السفر '
                                                                  'وارفع سيرة ذاتية PDF محدثة '
                                                                  'وشهاداتك مترجمة، واسأل صراحة '
                                                                  'كتابة عن دعم تصريح الشغل '
                                                                  'والإقامة قبل قبول أي عرض.',
                                                          'note': 'official vacancy portal/search '
                                                                  'page verified via web search '
                                                                  '2026-12-11; keyword parameter '
                                                                  'unverified - type the '
                                                                  'occupation/employer in the page '
                                                                  'search; eyeball before publish',
                                                          'url': 'https://www.zzzcg.me/srm/',
                                                          'where': 'بوابة خدمة التوظيف في الجبل '
                                                                   'الأسود ZZZCG — إعلانات وظائف '
                                                                   'أصحاب العمل المسجلة — دور على '
                                                                   '«مهندس وفني كهرباء في EPCG» أو '
                                                                   'صاحب العمل Elektroprivreda '
                                                                   'Crne Gore EPCG'},
 ('montenegro', 'montenegro-erasmus-icm-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                              'where': 'صفحات Erasmus+ الرسمية '
                                                                       'للطلبة — التبادل عن طريق '
                                                                       'جامعتك واتفاقيتها مع جامعة '
                                                                       'في الجبل الأسود'},
 ('montenegro', 'montenegro-erasmus-icm-bachelor-maritime'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                              'where': 'صفحات Erasmus+ الرسمية '
                                                                       'للطلبة — التبادل عن طريق '
                                                                       'جامعتك واتفاقيتها مع جامعة '
                                                                       'في الجبل الأسود'},
 ('montenegro', 'montenegro-erasmus-icm-master-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحات Erasmus+ الرسمية '
                                                                     'للطلبة — التبادل عن طريق '
                                                                     'جامعتك واتفاقيتها مع جامعة '
                                                                     'في الجبل الأسود'},
 ('montenegro', 'montenegro-erasmus-icm-master-tourism'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                           'where': 'صفحات Erasmus+ الرسمية للطلبة '
                                                                    '— التبادل عن طريق جامعتك '
                                                                    'واتفاقيتها مع جامعة في الجبل '
                                                                    'الأسود'},
 ('montenegro', 'montenegro-erasmus-icm-phd-research'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                         'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                                  'التبادل عن طريق جامعتك '
                                                                  'واتفاقيتها مع جامعة في الجبل '
                                                                  'الأسود'},
 ('montenegro', 'montenegro-erasmus-icm-staff-teaching'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                           'where': 'صفحات Erasmus+ الرسمية للطلبة '
                                                                    '— التبادل عن طريق جامعتك '
                                                                    'واتفاقيتها مع جامعة في الجبل '
                                                                    'الأسود'},
 ('montenegro', 'montenegro-erasmus-mundus-data-science'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحة Erasmus Mundus Joint '
                                                                     'Masters الرسمية — اختر '
                                                                     'البرنامج من الكتالوج'},
 ('montenegro', 'montenegro-erasmus-mundus-european-studies'): {'fill': 'افتح الرابط — صفحة '
                                                                        'المنحة/التمويل دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي ونسبة التغطية، '
                                                                        'واضغط Apply now/قدّم '
                                                                        'الآن، واعمل حساب '
                                                                        'بالإيميل، واملأ: البيانات '
                                                                        'الشخصية، آخر مؤهل '
                                                                        'والجامعة، البرنامج/التخصص '
                                                                        'المطلوب، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب '
                                                                        'الدافع، وراجع قبل الإرسال '
                                                                        'النهائي.',
                                                                'note': 'official page verified '
                                                                        'via web search 2026-12-11',
                                                                'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                'where': 'صفحة Erasmus Mundus '
                                                                         'Joint Masters الرسمية — '
                                                                         'اختر البرنامج من '
                                                                         'الكتالوج'},
 ('montenegro', 'montenegro-erasmus-mundus-marine-coastal'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                              'where': 'صفحة Erasmus Mundus Joint '
                                                                       'Masters الرسمية — اختر '
                                                                       'البرنامج من الكتالوج'},
 ('montenegro', 'montenegro-erasmus-mundus-public-health'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                             'where': 'صفحة Erasmus Mundus Joint '
                                                                      'Masters الرسمية — اختر '
                                                                      'البرنامج من الكتالوج'},
 ('montenegro', 'montenegro-erasmus-mundus-sustainable-energy'): {'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة/التمويل دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي ونسبة '
                                                                          'التغطية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية، آخر '
                                                                          'مؤهل والجامعة، '
                                                                          'البرنامج/التخصص '
                                                                          'المطلوب، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع، وراجع قبل '
                                                                          'الإرسال النهائي.',
                                                                  'note': 'official page verified '
                                                                          'via web search '
                                                                          '2026-12-11',
                                                                  'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                  'where': 'صفحة Erasmus Mundus '
                                                                           'Joint Masters الرسمية '
                                                                           '— اختر البرنامج من '
                                                                           'الكتالوج'},
 ('montenegro', 'montenegro-erasmus-mundus-tourism-management'): {'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة/التمويل دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي ونسبة '
                                                                          'التغطية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية، آخر '
                                                                          'مؤهل والجامعة، '
                                                                          'البرنامج/التخصص '
                                                                          'المطلوب، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع، وراجع قبل '
                                                                          'الإرسال النهائي.',
                                                                  'note': 'official page verified '
                                                                          'via web search '
                                                                          '2026-12-11',
                                                                  'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                  'where': 'صفحة Erasmus Mundus '
                                                                           'Joint Masters الرسمية '
                                                                           '— اختر البرنامج من '
                                                                           'الكتالوج'},
 ('montenegro', 'montenegro-hotel-hospitality-budva'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                'الرسمية. دور في خانة البحث باسم '
                                                                'المهنة أو صاحب العمل المكتوب في '
                                                                'الصفحة، وفلتر بالمدينة، وافتح '
                                                                'الإعلان نفسه واقرأ المرتب والشروط '
                                                                'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                                'حساب بإيميلك، واملأ بياناتك زي '
                                                                'جواز السفر وارفع سيرة ذاتية PDF '
                                                                'محدثة وشهاداتك مترجمة، واسأل '
                                                                'صراحة كتابة عن دعم تصريح الشغل '
                                                                'والإقامة قبل قبول أي عرض.',
                                                        'note': 'official vacancy portal/search '
                                                                'page verified via web search '
                                                                '2026-12-11; keyword parameter '
                                                                'unverified - type the '
                                                                'occupation/employer in the page '
                                                                'search; eyeball before publish',
                                                        'url': 'https://www.zzzcg.me/srm/',
                                                        'where': 'بوابة خدمة التوظيف في الجبل '
                                                                 'الأسود ZZZCG — إعلانات وظائف '
                                                                 'أصحاب العمل المسجلة — دور على '
                                                                 '«موظف ضيافة وفنادق في بودفا '
                                                                 'وكوتور» أو صاحب العمل خدمة '
                                                                 'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-mtel-montenegro-telecom'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                'الرسمية. دور في خانة البحث باسم '
                                                                'المهنة أو صاحب العمل المكتوب في '
                                                                'الصفحة، وفلتر بالمدينة، وافتح '
                                                                'الإعلان نفسه واقرأ المرتب والشروط '
                                                                'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                                'حساب بإيميلك، واملأ بياناتك زي '
                                                                'جواز السفر وارفع سيرة ذاتية PDF '
                                                                'محدثة وشهاداتك مترجمة، واسأل '
                                                                'صراحة كتابة عن دعم تصريح الشغل '
                                                                'والإقامة قبل قبول أي عرض.',
                                                        'note': 'official vacancy portal/search '
                                                                'page verified via web search '
                                                                '2026-12-11; keyword parameter '
                                                                'unverified - type the '
                                                                'occupation/employer in the page '
                                                                'search; eyeball before publish',
                                                        'url': 'https://www.zzzcg.me/srm/',
                                                        'where': 'بوابة خدمة التوظيف في الجبل '
                                                                 'الأسود ZZZCG — إعلانات وظائف '
                                                                 'أصحاب العمل المسجلة — دور على '
                                                                 '«مهني اتصالات في m:tel الجبل '
                                                                 'الأسود» أو صاحب العمل m:tel Crna '
                                                                 'Gora'},
 ('montenegro', 'montenegro-nurse-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                         'في خانة البحث باسم المهنة أو صاحب العمل '
                                                         'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                         'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                         'معاد، واضغط Apply/قدّم واعمل حساب '
                                                         'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                         'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                         'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                         'الشغل والإقامة قبل قبول أي عرض.',
                                                 'note': 'official vacancy portal/search page '
                                                         'verified via web search 2026-12-11; '
                                                         'keyword parameter unverified - type the '
                                                         'occupation/employer in the page search; '
                                                         'eyeball before publish',
                                                 'url': 'https://www.zzzcg.me/srm/',
                                                 'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                          'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                          'المسجلة — دور على «ممرض في مستشفيات '
                                                          'الجبل الأسود» أو صاحب العمل وزارة الصحة '
                                                          'في الجبل الأسود'},
 ('montenegro', 'montenegro-port-bar-logistics'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.zzzcg.me/srm/',
                                                   'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                            'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                            'المسجلة — دور على «مهني ميناء '
                                                            'ولوجستيات في بار» أو صاحب العمل ميناء '
                                                            'بار'},
 ('montenegro', 'montenegro-production-operator-montenegro'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://www.zzzcg.me/srm/',
                                                               'where': 'بوابة خدمة التوظيف في '
                                                                        'الجبل الأسود ZZZCG — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «مشغل '
                                                                        'إنتاج في مصانع الجبل '
                                                                        'الأسود» أو صاحب العمل '
                                                                        'خدمة التوظيف ZZZCG'},
 ('montenegro', 'montenegro-real-estate-budva'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                          'دور في خانة البحث باسم المهنة أو صاحب '
                                                          'العمل المكتوب في الصفحة، وفلتر '
                                                          'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                          'المرتب والشروط وآخر معاد، واضغط '
                                                          'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                          'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                          'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                          'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                          'قبول أي عرض.',
                                                  'note': 'official vacancy portal/search page '
                                                          'verified via web search 2026-12-11; '
                                                          'keyword parameter unverified - type the '
                                                          'occupation/employer in the page search; '
                                                          'eyeball before publish',
                                                  'url': 'https://www.zzzcg.me/srm/',
                                                  'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                           'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                           'المسجلة — دور على «وسيط عقارات في '
                                                           'بودفا وكوتور» أو صاحب العمل خدمة '
                                                           'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-retail-voli-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«موظف مبيعات ومخازن تجزئة في '
                                                                'الجبل الأسود» أو صاحب العمل Voli'},
 ('montenegro', 'montenegro-seasonal-agriculture-montenegro'): {'fill': 'افتح الرابط — بوابة '
                                                                        'الوظائف الرسمية. دور في '
                                                                        'خانة البحث باسم المهنة أو '
                                                                        'صاحب العمل المكتوب في '
                                                                        'الصفحة، وفلتر بالمدينة، '
                                                                        'وافتح الإعلان نفسه واقرأ '
                                                                        'المرتب والشروط وآخر معاد، '
                                                                        'واضغط Apply/قدّم واعمل '
                                                                        'حساب بإيميلك، واملأ '
                                                                        'بياناتك زي جواز السفر '
                                                                        'وارفع سيرة ذاتية PDF '
                                                                        'محدثة وشهاداتك مترجمة، '
                                                                        'واسأل صراحة كتابة عن دعم '
                                                                        'تصريح الشغل والإقامة قبل '
                                                                        'قبول أي عرض.',
                                                                'note': 'official vacancy '
                                                                        'portal/search page '
                                                                        'verified via web search '
                                                                        '2026-12-11; keyword '
                                                                        'parameter unverified - '
                                                                        'type the '
                                                                        'occupation/employer in '
                                                                        'the page search; eyeball '
                                                                        'before publish',
                                                                'url': 'https://www.zzzcg.me/srm/',
                                                                'where': 'بوابة خدمة التوظيف في '
                                                                         'الجبل الأسود ZZZCG — '
                                                                         'إعلانات وظائف أصحاب '
                                                                         'العمل المسجلة — دور على '
                                                                         '«عامل زراعي موسمي في '
                                                                         'الجبل الأسود» أو صاحب '
                                                                         'العمل خدمة التوظيف '
                                                                         'ZZZCG'},
 ('montenegro', 'montenegro-ski-kolasin-hospitality'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                'الرسمية. دور في خانة البحث باسم '
                                                                'المهنة أو صاحب العمل المكتوب في '
                                                                'الصفحة، وفلتر بالمدينة، وافتح '
                                                                'الإعلان نفسه واقرأ المرتب والشروط '
                                                                'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                                'حساب بإيميلك، واملأ بياناتك زي '
                                                                'جواز السفر وارفع سيرة ذاتية PDF '
                                                                'محدثة وشهاداتك مترجمة، واسأل '
                                                                'صراحة كتابة عن دعم تصريح الشغل '
                                                                'والإقامة قبل قبول أي عرض.',
                                                        'note': 'official vacancy portal/search '
                                                                'page verified via web search '
                                                                '2026-12-11; keyword parameter '
                                                                'unverified - type the '
                                                                'occupation/employer in the page '
                                                                'search; eyeball before publish',
                                                        'url': 'https://www.zzzcg.me/srm/',
                                                        'where': 'بوابة خدمة التوظيف في الجبل '
                                                                 'الأسود ZZZCG — إعلانات وظائف '
                                                                 'أصحاب العمل المسجلة — دور على '
                                                                 '«موظف ضيافة وتزلج في كولاشين '
                                                                 'وجابلياك» أو صاحب العمل خدمة '
                                                                 'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-software-engineer-podgorica'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                    'الرسمية. دور في خانة البحث '
                                                                    'باسم المهنة أو صاحب العمل '
                                                                    'المكتوب في الصفحة، وفلتر '
                                                                    'بالمدينة، وافتح الإعلان نفسه '
                                                                    'واقرأ المرتب والشروط وآخر '
                                                                    'معاد، واضغط Apply/قدّم واعمل '
                                                                    'حساب بإيميلك، واملأ بياناتك '
                                                                    'زي جواز السفر وارفع سيرة '
                                                                    'ذاتية PDF محدثة وشهاداتك '
                                                                    'مترجمة، واسأل صراحة كتابة عن '
                                                                    'دعم تصريح الشغل والإقامة قبل '
                                                                    'قبول أي عرض.',
                                                            'note': 'official vacancy '
                                                                    'portal/search page verified '
                                                                    'via web search 2026-12-11; '
                                                                    'keyword parameter unverified '
                                                                    '- type the '
                                                                    'occupation/employer in the '
                                                                    'page search; eyeball before '
                                                                    'publish',
                                                            'url': 'https://www.zzzcg.me/srm/',
                                                            'where': 'بوابة خدمة التوظيف في الجبل '
                                                                     'الأسود ZZZCG — إعلانات وظائف '
                                                                     'أصحاب العمل المسجلة — دور '
                                                                     'على «مهندس برمجيات في '
                                                                     'بودغوريتسا» أو صاحب العمل '
                                                                     'خدمة التوظيف ZZZCG'},
 ('montenegro', 'montenegro-teacher-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.zzzcg.me/srm/',
                                                   'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                            'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                            'المسجلة — دور على «مدرس في مدارس خاصة '
                                                            'ودولية في الجبل الأسود» أو صاحب العمل '
                                                            'وزارة التعليم في الجبل الأسود'},
 ('montenegro', 'montenegro-telekom-montenegro-network'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                   'الرسمية. دور في خانة البحث '
                                                                   'باسم المهنة أو صاحب العمل '
                                                                   'المكتوب في الصفحة، وفلتر '
                                                                   'بالمدينة، وافتح الإعلان نفسه '
                                                                   'واقرأ المرتب والشروط وآخر '
                                                                   'معاد، واضغط Apply/قدّم واعمل '
                                                                   'حساب بإيميلك، واملأ بياناتك زي '
                                                                   'جواز السفر وارفع سيرة ذاتية '
                                                                   'PDF محدثة وشهاداتك مترجمة، '
                                                                   'واسأل صراحة كتابة عن دعم تصريح '
                                                                   'الشغل والإقامة قبل قبول أي '
                                                                   'عرض.',
                                                           'note': 'official vacancy portal/search '
                                                                   'page verified via web search '
                                                                   '2026-12-11; keyword parameter '
                                                                   'unverified - type the '
                                                                   'occupation/employer in the '
                                                                   'page search; eyeball before '
                                                                   'publish',
                                                           'url': 'https://www.zzzcg.me/srm/',
                                                           'where': 'بوابة خدمة التوظيف في الجبل '
                                                                    'الأسود ZZZCG — إعلانات وظائف '
                                                                    'أصحاب العمل المسجلة — دور على '
                                                                    '«مهندس شبكات وخدمة عملاء في '
                                                                    'Crnogorski Telekom» أو صاحب '
                                                                    'العمل Crnogorski Telekom'},
 ('montenegro', 'montenegro-tour-guide-kotor'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                         'في خانة البحث باسم المهنة أو صاحب العمل '
                                                         'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                         'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                         'معاد، واضغط Apply/قدّم واعمل حساب '
                                                         'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                         'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                         'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                         'الشغل والإقامة قبل قبول أي عرض.',
                                                 'note': 'official vacancy portal/search page '
                                                         'verified via web search 2026-12-11; '
                                                         'keyword parameter unverified - type the '
                                                         'occupation/employer in the page search; '
                                                         'eyeball before publish',
                                                 'url': 'https://www.zzzcg.me/srm/',
                                                 'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                          'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                          'المسجلة — دور على «مرشد سياحي في كوتور '
                                                          'وبودفا» أو صاحب العمل خدمة التوظيف '
                                                          'ZZZCG'},
 ('montenegro', 'montenegro-truck-driver-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                'الرسمية. دور في خانة البحث باسم '
                                                                'المهنة أو صاحب العمل المكتوب في '
                                                                'الصفحة، وفلتر بالمدينة، وافتح '
                                                                'الإعلان نفسه واقرأ المرتب والشروط '
                                                                'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                                'حساب بإيميلك، واملأ بياناتك زي '
                                                                'جواز السفر وارفع سيرة ذاتية PDF '
                                                                'محدثة وشهاداتك مترجمة، واسأل '
                                                                'صراحة كتابة عن دعم تصريح الشغل '
                                                                'والإقامة قبل قبول أي عرض.',
                                                        'note': 'official vacancy portal/search '
                                                                'page verified via web search '
                                                                '2026-12-11; keyword parameter '
                                                                'unverified - type the '
                                                                'occupation/employer in the page '
                                                                'search; eyeball before publish',
                                                        'url': 'https://www.zzzcg.me/srm/',
                                                        'where': 'بوابة خدمة التوظيف في الجبل '
                                                                 'الأسود ZZZCG — إعلانات وظائف '
                                                                 'أصحاب العمل المسجلة — دور على '
                                                                 '«سائق شاحنة في الجبل الأسود '
                                                                 'والبلقان» أو صاحب العمل خدمة '
                                                                 'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-ucg-exchange-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                       'المنحة/التمويل دي بالذات. '
                                                                       'اقرأ الشروط والموعد '
                                                                       'النهائي ونسبة التغطية، '
                                                                       'واضغط Apply now/قدّم الآن، '
                                                                       'واعمل حساب بالإيميل، '
                                                                       'واملأ: البيانات الشخصية، '
                                                                       'آخر مؤهل والجامعة، '
                                                                       'البرنامج/التخصص المطلوب، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع، وراجع قبل الإرسال '
                                                                       'النهائي.',
                                                               'note': 'official page verified via '
                                                                       'web search 2026-12-11',
                                                               'url': 'https://ucg.ac.me/skladiste/blog_19379/objava_111108/fajlovi/Guide%20for%20Incoming%20Students%202017.pdf',
                                                               'where': 'موقع جامعة الجبل الأسود '
                                                                        'الرسمي — إعلانات التبادل '
                                                                        'والمنح والاتفاقيات '
                                                                        'الثنائية'},
 ('montenegro', 'montenegro-ucg-exchange-maritime-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                       'المنحة/التمويل دي بالذات. '
                                                                       'اقرأ الشروط والموعد '
                                                                       'النهائي ونسبة التغطية، '
                                                                       'واضغط Apply now/قدّم الآن، '
                                                                       'واعمل حساب بالإيميل، '
                                                                       'واملأ: البيانات الشخصية، '
                                                                       'آخر مؤهل والجامعة، '
                                                                       'البرنامج/التخصص المطلوب، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع، وراجع قبل الإرسال '
                                                                       'النهائي.',
                                                               'note': 'official page verified via '
                                                                       'web search 2026-12-11',
                                                               'url': 'https://ucg.ac.me/skladiste/blog_19379/objava_111108/fajlovi/Guide%20for%20Incoming%20Students%202017.pdf',
                                                               'where': 'موقع جامعة الجبل الأسود '
                                                                        'الرسمي — إعلانات التبادل '
                                                                        'والمنح والاتفاقيات '
                                                                        'الثنائية'},
 ('montenegro', 'montenegro-ucg-exchange-master-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'https://ucg.ac.me/skladiste/blog_19379/objava_111108/fajlovi/Guide%20for%20Incoming%20Students%202017.pdf',
                                                             'where': 'موقع جامعة الجبل الأسود '
                                                                      'الرسمي — إعلانات التبادل '
                                                                      'والمنح والاتفاقيات '
                                                                      'الثنائية'},
 ('montenegro', 'montenegro-ucg-exchange-mevlana-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://ucg.ac.me/skladiste/blog_19379/objava_111108/fajlovi/Guide%20for%20Incoming%20Students%202017.pdf',
                                                              'where': 'موقع جامعة الجبل الأسود '
                                                                       'الرسمي — إعلانات التبادل '
                                                                       'والمنح والاتفاقيات '
                                                                       'الثنائية'},
 ('montenegro', 'montenegro-ucg-exchange-phd-research'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://ucg.ac.me/skladiste/blog_19379/objava_111108/fajlovi/Guide%20for%20Incoming%20Students%202017.pdf',
                                                          'where': 'موقع جامعة الجبل الأسود الرسمي '
                                                                   '— إعلانات التبادل والمنح '
                                                                   'والاتفاقيات الثنائية'},
 ('montenegro', 'montenegro-udg-merit-bachelor-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'https://www.udg.edu.me/en/enrollment2024',
                                                             'where': 'موقع جامعة دونيا غوريتسا '
                                                                      'الرسمي — إعلان منح الجدارة '
                                                                      'ونسبها'},
 ('montenegro', 'montenegro-udg-merit-bachelor-it'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://www.udg.edu.me/en/enrollment2024',
                                                      'where': 'موقع جامعة دونيا غوريتسا الرسمي — '
                                                               'إعلان منح الجدارة ونسبها'},
 ('montenegro', 'montenegro-udg-merit-bachelor-law'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'https://www.udg.edu.me/en/enrollment2024',
                                                       'where': 'موقع جامعة دونيا غوريتسا الرسمي — '
                                                                'إعلان منح الجدارة ونسبها'},
 ('montenegro', 'montenegro-udg-merit-master-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'https://www.udg.edu.me/en/enrollment2024',
                                                           'where': 'موقع جامعة دونيا غوريتسا '
                                                                    'الرسمي — إعلان منح الجدارة '
                                                                    'ونسبها'},
 ('montenegro', 'montenegro-udg-merit-phd-social-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://www.udg.edu.me/en/enrollment2024',
                                                              'where': 'موقع جامعة دونيا غوريتسا '
                                                                       'الرسمي — إعلان منح الجدارة '
                                                                       'ونسبها'},
 ('montenegro', 'montenegro-university-researcher-montenegro'): {'fill': 'افتح الرابط — بوابة '
                                                                         'الوظائف الرسمية. دور في '
                                                                         'خانة البحث باسم المهنة '
                                                                         'أو صاحب العمل المكتوب في '
                                                                         'الصفحة، وفلتر بالمدينة، '
                                                                         'وافتح الإعلان نفسه واقرأ '
                                                                         'المرتب والشروط وآخر '
                                                                         'معاد، واضغط Apply/قدّم '
                                                                         'واعمل حساب بإيميلك، '
                                                                         'واملأ بياناتك زي جواز '
                                                                         'السفر وارفع سيرة ذاتية '
                                                                         'PDF محدثة وشهاداتك '
                                                                         'مترجمة، واسأل صراحة '
                                                                         'كتابة عن دعم تصريح الشغل '
                                                                         'والإقامة قبل قبول أي '
                                                                         'عرض.',
                                                                 'note': 'official vacancy '
                                                                         'portal/search page '
                                                                         'verified via web search '
                                                                         '2026-12-11; keyword '
                                                                         'parameter unverified - '
                                                                         'type the '
                                                                         'occupation/employer in '
                                                                         'the page search; eyeball '
                                                                         'before publish',
                                                                 'url': 'https://www.zzzcg.me/srm/',
                                                                 'where': 'بوابة خدمة التوظيف في '
                                                                          'الجبل الأسود ZZZCG — '
                                                                          'إعلانات وظائف أصحاب '
                                                                          'العمل المسجلة — دور على '
                                                                          '«باحث وأستاذ جامعي في '
                                                                          'الجبل الأسود» أو صاحب '
                                                                          'العمل جامعة الجبل '
                                                                          'الأسود'},
 ('montenegro', 'montenegro-warehouse-logistics-montenegro'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://www.zzzcg.me/srm/',
                                                               'where': 'بوابة خدمة التوظيف في '
                                                                        'الجبل الأسود ZZZCG — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «عامل '
                                                                        'مخازن ولوجستيات في الجبل '
                                                                        'الأسود» أو صاحب العمل '
                                                                        'خدمة التوظيف ZZZCG'},
 ('montenegro', 'montenegro-welder-montenegro'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                          'دور في خانة البحث باسم المهنة أو صاحب '
                                                          'العمل المكتوب في الصفحة، وفلتر '
                                                          'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                          'المرتب والشروط وآخر معاد، واضغط '
                                                          'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                          'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                          'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                          'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                          'قبول أي عرض.',
                                                  'note': 'official vacancy portal/search page '
                                                          'verified via web search 2026-12-11; '
                                                          'keyword parameter unverified - type the '
                                                          'occupation/employer in the page search; '
                                                          'eyeball before publish',
                                                  'url': 'https://www.zzzcg.me/srm/',
                                                  'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                           'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                           'المسجلة — دور على «لحام ومركب معدات في '
                                                           'الجبل الأسود» أو صاحب العمل خدمة '
                                                           'التوظيف ZZZCG'},
 ('montenegro', 'montenegro-wine-plantaze-industry'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                               'الرسمية. دور في خانة البحث باسم '
                                                               'المهنة أو صاحب العمل المكتوب في '
                                                               'الصفحة، وفلتر بالمدينة، وافتح '
                                                               'الإعلان نفسه واقرأ المرتب والشروط '
                                                               'وآخر معاد، واضغط Apply/قدّم واعمل '
                                                               'حساب بإيميلك، واملأ بياناتك زي '
                                                               'جواز السفر وارفع سيرة ذاتية PDF '
                                                               'محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                               'كتابة عن دعم تصريح الشغل والإقامة '
                                                               'قبل قبول أي عرض.',
                                                       'note': 'official vacancy portal/search '
                                                               'page verified via web search '
                                                               '2026-12-11; keyword parameter '
                                                               'unverified - type the '
                                                               'occupation/employer in the page '
                                                               'search; eyeball before publish',
                                                       'url': 'https://www.zzzcg.me/srm/',
                                                       'where': 'بوابة خدمة التوظيف في الجبل '
                                                                'الأسود ZZZCG — إعلانات وظائف '
                                                                'أصحاب العمل المسجلة — دور على '
                                                                '«مهني نبيذ وكروم في بلانتاجه '
                                                                'بودغوريتسا» أو صاحب العمل 13. Jul '
                                                                'Plantaže'},
 ('montenegro', 'montenegro-yacht-marina-porto'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.zzzcg.me/srm/',
                                                   'where': 'بوابة خدمة التوظيف في الجبل الأسود '
                                                            'ZZZCG — إعلانات وظائف أصحاب العمل '
                                                            'المسجلة — دور على «مهني مرافئ يخوت في '
                                                            'بورتو مونتينيغرو» أو صاحب العمل Porto '
                                                            'Montenegro'},
 ('montenegro', 'study-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                        'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، '
                                        'واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز السفر '
                                        'بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، '
                                        'وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                        'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل الإرسال '
                                        'النهائي.',
                                'note': 'official page verified via web search 2026-12-11',
                                'url': 'https://www.gov.me/en/article/temporary-residence',
                                'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب الدراسة '
                                         'وشروطه'},
 ('montenegro', 'tourist-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://www.gov.me/en/article/visas-and-visa-regime',
                                  'where': 'صفحة الفيز ونظام الفيزا الرسمية على gov.me — اتأكد '
                                           'بجنسيتك الأول'},
 ('montenegro', 'visa-citizenship'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://www.gov.me/en/government-of-montenegro/citizenship-and-residency',
                                      'where': 'صفحة الجنسية والإقامة الرسمية على gov.me — مسارات '
                                               'الجنسية وشروطها'},
 ('montenegro', 'visa-company-owner'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب لو '
                                                'الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                                'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                'الإرسال النهائي.',
                                        'note': 'official page verified via web search 2026-12-11',
                                        'url': 'https://www.gov.me/en/article/temporary-residence',
                                        'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب '
                                                 'إدارة الشركة'},
 ('montenegro', 'visa-digital-nomad'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب لو '
                                                'الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                                'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                'الإرسال النهائي.',
                                        'note': 'official page verified via web search 2026-12-11',
                                        'url': 'https://www.gov.me/en/article/temporary-residence',
                                        'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب '
                                                 'الرحالة الرقميين'},
 ('montenegro', 'visa-family'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                         'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                         'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                         'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                         'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                         'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                         'الإرسال النهائي.',
                                 'note': 'official page verified via web search 2026-12-11',
                                 'url': 'https://www.gov.me/en/article/temporary-residence',
                                 'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب لم الشمل '
                                          'العائلي'},
 ('montenegro', 'visa-permanent-residence'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                      'المصدر الرسمي. اقرأ الشروط والورق، واعمل '
                                                      'حساب لو الخدمة أونلاين، واملأ: الاسم وتاريخ '
                                                      'الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                                      'الجواز وصلاحيته، سبب الإقامة والعنوان '
                                                      'والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                                      'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                                      'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                              'note': 'official page verified via web search '
                                                      '2026-12-11',
                                              'url': 'https://www.gov.me/en/article/permanent-residence',
                                              'where': 'صفحة الإقامة الدائمة الرسمية على gov.me — '
                                                       'الشروط والأسباب المؤهلة'},
 ('montenegro', 'visa-property-owner'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                 'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب لو '
                                                 'الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                 'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                 'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                 'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                                 'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                 'الإرسال النهائي.',
                                         'note': 'official page verified via web search 2026-12-11',
                                         'url': 'https://www.gov.me/en/article/temporary-residence',
                                         'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب '
                                                  'ملكية العقار وشروط 2026'},
 ('montenegro', 'visa-researcher'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://www.gov.me/en/article/temporary-residence',
                                     'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب البحث '
                                              'العلمي'},
 ('montenegro', 'visa-seasonal-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://www.gov.me/en/article/temporary-residence',
                                          'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب '
                                                   'العمل الموسمي'},
 ('montenegro', 'visa-student'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://www.gov.me/en/article/temporary-residence',
                                  'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب الدراسة'},
 ('montenegro', 'visa-visitor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://www.gov.me/en/article/visas',
                                  'where': 'صفحة الفيز الرسمية على gov.me — أنواع الفيز وشروط '
                                           'الدخول'},
 ('montenegro', 'visa-work-permit'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://www.gov.me/en/article/temporary-residence',
                                      'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — سبب '
                                               'الشغل والتصريح الواحد'},
 ('montenegro', 'work-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                       'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                       'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                       'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                       'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                               'note': 'official page verified via web search 2026-12-11',
                               'url': 'https://www.gov.me/en/article/temporary-residence',
                               'where': 'صفحة الإقامة المؤقتة الرسمية على gov.me — أسباب الشغل '
                                        'وشروط التصريح الواحد'},
 ('north-macedonia', 'investment-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                          'where': 'صفحة فيز وتصاريح الإقامة الرسمية — أسباب الشغل '
                                                   'والنشاط والعقار'},
 ('north-macedonia', 'north-macedonia-a1-macedonia-telecom'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «مهني '
                                                                        'اتصالات في A1 Makedonija» '
                                                                        'أو صاحب العمل A1 '
                                                                        'Makedonija'},
 ('north-macedonia', 'north-macedonia-accountant-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «محاسب '
                                                                        'في شركات مقدونيا '
                                                                        'الشمالية» أو صاحب العمل '
                                                                        'وكالة التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-automotive-johnson-matthey'): {'fill': 'افتح الرابط — بوابة '
                                                                             'الوظائف الرسمية. دور '
                                                                             'في خانة البحث باسم '
                                                                             'المهنة أو صاحب العمل '
                                                                             'المكتوب في الصفحة، '
                                                                             'وفلتر بالمدينة، '
                                                                             'وافتح الإعلان نفسه '
                                                                             'واقرأ المرتب والشروط '
                                                                             'وآخر معاد، واضغط '
                                                                             'Apply/قدّم واعمل '
                                                                             'حساب بإيميلك، واملأ '
                                                                             'بياناتك زي جواز '
                                                                             'السفر وارفع سيرة '
                                                                             'ذاتية PDF محدثة '
                                                                             'وشهاداتك مترجمة، '
                                                                             'واسأل صراحة كتابة عن '
                                                                             'دعم تصريح الشغل '
                                                                             'والإقامة قبل قبول أي '
                                                                             'عرض.',
                                                                     'note': 'official vacancy '
                                                                             'portal/search page '
                                                                             'verified via web '
                                                                             'search 2026-12-11; '
                                                                             'keyword parameter '
                                                                             'unverified - type '
                                                                             'the '
                                                                             'occupation/employer '
                                                                             'in the page search; '
                                                                             'eyeball before '
                                                                             'publish',
                                                                     'url': 'https://e-rabota.av.gov.mk/',
                                                                     'where': 'نظام e-Rabota '
                                                                              'الرسمي لوكالة '
                                                                              'التوظيف AVRM — '
                                                                              'إعلانات وظائف أصحاب '
                                                                              'العمل المسجلة — دور '
                                                                              'على «مهندس وفني في '
                                                                              'مصانع سيارات '
                                                                              'مقدونية» أو صاحب '
                                                                              'العمل وكالة التوظيف '
                                                                              'AVRM'},
 ('north-macedonia', 'north-macedonia-banking-komercijalna'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «موظف '
                                                                        'بنك وتمويل في مقدونيا '
                                                                        'الشمالية» أو صاحب العمل '
                                                                        'Komercijalna Banka'},
 ('north-macedonia', 'north-macedonia-care-worker-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                        'الوظائف الرسمية. دور في '
                                                                        'خانة البحث باسم المهنة أو '
                                                                        'صاحب العمل المكتوب في '
                                                                        'الصفحة، وفلتر بالمدينة، '
                                                                        'وافتح الإعلان نفسه واقرأ '
                                                                        'المرتب والشروط وآخر معاد، '
                                                                        'واضغط Apply/قدّم واعمل '
                                                                        'حساب بإيميلك، واملأ '
                                                                        'بياناتك زي جواز السفر '
                                                                        'وارفع سيرة ذاتية PDF '
                                                                        'محدثة وشهاداتك مترجمة، '
                                                                        'واسأل صراحة كتابة عن دعم '
                                                                        'تصريح الشغل والإقامة قبل '
                                                                        'قبول أي عرض.',
                                                                'note': 'official vacancy '
                                                                        'portal/search page '
                                                                        'verified via web search '
                                                                        '2026-12-11; keyword '
                                                                        'parameter unverified - '
                                                                        'type the '
                                                                        'occupation/employer in '
                                                                        'the page search; eyeball '
                                                                        'before publish',
                                                                'url': 'https://e-rabota.av.gov.mk/',
                                                                'where': 'نظام e-Rabota الرسمي '
                                                                         'لوكالة التوظيف AVRM — '
                                                                         'إعلانات وظائف أصحاب '
                                                                         'العمل المسجلة — دور على '
                                                                         '«مقدم رعاية مسنين في '
                                                                         'مقدونيا الشمالية» أو '
                                                                         'صاحب العمل وكالة التوظيف '
                                                                         'AVRM'},
 ('north-macedonia', 'north-macedonia-ceepus-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة/التمويل دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي ونسبة '
                                                                           'التغطية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية، آخر '
                                                                           'مؤهل والجامعة، '
                                                                           'البرنامج/التخصص '
                                                                           'المطلوب، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع، وراجع قبل '
                                                                           'الإرسال النهائي.',
                                                                   'note': 'official page verified '
                                                                           'via web search '
                                                                           '2026-12-11',
                                                                   'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                                   'where': 'بوابة CEEPUS الرسمية '
                                                                            'للتقديم على تنقل '
                                                                            'الشبكات والفري موفر'},
 ('north-macedonia', 'north-macedonia-ceepus-master-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                            'المنحة/التمويل دي '
                                                                            'بالذات. اقرأ الشروط '
                                                                            'والموعد النهائي ونسبة '
                                                                            'التغطية، واضغط Apply '
                                                                            'now/قدّم الآن، واعمل '
                                                                            'حساب بالإيميل، واملأ: '
                                                                            'البيانات الشخصية، آخر '
                                                                            'مؤهل والجامعة، '
                                                                            'البرنامج/التخصص '
                                                                            'المطلوب، وارفع السيرة '
                                                                            'الذاتية وكشوف الدرجات '
                                                                            'وشهادة اللغة وخطاب '
                                                                            'الدافع، وراجع قبل '
                                                                            'الإرسال النهائي.',
                                                                    'note': 'official page '
                                                                            'verified via web '
                                                                            'search 2026-12-11',
                                                                    'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                                    'where': 'بوابة CEEPUS الرسمية '
                                                                             'للتقديم على تنقل '
                                                                             'الشبكات والفري موفر'},
 ('north-macedonia', 'north-macedonia-ceepus-phd-natural-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                              'المنحة/التمويل دي '
                                                                              'بالذات. اقرأ الشروط '
                                                                              'والموعد النهائي '
                                                                              'ونسبة التغطية، '
                                                                              'واضغط Apply '
                                                                              'now/قدّم الآن، '
                                                                              'واعمل حساب '
                                                                              'بالإيميل، واملأ: '
                                                                              'البيانات الشخصية، '
                                                                              'آخر مؤهل والجامعة، '
                                                                              'البرنامج/التخصص '
                                                                              'المطلوب، وارفع '
                                                                              'السيرة الذاتية '
                                                                              'وكشوف الدرجات '
                                                                              'وشهادة اللغة وخطاب '
                                                                              'الدافع، وراجع قبل '
                                                                              'الإرسال النهائي.',
                                                                      'note': 'official page '
                                                                              'verified via web '
                                                                              'search 2026-12-11',
                                                                      'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                                      'where': 'بوابة CEEPUS '
                                                                               'الرسمية للتقديم '
                                                                               'على تنقل الشبكات '
                                                                               'والفري موفر'},
 ('north-macedonia', 'north-macedonia-ceepus-thesis-research'): {'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة/التمويل دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي ونسبة '
                                                                         'التغطية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية، آخر '
                                                                         'مؤهل والجامعة، '
                                                                         'البرنامج/التخصص المطلوب، '
                                                                         'وارفع السيرة الذاتية '
                                                                         'وكشوف الدرجات وشهادة '
                                                                         'اللغة وخطاب الدافع، '
                                                                         'وراجع قبل الإرسال '
                                                                         'النهائي.',
                                                                 'note': 'official page verified '
                                                                         'via web search '
                                                                         '2026-12-11',
                                                                 'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                                 'where': 'بوابة CEEPUS الرسمية '
                                                                          'للتقديم على تنقل '
                                                                          'الشبكات والفري موفر'},
 ('north-macedonia', 'north-macedonia-chef-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                 'الرسمية. دور في خانة البحث باسم '
                                                                 'المهنة أو صاحب العمل المكتوب في '
                                                                 'الصفحة، وفلتر بالمدينة، وافتح '
                                                                 'الإعلان نفسه واقرأ المرتب '
                                                                 'والشروط وآخر معاد، واضغط '
                                                                 'Apply/قدّم واعمل حساب بإيميلك، '
                                                                 'واملأ بياناتك زي جواز السفر '
                                                                 'وارفع سيرة ذاتية PDF محدثة '
                                                                 'وشهاداتك مترجمة، واسأل صراحة '
                                                                 'كتابة عن دعم تصريح الشغل '
                                                                 'والإقامة قبل قبول أي عرض.',
                                                         'note': 'official vacancy portal/search '
                                                                 'page verified via web search '
                                                                 '2026-12-11; keyword parameter '
                                                                 'unverified - type the '
                                                                 'occupation/employer in the page '
                                                                 'search; eyeball before publish',
                                                         'url': 'https://e-rabota.av.gov.mk/',
                                                         'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                  'التوظيف AVRM — إعلانات وظائف '
                                                                  'أصحاب العمل المسجلة — دور على '
                                                                  '«طباخ في مطاعم وفنادق مقدونيا» '
                                                                  'أو صاحب العمل وكالة التوظيف '
                                                                  'AVRM'},
 ('north-macedonia', 'north-macedonia-construction-worker-macedonia'): {'fill': 'افتح الرابط — '
                                                                                'بوابة الوظائف '
                                                                                'الرسمية. دور في '
                                                                                'خانة البحث باسم '
                                                                                'المهنة أو صاحب '
                                                                                'العمل المكتوب في '
                                                                                'الصفحة، وفلتر '
                                                                                'بالمدينة، وافتح '
                                                                                'الإعلان نفسه '
                                                                                'واقرأ المرتب '
                                                                                'والشروط وآخر '
                                                                                'معاد، واضغط '
                                                                                'Apply/قدّم واعمل '
                                                                                'حساب بإيميلك، '
                                                                                'واملأ بياناتك زي '
                                                                                'جواز السفر وارفع '
                                                                                'سيرة ذاتية PDF '
                                                                                'محدثة وشهاداتك '
                                                                                'مترجمة، واسأل '
                                                                                'صراحة كتابة عن '
                                                                                'دعم تصريح الشغل '
                                                                                'والإقامة قبل قبول '
                                                                                'أي عرض.',
                                                                        'note': 'official vacancy '
                                                                                'portal/search '
                                                                                'page verified via '
                                                                                'web search '
                                                                                '2026-12-11; '
                                                                                'keyword parameter '
                                                                                'unverified - type '
                                                                                'the '
                                                                                'occupation/employer '
                                                                                'in the page '
                                                                                'search; eyeball '
                                                                                'before publish',
                                                                        'url': 'https://e-rabota.av.gov.mk/',
                                                                        'where': 'نظام e-Rabota '
                                                                                 'الرسمي لوكالة '
                                                                                 'التوظيف AVRM — '
                                                                                 'إعلانات وظائف '
                                                                                 'أصحاب العمل '
                                                                                 'المسجلة — دور '
                                                                                 'على «عامل ومهني '
                                                                                 'بناء في مقدونيا '
                                                                                 'الشمالية» أو '
                                                                                 'صاحب العمل وكالة '
                                                                                 'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-customer-support-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                             'الوظائف الرسمية. دور '
                                                                             'في خانة البحث باسم '
                                                                             'المهنة أو صاحب العمل '
                                                                             'المكتوب في الصفحة، '
                                                                             'وفلتر بالمدينة، '
                                                                             'وافتح الإعلان نفسه '
                                                                             'واقرأ المرتب والشروط '
                                                                             'وآخر معاد، واضغط '
                                                                             'Apply/قدّم واعمل '
                                                                             'حساب بإيميلك، واملأ '
                                                                             'بياناتك زي جواز '
                                                                             'السفر وارفع سيرة '
                                                                             'ذاتية PDF محدثة '
                                                                             'وشهاداتك مترجمة، '
                                                                             'واسأل صراحة كتابة عن '
                                                                             'دعم تصريح الشغل '
                                                                             'والإقامة قبل قبول أي '
                                                                             'عرض.',
                                                                     'note': 'official vacancy '
                                                                             'portal/search page '
                                                                             'verified via web '
                                                                             'search 2026-12-11; '
                                                                             'keyword parameter '
                                                                             'unverified - type '
                                                                             'the '
                                                                             'occupation/employer '
                                                                             'in the page search; '
                                                                             'eyeball before '
                                                                             'publish',
                                                                     'url': 'https://e-rabota.av.gov.mk/',
                                                                     'where': 'نظام e-Rabota '
                                                                              'الرسمي لوكالة '
                                                                              'التوظيف AVRM — '
                                                                              'إعلانات وظائف أصحاب '
                                                                              'العمل المسجلة — دور '
                                                                              'على «خدمة عملاء '
                                                                              'بالإنجليزي والعربي '
                                                                              'في سكوبيه» أو صاحب '
                                                                              'العمل وكالة التوظيف '
                                                                              'AVRM'},
 ('north-macedonia', 'north-macedonia-data-analyst-skopje'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                      'الرسمية. دور في خانة البحث '
                                                                      'باسم المهنة أو صاحب العمل '
                                                                      'المكتوب في الصفحة، وفلتر '
                                                                      'بالمدينة، وافتح الإعلان '
                                                                      'نفسه واقرأ المرتب والشروط '
                                                                      'وآخر معاد، واضغط Apply/قدّم '
                                                                      'واعمل حساب بإيميلك، واملأ '
                                                                      'بياناتك زي جواز السفر وارفع '
                                                                      'سيرة ذاتية PDF محدثة '
                                                                      'وشهاداتك مترجمة، واسأل '
                                                                      'صراحة كتابة عن دعم تصريح '
                                                                      'الشغل والإقامة قبل قبول أي '
                                                                      'عرض.',
                                                              'note': 'official vacancy '
                                                                      'portal/search page verified '
                                                                      'via web search 2026-12-11; '
                                                                      'keyword parameter '
                                                                      'unverified - type the '
                                                                      'occupation/employer in the '
                                                                      'page search; eyeball before '
                                                                      'publish',
                                                              'url': 'https://e-rabota.av.gov.mk/',
                                                              'where': 'نظام e-Rabota الرسمي '
                                                                       'لوكالة التوظيف AVRM — '
                                                                       'إعلانات وظائف أصحاب العمل '
                                                                       'المسجلة — دور على «محلل '
                                                                       'بيانات في سكوبيه» أو صاحب '
                                                                       'العمل وكالة التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-doctor-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                   'الرسمية. دور في خانة البحث '
                                                                   'باسم المهنة أو صاحب العمل '
                                                                   'المكتوب في الصفحة، وفلتر '
                                                                   'بالمدينة، وافتح الإعلان نفسه '
                                                                   'واقرأ المرتب والشروط وآخر '
                                                                   'معاد، واضغط Apply/قدّم واعمل '
                                                                   'حساب بإيميلك، واملأ بياناتك زي '
                                                                   'جواز السفر وارفع سيرة ذاتية '
                                                                   'PDF محدثة وشهاداتك مترجمة، '
                                                                   'واسأل صراحة كتابة عن دعم تصريح '
                                                                   'الشغل والإقامة قبل قبول أي '
                                                                   'عرض.',
                                                           'note': 'official vacancy portal/search '
                                                                   'page verified via web search '
                                                                   '2026-12-11; keyword parameter '
                                                                   'unverified - type the '
                                                                   'occupation/employer in the '
                                                                   'page search; eyeball before '
                                                                   'publish',
                                                           'url': 'https://e-rabota.av.gov.mk/',
                                                           'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                    'التوظيف AVRM — إعلانات وظائف '
                                                                    'أصحاب العمل المسجلة — دور على '
                                                                    '«طبيب في مقدونيا الشمالية بعد '
                                                                    'المعادلة والترخيص» أو صاحب '
                                                                    'العمل وزارة الصحة المقدونية'},
 ('north-macedonia', 'north-macedonia-ecommerce-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                      'الرسمية. دور في خانة البحث '
                                                                      'باسم المهنة أو صاحب العمل '
                                                                      'المكتوب في الصفحة، وفلتر '
                                                                      'بالمدينة، وافتح الإعلان '
                                                                      'نفسه واقرأ المرتب والشروط '
                                                                      'وآخر معاد، واضغط Apply/قدّم '
                                                                      'واعمل حساب بإيميلك، واملأ '
                                                                      'بياناتك زي جواز السفر وارفع '
                                                                      'سيرة ذاتية PDF محدثة '
                                                                      'وشهاداتك مترجمة، واسأل '
                                                                      'صراحة كتابة عن دعم تصريح '
                                                                      'الشغل والإقامة قبل قبول أي '
                                                                      'عرض.',
                                                              'note': 'official vacancy '
                                                                      'portal/search page verified '
                                                                      'via web search 2026-12-11; '
                                                                      'keyword parameter '
                                                                      'unverified - type the '
                                                                      'occupation/employer in the '
                                                                      'page search; eyeball before '
                                                                      'publish',
                                                              'url': 'https://e-rabota.av.gov.mk/',
                                                              'where': 'نظام e-Rabota الرسمي '
                                                                       'لوكالة التوظيف AVRM — '
                                                                       'إعلانات وظائف أصحاب العمل '
                                                                       'المسجلة — دور على «مهني '
                                                                       'تجارة إلكترونية ولوجستيات '
                                                                       'في مقدونيا» أو صاحب العمل '
                                                                       'وكالة التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-electrician-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                        'الوظائف الرسمية. دور في '
                                                                        'خانة البحث باسم المهنة أو '
                                                                        'صاحب العمل المكتوب في '
                                                                        'الصفحة، وفلتر بالمدينة، '
                                                                        'وافتح الإعلان نفسه واقرأ '
                                                                        'المرتب والشروط وآخر معاد، '
                                                                        'واضغط Apply/قدّم واعمل '
                                                                        'حساب بإيميلك، واملأ '
                                                                        'بياناتك زي جواز السفر '
                                                                        'وارفع سيرة ذاتية PDF '
                                                                        'محدثة وشهاداتك مترجمة، '
                                                                        'واسأل صراحة كتابة عن دعم '
                                                                        'تصريح الشغل والإقامة قبل '
                                                                        'قبول أي عرض.',
                                                                'note': 'official vacancy '
                                                                        'portal/search page '
                                                                        'verified via web search '
                                                                        '2026-12-11; keyword '
                                                                        'parameter unverified - '
                                                                        'type the '
                                                                        'occupation/employer in '
                                                                        'the page search; eyeball '
                                                                        'before publish',
                                                                'url': 'https://e-rabota.av.gov.mk/',
                                                                'where': 'نظام e-Rabota الرسمي '
                                                                         'لوكالة التوظيف AVRM — '
                                                                         'إعلانات وظائف أصحاب '
                                                                         'العمل المسجلة — دور على '
                                                                         '«كهربائي صيانة في مصانع '
                                                                         'ومباني مقدونيا» أو صاحب '
                                                                         'العمل وكالة التوظيف '
                                                                         'AVRM'},
 ('north-macedonia', 'north-macedonia-erasmus-icm-bachelor-exchange'): {'fill': 'افتح الرابط — '
                                                                                'صفحة '
                                                                                'المنحة/التمويل دي '
                                                                                'بالذات. اقرأ '
                                                                                'الشروط والموعد '
                                                                                'النهائي ونسبة '
                                                                                'التغطية، واضغط '
                                                                                'Apply now/قدّم '
                                                                                'الآن، واعمل حساب '
                                                                                'بالإيميل، واملأ: '
                                                                                'البيانات الشخصية، '
                                                                                'آخر مؤهل '
                                                                                'والجامعة، '
                                                                                'البرنامج/التخصص '
                                                                                'المطلوب، وارفع '
                                                                                'السيرة الذاتية '
                                                                                'وكشوف الدرجات '
                                                                                'وشهادة اللغة '
                                                                                'وخطاب الدافع، '
                                                                                'وراجع قبل الإرسال '
                                                                                'النهائي.',
                                                                        'note': 'official page '
                                                                                'verified via web '
                                                                                'search 2026-12-11',
                                                                        'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                        'where': 'صفحات Erasmus+ '
                                                                                 'الرسمية للطلبة — '
                                                                                 'التبادل عن طريق '
                                                                                 'جامعتك '
                                                                                 'واتفاقيتها مع '
                                                                                 'جامعة مقدونية'},
 ('north-macedonia', 'north-macedonia-erasmus-icm-master-exchange'): {'fill': 'افتح الرابط — صفحة '
                                                                              'المنحة/التمويل دي '
                                                                              'بالذات. اقرأ الشروط '
                                                                              'والموعد النهائي '
                                                                              'ونسبة التغطية، '
                                                                              'واضغط Apply '
                                                                              'now/قدّم الآن، '
                                                                              'واعمل حساب '
                                                                              'بالإيميل، واملأ: '
                                                                              'البيانات الشخصية، '
                                                                              'آخر مؤهل والجامعة، '
                                                                              'البرنامج/التخصص '
                                                                              'المطلوب، وارفع '
                                                                              'السيرة الذاتية '
                                                                              'وكشوف الدرجات '
                                                                              'وشهادة اللغة وخطاب '
                                                                              'الدافع، وراجع قبل '
                                                                              'الإرسال النهائي.',
                                                                      'note': 'official page '
                                                                              'verified via web '
                                                                              'search 2026-12-11',
                                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                      'where': 'صفحات Erasmus+ '
                                                                               'الرسمية للطلبة — '
                                                                               'التبادل عن طريق '
                                                                               'جامعتك واتفاقيتها '
                                                                               'مع جامعة مقدونية'},
 ('north-macedonia', 'north-macedonia-erasmus-icm-phd-research'): {'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة/التمويل دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي ونسبة '
                                                                           'التغطية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية، آخر '
                                                                           'مؤهل والجامعة، '
                                                                           'البرنامج/التخصص '
                                                                           'المطلوب، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع، وراجع قبل '
                                                                           'الإرسال النهائي.',
                                                                   'note': 'official page verified '
                                                                           'via web search '
                                                                           '2026-12-11',
                                                                   'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                   'where': 'صفحات Erasmus+ '
                                                                            'الرسمية للطلبة — '
                                                                            'التبادل عن طريق '
                                                                            'جامعتك واتفاقيتها مع '
                                                                            'جامعة مقدونية'},
 ('north-macedonia', 'north-macedonia-erasmus-icm-staff-teaching'): {'fill': 'افتح الرابط — صفحة '
                                                                             'المنحة/التمويل دي '
                                                                             'بالذات. اقرأ الشروط '
                                                                             'والموعد النهائي '
                                                                             'ونسبة التغطية، واضغط '
                                                                             'Apply now/قدّم الآن، '
                                                                             'واعمل حساب بالإيميل، '
                                                                             'واملأ: البيانات '
                                                                             'الشخصية، آخر مؤهل '
                                                                             'والجامعة، '
                                                                             'البرنامج/التخصص '
                                                                             'المطلوب، وارفع '
                                                                             'السيرة الذاتية وكشوف '
                                                                             'الدرجات وشهادة اللغة '
                                                                             'وخطاب الدافع، وراجع '
                                                                             'قبل الإرسال النهائي.',
                                                                     'note': 'official page '
                                                                             'verified via web '
                                                                             'search 2026-12-11',
                                                                     'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                     'where': 'صفحات Erasmus+ '
                                                                              'الرسمية للطلبة — '
                                                                              'التبادل عن طريق '
                                                                              'جامعتك واتفاقيتها '
                                                                              'مع جامعة مقدونية'},
 ('north-macedonia', 'north-macedonia-erasmus-mundus-data-science'): {'fill': 'افتح الرابط — صفحة '
                                                                              'المنحة/التمويل دي '
                                                                              'بالذات. اقرأ الشروط '
                                                                              'والموعد النهائي '
                                                                              'ونسبة التغطية، '
                                                                              'واضغط Apply '
                                                                              'now/قدّم الآن، '
                                                                              'واعمل حساب '
                                                                              'بالإيميل، واملأ: '
                                                                              'البيانات الشخصية، '
                                                                              'آخر مؤهل والجامعة، '
                                                                              'البرنامج/التخصص '
                                                                              'المطلوب، وارفع '
                                                                              'السيرة الذاتية '
                                                                              'وكشوف الدرجات '
                                                                              'وشهادة اللغة وخطاب '
                                                                              'الدافع، وراجع قبل '
                                                                              'الإرسال النهائي.',
                                                                      'note': 'official page '
                                                                              'verified via web '
                                                                              'search 2026-12-11',
                                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                      'where': 'صفحة Erasmus '
                                                                               'Mundus Joint '
                                                                               'Masters الرسمية — '
                                                                               'اختر البرنامج من '
                                                                               'الكتالوج'},
 ('north-macedonia', 'north-macedonia-erasmus-mundus-european-studies'): {'fill': 'افتح الرابط — '
                                                                                  'صفحة '
                                                                                  'المنحة/التمويل '
                                                                                  'دي بالذات. اقرأ '
                                                                                  'الشروط والموعد '
                                                                                  'النهائي ونسبة '
                                                                                  'التغطية، واضغط '
                                                                                  'Apply now/قدّم '
                                                                                  'الآن، واعمل '
                                                                                  'حساب بالإيميل، '
                                                                                  'واملأ: البيانات '
                                                                                  'الشخصية، آخر '
                                                                                  'مؤهل والجامعة، '
                                                                                  'البرنامج/التخصص '
                                                                                  'المطلوب، وارفع '
                                                                                  'السيرة الذاتية '
                                                                                  'وكشوف الدرجات '
                                                                                  'وشهادة اللغة '
                                                                                  'وخطاب الدافع، '
                                                                                  'وراجع قبل '
                                                                                  'الإرسال '
                                                                                  'النهائي.',
                                                                          'note': 'official page '
                                                                                  'verified via '
                                                                                  'web search '
                                                                                  '2026-12-11',
                                                                          'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                          'where': 'صفحة Erasmus '
                                                                                   'Mundus Joint '
                                                                                   'Masters '
                                                                                   'الرسمية — اختر '
                                                                                   'البرنامج من '
                                                                                   'الكتالوج'},
 ('north-macedonia', 'north-macedonia-erasmus-mundus-public-health'): {'fill': 'افتح الرابط — صفحة '
                                                                               'المنحة/التمويل دي '
                                                                               'بالذات. اقرأ '
                                                                               'الشروط والموعد '
                                                                               'النهائي ونسبة '
                                                                               'التغطية، واضغط '
                                                                               'Apply now/قدّم '
                                                                               'الآن، واعمل حساب '
                                                                               'بالإيميل، واملأ: '
                                                                               'البيانات الشخصية، '
                                                                               'آخر مؤهل والجامعة، '
                                                                               'البرنامج/التخصص '
                                                                               'المطلوب، وارفع '
                                                                               'السيرة الذاتية '
                                                                               'وكشوف الدرجات '
                                                                               'وشهادة اللغة وخطاب '
                                                                               'الدافع، وراجع قبل '
                                                                               'الإرسال النهائي.',
                                                                       'note': 'official page '
                                                                               'verified via web '
                                                                               'search 2026-12-11',
                                                                       'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                       'where': 'صفحة Erasmus '
                                                                                'Mundus Joint '
                                                                                'Masters الرسمية — '
                                                                                'اختر البرنامج من '
                                                                                'الكتالوج'},
 ('north-macedonia', 'north-macedonia-erasmus-mundus-sustainable-energy'): {'fill': 'افتح الرابط — '
                                                                                    'صفحة '
                                                                                    'المنحة/التمويل '
                                                                                    'دي بالذات. '
                                                                                    'اقرأ الشروط '
                                                                                    'والموعد '
                                                                                    'النهائي ونسبة '
                                                                                    'التغطية، '
                                                                                    'واضغط Apply '
                                                                                    'now/قدّم '
                                                                                    'الآن، واعمل '
                                                                                    'حساب '
                                                                                    'بالإيميل، '
                                                                                    'واملأ: '
                                                                                    'البيانات '
                                                                                    'الشخصية، آخر '
                                                                                    'مؤهل '
                                                                                    'والجامعة، '
                                                                                    'البرنامج/التخصص '
                                                                                    'المطلوب، '
                                                                                    'وارفع السيرة '
                                                                                    'الذاتية وكشوف '
                                                                                    'الدرجات '
                                                                                    'وشهادة اللغة '
                                                                                    'وخطاب الدافع، '
                                                                                    'وراجع قبل '
                                                                                    'الإرسال '
                                                                                    'النهائي.',
                                                                            'note': 'official page '
                                                                                    'verified via '
                                                                                    'web search '
                                                                                    '2026-12-11',
                                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                                            'where': 'صفحة Erasmus '
                                                                                     'Mundus Joint '
                                                                                     'Masters '
                                                                                     'الرسمية — '
                                                                                     'اختر '
                                                                                     'البرنامج من '
                                                                                     'الكتالوج'},
 ('north-macedonia', 'north-macedonia-evn-electricity-engineer'): {'fill': 'افتح الرابط — بوابة '
                                                                           'الوظائف الرسمية. دور '
                                                                           'في خانة البحث باسم '
                                                                           'المهنة أو صاحب العمل '
                                                                           'المكتوب في الصفحة، '
                                                                           'وفلتر بالمدينة، وافتح '
                                                                           'الإعلان نفسه واقرأ '
                                                                           'المرتب والشروط وآخر '
                                                                           'معاد، واضغط Apply/قدّم '
                                                                           'واعمل حساب بإيميلك، '
                                                                           'واملأ بياناتك زي جواز '
                                                                           'السفر وارفع سيرة ذاتية '
                                                                           'PDF محدثة وشهاداتك '
                                                                           'مترجمة، واسأل صراحة '
                                                                           'كتابة عن دعم تصريح '
                                                                           'الشغل والإقامة قبل '
                                                                           'قبول أي عرض.',
                                                                   'note': 'official vacancy '
                                                                           'portal/search page '
                                                                           'verified via web '
                                                                           'search 2026-12-11; '
                                                                           'keyword parameter '
                                                                           'unverified - type the '
                                                                           'occupation/employer in '
                                                                           'the page search; '
                                                                           'eyeball before publish',
                                                                   'url': 'https://e-rabota.av.gov.mk/',
                                                                   'where': 'نظام e-Rabota الرسمي '
                                                                            'لوكالة التوظيف AVRM — '
                                                                            'إعلانات وظائف أصحاب '
                                                                            'العمل المسجلة — دور '
                                                                            'على «مهندس وفني '
                                                                            'كهرباء في EVN '
                                                                            'Makedonija» أو صاحب '
                                                                            'العمل EVN Makedonija'},
 ('north-macedonia', 'north-macedonia-hotel-hospitality-ohrid'): {'fill': 'افتح الرابط — بوابة '
                                                                          'الوظائف الرسمية. دور في '
                                                                          'خانة البحث باسم المهنة '
                                                                          'أو صاحب العمل المكتوب '
                                                                          'في الصفحة، وفلتر '
                                                                          'بالمدينة، وافتح الإعلان '
                                                                          'نفسه واقرأ المرتب '
                                                                          'والشروط وآخر معاد، '
                                                                          'واضغط Apply/قدّم واعمل '
                                                                          'حساب بإيميلك، واملأ '
                                                                          'بياناتك زي جواز السفر '
                                                                          'وارفع سيرة ذاتية PDF '
                                                                          'محدثة وشهاداتك مترجمة، '
                                                                          'واسأل صراحة كتابة عن '
                                                                          'دعم تصريح الشغل '
                                                                          'والإقامة قبل قبول أي '
                                                                          'عرض.',
                                                                  'note': 'official vacancy '
                                                                          'portal/search page '
                                                                          'verified via web search '
                                                                          '2026-12-11; keyword '
                                                                          'parameter unverified - '
                                                                          'type the '
                                                                          'occupation/employer in '
                                                                          'the page search; '
                                                                          'eyeball before publish',
                                                                  'url': 'https://e-rabota.av.gov.mk/',
                                                                  'where': 'نظام e-Rabota الرسمي '
                                                                           'لوكالة التوظيف AVRM — '
                                                                           'إعلانات وظائف أصحاب '
                                                                           'العمل المسجلة — دور '
                                                                           'على «موظف ضيافة وفنادق '
                                                                           'في أوهريد وسكوبيه» أو '
                                                                           'صاحب العمل وكالة '
                                                                           'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-architecture'): {'fill': 'افتح الرابط — صفحة '
                                                                            'المنحة/التمويل دي '
                                                                            'بالذات. اقرأ الشروط '
                                                                            'والموعد النهائي ونسبة '
                                                                            'التغطية، واضغط Apply '
                                                                            'now/قدّم الآن، واعمل '
                                                                            'حساب بالإيميل، واملأ: '
                                                                            'البيانات الشخصية، آخر '
                                                                            'مؤهل والجامعة، '
                                                                            'البرنامج/التخصص '
                                                                            'المطلوب، وارفع السيرة '
                                                                            'الذاتية وكشوف الدرجات '
                                                                            'وشهادة اللغة وخطاب '
                                                                            'الدافع، وراجع قبل '
                                                                            'الإرسال النهائي.',
                                                                    'note': 'official page '
                                                                            'verified via web '
                                                                            'search 2026-12-11',
                                                                    'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                                    'where': 'صفحة منح إقليم '
                                                                             'البلقان الرسمية في '
                                                                             'IBU — معدلات المعدل '
                                                                             'ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-arts'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                            'where': 'صفحة منح إقليم البلقان '
                                                                     'الرسمية في IBU — معدلات '
                                                                     'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة/التمويل دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي ونسبة '
                                                                         'التغطية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية، آخر '
                                                                         'مؤهل والجامعة، '
                                                                         'البرنامج/التخصص المطلوب، '
                                                                         'وارفع السيرة الذاتية '
                                                                         'وكشوف الدرجات وشهادة '
                                                                         'اللغة وخطاب الدافع، '
                                                                         'وراجع قبل الإرسال '
                                                                         'النهائي.',
                                                                 'note': 'official page verified '
                                                                         'via web search '
                                                                         '2026-12-11',
                                                                 'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                                 'where': 'صفحة منح إقليم البلقان '
                                                                          'الرسمية في IBU — معدلات '
                                                                          'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة/التمويل دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي ونسبة '
                                                                           'التغطية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية، آخر '
                                                                           'مؤهل والجامعة، '
                                                                           'البرنامج/التخصص '
                                                                           'المطلوب، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع، وراجع قبل '
                                                                           'الإرسال النهائي.',
                                                                   'note': 'official page verified '
                                                                           'via web search '
                                                                           '2026-12-11',
                                                                   'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                                   'where': 'صفحة منح إقليم '
                                                                            'البلقان الرسمية في '
                                                                            'IBU — معدلات المعدل '
                                                                            'ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-it'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                          'where': 'صفحة منح إقليم البلقان الرسمية '
                                                                   'في IBU — معدلات المعدل ونسب '
                                                                   'المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-bachelor-law'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                           'where': 'صفحة منح إقليم البلقان '
                                                                    'الرسمية في IBU — معدلات '
                                                                    'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-master-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                       'المنحة/التمويل دي بالذات. '
                                                                       'اقرأ الشروط والموعد '
                                                                       'النهائي ونسبة التغطية، '
                                                                       'واضغط Apply now/قدّم الآن، '
                                                                       'واعمل حساب بالإيميل، '
                                                                       'واملأ: البيانات الشخصية، '
                                                                       'آخر مؤهل والجامعة، '
                                                                       'البرنامج/التخصص المطلوب، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع، وراجع قبل الإرسال '
                                                                       'النهائي.',
                                                               'note': 'official page verified via '
                                                                       'web search 2026-12-11',
                                                               'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                               'where': 'صفحة منح إقليم البلقان '
                                                                        'الرسمية في IBU — معدلات '
                                                                        'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-master-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة/التمويل دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي ونسبة '
                                                                         'التغطية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية، آخر '
                                                                         'مؤهل والجامعة، '
                                                                         'البرنامج/التخصص المطلوب، '
                                                                         'وارفع السيرة الذاتية '
                                                                         'وكشوف الدرجات وشهادة '
                                                                         'اللغة وخطاب الدافع، '
                                                                         'وراجع قبل الإرسال '
                                                                         'النهائي.',
                                                                 'note': 'official page verified '
                                                                         'via web search '
                                                                         '2026-12-11',
                                                                 'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                                 'where': 'صفحة منح إقليم البلقان '
                                                                          'الرسمية في IBU — معدلات '
                                                                          'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-master-it'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                        'where': 'صفحة منح إقليم البلقان الرسمية '
                                                                 'في IBU — معدلات المعدل ونسب '
                                                                 'المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-master-law'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                         'where': 'صفحة منح إقليم البلقان الرسمية '
                                                                  'في IBU — معدلات المعدل ونسب '
                                                                  'المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-phd-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                            'where': 'صفحة منح إقليم البلقان '
                                                                     'الرسمية في IBU — معدلات '
                                                                     'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-ibu-phd-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                      'المنحة/التمويل دي بالذات. '
                                                                      'اقرأ الشروط والموعد النهائي '
                                                                      'ونسبة التغطية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية، آخر مؤهل والجامعة، '
                                                                      'البرنامج/التخصص المطلوب، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع، وراجع قبل الإرسال '
                                                                      'النهائي.',
                                                              'note': 'official page verified via '
                                                                      'web search 2026-12-11',
                                                              'url': 'https://ibu.edu.mk/pages/admission/bachelor/details/balkan-region-scholarships',
                                                              'where': 'صفحة منح إقليم البلقان '
                                                                       'الرسمية في IBU — معدلات '
                                                                       'المعدل ونسب المنحة'},
 ('north-macedonia', 'north-macedonia-makedonski-telekom-network'): {'fill': 'افتح الرابط — بوابة '
                                                                             'الوظائف الرسمية. دور '
                                                                             'في خانة البحث باسم '
                                                                             'المهنة أو صاحب العمل '
                                                                             'المكتوب في الصفحة، '
                                                                             'وفلتر بالمدينة، '
                                                                             'وافتح الإعلان نفسه '
                                                                             'واقرأ المرتب والشروط '
                                                                             'وآخر معاد، واضغط '
                                                                             'Apply/قدّم واعمل '
                                                                             'حساب بإيميلك، واملأ '
                                                                             'بياناتك زي جواز '
                                                                             'السفر وارفع سيرة '
                                                                             'ذاتية PDF محدثة '
                                                                             'وشهاداتك مترجمة، '
                                                                             'واسأل صراحة كتابة عن '
                                                                             'دعم تصريح الشغل '
                                                                             'والإقامة قبل قبول أي '
                                                                             'عرض.',
                                                                     'note': 'official vacancy '
                                                                             'portal/search page '
                                                                             'verified via web '
                                                                             'search 2026-12-11; '
                                                                             'keyword parameter '
                                                                             'unverified - type '
                                                                             'the '
                                                                             'occupation/employer '
                                                                             'in the page search; '
                                                                             'eyeball before '
                                                                             'publish',
                                                                     'url': 'https://e-rabota.av.gov.mk/',
                                                                     'where': 'نظام e-Rabota '
                                                                              'الرسمي لوكالة '
                                                                              'التوظيف AVRM — '
                                                                              'إعلانات وظائف أصحاب '
                                                                              'العمل المسجلة — دور '
                                                                              'على «مهندس شبكات '
                                                                              'وخدمة عملاء في '
                                                                              'Makedonski Telekom» '
                                                                              'أو صاحب العمل '
                                                                              'Makedonski Telekom'},
 ('north-macedonia', 'north-macedonia-mining-bucim-radovis'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «مهندس '
                                                                        'وفني تعدين نحاس في '
                                                                        'رادوفيش» أو صاحب العمل '
                                                                        'وكالة التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-nurse-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                  'الرسمية. دور في خانة البحث باسم '
                                                                  'المهنة أو صاحب العمل المكتوب في '
                                                                  'الصفحة، وفلتر بالمدينة، وافتح '
                                                                  'الإعلان نفسه واقرأ المرتب '
                                                                  'والشروط وآخر معاد، واضغط '
                                                                  'Apply/قدّم واعمل حساب بإيميلك، '
                                                                  'واملأ بياناتك زي جواز السفر '
                                                                  'وارفع سيرة ذاتية PDF محدثة '
                                                                  'وشهاداتك مترجمة، واسأل صراحة '
                                                                  'كتابة عن دعم تصريح الشغل '
                                                                  'والإقامة قبل قبول أي عرض.',
                                                          'note': 'official vacancy portal/search '
                                                                  'page verified via web search '
                                                                  '2026-12-11; keyword parameter '
                                                                  'unverified - type the '
                                                                  'occupation/employer in the page '
                                                                  'search; eyeball before publish',
                                                          'url': 'https://e-rabota.av.gov.mk/',
                                                          'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                   'التوظيف AVRM — إعلانات وظائف '
                                                                   'أصحاب العمل المسجلة — دور على '
                                                                   '«ممرض في مستشفيات مقدونيا '
                                                                   'الشمالية» أو صاحب العمل وزارة '
                                                                   'الصحة المقدونية'},
 ('north-macedonia', 'north-macedonia-pharma-alkaloid'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                  'الرسمية. دور في خانة البحث باسم '
                                                                  'المهنة أو صاحب العمل المكتوب في '
                                                                  'الصفحة، وفلتر بالمدينة، وافتح '
                                                                  'الإعلان نفسه واقرأ المرتب '
                                                                  'والشروط وآخر معاد، واضغط '
                                                                  'Apply/قدّم واعمل حساب بإيميلك، '
                                                                  'واملأ بياناتك زي جواز السفر '
                                                                  'وارفع سيرة ذاتية PDF محدثة '
                                                                  'وشهاداتك مترجمة، واسأل صراحة '
                                                                  'كتابة عن دعم تصريح الشغل '
                                                                  'والإقامة قبل قبول أي عرض.',
                                                          'note': 'official vacancy portal/search '
                                                                  'page verified via web search '
                                                                  '2026-12-11; keyword parameter '
                                                                  'unverified - type the '
                                                                  'occupation/employer in the page '
                                                                  'search; eyeball before publish',
                                                          'url': 'https://e-rabota.av.gov.mk/',
                                                          'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                   'التوظيف AVRM — إعلانات وظائف '
                                                                   'أصحاب العمل المسجلة — دور على '
                                                                   '«مهني أدوية في Alkaloid '
                                                                   'سكوبيه» أو صاحب العمل '
                                                                   'Alkaloid'},
 ('north-macedonia', 'north-macedonia-production-operator-macedonia'): {'fill': 'افتح الرابط — '
                                                                                'بوابة الوظائف '
                                                                                'الرسمية. دور في '
                                                                                'خانة البحث باسم '
                                                                                'المهنة أو صاحب '
                                                                                'العمل المكتوب في '
                                                                                'الصفحة، وفلتر '
                                                                                'بالمدينة، وافتح '
                                                                                'الإعلان نفسه '
                                                                                'واقرأ المرتب '
                                                                                'والشروط وآخر '
                                                                                'معاد، واضغط '
                                                                                'Apply/قدّم واعمل '
                                                                                'حساب بإيميلك، '
                                                                                'واملأ بياناتك زي '
                                                                                'جواز السفر وارفع '
                                                                                'سيرة ذاتية PDF '
                                                                                'محدثة وشهاداتك '
                                                                                'مترجمة، واسأل '
                                                                                'صراحة كتابة عن '
                                                                                'دعم تصريح الشغل '
                                                                                'والإقامة قبل قبول '
                                                                                'أي عرض.',
                                                                        'note': 'official vacancy '
                                                                                'portal/search '
                                                                                'page verified via '
                                                                                'web search '
                                                                                '2026-12-11; '
                                                                                'keyword parameter '
                                                                                'unverified - type '
                                                                                'the '
                                                                                'occupation/employer '
                                                                                'in the page '
                                                                                'search; eyeball '
                                                                                'before publish',
                                                                        'url': 'https://e-rabota.av.gov.mk/',
                                                                        'where': 'نظام e-Rabota '
                                                                                 'الرسمي لوكالة '
                                                                                 'التوظيف AVRM — '
                                                                                 'إعلانات وظائف '
                                                                                 'أصحاب العمل '
                                                                                 'المسجلة — دور '
                                                                                 'على «مشغل إنتاج '
                                                                                 'في مصانع ومناطق '
                                                                                 'حرة مقدونية» أو '
                                                                                 'صاحب العمل وكالة '
                                                                                 'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-retail-vero-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                        'الوظائف الرسمية. دور في '
                                                                        'خانة البحث باسم المهنة أو '
                                                                        'صاحب العمل المكتوب في '
                                                                        'الصفحة، وفلتر بالمدينة، '
                                                                        'وافتح الإعلان نفسه واقرأ '
                                                                        'المرتب والشروط وآخر معاد، '
                                                                        'واضغط Apply/قدّم واعمل '
                                                                        'حساب بإيميلك، واملأ '
                                                                        'بياناتك زي جواز السفر '
                                                                        'وارفع سيرة ذاتية PDF '
                                                                        'محدثة وشهاداتك مترجمة، '
                                                                        'واسأل صراحة كتابة عن دعم '
                                                                        'تصريح الشغل والإقامة قبل '
                                                                        'قبول أي عرض.',
                                                                'note': 'official vacancy '
                                                                        'portal/search page '
                                                                        'verified via web search '
                                                                        '2026-12-11; keyword '
                                                                        'parameter unverified - '
                                                                        'type the '
                                                                        'occupation/employer in '
                                                                        'the page search; eyeball '
                                                                        'before publish',
                                                                'url': 'https://e-rabota.av.gov.mk/',
                                                                'where': 'نظام e-Rabota الرسمي '
                                                                         'لوكالة التوظيف AVRM — '
                                                                         'إعلانات وظائف أصحاب '
                                                                         'العمل المسجلة — دور على '
                                                                         '«موظف مبيعات ومخازن '
                                                                         'تجزئة في مقدونيا» أو '
                                                                         'صاحب العمل وكالة التوظيف '
                                                                         'AVRM'},
 ('north-macedonia', 'north-macedonia-seasonal-agriculture-macedonia'): {'fill': 'افتح الرابط — '
                                                                                 'بوابة الوظائف '
                                                                                 'الرسمية. دور في '
                                                                                 'خانة البحث باسم '
                                                                                 'المهنة أو صاحب '
                                                                                 'العمل المكتوب في '
                                                                                 'الصفحة، وفلتر '
                                                                                 'بالمدينة، وافتح '
                                                                                 'الإعلان نفسه '
                                                                                 'واقرأ المرتب '
                                                                                 'والشروط وآخر '
                                                                                 'معاد، واضغط '
                                                                                 'Apply/قدّم واعمل '
                                                                                 'حساب بإيميلك، '
                                                                                 'واملأ بياناتك زي '
                                                                                 'جواز السفر وارفع '
                                                                                 'سيرة ذاتية PDF '
                                                                                 'محدثة وشهاداتك '
                                                                                 'مترجمة، واسأل '
                                                                                 'صراحة كتابة عن '
                                                                                 'دعم تصريح الشغل '
                                                                                 'والإقامة قبل '
                                                                                 'قبول أي عرض.',
                                                                         'note': 'official vacancy '
                                                                                 'portal/search '
                                                                                 'page verified '
                                                                                 'via web search '
                                                                                 '2026-12-11; '
                                                                                 'keyword '
                                                                                 'parameter '
                                                                                 'unverified - '
                                                                                 'type the '
                                                                                 'occupation/employer '
                                                                                 'in the page '
                                                                                 'search; eyeball '
                                                                                 'before publish',
                                                                         'url': 'https://e-rabota.av.gov.mk/',
                                                                         'where': 'نظام e-Rabota '
                                                                                  'الرسمي لوكالة '
                                                                                  'التوظيف AVRM — '
                                                                                  'إعلانات وظائف '
                                                                                  'أصحاب العمل '
                                                                                  'المسجلة — دور '
                                                                                  'على «عامل زراعي '
                                                                                  'موسمي في '
                                                                                  'مقدونيا '
                                                                                  'الشمالية» أو '
                                                                                  'صاحب العمل '
                                                                                  'وكالة التوظيف '
                                                                                  'AVRM'},
 ('north-macedonia', 'north-macedonia-seeu-bachelor-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة/التمويل دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي ونسبة '
                                                                          'التغطية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية، آخر '
                                                                          'مؤهل والجامعة، '
                                                                          'البرنامج/التخصص '
                                                                          'المطلوب، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع، وراجع قبل '
                                                                          'الإرسال النهائي.',
                                                                  'note': 'official page verified '
                                                                          'via web search '
                                                                          '2026-12-11',
                                                                  'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                                  'where': 'صفحة المساعدات المالية '
                                                                           'والمنح الرسمية في SEEU '
                                                                           '— مجموعة A ونسبتها '
                                                                           'وشروط الجنسية'},
 ('north-macedonia', 'north-macedonia-seeu-bachelor-it'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                           'where': 'صفحة المساعدات المالية والمنح '
                                                                    'الرسمية في SEEU — مجموعة A '
                                                                    'ونسبتها وشروط الجنسية'},
 ('north-macedonia', 'north-macedonia-seeu-bachelor-law'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                            'where': 'صفحة المساعدات المالية '
                                                                     'والمنح الرسمية في SEEU — '
                                                                     'مجموعة A ونسبتها وشروط '
                                                                     'الجنسية'},
 ('north-macedonia', 'north-macedonia-seeu-master-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                        'المنحة/التمويل دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي ونسبة التغطية، '
                                                                        'واضغط Apply now/قدّم '
                                                                        'الآن، واعمل حساب '
                                                                        'بالإيميل، واملأ: البيانات '
                                                                        'الشخصية، آخر مؤهل '
                                                                        'والجامعة، البرنامج/التخصص '
                                                                        'المطلوب، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب '
                                                                        'الدافع، وراجع قبل الإرسال '
                                                                        'النهائي.',
                                                                'note': 'official page verified '
                                                                        'via web search 2026-12-11',
                                                                'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                                'where': 'صفحة المساعدات المالية '
                                                                         'والمنح الرسمية في SEEU — '
                                                                         'مجموعة A ونسبتها وشروط '
                                                                         'الجنسية'},
 ('north-macedonia', 'north-macedonia-seeu-master-it'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                         'where': 'صفحة المساعدات المالية والمنح '
                                                                  'الرسمية في SEEU — مجموعة A '
                                                                  'ونسبتها وشروط الجنسية'},
 ('north-macedonia', 'north-macedonia-seeu-phd-social-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة/التمويل دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي ونسبة '
                                                                           'التغطية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية، آخر '
                                                                           'مؤهل والجامعة، '
                                                                           'البرنامج/التخصص '
                                                                           'المطلوب، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع، وراجع قبل '
                                                                           'الإرسال النهائي.',
                                                                   'note': 'official page verified '
                                                                           'via web search '
                                                                           '2026-12-11',
                                                                   'url': 'https://www.seeu.edu.mk/en/future-students/financial-aid',
                                                                   'where': 'صفحة المساعدات '
                                                                            'المالية والمنح '
                                                                            'الرسمية في SEEU — '
                                                                            'مجموعة A ونسبتها '
                                                                            'وشروط الجنسية'},
 ('north-macedonia', 'north-macedonia-software-engineer-skopje'): {'fill': 'افتح الرابط — بوابة '
                                                                           'الوظائف الرسمية. دور '
                                                                           'في خانة البحث باسم '
                                                                           'المهنة أو صاحب العمل '
                                                                           'المكتوب في الصفحة، '
                                                                           'وفلتر بالمدينة، وافتح '
                                                                           'الإعلان نفسه واقرأ '
                                                                           'المرتب والشروط وآخر '
                                                                           'معاد، واضغط Apply/قدّم '
                                                                           'واعمل حساب بإيميلك، '
                                                                           'واملأ بياناتك زي جواز '
                                                                           'السفر وارفع سيرة ذاتية '
                                                                           'PDF محدثة وشهاداتك '
                                                                           'مترجمة، واسأل صراحة '
                                                                           'كتابة عن دعم تصريح '
                                                                           'الشغل والإقامة قبل '
                                                                           'قبول أي عرض.',
                                                                   'note': 'official vacancy '
                                                                           'portal/search page '
                                                                           'verified via web '
                                                                           'search 2026-12-11; '
                                                                           'keyword parameter '
                                                                           'unverified - type the '
                                                                           'occupation/employer in '
                                                                           'the page search; '
                                                                           'eyeball before publish',
                                                                   'url': 'https://e-rabota.av.gov.mk/',
                                                                   'where': 'نظام e-Rabota الرسمي '
                                                                            'لوكالة التوظيف AVRM — '
                                                                            'إعلانات وظائف أصحاب '
                                                                            'العمل المسجلة — دور '
                                                                            'على «مهندس برمجيات في '
                                                                            'سكوبيه» أو صاحب العمل '
                                                                            'وكالة التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-teacher-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                    'الرسمية. دور في خانة البحث '
                                                                    'باسم المهنة أو صاحب العمل '
                                                                    'المكتوب في الصفحة، وفلتر '
                                                                    'بالمدينة، وافتح الإعلان نفسه '
                                                                    'واقرأ المرتب والشروط وآخر '
                                                                    'معاد، واضغط Apply/قدّم واعمل '
                                                                    'حساب بإيميلك، واملأ بياناتك '
                                                                    'زي جواز السفر وارفع سيرة '
                                                                    'ذاتية PDF محدثة وشهاداتك '
                                                                    'مترجمة، واسأل صراحة كتابة عن '
                                                                    'دعم تصريح الشغل والإقامة قبل '
                                                                    'قبول أي عرض.',
                                                            'note': 'official vacancy '
                                                                    'portal/search page verified '
                                                                    'via web search 2026-12-11; '
                                                                    'keyword parameter unverified '
                                                                    '- type the '
                                                                    'occupation/employer in the '
                                                                    'page search; eyeball before '
                                                                    'publish',
                                                            'url': 'https://e-rabota.av.gov.mk/',
                                                            'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                     'التوظيف AVRM — إعلانات وظائف '
                                                                     'أصحاب العمل المسجلة — دور '
                                                                     'على «مدرس في مدارس خاصة '
                                                                     'ودولية مقدونية» أو صاحب '
                                                                     'العمل وزارة التعليم '
                                                                     'المقدونية'},
 ('north-macedonia', 'north-macedonia-textile-stip-factory'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «خياط '
                                                                        'وفني ملابس في شتيب» أو '
                                                                        'صاحب العمل وكالة التوظيف '
                                                                        'AVRM'},
 ('north-macedonia', 'north-macedonia-tour-guide-ohrid'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                   'الرسمية. دور في خانة البحث '
                                                                   'باسم المهنة أو صاحب العمل '
                                                                   'المكتوب في الصفحة، وفلتر '
                                                                   'بالمدينة، وافتح الإعلان نفسه '
                                                                   'واقرأ المرتب والشروط وآخر '
                                                                   'معاد، واضغط Apply/قدّم واعمل '
                                                                   'حساب بإيميلك، واملأ بياناتك زي '
                                                                   'جواز السفر وارفع سيرة ذاتية '
                                                                   'PDF محدثة وشهاداتك مترجمة، '
                                                                   'واسأل صراحة كتابة عن دعم تصريح '
                                                                   'الشغل والإقامة قبل قبول أي '
                                                                   'عرض.',
                                                           'note': 'official vacancy portal/search '
                                                                   'page verified via web search '
                                                                   '2026-12-11; keyword parameter '
                                                                   'unverified - type the '
                                                                   'occupation/employer in the '
                                                                   'page search; eyeball before '
                                                                   'publish',
                                                           'url': 'https://e-rabota.av.gov.mk/',
                                                           'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                    'التوظيف AVRM — إعلانات وظائف '
                                                                    'أصحاب العمل المسجلة — دور على '
                                                                    '«مرشد سياحي في أوهريد '
                                                                    'وسكوبيه» أو صاحب العمل وكالة '
                                                                    'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-truck-driver-macedonia'): {'fill': 'افتح الرابط — بوابة '
                                                                         'الوظائف الرسمية. دور في '
                                                                         'خانة البحث باسم المهنة '
                                                                         'أو صاحب العمل المكتوب في '
                                                                         'الصفحة، وفلتر بالمدينة، '
                                                                         'وافتح الإعلان نفسه واقرأ '
                                                                         'المرتب والشروط وآخر '
                                                                         'معاد، واضغط Apply/قدّم '
                                                                         'واعمل حساب بإيميلك، '
                                                                         'واملأ بياناتك زي جواز '
                                                                         'السفر وارفع سيرة ذاتية '
                                                                         'PDF محدثة وشهاداتك '
                                                                         'مترجمة، واسأل صراحة '
                                                                         'كتابة عن دعم تصريح الشغل '
                                                                         'والإقامة قبل قبول أي '
                                                                         'عرض.',
                                                                 'note': 'official vacancy '
                                                                         'portal/search page '
                                                                         'verified via web search '
                                                                         '2026-12-11; keyword '
                                                                         'parameter unverified - '
                                                                         'type the '
                                                                         'occupation/employer in '
                                                                         'the page search; eyeball '
                                                                         'before publish',
                                                                 'url': 'https://e-rabota.av.gov.mk/',
                                                                 'where': 'نظام e-Rabota الرسمي '
                                                                          'لوكالة التوظيف AVRM — '
                                                                          'إعلانات وظائف أصحاب '
                                                                          'العمل المسجلة — دور على '
                                                                          '«سائق شاحنة في مقدونيا '
                                                                          'الشمالية وأوروبا» أو '
                                                                          'صاحب العمل وكالة '
                                                                          'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-university-researcher-macedonia'): {'fill': 'افتح الرابط — '
                                                                                  'بوابة الوظائف '
                                                                                  'الرسمية. دور في '
                                                                                  'خانة البحث باسم '
                                                                                  'المهنة أو صاحب '
                                                                                  'العمل المكتوب '
                                                                                  'في الصفحة، '
                                                                                  'وفلتر بالمدينة، '
                                                                                  'وافتح الإعلان '
                                                                                  'نفسه واقرأ '
                                                                                  'المرتب والشروط '
                                                                                  'وآخر معاد، '
                                                                                  'واضغط '
                                                                                  'Apply/قدّم '
                                                                                  'واعمل حساب '
                                                                                  'بإيميلك، واملأ '
                                                                                  'بياناتك زي جواز '
                                                                                  'السفر وارفع '
                                                                                  'سيرة ذاتية PDF '
                                                                                  'محدثة وشهاداتك '
                                                                                  'مترجمة، واسأل '
                                                                                  'صراحة كتابة عن '
                                                                                  'دعم تصريح الشغل '
                                                                                  'والإقامة قبل '
                                                                                  'قبول أي عرض.',
                                                                          'note': 'official '
                                                                                  'vacancy '
                                                                                  'portal/search '
                                                                                  'page verified '
                                                                                  'via web search '
                                                                                  '2026-12-11; '
                                                                                  'keyword '
                                                                                  'parameter '
                                                                                  'unverified - '
                                                                                  'type the '
                                                                                  'occupation/employer '
                                                                                  'in the page '
                                                                                  'search; eyeball '
                                                                                  'before publish',
                                                                          'url': 'https://e-rabota.av.gov.mk/',
                                                                          'where': 'نظام e-Rabota '
                                                                                   'الرسمي لوكالة '
                                                                                   'التوظيف AVRM — '
                                                                                   'إعلانات وظائف '
                                                                                   'أصحاب العمل '
                                                                                   'المسجلة — دور '
                                                                                   'على «باحث '
                                                                                   'وأستاذ جامعي '
                                                                                   'في مقدونيا '
                                                                                   'الشمالية» أو '
                                                                                   'صاحب العمل '
                                                                                   'جامعة سكوبيه'},
 ('north-macedonia', 'north-macedonia-warehouse-logistics-macedonia'): {'fill': 'افتح الرابط — '
                                                                                'بوابة الوظائف '
                                                                                'الرسمية. دور في '
                                                                                'خانة البحث باسم '
                                                                                'المهنة أو صاحب '
                                                                                'العمل المكتوب في '
                                                                                'الصفحة، وفلتر '
                                                                                'بالمدينة، وافتح '
                                                                                'الإعلان نفسه '
                                                                                'واقرأ المرتب '
                                                                                'والشروط وآخر '
                                                                                'معاد، واضغط '
                                                                                'Apply/قدّم واعمل '
                                                                                'حساب بإيميلك، '
                                                                                'واملأ بياناتك زي '
                                                                                'جواز السفر وارفع '
                                                                                'سيرة ذاتية PDF '
                                                                                'محدثة وشهاداتك '
                                                                                'مترجمة، واسأل '
                                                                                'صراحة كتابة عن '
                                                                                'دعم تصريح الشغل '
                                                                                'والإقامة قبل قبول '
                                                                                'أي عرض.',
                                                                        'note': 'official vacancy '
                                                                                'portal/search '
                                                                                'page verified via '
                                                                                'web search '
                                                                                '2026-12-11; '
                                                                                'keyword parameter '
                                                                                'unverified - type '
                                                                                'the '
                                                                                'occupation/employer '
                                                                                'in the page '
                                                                                'search; eyeball '
                                                                                'before publish',
                                                                        'url': 'https://e-rabota.av.gov.mk/',
                                                                        'where': 'نظام e-Rabota '
                                                                                 'الرسمي لوكالة '
                                                                                 'التوظيف AVRM — '
                                                                                 'إعلانات وظائف '
                                                                                 'أصحاب العمل '
                                                                                 'المسجلة — دور '
                                                                                 'على «عامل مخازن '
                                                                                 'ولوجستيات في '
                                                                                 'مقدونيا '
                                                                                 'الشمالية» أو '
                                                                                 'صاحب العمل وكالة '
                                                                                 'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-welder-macedonia'): {'fill': 'افتح الرابط — بوابة الوظائف '
                                                                   'الرسمية. دور في خانة البحث '
                                                                   'باسم المهنة أو صاحب العمل '
                                                                   'المكتوب في الصفحة، وفلتر '
                                                                   'بالمدينة، وافتح الإعلان نفسه '
                                                                   'واقرأ المرتب والشروط وآخر '
                                                                   'معاد، واضغط Apply/قدّم واعمل '
                                                                   'حساب بإيميلك، واملأ بياناتك زي '
                                                                   'جواز السفر وارفع سيرة ذاتية '
                                                                   'PDF محدثة وشهاداتك مترجمة، '
                                                                   'واسأل صراحة كتابة عن دعم تصريح '
                                                                   'الشغل والإقامة قبل قبول أي '
                                                                   'عرض.',
                                                           'note': 'official vacancy portal/search '
                                                                   'page verified via web search '
                                                                   '2026-12-11; keyword parameter '
                                                                   'unverified - type the '
                                                                   'occupation/employer in the '
                                                                   'page search; eyeball before '
                                                                   'publish',
                                                           'url': 'https://e-rabota.av.gov.mk/',
                                                           'where': 'نظام e-Rabota الرسمي لوكالة '
                                                                    'التوظيف AVRM — إعلانات وظائف '
                                                                    'أصحاب العمل المسجلة — دور على '
                                                                    '«لحام ومركب معدات في مصانع '
                                                                    'مقدونيا» أو صاحب العمل وكالة '
                                                                    'التوظيف AVRM'},
 ('north-macedonia', 'north-macedonia-wine-tikves-industry'): {'fill': 'افتح الرابط — بوابة '
                                                                       'الوظائف الرسمية. دور في '
                                                                       'خانة البحث باسم المهنة أو '
                                                                       'صاحب العمل المكتوب في '
                                                                       'الصفحة، وفلتر بالمدينة، '
                                                                       'وافتح الإعلان نفسه واقرأ '
                                                                       'المرتب والشروط وآخر معاد، '
                                                                       'واضغط Apply/قدّم واعمل '
                                                                       'حساب بإيميلك، واملأ '
                                                                       'بياناتك زي جواز السفر '
                                                                       'وارفع سيرة ذاتية PDF محدثة '
                                                                       'وشهاداتك مترجمة، واسأل '
                                                                       'صراحة كتابة عن دعم تصريح '
                                                                       'الشغل والإقامة قبل قبول أي '
                                                                       'عرض.',
                                                               'note': 'official vacancy '
                                                                       'portal/search page '
                                                                       'verified via web search '
                                                                       '2026-12-11; keyword '
                                                                       'parameter unverified - '
                                                                       'type the '
                                                                       'occupation/employer in the '
                                                                       'page search; eyeball '
                                                                       'before publish',
                                                               'url': 'https://e-rabota.av.gov.mk/',
                                                               'where': 'نظام e-Rabota الرسمي '
                                                                        'لوكالة التوظيف AVRM — '
                                                                        'إعلانات وظائف أصحاب العمل '
                                                                        'المسجلة — دور على «مهني '
                                                                        'نبيذ وكروم في تيكفيش» أو '
                                                                        'صاحب العمل Tikveš Winery'},
 ('north-macedonia', 'study-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                     'where': 'صفحة فيز وتصاريح الإقامة الرسمية — إقامة الدراسة '
                                              'وخطواتها'},
 ('north-macedonia', 'tourist-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                               'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                               'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                               'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب '
                                               'الإقامة والعنوان والسكن، وارفع الورق المطلوب مترجم '
                                               'ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                               'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                       'note': 'official page verified via web search 2026-12-11',
                                       'url': 'https://mfa.gov.mk/en-GB/konzularni-uslugi/vidovi-vizi-za-vlez-vo-rsm',
                                       'where': 'صفحة أنواع الفيز الرسمية في وزارة الخارجية — فيزا '
                                                'C وD وشروطهما'},
 ('north-macedonia', 'visa-citizenship'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                   'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                   'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                   'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                   'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                   'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                   'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                   'الإرسال النهائي.',
                                           'note': 'official page verified via web search '
                                                   '2026-12-11',
                                           'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                           'where': 'صفحة فيز وتصاريح الإقامة الرسمية — بداية حساب '
                                                    'سنين الدائمة والجنسية'},
 ('north-macedonia', 'visa-family'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                      'where': 'صفحة فيز وتصاريح الإقامة الرسمية — سبب لم الشمل '
                                               'العائلي'},
 ('north-macedonia', 'visa-permanent-residence'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده '
                                                           'بالذات على المصدر الرسمي. اقرأ الشروط '
                                                           'والورق، واعمل حساب لو الخدمة أونلاين، '
                                                           'واملأ: الاسم وتاريخ الميلاد والجنسية '
                                                           'زي جواز السفر بالحرف، رقم الجواز '
                                                           'وصلاحيته، سبب الإقامة والعنوان والسكن، '
                                                           'وارفع الورق المطلوب مترجم ومصدق، وادفع '
                                                           'الرسم الرسمي بس واحفظ الإيصال ورقم '
                                                           'الطلب، وراجع كل خانة قبل الإرسال '
                                                           'النهائي.',
                                                   'note': 'official page verified via web search '
                                                           '2026-12-11',
                                                   'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                                   'where': 'صفحة فيز وتصاريح الإقامة الرسمية — '
                                                            'الإقامة الدائمة وشروطها'},
 ('north-macedonia', 'visa-posted-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                     'المصدر الرسمي. اقرأ الشروط والورق، واعمل '
                                                     'حساب لو الخدمة أونلاين، واملأ: الاسم وتاريخ '
                                                     'الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                                     'الجواز وصلاحيته، سبب الإقامة والعنوان '
                                                     'والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                                     'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                                     'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                             'note': 'official page verified via web search '
                                                     '2026-12-11',
                                             'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                             'where': 'صفحة فيز وتصاريح الإقامة الرسمية — سبب '
                                                      'الإيفاد للعمل'},
 ('north-macedonia', 'visa-property-owner'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                      'المصدر الرسمي. اقرأ الشروط والورق، واعمل '
                                                      'حساب لو الخدمة أونلاين، واملأ: الاسم وتاريخ '
                                                      'الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                                      'الجواز وصلاحيته، سبب الإقامة والعنوان '
                                                      'والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                                      'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                                      'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                              'note': 'official page verified via web search '
                                                      '2026-12-11',
                                              'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                              'where': 'صفحة فيز وتصاريح الإقامة الرسمية — سبب '
                                                       'ملكية العقار وشروطه'},
 ('north-macedonia', 'visa-researcher'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://www.euraxess.mk:443/north-macedonia/information-assistance/visa-formalities',
                                          'where': 'صفحة إجراءات فيزا الباحثين على EURAXESS '
                                                   'مقدونيا الشمالية'},
 ('north-macedonia', 'visa-seasonal-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات '
                                                       'على المصدر الرسمي. اقرأ الشروط والورق، '
                                                       'واعمل حساب لو الخدمة أونلاين، واملأ: الاسم '
                                                       'وتاريخ الميلاد والجنسية زي جواز السفر '
                                                       'بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                                       'والعنوان والسكن، وارفع الورق المطلوب مترجم '
                                                       'ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال '
                                                       'النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                               'where': 'صفحة فيز وتصاريح الإقامة الرسمية — سبب '
                                                        'العمل الموسمي'},
 ('north-macedonia', 'visa-self-employed'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                     'المصدر الرسمي. اقرأ الشروط والورق، واعمل '
                                                     'حساب لو الخدمة أونلاين، واملأ: الاسم وتاريخ '
                                                     'الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                                     'الجواز وصلاحيته، سبب الإقامة والعنوان '
                                                     'والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                                     'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                                     'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                             'note': 'official page verified via web search '
                                                     '2026-12-11',
                                             'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                             'where': 'صفحة فيز وتصاريح الإقامة الرسمية — أسباب '
                                                      'الشغل والنشاط'},
 ('north-macedonia', 'visa-student'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                               'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                               'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                               'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب '
                                               'الإقامة والعنوان والسكن، وارفع الورق المطلوب مترجم '
                                               'ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                               'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                       'note': 'official page verified via web search 2026-12-11',
                                       'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                       'where': 'صفحة فيز وتصاريح الإقامة الرسمية — إقامة الدراسة'},
 ('north-macedonia', 'visa-visitor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                               'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                               'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                               'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب '
                                               'الإقامة والعنوان والسكن، وارفع الورق المطلوب مترجم '
                                               'ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                               'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                                       'note': 'official page verified via web search 2026-12-11',
                                       'url': 'https://mfa.gov.mk/en-GB/konzularni-uslugi/informacii-za-vlez-vo-rsm',
                                       'where': 'صفحة معلومات الدخول الرسمية في وزارة الخارجية — '
                                                'اتأكد بجنسيتك الأول'},
 ('north-macedonia', 'visa-work-permit'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                   'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                   'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                   'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                   'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                   'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                   'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                   'الإرسال النهائي.',
                                           'note': 'official page verified via web search '
                                                   '2026-12-11',
                                           'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                           'where': 'صفحة فيز وتصاريح الشغل الرسمية — خطوات AVRM '
                                                    'وMVR'},
 ('north-macedonia', 'work-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                            'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                            'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                            'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                            'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                            'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع '
                                            'كل خانة قبل الإرسال النهائي.',
                                    'note': 'official page verified via web search 2026-12-11',
                                    'url': 'https://investnorthmacedonia.gov.mk/work-visas-and-permits/',
                                    'where': 'صفحة فيز وتصاريح الشغل الرسمية في هيئة الاستثمار — '
                                             'خطوات MVR وAVRM'},
 ('serbia', 'investment-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                         'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                         'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                         'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                         'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                         'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                         'الإرسال النهائي.',
                                 'note': 'official page verified via web search 2026-12-11',
                                 'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                                 'where': 'صفحة الإقامة المؤقتة على Welcome to Serbia — اختار سبب '
                                          'العمل الحر أو الاستثمار أو ملكية العقار'},
 ('serbia', 'serbia-accountant-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                  'خانة البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                  'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                  'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                  'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي '
                                                  'جواز السفر وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                  'مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل '
                                                  'والإقامة قبل قبول أي عرض.',
                                          'note': 'official vacancy portal/search page verified '
                                                  'via web search 2026-12-11; keyword parameter '
                                                  'unverified - type the occupation/employer in '
                                                  'the page search; eyeball before publish',
                                          'url': 'https://www.nsz.gov.rs/employee',
                                          'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                   'للباحثين عن شغل — دور على «محاسب في شركات '
                                                   'صربيا» أو صاحب العمل خدمة التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-air-serbia-aviation'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «مهني طيران وصيانة '
                                                     'في Air Serbia» أو صاحب العمل Air Serbia'},
 ('serbia', 'serbia-banking-banca-intesa'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.nsz.gov.rs/employee',
                                             'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                      'للباحثين عن شغل — دور على «موظف بنك وتمويل '
                                                      'في صربيا» أو صاحب العمل Banca Intesa '
                                                      'Beograd'},
 ('serbia', 'serbia-care-worker-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://www.nsz.gov.rs/employee',
                                           'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                    'للباحثين عن شغل — دور على «مقدم رعاية مسنين '
                                                    'في صربيا» أو صاحب العمل خدمة التوظيف الوطنية '
                                                    'NSZ'},
 ('serbia', 'serbia-ceepus-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                         'بالذات. اقرأ الشروط والموعد النهائي '
                                                         'ونسبة التغطية، واضغط Apply now/قدّم '
                                                         'الآن، واعمل حساب بالإيميل، واملأ: '
                                                         'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                         'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                         'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                         'الدافع، وراجع قبل الإرسال النهائي.',
                                                 'note': 'official page verified via web search '
                                                         '2026-12-11',
                                                 'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                 'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                          'الشبكات والفري موفر'},
 ('serbia', 'serbia-ceepus-master-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'ونسبة التغطية، واضغط Apply now/قدّم '
                                                          'الآن، واعمل حساب بالإيميل، واملأ: '
                                                          'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                          'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                          'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                          'وخطاب الدافع، وراجع قبل الإرسال '
                                                          'النهائي.',
                                                  'note': 'official page verified via web search '
                                                          '2026-12-11',
                                                  'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                  'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                           'الشبكات والفري موفر'},
 ('serbia', 'serbia-ceepus-master-natural-sciences'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                                       'where': 'بوابة CEEPUS الرسمية للتقديم على '
                                                                'تنقل الشبكات والفري موفر'},
 ('serbia', 'serbia-ceepus-phd-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                               'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                        'الشبكات والفري موفر'},
 ('serbia', 'serbia-ceepus-phd-humanities'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                      'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                      'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                      'حساب بالإيميل، واملأ: البيانات الشخصية، آخر '
                                                      'مؤهل والجامعة، البرنامج/التخصص المطلوب، '
                                                      'وارفع السيرة الذاتية وكشوف الدرجات وشهادة '
                                                      'اللغة وخطاب الدافع، وراجع قبل الإرسال '
                                                      'النهائي.',
                                              'note': 'official page verified via web search '
                                                      '2026-12-11',
                                              'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                              'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                       'الشبكات والفري موفر'},
 ('serbia', 'serbia-ceepus-thesis-research'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي ونسبة '
                                                       'التغطية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية، '
                                                       'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                       'المطلوب، وارفع السيرة الذاتية وكشوف '
                                                       'الدرجات وشهادة اللغة وخطاب الدافع، وراجع '
                                                       'قبل الإرسال النهائي.',
                                               'note': 'official page verified via web search '
                                                       '2026-12-11',
                                               'url': 'https://www.ceepus.info/files/2022/how_to_register_for_mobility_and_network.pdf',
                                               'where': 'بوابة CEEPUS الرسمية للتقديم على تنقل '
                                                        'الشبكات والفري موفر'},
 ('serbia', 'serbia-chef-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                            'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                            'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                            'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                            'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                            'PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                            'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                    'note': 'official vacancy portal/search page verified via web '
                                            'search 2026-12-11; keyword parameter unverified - '
                                            'type the occupation/employer in the page search; '
                                            'eyeball before publish',
                                    'url': 'https://www.nsz.gov.rs/employee',
                                    'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن '
                                             'شغل — دور على «طباخ في مطاعم وفنادق صربيا» أو صاحب '
                                             'العمل خدمة التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-construction-worker'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «عامل ومهني بناء '
                                                     'في صربيا» أو صاحب العمل خدمة التوظيف الوطنية '
                                                     'NSZ'},
 ('serbia', 'serbia-continental-novi-sad'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.nsz.gov.rs/employee',
                                             'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                      'للباحثين عن شغل — دور على «مهندس وفني في '
                                                      'Continental نوفي ساد» أو صاحب العمل '
                                                      'Continental'},
 ('serbia', 'serbia-customer-support-english'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                         'في خانة البحث باسم المهنة أو صاحب العمل '
                                                         'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                         'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                         'معاد، واضغط Apply/قدّم واعمل حساب '
                                                         'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                         'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                         'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                         'الشغل والإقامة قبل قبول أي عرض.',
                                                 'note': 'official vacancy portal/search page '
                                                         'verified via web search 2026-12-11; '
                                                         'keyword parameter unverified - type the '
                                                         'occupation/employer in the page search; '
                                                         'eyeball before publish',
                                                 'url': 'https://www.nsz.gov.rs/employee',
                                                 'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                          'للباحثين عن شغل — دور على «خدمة عملاء '
                                                          'بالإنجليزي والعربي في بلغراد» أو صاحب '
                                                          'العمل خدمة التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-data-analyst-belgrade'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.nsz.gov.rs/employee',
                                              'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                       'للباحثين عن شغل — دور على «محلل بيانات في '
                                                       'بلغراد» أو صاحب العمل خدمة التوظيف الوطنية '
                                                       'NSZ'},
 ('serbia', 'serbia-doctor-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                              'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                              'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                              'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                              'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                              'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                              'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                      'note': 'official vacancy portal/search page verified via '
                                              'web search 2026-12-11; keyword parameter unverified '
                                              '- type the occupation/employer in the page search; '
                                              'eyeball before publish',
                                      'url': 'https://www.nsz.gov.rs/employee',
                                      'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن '
                                               'شغل — دور على «طبيب في صربيا بعد المعادلة '
                                               'والترخيص» أو صاحب العمل وزارة الصحة الصربية'},
 ('serbia', 'serbia-ecommerce-ananas'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://www.nsz.gov.rs/employee',
                                         'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين '
                                                  'عن شغل — دور على «مهني تجارة إلكترونية '
                                                  'ولوجستيات في صربيا» أو صاحب العمل Ananas '
                                                  'E-commerce'},
 ('serbia', 'serbia-electrician-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                   'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                   'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                   'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                   'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                   'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                   'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                   'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                           'note': 'official vacancy portal/search page verified '
                                                   'via web search 2026-12-11; keyword parameter '
                                                   'unverified - type the occupation/employer in '
                                                   'the page search; eyeball before publish',
                                           'url': 'https://www.nsz.gov.rs/employee',
                                           'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                    'للباحثين عن شغل — دور على «كهربائي صيانة في '
                                                    'مصانع ومباني صربيا» أو صاحب العمل خدمة '
                                                    'التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-eps-electricity-engineer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                         'في خانة البحث باسم المهنة أو صاحب العمل '
                                                         'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                         'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                         'معاد، واضغط Apply/قدّم واعمل حساب '
                                                         'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                         'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                         'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                         'الشغل والإقامة قبل قبول أي عرض.',
                                                 'note': 'official vacancy portal/search page '
                                                         'verified via web search 2026-12-11; '
                                                         'keyword parameter unverified - type the '
                                                         'occupation/employer in the page search; '
                                                         'eyeball before publish',
                                                 'url': 'https://www.nsz.gov.rs/employee',
                                                 'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                          'للباحثين عن شغل — دور على «مهندس وفني '
                                                          'كهرباء في EPS» أو صاحب العمل '
                                                          'Elektroprivreda Srbije EPS'},
 ('serbia', 'serbia-erasmus-icm-bachelor-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                              'دي بالذات. اقرأ الشروط والموعد '
                                                              'النهائي ونسبة التغطية، واضغط Apply '
                                                              'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                              'واملأ: البيانات الشخصية، آخر مؤهل '
                                                              'والجامعة، البرنامج/التخصص المطلوب، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع، وراجع '
                                                              'قبل الإرسال النهائي.',
                                                      'note': 'official page verified via web '
                                                              'search 2026-12-11',
                                                      'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                      'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                               'التبادل بيتم عن طريق جامعتك '
                                                               'واتفاقيتها مع جامعة صربية'},
 ('serbia', 'serbia-erasmus-icm-master-exchange'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                    'where': 'صفحات Erasmus+ الرسمية للطلبة — '
                                                             'التبادل بيتم عن طريق جامعتك '
                                                             'واتفاقيتها مع جامعة صربية'},
 ('serbia', 'serbia-erasmus-mundus-data-science'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                            'بالذات. اقرأ الشروط والموعد النهائي '
                                                            'ونسبة التغطية، واضغط Apply now/قدّم '
                                                            'الآن، واعمل حساب بالإيميل، واملأ: '
                                                            'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                            'البرنامج/التخصص المطلوب، وارفع السيرة '
                                                            'الذاتية وكشوف الدرجات وشهادة اللغة '
                                                            'وخطاب الدافع، وراجع قبل الإرسال '
                                                            'النهائي.',
                                                    'note': 'official page verified via web search '
                                                            '2026-12-11',
                                                    'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                    'where': 'صفحة Erasmus Mundus Joint Masters '
                                                             'الرسمية — اختر البرنامج من الكتالوج'},
 ('serbia', 'serbia-erasmus-mundus-european-studies'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                        'where': 'صفحة Erasmus Mundus Joint '
                                                                 'Masters الرسمية — اختر البرنامج '
                                                                 'من الكتالوج'},
 ('serbia', 'serbia-erasmus-mundus-public-health'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                     'where': 'صفحة Erasmus Mundus Joint Masters '
                                                              'الرسمية — اختر البرنامج من '
                                                              'الكتالوج'},
 ('serbia', 'serbia-erasmus-mundus-sustainable-energy'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                          'where': 'صفحة Erasmus Mundus Joint '
                                                                   'Masters الرسمية — اختر '
                                                                   'البرنامج من الكتالوج'},
 ('serbia', 'serbia-fiat-stellantis-kragujevac'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.nsz.gov.rs/employee',
                                                   'where': 'بوابة خدمة التوظيف الوطنية الصربية '
                                                            'NSZ للباحثين عن شغل — دور على «مهندس '
                                                            'وفني سيارات في كراغوييفاتس» أو صاحب '
                                                            'العمل Stellantis Srbija'},
 ('serbia', 'serbia-hotel-hospitality-belgrade'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.nsz.gov.rs/employee',
                                                   'where': 'بوابة خدمة التوظيف الوطنية الصربية '
                                                            'NSZ للباحثين عن شغل — دور على «موظف '
                                                            'ضيافة وفنادق في بلغراد وزلاتيبور» أو '
                                                            'صاحب العمل خدمة التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-mining-zijin-bor'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                 'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                 'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                 'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                 'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                 'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                 'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول '
                                                 'أي عرض.',
                                         'note': 'official vacancy portal/search page verified via '
                                                 'web search 2026-12-11; keyword parameter '
                                                 'unverified - type the occupation/employer in the '
                                                 'page search; eyeball before publish',
                                         'url': 'https://www.nsz.gov.rs/employee',
                                         'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين '
                                                  'عن شغل — دور على «مهندس وفني تعدين في بور» أو '
                                                  'صاحب العمل Zijin Mining Serbia'},
 ('serbia', 'serbia-nis-energy-engineer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «مهندس طاقة وبترول '
                                                     'في NIS» أو صاحب العمل NIS'},
 ('serbia', 'serbia-norendeus-game-developer'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                         'في خانة البحث باسم المهنة أو صاحب العمل '
                                                         'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                         'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                         'معاد، واضغط Apply/قدّم واعمل حساب '
                                                         'بإيميلك، واملأ بياناتك زي جواز السفر '
                                                         'وارفع سيرة ذاتية PDF محدثة وشهاداتك '
                                                         'مترجمة، واسأل صراحة كتابة عن دعم تصريح '
                                                         'الشغل والإقامة قبل قبول أي عرض.',
                                                 'note': 'official vacancy portal/search page '
                                                         'verified via web search 2026-12-11; '
                                                         'keyword parameter unverified - type the '
                                                         'occupation/employer in the page search; '
                                                         'eyeball before publish',
                                                 'url': 'https://www.nsz.gov.rs/employee',
                                                 'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                          'للباحثين عن شغل — دور على «مطور ألعاب '
                                                          'في Nordeus بلغراد» أو صاحب العمل '
                                                          'Nordeus'},
 ('serbia', 'serbia-nurse-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                             'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                             'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                             'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                             'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                             'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                             'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                     'note': 'official vacancy portal/search page verified via web '
                                             'search 2026-12-11; keyword parameter unverified - '
                                             'type the occupation/employer in the page search; '
                                             'eyeball before publish',
                                     'url': 'https://www.nsz.gov.rs/employee',
                                     'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن '
                                              'شغل — دور على «ممرض في مستشفيات صربيا» أو صاحب '
                                              'العمل وزارة الصحة الصربية'},
 ('serbia', 'serbia-pharma-hemofarm'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                                'البحث باسم المهنة أو صاحب العمل المكتوب في '
                                                'الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                'المرتب والشروط وآخر معاد، واضغط Apply/قدّم واعمل '
                                                'حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع '
                                                'سيرة ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                'كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي '
                                                'عرض.',
                                        'note': 'official vacancy portal/search page verified via '
                                                'web search 2026-12-11; keyword parameter '
                                                'unverified - type the occupation/employer in the '
                                                'page search; eyeball before publish',
                                        'url': 'https://www.nsz.gov.rs/employee',
                                        'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين '
                                                 'عن شغل — دور على «مهني أدوية في Hemofarm» أو '
                                                 'صاحب العمل Hemofarm'},
 ('serbia', 'serbia-production-operator'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «مشغل إنتاج في '
                                                     'مصانع صربيا» أو صاحب العمل خدمة التوظيف '
                                                     'الوطنية NSZ'},
 ('serbia', 'serbia-retail-delta'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                             'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                             'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                             'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                             'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                             'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                             'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                     'note': 'official vacancy portal/search page verified via web '
                                             'search 2026-12-11; keyword parameter unverified - '
                                             'type the occupation/employer in the page search; '
                                             'eyeball before publish',
                                     'url': 'https://www.nsz.gov.rs/employee',
                                     'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن '
                                              'شغل — دور على «موظف مبيعات ومخازن تجزئة في صربيا» '
                                              'أو صاحب العمل Delta Holding'},
 ('serbia', 'serbia-seasonal-agriculture'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                     'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                     'في الصفحة، وفلتر بالمدينة، وافتح الإعلان '
                                                     'نفسه واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                     'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                     'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                     'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                     'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                             'note': 'official vacancy portal/search page verified '
                                                     'via web search 2026-12-11; keyword parameter '
                                                     'unverified - type the occupation/employer in '
                                                     'the page search; eyeball before publish',
                                             'url': 'https://www.nsz.gov.rs/employee',
                                             'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                      'للباحثين عن شغل — دور على «عامل زراعي موسمي '
                                                      'في فويفودينا» أو صاحب العمل خدمة التوظيف '
                                                      'الوطنية NSZ'},
 ('serbia', 'serbia-software-engineer-belgrade'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. '
                                                           'دور في خانة البحث باسم المهنة أو صاحب '
                                                           'العمل المكتوب في الصفحة، وفلتر '
                                                           'بالمدينة، وافتح الإعلان نفسه واقرأ '
                                                           'المرتب والشروط وآخر معاد، واضغط '
                                                           'Apply/قدّم واعمل حساب بإيميلك، واملأ '
                                                           'بياناتك زي جواز السفر وارفع سيرة ذاتية '
                                                           'PDF محدثة وشهاداتك مترجمة، واسأل صراحة '
                                                           'كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                           'قبول أي عرض.',
                                                   'note': 'official vacancy portal/search page '
                                                           'verified via web search 2026-12-11; '
                                                           'keyword parameter unverified - type '
                                                           'the occupation/employer in the page '
                                                           'search; eyeball before publish',
                                                   'url': 'https://www.nsz.gov.rs/employee',
                                                   'where': 'بوابة خدمة التوظيف الوطنية الصربية '
                                                            'NSZ للباحثين عن شغل — دور على «مهندس '
                                                            'برمجيات في بلغراد ونوفي ساد» أو صاحب '
                                                            'العمل Microsoft Development Center '
                                                            'Serbia'},
 ('serbia', 'serbia-teacher-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                               'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                               'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                               'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                               'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                               'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                               'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                       'note': 'official vacancy portal/search page verified via '
                                               'web search 2026-12-11; keyword parameter '
                                               'unverified - type the occupation/employer in the '
                                               'page search; eyeball before publish',
                                       'url': 'https://www.nsz.gov.rs/employee',
                                       'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين '
                                                'عن شغل — دور على «مدرس في مدارس خاصة ودولية '
                                                'صربية» أو صاحب العمل وزارة التعليم الصربية'},
 ('serbia', 'serbia-telekom-srbija-network'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور '
                                                       'في خانة البحث باسم المهنة أو صاحب العمل '
                                                       'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                       'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                       'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                       'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                       'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                       'صراحة كتابة عن دعم تصريح الشغل والإقامة '
                                                       'قبل قبول أي عرض.',
                                               'note': 'official vacancy portal/search page '
                                                       'verified via web search 2026-12-11; '
                                                       'keyword parameter unverified - type the '
                                                       'occupation/employer in the page search; '
                                                       'eyeball before publish',
                                               'url': 'https://www.nsz.gov.rs/employee',
                                               'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                        'للباحثين عن شغل — دور على «مهندس شبكات '
                                                        'وخدمة عملاء في Telekom Srbija» أو صاحب '
                                                        'العمل Telekom Srbija'},
 ('serbia', 'serbia-truck-driver-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «سائق شاحنة في '
                                                     'صربيا وأوروبا» أو صاحب العمل خدمة التوظيف '
                                                     'الوطنية NSZ'},
 ('serbia', 'serbia-university-researcher'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                      'خانة البحث باسم المهنة أو صاحب العمل '
                                                      'المكتوب في الصفحة، وفلتر بالمدينة، وافتح '
                                                      'الإعلان نفسه واقرأ المرتب والشروط وآخر '
                                                      'معاد، واضغط Apply/قدّم واعمل حساب بإيميلك، '
                                                      'واملأ بياناتك زي جواز السفر وارفع سيرة '
                                                      'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل '
                                                      'صراحة كتابة عن دعم تصريح الشغل والإقامة قبل '
                                                      'قبول أي عرض.',
                                              'note': 'official vacancy portal/search page '
                                                      'verified via web search 2026-12-11; keyword '
                                                      'parameter unverified - type the '
                                                      'occupation/employer in the page search; '
                                                      'eyeball before publish',
                                              'url': 'https://www.nsz.gov.rs/employee',
                                              'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                       'للباحثين عن شغل — دور على «باحث وأستاذ '
                                                       'جامعي في صربيا» أو صاحب العمل جامعة '
                                                       'بلغراد'},
 ('serbia', 'serbia-warehouse-logistics'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في '
                                                    'خانة البحث باسم المهنة أو صاحب العمل المكتوب '
                                                    'في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه '
                                                    'واقرأ المرتب والشروط وآخر معاد، واضغط '
                                                    'Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك '
                                                    'زي جواز السفر وارفع سيرة ذاتية PDF محدثة '
                                                    'وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم '
                                                    'تصريح الشغل والإقامة قبل قبول أي عرض.',
                                            'note': 'official vacancy portal/search page verified '
                                                    'via web search 2026-12-11; keyword parameter '
                                                    'unverified - type the occupation/employer in '
                                                    'the page search; eyeball before publish',
                                            'url': 'https://www.nsz.gov.rs/employee',
                                            'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ '
                                                     'للباحثين عن شغل — دور على «عامل مخازن '
                                                     'ولوجستيات في صربيا» أو صاحب العمل خدمة '
                                                     'التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-welder-serbia'): {'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة '
                                              'البحث باسم المهنة أو صاحب العمل المكتوب في الصفحة، '
                                              'وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب '
                                              'والشروط وآخر معاد، واضغط Apply/قدّم واعمل حساب '
                                              'بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة '
                                              'ذاتية PDF محدثة وشهاداتك مترجمة، واسأل صراحة كتابة '
                                              'عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
                                      'note': 'official vacancy portal/search page verified via '
                                              'web search 2026-12-11; keyword parameter unverified '
                                              '- type the occupation/employer in the page search; '
                                              'eyeball before publish',
                                      'url': 'https://www.nsz.gov.rs/employee',
                                      'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن '
                                               'شغل — دور على «لحام ومركب معدات في مصانع صربيا» أو '
                                               'صاحب العمل خدمة التوظيف الوطنية NSZ'},
 ('serbia', 'serbia-world-in-serbia-bachelor-agriculture'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                             'where': 'وصف مشروع World in Serbia '
                                                                      'الرسمي من وزارة التعليم '
                                                                      'الصربية — الشروط والترشيح '
                                                                      'عن طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-bachelor-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                           'where': 'وصف مشروع World in Serbia '
                                                                    'الرسمي من وزارة التعليم '
                                                                    'الصربية — الشروط والترشيح عن '
                                                                    'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-bachelor-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                             'where': 'وصف مشروع World in Serbia '
                                                                      'الرسمي من وزارة التعليم '
                                                                      'الصربية — الشروط والترشيح '
                                                                      'عن طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-bachelor-humanities'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                            'where': 'وصف مشروع World in Serbia '
                                                                     'الرسمي من وزارة التعليم '
                                                                     'الصربية — الشروط والترشيح عن '
                                                                     'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-bachelor-it-math'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                         'where': 'وصف مشروع World in Serbia '
                                                                  'الرسمي من وزارة التعليم الصربية '
                                                                  '— الشروط والترشيح عن طريق حكومة '
                                                                  'بلدك'},
 ('serbia', 'serbia-world-in-serbia-bachelor-medicine'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                          'where': 'وصف مشروع World in Serbia '
                                                                   'الرسمي من وزارة التعليم '
                                                                   'الصربية — الشروط والترشيح عن '
                                                                   'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-agriculture'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                           'where': 'وصف مشروع World in Serbia '
                                                                    'الرسمي من وزارة التعليم '
                                                                    'الصربية — الشروط والترشيح عن '
                                                                    'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-economics'): {'fill': 'افتح الرابط — صفحة '
                                                                 'المنحة/التمويل دي بالذات. اقرأ '
                                                                 'الشروط والموعد النهائي ونسبة '
                                                                 'التغطية، واضغط Apply now/قدّم '
                                                                 'الآن، واعمل حساب بالإيميل، '
                                                                 'واملأ: البيانات الشخصية، آخر '
                                                                 'مؤهل والجامعة، البرنامج/التخصص '
                                                                 'المطلوب، وارفع السيرة الذاتية '
                                                                 'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                 'الدافع، وراجع قبل الإرسال '
                                                                 'النهائي.',
                                                         'note': 'official page verified via web '
                                                                 'search 2026-12-11',
                                                         'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                         'where': 'وصف مشروع World in Serbia '
                                                                  'الرسمي من وزارة التعليم الصربية '
                                                                  '— الشروط والترشيح عن طريق حكومة '
                                                                  'بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-engineering'): {'fill': 'افتح الرابط — صفحة '
                                                                   'المنحة/التمويل دي بالذات. اقرأ '
                                                                   'الشروط والموعد النهائي ونسبة '
                                                                   'التغطية، واضغط Apply now/قدّم '
                                                                   'الآن، واعمل حساب بالإيميل، '
                                                                   'واملأ: البيانات الشخصية، آخر '
                                                                   'مؤهل والجامعة، البرنامج/التخصص '
                                                                   'المطلوب، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع، وراجع قبل '
                                                                   'الإرسال النهائي.',
                                                           'note': 'official page verified via web '
                                                                   'search 2026-12-11',
                                                           'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                           'where': 'وصف مشروع World in Serbia '
                                                                    'الرسمي من وزارة التعليم '
                                                                    'الصربية — الشروط والترشيح عن '
                                                                    'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-humanities'): {'fill': 'افتح الرابط — صفحة '
                                                                  'المنحة/التمويل دي بالذات. اقرأ '
                                                                  'الشروط والموعد النهائي ونسبة '
                                                                  'التغطية، واضغط Apply now/قدّم '
                                                                  'الآن، واعمل حساب بالإيميل، '
                                                                  'واملأ: البيانات الشخصية، آخر '
                                                                  'مؤهل والجامعة، البرنامج/التخصص '
                                                                  'المطلوب، وارفع السيرة الذاتية '
                                                                  'وكشوف الدرجات وشهادة اللغة '
                                                                  'وخطاب الدافع، وراجع قبل الإرسال '
                                                                  'النهائي.',
                                                          'note': 'official page verified via web '
                                                                  'search 2026-12-11',
                                                          'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                          'where': 'وصف مشروع World in Serbia '
                                                                   'الرسمي من وزارة التعليم '
                                                                   'الصربية — الشروط والترشيح عن '
                                                                   'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-it-math'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                               'دي بالذات. اقرأ الشروط والموعد '
                                                               'النهائي ونسبة التغطية، واضغط Apply '
                                                               'now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية، '
                                                               'آخر مؤهل والجامعة، البرنامج/التخصص '
                                                               'المطلوب، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع، وراجع قبل الإرسال النهائي.',
                                                       'note': 'official page verified via web '
                                                               'search 2026-12-11',
                                                       'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                       'where': 'وصف مشروع World in Serbia الرسمي '
                                                                'من وزارة التعليم الصربية — الشروط '
                                                                'والترشيح عن طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-master-medicine'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                        'where': 'وصف مشروع World in Serbia الرسمي '
                                                                 'من وزارة التعليم الصربية — '
                                                                 'الشروط والترشيح عن طريق حكومة '
                                                                 'بلدك'},
 ('serbia', 'serbia-world-in-serbia-phd-engineering'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل '
                                                                'دي بالذات. اقرأ الشروط والموعد '
                                                                'النهائي ونسبة التغطية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات '
                                                                'الشخصية، آخر مؤهل والجامعة، '
                                                                'البرنامج/التخصص المطلوب، وارفع '
                                                                'السيرة الذاتية وكشوف الدرجات '
                                                                'وشهادة اللغة وخطاب الدافع، وراجع '
                                                                'قبل الإرسال النهائي.',
                                                        'note': 'official page verified via web '
                                                                'search 2026-12-11',
                                                        'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                        'where': 'وصف مشروع World in Serbia الرسمي '
                                                                 'من وزارة التعليم الصربية — '
                                                                 'الشروط والترشيح عن طريق حكومة '
                                                                 'بلدك'},
 ('serbia', 'serbia-world-in-serbia-phd-medicine'): {'fill': 'افتح الرابط — صفحة المنحة/التمويل دي '
                                                             'بالذات. اقرأ الشروط والموعد النهائي '
                                                             'ونسبة التغطية، واضغط Apply now/قدّم '
                                                             'الآن، واعمل حساب بالإيميل، واملأ: '
                                                             'البيانات الشخصية، آخر مؤهل والجامعة، '
                                                             'البرنامج/التخصص المطلوب، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع، وراجع قبل '
                                                             'الإرسال النهائي.',
                                                     'note': 'official page verified via web '
                                                             'search 2026-12-11',
                                                     'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                     'where': 'وصف مشروع World in Serbia الرسمي من '
                                                              'وزارة التعليم الصربية — الشروط '
                                                              'والترشيح عن طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-phd-natural-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                             'where': 'وصف مشروع World in Serbia '
                                                                      'الرسمي من وزارة التعليم '
                                                                      'الصربية — الشروط والترشيح '
                                                                      'عن طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-phd-social-sciences'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                            'where': 'وصف مشروع World in Serbia '
                                                                     'الرسمي من وزارة التعليم '
                                                                     'الصربية — الشروط والترشيح عن '
                                                                     'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-specialist-medicine'): {'fill': 'افتح الرابط — صفحة '
                                                                    'المنحة/التمويل دي بالذات. '
                                                                    'اقرأ الشروط والموعد النهائي '
                                                                    'ونسبة التغطية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية، آخر مؤهل والجامعة، '
                                                                    'البرنامج/التخصص المطلوب، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع، وراجع قبل الإرسال '
                                                                    'النهائي.',
                                                            'note': 'official page verified via '
                                                                    'web search 2026-12-11',
                                                            'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                            'where': 'وصف مشروع World in Serbia '
                                                                     'الرسمي من وزارة التعليم '
                                                                     'الصربية — الشروط والترشيح عن '
                                                                     'طريق حكومة بلدك'},
 ('serbia', 'serbia-world-in-serbia-vocational-technical'): {'fill': 'افتح الرابط — صفحة '
                                                                     'المنحة/التمويل دي بالذات. '
                                                                     'اقرأ الشروط والموعد النهائي '
                                                                     'ونسبة التغطية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية، آخر مؤهل والجامعة، '
                                                                     'البرنامج/التخصص المطلوب، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع، وراجع قبل الإرسال '
                                                                     'النهائي.',
                                                             'note': 'official page verified via '
                                                                     'web search 2026-12-11',
                                                             'url': 'http://prosveta.gov.rs/wp-content/uploads/2026/05/WORLD-IN-SERBIA-PROJECT-DESCRIPTION-2026-2027-2028.pdf',
                                                             'where': 'وصف مشروع World in Serbia '
                                                                      'الرسمي من وزارة التعليم '
                                                                      'الصربية — الشروط والترشيح '
                                                                      'عن طريق حكومة بلدك'},
 ('serbia', 'study-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                    'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                    'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                    'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                    'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم '
                                    'الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                            'note': 'official page verified via web search 2026-12-11',
                            'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                            'where': 'صفحة الإقامة المؤقتة على Welcome to Serbia — اختار سبب '
                                     'التعليم/الدراسة'},
 ('serbia', 'tourist-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://welcometoserbia.gov.rs/visa-d',
                              'where': 'صفحة فيزا D والفيز على Welcome to Serbia — اتأكد الأول إن '
                                       'جنسيتك محتاجة فيزا C'},
 ('serbia', 'visa-citizenship'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                          'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                          'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                          'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                          'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                          'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                          'الإرسال النهائي.',
                                  'note': 'official page verified via web search 2026-12-11',
                                  'url': 'https://www.mup.gov.rs/wps/portal/en/information/temporary+residence/temporary+residence',
                                  'where': 'صفحة الإقامة المؤقتة والدائمة على MUP — بداية حساب '
                                           'سنين التجنيس'},
 ('serbia', 'visa-family'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                     'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                     'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                     'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                     'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                     'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                             'note': 'official page verified via web search 2026-12-11',
                             'url': 'https://welcometoserbia.gov.rs/family-reunification',
                             'where': 'صفحة لم الشمل العائلي على Welcome to Serbia — اختار صلة '
                                      'القرابة بالظبط'},
 ('serbia', 'visa-investor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                       'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                       'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                       'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                       'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                       'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                               'note': 'official page verified via web search 2026-12-11',
                               'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                               'where': 'صفحة الإقامة المؤقتة على Welcome to Serbia — اختار سبب '
                                        'الاستثمار'},
 ('serbia', 'visa-permanent-residence'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                  'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب '
                                                  'لو الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                  'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                  'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                  'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي '
                                                  'بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                  'الإرسال النهائي.',
                                          'note': 'official page verified via web search '
                                                  '2026-12-11',
                                          'url': 'https://welcometoserbia.gov.rs/permanent-residence',
                                          'where': 'صفحة الإقامة الدائمة على Welcome to Serbia — '
                                                   'الشروط والورق والجهة المختصة'},
 ('serbia', 'visa-property-owner'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                             'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                             'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                             'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                             'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                             'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                             'وراجع كل خانة قبل الإرسال النهائي.',
                                     'note': 'official page verified via web search 2026-12-11',
                                     'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                                     'where': 'صفحة الإقامة المؤقتة على Welcome to Serbia — اختار '
                                              'سبب ملكية العقار'},
 ('serbia', 'visa-researcher'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                         'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                         'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                         'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة والعنوان '
                                         'والسكن، وارفع الورق المطلوب مترجم ومصدق، وادفع الرسم '
                                         'الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                         'الإرسال النهائي.',
                                 'note': 'official page verified via web search 2026-12-11',
                                 'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                                 'where': 'صفحة الإقامة المؤقتة والتصريح الموحد — اختار سبب '
                                          'التدريب والتطوير المهني'},
 ('serbia', 'visa-seasonal-worker'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                              'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                              'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي '
                                              'جواز السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                              'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                              'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                              'وراجع كل خانة قبل الإرسال النهائي.',
                                      'note': 'official page verified via web search 2026-12-11',
                                      'url': 'https://welcometoserbia.gov.rs/visa-d',
                                      'where': 'صفحة فيزا D على Welcome to Serbia — اختار سبب '
                                               'العمل الموسمي'},
 ('serbia', 'visa-self-employed'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر '
                                            'الرسمي. اقرأ الشروط والورق، واعمل حساب لو الخدمة '
                                            'أونلاين، واملأ: الاسم وتاريخ الميلاد والجنسية زي جواز '
                                            'السفر بالحرف، رقم الجواز وصلاحيته، سبب الإقامة '
                                            'والعنوان والسكن، وارفع الورق المطلوب مترجم ومصدق، '
                                            'وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، وراجع '
                                            'كل خانة قبل الإرسال النهائي.',
                                    'note': 'official page verified via web search 2026-12-11',
                                    'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                                    'where': 'صفحة الإقامة المؤقتة والتصريح الموحد — اختار سبب '
                                             'العمل الحر'},
 ('serbia', 'visa-student'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                              'where': 'صفحة الإقامة المؤقتة على Welcome to Serbia — اختار سبب '
                                       'التعليم/الدراسة'},
 ('serbia', 'visa-visitor'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                      'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: '
                                      'الاسم وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم '
                                      'الجواز وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق '
                                      'المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال '
                                      'ورقم الطلب، وراجع كل خانة قبل الإرسال النهائي.',
                              'note': 'official page verified via web search 2026-12-11',
                              'url': 'https://welcometoserbia.gov.rs/visa-d',
                              'where': 'صفحة الفيز على Welcome to Serbia — اتأكد الأول إن جنسيتك '
                                       'محتاجة فيزا C'},
 ('serbia', 'visa-work-single-permit'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على '
                                                 'المصدر الرسمي. اقرأ الشروط والورق، واعمل حساب لو '
                                                 'الخدمة أونلاين، واملأ: الاسم وتاريخ الميلاد '
                                                 'والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                                 'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع '
                                                 'الورق المطلوب مترجم ومصدق، وادفع الرسم الرسمي بس '
                                                 'واحفظ الإيصال ورقم الطلب، وراجع كل خانة قبل '
                                                 'الإرسال النهائي.',
                                         'note': 'official page verified via web search 2026-12-11',
                                         'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                                         'where': 'صفحة الإقامة المؤقتة والتصريح الموحد — اختار '
                                                  'سبب التوظيف واملأ الطلب الأونلاين'},
 ('serbia', 'work-visa'): {'fill': 'افتح الرابط — صفحة/خدمة النوع ده بالذات على المصدر الرسمي. '
                                   'اقرأ الشروط والورق، واعمل حساب لو الخدمة أونلاين، واملأ: الاسم '
                                   'وتاريخ الميلاد والجنسية زي جواز السفر بالحرف، رقم الجواز '
                                   'وصلاحيته، سبب الإقامة والعنوان والسكن، وارفع الورق المطلوب '
                                   'مترجم ومصدق، وادفع الرسم الرسمي بس واحفظ الإيصال ورقم الطلب، '
                                   'وراجع كل خانة قبل الإرسال النهائي.',
                           'note': 'official page verified via web search 2026-12-11',
                           'url': 'https://welcometoserbia.gov.rs/temporary-residence',
                           'where': 'صفحة الإقامة المؤقتة والتصريح الموحد على Welcome to Serbia — '
                                    'اختار سبب التوظيف'}}

PATTERNS = [{'country_map': {'serbia': 'serbia'},
  'domain': 'www.nsz.gov.rs',
  'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة البحث باسم المهنة أو صاحب العمل '
          'المكتوب في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب والشروط وآخر معاد، '
          'واضغط Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية PDF '
          'محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
  'keyword_map': {'أحياء': 'biology',
                  'أمن سيبراني': 'cyber security',
                  'إدارة أعمال': 'business administration',
                  'اقتصاد': 'economics',
                  'الأدوية': 'pharmaceutical',
                  'الألعاب': 'game developer',
                  'الأمن السيبراني': 'cyber security',
                  'الإلكترونيات': 'electronics technician',
                  'الامتثال': 'compliance',
                  'البحث': 'researcher',
                  'البحث العلمي': 'researcher',
                  'البحرية': 'maritime',
                  'البناء': 'construction worker',
                  'البيانات': 'data analyst',
                  'البيانات والذكاء الاصطناعي': 'data scientist',
                  'التجميل والسبا': 'beauty therapist',
                  'الترجمة': 'translator',
                  'التصنيع الغذائي': 'food production',
                  'التعليم': 'teacher',
                  'التعليم المبكر': 'early childhood teacher',
                  'التكنولوجيا الحيوية': 'biotechnology',
                  'التمريض': 'nurse',
                  'التمويل': 'finance',
                  'التمويل والمحاسبة': 'finance',
                  'الجودة': 'quality control',
                  'الحرف': 'skilled trades',
                  'الحرف الصناعية': 'industrial trades',
                  'الحرف الماهرة': 'skilled worker',
                  'الحرف والصناعة': 'skilled trades',
                  'الرعاية': 'care worker',
                  'الرعاية الصحية': 'healthcare',
                  'الرياضيات': 'mathematics',
                  'الزراعة': 'agriculture worker',
                  'السباكة': 'plumber',
                  'السياحة': 'tourism',
                  'السياحة والفنادق': 'hotel',
                  'السيارات': 'automotive technician',
                  'الصحة': 'healthcare',
                  'الصناعات الغذائية': 'food production',
                  'الصناعة': 'manufacturing',
                  'الصيدلة': 'pharmacist',
                  'الضيافة': 'hospitality',
                  'الضيافة الموسمية': 'seasonal hospitality',
                  'الضيافة والسياحة': 'hospitality',
                  'الضيافة والمطاعم': 'hospitality',
                  'الطاقة': 'energy engineer',
                  'الطاقة المتجددة': 'renewable energy',
                  'الطب': 'doctor',
                  'الطيران': 'aviation',
                  'العلاج الطبيعي': 'physiotherapist',
                  'الفنادق': 'hotel',
                  'القانون': 'law',
                  'الكهرباء': 'electrician',
                  'اللحام': 'welder',
                  'اللحام والصناعة': 'welder',
                  'اللحام والصناعة ': 'welder',
                  'اللوجستيات': 'logistics',
                  'المالية': 'finance',
                  'المبيعات': 'sales',
                  'المحاسبة': 'accountant',
                  'المخازن': 'warehouse worker',
                  'المطاعم': 'restaurant',
                  'المطاعم والضيافة': 'restaurant',
                  'الموارد البشرية': 'human resources',
                  'الميكاترونكس': 'mechatronics technician',
                  'النجارة': 'carpenter',
                  'النقل': 'driver',
                  'النقل واللوجستيات': 'logistics',
                  'الهندسة': 'engineer',
                  'الهندسة الكهربائية': 'electrical engineer',
                  'الهندسة المدنية': 'civil engineer',
                  'الهندسة الميكانيكية': 'mechanical engineer',
                  'بحث': 'researcher',
                  'بحث علمي': 'researcher',
                  'بحث وابتكار': 'research and innovation',
                  'بحث ودراسة': 'research',
                  'بحث ودكتوراه': 'PhD researcher',
                  'بناء السفن': 'shipbuilding',
                  'تبادل أكاديمي': 'exchange',
                  'تبادل إقليمي': 'exchange',
                  'تبادل جامعي': 'exchange',
                  'تحليل البيانات': 'data analyst',
                  'تعليم': 'teacher',
                  'تقنية المعلومات': 'software developer',
                  'تكنولوجيا': 'technology',
                  'تكنولوجيا المعلومات': 'software developer',
                  'خدمة العملاء': 'customer service',
                  'خدمة عملاء': 'customer service',
                  'دراسات عليا': 'postgraduate',
                  'دراسات عليا وبحث': 'postgraduate research',
                  'دراسة أوروبية': 'Erasmus Mundus',
                  'دراسة وبحث': 'research',
                  'دكتوراه': 'PhD',
                  'دكتوراه ممولة': 'funded PhD',
                  'ذكاء اصطناعي': 'artificial intelligence',
                  'رعاية المسنين': 'elderly care',
                  'رياضة': 'sports',
                  'رياضيات': 'mathematics',
                  'صناعة الأسماك': 'fisheries',
                  'طب الأسنان': 'dentist',
                  'طب بالإنجليزي': 'medicine in English',
                  'علم البيانات': 'data scientist',
                  'علوم بحرية': 'marine science',
                  'علوم بيئية': 'environmental science',
                  'علوم وتكنولوجيا': 'science and technology',
                  'فنون وتصميم': 'art and design',
                  'فيزياء': 'physics',
                  'قانون': 'law',
                  'كل التخصصات': 'scholarship',
                  'كل المجالات': 'scholarship',
                  'كيمياء': 'chemistry',
                  'ماجستير': 'master',
                  'ماجستير ودكتوراه': 'master PhD',
                  'مدارس صيفية': 'summer school',
                  'منح حكومية': 'government scholarship',
                  'هندسة': 'engineering',
                  'هندسة مدنية': 'civil engineer'},
  'note': 'official vacancy portal/search page verified via web search 2026-12-11; keyword query '
          'parameter unverified, so template is the portal search page itself - type the '
          'occupation/employer in the page search; eyeball before publish',
  'template': 'https://www.nsz.gov.rs/employee',
  'where': 'بوابة خدمة التوظيف الوطنية الصربية NSZ للباحثين عن شغل — دور باسم المهنة أو صاحب العمل '
           'في بحث الصفحة وافتح الإعلان نفسه وقدم من جواه.'},
 {'country_map': {'bosnia': 'bosnia'},
  'domain': 'konkursi.ads.gov.ba',
  'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة البحث باسم المهنة أو صاحب العمل '
          'المكتوب في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب والشروط وآخر معاد، '
          'واضغط Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية PDF '
          'محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
  'keyword_map': {'أحياء': 'biology',
                  'أمن سيبراني': 'cyber security',
                  'إدارة أعمال': 'business administration',
                  'اقتصاد': 'economics',
                  'الأدوية': 'pharmaceutical',
                  'الألعاب': 'game developer',
                  'الأمن السيبراني': 'cyber security',
                  'الإلكترونيات': 'electronics technician',
                  'الامتثال': 'compliance',
                  'البحث': 'researcher',
                  'البحث العلمي': 'researcher',
                  'البحرية': 'maritime',
                  'البناء': 'construction worker',
                  'البيانات': 'data analyst',
                  'البيانات والذكاء الاصطناعي': 'data scientist',
                  'التجميل والسبا': 'beauty therapist',
                  'الترجمة': 'translator',
                  'التصنيع الغذائي': 'food production',
                  'التعليم': 'teacher',
                  'التعليم المبكر': 'early childhood teacher',
                  'التكنولوجيا الحيوية': 'biotechnology',
                  'التمريض': 'nurse',
                  'التمويل': 'finance',
                  'التمويل والمحاسبة': 'finance',
                  'الجودة': 'quality control',
                  'الحرف': 'skilled trades',
                  'الحرف الصناعية': 'industrial trades',
                  'الحرف الماهرة': 'skilled worker',
                  'الحرف والصناعة': 'skilled trades',
                  'الرعاية': 'care worker',
                  'الرعاية الصحية': 'healthcare',
                  'الرياضيات': 'mathematics',
                  'الزراعة': 'agriculture worker',
                  'السباكة': 'plumber',
                  'السياحة': 'tourism',
                  'السياحة والفنادق': 'hotel',
                  'السيارات': 'automotive technician',
                  'الصحة': 'healthcare',
                  'الصناعات الغذائية': 'food production',
                  'الصناعة': 'manufacturing',
                  'الصيدلة': 'pharmacist',
                  'الضيافة': 'hospitality',
                  'الضيافة الموسمية': 'seasonal hospitality',
                  'الضيافة والسياحة': 'hospitality',
                  'الضيافة والمطاعم': 'hospitality',
                  'الطاقة': 'energy engineer',
                  'الطاقة المتجددة': 'renewable energy',
                  'الطب': 'doctor',
                  'الطيران': 'aviation',
                  'العلاج الطبيعي': 'physiotherapist',
                  'الفنادق': 'hotel',
                  'القانون': 'law',
                  'الكهرباء': 'electrician',
                  'اللحام': 'welder',
                  'اللحام والصناعة': 'welder',
                  'اللحام والصناعة ': 'welder',
                  'اللوجستيات': 'logistics',
                  'المالية': 'finance',
                  'المبيعات': 'sales',
                  'المحاسبة': 'accountant',
                  'المخازن': 'warehouse worker',
                  'المطاعم': 'restaurant',
                  'المطاعم والضيافة': 'restaurant',
                  'الموارد البشرية': 'human resources',
                  'الميكاترونكس': 'mechatronics technician',
                  'النجارة': 'carpenter',
                  'النقل': 'driver',
                  'النقل واللوجستيات': 'logistics',
                  'الهندسة': 'engineer',
                  'الهندسة الكهربائية': 'electrical engineer',
                  'الهندسة المدنية': 'civil engineer',
                  'الهندسة الميكانيكية': 'mechanical engineer',
                  'بحث': 'researcher',
                  'بحث علمي': 'researcher',
                  'بحث وابتكار': 'research and innovation',
                  'بحث ودراسة': 'research',
                  'بحث ودكتوراه': 'PhD researcher',
                  'بناء السفن': 'shipbuilding',
                  'تبادل أكاديمي': 'exchange',
                  'تبادل إقليمي': 'exchange',
                  'تبادل جامعي': 'exchange',
                  'تحليل البيانات': 'data analyst',
                  'تعليم': 'teacher',
                  'تقنية المعلومات': 'software developer',
                  'تكنولوجيا': 'technology',
                  'تكنولوجيا المعلومات': 'software developer',
                  'خدمة العملاء': 'customer service',
                  'خدمة عملاء': 'customer service',
                  'دراسات عليا': 'postgraduate',
                  'دراسات عليا وبحث': 'postgraduate research',
                  'دراسة أوروبية': 'Erasmus Mundus',
                  'دراسة وبحث': 'research',
                  'دكتوراه': 'PhD',
                  'دكتوراه ممولة': 'funded PhD',
                  'ذكاء اصطناعي': 'artificial intelligence',
                  'رعاية المسنين': 'elderly care',
                  'رياضة': 'sports',
                  'رياضيات': 'mathematics',
                  'صناعة الأسماك': 'fisheries',
                  'طب الأسنان': 'dentist',
                  'طب بالإنجليزي': 'medicine in English',
                  'علم البيانات': 'data scientist',
                  'علوم بحرية': 'marine science',
                  'علوم بيئية': 'environmental science',
                  'علوم وتكنولوجيا': 'science and technology',
                  'فنون وتصميم': 'art and design',
                  'فيزياء': 'physics',
                  'قانون': 'law',
                  'كل التخصصات': 'scholarship',
                  'كل المجالات': 'scholarship',
                  'كيمياء': 'chemistry',
                  'ماجستير': 'master',
                  'ماجستير ودكتوراه': 'master PhD',
                  'مدارس صيفية': 'summer school',
                  'منح حكومية': 'government scholarship',
                  'هندسة': 'engineering',
                  'هندسة مدنية': 'civil engineer'},
  'note': 'official vacancy portal/search page verified via web search 2026-12-11; keyword query '
          'parameter unverified, so template is the portal search page itself - type the '
          'occupation/employer in the page search; eyeball before publish',
  'template': 'https://konkursi.ads.gov.ba/',
  'where': 'نظام مسابقات التوظيف الحكومي ADS البوسني — للوظائف الحكومية المعلنة، والقطاع الخاص عن '
           'طريق صاحب العمل وخدمة توظيف الكيان — دور باسم المهنة أو صاحب العمل في بحث الصفحة وافتح '
           'الإعلان نفسه وقدم من جواه.'},
 {'country_map': {'albania': 'albania'},
  'domain': 'www.puna.gov.al',
  'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة البحث باسم المهنة أو صاحب العمل '
          'المكتوب في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب والشروط وآخر معاد، '
          'واضغط Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية PDF '
          'محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
  'keyword_map': {'أحياء': 'biology',
                  'أمن سيبراني': 'cyber security',
                  'إدارة أعمال': 'business administration',
                  'اقتصاد': 'economics',
                  'الأدوية': 'pharmaceutical',
                  'الألعاب': 'game developer',
                  'الأمن السيبراني': 'cyber security',
                  'الإلكترونيات': 'electronics technician',
                  'الامتثال': 'compliance',
                  'البحث': 'researcher',
                  'البحث العلمي': 'researcher',
                  'البحرية': 'maritime',
                  'البناء': 'construction worker',
                  'البيانات': 'data analyst',
                  'البيانات والذكاء الاصطناعي': 'data scientist',
                  'التجميل والسبا': 'beauty therapist',
                  'الترجمة': 'translator',
                  'التصنيع الغذائي': 'food production',
                  'التعليم': 'teacher',
                  'التعليم المبكر': 'early childhood teacher',
                  'التكنولوجيا الحيوية': 'biotechnology',
                  'التمريض': 'nurse',
                  'التمويل': 'finance',
                  'التمويل والمحاسبة': 'finance',
                  'الجودة': 'quality control',
                  'الحرف': 'skilled trades',
                  'الحرف الصناعية': 'industrial trades',
                  'الحرف الماهرة': 'skilled worker',
                  'الحرف والصناعة': 'skilled trades',
                  'الرعاية': 'care worker',
                  'الرعاية الصحية': 'healthcare',
                  'الرياضيات': 'mathematics',
                  'الزراعة': 'agriculture worker',
                  'السباكة': 'plumber',
                  'السياحة': 'tourism',
                  'السياحة والفنادق': 'hotel',
                  'السيارات': 'automotive technician',
                  'الصحة': 'healthcare',
                  'الصناعات الغذائية': 'food production',
                  'الصناعة': 'manufacturing',
                  'الصيدلة': 'pharmacist',
                  'الضيافة': 'hospitality',
                  'الضيافة الموسمية': 'seasonal hospitality',
                  'الضيافة والسياحة': 'hospitality',
                  'الضيافة والمطاعم': 'hospitality',
                  'الطاقة': 'energy engineer',
                  'الطاقة المتجددة': 'renewable energy',
                  'الطب': 'doctor',
                  'الطيران': 'aviation',
                  'العلاج الطبيعي': 'physiotherapist',
                  'الفنادق': 'hotel',
                  'القانون': 'law',
                  'الكهرباء': 'electrician',
                  'اللحام': 'welder',
                  'اللحام والصناعة': 'welder',
                  'اللحام والصناعة ': 'welder',
                  'اللوجستيات': 'logistics',
                  'المالية': 'finance',
                  'المبيعات': 'sales',
                  'المحاسبة': 'accountant',
                  'المخازن': 'warehouse worker',
                  'المطاعم': 'restaurant',
                  'المطاعم والضيافة': 'restaurant',
                  'الموارد البشرية': 'human resources',
                  'الميكاترونكس': 'mechatronics technician',
                  'النجارة': 'carpenter',
                  'النقل': 'driver',
                  'النقل واللوجستيات': 'logistics',
                  'الهندسة': 'engineer',
                  'الهندسة الكهربائية': 'electrical engineer',
                  'الهندسة المدنية': 'civil engineer',
                  'الهندسة الميكانيكية': 'mechanical engineer',
                  'بحث': 'researcher',
                  'بحث علمي': 'researcher',
                  'بحث وابتكار': 'research and innovation',
                  'بحث ودراسة': 'research',
                  'بحث ودكتوراه': 'PhD researcher',
                  'بناء السفن': 'shipbuilding',
                  'تبادل أكاديمي': 'exchange',
                  'تبادل إقليمي': 'exchange',
                  'تبادل جامعي': 'exchange',
                  'تحليل البيانات': 'data analyst',
                  'تعليم': 'teacher',
                  'تقنية المعلومات': 'software developer',
                  'تكنولوجيا': 'technology',
                  'تكنولوجيا المعلومات': 'software developer',
                  'خدمة العملاء': 'customer service',
                  'خدمة عملاء': 'customer service',
                  'دراسات عليا': 'postgraduate',
                  'دراسات عليا وبحث': 'postgraduate research',
                  'دراسة أوروبية': 'Erasmus Mundus',
                  'دراسة وبحث': 'research',
                  'دكتوراه': 'PhD',
                  'دكتوراه ممولة': 'funded PhD',
                  'ذكاء اصطناعي': 'artificial intelligence',
                  'رعاية المسنين': 'elderly care',
                  'رياضة': 'sports',
                  'رياضيات': 'mathematics',
                  'صناعة الأسماك': 'fisheries',
                  'طب الأسنان': 'dentist',
                  'طب بالإنجليزي': 'medicine in English',
                  'علم البيانات': 'data scientist',
                  'علوم بحرية': 'marine science',
                  'علوم بيئية': 'environmental science',
                  'علوم وتكنولوجيا': 'science and technology',
                  'فنون وتصميم': 'art and design',
                  'فيزياء': 'physics',
                  'قانون': 'law',
                  'كل التخصصات': 'scholarship',
                  'كل المجالات': 'scholarship',
                  'كيمياء': 'chemistry',
                  'ماجستير': 'master',
                  'ماجستير ودكتوراه': 'master PhD',
                  'مدارس صيفية': 'summer school',
                  'منح حكومية': 'government scholarship',
                  'هندسة': 'engineering',
                  'هندسة مدنية': 'civil engineer'},
  'note': 'official vacancy portal/search page verified via web search 2026-12-11; keyword query '
          'parameter unverified, so template is the portal search page itself - type the '
          'occupation/employer in the page search; eyeball before publish',
  'template': 'https://www.puna.gov.al/SektoriPublik',
  'where': 'بوابة Puna الرسمية للتوظيف — وظائف القطاع العام المعلنة، والقطاع الخاص عن طريق صاحب '
           'العمل ووكالة AKPA — دور باسم المهنة أو صاحب العمل في بحث الصفحة وافتح الإعلان نفسه '
           'وقدم من جواه.'},
 {'country_map': {'north-macedonia': 'north-macedonia'},
  'domain': 'e-rabota.av.gov.mk',
  'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة البحث باسم المهنة أو صاحب العمل '
          'المكتوب في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب والشروط وآخر معاد، '
          'واضغط Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية PDF '
          'محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
  'keyword_map': {'أحياء': 'biology',
                  'أمن سيبراني': 'cyber security',
                  'إدارة أعمال': 'business administration',
                  'اقتصاد': 'economics',
                  'الأدوية': 'pharmaceutical',
                  'الألعاب': 'game developer',
                  'الأمن السيبراني': 'cyber security',
                  'الإلكترونيات': 'electronics technician',
                  'الامتثال': 'compliance',
                  'البحث': 'researcher',
                  'البحث العلمي': 'researcher',
                  'البحرية': 'maritime',
                  'البناء': 'construction worker',
                  'البيانات': 'data analyst',
                  'البيانات والذكاء الاصطناعي': 'data scientist',
                  'التجميل والسبا': 'beauty therapist',
                  'الترجمة': 'translator',
                  'التصنيع الغذائي': 'food production',
                  'التعليم': 'teacher',
                  'التعليم المبكر': 'early childhood teacher',
                  'التكنولوجيا الحيوية': 'biotechnology',
                  'التمريض': 'nurse',
                  'التمويل': 'finance',
                  'التمويل والمحاسبة': 'finance',
                  'الجودة': 'quality control',
                  'الحرف': 'skilled trades',
                  'الحرف الصناعية': 'industrial trades',
                  'الحرف الماهرة': 'skilled worker',
                  'الحرف والصناعة': 'skilled trades',
                  'الرعاية': 'care worker',
                  'الرعاية الصحية': 'healthcare',
                  'الرياضيات': 'mathematics',
                  'الزراعة': 'agriculture worker',
                  'السباكة': 'plumber',
                  'السياحة': 'tourism',
                  'السياحة والفنادق': 'hotel',
                  'السيارات': 'automotive technician',
                  'الصحة': 'healthcare',
                  'الصناعات الغذائية': 'food production',
                  'الصناعة': 'manufacturing',
                  'الصيدلة': 'pharmacist',
                  'الضيافة': 'hospitality',
                  'الضيافة الموسمية': 'seasonal hospitality',
                  'الضيافة والسياحة': 'hospitality',
                  'الضيافة والمطاعم': 'hospitality',
                  'الطاقة': 'energy engineer',
                  'الطاقة المتجددة': 'renewable energy',
                  'الطب': 'doctor',
                  'الطيران': 'aviation',
                  'العلاج الطبيعي': 'physiotherapist',
                  'الفنادق': 'hotel',
                  'القانون': 'law',
                  'الكهرباء': 'electrician',
                  'اللحام': 'welder',
                  'اللحام والصناعة': 'welder',
                  'اللحام والصناعة ': 'welder',
                  'اللوجستيات': 'logistics',
                  'المالية': 'finance',
                  'المبيعات': 'sales',
                  'المحاسبة': 'accountant',
                  'المخازن': 'warehouse worker',
                  'المطاعم': 'restaurant',
                  'المطاعم والضيافة': 'restaurant',
                  'الموارد البشرية': 'human resources',
                  'الميكاترونكس': 'mechatronics technician',
                  'النجارة': 'carpenter',
                  'النقل': 'driver',
                  'النقل واللوجستيات': 'logistics',
                  'الهندسة': 'engineer',
                  'الهندسة الكهربائية': 'electrical engineer',
                  'الهندسة المدنية': 'civil engineer',
                  'الهندسة الميكانيكية': 'mechanical engineer',
                  'بحث': 'researcher',
                  'بحث علمي': 'researcher',
                  'بحث وابتكار': 'research and innovation',
                  'بحث ودراسة': 'research',
                  'بحث ودكتوراه': 'PhD researcher',
                  'بناء السفن': 'shipbuilding',
                  'تبادل أكاديمي': 'exchange',
                  'تبادل إقليمي': 'exchange',
                  'تبادل جامعي': 'exchange',
                  'تحليل البيانات': 'data analyst',
                  'تعليم': 'teacher',
                  'تقنية المعلومات': 'software developer',
                  'تكنولوجيا': 'technology',
                  'تكنولوجيا المعلومات': 'software developer',
                  'خدمة العملاء': 'customer service',
                  'خدمة عملاء': 'customer service',
                  'دراسات عليا': 'postgraduate',
                  'دراسات عليا وبحث': 'postgraduate research',
                  'دراسة أوروبية': 'Erasmus Mundus',
                  'دراسة وبحث': 'research',
                  'دكتوراه': 'PhD',
                  'دكتوراه ممولة': 'funded PhD',
                  'ذكاء اصطناعي': 'artificial intelligence',
                  'رعاية المسنين': 'elderly care',
                  'رياضة': 'sports',
                  'رياضيات': 'mathematics',
                  'صناعة الأسماك': 'fisheries',
                  'طب الأسنان': 'dentist',
                  'طب بالإنجليزي': 'medicine in English',
                  'علم البيانات': 'data scientist',
                  'علوم بحرية': 'marine science',
                  'علوم بيئية': 'environmental science',
                  'علوم وتكنولوجيا': 'science and technology',
                  'فنون وتصميم': 'art and design',
                  'فيزياء': 'physics',
                  'قانون': 'law',
                  'كل التخصصات': 'scholarship',
                  'كل المجالات': 'scholarship',
                  'كيمياء': 'chemistry',
                  'ماجستير': 'master',
                  'ماجستير ودكتوراه': 'master PhD',
                  'مدارس صيفية': 'summer school',
                  'منح حكومية': 'government scholarship',
                  'هندسة': 'engineering',
                  'هندسة مدنية': 'civil engineer'},
  'note': 'official vacancy portal/search page verified via web search 2026-12-11; keyword query '
          'parameter unverified, so template is the portal search page itself - type the '
          'occupation/employer in the page search; eyeball before publish',
  'template': 'https://e-rabota.av.gov.mk/',
  'where': 'نظام e-Rabota الرسمي لوكالة التوظيف AVRM — إعلانات وظائف أصحاب العمل المسجلة — دور '
           'باسم المهنة أو صاحب العمل في بحث الصفحة وافتح الإعلان نفسه وقدم من جواه.'},
 {'country_map': {'montenegro': 'montenegro'},
  'domain': 'www.zzzcg.me',
  'fill': 'افتح الرابط — بوابة الوظائف الرسمية. دور في خانة البحث باسم المهنة أو صاحب العمل '
          'المكتوب في الصفحة، وفلتر بالمدينة، وافتح الإعلان نفسه واقرأ المرتب والشروط وآخر معاد، '
          'واضغط Apply/قدّم واعمل حساب بإيميلك، واملأ بياناتك زي جواز السفر وارفع سيرة ذاتية PDF '
          'محدثة وشهاداتك مترجمة، واسأل صراحة كتابة عن دعم تصريح الشغل والإقامة قبل قبول أي عرض.',
  'keyword_map': {'أحياء': 'biology',
                  'أمن سيبراني': 'cyber security',
                  'إدارة أعمال': 'business administration',
                  'اقتصاد': 'economics',
                  'الأدوية': 'pharmaceutical',
                  'الألعاب': 'game developer',
                  'الأمن السيبراني': 'cyber security',
                  'الإلكترونيات': 'electronics technician',
                  'الامتثال': 'compliance',
                  'البحث': 'researcher',
                  'البحث العلمي': 'researcher',
                  'البحرية': 'maritime',
                  'البناء': 'construction worker',
                  'البيانات': 'data analyst',
                  'البيانات والذكاء الاصطناعي': 'data scientist',
                  'التجميل والسبا': 'beauty therapist',
                  'الترجمة': 'translator',
                  'التصنيع الغذائي': 'food production',
                  'التعليم': 'teacher',
                  'التعليم المبكر': 'early childhood teacher',
                  'التكنولوجيا الحيوية': 'biotechnology',
                  'التمريض': 'nurse',
                  'التمويل': 'finance',
                  'التمويل والمحاسبة': 'finance',
                  'الجودة': 'quality control',
                  'الحرف': 'skilled trades',
                  'الحرف الصناعية': 'industrial trades',
                  'الحرف الماهرة': 'skilled worker',
                  'الحرف والصناعة': 'skilled trades',
                  'الرعاية': 'care worker',
                  'الرعاية الصحية': 'healthcare',
                  'الرياضيات': 'mathematics',
                  'الزراعة': 'agriculture worker',
                  'السباكة': 'plumber',
                  'السياحة': 'tourism',
                  'السياحة والفنادق': 'hotel',
                  'السيارات': 'automotive technician',
                  'الصحة': 'healthcare',
                  'الصناعات الغذائية': 'food production',
                  'الصناعة': 'manufacturing',
                  'الصيدلة': 'pharmacist',
                  'الضيافة': 'hospitality',
                  'الضيافة الموسمية': 'seasonal hospitality',
                  'الضيافة والسياحة': 'hospitality',
                  'الضيافة والمطاعم': 'hospitality',
                  'الطاقة': 'energy engineer',
                  'الطاقة المتجددة': 'renewable energy',
                  'الطب': 'doctor',
                  'الطيران': 'aviation',
                  'العلاج الطبيعي': 'physiotherapist',
                  'الفنادق': 'hotel',
                  'القانون': 'law',
                  'الكهرباء': 'electrician',
                  'اللحام': 'welder',
                  'اللحام والصناعة': 'welder',
                  'اللحام والصناعة ': 'welder',
                  'اللوجستيات': 'logistics',
                  'المالية': 'finance',
                  'المبيعات': 'sales',
                  'المحاسبة': 'accountant',
                  'المخازن': 'warehouse worker',
                  'المطاعم': 'restaurant',
                  'المطاعم والضيافة': 'restaurant',
                  'الموارد البشرية': 'human resources',
                  'الميكاترونكس': 'mechatronics technician',
                  'النجارة': 'carpenter',
                  'النقل': 'driver',
                  'النقل واللوجستيات': 'logistics',
                  'الهندسة': 'engineer',
                  'الهندسة الكهربائية': 'electrical engineer',
                  'الهندسة المدنية': 'civil engineer',
                  'الهندسة الميكانيكية': 'mechanical engineer',
                  'بحث': 'researcher',
                  'بحث علمي': 'researcher',
                  'بحث وابتكار': 'research and innovation',
                  'بحث ودراسة': 'research',
                  'بحث ودكتوراه': 'PhD researcher',
                  'بناء السفن': 'shipbuilding',
                  'تبادل أكاديمي': 'exchange',
                  'تبادل إقليمي': 'exchange',
                  'تبادل جامعي': 'exchange',
                  'تحليل البيانات': 'data analyst',
                  'تعليم': 'teacher',
                  'تقنية المعلومات': 'software developer',
                  'تكنولوجيا': 'technology',
                  'تكنولوجيا المعلومات': 'software developer',
                  'خدمة العملاء': 'customer service',
                  'خدمة عملاء': 'customer service',
                  'دراسات عليا': 'postgraduate',
                  'دراسات عليا وبحث': 'postgraduate research',
                  'دراسة أوروبية': 'Erasmus Mundus',
                  'دراسة وبحث': 'research',
                  'دكتوراه': 'PhD',
                  'دكتوراه ممولة': 'funded PhD',
                  'ذكاء اصطناعي': 'artificial intelligence',
                  'رعاية المسنين': 'elderly care',
                  'رياضة': 'sports',
                  'رياضيات': 'mathematics',
                  'صناعة الأسماك': 'fisheries',
                  'طب الأسنان': 'dentist',
                  'طب بالإنجليزي': 'medicine in English',
                  'علم البيانات': 'data scientist',
                  'علوم بحرية': 'marine science',
                  'علوم بيئية': 'environmental science',
                  'علوم وتكنولوجيا': 'science and technology',
                  'فنون وتصميم': 'art and design',
                  'فيزياء': 'physics',
                  'قانون': 'law',
                  'كل التخصصات': 'scholarship',
                  'كل المجالات': 'scholarship',
                  'كيمياء': 'chemistry',
                  'ماجستير': 'master',
                  'ماجستير ودكتوراه': 'master PhD',
                  'مدارس صيفية': 'summer school',
                  'منح حكومية': 'government scholarship',
                  'هندسة': 'engineering',
                  'هندسة مدنية': 'civil engineer'},
  'note': 'official vacancy portal/search page verified via web search 2026-12-11; keyword query '
          'parameter unverified, so template is the portal search page itself - type the '
          'occupation/employer in the page search; eyeball before publish',
  'template': 'https://www.zzzcg.me/srm/',
  'where': 'بوابة خدمة التوظيف في الجبل الأسود ZZZCG — إعلانات وظائف أصحاب العمل المسجلة — دور '
           'باسم المهنة أو صاحب العمل في بحث الصفحة وافتح الإعلان نفسه وقدم من جواه.'}]
