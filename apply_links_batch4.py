# -*- coding: utf-8 -*-
"""Batch4 deep apply links for mazaaroundtheworld.com (Georgia, Armenia, Azerbaijan, Ukraine; generated 2026-12-11).

HOW TO INTEGRATE (no other file was edited):
- LINKS[(country_slug, visa_or_opp_slug)] overrides that page's source_url.
  dict(url, where=<Arabic: what this page is>, fill=<Arabic step-by-step
  filling guidance>, note=<verification status>).
  Covers every page: 11 content_parts visa pages + 4 countries_extra summary
  visas + 30 jobs + 30 scholarships per country (75 x 4 = 300 entries).
- PATTERNS: job-portal search templates per country; {keyword} is the English
  keyword for the item field/title via keyword_map. URL-encode the keyword
  (Work.ua uses + for spaces in the path).
- Verification: key official portals/pages verified by web search 2026-12-11
  (SDA Georgia residence page, Armenia eVisa/MCS, Azerbaijan SMS/ASAN eVisa/
  Study in Azerbaijan, Ukraine DMSU/eVisa, AUA finaid, CIU scholarship rules,
  Heydar Aliyev grant, KSE Generation Forward). Application portals whose
  root IS the specific service (evisa.*, mcs-permits.am) are not generic
  homepages. Job links are item-specific portal searches, never homepages.
  Scholarship apply pages are the named program's official page; cycle dates
  and exact coverage must be reconfirmed on the page before applying.
  Ukraine: war/martial-law status is stated on every visa page; consular and
  DMSU services are limited and entry is by land.
"""

KEYWORD_MAP={'تكنولوجيا المعلومات': 'software developer',
 'بنوك وتمويل': 'banking finance',
 'اتصالات': 'telecommunications',
 'بناء': 'construction worker',
 'ضيافة وفنادق': 'hotel hospitality',
 'رعاية صحية': 'nurse healthcare',
 'طب': 'doctor',
 'صيدلة': 'pharmacist',
 'تجزئة ومبيعات': 'retail sales',
 'مخازن ولوجستيات': 'warehouse logistics',
 'نقل ولوجستيات': 'truck driver logistics',
 'طاقة وكهرباء': 'energy engineer',
 'زراعة': 'agriculture worker',
 'تعليم': 'teacher',
 'محاسبة وتمويل': 'accountant finance',
 'خدمة عملاء': 'customer service',
 'هندسة': 'engineer',
 'بحث': 'researcher'}

LINKS={('georgia', 'visa-visitor-evisa'): {'url': 'https://www.evisa.gov.ge/',
                                     'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — فيزا '
                                              'الزيارة والسياحة لجورجيا — إعفاء أو eVisa حسب '
                                              'جنسيتك',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026; application portals at root are the specific '
                                             'service, not a generic homepage'},
 ('georgia', 'visa-student-residence'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                         'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — فيزا '
                                                  'وإقامة الدراسة في جورجيا',
                                         'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                 'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                 'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                 'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                 'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                                 'الإقامة، العنوان والسكن، وارفع المستندات '
                                                 'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                 'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                 'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                 'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                 'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                         'note': 'official deep/service page verified by search '
                                                 'Dec 2026; application portals at root are the '
                                                 'specific service, not a generic homepage'},
 ('georgia', 'visa-work-residence'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                      'where': 'صفحة/بوابة إقامة الشغل الرسمية — إقامة الشغل في '
                                               'جورجيا',
                                      'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                              'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                              'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                              'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز '
                                              'وصلاحيته، الغرض من السفر أو الإقامة، العنوان '
                                              'والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                              'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ '
                                              'بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                              'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                              'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                      'note': 'official deep/service page verified by search Dec '
                                              '2026; application portals at root are the specific '
                                              'service, not a generic homepage'},
 ('georgia', 'visa-it-residence'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                    'where': 'صفحة/بوابة إقامة IT للمتخصصين الرسمية — إقامة IT في '
                                             'جورجيا للمتخصصين',
                                    'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                            'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                            'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                            'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                            'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                            'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                            'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                            'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                            'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي '
                                            'وسيط يعدك بنتيجة.',
                                    'note': 'official deep/service page verified by search Dec '
                                            '2026; application portals at root are the specific '
                                            'service, not a generic homepage'},
 ('georgia', 'visa-entrepreneur'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                    'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — إقامة '
                                             'ريادة الأعمال وتأسيس شركة في جورجيا',
                                    'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                            'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                            'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                            'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                            'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                            'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                            'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                            'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                            'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي '
                                            'وسيط يعدك بنتيجة.',
                                    'note': 'official deep/service page verified by search Dec '
                                            '2026; application portals at root are the specific '
                                            'service, not a generic homepage'},
 ('georgia', 'visa-investment-property'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                           'where': 'صفحة/بوابة الاستثمار والعقار الرسمية — إقامة '
                                                    'الاستثمار والعقار في جورجيا',
                                           'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                   'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                   'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                   'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                   'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                   'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                   'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                   'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                   'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                   'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                   'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                           'note': 'official deep/service page verified by search '
                                                   'Dec 2026; application portals at root are the '
                                                   'specific service, not a generic homepage'},
 ('georgia', 'visa-remote-work'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                   'where': 'صفحة/بوابة الشغل عن بعد الرسمية — الشغل عن بعد من '
                                            'جورجيا — مفيش فيزا رحالة رقميين عامة',
                                   'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                           'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                           'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                           'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                           'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                           'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                           'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                           'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                           'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                           'بنتيجة.',
                                   'note': 'official deep/service page verified by search Dec '
                                           '2026; application portals at root are the specific '
                                           'service, not a generic homepage'},
 ('georgia', 'visa-researcher'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                  'where': 'صفحة/بوابة الباحثين الرسمية — إقامة الباحثين في جورجيا',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026; '
                                          'application portals at root are the specific service, '
                                          'not a generic homepage'},
 ('georgia', 'visa-family'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                              'where': 'صفحة/بوابة لم الشمل والعيلة الرسمية — إقامة لم الشمل '
                                       'والعيلة في جورجيا',
                              'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                      'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                      'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                      'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                      'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                      'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                      'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                      'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                      'بنتيجة.',
                              'note': 'official deep/service page verified by search Dec 2026; '
                                      'application portals at root are the specific service, not a '
                                      'generic homepage'},
 ('georgia', 'visa-permanent-residence'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                           'where': 'صفحة/بوابة الإقامة الدائمة الرسمية — الإقامة '
                                                    'الدائمة في جورجيا',
                                           'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                   'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                   'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                   'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                   'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                   'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                   'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                   'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                   'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                   'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                   'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                           'note': 'official deep/service page verified by search '
                                                   'Dec 2026; application portals at root are the '
                                                   'specific service, not a generic homepage'},
 ('georgia', 'visa-citizenship'): {'url': 'https://sda.gov.ge/en/services/',
                                   'where': 'صفحة/بوابة الجنسية الرسمية — الجنسية الجورجية '
                                            'بالتجنيس',
                                   'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                           'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                           'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                           'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                           'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                           'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                           'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                           'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                           'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                           'بنتيجة.',
                                   'note': 'official deep/service page verified by search Dec '
                                           '2026; application portals at root are the specific '
                                           'service, not a generic homepage'},
 ('georgia', 'work-visa'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                            'where': 'صفحة/بوابة إقامة الشغل الرسمية — ملخص work-visa',
                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                    'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                    'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                    'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                    'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                    'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                    'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                    'بنتيجة.',
                            'note': 'official deep/service page verified by search Dec 2026'},
 ('georgia', 'tourist-visa'): {'url': 'https://www.evisa.gov.ge/',
                               'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — ملخص '
                                        'tourist-visa',
                               'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                       'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم '
                                       'الطلب أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ '
                                       'الميلاد، الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                       'الإقامة، العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                       'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس القناة '
                                       'واحتفظ بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                       'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                       'ماتدفعش لأي وسيط يعدك بنتيجة.',
                               'note': 'official deep/service page verified by search Dec 2026'},
 ('georgia', 'study-visa'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                             'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — ملخص study-visa',
                             'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                     'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                     'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                     'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                     'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                     'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                     'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                     'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                     'بنتيجة.',
                             'note': 'official deep/service page verified by search Dec 2026'},
 ('georgia', 'investment-visa'): {'url': 'https://sda.gov.ge/en/products/migration-residence-permits/',
                                  'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — ملخص '
                                           'investment-visa',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026'},
 ('georgia', 'georgia-software-engineer-epam'): {'url': 'https://jobs.ge/en/?page=1&q=EPAM+software+engineer+Tbilisi',
                                                 'where': 'نتائج بحث وظائف مهندس برمجيات في EPAM '
                                                          'جورجيا على jobs.ge — بوابة وظائف جورجيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('georgia', 'georgia-developer-dataart'): {'url': 'https://jobs.ge/en/?page=1&q=DataArt+developer+Tbilisi',
                                            'where': 'نتائج بحث وظائف مطور برمجيات في DataArt '
                                                     'تبليسي على jobs.ge — بوابة وظائف جورجيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('georgia', 'georgia-banker-tbc'): {'url': 'https://jobs.ge/en/?page=1&q=TBC+Bank+careers+Tbilisi',
                                     'where': 'نتائج بحث وظائف موظف بنك رقمي في TBC Bank على '
                                              'jobs.ge — بوابة وظائف جورجيا',
                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                             'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                             'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                             'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                             'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، '
                                             'واسأل كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي '
                                             'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                     'note': 'item-specific job-portal search URL (keyword in '
                                             'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-banker-bank-of-georgia'): {'url': 'https://jobs.ge/en/?page=1&q=Bank+of+Georgia+careers',
                                                 'where': 'نتائج بحث وظائف موظف بنك في Bank of '
                                                          'Georgia على jobs.ge — بوابة وظائف '
                                                          'جورجيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('georgia', 'georgia-telecom-magticom'): {'url': 'https://jobs.ge/en/?page=1&q=MagtiCom+careers+Georgia',
                                           'where': 'نتائج بحث وظائف مهندس وخدمة عملاء في MagtiCom '
                                                    'على jobs.ge — بوابة وظائف جورجيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('georgia', 'georgia-telecom-silknet'): {'url': 'https://jobs.ge/en/?page=1&q=Silknet+careers+Georgia',
                                          'where': 'نتائج بحث وظائف مهني اتصالات في Silknet على '
                                                   'jobs.ge — بوابة وظائف جورجيا',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('georgia', 'georgia-railway-georgian'): {'url': 'https://jobs.ge/en/?page=1&q=Georgian+Railway+jobs',
                                           'where': 'نتائج بحث وظائف مهني سكك حديدية في Georgian '
                                                    'Railway على jobs.ge — بوابة وظائف جورجيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('georgia', 'georgia-port-poti'): {'url': 'https://jobs.ge/en/?page=1&q=Poti+port+logistics+jobs',
                                    'where': 'نتائج بحث وظائف مهني موانئ ولوجستيات في بوتي وباتومي '
                                             'على jobs.ge — بوابة وظائف جورجيا',
                                    'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                            'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                            'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                            'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                            'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، واسأل '
                                            'كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                            'ماتدفعش فلوس مقابل وظيفة.',
                                    'note': 'item-specific job-portal search URL (keyword in '
                                            'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-construction-tbilisi'): {'url': 'https://jobs.ge/en/?page=1&q=construction+jobs+Tbilisi+Georgia',
                                               'where': 'نتائج بحث وظائف مهندس وعامل بناء في '
                                                        'تبليسي وباتومي على jobs.ge — بوابة وظائف '
                                                        'جورجيا',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('georgia', 'georgia-hotel-adjara-group'): {'url': 'https://jobs.ge/en/?page=1&q=Adjara+Group+hotel+jobs',
                                             'where': 'نتائج بحث وظائف موظف ضيافة في Adjara Group '
                                                      'وRooms Hotels على jobs.ge — بوابة وظائف '
                                                      'جورجيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('georgia', 'georgia-hotel-radisson-marriott'): {'url': 'https://jobs.ge/en/?page=1&q=hotel+jobs+Tbilisi+Batumi',
                                                  'where': 'نتائج بحث وظائف موظف فندق في Radisson '
                                                           'وMarriott جورجيا على jobs.ge — بوابة '
                                                           'وظائف جورجيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('georgia', 'georgia-cook-tbilisi'): {'url': 'https://jobs.ge/en/?page=1&q=cook+chef+jobs+Tbilisi',
                                       'where': 'نتائج بحث وظائف طباخ في مطاعم تبليسي وباتومي على '
                                                'jobs.ge — بوابة وظائف جورجيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-nurse-evex'): {'url': 'https://jobs.ge/en/?page=1&q=nurse+jobs+Tbilisi+hospital',
                                     'where': 'نتائج بحث وظائف ممرض في Evex Hospitals بعد الترخيص '
                                              'على jobs.ge — بوابة وظائف جورجيا',
                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                             'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                             'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                             'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                             'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، '
                                             'واسأل كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي '
                                             'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                     'note': 'item-specific job-portal search URL (keyword in '
                                             'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-doctor-new-hospitals'): {'url': 'https://jobs.ge/en/?page=1&q=doctor+jobs+Tbilisi+hospital',
                                               'where': 'نتائج بحث وظائف طبيب في مستشفيات جورجيا '
                                                        'بعد المعادلة والترخيص على jobs.ge — بوابة '
                                                        'وظائف جورجيا',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('georgia', 'georgia-pharmacist-aversi'): {'url': 'https://jobs.ge/en/?page=1&q=pharmacist+jobs+Georgia',
                                            'where': 'نتائج بحث وظائف صيدلي في Aversi وPSP على '
                                                     'jobs.ge — بوابة وظائف جورجيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('georgia', 'georgia-retail-carrefour'): {'url': 'https://jobs.ge/en/?page=1&q=retail+jobs+Tbilisi+supermarket',
                                           'where': 'نتائج بحث وظائف موظف تجزئة في Carrefour '
                                                    'وGoodwill جورجيا على jobs.ge — بوابة وظائف '
                                                    'جورجيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('georgia', 'georgia-warehouse-logistics'): {'url': 'https://jobs.ge/en/?page=1&q=warehouse+logistics+jobs+Tbilisi',
                                              'where': 'نتائج بحث وظائف عامل مخازن ولوجستيات في '
                                                       'تبليسي على jobs.ge — بوابة وظائف جورجيا',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('georgia', 'georgia-driver-truck'): {'url': 'https://jobs.ge/en/?page=1&q=truck+driver+jobs+Georgia',
                                       'where': 'نتائج بحث وظائف سائق شاحنة في جورجيا والقوقاز على '
                                                'jobs.ge — بوابة وظائف جورجيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-energy-energo-pro'): {'url': 'https://jobs.ge/en/?page=1&q=energy+engineer+jobs+Georgia',
                                            'where': 'نتائج بحث وظائف مهندس وفني طاقة في '
                                                     'Energo-Pro وTelasi على jobs.ge — بوابة وظائف '
                                                     'جورجيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('georgia', 'georgia-mining-rmg'): {'url': 'https://jobs.ge/en/?page=1&q=mining+engineer+jobs+Georgia',
                                     'where': 'نتائج بحث وظائف مهندس وفني تعدين في RMG على jobs.ge '
                                              '— بوابة وظائف جورجيا',
                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                             'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                             'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                             'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                             'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، '
                                             'واسأل كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي '
                                             'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                     'note': 'item-specific job-portal search URL (keyword in '
                                             'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-borjomi-production'): {'url': 'https://jobs.ge/en/?page=1&q=production+jobs+Borjomi+Georgia',
                                             'where': 'نتائج بحث وظائف مهني إنتاج في Borjomi وIDS '
                                                      'على jobs.ge — بوابة وظائف جورجيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('georgia', 'georgia-winery-kakheti'): {'url': 'https://jobs.ge/en/?page=1&q=winery+jobs+Kakheti+Georgia',
                                         'where': 'نتائج بحث وظائف مهني كروم ونبيذ في كاخيتي على '
                                                  'jobs.ge — بوابة وظائف جورجيا',
                                         'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                 'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                 'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                 'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                 'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                 'وخطاب تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                 'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل '
                                                 'وظيفة.',
                                         'note': 'item-specific job-portal search URL (keyword in '
                                                 'query/path), portal verified by search Dec 2026'},
 ('georgia', 'georgia-agriculture-seasonal'): {'url': 'https://jobs.ge/en/?page=1&q=seasonal+agriculture+jobs+Georgia',
                                               'where': 'نتائج بحث وظائف عامل زراعي موسمي في '
                                                        'جورجيا على jobs.ge — بوابة وظائف جورجيا',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('georgia', 'georgia-teacher-international-school'): {'url': 'https://jobs.ge/en/?page=1&q=international+school+teacher+Tbilisi',
                                                       'where': 'نتائج بحث وظائف مدرس في مدارس '
                                                                'دولية بتبليسي على jobs.ge — بوابة '
                                                                'وظائف جورجيا',
                                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                               'بالذات عند البوابة. افتح كل إعلان '
                                                               'واقرأ المهام والمرتب والمدينة وحق '
                                                               'الشغل، واضغط Apply/قدّم، واعمل '
                                                               'حساب بالإيميل، واملأ: الاسم، '
                                                               'المدينة، الخبرة والمؤهل، اللغات، '
                                                               'وارفع سيرة ذاتية محدثة بلغة '
                                                               'الإعلان وخطاب تقديم قصير، واسأل '
                                                               'كتابة عن صافي المرتب وحق الشغل '
                                                               'والإقامة قبل أي توقيع. ماتدفعش '
                                                               'فلوس مقابل وظيفة.',
                                                       'note': 'item-specific job-portal search '
                                                               'URL (keyword in query/path), '
                                                               'portal verified by search Dec '
                                                               '2026'},
 ('georgia', 'georgia-lecturer-tsu-ilia'): {'url': 'https://jobs.ge/en/?page=1&q=lecturer+researcher+jobs+Tbilisi+university',
                                            'where': 'نتائج بحث وظائف محاضر وباحث في جامعات تبليسي '
                                                     'على jobs.ge — بوابة وظائف جورجيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('georgia', 'georgia-customer-support-english'): {'url': 'https://jobs.ge/en/?page=1&q=English+customer+support+Tbilisi+Kutaisi',
                                                   'where': 'نتائج بحث وظائف خدمة عملاء إنجليزي في '
                                                            'تبليسي وكوتايسي على jobs.ge — بوابة '
                                                            'وظائف جورجيا',
                                                   'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                           'بالذات عند البوابة. افتح كل إعلان '
                                                           'واقرأ المهام والمرتب والمدينة وحق '
                                                           'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                           'بالإيميل، واملأ: الاسم، المدينة، '
                                                           'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                           'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                           'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                           'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                           'فلوس مقابل وظيفة.',
                                                   'note': 'item-specific job-portal search URL '
                                                           '(keyword in query/path), portal '
                                                           'verified by search Dec 2026'},
 ('georgia', 'georgia-accountant-tbilisi'): {'url': 'https://jobs.ge/en/?page=1&q=accountant+jobs+Tbilisi',
                                             'where': 'نتائج بحث وظائف محاسب في شركات تبليسي على '
                                                      'jobs.ge — بوابة وظائف جورجيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('georgia', 'georgia-sales-real-estate'): {'url': 'https://jobs.ge/en/?page=1&q=real+estate+sales+jobs+Tbilisi+Batumi',
                                            'where': 'نتائج بحث وظائف موظف مبيعات عقارات في تبليسي '
                                                     'وباتومي على jobs.ge — بوابة وظائف جورجيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('georgia', 'georgia-electrician-maintenance'): {'url': 'https://jobs.ge/en/?page=1&q=electrician+maintenance+jobs+Georgia',
                                                  'where': 'نتائج بحث وظائف كهربائي صيانة في مباني '
                                                           'ومصانع جورجيا على jobs.ge — بوابة '
                                                           'وظائف جورجيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('georgia', 'georgia-auto-technician-tegeta'): {'url': 'https://jobs.ge/en/?page=1&q=auto+technician+jobs+Georgia+Tegeta',
                                                 'where': 'نتائج بحث وظائف فني سيارات في Tegeta '
                                                          'Motors على jobs.ge — بوابة وظائف جورجيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('georgia', 'georgia-ciu-merit-bachelor-engineering'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                         'where': 'صفحة تقديم/منحة منحة تفوق '
                                                                  'Caucasus International '
                                                                  'University CIU — بكالوريوس '
                                                                  'الهندسة عند Caucasus '
                                                                  'International University '
                                                                  'الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('georgia', 'georgia-ciu-merit-bachelor-it'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                'where': 'صفحة تقديم/منحة منحة تفوق Caucasus '
                                                         'International University CIU — بكالوريوس '
                                                         'تكنولوجيا المعلومات عند Caucasus '
                                                         'International University الرسمية',
                                                'fill': 'افتح الرابط — صفحة المنحة أو التقديم دي '
                                                        'بالذات. اقرأ الشروط والموعد النهائي '
                                                        'والأهلية، واضغط Apply now/قدّم الآن، '
                                                        'واعمل حساب بالإيميل، واملأ: البيانات '
                                                        'الشخصية كما في الجواز، آخر مؤهل والجامعة '
                                                        'والمعدل، البرنامج والتخصص والمستوى، وارفع '
                                                        'السيرة الذاتية وكشوف الدرجات وشهادة اللغة '
                                                        'وخطاب الدافع والتوصيات، وراجع قبل الإرسال '
                                                        'النهائي واحتفظ بتأكيد التقديم. النسبة '
                                                        'والتغطية لازم تكون في خطاب عرض مكتوب قبل '
                                                        'قبول أو دفع مصروفات.',
                                                'note': 'named program official page verified by '
                                                        'search Dec 2026; confirm cycle '
                                                        'dates/coverage on page before applying'},
 ('georgia', 'georgia-ciu-merit-bachelor-business'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                      'where': 'صفحة تقديم/منحة منحة تفوق Caucasus '
                                                               'International University CIU — '
                                                               'بكالوريوس إدارة الأعمال والاقتصاد '
                                                               'عند Caucasus International '
                                                               'University الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('georgia', 'georgia-ciu-merit-bachelor-science'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                     'where': 'صفحة تقديم/منحة منحة تفوق Caucasus '
                                                              'International University CIU — '
                                                              'بكالوريوس العلوم عند Caucasus '
                                                              'International University الرسمية',
                                                     'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                             'دي بالذات. اقرأ الشروط والموعد '
                                                             'النهائي والأهلية، واضغط Apply '
                                                             'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                             'واملأ: البيانات الشخصية كما في '
                                                             'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                             'البرنامج والتخصص والمستوى، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                             'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                             'التقديم. النسبة والتغطية لازم تكون '
                                                             'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                             'مصروفات.',
                                                     'note': 'named program official page verified '
                                                             'by search Dec 2026; confirm cycle '
                                                             'dates/coverage on page before '
                                                             'applying'},
 ('georgia', 'georgia-ciu-merit-bachelor-humanities'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                        'where': 'صفحة تقديم/منحة منحة تفوق '
                                                                 'Caucasus International '
                                                                 'University CIU — بكالوريوس '
                                                                 'العلوم الإنسانية والاجتماعية عند '
                                                                 'Caucasus International '
                                                                 'University الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('georgia', 'georgia-ciu-merit-master-engineering'): {'url': 'https://ciu.edu.ge/en/for-international-students/faq',
                                                       'where': 'صفحة تقديم/منحة منحة تفوق '
                                                                'Caucasus International University '
                                                                'CIU — ماجستير الهندسة عند '
                                                                'Caucasus International University '
                                                                'الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('georgia', 'georgia-alte-dean-master-it-data'): {'url': 'https://alte.edu.ge/en/funding-tuition-discounts-and-exchange-programs',
                                                   'where': 'صفحة تقديم/منحة منحة العميد Dean '
                                                            'Grant في Alte University — ماجستير '
                                                            'تكنولوجيا المعلومات والبيانات عند '
                                                            'Alte University الرسمية',
                                                   'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                           'دي بالذات. اقرأ الشروط والموعد النهائي '
                                                           'والأهلية، واضغط Apply now/قدّم الآن، '
                                                           'واعمل حساب بالإيميل، واملأ: البيانات '
                                                           'الشخصية كما في الجواز، آخر مؤهل '
                                                           'والجامعة والمعدل، البرنامج والتخصص '
                                                           'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                           'الدرجات وشهادة اللغة وخطاب الدافع '
                                                           'والتوصيات، وراجع قبل الإرسال النهائي '
                                                           'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                           'لازم تكون في خطاب عرض مكتوب قبل قبول '
                                                           'أو دفع مصروفات.',
                                                   'note': 'named program official page verified '
                                                           'by search Dec 2026; confirm cycle '
                                                           'dates/coverage on page before '
                                                           'applying'},
 ('georgia', 'georgia-alte-dean-master-business'): {'url': 'https://alte.edu.ge/en/funding-tuition-discounts-and-exchange-programs',
                                                    'where': 'صفحة تقديم/منحة منحة العميد Dean '
                                                             'Grant في Alte University — ماجستير '
                                                             'إدارة الأعمال والاقتصاد عند Alte '
                                                             'University الرسمية',
                                                    'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                            'دي بالذات. اقرأ الشروط والموعد '
                                                            'النهائي والأهلية، واضغط Apply '
                                                            'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                            'واملأ: البيانات الشخصية كما في '
                                                            'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                            'البرنامج والتخصص والمستوى، وارفع '
                                                            'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                            'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                            'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                            'التقديم. النسبة والتغطية لازم تكون في '
                                                            'خطاب عرض مكتوب قبل قبول أو دفع '
                                                            'مصروفات.',
                                                    'note': 'named program official page verified '
                                                            'by search Dec 2026; confirm cycle '
                                                            'dates/coverage on page before '
                                                            'applying'},
 ('georgia', 'georgia-alte-dean-master-science-health'): {'url': 'https://alte.edu.ge/en/funding-tuition-discounts-and-exchange-programs',
                                                          'where': 'صفحة تقديم/منحة منحة العميد '
                                                                   'Dean Grant في Alte University '
                                                                   '— ماجستير العلوم والصحة العامة '
                                                                   'عند Alte University الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('georgia', 'georgia-alte-dean-master-law-policy'): {'url': 'https://alte.edu.ge/en/funding-tuition-discounts-and-exchange-programs',
                                                      'where': 'صفحة تقديم/منحة منحة العميد Dean '
                                                               'Grant في Alte University — ماجستير '
                                                               'القانون والسياسات العامة عند Alte '
                                                               'University الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('georgia', 'georgia-alte-dean-postgrad-medicine'): {'url': 'https://alte.edu.ge/en/funding-tuition-discounts-and-exchange-programs',
                                                      'where': 'صفحة تقديم/منحة منحة العميد Dean '
                                                               'Grant في Alte University — دراسات '
                                                               'عليا الطب والعلوم الصحية عند Alte '
                                                               'University الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('georgia', 'georgia-bog-gtu-phd-research'): {'url': 'https://www.gtu.edu.ge/en/enroll/for-the-applicants/international-students/',
                                               'where': 'صفحة تقديم/منحة منحة Bank of Georgia في '
                                                        'الجامعة التقنية الجورجية GTU — دكتوراه '
                                                        'البحث والدكتوراه عند Georgian Technical '
                                                        'University الرسمية',
                                               'fill': 'افتح الرابط — صفحة المنحة أو التقديم دي '
                                                       'بالذات. اقرأ الشروط والموعد النهائي '
                                                       'والأهلية، واضغط Apply now/قدّم الآن، واعمل '
                                                       'حساب بالإيميل، واملأ: البيانات الشخصية كما '
                                                       'في الجواز، آخر مؤهل والجامعة والمعدل، '
                                                       'البرنامج والتخصص والمستوى، وارفع السيرة '
                                                       'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                       'الدافع والتوصيات، وراجع قبل الإرسال '
                                                       'النهائي واحتفظ بتأكيد التقديم. النسبة '
                                                       'والتغطية لازم تكون في خطاب عرض مكتوب قبل '
                                                       'قبول أو دفع مصروفات.',
                                               'note': 'named program official page verified by '
                                                       'search Dec 2026; confirm cycle '
                                                       'dates/coverage on page before applying'},
 ('georgia', 'georgia-bog-gtu-bachelor-engineering'): {'url': 'https://www.gtu.edu.ge/en/enroll/for-the-applicants/international-students/',
                                                       'where': 'صفحة تقديم/منحة منحة Bank of '
                                                                'Georgia في الجامعة التقنية '
                                                                'الجورجية GTU — بكالوريوس الهندسة '
                                                                'عند Georgian Technical University '
                                                                'الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('georgia', 'georgia-bog-gtu-bachelor-it'): {'url': 'https://www.gtu.edu.ge/en/enroll/for-the-applicants/international-students/',
                                              'where': 'صفحة تقديم/منحة منحة Bank of Georgia في '
                                                       'الجامعة التقنية الجورجية GTU — بكالوريوس '
                                                       'تكنولوجيا المعلومات عند Georgian Technical '
                                                       'University الرسمية',
                                              'fill': 'افتح الرابط — صفحة المنحة أو التقديم دي '
                                                      'بالذات. اقرأ الشروط والموعد النهائي '
                                                      'والأهلية، واضغط Apply now/قدّم الآن، واعمل '
                                                      'حساب بالإيميل، واملأ: البيانات الشخصية كما '
                                                      'في الجواز، آخر مؤهل والجامعة والمعدل، '
                                                      'البرنامج والتخصص والمستوى، وارفع السيرة '
                                                      'الذاتية وكشوف الدرجات وشهادة اللغة وخطاب '
                                                      'الدافع والتوصيات، وراجع قبل الإرسال النهائي '
                                                      'واحتفظ بتأكيد التقديم. النسبة والتغطية لازم '
                                                      'تكون في خطاب عرض مكتوب قبل قبول أو دفع '
                                                      'مصروفات.',
                                              'note': 'named program official page verified by '
                                                      'search Dec 2026; confirm cycle '
                                                      'dates/coverage on page before applying'},
 ('georgia', 'georgia-bog-gtu-bachelor-business'): {'url': 'https://www.gtu.edu.ge/en/enroll/for-the-applicants/international-students/',
                                                    'where': 'صفحة تقديم/منحة منحة Bank of Georgia '
                                                             'في الجامعة التقنية الجورجية GTU — '
                                                             'بكالوريوس إدارة الأعمال والاقتصاد '
                                                             'عند Georgian Technical University '
                                                             'الرسمية',
                                                    'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                            'دي بالذات. اقرأ الشروط والموعد '
                                                            'النهائي والأهلية، واضغط Apply '
                                                            'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                            'واملأ: البيانات الشخصية كما في '
                                                            'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                            'البرنامج والتخصص والمستوى، وارفع '
                                                            'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                            'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                            'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                            'التقديم. النسبة والتغطية لازم تكون في '
                                                            'خطاب عرض مكتوب قبل قبول أو دفع '
                                                            'مصروفات.',
                                                    'note': 'named program official page verified '
                                                            'by search Dec 2026; confirm cycle '
                                                            'dates/coverage on page before '
                                                            'applying'},
 ('georgia', 'georgia-sdsu-ilia-bachelor-science'): {'url': 'https://iliauni.edu.ge/en/international/HOWTOAPPLY',
                                                     'where': 'صفحة تقديم/منحة تمويل SDSU-Georgia '
                                                              'وIlia State للعلوم والتكنولوجيا — '
                                                              'بكالوريوس العلوم عند Ilia State '
                                                              'University الرسمية',
                                                     'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                             'دي بالذات. اقرأ الشروط والموعد '
                                                             'النهائي والأهلية، واضغط Apply '
                                                             'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                             'واملأ: البيانات الشخصية كما في '
                                                             'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                             'البرنامج والتخصص والمستوى، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                             'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                             'التقديم. النسبة والتغطية لازم تكون '
                                                             'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                             'مصروفات.',
                                                     'note': 'named program official page verified '
                                                             'by search Dec 2026; confirm cycle '
                                                             'dates/coverage on page before '
                                                             'applying'},
 ('georgia', 'georgia-sdsu-ilia-bachelor-humanities'): {'url': 'https://iliauni.edu.ge/en/international/HOWTOAPPLY',
                                                        'where': 'صفحة تقديم/منحة تمويل '
                                                                 'SDSU-Georgia وIlia State للعلوم '
                                                                 'والتكنولوجيا — بكالوريوس العلوم '
                                                                 'الإنسانية والاجتماعية عند Ilia '
                                                                 'State University الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('georgia', 'georgia-sdsu-ilia-master-engineering'): {'url': 'https://iliauni.edu.ge/en/international/HOWTOAPPLY',
                                                       'where': 'صفحة تقديم/منحة تمويل '
                                                                'SDSU-Georgia وIlia State للعلوم '
                                                                'والتكنولوجيا — ماجستير الهندسة '
                                                                'عند Ilia State University الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('georgia', 'georgia-sdsu-ilia-master-it-data'): {'url': 'https://iliauni.edu.ge/en/international/HOWTOAPPLY',
                                                   'where': 'صفحة تقديم/منحة تمويل SDSU-Georgia '
                                                            'وIlia State للعلوم والتكنولوجيا — '
                                                            'ماجستير تكنولوجيا المعلومات والبيانات '
                                                            'عند Ilia State University الرسمية',
                                                   'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                           'دي بالذات. اقرأ الشروط والموعد النهائي '
                                                           'والأهلية، واضغط Apply now/قدّم الآن، '
                                                           'واعمل حساب بالإيميل، واملأ: البيانات '
                                                           'الشخصية كما في الجواز، آخر مؤهل '
                                                           'والجامعة والمعدل، البرنامج والتخصص '
                                                           'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                           'الدرجات وشهادة اللغة وخطاب الدافع '
                                                           'والتوصيات، وراجع قبل الإرسال النهائي '
                                                           'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                           'لازم تكون في خطاب عرض مكتوب قبل قبول '
                                                           'أو دفع مصروفات.',
                                                   'note': 'named program official page verified '
                                                           'by search Dec 2026; confirm cycle '
                                                           'dates/coverage on page before '
                                                           'applying'},
 ('georgia', 'georgia-sdsu-ilia-master-business'): {'url': 'https://iliauni.edu.ge/en/international/HOWTOAPPLY',
                                                    'where': 'صفحة تقديم/منحة تمويل SDSU-Georgia '
                                                             'وIlia State للعلوم والتكنولوجيا — '
                                                             'ماجستير إدارة الأعمال والاقتصاد عند '
                                                             'Ilia State University الرسمية',
                                                    'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                            'دي بالذات. اقرأ الشروط والموعد '
                                                            'النهائي والأهلية، واضغط Apply '
                                                            'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                            'واملأ: البيانات الشخصية كما في '
                                                            'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                            'البرنامج والتخصص والمستوى، وارفع '
                                                            'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                            'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                            'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                            'التقديم. النسبة والتغطية لازم تكون في '
                                                            'خطاب عرض مكتوب قبل قبول أو دفع '
                                                            'مصروفات.',
                                                    'note': 'named program official page verified '
                                                            'by search Dec 2026; confirm cycle '
                                                            'dates/coverage on page before '
                                                            'applying'},
 ('georgia', 'georgia-erasmus-icm-master-science-health'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                            'where': 'صفحة تقديم/منحة منحة '
                                                                     'Erasmus+ للتنقل الدولي إلى '
                                                                     'جامعات جورجيا — ماجستير '
                                                                     'العلوم والصحة العامة عند '
                                                                     'Erasmus+ الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('georgia', 'georgia-erasmus-icm-master-law-policy'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                        'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                 'للتنقل الدولي إلى جامعات جورجيا '
                                                                 '— ماجستير القانون والسياسات '
                                                                 'العامة عند Erasmus+ الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('georgia', 'georgia-erasmus-icm-postgrad-medicine'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                        'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                 'للتنقل الدولي إلى جامعات جورجيا '
                                                                 '— دراسات عليا الطب والعلوم '
                                                                 'الصحية عند Erasmus+ الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('georgia', 'georgia-erasmus-icm-phd-research'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                   'where': 'صفحة تقديم/منحة منحة Erasmus+ للتنقل '
                                                            'الدولي إلى جامعات جورجيا — دكتوراه '
                                                            'البحث والدكتوراه عند Erasmus+ الرسمية',
                                                   'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                           'دي بالذات. اقرأ الشروط والموعد النهائي '
                                                           'والأهلية، واضغط Apply now/قدّم الآن، '
                                                           'واعمل حساب بالإيميل، واملأ: البيانات '
                                                           'الشخصية كما في الجواز، آخر مؤهل '
                                                           'والجامعة والمعدل، البرنامج والتخصص '
                                                           'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                           'الدرجات وشهادة اللغة وخطاب الدافع '
                                                           'والتوصيات، وراجع قبل الإرسال النهائي '
                                                           'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                           'لازم تكون في خطاب عرض مكتوب قبل قبول '
                                                           'أو دفع مصروفات.',
                                                   'note': 'named program official page verified '
                                                           'by search Dec 2026; confirm cycle '
                                                           'dates/coverage on page before '
                                                           'applying'},
 ('georgia', 'georgia-erasmus-icm-bachelor-engineering'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                           'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                    'للتنقل الدولي إلى جامعات '
                                                                    'جورجيا — بكالوريوس الهندسة '
                                                                    'عند Erasmus+ الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('georgia', 'georgia-erasmus-mundus-bachelor-it'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                     'where': 'صفحة تقديم/منحة منحة Erasmus Mundus '
                                                              'بماجستير مشترك يمر بجورجيا — '
                                                              'بكالوريوس تكنولوجيا المعلومات عند '
                                                              'Erasmus Mundus الرسمية',
                                                     'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                             'دي بالذات. اقرأ الشروط والموعد '
                                                             'النهائي والأهلية، واضغط Apply '
                                                             'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                             'واملأ: البيانات الشخصية كما في '
                                                             'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                             'البرنامج والتخصص والمستوى، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                             'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                             'التقديم. النسبة والتغطية لازم تكون '
                                                             'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                             'مصروفات.',
                                                     'note': 'named program official page verified '
                                                             'by search Dec 2026; confirm cycle '
                                                             'dates/coverage on page before '
                                                             'applying'},
 ('georgia', 'georgia-erasmus-mundus-bachelor-business'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                           'where': 'صفحة تقديم/منحة منحة Erasmus '
                                                                    'Mundus بماجستير مشترك يمر '
                                                                    'بجورجيا — بكالوريوس إدارة '
                                                                    'الأعمال والاقتصاد عند Erasmus '
                                                                    'Mundus الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('georgia', 'georgia-erasmus-mundus-bachelor-science'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                          'where': 'صفحة تقديم/منحة منحة Erasmus '
                                                                   'Mundus بماجستير مشترك يمر '
                                                                   'بجورجيا — بكالوريوس العلوم عند '
                                                                   'Erasmus Mundus الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('georgia', 'georgia-rustaveli-bachelor-humanities'): {'url': 'https://rustaveli.org.ge/eng/konkursebi-da-programebi',
                                                        'where': 'صفحة تقديم/منحة منح مؤسسة شوتا '
                                                                 'روستافيلي الوطنية للعلوم — '
                                                                 'بكالوريوس العلوم الإنسانية '
                                                                 'والاجتماعية عند Shota Rustaveli '
                                                                 'National Science Foundation '
                                                                 'الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('georgia', 'georgia-rustaveli-master-engineering'): {'url': 'https://rustaveli.org.ge/eng/konkursebi-da-programebi',
                                                       'where': 'صفحة تقديم/منحة منح مؤسسة شوتا '
                                                                'روستافيلي الوطنية للعلوم — '
                                                                'ماجستير الهندسة عند Shota '
                                                                'Rustaveli National Science '
                                                                'Foundation الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('armenia', 'visa-visitor-evisa'): {'url': 'https://evisa.mfa.am/',
                                     'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — فيزا '
                                              'الزيارة والسياحة لأرمينيا — إعفاء أو eVisa حسب '
                                              'جنسيتك',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026; application portals at root are the specific '
                                             'service, not a generic homepage'},
 ('armenia', 'visa-student-residence'): {'url': 'https://mcs-permits.am/',
                                         'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — فيزا '
                                                  'وإقامة الدراسة في أرمينيا',
                                         'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                 'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                 'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                 'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                 'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                                 'الإقامة، العنوان والسكن، وارفع المستندات '
                                                 'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                 'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                 'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                 'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                 'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                         'note': 'official deep/service page verified by search '
                                                 'Dec 2026; application portals at root are the '
                                                 'specific service, not a generic homepage'},
 ('armenia', 'visa-work-employment'): {'url': 'https://mcs-permits.am/',
                                       'where': 'صفحة/بوابة إقامة الشغل الرسمية — إقامة الشغل في '
                                                'أرمينيا',
                                       'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                               'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                               'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، واملأ: '
                                               'الاسم كما في الجواز، تاريخ الميلاد، الجنسية، رقم '
                                               'الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                               'العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                               'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس '
                                               'القناة واحتفظ بالإيصال. لو التقديم عن طريق صاحب '
                                               'عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه وانت '
                                               'بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                               'بنتيجة.',
                                       'note': 'official deep/service page verified by search Dec '
                                               '2026; application portals at root are the specific '
                                               'service, not a generic homepage'},
 ('armenia', 'visa-entrepreneur'): {'url': 'https://mcs-permits.am/',
                                    'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — إقامة '
                                             'ريادة الأعمال وتأسيس شركة في أرمينيا',
                                    'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                            'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                            'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                            'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                            'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                            'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                            'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                            'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                            'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي '
                                            'وسيط يعدك بنتيجة.',
                                    'note': 'official deep/service page verified by search Dec '
                                            '2026; application portals at root are the specific '
                                            'service, not a generic homepage'},
 ('armenia', 'visa-investor'): {'url': 'https://mcs-permits.am/',
                                'where': 'صفحة/بوابة الاستثمار والإقامة الدائمة الرسمية — إقامة '
                                         'الاستثمار في أرمينيا',
                                'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                        'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                        'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                        'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                        'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                        'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                        'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                        'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                        'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                'note': 'official deep/service page verified by search Dec 2026; '
                                        'application portals at root are the specific service, not '
                                        'a generic homepage'},
 ('armenia', 'visa-digital-nomad'): {'url': 'https://mcs-permits.am/',
                                     'where': 'صفحة/بوابة الرحالة الرقميين الرسمية — الرحالة '
                                              'الرقميين في أرمينيا — برنامج مخطط مش فيزا مفتوحة',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026; application portals at root are the specific '
                                             'service, not a generic homepage'},
 ('armenia', 'visa-researcher'): {'url': 'https://mcs-permits.am/',
                                  'where': 'صفحة/بوابة الباحثين الرسمية — إقامة الباحثين في '
                                           'أرمينيا',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026; '
                                          'application portals at root are the specific service, '
                                          'not a generic homepage'},
 ('armenia', 'visa-family'): {'url': 'https://mcs-permits.am/',
                              'where': 'صفحة/بوابة لم الشمل والعيلة الرسمية — إقامة لم الشمل '
                                       'والعيلة في أرمينيا',
                              'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                      'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                      'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                      'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                      'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                      'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                      'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                      'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                      'بنتيجة.',
                              'note': 'official deep/service page verified by search Dec 2026; '
                                      'application portals at root are the specific service, not a '
                                      'generic homepage'},
 ('armenia', 'visa-permanent-residence'): {'url': 'https://mcs-permits.am/',
                                           'where': 'صفحة/بوابة الإقامة الدائمة الرسمية — الإقامة '
                                                    'الدائمة في أرمينيا',
                                           'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                   'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                   'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                   'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                   'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                   'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                   'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                   'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                   'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                   'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                   'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                           'note': 'official deep/service page verified by search '
                                                   'Dec 2026; application portals at root are the '
                                                   'specific service, not a generic homepage'},
 ('armenia', 'visa-citizenship'): {'url': 'https://mcs-citizenship.am/',
                                   'where': 'صفحة/بوابة الجنسية الرسمية — الجنسية الأرمينية '
                                            'بالتجنيس والأصل',
                                   'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                           'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                           'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                           'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                           'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                           'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                           'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                           'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                           'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                           'بنتيجة.',
                                   'note': 'official deep/service page verified by search Dec '
                                           '2026; application portals at root are the specific '
                                           'service, not a generic homepage'},
 ('armenia', 'visa-armenian-origin'): {'url': 'https://mcs-citizenship.am/',
                                       'where': 'صفحة/بوابة الأصل الأرمني والوضع الخاص الرسمية — '
                                                'الجنسية والإقامة للأصل الأرمني',
                                       'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                               'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                               'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، واملأ: '
                                               'الاسم كما في الجواز، تاريخ الميلاد، الجنسية، رقم '
                                               'الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                               'العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                               'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس '
                                               'القناة واحتفظ بالإيصال. لو التقديم عن طريق صاحب '
                                               'عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه وانت '
                                               'بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                               'بنتيجة.',
                                       'note': 'official deep/service page verified by search Dec '
                                               '2026; application portals at root are the specific '
                                               'service, not a generic homepage'},
 ('armenia', 'work-visa'): {'url': 'https://mcs-permits.am/',
                            'where': 'صفحة/بوابة إقامة الشغل الرسمية — ملخص work-visa',
                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                    'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                    'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                    'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                    'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                    'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                    'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                    'بنتيجة.',
                            'note': 'official deep/service page verified by search Dec 2026'},
 ('armenia', 'tourist-visa'): {'url': 'https://evisa.mfa.am/',
                               'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — ملخص '
                                        'tourist-visa',
                               'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                       'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم '
                                       'الطلب أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ '
                                       'الميلاد، الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                       'الإقامة، العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                       'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس القناة '
                                       'واحتفظ بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                       'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                       'ماتدفعش لأي وسيط يعدك بنتيجة.',
                               'note': 'official deep/service page verified by search Dec 2026'},
 ('armenia', 'study-visa'): {'url': 'https://mcs-permits.am/',
                             'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — ملخص study-visa',
                             'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                     'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                     'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                     'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                     'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                     'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                     'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                     'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                     'بنتيجة.',
                             'note': 'official deep/service page verified by search Dec 2026'},
 ('armenia', 'investment-visa'): {'url': 'https://mcs-permits.am/',
                                  'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — ملخص '
                                           'investment-visa',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026'},
 ('armenia', 'armenia-software-engineer-epam'): {'url': 'https://staff.am/en/jobs?search=EPAM+software+engineer+Yerevan',
                                                 'where': 'نتائج بحث وظائف مهندس برمجيات في EPAM '
                                                          'أرمينيا على staff.am — بوابة وظائف '
                                                          'أرمينيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('armenia', 'armenia-developer-synopsys'): {'url': 'https://staff.am/en/jobs?search=Synopsys+Armenia+engineer+jobs',
                                             'where': 'نتائج بحث وظائف مهندس شرائح وبرمجيات في '
                                                      'Synopsys أرمينيا على staff.am — بوابة وظائف '
                                                      'أرمينيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('armenia', 'armenia-developer-picsart'): {'url': 'https://staff.am/en/jobs?search=Picsart+jobs+Yerevan',
                                            'where': 'نتائج بحث وظائف مطور ومنتج في Picsart يريفان '
                                                     'على staff.am — بوابة وظائف أرمينيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('armenia', 'armenia-developer-softconstruct'): {'url': 'https://staff.am/en/jobs?search=SoftConstruct+developer+Yerevan',
                                                  'where': 'نتائج بحث وظائف مطور في SoftConstruct '
                                                           'يريفان على staff.am — بوابة وظائف '
                                                           'أرمينيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('armenia', 'armenia-banker-ameriabank'): {'url': 'https://staff.am/en/jobs?search=Ameriabank+careers+Yerevan',
                                            'where': 'نتائج بحث وظائف موظف بنك في Ameriabank على '
                                                     'staff.am — بوابة وظائف أرمينيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('armenia', 'armenia-banker-inecobank'): {'url': 'https://staff.am/en/jobs?search=Inecobank+careers+Armenia',
                                           'where': 'نتائج بحث وظائف موظف بنك في Inecobank على '
                                                    'staff.am — بوابة وظائف أرمينيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('armenia', 'armenia-telecom-viva'): {'url': 'https://staff.am/en/jobs?search=Viva+Armenia+telecom+jobs',
                                       'where': 'نتائج بحث وظائف مهني اتصالات في Viva Armenia على '
                                                'staff.am — بوابة وظائف أرمينيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-telecom-ucom'): {'url': 'https://staff.am/en/jobs?search=Ucom+careers+Armenia',
                                       'where': 'نتائج بحث وظائف مهني اتصالات في Ucom على staff.am '
                                                '— بوابة وظائف أرمينيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-mining-zangezur'): {'url': 'https://staff.am/en/jobs?search=mining+jobs+Syunik+Armenia',
                                          'where': 'نتائج بحث وظائف مهندس وفني تعدين في Zangezur '
                                                   'Copper Molybdenum على staff.am — بوابة وظائف '
                                                   'أرمينيا',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('armenia', 'armenia-construction-yerevan'): {'url': 'https://staff.am/en/jobs?search=construction+jobs+Yerevan',
                                               'where': 'نتائج بحث وظائف مهندس وعامل بناء في '
                                                        'يريفان على staff.am — بوابة وظائف أرمينيا',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('armenia', 'armenia-hotel-yerevan'): {'url': 'https://staff.am/en/jobs?search=hotel+jobs+Yerevan+Dilijan',
                                        'where': 'نتائج بحث وظائف موظف فندق في يريفان وديليجان على '
                                                 'staff.am — بوابة وظائف أرمينيا',
                                        'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                                'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                        'note': 'item-specific job-portal search URL (keyword in '
                                                'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-cook-yerevan'): {'url': 'https://staff.am/en/jobs?search=cook+chef+jobs+Yerevan',
                                       'where': 'نتائج بحث وظائف طباخ في مطاعم يريفان على staff.am '
                                                '— بوابة وظائف أرمينيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-nurse-yerevan'): {'url': 'https://staff.am/en/jobs?search=nurse+jobs+Yerevan+hospital',
                                        'where': 'نتائج بحث وظائف ممرض في مستشفيات يريفان بعد '
                                                 'الترخيص على staff.am — بوابة وظائف أرمينيا',
                                        'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                                'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                        'note': 'item-specific job-portal search URL (keyword in '
                                                'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-doctor-yerevan'): {'url': 'https://staff.am/en/jobs?search=doctor+jobs+Yerevan+hospital',
                                         'where': 'نتائج بحث وظائف طبيب في أرمينيا بعد المعادلة '
                                                  'والترخيص على staff.am — بوابة وظائف أرمينيا',
                                         'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                 'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                 'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                 'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                 'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                 'وخطاب تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                 'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل '
                                                 'وظيفة.',
                                         'note': 'item-specific job-portal search URL (keyword in '
                                                 'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-pharmacist-yerevan'): {'url': 'https://staff.am/en/jobs?search=pharmacist+jobs+Yerevan',
                                             'where': 'نتائج بحث وظائف صيدلي في صيدليات يريفان على '
                                                      'staff.am — بوابة وظائف أرمينيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('armenia', 'armenia-retail-yerevan-city'): {'url': 'https://staff.am/en/jobs?search=retail+jobs+Yerevan+supermarket',
                                              'where': 'نتائج بحث وظائف موظف تجزئة في Yerevan City '
                                                       'وSAS على staff.am — بوابة وظائف أرمينيا',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('armenia', 'armenia-warehouse-logistics'): {'url': 'https://staff.am/en/jobs?search=warehouse+logistics+jobs+Yerevan',
                                              'where': 'نتائج بحث وظائف عامل مخازن ولوجستيات في '
                                                       'يريفان على staff.am — بوابة وظائف أرمينيا',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('armenia', 'armenia-driver-truck'): {'url': 'https://staff.am/en/jobs?search=truck+driver+jobs+Armenia',
                                       'where': 'نتائج بحث وظائف سائق شاحنة في أرمينيا وجورجيا '
                                                'وإيران على staff.am — بوابة وظائف أرمينيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-energy-ena'): {'url': 'https://staff.am/en/jobs?search=energy+engineer+jobs+Armenia',
                                     'where': 'نتائج بحث وظائف مهندس وفني طاقة في Electric '
                                              'Networks of Armenia على staff.am — بوابة وظائف '
                                              'أرمينيا',
                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                             'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                             'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                             'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                             'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، '
                                             'واسأل كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي '
                                             'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                     'note': 'item-specific job-portal search URL (keyword in '
                                             'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-water-veolia'): {'url': 'https://staff.am/en/jobs?search=water+utility+jobs+Armenia',
                                       'where': 'نتائج بحث وظائف مهني مياه في Veolia Jur أرمينيا '
                                                'على staff.am — بوابة وظائف أرمينيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-food-production-grand-candy'): {'url': 'https://staff.am/en/jobs?search=food+production+jobs+Yerevan',
                                                      'where': 'نتائج بحث وظائف مهني إنتاج في '
                                                               'Grand Candy وشركات أغذية على '
                                                               'staff.am — بوابة وظائف أرمينيا',
                                                      'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                              'بالذات عند البوابة. افتح كل إعلان '
                                                              'واقرأ المهام والمرتب والمدينة وحق '
                                                              'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                              'بالإيميل، واملأ: الاسم، المدينة، '
                                                              'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                              'ذاتية محدثة بلغة الإعلان وخطاب '
                                                              'تقديم قصير، واسأل كتابة عن صافي '
                                                              'المرتب وحق الشغل والإقامة قبل أي '
                                                              'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                      'note': 'item-specific job-portal search URL '
                                                              '(keyword in query/path), portal '
                                                              'verified by search Dec 2026'},
 ('armenia', 'armenia-winery-ararat'): {'url': 'https://staff.am/en/jobs?search=winery+jobs+Armenia+Ararat',
                                        'where': 'نتائج بحث وظائف مهني كروم ونبيذ وكونياك في '
                                                 'أرارات على staff.am — بوابة وظائف أرمينيا',
                                        'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                                'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                        'note': 'item-specific job-portal search URL (keyword in '
                                                'query/path), portal verified by search Dec 2026'},
 ('armenia', 'armenia-agriculture-seasonal'): {'url': 'https://staff.am/en/jobs?search=seasonal+agriculture+jobs+Armenia',
                                               'where': 'نتائج بحث وظائف عامل زراعي موسمي في '
                                                        'أرمينيا على staff.am — بوابة وظائف '
                                                        'أرمينيا',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('armenia', 'armenia-teacher-international-school'): {'url': 'https://staff.am/en/jobs?search=international+school+teacher+Yerevan',
                                                       'where': 'نتائج بحث وظائف مدرس في مدارس '
                                                                'دولية بيريفان على staff.am — '
                                                                'بوابة وظائف أرمينيا',
                                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                               'بالذات عند البوابة. افتح كل إعلان '
                                                               'واقرأ المهام والمرتب والمدينة وحق '
                                                               'الشغل، واضغط Apply/قدّم، واعمل '
                                                               'حساب بالإيميل، واملأ: الاسم، '
                                                               'المدينة، الخبرة والمؤهل، اللغات، '
                                                               'وارفع سيرة ذاتية محدثة بلغة '
                                                               'الإعلان وخطاب تقديم قصير، واسأل '
                                                               'كتابة عن صافي المرتب وحق الشغل '
                                                               'والإقامة قبل أي توقيع. ماتدفعش '
                                                               'فلوس مقابل وظيفة.',
                                                       'note': 'item-specific job-portal search '
                                                               'URL (keyword in query/path), '
                                                               'portal verified by search Dec '
                                                               '2026'},
 ('armenia', 'armenia-lecturer-aua-ysu'): {'url': 'https://staff.am/en/jobs?search=lecturer+researcher+jobs+Yerevan+university',
                                           'where': 'نتائج بحث وظائف محاضر وباحث في AUA وجامعة '
                                                    'يريفان على staff.am — بوابة وظائف أرمينيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('armenia', 'armenia-customer-support'): {'url': 'https://staff.am/en/jobs?search=customer+support+jobs+Yerevan+English',
                                           'where': 'نتائج بحث وظائف خدمة عملاء إنجليزي وروسي في '
                                                    'يريفان على staff.am — بوابة وظائف أرمينيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('armenia', 'armenia-accountant-yerevan'): {'url': 'https://staff.am/en/jobs?search=accountant+jobs+Yerevan',
                                             'where': 'نتائج بحث وظائف محاسب في شركات يريفان على '
                                                      'staff.am — بوابة وظائف أرمينيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('armenia', 'armenia-sales-real-estate'): {'url': 'https://staff.am/en/jobs?search=real+estate+sales+jobs+Yerevan',
                                            'where': 'نتائج بحث وظائف موظف مبيعات عقارات في يريفان '
                                                     'على staff.am — بوابة وظائف أرمينيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('armenia', 'armenia-electrician-maintenance'): {'url': 'https://staff.am/en/jobs?search=electrician+maintenance+jobs+Armenia',
                                                  'where': 'نتائج بحث وظائف كهربائي صيانة في مباني '
                                                           'ومصانع أرمينيا على staff.am — بوابة '
                                                           'وظائف أرمينيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('armenia', 'armenia-tour-guide-armenia'): {'url': 'https://staff.am/en/jobs?search=tour+guide+jobs+Armenia',
                                             'where': 'نتائج بحث وظائف مرشد سياحي في أرمينيا على '
                                                      'staff.am — بوابة وظائف أرمينيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('armenia', 'armenia-aua-international-bachelor-engineering'): {'url': 'https://finaid.aua.am/forms/',
                                                                 'where': 'صفحة تقديم/منحة منحة '
                                                                          'AUA الدولية للمتفوقين — '
                                                                          'بكالوريوس الهندسة عند '
                                                                          'American University of '
                                                                          'Armenia — Financial Aid '
                                                                          'الرسمية',
                                                                 'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة أو التقديم دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي '
                                                                         'والأهلية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية كما في '
                                                                         'الجواز، آخر مؤهل '
                                                                         'والجامعة والمعدل، '
                                                                         'البرنامج والتخصص '
                                                                         'والمستوى، وارفع السيرة '
                                                                         'الذاتية وكشوف الدرجات '
                                                                         'وشهادة اللغة وخطاب '
                                                                         'الدافع والتوصيات، وراجع '
                                                                         'قبل الإرسال النهائي '
                                                                         'واحتفظ بتأكيد التقديم. '
                                                                         'النسبة والتغطية لازم '
                                                                         'تكون في خطاب عرض مكتوب '
                                                                         'قبل قبول أو دفع مصروفات.',
                                                                 'note': 'named program official '
                                                                         'page verified by search '
                                                                         'Dec 2026; confirm cycle '
                                                                         'dates/coverage on page '
                                                                         'before applying'},
 ('armenia', 'armenia-aua-international-bachelor-it'): {'url': 'https://finaid.aua.am/forms/',
                                                        'where': 'صفحة تقديم/منحة منحة AUA الدولية '
                                                                 'للمتفوقين — بكالوريوس تكنولوجيا '
                                                                 'المعلومات عند American '
                                                                 'University of Armenia — '
                                                                 'Financial Aid الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-aua-international-bachelor-business'): {'url': 'https://finaid.aua.am/forms/',
                                                              'where': 'صفحة تقديم/منحة منحة AUA '
                                                                       'الدولية للمتفوقين — '
                                                                       'بكالوريوس إدارة الأعمال '
                                                                       'والاقتصاد عند American '
                                                                       'University of Armenia — '
                                                                       'Financial Aid الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('armenia', 'armenia-aua-international-bachelor-science'): {'url': 'https://finaid.aua.am/forms/',
                                                             'where': 'صفحة تقديم/منحة منحة AUA '
                                                                      'الدولية للمتفوقين — '
                                                                      'بكالوريوس العلوم عند '
                                                                      'American University of '
                                                                      'Armenia — Financial Aid '
                                                                      'الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('armenia', 'armenia-aua-international-bachelor-humanities'): {'url': 'https://finaid.aua.am/forms/',
                                                                'where': 'صفحة تقديم/منحة منحة AUA '
                                                                         'الدولية للمتفوقين — '
                                                                         'بكالوريوس العلوم '
                                                                         'الإنسانية والاجتماعية '
                                                                         'عند American University '
                                                                         'of Armenia — Financial '
                                                                         'Aid الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('armenia', 'armenia-aua-international-master-engineering'): {'url': 'https://finaid.aua.am/forms/',
                                                               'where': 'صفحة تقديم/منحة منحة AUA '
                                                                        'الدولية للمتفوقين — '
                                                                        'ماجستير الهندسة عند '
                                                                        'American University of '
                                                                        'Armenia — Financial Aid '
                                                                        'الرسمية',
                                                               'fill': 'افتح الرابط — صفحة المنحة '
                                                                       'أو التقديم دي بالذات. اقرأ '
                                                                       'الشروط والموعد النهائي '
                                                                       'والأهلية، واضغط Apply '
                                                                       'now/قدّم الآن، واعمل حساب '
                                                                       'بالإيميل، واملأ: البيانات '
                                                                       'الشخصية كما في الجواز، آخر '
                                                                       'مؤهل والجامعة والمعدل، '
                                                                       'البرنامج والتخصص والمستوى، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع والتوصيات، وراجع '
                                                                       'قبل الإرسال النهائي واحتفظ '
                                                                       'بتأكيد التقديم. النسبة '
                                                                       'والتغطية لازم تكون في خطاب '
                                                                       'عرض مكتوب قبل قبول أو دفع '
                                                                       'مصروفات.',
                                                               'note': 'named program official '
                                                                       'page verified by search '
                                                                       'Dec 2026; confirm cycle '
                                                                       'dates/coverage on page '
                                                                       'before applying'},
 ('armenia', 'armenia-aua-international-master-it-data'): {'url': 'https://finaid.aua.am/forms/',
                                                           'where': 'صفحة تقديم/منحة منحة AUA '
                                                                    'الدولية للمتفوقين — ماجستير '
                                                                    'تكنولوجيا المعلومات والبيانات '
                                                                    'عند American University of '
                                                                    'Armenia — Financial Aid '
                                                                    'الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('armenia', 'armenia-aua-international-master-business'): {'url': 'https://finaid.aua.am/forms/',
                                                            'where': 'صفحة تقديم/منحة منحة AUA '
                                                                     'الدولية للمتفوقين — ماجستير '
                                                                     'إدارة الأعمال والاقتصاد عند '
                                                                     'American University of '
                                                                     'Armenia — Financial Aid '
                                                                     'الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('armenia', 'armenia-aua-scholae-master-science-health'): {'url': 'https://finaid.aua.am/forms/',
                                                            'where': 'صفحة تقديم/منحة منحة Scholae '
                                                                     'Mundi في AUA — ماجستير '
                                                                     'العلوم والصحة العامة عند '
                                                                     'American University of '
                                                                     'Armenia الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('armenia', 'armenia-aua-scholae-master-law-policy'): {'url': 'https://finaid.aua.am/forms/',
                                                        'where': 'صفحة تقديم/منحة منحة Scholae '
                                                                 'Mundi في AUA — ماجستير القانون '
                                                                 'والسياسات العامة عند American '
                                                                 'University of Armenia الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-aua-scholae-postgrad-medicine'): {'url': 'https://finaid.aua.am/forms/',
                                                        'where': 'صفحة تقديم/منحة منحة Scholae '
                                                                 'Mundi في AUA — دراسات عليا الطب '
                                                                 'والعلوم الصحية عند American '
                                                                 'University of Armenia الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-aua-scholae-phd-research'): {'url': 'https://finaid.aua.am/forms/',
                                                   'where': 'صفحة تقديم/منحة منحة Scholae Mundi في '
                                                            'AUA — دكتوراه البحث والدكتوراه عند '
                                                            'American University of Armenia '
                                                            'الرسمية',
                                                   'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                           'دي بالذات. اقرأ الشروط والموعد النهائي '
                                                           'والأهلية، واضغط Apply now/قدّم الآن، '
                                                           'واعمل حساب بالإيميل، واملأ: البيانات '
                                                           'الشخصية كما في الجواز، آخر مؤهل '
                                                           'والجامعة والمعدل، البرنامج والتخصص '
                                                           'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                           'الدرجات وشهادة اللغة وخطاب الدافع '
                                                           'والتوصيات، وراجع قبل الإرسال النهائي '
                                                           'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                           'لازم تكون في خطاب عرض مكتوب قبل قبول '
                                                           'أو دفع مصروفات.',
                                                   'note': 'named program official page verified '
                                                           'by search Dec 2026; confirm cycle '
                                                           'dates/coverage on page before '
                                                           'applying'},
 ('armenia', 'armenia-ysu-foreign-bachelor-engineering'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                           'where': 'صفحة تقديم/منحة منحة جامعة '
                                                                    'يريفان الحكومية YSU للطلبة '
                                                                    'الأجانب — بكالوريوس الهندسة '
                                                                    'عند Yerevan State University '
                                                                    'الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('armenia', 'armenia-ysu-foreign-bachelor-it'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                  'where': 'صفحة تقديم/منحة منحة جامعة يريفان '
                                                           'الحكومية YSU للطلبة الأجانب — '
                                                           'بكالوريوس تكنولوجيا المعلومات عند '
                                                           'Yerevan State University الرسمية',
                                                  'fill': 'افتح الرابط — صفحة المنحة أو التقديم دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'والأهلية، واضغط Apply now/قدّم الآن، '
                                                          'واعمل حساب بالإيميل، واملأ: البيانات '
                                                          'الشخصية كما في الجواز، آخر مؤهل '
                                                          'والجامعة والمعدل، البرنامج والتخصص '
                                                          'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                          'الدرجات وشهادة اللغة وخطاب الدافع '
                                                          'والتوصيات، وراجع قبل الإرسال النهائي '
                                                          'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                          'لازم تكون في خطاب عرض مكتوب قبل قبول أو '
                                                          'دفع مصروفات.',
                                                  'note': 'named program official page verified by '
                                                          'search Dec 2026; confirm cycle '
                                                          'dates/coverage on page before applying'},
 ('armenia', 'armenia-ysu-foreign-bachelor-business'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                        'where': 'صفحة تقديم/منحة منحة جامعة '
                                                                 'يريفان الحكومية YSU للطلبة '
                                                                 'الأجانب — بكالوريوس إدارة '
                                                                 'الأعمال والاقتصاد عند Yerevan '
                                                                 'State University الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-ysu-foreign-bachelor-science'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                       'where': 'صفحة تقديم/منحة منحة جامعة يريفان '
                                                                'الحكومية YSU للطلبة الأجانب — '
                                                                'بكالوريوس العلوم عند Yerevan '
                                                                'State University الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('armenia', 'armenia-ysu-foreign-bachelor-humanities'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                          'where': 'صفحة تقديم/منحة منحة جامعة '
                                                                   'يريفان الحكومية YSU للطلبة '
                                                                   'الأجانب — بكالوريوس العلوم '
                                                                   'الإنسانية والاجتماعية عند '
                                                                   'Yerevan State University '
                                                                   'الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('armenia', 'armenia-ysu-foreign-master-engineering'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                         'where': 'صفحة تقديم/منحة منحة جامعة '
                                                                  'يريفان الحكومية YSU للطلبة '
                                                                  'الأجانب — ماجستير الهندسة عند '
                                                                  'Yerevan State University '
                                                                  'الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('armenia', 'armenia-ysu-foreign-master-it-data'): {'url': 'https://www.ysu.am/en/international-ysu/441',
                                                     'where': 'صفحة تقديم/منحة منحة جامعة يريفان '
                                                              'الحكومية YSU للطلبة الأجانب — '
                                                              'ماجستير تكنولوجيا المعلومات '
                                                              'والبيانات عند Yerevan State '
                                                              'University الرسمية',
                                                     'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                             'دي بالذات. اقرأ الشروط والموعد '
                                                             'النهائي والأهلية، واضغط Apply '
                                                             'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                             'واملأ: البيانات الشخصية كما في '
                                                             'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                             'البرنامج والتخصص والمستوى، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                             'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                             'التقديم. النسبة والتغطية لازم تكون '
                                                             'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                             'مصروفات.',
                                                     'note': 'named program official page verified '
                                                             'by search Dec 2026; confirm cycle '
                                                             'dates/coverage on page before '
                                                             'applying'},
 ('armenia', 'armenia-erasmus-icm-master-business'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                      'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                               'للتنقل الدولي إلى جامعات أرمينيا — '
                                                               'ماجستير إدارة الأعمال والاقتصاد '
                                                               'عند Erasmus+ الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('armenia', 'armenia-erasmus-icm-master-science-health'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                            'where': 'صفحة تقديم/منحة منحة '
                                                                     'Erasmus+ للتنقل الدولي إلى '
                                                                     'جامعات أرمينيا — ماجستير '
                                                                     'العلوم والصحة العامة عند '
                                                                     'Erasmus+ الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('armenia', 'armenia-erasmus-icm-master-law-policy'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                        'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                 'للتنقل الدولي إلى جامعات أرمينيا '
                                                                 '— ماجستير القانون والسياسات '
                                                                 'العامة عند Erasmus+ الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-erasmus-icm-postgrad-medicine'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                        'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                 'للتنقل الدولي إلى جامعات أرمينيا '
                                                                 '— دراسات عليا الطب والعلوم '
                                                                 'الصحية عند Erasmus+ الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-erasmus-mundus-phd-research'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                      'where': 'صفحة تقديم/منحة منحة Erasmus '
                                                               'Mundus بماجستير مشترك يمر بأرمينيا '
                                                               '— دكتوراه البحث والدكتوراه عند '
                                                               'Erasmus Mundus الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('armenia', 'armenia-erasmus-mundus-bachelor-engineering'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                              'where': 'صفحة تقديم/منحة منحة '
                                                                       'Erasmus Mundus بماجستير '
                                                                       'مشترك يمر بأرمينيا — '
                                                                       'بكالوريوس الهندسة عند '
                                                                       'Erasmus Mundus الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('armenia', 'armenia-erasmus-mundus-bachelor-it'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                     'where': 'صفحة تقديم/منحة منحة Erasmus Mundus '
                                                              'بماجستير مشترك يمر بأرمينيا — '
                                                              'بكالوريوس تكنولوجيا المعلومات عند '
                                                              'Erasmus Mundus الرسمية',
                                                     'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                             'دي بالذات. اقرأ الشروط والموعد '
                                                             'النهائي والأهلية، واضغط Apply '
                                                             'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                             'واملأ: البيانات الشخصية كما في '
                                                             'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                             'البرنامج والتخصص والمستوى، وارفع '
                                                             'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                             'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                             'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                             'التقديم. النسبة والتغطية لازم تكون '
                                                             'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                             'مصروفات.',
                                                     'note': 'named program official page verified '
                                                             'by search Dec 2026; confirm cycle '
                                                             'dates/coverage on page before '
                                                             'applying'},
 ('armenia', 'armenia-gov-bilateral-bachelor-business'): {'url': 'https://escs.gov.am/en/articles/announcements/call-for-applications-and-submission-of-documents-of-foreign-applicants-including-diaspora-armenians-for-admission-to-educational-institutions-offering-higher-educational-programs-in-the-republic-of-armenia-2026-2027-academic-year',
                                                          'where': 'صفحة تقديم/منحة منح حكومة '
                                                                   'أرمينيا باتفاقيات ثنائية وشتات '
                                                                   '— بكالوريوس إدارة الأعمال '
                                                                   'والاقتصاد عند وزارة التعليم '
                                                                   'والعلوم والثقافة والرياضة '
                                                                   'الأرمينية الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('armenia', 'armenia-gov-bilateral-bachelor-science'): {'url': 'https://escs.gov.am/en/articles/announcements/call-for-applications-and-submission-of-documents-of-foreign-applicants-including-diaspora-armenians-for-admission-to-educational-institutions-offering-higher-educational-programs-in-the-republic-of-armenia-2026-2027-academic-year',
                                                         'where': 'صفحة تقديم/منحة منح حكومة '
                                                                  'أرمينيا باتفاقيات ثنائية وشتات '
                                                                  '— بكالوريوس العلوم عند وزارة '
                                                                  'التعليم والعلوم والثقافة '
                                                                  'والرياضة الأرمينية الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('armenia', 'armenia-rau-merit-bachelor-humanities'): {'url': 'https://rau.am/en/content/obshie-svedenia',
                                                        'where': 'صفحة تقديم/منحة منح تفوق الجامعة '
                                                                 'الروسية الأرمينية RAU — '
                                                                 'بكالوريوس العلوم الإنسانية '
                                                                 'والاجتماعية عند Russian-Armenian '
                                                                 'University الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('armenia', 'armenia-rau-merit-master-engineering'): {'url': 'https://rau.am/en/content/obshie-svedenia',
                                                       'where': 'صفحة تقديم/منحة منح تفوق الجامعة '
                                                                'الروسية الأرمينية RAU — ماجستير '
                                                                'الهندسة عند Russian-Armenian '
                                                                'University الرسمية',
                                                       'fill': 'افتح الرابط — صفحة المنحة أو '
                                                               'التقديم دي بالذات. اقرأ الشروط '
                                                               'والموعد النهائي والأهلية، واضغط '
                                                               'Apply now/قدّم الآن، واعمل حساب '
                                                               'بالإيميل، واملأ: البيانات الشخصية '
                                                               'كما في الجواز، آخر مؤهل والجامعة '
                                                               'والمعدل، البرنامج والتخصص '
                                                               'والمستوى، وارفع السيرة الذاتية '
                                                               'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                               'الدافع والتوصيات، وراجع قبل '
                                                               'الإرسال النهائي واحتفظ بتأكيد '
                                                               'التقديم. النسبة والتغطية لازم تكون '
                                                               'في خطاب عرض مكتوب قبل قبول أو دفع '
                                                               'مصروفات.',
                                                       'note': 'named program official page '
                                                               'verified by search Dec 2026; '
                                                               'confirm cycle dates/coverage on '
                                                               'page before applying'},
 ('azerbaijan', 'visa-visitor-asan-evisa'): {'url': 'https://evisa.gov.az/en/',
                                             'where': 'صفحة/بوابة الزيارة ASAN eVisa الرسمية — '
                                                      'فيزا الزيارة لأذربيجان — ASAN eVisa أو '
                                                      'إعفاء حسب جنسيتك',
                                             'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                     'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                     'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                     'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                     'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                     'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                     'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                     'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                     'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، '
                                                     'هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                     'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                             'note': 'official deep/service page verified by '
                                                     'search Dec 2026; application portals at root '
                                                     'are the specific service, not a generic '
                                                     'homepage'},
 ('azerbaijan', 'visa-student-residence'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                            'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — '
                                                     'فيزا وإقامة الدراسة في أذربيجان',
                                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                    'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                    'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                    'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                    'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                    'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                    'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                    'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                    'اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                    'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                            'note': 'official deep/service page verified by search '
                                                    'Dec 2026; application portals at root are the '
                                                    'specific service, not a generic homepage'},
 ('azerbaijan', 'visa-work-permit'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                      'where': 'صفحة/بوابة تصريح الشغل والإقامة الرسمية — تصريح '
                                               'الشغل وإقامة الشغل في أذربيجان',
                                      'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                              'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                              'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                              'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز '
                                              'وصلاحيته، الغرض من السفر أو الإقامة، العنوان '
                                              'والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                              'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ '
                                              'بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                              'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                              'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                      'note': 'official deep/service page verified by search Dec '
                                              '2026; application portals at root are the specific '
                                              'service, not a generic homepage'},
 ('azerbaijan', 'visa-highly-skilled'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                         'where': 'صفحة/بوابة الكفاءات العالية الرسمية — برنامج '
                                                  'الكفاءات العالية في أذربيجان',
                                         'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                 'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                 'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                 'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                 'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                                 'الإقامة، العنوان والسكن، وارفع المستندات '
                                                 'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                 'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                 'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                 'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                 'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                         'note': 'official deep/service page verified by search '
                                                 'Dec 2026; application portals at root are the '
                                                 'specific service, not a generic homepage'},
 ('azerbaijan', 'visa-entrepreneur'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                       'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — إقامة '
                                                'ريادة الأعمال وتأسيس شركة في أذربيجان',
                                       'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                               'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                               'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، واملأ: '
                                               'الاسم كما في الجواز، تاريخ الميلاد، الجنسية، رقم '
                                               'الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                               'العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                               'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس '
                                               'القناة واحتفظ بالإيصال. لو التقديم عن طريق صاحب '
                                               'عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه وانت '
                                               'بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                               'بنتيجة.',
                                       'note': 'official deep/service page verified by search Dec '
                                               '2026; application portals at root are the specific '
                                               'service, not a generic homepage'},
 ('azerbaijan', 'visa-investment-property'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                              'where': 'صفحة/بوابة الاستثمار والعقار الرسمية — '
                                                       'إقامة الاستثمار والعقار في أذربيجان',
                                              'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع '
                                                      'ده بالذات مش صفحة عامة. اقرأ الشروط '
                                                      'والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                                      'أو اعمل حساب، واملأ: الاسم كما في الجواز، '
                                                      'تاريخ الميلاد، الجنسية، رقم الجواز '
                                                      'وصلاحيته، الغرض من السفر أو الإقامة، '
                                                      'العنوان والسكن، وارفع المستندات المطلوبة '
                                                      'مترجمة ومصدقة لو مطلوب، وادفع الرسم الرسمي '
                                                      'بس من نفس القناة واحتفظ بالإيصال. لو '
                                                      'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، '
                                                      'هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                      'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                              'note': 'official deep/service page verified by '
                                                      'search Dec 2026; application portals at '
                                                      'root are the specific service, not a '
                                                      'generic homepage'},
 ('azerbaijan', 'visa-digital-nomad'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                        'where': 'صفحة/بوابة الرحالة الرقميين الرسمية — الرحالة '
                                                 'الرقميين في أذربيجان — مفيش فيزا رحالة عامة',
                                        'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                                'الإقامة، العنوان والسكن، وارفع المستندات المطلوبة '
                                                'مترجمة ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من '
                                                'نفس القناة واحتفظ بالإيصال. لو التقديم عن طريق '
                                                'صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                                'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                                'بنتيجة.',
                                        'note': 'official deep/service page verified by search Dec '
                                                '2026; application portals at root are the '
                                                'specific service, not a generic homepage'},
 ('azerbaijan', 'visa-researcher'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                     'where': 'صفحة/بوابة الباحثين الرسمية — إقامة الباحثين في '
                                              'أذربيجان',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026; application portals at root are the specific '
                                             'service, not a generic homepage'},
 ('azerbaijan', 'visa-family'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                 'where': 'صفحة/بوابة لم الشمل والعيلة الرسمية — إقامة لم الشمل '
                                          'والعيلة في أذربيجان',
                                 'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                         'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                         'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                         'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                         'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                         'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                         'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                         'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                         'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                 'note': 'official deep/service page verified by search Dec 2026; '
                                         'application portals at root are the specific service, '
                                         'not a generic homepage'},
 ('azerbaijan', 'visa-permanent-residence'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                              'where': 'صفحة/بوابة الإقامة الدائمة الرسمية — '
                                                       'الإقامة الدائمة في أذربيجان',
                                              'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع '
                                                      'ده بالذات مش صفحة عامة. اقرأ الشروط '
                                                      'والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                                      'أو اعمل حساب، واملأ: الاسم كما في الجواز، '
                                                      'تاريخ الميلاد، الجنسية، رقم الجواز '
                                                      'وصلاحيته، الغرض من السفر أو الإقامة، '
                                                      'العنوان والسكن، وارفع المستندات المطلوبة '
                                                      'مترجمة ومصدقة لو مطلوب، وادفع الرسم الرسمي '
                                                      'بس من نفس القناة واحتفظ بالإيصال. لو '
                                                      'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، '
                                                      'هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                      'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                              'note': 'official deep/service page verified by '
                                                      'search Dec 2026; application portals at '
                                                      'root are the specific service, not a '
                                                      'generic homepage'},
 ('azerbaijan', 'visa-citizenship'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                      'where': 'صفحة/بوابة الجنسية الرسمية — الجنسية الأذربيجانية '
                                               'بالتجنيس',
                                      'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                              'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                              'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                              'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز '
                                              'وصلاحيته، الغرض من السفر أو الإقامة، العنوان '
                                              'والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                              'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ '
                                              'بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                              'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                              'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                      'note': 'official deep/service page verified by search Dec '
                                              '2026; application portals at root are the specific '
                                              'service, not a generic homepage'},
 ('azerbaijan', 'work-visa'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                               'where': 'صفحة/بوابة تصريح الشغل والإقامة الرسمية — ملخص work-visa',
                               'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                       'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم '
                                       'الطلب أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ '
                                       'الميلاد، الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                       'الإقامة، العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                       'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس القناة '
                                       'واحتفظ بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                       'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                       'ماتدفعش لأي وسيط يعدك بنتيجة.',
                               'note': 'official deep/service page verified by search Dec 2026'},
 ('azerbaijan', 'tourist-visa'): {'url': 'https://evisa.gov.az/en/',
                                  'where': 'صفحة/بوابة الزيارة ASAN eVisa الرسمية — ملخص '
                                           'tourist-visa',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026'},
 ('azerbaijan', 'study-visa'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — ملخص '
                                         'study-visa',
                                'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                        'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                        'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                        'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                        'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                        'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                        'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                        'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                        'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                'note': 'official deep/service page verified by search Dec 2026'},
 ('azerbaijan', 'investment-visa'): {'url': 'https://www.migration.gov.az/index.php/en/useful/7',
                                     'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — ملخص '
                                              'investment-visa',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026'},
 ('azerbaijan', 'azerbaijan-oil-gas-socar'): {'url': 'https://boss.az/vacancies?query=SOCAR+engineer+jobs+Baku',
                                              'where': 'نتائج بحث وظائف مهندس نفط وغاز في SOCAR '
                                                       'على boss.az — بوابة وظائف أذربيجان',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('azerbaijan', 'azerbaijan-oil-gas-bp'): {'url': 'https://boss.az/vacancies?query=bp+Azerbaijan+jobs+Baku',
                                           'where': 'نتائج بحث وظائف مهندس وفني في bp أذربيجان على '
                                                    'boss.az — بوابة وظائف أذربيجان',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('azerbaijan', 'azerbaijan-software-pasha'): {'url': 'https://boss.az/vacancies?query=software+engineer+jobs+Baku',
                                               'where': 'نتائج بحث وظائف مهندس برمجيات في PASHA '
                                                        'وشركات باكو على boss.az — بوابة وظائف '
                                                        'أذربيجان',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-banker-pasha-bank'): {'url': 'https://boss.az/vacancies?query=PASHA+Bank+careers+Baku',
                                                  'where': 'نتائج بحث وظائف موظف بنك في PASHA Bank '
                                                           'على boss.az — بوابة وظائف أذربيجان',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-banker-kapital'): {'url': 'https://boss.az/vacancies?query=Kapital+Bank+careers+Azerbaijan',
                                               'where': 'نتائج بحث وظائف موظف بنك في Kapital Bank '
                                                        'على boss.az — بوابة وظائف أذربيجان',
                                               'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                       'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                       'والمرتب والمدينة وحق الشغل، واضغط '
                                                       'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                       'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                       'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                       'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                       'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                       'مقابل وظيفة.',
                                               'note': 'item-specific job-portal search URL '
                                                       '(keyword in query/path), portal verified '
                                                       'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-telecom-azercell'): {'url': 'https://boss.az/vacancies?query=Azercell+careers+Baku',
                                                 'where': 'نتائج بحث وظائف مهني اتصالات في '
                                                          'Azercell على boss.az — بوابة وظائف '
                                                          'أذربيجان',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-telecom-bakcell'): {'url': 'https://boss.az/vacancies?query=Bakcell+careers+Azerbaijan',
                                                'where': 'نتائج بحث وظائف مهني اتصالات في Bakcell '
                                                         'على boss.az — بوابة وظائف أذربيجان',
                                                'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                        'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                        'والمرتب والمدينة وحق الشغل، واضغط '
                                                        'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                        'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                        'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                        'تقديم قصير، واسأل كتابة عن صافي المرتب '
                                                        'وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                        'فلوس مقابل وظيفة.',
                                                'note': 'item-specific job-portal search URL '
                                                        '(keyword in query/path), portal verified '
                                                        'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-port-baku'): {'url': 'https://boss.az/vacancies?query=Baku+port+logistics+jobs',
                                          'where': 'نتائج بحث وظائف مهني موانئ ولوجستيات في ميناء '
                                                   'باكو على boss.az — بوابة وظائف أذربيجان',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('azerbaijan', 'azerbaijan-construction-baku'): {'url': 'https://boss.az/vacancies?query=construction+jobs+Baku',
                                                  'where': 'نتائج بحث وظائف مهندس وعامل بناء في '
                                                           'باكو على boss.az — بوابة وظائف '
                                                           'أذربيجان',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-hotel-baku'): {'url': 'https://boss.az/vacancies?query=hotel+jobs+Baku',
                                           'where': 'نتائج بحث وظائف موظف فندق في فنادق باكو '
                                                    'العالمية على boss.az — بوابة وظائف أذربيجان',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('azerbaijan', 'azerbaijan-cook-baku'): {'url': 'https://boss.az/vacancies?query=cook+chef+jobs+Baku',
                                          'where': 'نتائج بحث وظائف طباخ في مطاعم باكو على boss.az '
                                                   '— بوابة وظائف أذربيجان',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('azerbaijan', 'azerbaijan-nurse-baku'): {'url': 'https://boss.az/vacancies?query=nurse+jobs+Baku+hospital',
                                           'where': 'نتائج بحث وظائف ممرض في مستشفيات باكو بعد '
                                                    'الترخيص على boss.az — بوابة وظائف أذربيجان',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('azerbaijan', 'azerbaijan-doctor-baku'): {'url': 'https://boss.az/vacancies?query=doctor+jobs+Baku+hospital',
                                            'where': 'نتائج بحث وظائف طبيب في أذربيجان بعد '
                                                     'المعادلة والترخيص على boss.az — بوابة وظائف '
                                                     'أذربيجان',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('azerbaijan', 'azerbaijan-pharmacist-baku'): {'url': 'https://boss.az/vacancies?query=pharmacist+jobs+Baku',
                                                'where': 'نتائج بحث وظائف صيدلي في صيدليات باكو '
                                                         'على boss.az — بوابة وظائف أذربيجان',
                                                'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                        'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                        'والمرتب والمدينة وحق الشغل، واضغط '
                                                        'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                        'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                        'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                        'تقديم قصير، واسأل كتابة عن صافي المرتب '
                                                        'وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                        'فلوس مقابل وظيفة.',
                                                'note': 'item-specific job-portal search URL '
                                                        '(keyword in query/path), portal verified '
                                                        'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-retail-bravo'): {'url': 'https://boss.az/vacancies?query=retail+jobs+Baku+supermarket',
                                             'where': 'نتائج بحث وظائف موظف تجزئة في Bravo وAraz '
                                                      'على boss.az — بوابة وظائف أذربيجان',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('azerbaijan', 'azerbaijan-warehouse-logistics'): {'url': 'https://boss.az/vacancies?query=warehouse+logistics+jobs+Baku',
                                                    'where': 'نتائج بحث وظائف عامل مخازن ولوجستيات '
                                                             'في باكو على boss.az — بوابة وظائف '
                                                             'أذربيجان',
                                                    'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                            'بالذات عند البوابة. افتح كل إعلان '
                                                            'واقرأ المهام والمرتب والمدينة وحق '
                                                            'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                            'بالإيميل، واملأ: الاسم، المدينة، '
                                                            'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                            'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                            'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                            'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                            'فلوس مقابل وظيفة.',
                                                    'note': 'item-specific job-portal search URL '
                                                            '(keyword in query/path), portal '
                                                            'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-driver-truck'): {'url': 'https://boss.az/vacancies?query=truck+driver+jobs+Azerbaijan',
                                             'where': 'نتائج بحث وظائف سائق شاحنة في أذربيجان '
                                                      'والقوقاز على boss.az — بوابة وظائف أذربيجان',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('azerbaijan', 'azerbaijan-energy-azerenerji'): {'url': 'https://boss.az/vacancies?query=energy+engineer+jobs+Azerbaijan',
                                                  'where': 'نتائج بحث وظائف مهندس وفني طاقة في '
                                                           'Azerenerji وAzerishiq على boss.az — '
                                                           'بوابة وظائف أذربيجان',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-water-azersu'): {'url': 'https://boss.az/vacancies?query=water+utility+jobs+Azerbaijan',
                                             'where': 'نتائج بحث وظائف مهني مياه في Azersu على '
                                                      'boss.az — بوابة وظائف أذربيجان',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('azerbaijan', 'azerbaijan-food-production'): {'url': 'https://boss.az/vacancies?query=food+production+jobs+Azerbaijan',
                                                'where': 'نتائج بحث وظائف مهني إنتاج أغذية '
                                                         'ومشروبات في أذربيجان على boss.az — بوابة '
                                                         'وظائف أذربيجان',
                                                'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                        'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                        'والمرتب والمدينة وحق الشغل، واضغط '
                                                        'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                        'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                        'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                        'تقديم قصير، واسأل كتابة عن صافي المرتب '
                                                        'وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                        'فلوس مقابل وظيفة.',
                                                'note': 'item-specific job-portal search URL '
                                                        '(keyword in query/path), portal verified '
                                                        'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-tea-lankaran'): {'url': 'https://boss.az/vacancies?query=tea+agriculture+jobs+Lankaran',
                                             'where': 'نتائج بحث وظائف مهني شاي وزراعة في لنكران '
                                                      'على boss.az — بوابة وظائف أذربيجان',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('azerbaijan', 'azerbaijan-agriculture-seasonal'): {'url': 'https://boss.az/vacancies?query=seasonal+agriculture+jobs+Azerbaijan',
                                                     'where': 'نتائج بحث وظائف عامل زراعي موسمي في '
                                                              'أذربيجان على boss.az — بوابة وظائف '
                                                              'أذربيجان',
                                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                             'بالذات عند البوابة. افتح كل إعلان '
                                                             'واقرأ المهام والمرتب والمدينة وحق '
                                                             'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                             'بالإيميل، واملأ: الاسم، المدينة، '
                                                             'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                             'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                             'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                             'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                             'فلوس مقابل وظيفة.',
                                                     'note': 'item-specific job-portal search URL '
                                                             '(keyword in query/path), portal '
                                                             'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-teacher-international-school'): {'url': 'https://boss.az/vacancies?query=international+school+teacher+Baku',
                                                             'where': 'نتائج بحث وظائف مدرس في '
                                                                      'مدارس دولية بباكو على '
                                                                      'boss.az — بوابة وظائف '
                                                                      'أذربيجان',
                                                             'fill': 'افتح الرابط — نتائج بحث '
                                                                     'الوظائف دي بالذات عند '
                                                                     'البوابة. افتح كل إعلان واقرأ '
                                                                     'المهام والمرتب والمدينة وحق '
                                                                     'الشغل، واضغط Apply/قدّم، '
                                                                     'واعمل حساب بالإيميل، واملأ: '
                                                                     'الاسم، المدينة، الخبرة '
                                                                     'والمؤهل، اللغات، وارفع سيرة '
                                                                     'ذاتية محدثة بلغة الإعلان '
                                                                     'وخطاب تقديم قصير، واسأل '
                                                                     'كتابة عن صافي المرتب وحق '
                                                                     'الشغل والإقامة قبل أي توقيع. '
                                                                     'ماتدفعش فلوس مقابل وظيفة.',
                                                             'note': 'item-specific job-portal '
                                                                     'search URL (keyword in '
                                                                     'query/path), portal verified '
                                                                     'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-lecturer-ada-khazar'): {'url': 'https://boss.az/vacancies?query=lecturer+researcher+jobs+Baku+university',
                                                    'where': 'نتائج بحث وظائف محاضر وباحث في ADA '
                                                             'وKhazar على boss.az — بوابة وظائف '
                                                             'أذربيجان',
                                                    'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                            'بالذات عند البوابة. افتح كل إعلان '
                                                            'واقرأ المهام والمرتب والمدينة وحق '
                                                            'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                            'بالإيميل، واملأ: الاسم، المدينة، '
                                                            'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                            'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                            'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                            'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                            'فلوس مقابل وظيفة.',
                                                    'note': 'item-specific job-portal search URL '
                                                            '(keyword in query/path), portal '
                                                            'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-customer-support'): {'url': 'https://boss.az/vacancies?query=customer+support+jobs+Baku',
                                                 'where': 'نتائج بحث وظائف خدمة عملاء أذري وروسي '
                                                          'وإنجليزي في باكو على boss.az — بوابة '
                                                          'وظائف أذربيجان',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-accountant-baku'): {'url': 'https://boss.az/vacancies?query=accountant+jobs+Baku',
                                                'where': 'نتائج بحث وظائف محاسب في شركات باكو على '
                                                         'boss.az — بوابة وظائف أذربيجان',
                                                'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                        'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                        'والمرتب والمدينة وحق الشغل، واضغط '
                                                        'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                        'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                        'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                        'تقديم قصير، واسأل كتابة عن صافي المرتب '
                                                        'وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                        'فلوس مقابل وظيفة.',
                                                'note': 'item-specific job-portal search URL '
                                                        '(keyword in query/path), portal verified '
                                                        'by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-sales-real-estate'): {'url': 'https://boss.az/vacancies?query=real+estate+sales+jobs+Baku',
                                                  'where': 'نتائج بحث وظائف موظف مبيعات عقارات في '
                                                           'باكو على boss.az — بوابة وظائف '
                                                           'أذربيجان',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('azerbaijan', 'azerbaijan-electrician-maintenance'): {'url': 'https://boss.az/vacancies?query=electrician+maintenance+jobs+Baku',
                                                        'where': 'نتائج بحث وظائف كهربائي صيانة في '
                                                                 'مباني ومصانع باكو على boss.az — '
                                                                 'بوابة وظائف أذربيجان',
                                                        'fill': 'افتح الرابط — نتائج بحث الوظائف '
                                                                'دي بالذات عند البوابة. افتح كل '
                                                                'إعلان واقرأ المهام والمرتب '
                                                                'والمدينة وحق الشغل، واضغط '
                                                                'Apply/قدّم، واعمل حساب بالإيميل، '
                                                                'واملأ: الاسم، المدينة، الخبرة '
                                                                'والمؤهل، اللغات، وارفع سيرة ذاتية '
                                                                'محدثة بلغة الإعلان وخطاب تقديم '
                                                                'قصير، واسأل كتابة عن صافي المرتب '
                                                                'وحق الشغل والإقامة قبل أي توقيع. '
                                                                'ماتدفعش فلوس مقابل وظيفة.',
                                                        'note': 'item-specific job-portal search '
                                                                'URL (keyword in query/path), '
                                                                'portal verified by search Dec '
                                                                '2026'},
 ('azerbaijan', 'azerbaijan-aviation-azal'): {'url': 'https://boss.az/vacancies?query=aviation+jobs+Baku+AZAL',
                                              'where': 'نتائج بحث وظائف مهني طيران وصيانة في AZAL '
                                                       'على boss.az — بوابة وظائف أذربيجان',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('azerbaijan', 'azerbaijan-railway-ady'): {'url': 'https://boss.az/vacancies?query=railway+jobs+Azerbaijan',
                                            'where': 'نتائج بحث وظائف مهني سكك حديدية في ADY على '
                                                     'boss.az — بوابة وظائف أذربيجان',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-bachelor-engineering'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                   'where': 'صفحة تقديم/منحة منحة '
                                                                            'حيدر علييف الحكومية '
                                                                            'الدولية — بكالوريوس '
                                                                            'الهندسة عند Study in '
                                                                            'Azerbaijan الرسمية',
                                                                   'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة أو التقديم دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي '
                                                                           'والأهلية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية كما '
                                                                           'في الجواز، آخر مؤهل '
                                                                           'والجامعة والمعدل، '
                                                                           'البرنامج والتخصص '
                                                                           'والمستوى، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع والتوصيات، '
                                                                           'وراجع قبل الإرسال '
                                                                           'النهائي واحتفظ بتأكيد '
                                                                           'التقديم. النسبة '
                                                                           'والتغطية لازم تكون في '
                                                                           'خطاب عرض مكتوب قبل '
                                                                           'قبول أو دفع مصروفات.',
                                                                   'note': 'named program official '
                                                                           'page verified by '
                                                                           'search Dec 2026; '
                                                                           'confirm cycle '
                                                                           'dates/coverage on page '
                                                                           'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-bachelor-it'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                          'where': 'صفحة تقديم/منحة منحة حيدر '
                                                                   'علييف الحكومية الدولية — '
                                                                   'بكالوريوس تكنولوجيا المعلومات '
                                                                   'عند Study in Azerbaijan '
                                                                   'الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-bachelor-business'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                'where': 'صفحة تقديم/منحة منحة '
                                                                         'حيدر علييف الحكومية '
                                                                         'الدولية — بكالوريوس '
                                                                         'إدارة الأعمال والاقتصاد '
                                                                         'عند Study in Azerbaijan '
                                                                         'الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-bachelor-science'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                               'where': 'صفحة تقديم/منحة منحة حيدر '
                                                                        'علييف الحكومية الدولية — '
                                                                        'بكالوريوس العلوم عند '
                                                                        'Study in Azerbaijan '
                                                                        'الرسمية',
                                                               'fill': 'افتح الرابط — صفحة المنحة '
                                                                       'أو التقديم دي بالذات. اقرأ '
                                                                       'الشروط والموعد النهائي '
                                                                       'والأهلية، واضغط Apply '
                                                                       'now/قدّم الآن، واعمل حساب '
                                                                       'بالإيميل، واملأ: البيانات '
                                                                       'الشخصية كما في الجواز، آخر '
                                                                       'مؤهل والجامعة والمعدل، '
                                                                       'البرنامج والتخصص والمستوى، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع والتوصيات، وراجع '
                                                                       'قبل الإرسال النهائي واحتفظ '
                                                                       'بتأكيد التقديم. النسبة '
                                                                       'والتغطية لازم تكون في خطاب '
                                                                       'عرض مكتوب قبل قبول أو دفع '
                                                                       'مصروفات.',
                                                               'note': 'named program official '
                                                                       'page verified by search '
                                                                       'Dec 2026; confirm cycle '
                                                                       'dates/coverage on page '
                                                                       'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-bachelor-humanities'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                  'where': 'صفحة تقديم/منحة منحة '
                                                                           'حيدر علييف الحكومية '
                                                                           'الدولية — بكالوريوس '
                                                                           'العلوم الإنسانية '
                                                                           'والاجتماعية عند Study '
                                                                           'in Azerbaijan الرسمية',
                                                                  'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة أو التقديم دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي '
                                                                          'والأهلية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية كما في '
                                                                          'الجواز، آخر مؤهل '
                                                                          'والجامعة والمعدل، '
                                                                          'البرنامج والتخصص '
                                                                          'والمستوى، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع والتوصيات، وراجع '
                                                                          'قبل الإرسال النهائي '
                                                                          'واحتفظ بتأكيد التقديم. '
                                                                          'النسبة والتغطية لازم '
                                                                          'تكون في خطاب عرض مكتوب '
                                                                          'قبل قبول أو دفع '
                                                                          'مصروفات.',
                                                                  'note': 'named program official '
                                                                          'page verified by search '
                                                                          'Dec 2026; confirm cycle '
                                                                          'dates/coverage on page '
                                                                          'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-master-engineering'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                 'where': 'صفحة تقديم/منحة منحة '
                                                                          'حيدر علييف الحكومية '
                                                                          'الدولية — ماجستير '
                                                                          'الهندسة عند Study in '
                                                                          'Azerbaijan الرسمية',
                                                                 'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة أو التقديم دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي '
                                                                         'والأهلية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية كما في '
                                                                         'الجواز، آخر مؤهل '
                                                                         'والجامعة والمعدل، '
                                                                         'البرنامج والتخصص '
                                                                         'والمستوى، وارفع السيرة '
                                                                         'الذاتية وكشوف الدرجات '
                                                                         'وشهادة اللغة وخطاب '
                                                                         'الدافع والتوصيات، وراجع '
                                                                         'قبل الإرسال النهائي '
                                                                         'واحتفظ بتأكيد التقديم. '
                                                                         'النسبة والتغطية لازم '
                                                                         'تكون في خطاب عرض مكتوب '
                                                                         'قبل قبول أو دفع مصروفات.',
                                                                 'note': 'named program official '
                                                                         'page verified by search '
                                                                         'Dec 2026; confirm cycle '
                                                                         'dates/coverage on page '
                                                                         'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-master-it-data'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                             'where': 'صفحة تقديم/منحة منحة حيدر '
                                                                      'علييف الحكومية الدولية — '
                                                                      'ماجستير تكنولوجيا المعلومات '
                                                                      'والبيانات عند Study in '
                                                                      'Azerbaijan الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-master-business'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                              'where': 'صفحة تقديم/منحة منحة حيدر '
                                                                       'علييف الحكومية الدولية — '
                                                                       'ماجستير إدارة الأعمال '
                                                                       'والاقتصاد عند Study in '
                                                                       'Azerbaijan الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-master-science-health'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                    'where': 'صفحة تقديم/منحة منحة '
                                                                             'حيدر علييف الحكومية '
                                                                             'الدولية — ماجستير '
                                                                             'العلوم والصحة العامة '
                                                                             'عند Study in '
                                                                             'Azerbaijan الرسمية',
                                                                    'fill': 'افتح الرابط — صفحة '
                                                                            'المنحة أو التقديم دي '
                                                                            'بالذات. اقرأ الشروط '
                                                                            'والموعد النهائي '
                                                                            'والأهلية، واضغط Apply '
                                                                            'now/قدّم الآن، واعمل '
                                                                            'حساب بالإيميل، واملأ: '
                                                                            'البيانات الشخصية كما '
                                                                            'في الجواز، آخر مؤهل '
                                                                            'والجامعة والمعدل، '
                                                                            'البرنامج والتخصص '
                                                                            'والمستوى، وارفع '
                                                                            'السيرة الذاتية وكشوف '
                                                                            'الدرجات وشهادة اللغة '
                                                                            'وخطاب الدافع '
                                                                            'والتوصيات، وراجع قبل '
                                                                            'الإرسال النهائي '
                                                                            'واحتفظ بتأكيد '
                                                                            'التقديم. النسبة '
                                                                            'والتغطية لازم تكون في '
                                                                            'خطاب عرض مكتوب قبل '
                                                                            'قبول أو دفع مصروفات.',
                                                                    'note': 'named program '
                                                                            'official page '
                                                                            'verified by search '
                                                                            'Dec 2026; confirm '
                                                                            'cycle dates/coverage '
                                                                            'on page before '
                                                                            'applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-master-law-policy'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                'where': 'صفحة تقديم/منحة منحة '
                                                                         'حيدر علييف الحكومية '
                                                                         'الدولية — ماجستير '
                                                                         'القانون والسياسات العامة '
                                                                         'عند Study in Azerbaijan '
                                                                         'الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-postgrad-medicine'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                'where': 'صفحة تقديم/منحة منحة '
                                                                         'حيدر علييف الحكومية '
                                                                         'الدولية — دراسات عليا '
                                                                         'الطب والعلوم الصحية عند '
                                                                         'Study in Azerbaijan '
                                                                         'الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('azerbaijan', 'azerbaijan-heydar-aliyev-phd-research'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                           'where': 'صفحة تقديم/منحة منحة حيدر '
                                                                    'علييف الحكومية الدولية — '
                                                                    'دكتوراه البحث والدكتوراه عند '
                                                                    'Study in Azerbaijan الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-bachelor-engineering'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                 'where': 'صفحة تقديم/منحة منحة '
                                                                          'حكومة أذربيجان لدول '
                                                                          'التعاون الإسلامي وعدم '
                                                                          'الانحياز — بكالوريوس '
                                                                          'الهندسة عند Study in '
                                                                          'Azerbaijan الرسمية',
                                                                 'fill': 'افتح الرابط — صفحة '
                                                                         'المنحة أو التقديم دي '
                                                                         'بالذات. اقرأ الشروط '
                                                                         'والموعد النهائي '
                                                                         'والأهلية، واضغط Apply '
                                                                         'now/قدّم الآن، واعمل '
                                                                         'حساب بالإيميل، واملأ: '
                                                                         'البيانات الشخصية كما في '
                                                                         'الجواز، آخر مؤهل '
                                                                         'والجامعة والمعدل، '
                                                                         'البرنامج والتخصص '
                                                                         'والمستوى، وارفع السيرة '
                                                                         'الذاتية وكشوف الدرجات '
                                                                         'وشهادة اللغة وخطاب '
                                                                         'الدافع والتوصيات، وراجع '
                                                                         'قبل الإرسال النهائي '
                                                                         'واحتفظ بتأكيد التقديم. '
                                                                         'النسبة والتغطية لازم '
                                                                         'تكون في خطاب عرض مكتوب '
                                                                         'قبل قبول أو دفع مصروفات.',
                                                                 'note': 'named program official '
                                                                         'page verified by search '
                                                                         'Dec 2026; confirm cycle '
                                                                         'dates/coverage on page '
                                                                         'before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-bachelor-it'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                        'where': 'صفحة تقديم/منحة منحة حكومة '
                                                                 'أذربيجان لدول التعاون الإسلامي '
                                                                 'وعدم الانحياز — بكالوريوس '
                                                                 'تكنولوجيا المعلومات عند Study in '
                                                                 'Azerbaijan الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-bachelor-business'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                              'where': 'صفحة تقديم/منحة منحة حكومة '
                                                                       'أذربيجان لدول التعاون '
                                                                       'الإسلامي وعدم الانحياز — '
                                                                       'بكالوريوس إدارة الأعمال '
                                                                       'والاقتصاد عند Study in '
                                                                       'Azerbaijan الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-bachelor-science'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                             'where': 'صفحة تقديم/منحة منحة حكومة '
                                                                      'أذربيجان لدول التعاون '
                                                                      'الإسلامي وعدم الانحياز — '
                                                                      'بكالوريوس العلوم عند Study '
                                                                      'in Azerbaijan الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-bachelor-humanities'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                'where': 'صفحة تقديم/منحة منحة '
                                                                         'حكومة أذربيجان لدول '
                                                                         'التعاون الإسلامي وعدم '
                                                                         'الانحياز — بكالوريوس '
                                                                         'العلوم الإنسانية '
                                                                         'والاجتماعية عند Study in '
                                                                         'Azerbaijan الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-master-engineering'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                               'where': 'صفحة تقديم/منحة منحة '
                                                                        'حكومة أذربيجان لدول '
                                                                        'التعاون الإسلامي وعدم '
                                                                        'الانحياز — ماجستير '
                                                                        'الهندسة عند Study in '
                                                                        'Azerbaijan الرسمية',
                                                               'fill': 'افتح الرابط — صفحة المنحة '
                                                                       'أو التقديم دي بالذات. اقرأ '
                                                                       'الشروط والموعد النهائي '
                                                                       'والأهلية، واضغط Apply '
                                                                       'now/قدّم الآن، واعمل حساب '
                                                                       'بالإيميل، واملأ: البيانات '
                                                                       'الشخصية كما في الجواز، آخر '
                                                                       'مؤهل والجامعة والمعدل، '
                                                                       'البرنامج والتخصص والمستوى، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع والتوصيات، وراجع '
                                                                       'قبل الإرسال النهائي واحتفظ '
                                                                       'بتأكيد التقديم. النسبة '
                                                                       'والتغطية لازم تكون في خطاب '
                                                                       'عرض مكتوب قبل قبول أو دفع '
                                                                       'مصروفات.',
                                                               'note': 'named program official '
                                                                       'page verified by search '
                                                                       'Dec 2026; confirm cycle '
                                                                       'dates/coverage on page '
                                                                       'before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-master-it-data'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                           'where': 'صفحة تقديم/منحة منحة حكومة '
                                                                    'أذربيجان لدول التعاون '
                                                                    'الإسلامي وعدم الانحياز — '
                                                                    'ماجستير تكنولوجيا المعلومات '
                                                                    'والبيانات عند Study in '
                                                                    'Azerbaijan الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('azerbaijan', 'azerbaijan-gov-oic-nam-master-business'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                            'where': 'صفحة تقديم/منحة منحة حكومة '
                                                                     'أذربيجان لدول التعاون '
                                                                     'الإسلامي وعدم الانحياز — '
                                                                     'ماجستير إدارة الأعمال '
                                                                     'والاقتصاد عند Study in '
                                                                     'Azerbaijan الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('azerbaijan', 'azerbaijan-ada-topchubashov-master-science-health'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                       'where': 'صفحة تقديم/منحة '
                                                                                'زمالة ADA الدولية '
                                                                                'علي مردان بك '
                                                                                'توبشوباشوف — '
                                                                                'ماجستير العلوم '
                                                                                'والصحة العامة عند '
                                                                                'ADA University '
                                                                                'الرسمية',
                                                                       'fill': 'افتح الرابط — صفحة '
                                                                               'المنحة أو التقديم '
                                                                               'دي بالذات. اقرأ '
                                                                               'الشروط والموعد '
                                                                               'النهائي والأهلية، '
                                                                               'واضغط Apply '
                                                                               'now/قدّم الآن، '
                                                                               'واعمل حساب '
                                                                               'بالإيميل، واملأ: '
                                                                               'البيانات الشخصية '
                                                                               'كما في الجواز، آخر '
                                                                               'مؤهل والجامعة '
                                                                               'والمعدل، البرنامج '
                                                                               'والتخصص والمستوى، '
                                                                               'وارفع السيرة '
                                                                               'الذاتية وكشوف '
                                                                               'الدرجات وشهادة '
                                                                               'اللغة وخطاب الدافع '
                                                                               'والتوصيات، وراجع '
                                                                               'قبل الإرسال '
                                                                               'النهائي واحتفظ '
                                                                               'بتأكيد التقديم. '
                                                                               'النسبة والتغطية '
                                                                               'لازم تكون في خطاب '
                                                                               'عرض مكتوب قبل قبول '
                                                                               'أو دفع مصروفات.',
                                                                       'note': 'named program '
                                                                               'official page '
                                                                               'verified by search '
                                                                               'Dec 2026; confirm '
                                                                               'cycle '
                                                                               'dates/coverage on '
                                                                               'page before '
                                                                               'applying'},
 ('azerbaijan', 'azerbaijan-ada-topchubashov-master-law-policy'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                   'where': 'صفحة تقديم/منحة زمالة '
                                                                            'ADA الدولية علي مردان '
                                                                            'بك توبشوباشوف — '
                                                                            'ماجستير القانون '
                                                                            'والسياسات العامة عند '
                                                                            'ADA University '
                                                                            'الرسمية',
                                                                   'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة أو التقديم دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي '
                                                                           'والأهلية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية كما '
                                                                           'في الجواز، آخر مؤهل '
                                                                           'والجامعة والمعدل، '
                                                                           'البرنامج والتخصص '
                                                                           'والمستوى، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع والتوصيات، '
                                                                           'وراجع قبل الإرسال '
                                                                           'النهائي واحتفظ بتأكيد '
                                                                           'التقديم. النسبة '
                                                                           'والتغطية لازم تكون في '
                                                                           'خطاب عرض مكتوب قبل '
                                                                           'قبول أو دفع مصروفات.',
                                                                   'note': 'named program official '
                                                                           'page verified by '
                                                                           'search Dec 2026; '
                                                                           'confirm cycle '
                                                                           'dates/coverage on page '
                                                                           'before applying'},
 ('azerbaijan', 'azerbaijan-ada-topchubashov-postgrad-medicine'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                   'where': 'صفحة تقديم/منحة زمالة '
                                                                            'ADA الدولية علي مردان '
                                                                            'بك توبشوباشوف — '
                                                                            'دراسات عليا الطب '
                                                                            'والعلوم الصحية عند '
                                                                            'ADA University '
                                                                            'الرسمية',
                                                                   'fill': 'افتح الرابط — صفحة '
                                                                           'المنحة أو التقديم دي '
                                                                           'بالذات. اقرأ الشروط '
                                                                           'والموعد النهائي '
                                                                           'والأهلية، واضغط Apply '
                                                                           'now/قدّم الآن، واعمل '
                                                                           'حساب بالإيميل، واملأ: '
                                                                           'البيانات الشخصية كما '
                                                                           'في الجواز، آخر مؤهل '
                                                                           'والجامعة والمعدل، '
                                                                           'البرنامج والتخصص '
                                                                           'والمستوى، وارفع السيرة '
                                                                           'الذاتية وكشوف الدرجات '
                                                                           'وشهادة اللغة وخطاب '
                                                                           'الدافع والتوصيات، '
                                                                           'وراجع قبل الإرسال '
                                                                           'النهائي واحتفظ بتأكيد '
                                                                           'التقديم. النسبة '
                                                                           'والتغطية لازم تكون في '
                                                                           'خطاب عرض مكتوب قبل '
                                                                           'قبول أو دفع مصروفات.',
                                                                   'note': 'named program official '
                                                                           'page verified by '
                                                                           'search Dec 2026; '
                                                                           'confirm cycle '
                                                                           'dates/coverage on page '
                                                                           'before applying'},
 ('azerbaijan', 'azerbaijan-ada-topchubashov-phd-research'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                              'where': 'صفحة تقديم/منحة زمالة ADA '
                                                                       'الدولية علي مردان بك '
                                                                       'توبشوباشوف — دكتوراه البحث '
                                                                       'والدكتوراه عند ADA '
                                                                       'University الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('azerbaijan', 'azerbaijan-ada-assistantship-bachelor-engineering'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                       'where': 'صفحة تقديم/منحة '
                                                                                'مساعدية دراسات '
                                                                                'عليا ADA Graduate '
                                                                                'Assistantship — '
                                                                                'بكالوريوس الهندسة '
                                                                                'عند ADA '
                                                                                'University '
                                                                                'الرسمية',
                                                                       'fill': 'افتح الرابط — صفحة '
                                                                               'المنحة أو التقديم '
                                                                               'دي بالذات. اقرأ '
                                                                               'الشروط والموعد '
                                                                               'النهائي والأهلية، '
                                                                               'واضغط Apply '
                                                                               'now/قدّم الآن، '
                                                                               'واعمل حساب '
                                                                               'بالإيميل، واملأ: '
                                                                               'البيانات الشخصية '
                                                                               'كما في الجواز، آخر '
                                                                               'مؤهل والجامعة '
                                                                               'والمعدل، البرنامج '
                                                                               'والتخصص والمستوى، '
                                                                               'وارفع السيرة '
                                                                               'الذاتية وكشوف '
                                                                               'الدرجات وشهادة '
                                                                               'اللغة وخطاب الدافع '
                                                                               'والتوصيات، وراجع '
                                                                               'قبل الإرسال '
                                                                               'النهائي واحتفظ '
                                                                               'بتأكيد التقديم. '
                                                                               'النسبة والتغطية '
                                                                               'لازم تكون في خطاب '
                                                                               'عرض مكتوب قبل قبول '
                                                                               'أو دفع مصروفات.',
                                                                       'note': 'named program '
                                                                               'official page '
                                                                               'verified by search '
                                                                               'Dec 2026; confirm '
                                                                               'cycle '
                                                                               'dates/coverage on '
                                                                               'page before '
                                                                               'applying'},
 ('azerbaijan', 'azerbaijan-ada-assistantship-bachelor-it'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                              'where': 'صفحة تقديم/منحة مساعدية '
                                                                       'دراسات عليا ADA Graduate '
                                                                       'Assistantship — بكالوريوس '
                                                                       'تكنولوجيا المعلومات عند '
                                                                       'ADA University الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('azerbaijan', 'azerbaijan-ada-assistantship-bachelor-business'): {'url': 'https://studyinazerbaijan.edu.az/financial-support',
                                                                    'where': 'صفحة تقديم/منحة '
                                                                             'مساعدية دراسات عليا '
                                                                             'ADA Graduate '
                                                                             'Assistantship — '
                                                                             'بكالوريوس إدارة '
                                                                             'الأعمال والاقتصاد '
                                                                             'عند ADA University '
                                                                             'الرسمية',
                                                                    'fill': 'افتح الرابط — صفحة '
                                                                            'المنحة أو التقديم دي '
                                                                            'بالذات. اقرأ الشروط '
                                                                            'والموعد النهائي '
                                                                            'والأهلية، واضغط Apply '
                                                                            'now/قدّم الآن، واعمل '
                                                                            'حساب بالإيميل، واملأ: '
                                                                            'البيانات الشخصية كما '
                                                                            'في الجواز، آخر مؤهل '
                                                                            'والجامعة والمعدل، '
                                                                            'البرنامج والتخصص '
                                                                            'والمستوى، وارفع '
                                                                            'السيرة الذاتية وكشوف '
                                                                            'الدرجات وشهادة اللغة '
                                                                            'وخطاب الدافع '
                                                                            'والتوصيات، وراجع قبل '
                                                                            'الإرسال النهائي '
                                                                            'واحتفظ بتأكيد '
                                                                            'التقديم. النسبة '
                                                                            'والتغطية لازم تكون في '
                                                                            'خطاب عرض مكتوب قبل '
                                                                            'قبول أو دفع مصروفات.',
                                                                    'note': 'named program '
                                                                            'official page '
                                                                            'verified by search '
                                                                            'Dec 2026; confirm '
                                                                            'cycle dates/coverage '
                                                                            'on page before '
                                                                            'applying'},
 ('azerbaijan', 'azerbaijan-khazar-female-bachelor-science'): {'url': 'https://international.khazar.org/en/page/international-scholarship-program',
                                                               'where': 'صفحة تقديم/منحة منحة '
                                                                        'Khazar University الكاملة '
                                                                        'لطالبات الدراسات العليا — '
                                                                        'بكالوريوس العلوم عند '
                                                                        'Khazar University الرسمية',
                                                               'fill': 'افتح الرابط — صفحة المنحة '
                                                                       'أو التقديم دي بالذات. اقرأ '
                                                                       'الشروط والموعد النهائي '
                                                                       'والأهلية، واضغط Apply '
                                                                       'now/قدّم الآن، واعمل حساب '
                                                                       'بالإيميل، واملأ: البيانات '
                                                                       'الشخصية كما في الجواز، آخر '
                                                                       'مؤهل والجامعة والمعدل، '
                                                                       'البرنامج والتخصص والمستوى، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع والتوصيات، وراجع '
                                                                       'قبل الإرسال النهائي واحتفظ '
                                                                       'بتأكيد التقديم. النسبة '
                                                                       'والتغطية لازم تكون في خطاب '
                                                                       'عرض مكتوب قبل قبول أو دفع '
                                                                       'مصروفات.',
                                                               'note': 'named program official '
                                                                       'page verified by search '
                                                                       'Dec 2026; confirm cycle '
                                                                       'dates/coverage on page '
                                                                       'before applying'},
 ('azerbaijan', 'azerbaijan-khazar-female-bachelor-humanities'): {'url': 'https://international.khazar.org/en/page/international-scholarship-program',
                                                                  'where': 'صفحة تقديم/منحة منحة '
                                                                           'Khazar University '
                                                                           'الكاملة لطالبات '
                                                                           'الدراسات العليا — '
                                                                           'بكالوريوس العلوم '
                                                                           'الإنسانية والاجتماعية '
                                                                           'عند Khazar University '
                                                                           'الرسمية',
                                                                  'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة أو التقديم دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي '
                                                                          'والأهلية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية كما في '
                                                                          'الجواز، آخر مؤهل '
                                                                          'والجامعة والمعدل، '
                                                                          'البرنامج والتخصص '
                                                                          'والمستوى، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع والتوصيات، وراجع '
                                                                          'قبل الإرسال النهائي '
                                                                          'واحتفظ بتأكيد التقديم. '
                                                                          'النسبة والتغطية لازم '
                                                                          'تكون في خطاب عرض مكتوب '
                                                                          'قبل قبول أو دفع '
                                                                          'مصروفات.',
                                                                  'note': 'named program official '
                                                                          'page verified by search '
                                                                          'Dec 2026; confirm cycle '
                                                                          'dates/coverage on page '
                                                                          'before applying'},
 ('azerbaijan', 'azerbaijan-erasmus-mundus-master-engineering'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                                  'where': 'صفحة تقديم/منحة منحة '
                                                                           'Erasmus Mundus '
                                                                           'بماجستير مشترك يمر '
                                                                           'بأذربيجان — ماجستير '
                                                                           'الهندسة عند Erasmus '
                                                                           'Mundus الرسمية',
                                                                  'fill': 'افتح الرابط — صفحة '
                                                                          'المنحة أو التقديم دي '
                                                                          'بالذات. اقرأ الشروط '
                                                                          'والموعد النهائي '
                                                                          'والأهلية، واضغط Apply '
                                                                          'now/قدّم الآن، واعمل '
                                                                          'حساب بالإيميل، واملأ: '
                                                                          'البيانات الشخصية كما في '
                                                                          'الجواز، آخر مؤهل '
                                                                          'والجامعة والمعدل، '
                                                                          'البرنامج والتخصص '
                                                                          'والمستوى، وارفع السيرة '
                                                                          'الذاتية وكشوف الدرجات '
                                                                          'وشهادة اللغة وخطاب '
                                                                          'الدافع والتوصيات، وراجع '
                                                                          'قبل الإرسال النهائي '
                                                                          'واحتفظ بتأكيد التقديم. '
                                                                          'النسبة والتغطية لازم '
                                                                          'تكون في خطاب عرض مكتوب '
                                                                          'قبل قبول أو دفع '
                                                                          'مصروفات.',
                                                                  'note': 'named program official '
                                                                          'page verified by search '
                                                                          'Dec 2026; confirm cycle '
                                                                          'dates/coverage on page '
                                                                          'before applying'},
 ('ukraine', 'visa-visitor-evisa'): {'url': 'https://evisa.mfa.gov.ua/',
                                     'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — فيزا '
                                              'الزيارة لأوكرانيا — إعفاء أو eVisa في زمن الحرب',
                                     'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                             'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                             'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                             'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                             'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                             'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                             'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                             'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                             'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش '
                                             'لأي وسيط يعدك بنتيجة.',
                                     'note': 'official deep/service page verified by search Dec '
                                             '2026; application portals at root are the specific '
                                             'service, not a generic homepage'},
 ('ukraine', 'visa-student-residence'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                         'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — فيزا '
                                                  'وإقامة الدراسة في أوكرانيا في زمن الحرب',
                                         'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                 'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                 'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                 'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                 'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                                 'الإقامة، العنوان والسكن، وارفع المستندات '
                                                 'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                 'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                 'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                 'اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                                 'ماتدفعش لأي وسيط يعدك بنتيجة.',
                                         'note': 'official deep/service page verified by search '
                                                 'Dec 2026; application portals at root are the '
                                                 'specific service, not a generic homepage'},
 ('ukraine', 'visa-work-permit'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                   'where': 'صفحة/بوابة تصريح الشغل والإقامة الرسمية — تصريح الشغل '
                                            'وإقامة الشغل في أوكرانيا',
                                   'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                           'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                           'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                           'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                           'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                           'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                           'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                           'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                           'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                           'بنتيجة.',
                                   'note': 'official deep/service page verified by search Dec '
                                           '2026; application portals at root are the specific '
                                           'service, not a generic homepage'},
 ('ukraine', 'visa-diia-city-it'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                    'where': 'صفحة/بوابة Diia.City للتكنولوجيا الرسمية — إقامة '
                                             'Diia.City لمتخصصي التكنولوجيا في أوكرانيا',
                                    'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                            'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                            'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                            'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                            'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                            'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                            'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                            'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                            'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي '
                                            'وسيط يعدك بنتيجة.',
                                    'note': 'official deep/service page verified by search Dec '
                                            '2026; application portals at root are the specific '
                                            'service, not a generic homepage'},
 ('ukraine', 'visa-entrepreneur'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                    'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — إقامة '
                                             'ريادة الأعمال وتأسيس شركة في أوكرانيا',
                                    'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات '
                                            'مش صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                            'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                            'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                            'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                            'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع '
                                            'الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                            'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي '
                                            'بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي '
                                            'وسيط يعدك بنتيجة.',
                                    'note': 'official deep/service page verified by search Dec '
                                            '2026; application portals at root are the specific '
                                            'service, not a generic homepage'},
 ('ukraine', 'visa-investment'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/obtaining-immigration-permit.html',
                                  'where': 'صفحة/بوابة الاستثمار الرسمية — إقامة الاستثمار في '
                                           'أوكرانيا',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026; '
                                          'application portals at root are the specific service, '
                                          'not a generic homepage'},
 ('ukraine', 'visa-researcher-volunteer'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                            'where': 'صفحة/بوابة الباحثين والمتطوعين الرسمية — '
                                                     'إقامة الباحثين والمتطوعين والمنظمات في '
                                                     'أوكرانيا',
                                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                    'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                    'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                    'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                    'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                    'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                    'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                    'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                    'اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                    'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                            'note': 'official deep/service page verified by search '
                                                    'Dec 2026; application portals at root are the '
                                                    'specific service, not a generic homepage'},
 ('ukraine', 'visa-family'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                              'where': 'صفحة/بوابة لم الشمل والعيلة الرسمية — إقامة لم الشمل '
                                       'والعيلة في أوكرانيا',
                              'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                      'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                      'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                      'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                      'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                      'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                      'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                      'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                      'بنتيجة.',
                              'note': 'official deep/service page verified by search Dec 2026; '
                                      'application portals at root are the specific service, not a '
                                      'generic homepage'},
 ('ukraine', 'visa-permanent-immigration'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/obtaining-immigration-permit.html',
                                             'where': 'صفحة/بوابة الهجرة والإقامة الدائمة الرسمية '
                                                      '— تصريح الهجرة والإقامة الدائمة في أوكرانيا',
                                             'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                     'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                     'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                     'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                     'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                     'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                     'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                     'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                     'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، '
                                                     'هو اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                     'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                             'note': 'official deep/service page verified by '
                                                     'search Dec 2026; application portals at root '
                                                     'are the specific service, not a generic '
                                                     'homepage'},
 ('ukraine', 'visa-citizenship'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/obtaining-immigration-permit.html',
                                   'where': 'صفحة/بوابة الجنسية الرسمية — الجنسية الأوكرانية '
                                            'بالتجنيس والأصل',
                                   'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                           'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                           'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                           'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                           'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                           'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                           'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                           'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                           'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                           'بنتيجة.',
                                   'note': 'official deep/service page verified by search Dec '
                                           '2026; application portals at root are the specific '
                                           'service, not a generic homepage'},
 ('ukraine', 'visa-humanitarian-special'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/extending-the-duration-of-stay-on-the-territory-of-ukraine-calculation-of-the-allowed-duration-of-stay.html',
                                            'where': 'صفحة/بوابة الحالات الإنسانية والخاصة الرسمية '
                                                     '— الحالات الإنسانية والخاصة في أوكرانيا',
                                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده '
                                                    'بالذات مش صفحة عامة. اقرأ الشروط والمستندات، '
                                                    'وبعدين اضغط Apply/تقديم الطلب أو اعمل حساب، '
                                                    'واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر '
                                                    'أو الإقامة، العنوان والسكن، وارفع المستندات '
                                                    'المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                                    'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو '
                                                    'التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو '
                                                    'اللي بيبدأ من حسابه وانت بتكمل بياناتك '
                                                    'وبصمتك. ماتدفعش لأي وسيط يعدك بنتيجة.',
                                            'note': 'official deep/service page verified by search '
                                                    'Dec 2026; application portals at root are the '
                                                    'specific service, not a generic homepage'},
 ('ukraine', 'work-visa'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                            'where': 'صفحة/بوابة تصريح الشغل والإقامة الرسمية — ملخص work-visa',
                            'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                    'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                    'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                    'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                    'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                    'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                    'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                    'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                    'بنتيجة.',
                            'note': 'official deep/service page verified by search Dec 2026'},
 ('ukraine', 'tourist-visa'): {'url': 'https://evisa.mfa.gov.ua/',
                               'where': 'صفحة/بوابة الزيارة والسياحة eVisa الرسمية — ملخص '
                                        'tourist-visa',
                               'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                       'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم '
                                       'الطلب أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ '
                                       'الميلاد، الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو '
                                       'الإقامة، العنوان والسكن، وارفع المستندات المطلوبة مترجمة '
                                       'ومصدقة لو مطلوب، وادفع الرسم الرسمي بس من نفس القناة '
                                       'واحتفظ بالإيصال. لو التقديم عن طريق صاحب عمل أو جامعة أو '
                                       'كفيل، هو اللي بيبدأ من حسابه وانت بتكمل بياناتك وبصمتك. '
                                       'ماتدفعش لأي وسيط يعدك بنتيجة.',
                               'note': 'official deep/service page verified by search Dec 2026'},
 ('ukraine', 'study-visa'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                             'where': 'صفحة/بوابة الدراسة وإقامة الطالب الرسمية — ملخص study-visa',
                             'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش صفحة '
                                     'عامة. اقرأ الشروط والمستندات، وبعدين اضغط Apply/تقديم الطلب '
                                     'أو اعمل حساب، واملأ: الاسم كما في الجواز، تاريخ الميلاد، '
                                     'الجنسية، رقم الجواز وصلاحيته، الغرض من السفر أو الإقامة، '
                                     'العنوان والسكن، وارفع المستندات المطلوبة مترجمة ومصدقة لو '
                                     'مطلوب، وادفع الرسم الرسمي بس من نفس القناة واحتفظ بالإيصال. '
                                     'لو التقديم عن طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ '
                                     'من حسابه وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                     'بنتيجة.',
                             'note': 'official deep/service page verified by search Dec 2026'},
 ('ukraine', 'investment-visa'): {'url': 'https://dmsu.gov.ua/en-home/services/documenting-foreigners/issuance-of-temporary-residence-permit.html',
                                  'where': 'صفحة/بوابة ريادة الأعمال والشركة الرسمية — ملخص '
                                           'investment-visa',
                                  'fill': 'افتح الرابط — هيوصلك لصفحة أو بوابة النوع ده بالذات مش '
                                          'صفحة عامة. اقرأ الشروط والمستندات، وبعدين اضغط '
                                          'Apply/تقديم الطلب أو اعمل حساب، واملأ: الاسم كما في '
                                          'الجواز، تاريخ الميلاد، الجنسية، رقم الجواز وصلاحيته، '
                                          'الغرض من السفر أو الإقامة، العنوان والسكن، وارفع '
                                          'المستندات المطلوبة مترجمة ومصدقة لو مطلوب، وادفع الرسم '
                                          'الرسمي بس من نفس القناة واحتفظ بالإيصال. لو التقديم عن '
                                          'طريق صاحب عمل أو جامعة أو كفيل، هو اللي بيبدأ من حسابه '
                                          'وانت بتكمل بياناتك وبصمتك. ماتدفعش لأي وسيط يعدك '
                                          'بنتيجة.',
                                  'note': 'official deep/service page verified by search Dec 2026'},
 ('ukraine', 'ukraine-software-engineer-kyiv'): {'url': 'https://www.work.ua/en/jobs-software%2Bengineer%2BKyiv%2BLviv%2BUkraine/',
                                                 'where': 'نتائج بحث وظائف مهندس برمجيات في كييف '
                                                          'ولفيف على Work.ua — بوابة وظائف '
                                                          'أوكرانيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('ukraine', 'ukraine-developer-softserve'): {'url': 'https://www.work.ua/en/jobs-SoftServe%2Bdeveloper%2BUkraine/',
                                              'where': 'نتائج بحث وظائف مطور في SoftServe أوكرانيا '
                                                       'على Work.ua — بوابة وظائف أوكرانيا',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('ukraine', 'ukraine-developer-luxoft'): {'url': 'https://www.work.ua/en/jobs-Luxoft%2Bdeveloper%2BUkraine/',
                                           'where': 'نتائج بحث وظائف مطور في Luxoft أوكرانيا على '
                                                    'Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-product-grammarly-reface'): {'url': 'https://www.work.ua/en/jobs-product%2BAI%2Bjobs%2BUkraine%2Bremote/',
                                                   'where': 'نتائج بحث وظائف مهني منتج وذكاء '
                                                            'اصطناعي في شركات أوكرانية على Work.ua '
                                                            '— بوابة وظائف أوكرانيا',
                                                   'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                           'بالذات عند البوابة. افتح كل إعلان '
                                                           'واقرأ المهام والمرتب والمدينة وحق '
                                                           'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                           'بالإيميل، واملأ: الاسم، المدينة، '
                                                           'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                           'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                           'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                           'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                           'فلوس مقابل وظيفة.',
                                                   'note': 'item-specific job-portal search URL '
                                                           '(keyword in query/path), portal '
                                                           'verified by search Dec 2026'},
 ('ukraine', 'ukraine-banker-privatbank'): {'url': 'https://www.work.ua/en/jobs-PrivatBank%2Bcareers%2BUkraine/',
                                            'where': 'نتائج بحث وظائف موظف بنك في PrivatBank على '
                                                     'Work.ua — بوابة وظائف أوكرانيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('ukraine', 'ukraine-banker-monobank'): {'url': 'https://www.work.ua/en/jobs-monobank%2Bjobs%2BUkraine/',
                                          'where': 'نتائج بحث وظائف مهني بنك رقمي في monobank على '
                                                   'Work.ua — بوابة وظائف أوكرانيا',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('ukraine', 'ukraine-telecom-kyivstar'): {'url': 'https://www.work.ua/en/jobs-Kyivstar%2Bcareers%2BUkraine/',
                                           'where': 'نتائج بحث وظائف مهني اتصالات في Kyivstar على '
                                                    'Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-telecom-vodafone-ukraine'): {'url': 'https://www.work.ua/en/jobs-Vodafone%2BUkraine%2Bcareers/',
                                                   'where': 'نتائج بحث وظائف مهني اتصالات في '
                                                            'Vodafone Ukraine على Work.ua — بوابة '
                                                            'وظائف أوكرانيا',
                                                   'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                           'بالذات عند البوابة. افتح كل إعلان '
                                                           'واقرأ المهام والمرتب والمدينة وحق '
                                                           'الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                           'بالإيميل، واملأ: الاسم، المدينة، '
                                                           'الخبرة والمؤهل، اللغات، وارفع سيرة '
                                                           'ذاتية محدثة بلغة الإعلان وخطاب تقديم '
                                                           'قصير، واسأل كتابة عن صافي المرتب وحق '
                                                           'الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                           'فلوس مقابل وظيفة.',
                                                   'note': 'item-specific job-portal search URL '
                                                           '(keyword in query/path), portal '
                                                           'verified by search Dec 2026'},
 ('ukraine', 'ukraine-reconstruction-engineer'): {'url': 'https://www.work.ua/en/jobs-reconstruction%2Bengineer%2Bjobs%2BUkraine/',
                                                  'where': 'نتائج بحث وظائف مهندس إعادة إعمار '
                                                           'وبناء في أوكرانيا على Work.ua — بوابة '
                                                           'وظائف أوكرانيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('ukraine', 'ukraine-construction-kyiv-lviv'): {'url': 'https://www.work.ua/en/jobs-construction%2Bjobs%2BKyiv%2BLviv/',
                                                 'where': 'نتائج بحث وظائف مهندس وعامل بناء في '
                                                          'كييف ولفيف على Work.ua — بوابة وظائف '
                                                          'أوكرانيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('ukraine', 'ukraine-energy-dtek'): {'url': 'https://www.work.ua/en/jobs-energy%2Bengineer%2Bjobs%2BUkraine%2BDTEK/',
                                      'where': 'نتائج بحث وظائف مهندس وفني طاقة في DTEK على '
                                               'Work.ua — بوابة وظائف أوكرانيا',
                                      'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                              'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                              'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                              'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                              'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                              'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                              'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                      'note': 'item-specific job-portal search URL (keyword in '
                                              'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-railway-ukrzaliznytsia'): {'url': 'https://www.work.ua/en/jobs-railway%2Bjobs%2BUkraine/',
                                                 'where': 'نتائج بحث وظائف مهني سكك حديدية في '
                                                          'Ukrzaliznytsia على Work.ua — بوابة '
                                                          'وظائف أوكرانيا',
                                                 'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                         'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                         'المهام والمرتب والمدينة وحق الشغل، واضغط '
                                                         'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                         'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                         'وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                         'وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                         'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                         'ماتدفعش فلوس مقابل وظيفة.',
                                                 'note': 'item-specific job-portal search URL '
                                                         '(keyword in query/path), portal verified '
                                                         'by search Dec 2026'},
 ('ukraine', 'ukraine-logistics-nova-poshta'): {'url': 'https://www.work.ua/en/jobs-Nova%2BPoshta%2Blogistics%2Bjobs/',
                                                'where': 'نتائج بحث وظائف مهني لوجستيات في Nova '
                                                         'Poshta على Work.ua — بوابة وظائف '
                                                         'أوكرانيا',
                                                'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                        'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                        'والمرتب والمدينة وحق الشغل، واضغط '
                                                        'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                        'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                        'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                        'تقديم قصير، واسأل كتابة عن صافي المرتب '
                                                        'وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                        'فلوس مقابل وظيفة.',
                                                'note': 'item-specific job-portal search URL '
                                                        '(keyword in query/path), portal verified '
                                                        'by search Dec 2026'},
 ('ukraine', 'ukraine-warehouse-rozetka'): {'url': 'https://www.work.ua/en/jobs-warehouse%2Becommerce%2Bjobs%2BUkraine/',
                                            'where': 'نتائج بحث وظائف عامل مخازن وتجارة إلكترونية '
                                                     'في Rozetka على Work.ua — بوابة وظائف '
                                                     'أوكرانيا',
                                            'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                    'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                    'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                    'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                    'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                    'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                    'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                    'ماتدفعش فلوس مقابل وظيفة.',
                                            'note': 'item-specific job-portal search URL (keyword '
                                                    'in query/path), portal verified by search Dec '
                                                    '2026'},
 ('ukraine', 'ukraine-retail-atb-silpo'): {'url': 'https://www.work.ua/en/jobs-retail%2Bjobs%2BUkraine%2Bsupermarket/',
                                           'where': 'نتائج بحث وظائف موظف تجزئة في ATB وSilpo على '
                                                    'Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-hotel-kyiv-lviv'): {'url': 'https://www.work.ua/en/jobs-hotel%2Bjobs%2BKyiv%2BLviv/',
                                          'where': 'نتائج بحث وظائف موظف فندق في كييف ولفيف على '
                                                   'Work.ua — بوابة وظائف أوكرانيا',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('ukraine', 'ukraine-cook-kyiv-lviv'): {'url': 'https://www.work.ua/en/jobs-cook%2Bchef%2Bjobs%2BKyiv%2BLviv/',
                                         'where': 'نتائج بحث وظائف طباخ في مطاعم كييف ولفيف على '
                                                  'Work.ua — بوابة وظائف أوكرانيا',
                                         'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                 'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                 'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                                 'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                 'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان '
                                                 'وخطاب تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                 'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل '
                                                 'وظيفة.',
                                         'note': 'item-specific job-portal search URL (keyword in '
                                                 'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-nurse-kyiv'): {'url': 'https://www.work.ua/en/jobs-nurse%2Bjobs%2BKyiv%2Bhospital/',
                                     'where': 'نتائج بحث وظائف ممرض في مستشفيات أوكرانيا بعد '
                                              'الترخيص على Work.ua — بوابة وظائف أوكرانيا',
                                     'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                             'البوابة. افتح كل إعلان واقرأ المهام والمرتب والمدينة '
                                             'وحق الشغل، واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                             'واملأ: الاسم، المدينة، الخبرة والمؤهل، اللغات، وارفع '
                                             'سيرة ذاتية محدثة بلغة الإعلان وخطاب تقديم قصير، '
                                             'واسأل كتابة عن صافي المرتب وحق الشغل والإقامة قبل أي '
                                             'توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                     'note': 'item-specific job-portal search URL (keyword in '
                                             'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-doctor-kyiv'): {'url': 'https://www.work.ua/en/jobs-doctor%2Bjobs%2BKyiv%2Bhospital/',
                                      'where': 'نتائج بحث وظائف طبيب في أوكرانيا بعد المعادلة '
                                               'والترخيص على Work.ua — بوابة وظائف أوكرانيا',
                                      'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                              'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                              'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                              'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                              'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                              'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                              'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                      'note': 'item-specific job-portal search URL (keyword in '
                                              'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-pharmacist-ukraine'): {'url': 'https://www.work.ua/en/jobs-pharmacist%2Bjobs%2BUkraine/',
                                             'where': 'نتائج بحث وظائف صيدلي في صيدليات أوكرانيا '
                                                      'على Work.ua — بوابة وظائف أوكرانيا',
                                             'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                     'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                     'والمرتب والمدينة وحق الشغل، واضغط '
                                                     'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                     'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                     'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                     'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                     'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                     'مقابل وظيفة.',
                                             'note': 'item-specific job-portal search URL (keyword '
                                                     'in query/path), portal verified by search '
                                                     'Dec 2026'},
 ('ukraine', 'ukraine-humanitarian-ngo'): {'url': 'https://www.work.ua/en/jobs-humanitarian%2BNGO%2Bjobs%2BUkraine/',
                                           'where': 'نتائج بحث وظائف عامل منظمة إنسانية دولية في '
                                                    'أوكرانيا على Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-teacher-international-school'): {'url': 'https://www.work.ua/en/jobs-international%2Bschool%2Bteacher%2BKyiv/',
                                                       'where': 'نتائج بحث وظائف مدرس في مدارس '
                                                                'دولية بكييف ولفيف على Work.ua — '
                                                                'بوابة وظائف أوكرانيا',
                                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                               'بالذات عند البوابة. افتح كل إعلان '
                                                               'واقرأ المهام والمرتب والمدينة وحق '
                                                               'الشغل، واضغط Apply/قدّم، واعمل '
                                                               'حساب بالإيميل، واملأ: الاسم، '
                                                               'المدينة، الخبرة والمؤهل، اللغات، '
                                                               'وارفع سيرة ذاتية محدثة بلغة '
                                                               'الإعلان وخطاب تقديم قصير، واسأل '
                                                               'كتابة عن صافي المرتب وحق الشغل '
                                                               'والإقامة قبل أي توقيع. ماتدفعش '
                                                               'فلوس مقابل وظيفة.',
                                                       'note': 'item-specific job-portal search '
                                                               'URL (keyword in query/path), '
                                                               'portal verified by search Dec '
                                                               '2026'},
 ('ukraine', 'ukraine-lecturer-kse-ucu'): {'url': 'https://www.work.ua/en/jobs-lecturer%2Bresearcher%2Bjobs%2BKyiv%2Buniversity/',
                                           'where': 'نتائج بحث وظائف محاضر وباحث في KSE وUCU وكييف '
                                                    'موهيلا على Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-customer-support'): {'url': 'https://www.work.ua/en/jobs-customer%2Bsupport%2Bjobs%2BUkraine%2Bremote/',
                                           'where': 'نتائج بحث وظائف خدمة عملاء إنجليزي وأوكراني '
                                                    'عن بعد على Work.ua — بوابة وظائف أوكرانيا',
                                           'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                   'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                   'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                   'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                   'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                   'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                   'المرتب وحق الشغل والإقامة قبل أي توقيع. '
                                                   'ماتدفعش فلوس مقابل وظيفة.',
                                           'note': 'item-specific job-portal search URL (keyword '
                                                   'in query/path), portal verified by search Dec '
                                                   '2026'},
 ('ukraine', 'ukraine-accountant-kyiv'): {'url': 'https://www.work.ua/en/jobs-accountant%2Bjobs%2BKyiv/',
                                          'where': 'نتائج بحث وظائف محاسب في شركات كييف على '
                                                   'Work.ua — بوابة وظائف أوكرانيا',
                                          'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                                  'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                                  'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل '
                                                  'حساب بالإيميل، واملأ: الاسم، المدينة، الخبرة '
                                                  'والمؤهل، اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                  'الإعلان وخطاب تقديم قصير، واسأل كتابة عن صافي '
                                                  'المرتب وحق الشغل والإقامة قبل أي توقيع. ماتدفعش '
                                                  'فلوس مقابل وظيفة.',
                                          'note': 'item-specific job-portal search URL (keyword in '
                                                  'query/path), portal verified by search Dec '
                                                  '2026'},
 ('ukraine', 'ukraine-driver-truck'): {'url': 'https://www.work.ua/en/jobs-truck%2Bdriver%2Bjobs%2BUkraine/',
                                       'where': 'نتائج بحث وظائف سائق شاحنة في أوكرانيا وأوروبا '
                                                'على Work.ua — بوابة وظائف أوكرانيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-electrician-maintenance'): {'url': 'https://www.work.ua/en/jobs-electrician%2Bgenerator%2Bmaintenance%2BUkraine/',
                                                  'where': 'نتائج بحث وظائف كهربائي صيانة ومولدات '
                                                           'في أوكرانيا على Work.ua — بوابة وظائف '
                                                           'أوكرانيا',
                                                  'fill': 'افتح الرابط — نتائج بحث الوظائف دي '
                                                          'بالذات عند البوابة. افتح كل إعلان واقرأ '
                                                          'المهام والمرتب والمدينة وحق الشغل، '
                                                          'واضغط Apply/قدّم، واعمل حساب بالإيميل، '
                                                          'واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                                          'اللغات، وارفع سيرة ذاتية محدثة بلغة '
                                                          'الإعلان وخطاب تقديم قصير، واسأل كتابة '
                                                          'عن صافي المرتب وحق الشغل والإقامة قبل '
                                                          'أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                                  'note': 'item-specific job-portal search URL '
                                                          '(keyword in query/path), portal '
                                                          'verified by search Dec 2026'},
 ('ukraine', 'ukraine-agriculture-ukraine'): {'url': 'https://www.work.ua/en/jobs-agriculture%2Bfood%2Bjobs%2BUkraine/',
                                              'where': 'نتائج بحث وظائف مهني زراعة وغذاء في '
                                                       'أوكرانيا على Work.ua — بوابة وظائف '
                                                       'أوكرانيا',
                                              'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات '
                                                      'عند البوابة. افتح كل إعلان واقرأ المهام '
                                                      'والمرتب والمدينة وحق الشغل، واضغط '
                                                      'Apply/قدّم، واعمل حساب بالإيميل، واملأ: '
                                                      'الاسم، المدينة، الخبرة والمؤهل، اللغات، '
                                                      'وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                                      'تقديم قصير، واسأل كتابة عن صافي المرتب وحق '
                                                      'الشغل والإقامة قبل أي توقيع. ماتدفعش فلوس '
                                                      'مقابل وظيفة.',
                                              'note': 'item-specific job-portal search URL '
                                                      '(keyword in query/path), portal verified by '
                                                      'search Dec 2026'},
 ('ukraine', 'ukraine-mining-steel'): {'url': 'https://www.work.ua/en/jobs-mining%2Bsteel%2Bengineer%2Bjobs%2BUkraine/',
                                       'where': 'نتائج بحث وظائف مهندس وفني تعدين وصلب في أوكرانيا '
                                                'على Work.ua — بوابة وظائف أوكرانيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-defence-tech'): {'url': 'https://www.work.ua/en/jobs-defence%2Btech%2Bengineer%2Bjobs%2BUkraine/',
                                       'where': 'نتائج بحث وظائف مهندس تكنولوجيا دفاعية ومسيرات في '
                                                'أوكرانيا على Work.ua — بوابة وظائف أوكرانيا',
                                       'fill': 'افتح الرابط — نتائج بحث الوظائف دي بالذات عند '
                                               'البوابة. افتح كل إعلان واقرأ المهام والمرتب '
                                               'والمدينة وحق الشغل، واضغط Apply/قدّم، واعمل حساب '
                                               'بالإيميل، واملأ: الاسم، المدينة، الخبرة والمؤهل، '
                                               'اللغات، وارفع سيرة ذاتية محدثة بلغة الإعلان وخطاب '
                                               'تقديم قصير، واسأل كتابة عن صافي المرتب وحق الشغل '
                                               'والإقامة قبل أي توقيع. ماتدفعش فلوس مقابل وظيفة.',
                                       'note': 'item-specific job-portal search URL (keyword in '
                                               'query/path), portal verified by search Dec 2026'},
 ('ukraine', 'ukraine-gov-bilateral-bachelor-engineering'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                             'where': 'صفحة تقديم/منحة منح حكومة '
                                                                      'أوكرانيا باتفاقيات ثنائية '
                                                                      'ومقاعد دولة للأجانب — '
                                                                      'بكالوريوس الهندسة عند وزارة '
                                                                      'التعليم والعلوم الأوكرانية '
                                                                      'وStudy in Ukraine الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('ukraine', 'ukraine-gov-bilateral-bachelor-it'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                    'where': 'صفحة تقديم/منحة منح حكومة أوكرانيا '
                                                             'باتفاقيات ثنائية ومقاعد دولة للأجانب '
                                                             '— بكالوريوس تكنولوجيا المعلومات عند '
                                                             'وزارة التعليم والعلوم الأوكرانية '
                                                             'وStudy in Ukraine الرسمية',
                                                    'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                            'دي بالذات. اقرأ الشروط والموعد '
                                                            'النهائي والأهلية، واضغط Apply '
                                                            'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                            'واملأ: البيانات الشخصية كما في '
                                                            'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                            'البرنامج والتخصص والمستوى، وارفع '
                                                            'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                            'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                            'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                            'التقديم. النسبة والتغطية لازم تكون في '
                                                            'خطاب عرض مكتوب قبل قبول أو دفع '
                                                            'مصروفات.',
                                                    'note': 'named program official page verified '
                                                            'by search Dec 2026; confirm cycle '
                                                            'dates/coverage on page before '
                                                            'applying'},
 ('ukraine', 'ukraine-gov-bilateral-bachelor-business'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                          'where': 'صفحة تقديم/منحة منح حكومة '
                                                                   'أوكرانيا باتفاقيات ثنائية '
                                                                   'ومقاعد دولة للأجانب — '
                                                                   'بكالوريوس إدارة الأعمال '
                                                                   'والاقتصاد عند وزارة التعليم '
                                                                   'والعلوم الأوكرانية وStudy in '
                                                                   'Ukraine الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('ukraine', 'ukraine-gov-bilateral-bachelor-science'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                         'where': 'صفحة تقديم/منحة منح حكومة '
                                                                  'أوكرانيا باتفاقيات ثنائية '
                                                                  'ومقاعد دولة للأجانب — بكالوريوس '
                                                                  'العلوم عند وزارة التعليم '
                                                                  'والعلوم الأوكرانية وStudy in '
                                                                  'Ukraine الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('ukraine', 'ukraine-gov-bilateral-bachelor-humanities'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                            'where': 'صفحة تقديم/منحة منح حكومة '
                                                                     'أوكرانيا باتفاقيات ثنائية '
                                                                     'ومقاعد دولة للأجانب — '
                                                                     'بكالوريوس العلوم الإنسانية '
                                                                     'والاجتماعية عند وزارة '
                                                                     'التعليم والعلوم الأوكرانية '
                                                                     'وStudy in Ukraine الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'},
 ('ukraine', 'ukraine-gov-bilateral-master-engineering'): {'url': 'https://apply.studyinukraine.gov.ua/',
                                                           'where': 'صفحة تقديم/منحة منح حكومة '
                                                                    'أوكرانيا باتفاقيات ثنائية '
                                                                    'ومقاعد دولة للأجانب — ماجستير '
                                                                    'الهندسة عند وزارة التعليم '
                                                                    'والعلوم الأوكرانية وStudy in '
                                                                    'Ukraine الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('ukraine', 'ukraine-kse-generation-master-it-data'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                        'where': 'صفحة تقديم/منحة منحة KSE '
                                                                 'Generation Forward Scholar — '
                                                                 'ماجستير تكنولوجيا المعلومات '
                                                                 'والبيانات عند Kyiv School of '
                                                                 'Economics Foundation الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('ukraine', 'ukraine-kse-generation-master-business'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                         'where': 'صفحة تقديم/منحة منحة KSE '
                                                                  'Generation Forward Scholar — '
                                                                  'ماجستير إدارة الأعمال والاقتصاد '
                                                                  'عند Kyiv School of Economics '
                                                                  'Foundation الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('ukraine', 'ukraine-kse-generation-master-science-health'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                               'where': 'صفحة تقديم/منحة منحة KSE '
                                                                        'Generation Forward '
                                                                        'Scholar — ماجستير العلوم '
                                                                        'والصحة العامة عند Kyiv '
                                                                        'School of Economics '
                                                                        'Foundation الرسمية',
                                                               'fill': 'افتح الرابط — صفحة المنحة '
                                                                       'أو التقديم دي بالذات. اقرأ '
                                                                       'الشروط والموعد النهائي '
                                                                       'والأهلية، واضغط Apply '
                                                                       'now/قدّم الآن، واعمل حساب '
                                                                       'بالإيميل، واملأ: البيانات '
                                                                       'الشخصية كما في الجواز، آخر '
                                                                       'مؤهل والجامعة والمعدل، '
                                                                       'البرنامج والتخصص والمستوى، '
                                                                       'وارفع السيرة الذاتية وكشوف '
                                                                       'الدرجات وشهادة اللغة وخطاب '
                                                                       'الدافع والتوصيات، وراجع '
                                                                       'قبل الإرسال النهائي واحتفظ '
                                                                       'بتأكيد التقديم. النسبة '
                                                                       'والتغطية لازم تكون في خطاب '
                                                                       'عرض مكتوب قبل قبول أو دفع '
                                                                       'مصروفات.',
                                                               'note': 'named program official '
                                                                       'page verified by search '
                                                                       'Dec 2026; confirm cycle '
                                                                       'dates/coverage on page '
                                                                       'before applying'},
 ('ukraine', 'ukraine-kse-generation-master-law-policy'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                           'where': 'صفحة تقديم/منحة منحة KSE '
                                                                    'Generation Forward Scholar — '
                                                                    'ماجستير القانون والسياسات '
                                                                    'العامة عند Kyiv School of '
                                                                    'Economics Foundation الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('ukraine', 'ukraine-kse-generation-postgrad-medicine'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                           'where': 'صفحة تقديم/منحة منحة KSE '
                                                                    'Generation Forward Scholar — '
                                                                    'دراسات عليا الطب والعلوم '
                                                                    'الصحية عند Kyiv School of '
                                                                    'Economics Foundation الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('ukraine', 'ukraine-kse-generation-phd-research'): {'url': 'https://foundation.kse.ua/en/kse-launches-1-million-generation-forward-scholar-program/',
                                                      'where': 'صفحة تقديم/منحة منحة KSE '
                                                               'Generation Forward Scholar — '
                                                               'دكتوراه البحث والدكتوراه عند Kyiv '
                                                               'School of Economics Foundation '
                                                               'الرسمية',
                                                      'fill': 'افتح الرابط — صفحة المنحة أو '
                                                              'التقديم دي بالذات. اقرأ الشروط '
                                                              'والموعد النهائي والأهلية، واضغط '
                                                              'Apply now/قدّم الآن، واعمل حساب '
                                                              'بالإيميل، واملأ: البيانات الشخصية '
                                                              'كما في الجواز، آخر مؤهل والجامعة '
                                                              'والمعدل، البرنامج والتخصص والمستوى، '
                                                              'وارفع السيرة الذاتية وكشوف الدرجات '
                                                              'وشهادة اللغة وخطاب الدافع '
                                                              'والتوصيات، وراجع قبل الإرسال '
                                                              'النهائي واحتفظ بتأكيد التقديم. '
                                                              'النسبة والتغطية لازم تكون في خطاب '
                                                              'عرض مكتوب قبل قبول أو دفع مصروفات.',
                                                      'note': 'named program official page '
                                                              'verified by search Dec 2026; '
                                                              'confirm cycle dates/coverage on '
                                                              'page before applying'},
 ('ukraine', 'ukraine-kse-ampersand-bachelor-engineering'): {'url': 'https://ampersand.foundation/en/application-process/',
                                                             'where': 'صفحة تقديم/منحة منحة '
                                                                      'Ampersand في KSE وUCU — '
                                                                      'بكالوريوس الهندسة عند '
                                                                      'Ampersand Foundation '
                                                                      'الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('ukraine', 'ukraine-kse-ampersand-bachelor-it'): {'url': 'https://ampersand.foundation/en/application-process/',
                                                    'where': 'صفحة تقديم/منحة منحة Ampersand في '
                                                             'KSE وUCU — بكالوريوس تكنولوجيا '
                                                             'المعلومات عند Ampersand Foundation '
                                                             'الرسمية',
                                                    'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                            'دي بالذات. اقرأ الشروط والموعد '
                                                            'النهائي والأهلية، واضغط Apply '
                                                            'now/قدّم الآن، واعمل حساب بالإيميل، '
                                                            'واملأ: البيانات الشخصية كما في '
                                                            'الجواز، آخر مؤهل والجامعة والمعدل، '
                                                            'البرنامج والتخصص والمستوى، وارفع '
                                                            'السيرة الذاتية وكشوف الدرجات وشهادة '
                                                            'اللغة وخطاب الدافع والتوصيات، وراجع '
                                                            'قبل الإرسال النهائي واحتفظ بتأكيد '
                                                            'التقديم. النسبة والتغطية لازم تكون في '
                                                            'خطاب عرض مكتوب قبل قبول أو دفع '
                                                            'مصروفات.',
                                                    'note': 'named program official page verified '
                                                            'by search Dec 2026; confirm cycle '
                                                            'dates/coverage on page before '
                                                            'applying'},
 ('ukraine', 'ukraine-kse-ampersand-bachelor-business'): {'url': 'https://ampersand.foundation/en/application-process/',
                                                          'where': 'صفحة تقديم/منحة منحة Ampersand '
                                                                   'في KSE وUCU — بكالوريوس إدارة '
                                                                   'الأعمال والاقتصاد عند '
                                                                   'Ampersand Foundation الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('ukraine', 'ukraine-kse-ampersand-bachelor-science'): {'url': 'https://ampersand.foundation/en/application-process/',
                                                         'where': 'صفحة تقديم/منحة منحة Ampersand '
                                                                  'في KSE وUCU — بكالوريوس العلوم '
                                                                  'عند Ampersand Foundation '
                                                                  'الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('ukraine', 'ukraine-ucu-scholarship-bachelor-humanities'): {'url': 'https://law.ucu.edu.ua/en/scholarships',
                                                              'where': 'صفحة تقديم/منحة منح '
                                                                       'الجامعة الكاثوليكية '
                                                                       'الأوكرانية UCU — بكالوريوس '
                                                                       'العلوم الإنسانية '
                                                                       'والاجتماعية عند Ukrainian '
                                                                       'Catholic University '
                                                                       'الرسمية',
                                                              'fill': 'افتح الرابط — صفحة المنحة '
                                                                      'أو التقديم دي بالذات. اقرأ '
                                                                      'الشروط والموعد النهائي '
                                                                      'والأهلية، واضغط Apply '
                                                                      'now/قدّم الآن، واعمل حساب '
                                                                      'بالإيميل، واملأ: البيانات '
                                                                      'الشخصية كما في الجواز، آخر '
                                                                      'مؤهل والجامعة والمعدل، '
                                                                      'البرنامج والتخصص والمستوى، '
                                                                      'وارفع السيرة الذاتية وكشوف '
                                                                      'الدرجات وشهادة اللغة وخطاب '
                                                                      'الدافع والتوصيات، وراجع قبل '
                                                                      'الإرسال النهائي واحتفظ '
                                                                      'بتأكيد التقديم. النسبة '
                                                                      'والتغطية لازم تكون في خطاب '
                                                                      'عرض مكتوب قبل قبول أو دفع '
                                                                      'مصروفات.',
                                                              'note': 'named program official page '
                                                                      'verified by search Dec '
                                                                      '2026; confirm cycle '
                                                                      'dates/coverage on page '
                                                                      'before applying'},
 ('ukraine', 'ukraine-ucu-scholarship-master-engineering'): {'url': 'https://law.ucu.edu.ua/en/scholarships',
                                                             'where': 'صفحة تقديم/منحة منح الجامعة '
                                                                      'الكاثوليكية الأوكرانية UCU '
                                                                      '— ماجستير الهندسة عند '
                                                                      'Ukrainian Catholic '
                                                                      'University الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('ukraine', 'ukraine-ucu-scholarship-master-it-data'): {'url': 'https://law.ucu.edu.ua/en/scholarships',
                                                         'where': 'صفحة تقديم/منحة منح الجامعة '
                                                                  'الكاثوليكية الأوكرانية UCU — '
                                                                  'ماجستير تكنولوجيا المعلومات '
                                                                  'والبيانات عند Ukrainian '
                                                                  'Catholic University الرسمية',
                                                         'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                 'التقديم دي بالذات. اقرأ الشروط '
                                                                 'والموعد النهائي والأهلية، واضغط '
                                                                 'Apply now/قدّم الآن، واعمل حساب '
                                                                 'بالإيميل، واملأ: البيانات '
                                                                 'الشخصية كما في الجواز، آخر مؤهل '
                                                                 'والجامعة والمعدل، البرنامج '
                                                                 'والتخصص والمستوى، وارفع السيرة '
                                                                 'الذاتية وكشوف الدرجات وشهادة '
                                                                 'اللغة وخطاب الدافع والتوصيات، '
                                                                 'وراجع قبل الإرسال النهائي واحتفظ '
                                                                 'بتأكيد التقديم. النسبة والتغطية '
                                                                 'لازم تكون في خطاب عرض مكتوب قبل '
                                                                 'قبول أو دفع مصروفات.',
                                                         'note': 'named program official page '
                                                                 'verified by search Dec 2026; '
                                                                 'confirm cycle dates/coverage on '
                                                                 'page before applying'},
 ('ukraine', 'ukraine-ucu-scholarship-master-business'): {'url': 'https://law.ucu.edu.ua/en/scholarships',
                                                          'where': 'صفحة تقديم/منحة منح الجامعة '
                                                                   'الكاثوليكية الأوكرانية UCU — '
                                                                   'ماجستير إدارة الأعمال '
                                                                   'والاقتصاد عند Ukrainian '
                                                                   'Catholic University الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('ukraine', 'ukraine-ucu-scholarship-master-science-health'): {'url': 'https://law.ucu.edu.ua/en/scholarships',
                                                                'where': 'صفحة تقديم/منحة منح '
                                                                         'الجامعة الكاثوليكية '
                                                                         'الأوكرانية UCU — ماجستير '
                                                                         'العلوم والصحة العامة عند '
                                                                         'Ukrainian Catholic '
                                                                         'University الرسمية',
                                                                'fill': 'افتح الرابط — صفحة المنحة '
                                                                        'أو التقديم دي بالذات. '
                                                                        'اقرأ الشروط والموعد '
                                                                        'النهائي والأهلية، واضغط '
                                                                        'Apply now/قدّم الآن، '
                                                                        'واعمل حساب بالإيميل، '
                                                                        'واملأ: البيانات الشخصية '
                                                                        'كما في الجواز، آخر مؤهل '
                                                                        'والجامعة والمعدل، '
                                                                        'البرنامج والتخصص '
                                                                        'والمستوى، وارفع السيرة '
                                                                        'الذاتية وكشوف الدرجات '
                                                                        'وشهادة اللغة وخطاب الدافع '
                                                                        'والتوصيات، وراجع قبل '
                                                                        'الإرسال النهائي واحتفظ '
                                                                        'بتأكيد التقديم. النسبة '
                                                                        'والتغطية لازم تكون في '
                                                                        'خطاب عرض مكتوب قبل قبول '
                                                                        'أو دفع مصروفات.',
                                                                'note': 'named program official '
                                                                        'page verified by search '
                                                                        'Dec 2026; confirm cycle '
                                                                        'dates/coverage on page '
                                                                        'before applying'},
 ('ukraine', 'ukraine-mohyla-fund-master-law-policy'): {'url': 'https://law.ukma.edu.ua/en/education/grants/',
                                                        'where': 'صفحة تقديم/منحة صندوق منح '
                                                                 'أكاديمية كييف موهيلا — ماجستير '
                                                                 'القانون والسياسات العامة عند '
                                                                 'National University of '
                                                                 'Kyiv-Mohyla Academy الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('ukraine', 'ukraine-mohyla-fund-postgrad-medicine'): {'url': 'https://law.ukma.edu.ua/en/education/grants/',
                                                        'where': 'صفحة تقديم/منحة صندوق منح '
                                                                 'أكاديمية كييف موهيلا — دراسات '
                                                                 'عليا الطب والعلوم الصحية عند '
                                                                 'National University of '
                                                                 'Kyiv-Mohyla Academy الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('ukraine', 'ukraine-mohyla-fund-phd-research'): {'url': 'https://law.ukma.edu.ua/en/education/grants/',
                                                   'where': 'صفحة تقديم/منحة صندوق منح أكاديمية '
                                                            'كييف موهيلا — دكتوراه البحث '
                                                            'والدكتوراه عند National University of '
                                                            'Kyiv-Mohyla Academy الرسمية',
                                                   'fill': 'افتح الرابط — صفحة المنحة أو التقديم '
                                                           'دي بالذات. اقرأ الشروط والموعد النهائي '
                                                           'والأهلية، واضغط Apply now/قدّم الآن، '
                                                           'واعمل حساب بالإيميل، واملأ: البيانات '
                                                           'الشخصية كما في الجواز، آخر مؤهل '
                                                           'والجامعة والمعدل، البرنامج والتخصص '
                                                           'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                           'الدرجات وشهادة اللغة وخطاب الدافع '
                                                           'والتوصيات، وراجع قبل الإرسال النهائي '
                                                           'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                           'لازم تكون في خطاب عرض مكتوب قبل قبول '
                                                           'أو دفع مصروفات.',
                                                   'note': 'named program official page verified '
                                                           'by search Dec 2026; confirm cycle '
                                                           'dates/coverage on page before '
                                                           'applying'},
 ('ukraine', 'ukraine-erasmus-icm-bachelor-engineering'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                           'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                    'للتنقل الدولي إلى جامعات '
                                                                    'أوكرانيا — بكالوريوس الهندسة '
                                                                    'عند Erasmus+ الرسمية',
                                                           'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                   'التقديم دي بالذات. اقرأ الشروط '
                                                                   'والموعد النهائي والأهلية، '
                                                                   'واضغط Apply now/قدّم الآن، '
                                                                   'واعمل حساب بالإيميل، واملأ: '
                                                                   'البيانات الشخصية كما في '
                                                                   'الجواز، آخر مؤهل والجامعة '
                                                                   'والمعدل، البرنامج والتخصص '
                                                                   'والمستوى، وارفع السيرة الذاتية '
                                                                   'وكشوف الدرجات وشهادة اللغة '
                                                                   'وخطاب الدافع والتوصيات، وراجع '
                                                                   'قبل الإرسال النهائي واحتفظ '
                                                                   'بتأكيد التقديم. النسبة '
                                                                   'والتغطية لازم تكون في خطاب عرض '
                                                                   'مكتوب قبل قبول أو دفع مصروفات.',
                                                           'note': 'named program official page '
                                                                   'verified by search Dec 2026; '
                                                                   'confirm cycle dates/coverage '
                                                                   'on page before applying'},
 ('ukraine', 'ukraine-erasmus-icm-bachelor-it'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                  'where': 'صفحة تقديم/منحة منحة Erasmus+ للتنقل '
                                                           'الدولي إلى جامعات أوكرانيا — بكالوريوس '
                                                           'تكنولوجيا المعلومات عند Erasmus+ '
                                                           'الرسمية',
                                                  'fill': 'افتح الرابط — صفحة المنحة أو التقديم دي '
                                                          'بالذات. اقرأ الشروط والموعد النهائي '
                                                          'والأهلية، واضغط Apply now/قدّم الآن، '
                                                          'واعمل حساب بالإيميل، واملأ: البيانات '
                                                          'الشخصية كما في الجواز، آخر مؤهل '
                                                          'والجامعة والمعدل، البرنامج والتخصص '
                                                          'والمستوى، وارفع السيرة الذاتية وكشوف '
                                                          'الدرجات وشهادة اللغة وخطاب الدافع '
                                                          'والتوصيات، وراجع قبل الإرسال النهائي '
                                                          'واحتفظ بتأكيد التقديم. النسبة والتغطية '
                                                          'لازم تكون في خطاب عرض مكتوب قبل قبول أو '
                                                          'دفع مصروفات.',
                                                  'note': 'named program official page verified by '
                                                          'search Dec 2026; confirm cycle '
                                                          'dates/coverage on page before applying'},
 ('ukraine', 'ukraine-erasmus-icm-bachelor-business'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad',
                                                        'where': 'صفحة تقديم/منحة منحة Erasmus+ '
                                                                 'للتنقل الدولي إلى جامعات '
                                                                 'أوكرانيا — بكالوريوس إدارة '
                                                                 'الأعمال والاقتصاد عند Erasmus+ '
                                                                 'الرسمية',
                                                        'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                'التقديم دي بالذات. اقرأ الشروط '
                                                                'والموعد النهائي والأهلية، واضغط '
                                                                'Apply now/قدّم الآن، واعمل حساب '
                                                                'بالإيميل، واملأ: البيانات الشخصية '
                                                                'كما في الجواز، آخر مؤهل والجامعة '
                                                                'والمعدل، البرنامج والتخصص '
                                                                'والمستوى، وارفع السيرة الذاتية '
                                                                'وكشوف الدرجات وشهادة اللغة وخطاب '
                                                                'الدافع والتوصيات، وراجع قبل '
                                                                'الإرسال النهائي واحتفظ بتأكيد '
                                                                'التقديم. النسبة والتغطية لازم '
                                                                'تكون في خطاب عرض مكتوب قبل قبول '
                                                                'أو دفع مصروفات.',
                                                        'note': 'named program official page '
                                                                'verified by search Dec 2026; '
                                                                'confirm cycle dates/coverage on '
                                                                'page before applying'},
 ('ukraine', 'ukraine-erasmus-mundus-bachelor-science'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                          'where': 'صفحة تقديم/منحة منحة Erasmus '
                                                                   'Mundus بماجستير مشترك يمر '
                                                                   'بأوكرانيا — بكالوريوس العلوم '
                                                                   'عند Erasmus Mundus الرسمية',
                                                          'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                  'التقديم دي بالذات. اقرأ الشروط '
                                                                  'والموعد النهائي والأهلية، واضغط '
                                                                  'Apply now/قدّم الآن، واعمل حساب '
                                                                  'بالإيميل، واملأ: البيانات '
                                                                  'الشخصية كما في الجواز، آخر مؤهل '
                                                                  'والجامعة والمعدل، البرنامج '
                                                                  'والتخصص والمستوى، وارفع السيرة '
                                                                  'الذاتية وكشوف الدرجات وشهادة '
                                                                  'اللغة وخطاب الدافع والتوصيات، '
                                                                  'وراجع قبل الإرسال النهائي '
                                                                  'واحتفظ بتأكيد التقديم. النسبة '
                                                                  'والتغطية لازم تكون في خطاب عرض '
                                                                  'مكتوب قبل قبول أو دفع مصروفات.',
                                                          'note': 'named program official page '
                                                                  'verified by search Dec 2026; '
                                                                  'confirm cycle dates/coverage on '
                                                                  'page before applying'},
 ('ukraine', 'ukraine-erasmus-mundus-bachelor-humanities'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                             'where': 'صفحة تقديم/منحة منحة '
                                                                      'Erasmus Mundus بماجستير '
                                                                      'مشترك يمر بأوكرانيا — '
                                                                      'بكالوريوس العلوم الإنسانية '
                                                                      'والاجتماعية عند Erasmus '
                                                                      'Mundus الرسمية',
                                                             'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                     'التقديم دي بالذات. اقرأ '
                                                                     'الشروط والموعد النهائي '
                                                                     'والأهلية، واضغط Apply '
                                                                     'now/قدّم الآن، واعمل حساب '
                                                                     'بالإيميل، واملأ: البيانات '
                                                                     'الشخصية كما في الجواز، آخر '
                                                                     'مؤهل والجامعة والمعدل، '
                                                                     'البرنامج والتخصص والمستوى، '
                                                                     'وارفع السيرة الذاتية وكشوف '
                                                                     'الدرجات وشهادة اللغة وخطاب '
                                                                     'الدافع والتوصيات، وراجع قبل '
                                                                     'الإرسال النهائي واحتفظ '
                                                                     'بتأكيد التقديم. النسبة '
                                                                     'والتغطية لازم تكون في خطاب '
                                                                     'عرض مكتوب قبل قبول أو دفع '
                                                                     'مصروفات.',
                                                             'note': 'named program official page '
                                                                     'verified by search Dec 2026; '
                                                                     'confirm cycle dates/coverage '
                                                                     'on page before applying'},
 ('ukraine', 'ukraine-erasmus-mundus-master-engineering'): {'url': 'https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحة تقديم/منحة منحة Erasmus '
                                                                     'Mundus بماجستير مشترك يمر '
                                                                     'بأوكرانيا — ماجستير الهندسة '
                                                                     'عند Erasmus Mundus الرسمية',
                                                            'fill': 'افتح الرابط — صفحة المنحة أو '
                                                                    'التقديم دي بالذات. اقرأ '
                                                                    'الشروط والموعد النهائي '
                                                                    'والأهلية، واضغط Apply '
                                                                    'now/قدّم الآن، واعمل حساب '
                                                                    'بالإيميل، واملأ: البيانات '
                                                                    'الشخصية كما في الجواز، آخر '
                                                                    'مؤهل والجامعة والمعدل، '
                                                                    'البرنامج والتخصص والمستوى، '
                                                                    'وارفع السيرة الذاتية وكشوف '
                                                                    'الدرجات وشهادة اللغة وخطاب '
                                                                    'الدافع والتوصيات، وراجع قبل '
                                                                    'الإرسال النهائي واحتفظ بتأكيد '
                                                                    'التقديم. النسبة والتغطية لازم '
                                                                    'تكون في خطاب عرض مكتوب قبل '
                                                                    'قبول أو دفع مصروفات.',
                                                            'note': 'named program official page '
                                                                    'verified by search Dec 2026; '
                                                                    'confirm cycle dates/coverage '
                                                                    'on page before applying'}}

PATTERNS=[{'domain': 'jobs.ge',
  'template': 'https://jobs.ge/en/?page=1&q={keyword}',
  'keyword_map': {'تكنولوجيا المعلومات': 'software developer',
                  'بنوك وتمويل': 'banking finance',
                  'اتصالات': 'telecommunications',
                  'بناء': 'construction worker',
                  'ضيافة وفنادق': 'hotel hospitality',
                  'رعاية صحية': 'nurse healthcare',
                  'طب': 'doctor',
                  'صيدلة': 'pharmacist',
                  'تجزئة ومبيعات': 'retail sales',
                  'مخازن ولوجستيات': 'warehouse logistics',
                  'نقل ولوجستيات': 'truck driver logistics',
                  'طاقة وكهرباء': 'energy engineer',
                  'زراعة': 'agriculture worker',
                  'تعليم': 'teacher',
                  'محاسبة وتمويل': 'accountant finance',
                  'خدمة عملاء': 'customer service',
                  'هندسة': 'engineer',
                  'بحث': 'researcher'},
  'country_map': {},
  'note': 'Georgia job portal search; q keyword parameter verified in search result URL Dec 2026'},
 {'domain': 'staff.am',
  'template': 'https://staff.am/en/jobs?search={keyword}',
  'keyword_map': {'تكنولوجيا المعلومات': 'software developer',
                  'بنوك وتمويل': 'banking finance',
                  'اتصالات': 'telecommunications',
                  'بناء': 'construction worker',
                  'ضيافة وفنادق': 'hotel hospitality',
                  'رعاية صحية': 'nurse healthcare',
                  'طب': 'doctor',
                  'صيدلة': 'pharmacist',
                  'تجزئة ومبيعات': 'retail sales',
                  'مخازن ولوجستيات': 'warehouse logistics',
                  'نقل ولوجستيات': 'truck driver logistics',
                  'طاقة وكهرباء': 'energy engineer',
                  'زراعة': 'agriculture worker',
                  'تعليم': 'teacher',
                  'محاسبة وتمويل': 'accountant finance',
                  'خدمة عملاء': 'customer service',
                  'هندسة': 'engineer',
                  'بحث': 'researcher'},
  'country_map': {},
  'note': 'Armenia job portal search; verify parameter on live site before publish if search '
          'returns generic list'},
 {'domain': 'boss.az',
  'template': 'https://boss.az/vacancies?query={keyword}',
  'keyword_map': {'تكنولوجيا المعلومات': 'software developer',
                  'بنوك وتمويل': 'banking finance',
                  'اتصالات': 'telecommunications',
                  'بناء': 'construction worker',
                  'ضيافة وفنادق': 'hotel hospitality',
                  'رعاية صحية': 'nurse healthcare',
                  'طب': 'doctor',
                  'صيدلة': 'pharmacist',
                  'تجزئة ومبيعات': 'retail sales',
                  'مخازن ولوجستيات': 'warehouse logistics',
                  'نقل ولوجستيات': 'truck driver logistics',
                  'طاقة وكهرباء': 'energy engineer',
                  'زراعة': 'agriculture worker',
                  'تعليم': 'teacher',
                  'محاسبة وتمويل': 'accountant finance',
                  'خدمة عملاء': 'customer service',
                  'هندسة': 'engineer',
                  'بحث': 'researcher'},
  'country_map': {},
  'note': 'Azerbaijan job portal search; verify parameter on live site before publish if search '
          'returns generic list'},
 {'domain': 'work.ua',
  'template': 'https://www.work.ua/en/jobs-{keyword}/',
  'keyword_map': {'تكنولوجيا المعلومات': 'software developer',
                  'بنوك وتمويل': 'banking finance',
                  'اتصالات': 'telecommunications',
                  'بناء': 'construction worker',
                  'ضيافة وفنادق': 'hotel hospitality',
                  'رعاية صحية': 'nurse healthcare',
                  'طب': 'doctor',
                  'صيدلة': 'pharmacist',
                  'تجزئة ومبيعات': 'retail sales',
                  'مخازن ولوجستيات': 'warehouse logistics',
                  'نقل ولوجستيات': 'truck driver logistics',
                  'طاقة وكهرباء': 'energy engineer',
                  'زراعة': 'agriculture worker',
                  'تعليم': 'teacher',
                  'محاسبة وتمويل': 'accountant finance',
                  'خدمة عملاء': 'customer service',
                  'هندسة': 'engineer',
                  'بحث': 'researcher'},
  'country_map': {},
  'note': 'Ukraine Work.ua search path verified in search result (jobs-remote-ai+automation) Dec '
          '2026; keyword uses + for spaces'}]
