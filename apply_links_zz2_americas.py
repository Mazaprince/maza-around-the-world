# -*- coding: utf-8 -*-
"""إصلاح تدقيق الروابط — الأمريكتين + أوقيانوسيا (zz2 يفرز بعد كل الوحدات الحالية فيتجاوزها).
المدقق من bad.json: 506 صفحة. أصلًا محددة (خدمة/نموذج/صفحة نوع): 246. اتصلحت برابط رسمي أعمق/محدد: 225. باقية عامة بصراحة مع كلمة بحث بالضبط: 35. إضافي برازيل خارج bad.json (PEC/CAPES/CNPq/ProUni): 11.
التحقق 2026-12-11: بحث ويب + curl (200، أو 403 حظر بوت على دومين رسمي معروف، أو href من الصفحة الرسمية نفسها). ممنوع اختراع رابط.
"""
LINKS = {('argentina', 'argentina-job-01'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: desarrollador de '
                                             'software، افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-02'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: analista de datos، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-03'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ingeniero agrónomo، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-04'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ingeniero de petróleo y '
                                             'gas، افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-05'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ingeniero de minas، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-06'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: enfermero، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-07'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: profesor de inglés، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-08'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: turismo hotelería، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-09'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: chef، افتح العرض وقدم '
                                             'بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-10'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: construcción، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-11'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ingeniero civil، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-12'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: técnico electricista، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-13'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: logística almacén، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-14'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: conductor de camión، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-15'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ventas، افتح العرض وقدم '
                                             'بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-16'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: atención al cliente، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-17'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: contador، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-18'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: producción de alimentos، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-19'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: vitivinicultura، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-20'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: investigador، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-21'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: profesor universitario، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-22'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: periodista، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-23'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: diseñador UX، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-24'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: ciberseguridad، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-25'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: farmacéutico، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-26'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: cuidador de adultos '
                                             'mayores، افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-27'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: limpieza، افتح العرض '
                                             'وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-28'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: cosecha temporaria، افتح '
                                             'العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-29'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: operaciones '
                                             'aeroportuarias، افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-job-30'): {'fill': 'فلتر بـ Provincia ونوع المهنة Ocupación واختار: operaciones startup، '
                                             'افتح العرض وقدم بملفك بعد التسجيل برقم DNI',
                                     'note': 'مفيش باراميتر بحث عام بالكلمة — الفلترة من نفس الصفحة، والتسجيل محتاج '
                                             'DNI أرجنتيني',
                                     'url': 'https://portalempleo.gob.ar/OfertasLaborales',
                                     'where': 'صفحة عروض العمل الرسمية Portal Empleo الأرجنتين'},
 ('argentina', 'argentina-scholarship-18'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح '
                                                     'تفوق جامعة بيلجرانو»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                                     'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                             'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                     'الورق',
                                             'url': 'https://www.ub.edu.ar/departamento-de-becas',
                                             'where': 'قسم المنح الرسمي Departamento de Becas — جامعة بيلجرانو '
                                                      'الأرجنتين'},
 ('argentina', 'argentina-scholarship-26'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«فنون '
                                                     'جامعة الفنون الوطنية UNA»، اقرأ الدعوة الحالية والموعد النهائي، '
                                                     'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                             'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                     'الورق',
                                             'url': 'https://una.edu.ar/contenidos/becas-y-convocatorias_13844',
                                             'where': 'صفحة المنح والدعوات الرسمية Becas y Convocatorias — جامعة '
                                                      'الفنون UNA الأرجنتين'},
 ('argentina', 'immigration'): {'fill': 'اختار نوع الإقامة واتبع خطوات RADEX: حساب، مستندات مترجمة ومصدقة، رسم، وبصمات',
                                'note': 'دي صفحة الهجرة الرسمية — التقديم من RADEX',
                                'url': 'https://www.argentina.gob.ar/migraciones',
                                'where': 'صفحة الهجرة الرسمية Migraciones الأرجنتين'},
 ('argentina', 'visa-citizenship'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (الجنسية '
                                             'الأرجنتينية — سنتين إقامة بشروط مشددة ومتنازع عليها — المتطلبات '
                                             'والخطوات)، ارفع المستندات مترجمة ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                     'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                     'url': 'https://www.migraciones.gov.ar/radex/',
                                     'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-citizenship-investment'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة '
                                                        '(جنسية الأرجنتين بالاستثمار — مسار جديد متنازع عليه — '
                                                        'المتطلبات والخطوات)، ارفع المستندات مترجمة ومصدقة، ادفع '
                                                        'الرسم، واحجز موعد البصمات',
                                                'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                                'url': 'https://www.migraciones.gov.ar/radex/',
                                                'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-family'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (لم شمل الأسرة في '
                                        'الأرجنتين — المتطلبات والخطوات)، ارفع المستندات مترجمة ومصدقة، ادفع الرسم، '
                                        'واحجز موعد البصمات',
                                'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                'url': 'https://www.migraciones.gov.ar/radex/',
                                'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-investor'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (إقامة المستثمر في '
                                          'الأرجنتين بمشروع منتج — المتطلبات والخطوات)، ارفع المستندات مترجمة ومصدقة، '
                                          'ادفع الرسم، واحجز موعد البصمات',
                                  'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                  'url': 'https://www.migraciones.gov.ar/radex/',
                                  'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-mercosur'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (الإقامة المبسطة '
                                          'لمواطني ميركوسور في الأرجنتين — المتطلبات والخطوات)، ارفع المستندات مترجمة '
                                          'ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                  'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                  'url': 'https://www.migraciones.gov.ar/radex/',
                                  'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-permanent'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (الإقامة الدائمة '
                                           'في الأرجنتين بعد 3 سنين غالباً — المتطلبات والخطوات)، ارفع المستندات '
                                           'مترجمة ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                   'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                   'url': 'https://www.migraciones.gov.ar/radex/',
                                   'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-rentista-pensionado'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (إقامة '
                                                     'Rentista وPensionado في الأرجنتين — المتطلبات والخطوات)، ارفع '
                                                     'المستندات مترجمة ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                             'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                             'url': 'https://www.migraciones.gov.ar/radex/',
                                             'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-student'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (إقامة الطالب في '
                                         'الأرجنتين — جامعات حكومية ومصروفات بتتغير — المتطلبات والخطوات)، ارفع '
                                         'المستندات مترجمة ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                 'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                 'url': 'https://www.migraciones.gov.ar/radex/',
                                 'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-visitor'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (فيزا السياحة '
                                         'والزيارة للأرجنتين — 90 يوم — المتطلبات والخطوات)، ارفع المستندات مترجمة '
                                         'ومصدقة، ادفع الرسم، واحجز موعد البصمات',
                                 'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                 'url': 'https://www.migraciones.gov.ar/radex/',
                                 'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('argentina', 'visa-worker'): {'fill': 'اعمل حساب RADEX، اختار نوع الإقامة المطابق لعنوان الصفحة (إقامة العامل '
                                        'المهاجر في الأرجنتين — المتطلبات والخطوات)، ارفع المستندات مترجمة ومصدقة، '
                                        'ادفع الرسم، واحجز موعد البصمات',
                                'note': 'دي منصة التقديم نفسها — نوع الإقامة بيختار جواها',
                                'url': 'https://www.migraciones.gov.ar/radex/',
                                'where': 'منصة RADEX الرسمية — هجرة الأرجنتين Migraciones'},
 ('australia', 'australia-topup-queensland-international-excellence'): {'fill': 'من الصفحة دي اختار برنامج/منحة '
                                                                                'الدراسات العليا المطابق لـ«منح UQ '
                                                                                'International Excellence»، اقرأ '
                                                                                'الدعوة الحالية والموعد النهائي، وقدم '
                                                                                'أونلاين بالمستندات المطلوبة قبل '
                                                                                'الإغلاق',
                                                                        'note': 'تأكد من موعد الدعوة الحالية وشروط '
                                                                                'الجنسية على الصفحة قبل تجهيز الورق',
                                                                        'url': 'https://scholarships.uq.edu.au/scholarships',
                                                                        'where': 'محرك بحث المنح الرسمي Find a '
                                                                                 'Scholarship — جامعة كوينزلاند UQ'},
 ('australia', 'immigration'): {'fill': 'فلتر القائمة حسب الغرض (عمل/دراسة/عائلة/استثمار)، افتح صفحة نوع الفيزا وقدم '
                                        'من ImmiAccount',
                                'note': 'القائمة الرسمية بأنواع الفيز — اختار النوع من جواها',
                                'url': 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing',
                                'where': 'قائمة الفيز الرسمية Visa List — أستراليا'},
 ('australia', 'investment-visa'): {'fill': 'قدم إبداء اهتمام EOI واطلب ترشيح ولاية/إقليم، وبعد الدعوة قدم أونلاين من '
                                            'ImmiAccount بمستندات الأصول والاستثمار',
                                    'note': 'دي صفحة نوع الفيزا نفسه — الترشيح شرط قبل التقديم',
                                    'url': 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/business-innovation-and-investment-188',
                                    'where': 'صفحة فيزا الأعمال والاستثمار subclass 188 الرسمية — أستراليا'},
 ('australia', 'study-visa'): {'fill': 'هات تأكيد تسجيل CoE من مؤسسة معتمدة وتأمين OSHC، وقدم أونلاين من ImmiAccount '
                                       'قبل بداية الدراسة',
                               'note': 'دي صفحة نوع الفيزا نفسه — التقديم من ImmiAccount',
                               'url': 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500',
                               'where': 'صفحة فيزا الطالب Student subclass 500 الرسمية — أستراليا'},
 ('australia', 'tourist-visa'): {'fill': 'اختار مجرى الزائر المناسب، اعمل حساب ImmiAccount، املأ الطلب وارفع إثبات '
                                         'الفلوس والروابط ببلدك وادفع أونلاين',
                                 'note': 'دي صفحة نوع الفيزا نفسه — التقديم من ImmiAccount',
                                 'url': 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/visitor-600',
                                 'where': 'صفحة فيزا الزائر Visitor subclass 600 الرسمية — أستراليا'},
 ('australia', 'work-visa'): {'fill': 'لازم عرض عمل من صاحب شغل راعٍ معتمد، وبعد الترشيح قدم أونلاين من ImmiAccount '
                                      'وارفع المستندات والفحص الطبي',
                              'note': 'دي صفحة نوع الفيزا نفسه — التقديم من ImmiAccount',
                              'url': 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/skills-in-demand-visa-subclass-482',
                              'where': 'صفحة فيزا Skills in Demand subclass 482 الرسمية — أستراليا'},
 ('bolivia', 'bolivia-accountant-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                     'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: contador '
                                                     'وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                             'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                     'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                             'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                             'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                      'Trabajo)'},
 ('bolivia', 'bolivia-agriculture-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro '
                                                               'de Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك '
                                                               'بالضبط: ingeniero agrónomo وفلتر بالمدينة، وقدم على '
                                                               'الوظيفة المناسبة',
                                                       'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                               'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                       'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                       'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa '
                                                                'de Trabajo)'},
 ('bolivia', 'bolivia-airline-staff-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                        'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                        'aerolínea وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                                'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                        'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                         'Trabajo)'},
 ('bolivia', 'bolivia-banking-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                  'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: banca y '
                                                  'finanzas وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                          'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                  'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                          'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                          'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-chef-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de Buscadores '
                                               'de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: chef وفلتر بالمدينة، وقدم '
                                               'على الوظيفة المناسبة',
                                       'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف الرسمية '
                                               'هو الطريق، وماتدفعش لأي وسيط',
                                       'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                       'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-cides-research-1'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — دراسات '
                                                   'التنمية»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                   'الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-cides-research-2'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — علم '
                                                   'الاجتماع»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                   'الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-cides-research-3'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — الاقتصاد»، '
                                                   'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-cides-research-4'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — البيئة '
                                                   'والليثيوم»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                   'الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-cides-research-5'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — السياسات '
                                                   'العامة»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-cides-research-6'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                   'المنح/الدراسات العليا المطابقة لـ«منح بحث CIDES-UMSA — الدراسات '
                                                   'الحضرية»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                   'الإغلاق',
                                           'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                   'البحث بالضبط، وتأكد من الدعوة الحالية',
                                           'url': 'https://www.cides.edu.bo',
                                           'where': 'الموقع الرسمي CIDES-UMSA بوليفيا'},
 ('bolivia', 'bolivia-civil-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                         'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                         'ingeniero civil وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                                 'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                         'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                 'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                 'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                          'Trabajo)'},
 ('bolivia', 'bolivia-construction-worker-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro '
                                                              'de Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك '
                                                              'بالضبط: construcción وفلتر بالمدينة، وقدم على الوظيفة '
                                                              'المناسبة',
                                                      'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                              'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                      'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                      'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                               'Trabajo)'},
 ('bolivia', 'bolivia-customer-support-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                           'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                           'atención al cliente وفلتر بالمدينة، وقدم على الوظيفة '
                                                           'المناسبة',
                                                   'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                           'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                   'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                   'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                            'Trabajo)'},
 ('bolivia', 'bolivia-data-analyst-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                       'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                       'analista de datos وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                               'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                       'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                               'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                               'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                        'Trabajo)'},
 ('bolivia', 'bolivia-doctor-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de Buscadores '
                                                 'de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: médico وفلتر بالمدينة، '
                                                 'وقدم على الوظيفة المناسبة',
                                         'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                 'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                         'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                         'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-domestic-worker-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                          'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                          'trabajadora del hogar وفلتر بالمدينة، وقدم على الوظيفة '
                                                          'المناسبة',
                                                  'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                          'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                  'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                  'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                           'Trabajo)'},
 ('bolivia', 'bolivia-electrical-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro '
                                                              'de Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك '
                                                              'بالضبط: ingeniero eléctrico وفلتر بالمدينة، وقدم على '
                                                              'الوظيفة المناسبة',
                                                      'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                              'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                      'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                      'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                               'Trabajo)'},
 ('bolivia', 'bolivia-english-teacher-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                          'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                          'profesor de inglés وفلتر بالمدينة، وقدم على الوظيفة '
                                                          'المناسبة',
                                                  'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                          'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                  'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                  'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                           'Trabajo)'},
 ('bolivia', 'bolivia-gas-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                       'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                       'ingeniero petrolero وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                               'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                       'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                               'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                               'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                        'Trabajo)'},
 ('bolivia', 'bolivia-hotel-manager-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                        'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                        'gerente de hotel وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                                'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                        'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                         'Trabajo)'},
 ('bolivia', 'bolivia-lithium-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                           'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                           'litio وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                                   'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                           'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                   'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                   'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                            'Trabajo)'},
 ('bolivia', 'bolivia-logistics-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                    'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: logística '
                                                    'وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                            'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                    'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                            'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                            'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-mechanic-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                   'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: mecánico '
                                                   'وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                           'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                   'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                           'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                           'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-mining-engineer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                          'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                          'ingeniero de minas وفلتر بالمدينة، وقدم على الوظيفة '
                                                          'المناسبة',
                                                  'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                          'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                  'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                  'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                           'Trabajo)'},
 ('bolivia', 'bolivia-nurse-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de Buscadores '
                                                'de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: enfermera وفلتر '
                                                'بالمدينة، وقدم على الوظيفة المناسبة',
                                        'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                        'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                        'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-pharmacist-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                     'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                     'farmacéutico وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                             'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                     'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                             'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                             'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                      'Trabajo)'},
 ('bolivia', 'bolivia-researcher-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                     'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                     'investigador وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                             'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                     'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                             'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                             'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                      'Trabajo)'},
 ('bolivia', 'bolivia-sales-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de Buscadores '
                                                'de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: ventas وفلتر بالمدينة، '
                                                'وقدم على الوظيفة المناسبة',
                                        'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                        'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                        'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-school-teacher-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                         'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                         'profesor وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                                 'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                         'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                 'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                 'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                          'Trabajo)'},
 ('bolivia', 'bolivia-software-developer-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro '
                                                             'de Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك '
                                                             'بالضبط: desarrollador de software وفلتر بالمدينة، وقدم '
                                                             'على الوظيفة المناسبة',
                                                     'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                             'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                     'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                     'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                              'Trabajo)'},
 ('bolivia', 'bolivia-textile-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                  'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: industria '
                                                  'textil وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                          'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                  'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                          'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                          'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-tour-guide-uyuni'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                   'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: guía de '
                                                   'turismo وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                           'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                   'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                           'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                           'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'bolivia-truck-driver-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de '
                                                       'Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: '
                                                       'conductor de camión وفلتر بالمدينة، وقدم على الوظيفة المناسبة',
                                               'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                       'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                               'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                               'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                        'Trabajo)'},
 ('bolivia', 'bolivia-ucb-merit-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — إدارة الأعمال»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-ucb-merit-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — الهندسة»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-ucb-merit-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — القانون»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-ucb-merit-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — علم النفس»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-ucb-merit-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — الاتصالات»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-ucb-merit-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCB — الاقتصاد»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ucb.edu.bo/postgrado/',
                                      'where': 'صفحة الدراسات العليا الرسمية Postgrado — الجامعة الكاثوليكية UCB '
                                               'بوليفيا'},
 ('bolivia', 'bolivia-umss-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — الهندسة»، اقرأ الدعوة الحالية والموعد '
                                                  'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-umss-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — العلوم الزراعية»، اقرأ الدعوة الحالية '
                                                  'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-umss-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — الطب»، اقرأ الدعوة الحالية والموعد '
                                                  'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-umss-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — العلوم والتقنية»، اقرأ الدعوة الحالية '
                                                  'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-umss-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — الاقتصاد»، اقرأ الدعوة الحالية والموعد '
                                                  'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-umss-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                  'عليا جامعة سان سيمون UMSS — العمارة»، اقرأ الدعوة الحالية والموعد '
                                                  'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                          'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                  'الورق',
                                          'url': 'https://www.umss.edu.bo/becas/',
                                          'where': 'صفحة المنح الرسمية Becas — جامعة سان سيمون UMSS'},
 ('bolivia', 'bolivia-university-faculty-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro '
                                                             'de Buscadores de Empleo وسجل ببياناتك، واكتب مهنتك '
                                                             'بالضبط: docente universitario وفلتر بالمدينة، وقدم على '
                                                             'الوظيفة المناسبة',
                                                     'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة '
                                                             'التوظيف الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                                     'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                                     'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de '
                                                              'Trabajo)'},
 ('bolivia', 'bolivia-welder-bolivia'): {'fill': 'من قائمة الخدمات ادخل خدمة Bolsa de Trabajo / Registro de Buscadores '
                                                 'de Empleo وسجل ببياناتك، واكتب مهنتك بالضبط: soldador وفلتر '
                                                 'بالمدينة، وقدم على الوظيفة المناسبة',
                                         'note': 'مفيش بحث وظائف عام مفتوح برابط مفلتر — التسجيل في خدمة التوظيف '
                                                 'الرسمية هو الطريق، وماتدفعش لأي وسيط',
                                         'url': 'https://mintrabajo.gob.bo/index.php/lista-servicios-page/',
                                         'where': 'قائمة خدمات وزارة العمل البوليفية MTEPS (منها Bolsa de Trabajo)'},
 ('bolivia', 'immigration'): {'fill': 'افتح نوع الفيزا/الإقامة المناسب من القائمة وقدم عند أقرب قنصلية بوليفية '
                                      'بالمستندات والرسوم المعلنة',
                              'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                              'url': 'https://consulados.cancilleria.gob.bo/visas/',
                              'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا'},
 ('bolivia', 'visa-citizenship'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (الجنسية البوليفية — بوليفيا — '
                                           'المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند أقرب '
                                           'قنصلية بوليفية بالمستندات المطلوبة',
                                   'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                   'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                   'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-family'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (هدف محدد — أسرة — بوليفيا — المتطلبات '
                                      'والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند أقرب قنصلية بوليفية '
                                      'بالمستندات المطلوبة',
                              'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                              'url': 'https://consulados.cancilleria.gob.bo/visas/',
                              'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-humanitaria'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (الفيزا الإنسانية — بوليفيا — '
                                           'المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند أقرب '
                                           'قنصلية بوليفية بالمستندات المطلوبة',
                                   'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                   'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                   'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-multiple-business'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (الفيزا المتعددة للأعمال — '
                                                 'بوليفيا — المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، '
                                                 'وقدم عند أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                         'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                         'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                         'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-objeto-trabajo'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (هدف محدد — عمل Objeto '
                                              'Determinado — بوليفيا — المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط '
                                              'والرسوم، وقدم عند أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                      'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                      'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                      'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-objeto-transitorio'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (عمل مؤقت قصير — بوليفيا — '
                                                  'المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند '
                                                  'أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                          'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                          'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                          'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-residencia-permanente'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (الإقامة الدائمة — بوليفيا '
                                                     '— المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم '
                                                     'عند أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                             'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                             'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                             'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-residencia-temporal'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (الإقامة المؤقتة — بوليفيا — '
                                                   'المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند '
                                                   'أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                           'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                           'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                           'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-student'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (فيزا الطالب — بوليفيا — المتطلبات '
                                       'والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند أقرب قنصلية بوليفية '
                                       'بالمستندات المطلوبة',
                               'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                               'url': 'https://consulados.cancilleria.gob.bo/visas/',
                               'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-tourist'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (فيزا السياحة — بوليفيا — المتطلبات '
                                       'والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، وقدم عند أقرب قنصلية بوليفية '
                                       'بالمستندات المطلوبة',
                               'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                               'url': 'https://consulados.cancilleria.gob.bo/visas/',
                               'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('bolivia', 'visa-volunteer-exchange'): {'fill': 'افتح نوع الفيزا المطابق لعنوان الصفحة (التطوع والتبادل الأكاديمي — '
                                                  'بوليفيا — المتطلبات والخطوات) من قائمة الفيز، اقرأ الشروط والرسوم، '
                                                  'وقدم عند أقرب قنصلية بوليفية بالمستندات المطلوبة',
                                          'note': 'دي صفحة الفيز الرسمية بأنواعها — التقديم قنصلي',
                                          'url': 'https://consulados.cancilleria.gob.bo/visas/',
                                          'where': 'صفحة الفيز الرسمية — قنصليات بوليفيا Cancillería'},
 ('brazil', 'brazil-accountant-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                  'Profissional)، وفي Busca de emprego ابحث بكلمة: contador وفلتر '
                                                  'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                          'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                  'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                          'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                          'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-banking-fintech-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                       'Profissional)، وفي Busca de emprego ابحث بكلمة: fintech وفلتر '
                                                       'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                               'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                       'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                               'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                               'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                        'Brasil)'},
 ('brazil', 'brazil-capes-doctorate-stipend'): {'fill': 'منح CAPES بتتوزع على برامج الدراسات العليا نفسها: قدم أولًا '
                                                        'لقبول برنامج دكتوراه معتمد من CAPES، وبعد القبول اطلب المنحة '
                                                        'من إدارة البرنامج/عمادة الدراسات العليا في الجامعة',
                                                'note': 'CAPES ما بتختارش الطالب مباشرة — الجامعة/البرنامج هو اللي '
                                                        'يرشح ويختار',
                                                'url': 'https://www.gov.br/capes/pt-br/acesso-a-informacao/acoes-e-programas/bolsas/bolsas-no-pais/programa-de-demanda-social-ds',
                                                'where': 'صفحة برنامج Demanda Social الرسمية CAPES — منح ماجستير '
                                                         'ودكتوراه'},
 ('brazil', 'brazil-capes-masters-stipend'): {'fill': 'منح CAPES بتتوزع على برامج الدراسات العليا نفسها: قدم أولًا '
                                                      'لقبول برنامج ماجستير معتمد من CAPES، وبعد القبول اطلب المنحة من '
                                                      'إدارة البرنامج/عمادة الدراسات العليا في الجامعة',
                                              'note': 'CAPES ما بتختارش الطالب مباشرة — الجامعة/البرنامج هو اللي يرشح '
                                                      'ويختار',
                                              'url': 'https://www.gov.br/capes/pt-br/acesso-a-informacao/acoes-e-programas/bolsas/bolsas-no-pais/programa-de-demanda-social-ds',
                                              'where': 'صفحة برنامج Demanda Social الرسمية CAPES — منح ماجستير '
                                                       'ودكتوراه'},
 ('brazil', 'brazil-chef-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                            'Profissional)، وفي Busca de emprego ابحث بكلمة: chef وفلتر بالمدينة، '
                                            'وبعدين Candidate-se على الوظيفة المناسبة',
                                    'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب gov.br '
                                            'إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                    'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                    'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-civil-engineer-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                      'Profissional)، وفي Busca de emprego ابحث بكلمة: engenheiro '
                                                      'civil وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                              'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                      'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                              'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                              'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                       'Brasil)'},
 ('brazil', 'brazil-cnpq-doctorate-stipend'): {'fill': 'افتح جدول الأنواع واختار Doutorado GD، ومنح CNPq للدكتوراه '
                                                       'بتتوزع عبر برامج الدراسات العليا/الدعوات المؤسسية PIBPG: قدم '
                                                       'لقبول البرنامج أولًا واسأل إدارته عن حصة منح CNPq',
                                               'note': 'مفيش تقديم فردي مفتوح طول السنة — المنحة عبر البرنامج أو دعوة '
                                                       'مؤسسية',
                                               'url': 'https://www.gov.br/cnpq/pt-br/acesso-a-informacao/bolsas-e-auxilios/copy_of_modalidades/bolsas-modalidades',
                                               'where': 'صفحة أنواع منح CNPq الرسمية Modalidades — منها دكتوراه GD'},
 ('brazil', 'brazil-cnpq-masters-stipend'): {'fill': 'افتح جدول الأنواع واختار Mestrado GM، ومنح CNPq للماجستير بتتوزع '
                                                     'عبر برامج الدراسات العليا/الدعوات المؤسسية PIBPG: قدم لقبول '
                                                     'البرنامج أولًا واسأل إدارته عن حصة منح CNPq',
                                             'note': 'مفيش تقديم فردي مفتوح طول السنة — المنحة عبر البرنامج أو دعوة '
                                                     'مؤسسية',
                                             'url': 'https://www.gov.br/cnpq/pt-br/acesso-a-informacao/bolsas-e-auxilios/copy_of_modalidades/bolsas-modalidades',
                                             'where': 'صفحة أنواع منح CNPq الرسمية Modalidades — منها ماجستير GM'},
 ('brazil', 'brazil-cnpq-postdoc'): {'fill': 'افتح جدول الأنواع واختار Pós-Doutorado Júnior PDJ أو Sênior PDS، وقدم '
                                             'مقترحك في دعوة Bolsas no País الحالية على منصة CNPq مع مشرف/مؤسسة مضيفة '
                                             'في البرازيل',
                                     'note': 'التقديم في دعوات دورية بمقترح بحث — تابع دعوة السنة الحالية على موقع '
                                             'CNPq',
                                     'url': 'https://www.gov.br/cnpq/pt-br/acesso-a-informacao/bolsas-e-auxilios/copy_of_modalidades/bolsas-modalidades',
                                     'where': 'صفحة أنواع منح CNPq الرسمية Modalidades — منها ما بعد الدكتوراه '
                                              'PDJ/PDS'},
 ('brazil', 'brazil-construction-worker-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني '
                                                           '(Perfil Profissional)، وفي Busca de emprego ابحث بكلمة: '
                                                           'construção civil وفلتر بالمدينة، وبعدين Candidate-se على '
                                                           'الوظيفة المناسبة',
                                                   'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                           'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                                   'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                                   'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                            'Brasil)'},
 ('brazil', 'brazil-customer-support-arabic-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني '
                                                               '(Perfil Profissional)، وفي Busca de emprego ابحث '
                                                               'بكلمة: atendimento ao cliente árabe وفلتر بالمدينة، '
                                                               'وبعدين Candidate-se على الوظيفة المناسبة',
                                                       'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — '
                                                               'الدخول بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب '
                                                               'فلوس',
                                                       'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                                       'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br '
                                                                '(Emprega Brasil)'},
 ('brazil', 'brazil-data-scientist-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                      'Profissional)، وفي Busca de emprego ابحث بكلمة: cientista de '
                                                      'dados وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                              'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                      'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                              'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                              'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                       'Brasil)'},
 ('brazil', 'brazil-domestic-care-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                     'Profissional)، وفي Busca de emprego ابحث بكلمة: cuidador de '
                                                     'idosos وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                             'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                     'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                             'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                             'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                      'Brasil)'},
 ('brazil', 'brazil-electrical-engineer-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني '
                                                           '(Perfil Profissional)، وفي Busca de emprego ابحث بكلمة: '
                                                           'engenheiro elétrico وفلتر بالمدينة، وبعدين Candidate-se '
                                                           'على الوظيفة المناسبة',
                                                   'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                           'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                                   'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                                   'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                            'Brasil)'},
 ('brazil', 'brazil-electrician-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                   'Profissional)، وفي Busca de emprego ابحث بكلمة: eletricista وفلتر '
                                                   'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                           'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                   'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                           'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                           'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-faperj-rio-research'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح '
                                                    'FAPERJ البحثية في ريو دي جانيرو»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.faperj.br/?id=67.5.2',
                                            'where': 'صفحة منح ما بعد الدكتوراه والبحث الرسمية FAPERJ ريو دي جانيرو'},
 ('brazil', 'brazil-football-coach-brazil'): {'fill': 'دور في الموقع على Vagas / Trabalhe Conosco وابحث بكلمة: '
                                                      'treinador de futebol، وقدم بسيرتك وشهادات التدريب (CBF Academy)',
                                              'note': 'مفيش صفحة وظائف/تقديم مفتوحة مؤكدة على موقع CBF وقت التدقيق — '
                                                      'الرابط للموقع الرسمي وكلمة البحث بالضبط، وماتدفعش لأي وسيط',
                                              'url': 'https://www.cbf.com.br',
                                              'where': 'الموقع الرسمي لاتحاد الكرة البرازيلي CBF'},
 ('brazil', 'brazil-logistics-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                 'Profissional)، وفي Busca de emprego ابحث بكلمة: logística وفلتر '
                                                 'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                         'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                 'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                         'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                         'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-maritime-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                'Profissional)، وفي Busca de emprego ابحث بكلمة: marítimo وفلتر '
                                                'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                        'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                        'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                        'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-mechanic-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                'Profissional)، وفي Busca de emprego ابحث بكلمة: mecânico وفلتر '
                                                'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                        'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                        'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                        'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-pec-g-undergraduate'): {'fill': 'اقرأ إعلان الاختيار Call Notice والجدول الزمني وقائمة الدول '
                                                    'المشاركة، املأ التسجيل المسبق أونلاين في فترته، وقدم المستندات '
                                                    'لأقرب سفارة/قنصلية برازيلية',
                                            'note': 'التقديم مجاني وعن طريق السفارة/القنصلية البرازيلية — مفيش وسيط '
                                                    'مدفوع',
                                            'url': 'https://www.gov.br/mre/en/subjects/culture-and-education/educational-themes/study-opportunities-for-international-applicants/pec-g/pec-g-selection-process',
                                            'where': 'صفحة اختيار PEC-G الرسمية — الخارجية البرازيلية MRE'},
 ('brazil', 'brazil-pec-pg-doctorate'): {'fill': 'اقرأ إعلان PEC-PG وقائمة الجامعات/البرامج المعتمدة، تواصل مع برنامج '
                                                 'الدكتوراه PPG اللي عايزه واتبع خطوات التقديم في الإعلان قبل الموعد '
                                                 'النهائي',
                                         'note': 'منحة دكتوراه PEC-PG براتب شهري — التقديم مجاني، والاستفسار '
                                                 'conae@cnpq.br',
                                         'url': 'https://www.gov.br/mre/en/subjects/culture-and-education/educational-themes/study-opportunities-for-international-applicants/pec-pg-graduate/selection-process-2',
                                         'where': 'صفحة اختيار PEC-PG الرسمية — الخارجية البرازيلية MRE'},
 ('brazil', 'brazil-pec-pg-masters'): {'fill': 'اقرأ إعلان PEC-PG وقائمة الجامعات/البرامج المعتمدة، تواصل مع برنامج '
                                               'الدراسات العليا PPG اللي عايزه واتبع خطوات التقديم في الإعلان قبل '
                                               'الموعد النهائي',
                                       'note': 'منحة ماجستير PEC-PG براتب شهري — التقديم مجاني، والاستفسار '
                                               'conae@cnpq.br',
                                       'url': 'https://www.gov.br/mre/en/subjects/culture-and-education/educational-themes/study-opportunities-for-international-applicants/pec-pg-graduate/selection-process-2',
                                       'where': 'صفحة اختيار PEC-PG الرسمية — الخارجية البرازيلية MRE'},
 ('brazil', 'brazil-pec-pg-sandwich'): {'fill': 'اقرأ إعلان PEC-PG واتأكد من فئة الدكتوراه الساندويتش/البحث في الدورة '
                                                'الحالية، وتواصل مع البرنامج المضيف في البرازيل واتبع خطوات الإعلان',
                                        'note': 'تأكد إن فئة الساندويتش مفتوحة في دورة السنة دي على نفس الصفحة قبل '
                                                'تجهيز الورق',
                                        'url': 'https://www.gov.br/mre/en/subjects/culture-and-education/educational-themes/study-opportunities-for-international-applicants/pec-pg-graduate/selection-process-2',
                                        'where': 'صفحة اختيار PEC-PG الرسمية — الخارجية البرازيلية MRE'},
 ('brazil', 'brazil-pec-ple-portuguese'): {'fill': 'اقرأ إعلان اختيار PEC-PLE (سنة لغة برتغالية قبل البكالوريوس) '
                                                   'والجدول الزمني، املأ التسجيل المسبق أونلاين في فترته، وقدم '
                                                   'المستندات لأقرب سفارة/قنصلية برازيلية',
                                           'note': 'PEC-PLE للي محتاج شهادة Celpe-Bras قبل دخول PEC-G — التقديم مجاني '
                                                   'قنصليًا',
                                           'url': 'https://www.gov.br/mre/en/subjects/culture-and-education/educational-themes/study-opportunities-for-international-applicants/pec-g/pec-g-selection-process',
                                           'where': 'صفحة اختيار PEC-G/PEC-PLE الرسمية — الخارجية البرازيلية MRE'},
 ('brazil', 'brazil-pharma-biotech-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                      'Profissional)، وفي Busca de emprego ابحث بكلمة: farmacêutica '
                                                      'وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                              'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                      'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                              'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                              'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                       'Brasil)'},
 ('brazil', 'brazil-prouni-private'): {'fill': 'ادخل بحساب gov.br وCPF، املأ بياناتك، واختار لحد اختيارين '
                                               '(جامعة/تخصص/نوع منحة) حسب درجة ENEM، وتابع النتيجة والنداءات من نفس '
                                               'البوابة',
                                       'note': 'ProUni للبرازيليين خريجي الثانوية بدرجة ENEM أساسًا — التسجيل مجاني '
                                               'وفترته قصيرة كل ترم',
                                       'url': 'https://acessounico.mec.gov.br/prouni',
                                       'where': 'بوابة ProUni الرسمية — Portal Único de Acesso MEC'},
 ('brazil', 'brazil-sales-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                             'Profissional)، وفي Busca de emprego ابحث بكلمة: vendas وفلتر بالمدينة، '
                                             'وبعدين Candidate-se على الوظيفة المناسبة',
                                     'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب gov.br '
                                             'إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                     'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                     'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-software-developer-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني '
                                                          '(Perfil Profissional)، وفي Busca de emprego ابحث بكلمة: '
                                                          'desenvolvedor de software وفلتر بالمدينة، وبعدين '
                                                          'Candidate-se على الوظيفة المناسبة',
                                                  'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                          'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                                  'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                                  'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                           'Brasil)'},
 ('brazil', 'brazil-teacher-english-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                       'Profissional)، وفي Busca de emprego ابحث بكلمة: professor de '
                                                       'inglês وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة '
                                                       'المناسبة',
                                               'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول '
                                                       'بحساب gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                               'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                               'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega '
                                                        'Brasil)'},
 ('brazil', 'brazil-truck-driver-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                                    'Profissional)، وفي Busca de emprego ابحث بكلمة: motorista de '
                                                    'caminhão وفلتر بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                            'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب '
                                                    'gov.br إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                            'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                            'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'brazil-unicamp-graduate-funding'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق '
                                                         'لـ«تمويل دراسات عليا في UNICAMP»، اقرأ الدعوة الحالية '
                                                         'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                         'الإغلاق',
                                                 'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل '
                                                         'تجهيز الورق',
                                                 'url': 'https://prpg.unicamp.br/',
                                                 'where': 'عمادة الدراسات العليا الرسمية PRPG — جامعة UNICAMP '
                                                          'البرازيل'},
 ('brazil', 'brazil-welder-brazil'): {'fill': 'دوس Iniciar وادخل بحساب gov.br وCPF، كمل ملفك المهني (Perfil '
                                              'Profissional)، وفي Busca de emprego ابحث بكلمة: soldador وفلتر '
                                              'بالمدينة، وبعدين Candidate-se على الوظيفة المناسبة',
                                      'note': 'بصراحة: مفيش بحث عام مفتوح ولا رابط مفلتر بالمهنة — الدخول بحساب gov.br '
                                              'إجباري، والخدمة مجانية ومحدش يطلب فلوس',
                                      'url': 'https://www.gov.br/pt-br/servicos/buscar-emprego-no-sistema-nacional-de-emprego-sine',
                                      'where': 'خدمة Buscar Emprego no SINE الرسمية على gov.br (Emprega Brasil)'},
 ('brazil', 'immigration'): {'fill': 'اختار أساس الإقامة المناسب (عمل/عائلة/دراسة/استثمار) واتبع خطوات الطلب '
                                     'والمستندات من الصفحة',
                             'note': 'دي صفحة خدمة الإقامة الرسمية بأنواعها',
                             'url': 'https://www.gov.br/mj/pt-br/assuntos/seus-direitos/migracoes/autorizacao-de-residencia',
                             'where': 'صفحة تصريح الإقامة الرسمية Autorização de Residência — وزارة العدل البرازيل'},
 ('brazil', 'visa-family-vitem11'): {'fill': 'املأ نموذج الفيزا واختار نوعها المطابق لعنوان الصفحة (فيزا لم شمل الأسرة '
                                             'للبرازيل VITEM XI — المتطلبات والخطوات)، ارفع الصورة والمستندات، اطبع '
                                             'إيصال RER ووقعه، وقدمه مع جوازك لأقرب قنصلية برازيلية',
                                     'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه، والتسليم النهائي قنصلي',
                                     'url': 'https://formulario-mre.serpro.gov.br/',
                                     'where': 'نموذج طلب الفيزا الإلكتروني الرسمي MRE البرازيل'},
 ('brazil', 'visa-research-vitem1'): {'fill': 'املأ نموذج الفيزا واختار نوعها المطابق لعنوان الصفحة (فيزا البحث '
                                              'والتدريس للبرازيل VITEM I — المتطلبات والخطوات)، ارفع الصورة '
                                              'والمستندات، اطبع إيصال RER ووقعه، وقدمه مع جوازك لأقرب قنصلية برازيلية',
                                      'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه، والتسليم النهائي قنصلي',
                                      'url': 'https://formulario-mre.serpro.gov.br/',
                                      'where': 'نموذج طلب الفيزا الإلكتروني الرسمي MRE البرازيل'},
 ('brazil', 'visa-student-vitem4'): {'fill': 'املأ نموذج الفيزا واختار نوعها المطابق لعنوان الصفحة (فيزا الدراسة '
                                             'للبرازيل VITEM IV — المتطلبات والخطوات)، ارفع الصورة والمستندات، اطبع '
                                             'إيصال RER ووقعه، وقدمه مع جوازك لأقرب قنصلية برازيلية',
                                     'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه، والتسليم النهائي قنصلي',
                                     'url': 'https://formulario-mre.serpro.gov.br/',
                                     'where': 'نموذج طلب الفيزا الإلكتروني الرسمي MRE البرازيل'},
 ('brazil', 'visa-visit-vivis'): {'fill': 'املأ نموذج الفيزا واختار نوعها المطابق لعنوان الصفحة (فيزا الزيارة للبرازيل '
                                          'VIVIS — لحد 90 يوم — المتطلبات والخطوات)، ارفع الصورة والمستندات، اطبع '
                                          'إيصال RER ووقعه، وقدمه مع جوازك لأقرب قنصلية برازيلية',
                                  'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه، والتسليم النهائي قنصلي',
                                  'url': 'https://formulario-mre.serpro.gov.br/',
                                  'where': 'نموذج طلب الفيزا الإلكتروني الرسمي MRE البرازيل'},
 ('canada', 'immigration'): {'fill': 'اختار البرنامج المناسب (Express Entry/ترشيح مقاطعة/عائلة/دراسة) واعمل ملف وقدم '
                                     'أونلاين بالمستندات',
                             'note': 'دي بوابة الهجرة الرسمية ببرامجها — اختار البرنامج من جواها',
                             'url': 'https://www.canada.ca/en/services/immigration-citizenship.html',
                             'where': 'بوابة الهجرة والجنسية الرسمية IRCC كندا'},
 ('chile', 'chile-job-01'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero de minas وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-02'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero de minas وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-03'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero energía solar وفلتر بالمنطقة '
                                     'ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-04'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: desarrollador de software وفلتر بالمنطقة '
                                     'ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-05'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: analista de datos وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-06'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: enfermero وفلتر بالمنطقة ودوس Postular '
                                     'على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-07'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: profesor de inglés وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-08'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero agrónomo وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-09'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero agrónomo وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-10'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: vitivinicultura وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-11'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: turismo hotelería وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-12'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: hotelería وفلتر بالمنطقة ودوس Postular '
                                     'على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-13'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: chef وفلتر بالمنطقة ودوس Postular على '
                                     'العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-14'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: construcción وفلتر بالمنطقة ودوس Postular '
                                     'على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-15'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero civil وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-16'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: logística almacén وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-17'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: conductor de camión وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-18'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ventas وفلتر بالمنطقة ودوس Postular على '
                                     'العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-19'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: atención al cliente وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-20'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: contador وفلتر بالمنطقة ودوس Postular على '
                                     'العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-21'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: forestal وفلتر بالمنطقة ودوس Postular على '
                                     'العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-22'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: acuicultura salmón وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-23'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: investigador astronomía وفلتر بالمنطقة '
                                     'ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-24'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: profesor universitario وفلتر بالمنطقة '
                                     'ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-25'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ciberseguridad وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-26'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: farmacéutico وفلتر بالمنطقة ودوس Postular '
                                     'على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-27'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: cuidador de adultos mayores وفلتر '
                                     'بالمنطقة ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-28'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: limpieza وفلتر بالمنطقة ودوس Postular على '
                                     'العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-29'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: ingeniero de petróleo y gas وفلتر '
                                     'بالمنطقة ودوس Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-job-30'): {'fill': 'سجل وكمل ملفك 100%، وبعدين ابحث بكلمة: operaciones startup وفلتر بالمنطقة ودوس '
                                     'Postular على العرض المناسب',
                             'note': 'البحث الكامل محتاج تسجيل وملف مكتمل — خدمة حكومية مجانية',
                             'url': 'https://bne.gob.cl/buscar-empleo',
                             'where': 'صفحة بحث الوظائف الرسمية BNE تشيلي'},
 ('chile', 'chile-scholarship-01'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ANID الوطنية للدكتوراه في تشيلي»، اقرأ '
                                             'القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث '
                                             'وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منحة الدكتوراه الوطنية الرسمية ANID تشيلي'},
 ('chile', 'chile-scholarship-02'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ANID للماجستير الوطني»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-magister-nacional-ano-academico-2026/',
                                     'where': 'صفحة منحة الماجستير الوطنية الرسمية ANID تشيلي'},
 ('chile', 'chile-scholarship-05'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة USACH '
                                             'للتميز للأجانب — دكتوراه»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://postgrado.usach.cl/es',
                                     'where': 'بوابة الدراسات العليا الرسمية Postgrado — جامعة سانتياجو USACH'},
 ('chile', 'chile-scholarship-06'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح دكتوراه '
                                             'هندسة في جامعة تشيلي»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                             'بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://uchile.cl/postgrado',
                                     'where': 'صفحة الدراسات العليا الرسمية Postgrado — جامعة تشيلي'},
 ('chile', 'chile-scholarship-07'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح دراسات '
                                             'عليا علوم في جامعة تشيلي»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://uchile.cl/postgrado',
                                     'where': 'صفحة الدراسات العليا الرسمية Postgrado — جامعة تشيلي'},
 ('chile', 'chile-scholarship-11'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا تعدين وجيولوجيا في تشيلي»، '
                                             'اقرأ القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح '
                                             'البحث وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-12'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا طاقة وبيئة»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-13'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح دكتوراه '
                                             'جامعة كونثبثيون UdeC»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                             'بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://admision.udec.cl',
                                     'where': 'بوابة القبول الرسمية Admisión — جامعة كونثبثيون UdeC تشيلي'},
 ('chile', 'chile-scholarship-15'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دكتوراه علوم اجتماعية في تشيلي»، اقرأ '
                                             'القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث '
                                             'وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-16'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح دراسات '
                                             'عليا صحة عامة»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                             'بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://uchile.cl/postgrado',
                                     'where': 'صفحة الدراسات العليا الرسمية Postgrado — جامعة تشيلي'},
 ('chile', 'chile-scholarship-17'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا زراعة وغذاء»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-18'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا علوم بحرية واستزراع»، اقرأ '
                                             'القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث '
                                             'وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-19'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا ذكاء اصطناعي وبيانات»، اقرأ '
                                             'القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث '
                                             'وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-20'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا أمن سيبراني»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-21'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح تفوق جامعة '
                                             'أدولفو إيبانيز UAI»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                             'بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://www.uai.cl/admision/becas-y-aranceles/becas',
                                     'where': 'صفحة منح القبول الرسمية Becas — جامعة أدولفو إيبانيز UAI تشيلي'},
 ('chile', 'chile-scholarship-23'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح تفوق '
                                             'بكالوريوس في جامعات تشيلي الخاصة»، اقرأ الدعوة الحالية والموعد النهائي، '
                                             'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://www.uai.cl/admision/becas-y-aranceles/becas',
                                     'where': 'صفحة منح القبول الرسمية Becas — جامعة أدولفو إيبانيز UAI تشيلي'},
 ('chile', 'chile-scholarship-25'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح بحث ANID لمشاريع وباحثين»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'chile-scholarship-26'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ANID لما بعد الدكتوراه»، اقرأ القواعد '
                                             'Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح البحث وخطابات '
                                             'التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/concurso-fondecyt-de-postdoctorado-2027/',
                                     'where': 'صفحة مسابقة Fondecyt لما بعد الدكتوراه الرسمية ANID تشيلي'},
 ('chile', 'chile-scholarship-29'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح دكتوراه '
                                             'جامعة أوسترال تشيلي UACh»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://www.uach.cl/postgrado/principal',
                                     'where': 'صفحة الدراسات العليا الرسمية Postgrado — جامعة أوسترال UACh تشيلي'},
 ('chile', 'chile-scholarship-30'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منح دراسات عليا غابات وبيئة جنوب تشيلي»، '
                                             'اقرأ القواعد Bases والموعد النهائي، وقدم أونلاين من نظام ANID بمقترح '
                                             'البحث وخطابات التوصية قبل الإغلاق',
                                     'note': 'الأجانب يقدروا يقدموا لمنح ANID الوطنية — تأكد من شروط الجنسية وموعد '
                                             'الدورة الحالية على الصفحة',
                                     'url': 'https://anid.cl/concursos/beca-de-doctorado-nacional-ano-academico-2026/',
                                     'where': 'صفحة منح الدراسات العليا الرسمية ANID تشيلي (دكتوراه/ماجستير وطني)'},
 ('chile', 'immigration'): {'fill': 'اختار نوع الإقامة المؤقتة/الدائمة وقدم من بوابة الإجراءات '
                                    'tramites.serviciomigraciones.cl بالمستندات المترجمة',
                            'note': 'دي جهة الهجرة الرسمية — التقديم من بوابة إجراءاتها',
                            'url': 'https://serviciomigraciones.cl/',
                            'where': 'خدمة الهجرة الوطنية الرسمية Servicio de Migraciones تشيلي'},
 ('chile', 'visa-citizenship'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان '
                                         'الصفحة (الجنسية التشيلية بعد 5 سنين إقامة — المتطلبات والخطوات)، ارفع '
                                         'المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                                 'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                                 'url': 'https://tramites.serviciomigraciones.cl/',
                                 'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-family'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                    '(إقامة لم شمل الأسرة في تشيلي — المتطلبات والخطوات)، ارفع المستندات مترجمة '
                                    'للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                            'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                            'url': 'https://tramites.serviciomigraciones.cl/',
                            'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-humanitarian'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان '
                                          'الصفحة (الإقامة الإنسانية في تشيلي — حالات خاصة بشروط صارمة — المتطلبات '
                                          'والخطوات)، ارفع المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، '
                                          'وتابع الطلب من حسابك',
                                  'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                                  'url': 'https://tramites.serviciomigraciones.cl/',
                                  'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-investor'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                      '(إقامة المستثمر في تشيلي — مفيش فيزا ذهبية — المتطلبات والخطوات)، ارفع '
                                      'المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                              'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                              'url': 'https://tramites.serviciomigraciones.cl/',
                              'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-permanent'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                       '(الإقامة الدائمة في تشيلي Residencia Definitiva — المتطلبات والخطوات)، ارفع '
                                       'المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                               'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                               'url': 'https://tramites.serviciomigraciones.cl/',
                               'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-rentista-retiree'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان '
                                              'الصفحة (إقامة الدخل والمعاش في تشيلي Rentista وJubilado — المتطلبات '
                                              'والخطوات)، ارفع المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، '
                                              'وتابع الطلب من حسابك',
                                      'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                                      'url': 'https://tramites.serviciomigraciones.cl/',
                                      'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-seasonal-worker'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان '
                                             'الصفحة (إقامة العامل الموسمي في تشيلي — المتطلبات والخطوات)، ارفع '
                                             'المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من '
                                             'حسابك',
                                     'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                                     'url': 'https://tramites.serviciomigraciones.cl/',
                                     'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-startup'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                     '(Start-Up Chile والإقامة للمؤسسين — المتطلبات والخطوات)، ارفع المستندات مترجمة '
                                     'للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                             'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                             'url': 'https://tramites.serviciomigraciones.cl/',
                             'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-student'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                     '(إقامة الطالب في تشيلي — تقديم أونلاين من بره — المتطلبات والخطوات)، ارفع '
                                     'المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                             'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                             'url': 'https://tramites.serviciomigraciones.cl/',
                             'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-visitor'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                     '(دخول الزائر لتشيلي — 90 يوم ومفيش تحويل لإقامة من جوه غالباً — المتطلبات '
                                     'والخطوات)، ارفع المستندات مترجمة للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع '
                                     'الطلب من حسابك',
                             'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                             'url': 'https://tramites.serviciomigraciones.cl/',
                             'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('chile', 'visa-worker'): {'fill': 'اعمل حساب في بوابة الإجراءات، اختار نوع الإقامة/التصريح المطابق لعنوان الصفحة '
                                    '(الإقامة المؤقتة للشغل في تشيلي — المتطلبات والخطوات)، ارفع المستندات مترجمة '
                                    'للإسبانية ومصدقة، ادفع الرسم أونلاين، وتابع الطلب من حسابك',
                            'note': 'دي بوابة التقديم نفسها — اختيار نوع الإقامة بيتم جواها',
                            'url': 'https://tramites.serviciomigraciones.cl/',
                            'where': 'بوابة إجراءات Servicio de Migraciones تشيلي'},
 ('colombia', 'colombia-accountant-bogota'): {'fill': 'اكتب كلمة البحث: contador ودوس Enter، اختار المحافظة من '
                                                      'الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                      'personas.serviciodeempleo.gov.co',
                                              'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                              'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                              'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-agronomist-coffee-region'): {'fill': 'اكتب كلمة البحث: ingeniero agrónomo ودوس Enter، اختار '
                                                             'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك '
                                                             'على personas.serviciodeempleo.gov.co',
                                                     'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                     'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                     'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                              'كولومبيا'},
 ('colombia', 'colombia-antioquia-doctoral-funding'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق '
                                                               'لـ«تمويل دكتوراه Universidad de Antioquia»، اقرأ '
                                                               'الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                                               'بالمستندات المطلوبة قبل الإغلاق',
                                                       'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة '
                                                               'قبل تجهيز الورق',
                                                       'url': 'https://www.udea.edu.co/wps/portal/udea/web/inicio/estudiar-udea/quiero-estudiar-udea/posgrado',
                                                       'where': 'صفحة الدراسات العليا الرسمية Posgrado — جامعة '
                                                                'أنتيوكيا UdeA كولومبيا'},
 ('colombia', 'colombia-call-center-bilingual-bogota'): {'fill': 'اكتب كلمة البحث: call center ودوس Enter، اختار '
                                                                 'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل '
                                                                 'سيرتك على personas.serviciodeempleo.gov.co',
                                                         'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                         'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                         'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                                  'كولومبيا'},
 ('colombia', 'colombia-chef-cartagena'): {'fill': 'اكتب كلمة البحث: chef ودوس Enter، اختار المحافظة من الفلاتر، افتح '
                                                   'الوظيفة وقدم بعد تسجيل سيرتك على personas.serviciodeempleo.gov.co',
                                           'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                           'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                           'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-civil-engineer-bogota'): {'fill': 'اكتب كلمة البحث: ingeniero civil ودوس Enter، اختار المحافظة '
                                                          'من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                          'personas.serviciodeempleo.gov.co',
                                                  'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                  'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                  'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-civil-service-cnsc'): {'fill': 'سجل حساب SIMO، ابحث عن المسابقة/الوظيفة بكلمة: concurso empleo '
                                                       'público، وادفع رسم المشاركة وقدم قبل إغلاق المسابقة',
                                               'note': 'دي منصة التقديم نفسها للوظائف الحكومية — كل مسابقة ليها موعد '
                                                       'إغلاق',
                                               'url': 'https://simo.cnsc.gov.co/',
                                               'where': 'منصة SIMO الرسمية — مسابقات الوظائف الحكومية CNSC كولومبيا'},
 ('colombia', 'colombia-coffee-quality-specialist'): {'fill': 'اكتب كلمة البحث: café ودوس Enter، اختار المحافظة من '
                                                              'الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                              'personas.serviciodeempleo.gov.co',
                                                      'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                      'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                      'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                               'كولومبيا'},
 ('colombia', 'colombia-coffee-research-fellowship'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                               'المنح/الدراسات العليا المطابقة لـ«زمالات بحث قهوة '
                                                               'Cenicafé»، واقرأ الدعوة الحالية وقدم بالمستندات '
                                                               'المطلوبة قبل الإغلاق',
                                                       'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع '
                                                               'الرسمي وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                                       'url': 'https://www.cenicafe.org/',
                                                       'where': 'الموقع الرسمي لمركز أبحاث القهوة Cenicafé كولومبيا'},
 ('colombia', 'colombia-construction-worker-bogota'): {'fill': 'اكتب كلمة البحث: construcción ودوس Enter، اختار '
                                                               'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك '
                                                               'على personas.serviciodeempleo.gov.co',
                                                       'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                       'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                       'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                                'كولومبيا'},
 ('colombia', 'colombia-data-analyst-bogota'): {'fill': 'اكتب كلمة البحث: analista de datos ودوس Enter، اختار المحافظة '
                                                        'من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                        'personas.serviciodeempleo.gov.co',
                                                'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-doctor-medellin'): {'fill': 'اكتب كلمة البحث: médico ودوس Enter، اختار المحافظة من الفلاتر، '
                                                    'افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                    'personas.serviciodeempleo.gov.co',
                                            'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                            'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                            'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-electrical-engineer-cali'): {'fill': 'اكتب كلمة البحث: ingeniero eléctrico ودوس Enter، اختار '
                                                             'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك '
                                                             'على personas.serviciodeempleo.gov.co',
                                                     'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                     'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                     'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                              'كولومبيا'},
 ('colombia', 'colombia-electrician-medellin'): {'fill': 'اكتب كلمة البحث: electricista ودوس Enter، اختار المحافظة من '
                                                         'الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                         'personas.serviciodeempleo.gov.co',
                                                 'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                 'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                 'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-english-teacher-bogota'): {'fill': 'اكتب كلمة البحث: profesor de inglés ودوس Enter، اختار '
                                                           'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                           'personas.serviciodeempleo.gov.co',
                                                   'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                   'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                   'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                            'كولومبيا'},
 ('colombia', 'colombia-environmental-engineer-amazon'): {'fill': 'اكتب كلمة البحث: ingeniero ambiental ودوس Enter، '
                                                                  'اختار المحافظة من الفلاتر، افتح الوظيفة وقدم بعد '
                                                                  'تسجيل سيرتك على personas.serviciodeempleo.gov.co',
                                                          'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                          'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                          'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                                   'كولومبيا'},
 ('colombia', 'colombia-erasmus-mundus-colombia-partner'): {'fill': 'افتح صفحة المنحة المطابقة لـ«Erasmus Mundus '
                                                                    'بشركاء كولومبيين — تمويل كامل»، اقرأ شروط الجنسية '
                                                                    'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة '
                                                                    'قبل الإغلاق',
                                                            'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على '
                                                                    'الصفحة قبل تجهيز الورق',
                                                            'url': 'https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters',
                                                            'where': 'صفحة Erasmus Mundus Joint Masters الرسمية — '
                                                                     'الاتحاد الأوروبي'},
 ('colombia', 'colombia-externado-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق '
                                                          'لـ«منح Universidad Externado de Colombia»، اقرأ الدعوة '
                                                          'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة '
                                                          'قبل الإغلاق',
                                                  'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل '
                                                          'تجهيز الورق',
                                                  'url': 'https://www.uexternado.edu.co/admision-posgrado/',
                                                  'where': 'صفحة قبول الدراسات العليا الرسمية Admisión Posgrado — '
                                                           'جامعة Externado كولومبيا'},
 ('colombia', 'colombia-hotel-reception-san-andres'): {'fill': 'اكتب كلمة البحث: hotel ودوس Enter، اختار المحافظة من '
                                                               'الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                               'personas.serviciodeempleo.gov.co',
                                                       'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                       'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                       'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                                'كولومبيا'},
 ('colombia', 'colombia-humboldt-biodiversity-fellowship'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح '
                                                                     'صفحة المنح/الدراسات العليا المطابقة لـ«زمالات '
                                                                     'Instituto Humboldt للتنوع الحيوي»، واقرأ الدعوة '
                                                                     'الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                                             'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط '
                                                                     'للموقع الرسمي وكلمة البحث بالضبط، وتأكد من '
                                                                     'الدعوة الحالية',
                                                             'url': 'https://www.humboldt.org.co',
                                                             'where': 'الموقع الرسمي لمعهد Humboldt كولومبيا'},
 ('colombia', 'colombia-icetex-agriculture-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة لزراعة '
                                                               'وغذاء»، اقرأ شروط الجنسية والموعد النهائي، وقدم '
                                                               'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                       'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة '
                                                               'قبل تجهيز الورق',
                                                       'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                       'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-business-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة لماجستير '
                                                            'إدارة»، اقرأ شروط الجنسية والموعد النهائي، وقدم أونلاين '
                                                            'بالمستندات المطلوبة قبل الإغلاق',
                                                    'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة قبل '
                                                            'تجهيز الورق',
                                                    'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                    'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-education-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة لماجستير '
                                                             'التعليم»، اقرأ شروط الجنسية والموعد النهائي، وقدم '
                                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                     'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة قبل '
                                                             'تجهيز الورق',
                                                     'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                     'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-engineering-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة '
                                                               'لماجستير الهندسة»، اقرأ شروط الجنسية والموعد النهائي، '
                                                               'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                       'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة '
                                                               'قبل تجهيز الورق',
                                                       'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                       'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-environment-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة لبيئة '
                                                               'ومناخ»، اقرأ شروط الجنسية والموعد النهائي، وقدم '
                                                               'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                       'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة '
                                                               'قبل تجهيز الورق',
                                                       'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                       'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-health-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة لماجستير '
                                                          'الصحة»، اقرأ شروط الجنسية والموعد النهائي، وقدم أونلاين '
                                                          'بالمستندات المطلوبة قبل الإغلاق',
                                                  'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة قبل '
                                                          'تجهيز الورق',
                                                  'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                  'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-masters-full'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة Beca Colombia كاملة '
                                                        'للماجستير عبر ICETEX»، اقرأ شروط الجنسية والموعد النهائي، '
                                                        'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة قبل '
                                                        'تجهيز الورق',
                                                'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-social-sciences-masters'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة ICETEX كاملة '
                                                                   'لعلوم اجتماعية»، اقرأ شروط الجنسية والموعد '
                                                                   'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                                   'الإغلاق',
                                                           'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على '
                                                                   'الصفحة قبل تجهيز الورق',
                                                           'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                           'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-spanish-course'): {'fill': 'افتح صفحة المنحة المطابقة لـ«كورس إسباني ممول قبل الماجستير '
                                                          'عبر ICETEX»، اقرأ شروط الجنسية والموعد النهائي، وقدم '
                                                          'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                  'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة قبل '
                                                          'تجهيز الورق',
                                                  'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                  'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-icetex-specialization-full'): {'fill': 'افتح صفحة المنحة المطابقة لـ«منحة Beca Colombia كاملة '
                                                               'للتخصص المهني»، اقرأ شروط الجنسية والموعد النهائي، '
                                                               'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                       'note': 'تأكد من موعد الدورة الحالية وشروط الجنسية على الصفحة '
                                                               'قبل تجهيز الورق',
                                                       'url': 'https://web.icetex.gov.co/becas/beca-colombia-extranjeros',
                                                       'where': 'صفحة منحة Beca Colombia للأجانب الرسمية ICETEX'},
 ('colombia', 'colombia-javeriana-merit-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا '
                                                                'المطابق لـ«منح تفوق Pontificia Universidad '
                                                                'Javeriana»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                                                'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                        'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة '
                                                                'قبل تجهيز الورق',
                                                        'url': 'https://www.javeriana.edu.co/apoyo-financiero/beca-aspirante/posgrado',
                                                        'where': 'صفحة منح متقدمي الدراسات العليا الرسمية — جامعة '
                                                                 'Javeriana كولومبيا'},
 ('colombia', 'colombia-logistics-coordinator-buenaventura'): {'fill': 'اكتب كلمة البحث: logística ودوس Enter، اختار '
                                                                       'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد '
                                                                       'تسجيل سيرتك على '
                                                                       'personas.serviciodeempleo.gov.co',
                                                               'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                               'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                               'where': 'البورصة الموحدة الرسمية Buscador de Empleo '
                                                                        '(SPE) كولومبيا'},
 ('colombia', 'colombia-mechanical-technician-barranquilla'): {'fill': 'اكتب كلمة البحث: mecánico ودوس Enter، اختار '
                                                                       'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد '
                                                                       'تسجيل سيرتك على '
                                                                       'personas.serviciodeempleo.gov.co',
                                                               'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                               'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                               'where': 'البورصة الموحدة الرسمية Buscador de Empleo '
                                                                        '(SPE) كولومبيا'},
 ('colombia', 'colombia-nurse-bogota'): {'fill': 'اكتب كلمة البحث: enfermero ودوس Enter، اختار المحافظة من الفلاتر، '
                                                 'افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                 'personas.serviciodeempleo.gov.co',
                                         'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                         'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                         'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-pharmacist-bucaramanga'): {'fill': 'اكتب كلمة البحث: farmacéutico ودوس Enter، اختار المحافظة '
                                                           'من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                           'personas.serviciodeempleo.gov.co',
                                                   'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                   'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                   'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                            'كولومبيا'},
 ('colombia', 'colombia-physiotherapist-cali'): {'fill': 'اكتب كلمة البحث: fisioterapeuta ودوس Enter، اختار المحافظة '
                                                         'من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                         'personas.serviciodeempleo.gov.co',
                                                 'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                 'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                 'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-plumber-cali'): {'fill': 'اكتب كلمة البحث: plomero ودوس Enter، اختار المحافظة من الفلاتر، افتح '
                                                 'الوظيفة وقدم بعد تسجيل سيرتك على personas.serviciodeempleo.gov.co',
                                         'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                         'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                         'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-rosario-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح '
                                                        'Universidad del Rosario»، اقرأ الدعوة الحالية والموعد '
                                                        'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                                'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل '
                                                        'تجهيز الورق',
                                                'url': 'https://urosario.edu.co/becas-y-apoyo-financiero',
                                                'where': 'صفحة المنح والدعم المالي الرسمية — جامعة Rosario كولومبيا'},
 ('colombia', 'colombia-sales-representative-barranquilla'): {'fill': 'اكتب كلمة البحث: ventas ودوس Enter، اختار '
                                                                      'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد '
                                                                      'تسجيل سيرتك على '
                                                                      'personas.serviciodeempleo.gov.co',
                                                              'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                              'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                              'where': 'البورصة الموحدة الرسمية Buscador de Empleo '
                                                                       '(SPE) كولومبيا'},
 ('colombia', 'colombia-software-developer-medellin'): {'fill': 'اكتب كلمة البحث: desarrollador de software ودوس '
                                                                'Enter، اختار المحافظة من الفلاتر، افتح الوظيفة وقدم '
                                                                'بعد تسجيل سيرتك على personas.serviciodeempleo.gov.co',
                                                        'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                        'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                        'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                                 'كولومبيا'},
 ('colombia', 'colombia-tour-guide-medellin'): {'fill': 'اكتب كلمة البحث: guía turístico ودوس Enter، اختار المحافظة من '
                                                        'الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                        'personas.serviciodeempleo.gov.co',
                                                'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'colombia-truck-driver-antioquia'): {'fill': 'اكتب كلمة البحث: conductor de camión ودوس Enter، اختار '
                                                           'المحافظة من الفلاتر، افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                           'personas.serviciodeempleo.gov.co',
                                                   'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                                   'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                                   'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) '
                                                            'كولومبيا'},
 ('colombia', 'colombia-valle-postgraduate-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا '
                                                                   'المطابق لـ«منح Universidad del Valle في كالي»، '
                                                                   'اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                                                   'بالمستندات المطلوبة قبل الإغلاق',
                                                           'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على '
                                                                   'الصفحة قبل تجهيز الورق',
                                                           'url': 'https://posgrados.univalle.edu.co/',
                                                           'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة '
                                                                    'فالي Univalle كولومبيا'},
 ('colombia', 'colombia-welder-cartagena'): {'fill': 'اكتب كلمة البحث: soldador ودوس Enter، اختار المحافظة من الفلاتر، '
                                                     'افتح الوظيفة وقدم بعد تسجيل سيرتك على '
                                                     'personas.serviciodeempleo.gov.co',
                                             'note': 'خدمات التوظيف العامة مجانية قانونًا',
                                             'url': 'https://www.buscadordeempleo.gov.co/#/home',
                                             'where': 'البورصة الموحدة الرسمية Buscador de Empleo (SPE) كولومبيا'},
 ('colombia', 'immigration'): {'fill': 'لفيزا الإقامة قدم من نموذج Cancillería الإلكتروني واختار النوع المناسب، وبعد '
                                       'الإصدار سجل عند Migración Colombia لاستخراج بطاقة الأجنبي',
                               'note': 'الفيزا من Cancillería وبطاقة الإقامة من Migración Colombia',
                               'url': 'https://www.migracioncolombia.gov.co/',
                               'where': 'هجرة كولومبيا الرسمية Migración Colombia'},
 ('colombia', 'study-visa'): {'fill': 'اقرأ شروط فيزا الطالب، وبعدين قدم من نموذج الفيزا الإلكتروني واختار V '
                                      'Estudiante وارفع قبول المؤسسة التعليمية وإثبات الملاءة',
                              'note': 'دي صفحة نوع الفيزا نفسه — مش بوابة ICETEX العامة',
                              'url': 'https://www.cancilleria.gov.co/v/estudiante',
                              'where': 'صفحة فيزا الطالب V Estudiante الرسمية Cancillería كولومبيا'},
 ('colombia', 'visa-business-owner'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا صاحب العمل M في كولومبيا '
                                               '— المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات '
                                               'PDF، ادفع رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم '
                                               'الإصدار',
                                       'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                       'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                       'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-digital-nomad'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا الرحالة الرقمي V لكولومبيا '
                                              '— دخل 3 أضعاف الحد الأدنى — المتطلبات والخطوات) في النموذج، املأ '
                                              'بياناتك وجوازك، ارفع المستندات PDF، ادفع رسم الدراسة أونلاين، واستنى '
                                              'الرد بالإيميل ثم ادفع رسم الإصدار',
                                      'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                      'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                      'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-investor'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا المستثمر M وR في كولومبيا — '
                                         'المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، '
                                         'ادفع رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                                 'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                 'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                 'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-parent'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا والد طفل كولومبي M — المتطلبات '
                                       'والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، ادفع رسم '
                                       'الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                               'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                               'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                               'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-pensionado'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا المعاش M Pensionado لكولومبيا '
                                           '— المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، '
                                           'ادفع رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                                   'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                   'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                   'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-rentista'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا الدخل السلبي V Rentista '
                                         'لكولومبيا — المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع '
                                         'المستندات PDF، ادفع رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم '
                                         'الإصدار',
                                 'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                 'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                 'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-resident'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا المقيم الدائم R في كولومبيا — '
                                         'المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، '
                                         'ادفع رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                                 'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                 'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                 'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-spouse'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا زوج المواطن الكولومبي M — '
                                       'المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، ادفع '
                                       'رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                               'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                               'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                               'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-student'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا الدراسة M طالب في كولومبيا — '
                                        'المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، ادفع '
                                        'رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                                'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-visitor'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا السياحة والزيارة V لكولومبيا — '
                                        'المتطلبات والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، ادفع '
                                        'رسم الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                                'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                                'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                                'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('colombia', 'visa-worker'): {'fill': 'اختار نوع الفيزا المطابق لعنوان الصفحة (فيزا العامل M في كولومبيا — المتطلبات '
                                       'والخطوات) في النموذج، املأ بياناتك وجوازك، ارفع المستندات PDF، ادفع رسم '
                                       'الدراسة أونلاين، واستنى الرد بالإيميل ثم ادفع رسم الإصدار',
                               'note': 'ده نموذج التقديم نفسه — نوع الفيزا بيختار جواه',
                               'url': 'https://tramitesmre.cancilleria.gov.co/tramites/enlinea/solicitarVisa.xhtml',
                               'where': 'نموذج طلب الفيزا الإلكتروني الرسمي Cancillería كولومبيا'},
 ('ecuador', 'ecuador-accountant-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                     'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: contador '
                                                     'ودوس Aplicar على العرض المناسب',
                                             'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                     'بحث عام مفلتر من غير حساب',
                                             'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-agriculture-engineer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                               'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                               'بالأيقونة بكلمة: ingeniero agrónomo ودوس Aplicar على '
                                                               'العرض المناسب',
                                                       'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني '
                                                               'ومفيش رابط بحث عام مفلتر من غير حساب',
                                                       'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                       'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل '
                                                                'الإكوادور'},
 ('ecuador', 'ecuador-airline-staff-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                        'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                        'aerolínea ودوس Aplicar على العرض المناسب',
                                                'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                        'بحث عام مفلتر من غير حساب',
                                                'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-banking-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                  'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: banca y '
                                                  'finanzas ودوس Aplicar على العرض المناسب',
                                          'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث '
                                                  'عام مفلتر من غير حساب',
                                          'url': 'https://encuentraempleo.trabajo.gob.ec',
                                          'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-chef-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل سيرتك، '
                                               'وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: chef ودوس Aplicar على '
                                               'العرض المناسب',
                                       'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث عام '
                                               'مفلتر من غير حساب',
                                       'url': 'https://encuentraempleo.trabajo.gob.ec',
                                       'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-civil-engineer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                         'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                         'ingeniero civil ودوس Aplicar على العرض المناسب',
                                                 'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                         'رابط بحث عام مفلتر من غير حساب',
                                                 'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                 'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-conservation-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                       'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                       'conservación ambiental ودوس Aplicar على العرض المناسب',
                                               'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                       'بحث عام مفلتر من غير حساب',
                                               'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-construction-worker-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                              'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                              'بالأيقونة بكلمة: construcción ودوس Aplicar على العرض '
                                                              'المناسب',
                                                      'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني '
                                                              'ومفيش رابط بحث عام مفلتر من غير حساب',
                                                      'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                      'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل '
                                                               'الإكوادور'},
 ('ecuador', 'ecuador-customer-support-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                           'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                           'بالأيقونة بكلمة: atención al cliente ودوس Aplicar على '
                                                           'العرض المناسب',
                                                   'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                           'رابط بحث عام مفلتر من غير حساب',
                                                   'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                   'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-data-analyst-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                       'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                       'analista de datos ودوس Aplicar على العرض المناسب',
                                               'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                       'بحث عام مفلتر من غير حساب',
                                               'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-doctor-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                 'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: médico ودوس '
                                                 'Aplicar على العرض المناسب',
                                         'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث '
                                                 'عام مفلتر من غير حساب',
                                         'url': 'https://encuentraempleo.trabajo.gob.ec',
                                         'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-domestic-worker-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                          'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                          'trabajadora del hogar ودوس Aplicar على العرض المناسب',
                                                  'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                          'رابط بحث عام مفلتر من غير حساب',
                                                  'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-electrical-engineer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                              'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                              'بالأيقونة بكلمة: ingeniero eléctrico ودوس Aplicar على '
                                                              'العرض المناسب',
                                                      'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني '
                                                              'ومفيش رابط بحث عام مفلتر من غير حساب',
                                                      'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                      'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل '
                                                               'الإكوادور'},
 ('ecuador', 'ecuador-english-teacher-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                          'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                          'profesor de inglés ودوس Aplicar على العرض المناسب',
                                                  'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                          'رابط بحث عام مفلتر من غير حساب',
                                                  'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-epn-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — الهندسة الكهربائية»، اقرأ الدعوة '
                                                 'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                 'الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-epn-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — الهندسة الميكانيكية»، اقرأ الدعوة '
                                                 'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                 'الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-epn-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — هندسة النظم»، اقرأ الدعوة الحالية '
                                                 'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-epn-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — الجيولوجيا والنفط»، اقرأ الدعوة '
                                                 'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                 'الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-epn-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — الهندسة الكيميائية»، اقرأ الدعوة '
                                                 'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                 'الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-epn-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا المدرسة البوليتقنية EPN — العلوم»، اقرأ الدعوة الحالية والموعد '
                                                 'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.epn.edu.ec/becas/',
                                         'where': 'صفحة المنح الرسمية Becas — المدرسة البوليتقنية EPN إكوادور'},
 ('ecuador', 'ecuador-flower-industry-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                          'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                          'floricultura ودوس Aplicar على العرض المناسب',
                                                  'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                          'رابط بحث عام مفلتر من غير حساب',
                                                  'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-hotel-manager-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                        'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                        'gerente de hotel ودوس Aplicar على العرض المناسب',
                                                'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                        'بحث عام مفلتر من غير حساب',
                                                'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-logistics-guayaquil'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                      'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                      'logística ودوس Aplicar على العرض المناسب',
                                              'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                      'بحث عام مفلتر من غير حساب',
                                              'url': 'https://encuentraempleo.trabajo.gob.ec',
                                              'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-mechanic-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                   'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: mecánico '
                                                   'ودوس Aplicar على العرض المناسب',
                                           'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث '
                                                   'عام مفلتر من غير حساب',
                                           'url': 'https://encuentraempleo.trabajo.gob.ec',
                                           'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-mining-engineer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                          'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                          'ingeniero de minas ودوس Aplicar على العرض المناسب',
                                                  'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                          'رابط بحث عام مفلتر من غير حساب',
                                                  'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-nurse-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: enfermera ودوس '
                                                'Aplicar على العرض المناسب',
                                        'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث عام '
                                                'مفلتر من غير حساب',
                                        'url': 'https://encuentraempleo.trabajo.gob.ec',
                                        'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-oil-engineer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                       'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                       'ingeniero petrolero ودوس Aplicar على العرض المناسب',
                                               'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                       'بحث عام مفلتر من غير حساب',
                                               'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-pharmacist-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                     'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                     'farmacéutico ودوس Aplicar على العرض المناسب',
                                             'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                     'بحث عام مفلتر من غير حساب',
                                             'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-researcher-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                     'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                     'investigador ودوس Aplicar على العرض المناسب',
                                             'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                     'بحث عام مفلتر من غير حساب',
                                             'url': 'https://encuentraempleo.trabajo.gob.ec',
                                             'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-sales-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: ventas ودوس '
                                                'Aplicar على العرض المناسب',
                                        'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث عام '
                                                'مفلتر من غير حساب',
                                        'url': 'https://encuentraempleo.trabajo.gob.ec',
                                        'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-school-teacher-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                         'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                         'profesor ودوس Aplicar على العرض المناسب',
                                                 'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                         'رابط بحث عام مفلتر من غير حساب',
                                                 'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                 'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-shrimp-industry-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                          'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                          'camaronera ودوس Aplicar على العرض المناسب',
                                                  'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                          'رابط بحث عام مفلتر من غير حساب',
                                                  'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                  'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-software-developer-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                             'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                             'بالأيقونة بكلمة: desarrollador de software ودوس Aplicar '
                                                             'على العرض المناسب',
                                                     'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                             'رابط بحث عام مفلتر من غير حساب',
                                                     'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                     'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-tour-guide-galapagos'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، '
                                                       'كمل سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: '
                                                       'guía naturalista Galápagos ودوس Aplicar على العرض المناسب',
                                               'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط '
                                                       'بحث عام مفلتر من غير حساب',
                                               'url': 'https://encuentraempleo.trabajo.gob.ec',
                                               'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-uce-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — الطب»، اقرأ الدعوة الحالية والموعد '
                                                 'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-uce-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — الحقوق»، اقرأ الدعوة الحالية والموعد '
                                                 'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-uce-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — الهندسة»، اقرأ الدعوة الحالية '
                                                 'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-uce-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — التربية»، اقرأ الدعوة الحالية '
                                                 'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-uce-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — العلوم الزراعية»، اقرأ الدعوة '
                                                 'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                 'الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-uce-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                 'عليا جامعة الإكوادور المركزية — الاقتصاد»، اقرأ الدعوة الحالية '
                                                 'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                         'url': 'https://www.uce.edu.ec/web/posgrado',
                                         'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة الإكوادور المركزية '
                                                  'UCE'},
 ('ecuador', 'ecuador-university-faculty-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز '
                                                             'والإيميل، كمل سيرتك، وبعدين Ofertas Laborales وابحث '
                                                             'بالأيقونة بكلمة: docente universitario ودوس Aplicar على '
                                                             'العرض المناسب',
                                                     'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش '
                                                             'رابط بحث عام مفلتر من غير حساب',
                                                     'url': 'https://encuentraempleo.trabajo.gob.ec',
                                                     'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-welder-ecuador'): {'fill': 'ادخل Buscadores de Empleo وسجل برقم الهوية/الجواز والإيميل، كمل '
                                                 'سيرتك، وبعدين Ofertas Laborales وابحث بالأيقونة بكلمة: soldador ودوس '
                                                 'Aplicar على العرض المناسب',
                                         'note': 'دي بوابة خدمة التوظيف العامة نفسها — التسجيل مجاني ومفيش رابط بحث '
                                                 'عام مفلتر من غير حساب',
                                         'url': 'https://encuentraempleo.trabajo.gob.ec',
                                         'where': 'بوابة Encuentra Empleo الرسمية — وزارة العمل الإكوادور'},
 ('ecuador', 'ecuador-yachay-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — الفيزياء»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'ecuador-yachay-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — الكيمياء»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'ecuador-yachay-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — الرياضيات»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'ecuador-yachay-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — العلوم البيولوجية»، اقرأ الدعوة الحالية '
                                                    'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'ecuador-yachay-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — الجيولوجيا»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'ecuador-yachay-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم '
                                                    'دراسات عليا ياتشاي تك — تقنية المعلومات»، اقرأ الدعوة الحالية '
                                                    'والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://yachaytech.edu.ec/posgrados-2/',
                                            'where': 'صفحة الدراسات العليا ومنح الماجستير الرسمية Posgrados — Yachay '
                                                     'Tech'},
 ('ecuador', 'immigration'): {'fill': 'اقرأ شروط الإقامة الدائمة بعد 21 شهر إقامة مؤقتة، وقدم أونلاين من منصة e-VISAS '
                                      'التابعة للخارجية الإكوادورية',
                              'note': 'الإقامة الدائمة بتيجي بعد إقامة مؤقتة — ابدأ بالمؤقتة حسب غرضك',
                              'url': 'https://gobec.informatica.gob.ec/mremh/tramites/concesion-visa-residencia-permanente-tiempo-permanencia-mayor-21-meses-residencia-temporal-ecuador',
                              'where': 'خدمة فيزا الإقامة الدائمة الرسمية — دليل إجراءات الإكوادور GobEc'},
 ('mexico', 'immigration'): {'fill': 'اختار إجراء الإقامة المؤقتة/الدائمة المناسب من خدمات INM وقدم بالمستندات في مكتب '
                                     'الهجرة أو أونلاين حسب الإجراء',
                             'note': 'دي جهة الهجرة الرسمية — نوع الإقامة بيختار من خدماتها',
                             'url': 'https://www.gob.mx/inm',
                             'where': 'المعهد الوطني للهجرة الرسمي INM المكسيك'},
 ('mexico', 'mexico-buap-graduate-funding'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«تمويل '
                                                      'دراسات عليا في BUAP بويبلا»، اقرأ الدعوة الحالية والموعد '
                                                      'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                              'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                      'الورق',
                                              'url': 'https://becas.buap.mx',
                                              'where': 'بوابة المنح الرسمية Becas — جامعة BUAP بويبلا المكسيك'},
 ('mexico', 'mexico-cinvestav-graduate'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«تمويل '
                                                   'دراسات عليا في CINVESTAV»، اقرأ الدعوة الحالية والموعد النهائي، '
                                                   'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                           'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                   'الورق',
                                           'url': 'https://www.cinvestav.mx/academia/posgrados',
                                           'where': 'صفحة برامج الدراسات العليا الرسمية Posgrados — CINVESTAV المكسيك'},
 ('mexico', 'mexico-colegio-frontera-norte'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«منح كلية الحدود الشمالية '
                                                       'COLEF»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                       'الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.colef.mx',
                                               'where': 'الموقع الرسمي لكلية الحدود الشمالية COLEF المكسيك'},
 ('mexico', 'mexico-colmex-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح كلية '
                                                   'المكسيك COLMEX للدراسات العليا»، اقرأ الدعوة الحالية والموعد '
                                                   'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                           'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                   'الورق',
                                           'url': 'https://www.colmex.mx/admisiones',
                                           'where': 'صفحة القبول والدعوات المفتوحة الرسمية Admisiones — كلية المكسيك '
                                                    'COLMEX'},
 ('mexico', 'mexico-ipn-exchange-grant'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منح '
                                                   'تبادل وبحث IPN الدوليين»، اقرأ الدعوة الحالية والموعد النهائي، '
                                                   'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                           'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                   'الورق',
                                           'url': 'https://www.ipn.mx/daes/servicios/becas/',
                                           'where': 'صفحة المنح الرسمية Becas DAES — المعهد البوليتقني IPN المكسيك'},
 ('mexico', 'mexico-ipn-graduate-funding'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«تمويل '
                                                     'دراسات عليا في IPN»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                                     'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                             'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                     'الورق',
                                             'url': 'https://www.ipn.mx/daes/servicios/becas/',
                                             'where': 'صفحة المنح الرسمية Becas DAES — المعهد البوليتقني IPN المكسيك'},
 ('mexico', 'mexico-itam-scholarship'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                 'العليا المطابقة لـ«منح ITAM للاقتصاد والأعمال والقانون»، واقرأ '
                                                 'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                         'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                 'البحث بالضبط، وتأكد من الدعوة الحالية',
                                         'url': 'https://www.itam.mx',
                                         'where': 'الموقع الرسمي ITAM المكسيك'},
 ('mexico', 'mexico-oil-gas-mexico'): {'fill': 'افتح قائمة الوظائف، ابحث بكلمة: petróleo / ingeniero petrolero، ولو '
                                               'مفيش وظيفة مفتوحة سجل بياناتك في Bolsa de Trabajo من نفس الصفحة',
                                       'note': 'التقديم من بورصة PEMEX الرسمية بس — أي حد يطلب فلوس مقابل وظيفة في '
                                               'PEMEX نصاب',
                                       'url': 'https://talentohumano.pemex.com/bolsadetrabajo/vacantes',
                                       'where': 'بورصة عمل PEMEX الرسمية — صفحة الوظائف الشاغرة'},
 ('new-zealand', 'immigration'): {'fill': 'جاوب أسئلة الأداة حسب غرضك وجنسيتك، وافتح صفحة الفيزا المقترحة وقدم أونلاين',
                                  'note': 'الأداة الرسمية بتوصلك لنوع الفيزا الصح حسب حالتك',
                                  'url': 'https://www.immigration.govt.nz/process-to-apply/find-a-visa-tool/',
                                  'where': 'أداة اختيار الفيزا الرسمية Find a Visa — نيوزيلندا'},
 ('new-zealand', 'investment-visa'): {'fill': 'اختار Active Investor Plus أو Business Investor، جهز إثبات مصدر '
                                              'الأموال، وقدم أونلاين بالمستندات المالية',
                                      'note': 'دي صفحة فئة الاستثمار نفسها مش الصفحة العامة',
                                      'url': 'https://www.immigration.govt.nz/work/visas-for-investing-and-doing-business-in-new-zealand/',
                                      'where': 'صفحة فيز الاستثمار والأعمال الرسمية Immigration New Zealand'},
 ('new-zealand', 'study-visa'): {'fill': 'هات عرض قبول من مؤسسة معتمدة وإثبات مصاريف المعيشة، وقدم على Fee Paying '
                                         'Student Visa أونلاين',
                                 'note': 'دي صفحة فئة الدراسة نفسها مش الصفحة العامة',
                                 'url': 'https://www.immigration.govt.nz/study/',
                                 'where': 'صفحة الدراسة الرسمية Immigration New Zealand'},
 ('new-zealand', 'tourist-visa'): {'fill': 'اتأكد لو جنسيتك محتاجة Visitor Visa ولا NZeTA بس، وقدم أونلاين بإثبات '
                                           'الفلوس وتذكرة العودة',
                                   'note': 'دي صفحة فئة الزيارة نفسها مش الصفحة العامة',
                                   'url': 'https://www.immigration.govt.nz/visit/',
                                   'where': 'صفحة الزيارة الرسمية Immigration New Zealand'},
 ('new-zealand', 'work-visa'): {'fill': 'اختار فيزا العمل المناسبة (Accredited Employer لو معاك عرض عمل)، واعمل حساب '
                                        'وقدم أونلاين بالمستندات والفحص الطبي',
                                'note': 'دي صفحة فئة فيز العمل نفسها مش الصفحة العامة',
                                'url': 'https://www.immigration.govt.nz/work/visas-for-working-in-new-zealand/',
                                'where': 'صفحة فيز العمل الرسمية Immigration New Zealand'},
 ('paraguay', 'immigration'): {'fill': 'اختار نوع الإقامة المؤقتة/الدائمة من خدمات الهجرة وقدم بالمستندات المصدقة في '
                                       'المكتب الرئيسي أو الفروع',
                               'note': 'دي جهة الهجرة الرسمية — نوع الإقامة بيختار من خدماتها',
                               'url': 'https://www.migraciones.gov.py/',
                               'where': 'المديرية العامة للهجرة الرسمية Migraciones باراجواي'},
 ('paraguay', 'paraguay-accountant-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                        'contador وفلتر بالمدينة وقدم على العرض المناسب',
                                                'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                                'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                         'الباحث عن عمل'},
 ('paraguay', 'paraguay-agriculture-engineer-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                  'بكلمة: ingeniero agrónomo وفلتر بالمدينة وقدم على '
                                                                  'العرض المناسب',
                                                          'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — '
                                                                  'الخدمة مجانية',
                                                          'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                          'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي '
                                                                   '— دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-airline-staff-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                           'aerolínea وفلتر بالمدينة وقدم على العرض المناسب',
                                                   'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                           'مجانية',
                                                   'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                   'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                            'الباحث عن عمل'},
 ('paraguay', 'paraguay-banking-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: banca y '
                                                     'finanzas وفلتر بالمدينة وقدم على العرض المناسب',
                                             'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                             'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                             'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                      'الباحث عن عمل'},
 ('paraguay', 'paraguay-becal-outbound-1'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — العلوم والتقنية»، وبعدين قدم '
                                                     'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-becal-outbound-2'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — الهندسة»، وبعدين قدم أونلاين من '
                                                     'نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-becal-outbound-3'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — الطب والصحة»، وبعدين قدم '
                                                     'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-becal-outbound-4'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — التربية»، وبعدين قدم أونلاين من '
                                                     'نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-becal-outbound-5'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — إدارة الأعمال»، وبعدين قدم '
                                                     'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-becal-outbound-6'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC المطابق '
                                                     'لـ«منح BECAL للدراسة في الخارج — الزراعة»، وبعدين قدم أونلاين من '
                                                     'نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                             'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                     'الشروط',
                                             'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                             'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-chef-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: chef وفلتر '
                                                  'بالمدينة وقدم على العرض المناسب',
                                          'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                          'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                          'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول الباحث '
                                                   'عن عمل'},
 ('paraguay', 'paraguay-civil-engineer-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                            'ingeniero civil وفلتر بالمدينة وقدم على العرض المناسب',
                                                    'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                            'مجانية',
                                                    'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                    'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                             'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-conacyt-research-1'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'العلوم الطبيعية»، واقرأ الدعوة الحالية وقدم بالمستندات '
                                                       'المطلوبة قبل الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-conacyt-research-2'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'الهندسة والتقنية»، واقرأ الدعوة الحالية وقدم بالمستندات '
                                                       'المطلوبة قبل الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-conacyt-research-3'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'العلوم الزراعية»، واقرأ الدعوة الحالية وقدم بالمستندات '
                                                       'المطلوبة قبل الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-conacyt-research-4'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'العلوم الطبية»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة '
                                                       'قبل الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-conacyt-research-5'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'العلوم الاجتماعية»، واقرأ الدعوة الحالية وقدم بالمستندات '
                                                       'المطلوبة قبل الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-conacyt-research-6'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة '
                                                       'المنح/الدراسات العليا المطابقة لـ«دعم بحث CONACYT باراجواي — '
                                                       'البيئة»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل '
                                                       'الإغلاق',
                                               'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي '
                                                       'وكلمة البحث بالضبط، وتأكد من الدعوة الحالية',
                                               'url': 'https://www.conacyt.gov.py',
                                               'where': 'الموقع الرسمي CONACYT باراجواي'},
 ('paraguay', 'paraguay-construction-worker-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                 'بكلمة: construcción وفلتر بالمدينة وقدم على العرض '
                                                                 'المناسب',
                                                         'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — '
                                                                 'الخدمة مجانية',
                                                         'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                         'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي '
                                                                  '— دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-customer-support-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                              'atención al cliente وفلتر بالمدينة وقدم على العرض '
                                                              'المناسب',
                                                      'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                              'مجانية',
                                                      'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                      'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                               'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-data-analyst-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                          'analista de datos وفلتر بالمدينة وقدم على العرض المناسب',
                                                  'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                          'مجانية',
                                                  'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                  'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                           'الباحث عن عمل'},
 ('paraguay', 'paraguay-doctor-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: médico '
                                                    'وفلتر بالمدينة وقدم على العرض المناسب',
                                            'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                            'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                            'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول الباحث '
                                                     'عن عمل'},
 ('paraguay', 'paraguay-domestic-worker-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                             'trabajadora doméstica وفلتر بالمدينة وقدم على العرض '
                                                             'المناسب',
                                                     'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                             'مجانية',
                                                     'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                     'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                              'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-electrical-engineer-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                 'بكلمة: ingeniero eléctrico وفلتر بالمدينة وقدم على '
                                                                 'العرض المناسب',
                                                         'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — '
                                                                 'الخدمة مجانية',
                                                         'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                         'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي '
                                                                  '— دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-electrician-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                         'electricista وفلتر بالمدينة وقدم على العرض المناسب',
                                                 'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                                 'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                 'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                          'الباحث عن عمل'},
 ('paraguay', 'paraguay-english-teacher-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                             'profesor de inglés وفلتر بالمدينة وقدم على العرض المناسب',
                                                     'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                             'مجانية',
                                                     'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                     'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                              'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-hotel-manager-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                           'gerente de hotel وفلتر بالمدينة وقدم على العرض المناسب',
                                                   'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                           'مجانية',
                                                   'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                   'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                            'الباحث عن عمل'},
 ('paraguay', 'paraguay-hydroelectric-engineer-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                    'بكلمة: ingeniero hidroeléctrico وفلتر بالمدينة '
                                                                    'وقدم على العرض المناسب',
                                                            'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — '
                                                                    'الخدمة مجانية',
                                                            'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                            'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS '
                                                                     'باراجواي — دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-livestock-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                       'ganadería وفلتر بالمدينة وقدم على العرض المناسب',
                                               'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                               'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                               'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                        'الباحث عن عمل'},
 ('paraguay', 'paraguay-logistics-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                       'logística وفلتر بالمدينة وقدم على العرض المناسب',
                                               'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                               'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                               'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                        'الباحث عن عمل'},
 ('paraguay', 'paraguay-mechanic-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                      'mecánico وفلتر بالمدينة وقدم على العرض المناسب',
                                              'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                              'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                              'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                       'الباحث عن عمل'},
 ('paraguay', 'paraguay-nurse-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: enfermera '
                                                   'وفلتر بالمدينة وقدم على العرض المناسب',
                                           'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                           'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                           'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول الباحث '
                                                    'عن عمل'},
 ('paraguay', 'paraguay-pharmacist-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                        'farmacéutico وفلتر بالمدينة وقدم على العرض المناسب',
                                                'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                                'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                         'الباحث عن عمل'},
 ('paraguay', 'paraguay-researcher-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                        'investigador وفلتر بالمدينة وقدم على العرض المناسب',
                                                'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                                'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                         'الباحث عن عمل'},
 ('paraguay', 'paraguay-retail-manager-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                            'gerente de tienda وفلتر بالمدينة وقدم على العرض المناسب',
                                                    'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                            'مجانية',
                                                    'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                    'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                             'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-sales-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: ventas '
                                                   'وفلتر بالمدينة وقدم على العرض المناسب',
                                           'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                           'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                           'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول الباحث '
                                                    'عن عمل'},
 ('paraguay', 'paraguay-school-teacher-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                            'docente وفلتر بالمدينة وقدم على العرض المناسب',
                                                    'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                            'مجانية',
                                                    'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                    'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                             'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-software-developer-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                'بكلمة: desarrollador de software وفلتر بالمدينة وقدم '
                                                                'على العرض المناسب',
                                                        'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                                'مجانية',
                                                        'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                        'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                                 'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-taiwan-paraguay-1'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — الهندسة»، وبعدين قدم '
                                                      'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-taiwan-paraguay-2'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — تقنية المعلومات»، وبعدين '
                                                      'قدم أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-taiwan-paraguay-3'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — إدارة الأعمال»، وبعدين قدم '
                                                      'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-taiwan-paraguay-4'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — الزراعة»، وبعدين قدم '
                                                      'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-taiwan-paraguay-5'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — الطب»، وبعدين قدم أونلاين '
                                                      'من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-taiwan-paraguay-6'): {'fill': 'افتح صفحة Posgrados en el Exterior واقرأ دليل الشروط GBC '
                                                      'المطابق لـ«منح تايوان للباراجوايين — العلوم»، وبعدين قدم '
                                                      'أونلاين من نظام SPI التابع لـ CONACYT قبل إغلاق الدعوة',
                                              'note': 'منح BECAL للباراجوايين أساسًا — تأكد من شرط الجنسية في دليل '
                                                      'الشروط',
                                              'url': 'https://becal.gov.py/posgrados-en-el-exterior-autogestionadas/',
                                              'where': 'صفحة منح الدراسات العليا في الخارج الرسمية BECAL باراجواي'},
 ('paraguay', 'paraguay-tour-guide-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: guía '
                                                        'de turismo وفلتر بالمدينة وقدم على العرض المناسب',
                                                'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                                'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                         'الباحث عن عمل'},
 ('paraguay', 'paraguay-truck-driver-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: '
                                                          'chofer de camión وفلتر بالمدينة وقدم على العرض المناسب',
                                                  'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                          'مجانية',
                                                  'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                  'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول '
                                                           'الباحث عن عمل'},
 ('paraguay', 'paraguay-uca-merit-1'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — إدارة '
                                                'الأعمال»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-uca-merit-2'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — القانون»، '
                                                'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-uca-merit-3'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — علم النفس»، '
                                                'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-uca-merit-4'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — الهندسة»، '
                                                'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-uca-merit-5'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — العلوم '
                                                'الصحية»، واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-uca-merit-6'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                                'العليا المطابقة لـ«منحة جدارة الجامعة الكاثوليكية UCA — الفلسفة»، '
                                                'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                        'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                                'البحث بالضبط، وتأكد من الدعوة الحالية',
                                        'url': 'https://www.uca.edu.py',
                                        'where': 'الموقع الرسمي للجامعة الكاثوليكية UCA باراجواي'},
 ('paraguay', 'paraguay-university-faculty-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث '
                                                                'بكلمة: docente universitario وفلتر بالمدينة وقدم على '
                                                                'العرض المناسب',
                                                        'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة '
                                                                'مجانية',
                                                        'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                                        'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — '
                                                                 'دخول الباحث عن عمل'},
 ('paraguay', 'paraguay-welder-paraguay'): {'fill': 'سجل دخول/اعمل حساب باحث عن عمل، كمل سيرتك، وابحث بكلمة: soldador '
                                                    'وفلتر بالمدينة وقدم على العرض المناسب',
                                            'note': 'الرابط بيفتح دخول بورصة العمل الرسمية مباشرة — الخدمة مجانية',
                                            'url': 'https://bolsa.mtess.gov.py/buscador/login.php',
                                            'where': 'بورصة العمل الرسمية Bolsa de Empleo MTESS باراجواي — دخول الباحث '
                                                     'عن عمل'},
 ('peru', 'immigration'): {'fill': 'اختار الصفة الهجرية المناسبة وقدم من الوكالة الافتراضية '
                                   'agenciavirtual.migraciones.gob.pe بالمستندات والرسم',
                           'note': 'دي جهة الهجرة الرسمية — التقديم من وكالتها الافتراضية',
                           'url': 'https://www.gob.pe/migraciones',
                           'where': 'الهيئة الوطنية للهجرة الرسمية MIGRACIONES بيرو'},
 ('peru', 'investment-visa'): {'fill': 'سجل حساب واختار Calidad Migratoria Inversionista، ارفع إثبات الاستثمار وخطة '
                                       'العمل والمستندات وادفع الرسم',
                               'note': 'منصة الإجراءات نفسها — نوع الصفة بيختار جواها',
                               'url': 'https://agenciavirtual.migraciones.gob.pe',
                               'where': 'الوكالة الافتراضية الرسمية Migraciones بيرو — صفة مستثمر'},
 ('peru', 'peru-accountant-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: contador وفلتر بالمدينة/المنطقة '
                                            'وقدم على العرض المناسب',
                                    'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                            'والخدمة مجانية',
                                    'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-agriculture-engineer-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: ingeniero agrónomo '
                                                      'وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                              'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                      'تسجيل، والخدمة مجانية',
                                              'url': 'https://www.empleosperu.gob.pe',
                                              'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-airline-staff-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: aerolínea وفلتر '
                                               'بالمدينة/المنطقة وقدم على العرض المناسب',
                                       'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                               'والخدمة مجانية',
                                       'url': 'https://www.empleosperu.gob.pe',
                                       'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-banking-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: banca y finanzas وفلتر '
                                         'بالمدينة/المنطقة وقدم على العرض المناسب',
                                 'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                         'والخدمة مجانية',
                                 'url': 'https://www.empleosperu.gob.pe',
                                 'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-chef-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: chef وفلتر بالمدينة/المنطقة وقدم على '
                                      'العرض المناسب',
                              'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، والخدمة '
                                      'مجانية',
                              'url': 'https://www.empleosperu.gob.pe',
                              'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-civil-engineer-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: ingeniero civil وفلتر '
                                                'بالمدينة/المنطقة وقدم على العرض المناسب',
                                        'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                                'والخدمة مجانية',
                                        'url': 'https://www.empleosperu.gob.pe',
                                        'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-construction-worker-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: construcción وفلتر '
                                                     'بالمدينة/المنطقة وقدم على العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                     'تسجيل، والخدمة مجانية',
                                             'url': 'https://www.empleosperu.gob.pe',
                                             'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-customer-support-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: atención al cliente وفلتر '
                                                  'بالمدينة/المنطقة وقدم على العرض المناسب',
                                          'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                  'تسجيل، والخدمة مجانية',
                                          'url': 'https://www.empleosperu.gob.pe',
                                          'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-data-analyst-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: analista de datos وفلتر '
                                              'بالمدينة/المنطقة وقدم على العرض المناسب',
                                      'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                              'والخدمة مجانية',
                                      'url': 'https://www.empleosperu.gob.pe',
                                      'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-doctor-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: médico وفلتر بالمدينة/المنطقة وقدم '
                                        'على العرض المناسب',
                                'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، والخدمة '
                                        'مجانية',
                                'url': 'https://www.empleosperu.gob.pe',
                                'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-domestic-worker-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: trabajadora del hogar '
                                                 'وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                         'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                 'تسجيل، والخدمة مجانية',
                                         'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-electrical-engineer-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: ingeniero eléctrico '
                                                     'وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                     'تسجيل، والخدمة مجانية',
                                             'url': 'https://www.empleosperu.gob.pe',
                                             'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-english-teacher-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: profesor de inglés وفلتر '
                                                 'بالمدينة/المنطقة وقدم على العرض المناسب',
                                         'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                 'تسجيل، والخدمة مجانية',
                                         'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-fisheries-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: pesquería وفلتر بالمدينة/المنطقة '
                                           'وقدم على العرض المناسب',
                                   'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                           'والخدمة مجانية',
                                   'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-geologist-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: geólogo وفلتر بالمدينة/المنطقة '
                                           'وقدم على العرض المناسب',
                                   'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                           'والخدمة مجانية',
                                   'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-hotel-manager-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: gerente de hotel وفلتر '
                                               'بالمدينة/المنطقة وقدم على العرض المناسب',
                                       'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                               'والخدمة مجانية',
                                       'url': 'https://www.empleosperu.gob.pe',
                                       'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-logistics-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: logística وفلتر بالمدينة/المنطقة '
                                           'وقدم على العرض المناسب',
                                   'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                           'والخدمة مجانية',
                                   'url': 'https://www.empleosperu.gob.pe',
                                   'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-mechanic-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: mecánico de maquinaria pesada '
                                          'وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                  'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                          'والخدمة مجانية',
                                  'url': 'https://www.empleosperu.gob.pe',
                                  'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-mining-engineer-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: ingeniero de minas وفلتر '
                                                 'بالمدينة/المنطقة وقدم على العرض المناسب',
                                         'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                 'تسجيل، والخدمة مجانية',
                                         'url': 'https://www.empleosperu.gob.pe',
                                         'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-nurse-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: enfermera وفلتر بالمدينة/المنطقة '
                                       'وقدم على العرض المناسب',
                               'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، والخدمة '
                                       'مجانية',
                               'url': 'https://www.empleosperu.gob.pe',
                               'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-pharmacist-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: químico farmacéutico وفلتر '
                                            'بالمدينة/المنطقة وقدم على العرض المناسب',
                                    'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                            'والخدمة مجانية',
                                    'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-pucp-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — الهندسة»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                            'بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-pucp-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — العلوم»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                            'بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-pucp-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — إدارة الأعمال»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                            'بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-pucp-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — الحقوق»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                            'بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-pucp-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — العلوم الاجتماعية»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                            'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-pucp-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم دراسات عليا '
                                            'PUCP — التربية»، اقرأ الدعوة الحالية والموعد النهائي، وقدم أونلاين '
                                            'بالمستندات المطلوبة قبل الإغلاق',
                                    'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                    'url': 'https://posgrado.pucp.edu.pe/becas/',
                                    'where': 'صفحة المنح والصناديق الرسمية Becas y Fondos — دراسات عليا PUCP بيرو'},
 ('peru', 'peru-researcher-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: investigador وفلتر '
                                            'بالمدينة/المنطقة وقدم على العرض المناسب',
                                    'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                            'والخدمة مجانية',
                                    'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-sales-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: ventas وفلتر بالمدينة/المنطقة وقدم '
                                       'على العرض المناسب',
                               'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، والخدمة '
                                       'مجانية',
                               'url': 'https://www.empleosperu.gob.pe',
                               'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-school-teacher-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: profesor وفلتر '
                                                'بالمدينة/المنطقة وقدم على العرض المناسب',
                                        'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                                'والخدمة مجانية',
                                        'url': 'https://www.empleosperu.gob.pe',
                                        'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-software-developer-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: desarrollador de '
                                                    'software وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                            'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                    'تسجيل، والخدمة مجانية',
                                            'url': 'https://www.empleosperu.gob.pe',
                                            'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-textile-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: industria textil وفلتر '
                                         'بالمدينة/المنطقة وقدم على العرض المناسب',
                                 'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                         'والخدمة مجانية',
                                 'url': 'https://www.empleosperu.gob.pe',
                                 'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-tour-guide-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: guía de turismo وفلتر '
                                            'بالمدينة/المنطقة وقدم على العرض المناسب',
                                    'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                            'والخدمة مجانية',
                                    'url': 'https://www.empleosperu.gob.pe',
                                    'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-truck-driver-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: conductor de camión وفلتر '
                                              'بالمدينة/المنطقة وقدم على العرض المناسب',
                                      'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، '
                                              'والخدمة مجانية',
                                      'url': 'https://www.empleosperu.gob.pe',
                                      'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-uni-engineering-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — الهندسة المدنية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-uni-engineering-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — هندسة التعدين»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-uni-engineering-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — الهندسة الكهربائية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-uni-engineering-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — الهندسة الميكانيكية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-uni-engineering-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — الهندسة الكيميائية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-uni-engineering-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دعم جامعة '
                                              'الهندسة الوطنية UNI — العمارة»، اقرأ الدعوة الحالية والموعد النهائي، '
                                              'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.fiis.uni.edu.pe/posgrado',
                                      'where': 'صفحة وحدة الدراسات العليا الرسمية Unidad de Posgrado — جامعة الهندسة '
                                               'UNI بيرو'},
 ('peru', 'peru-university-faculty-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: docente universitario '
                                                    'وفلتر بالمدينة/المنطقة وقدم على العرض المناسب',
                                            'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير '
                                                    'تسجيل، والخدمة مجانية',
                                            'url': 'https://www.empleosperu.gob.pe',
                                            'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'peru-unmsm-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — الطب»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-unmsm-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — العلوم»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-unmsm-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — الهندسة»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-unmsm-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — الحقوق»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-unmsm-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — الآداب»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-unmsm-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات عليا '
                                             'جامعة سان ماركوس — التربية»، اقرأ الدعوة الحالية والموعد النهائي، وقدم '
                                             'أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                     'url': 'https://posgrado.unmsm.edu.pe/',
                                     'where': 'بوابة الدراسات العليا الرسمية Posgrado — جامعة سان ماركوس UNMSM'},
 ('peru', 'peru-upacifico-merit-1'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — الاقتصاد»، واقرأ '
                                              'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-upacifico-merit-2'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — إدارة الأعمال»، '
                                              'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-upacifico-merit-3'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — التمويل»، واقرأ '
                                              'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-upacifico-merit-4'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — القانون»، واقرأ '
                                              'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-upacifico-merit-5'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — السياسات العامة»، '
                                              'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-upacifico-merit-6'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                              'العليا المطابقة لـ«منحة جدارة جامعة المحيط الهادئ — هندسة الأعمال»، '
                                              'واقرأ الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة '
                                              'البحث بالضبط، وتأكد من الدعوة الحالية',
                                      'url': 'https://www.up.edu.pe',
                                      'where': 'الموقع الرسمي لجامعة المحيط الهادئ Universidad del Pacífico بيرو'},
 ('peru', 'peru-welder-peru'): {'fill': 'سجل كباحث عن عمل وكمل سيرتك، وابحث بكلمة: soldador وفلتر بالمدينة/المنطقة '
                                        'وقدم على العرض المناسب',
                                'note': 'دي بوابة التوظيف العامة نفسها — مفيش رابط بحث عام مفلتر من غير تسجيل، والخدمة '
                                        'مجانية',
                                'url': 'https://www.empleosperu.gob.pe',
                                'where': 'بوابة Empleos Perú الرسمية — وزارة العمل بيرو'},
 ('peru', 'study-visa'): {'fill': 'سجل حساب واختار Calidad Migratoria Formación/Estudiante، ارفع قبول المؤسسة '
                                  'التعليمية والمستندات وادفع الرسم',
                          'note': 'منصة الإجراءات نفسها — نوع الصفة بيختار جواها',
                          'url': 'https://agenciavirtual.migraciones.gob.pe',
                          'where': 'الوكالة الافتراضية الرسمية Migraciones بيرو — صفة طالب'},
 ('peru', 'tourist-visa'): {'fill': 'اتأكد لو جنسيتك معفية من فيزا السياحة، ولو محتاجة قدم طلب صفة Turista من حسابك '
                                    'بالمستندات',
                            'note': 'منصة الإجراءات نفسها — جنسيات كتير تدخل من غير فيزا',
                            'url': 'https://agenciavirtual.migraciones.gob.pe',
                            'where': 'الوكالة الافتراضية الرسمية Migraciones بيرو — سياحة'},
 ('peru', 'visa-citizenship'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                        'المطابقة لعنوان الصفحة (الجنسية البيروفية — بيرو — المتطلبات والخطوات)، ارفع '
                                        'المستندات وادفع الرسم وتابع من حسابك',
                                'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                                'url': 'https://agenciavirtual.migraciones.gob.pe',
                                'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-family-resident'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad '
                                            'Migratoria المطابقة لعنوان الصفحة (الأسرة المقيمة Familiar Residente — '
                                            'بيرو — المتطلبات والخطوات)، ارفع المستندات وادفع الرسم وتابع من حسابك',
                                    'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                                    'url': 'https://agenciavirtual.migraciones.gob.pe',
                                    'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-independent'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                        'المطابقة لعنوان الصفحة (المهني المستقل — بيرو — المتطلبات والخطوات)، ارفع '
                                        'المستندات وادفع الرسم وتابع من حسابك',
                                'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                                'url': 'https://agenciavirtual.migraciones.gob.pe',
                                'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-investor'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                     'المطابقة لعنوان الصفحة (المستثمر Inversionista — بيرو — المتطلبات والخطوات)، '
                                     'ارفع المستندات وادفع الرسم وتابع من حسابك',
                             'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                             'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-mercosur'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                     'المطابقة لعنوان الصفحة (إقامة ميركوسور — بيرو — المتطلبات والخطوات)، ارفع '
                                     'المستندات وادفع الرسم وتابع من حسابك',
                             'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                             'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-permanent'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                      'المطابقة لعنوان الصفحة (الإقامة الدائمة Permanente — بيرو — المتطلبات '
                                      'والخطوات)، ارفع المستندات وادفع الرسم وتابع من حسابك',
                              'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                              'url': 'https://agenciavirtual.migraciones.gob.pe',
                              'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-rentista'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                     'المطابقة لعنوان الصفحة (المتقاعد وصاحب الدخل Rentista — بيرو — المتطلبات '
                                     'والخطوات)، ارفع المستندات وادفع الرسم وتابع من حسابك',
                             'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                             'url': 'https://agenciavirtual.migraciones.gob.pe',
                             'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-student'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                    'المطابقة لعنوان الصفحة (إقامة الطالب — بيرو — المتطلبات والخطوات)، ارفع المستندات '
                                    'وادفع الرسم وتابع من حسابك',
                            'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                            'url': 'https://agenciavirtual.migraciones.gob.pe',
                            'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-tourist'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad Migratoria '
                                    'المطابقة لعنوان الصفحة (السياحة والزيارة — بيرو — المتطلبات والخطوات)، ارفع '
                                    'المستندات وادفع الرسم وتابع من حسابك',
                            'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                            'url': 'https://agenciavirtual.migraciones.gob.pe',
                            'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-worker-resident'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad '
                                            'Migratoria المطابقة لعنوان الصفحة (العامل المقيم Trabajador Residente — '
                                            'بيرو — المتطلبات والخطوات)، ارفع المستندات وادفع الرسم وتابع من حسابك',
                                    'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                                    'url': 'https://agenciavirtual.migraciones.gob.pe',
                                    'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'visa-worker-temporary'): {'fill': 'سجل دخول/اعمل حساب، اختار إجراء تغيير/طلب الصفة الهجرية Calidad '
                                             'Migratoria المطابقة لعنوان الصفحة (العامل المؤقت والمنتدب — بيرو — '
                                             'المتطلبات والخطوات)، ارفع المستندات وادفع الرسم وتابع من حسابك',
                                     'note': 'دي منصة إجراءات الهجرة نفسها — نوع الصفة بيختار جواها',
                                     'url': 'https://agenciavirtual.migraciones.gob.pe',
                                     'where': 'الوكالة الافتراضية الرسمية Agencia Virtual Migraciones بيرو'},
 ('peru', 'work-visa'): {'fill': 'سجل حساب واختار Calidad Migratoria Trabajador، ارفع عقد العمل المعتمد والمستندات '
                                 'وادفع الرسم',
                         'note': 'منصة الإجراءات نفسها — نوع الصفة بيختار جواها',
                         'url': 'https://agenciavirtual.migraciones.gob.pe',
                         'where': 'الوكالة الافتراضية الرسمية Migraciones بيرو — صفة عامل'},
 ('uruguay', 'immigration'): {'fill': 'اختار نوع الإقامة المؤقتة/الدائمة واحجز موعد وقدم بالمستندات المصدقة والمترجمة',
                              'note': 'دي جهة الهجرة الرسمية — نوع الإقامة بيختار من خدماتها',
                              'url': 'https://www.gub.uy/ministerio-interior/direccion-nacional-migracion',
                              'where': 'المديرية الوطنية للهجرة الرسمية DNM أوروجواي'},
 ('uruguay', 'uruguay-accountant-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: contador وفلتر بالمدينة وقدم على '
                                                     'العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                             'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-agriculture-engineer-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: ingeniero agrónomo وفلتر '
                                                               'بالمدينة وقدم على العرض المناسب',
                                                       'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                               'مجانية',
                                                       'url': 'https://viatrabajo.mtss.gub.uy',
                                                       'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-airline-staff-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: aeropuerto وفلتر بالمدينة وقدم '
                                                        'على العرض المناسب',
                                                'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                                'url': 'https://viatrabajo.mtss.gub.uy',
                                                'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-banking-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: banca y finanzas وفلتر بالمدينة وقدم '
                                                  'على العرض المناسب',
                                          'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                          'url': 'https://viatrabajo.mtss.gub.uy',
                                          'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-chef-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: chef وفلتر بالمدينة وقدم على العرض المناسب',
                                       'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                       'url': 'https://viatrabajo.mtss.gub.uy',
                                       'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-civil-engineer-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: ingeniero civil وفلتر بالمدينة '
                                                         'وقدم على العرض المناسب',
                                                 'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                         'مجانية',
                                                 'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-construction-worker-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: construcción وفلتر بالمدينة '
                                                              'وقدم على العرض المناسب',
                                                      'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                              'مجانية',
                                                      'url': 'https://viatrabajo.mtss.gub.uy',
                                                      'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-customer-support-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: atención al cliente وفلتر '
                                                           'بالمدينة وقدم على العرض المناسب',
                                                   'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                           'مجانية',
                                                   'url': 'https://viatrabajo.mtss.gub.uy',
                                                   'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-data-analyst-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: analista de datos وفلتر بالمدينة '
                                                       'وقدم على العرض المناسب',
                                               'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                               'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-doctor-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: médico وفلتر بالمدينة وقدم على العرض '
                                                 'المناسب',
                                         'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                         'url': 'https://viatrabajo.mtss.gub.uy',
                                         'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-domestic-worker-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: trabajadora doméstica وفلتر '
                                                          'بالمدينة وقدم على العرض المناسب',
                                                  'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                          'مجانية',
                                                  'url': 'https://viatrabajo.mtss.gub.uy',
                                                  'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-electrician-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: electricista وفلتر بالمدينة وقدم '
                                                      'على العرض المناسب',
                                              'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                              'url': 'https://viatrabajo.mtss.gub.uy',
                                              'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-english-teacher-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: profesor de inglés وفلتر '
                                                          'بالمدينة وقدم على العرض المناسب',
                                                  'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                          'مجانية',
                                                  'url': 'https://viatrabajo.mtss.gub.uy',
                                                  'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-forestry-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: forestal وفلتر بالمدينة وقدم على العرض '
                                                   'المناسب',
                                           'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                           'url': 'https://viatrabajo.mtss.gub.uy',
                                           'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-hotel-manager-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: gerente de hotel وفلتر بالمدينة '
                                                        'وقدم على العرض المناسب',
                                                'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                                'url': 'https://viatrabajo.mtss.gub.uy',
                                                'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-logistics-montevideo'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: logística وفلتر بالمدينة وقدم على '
                                                       'العرض المناسب',
                                               'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                               'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-mechanic-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: mecánico وفلتر بالمدينة وقدم على العرض '
                                                   'المناسب',
                                           'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                           'url': 'https://viatrabajo.mtss.gub.uy',
                                           'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-nurse-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: enfermera وفلتر بالمدينة وقدم على العرض '
                                                'المناسب',
                                        'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                        'url': 'https://viatrabajo.mtss.gub.uy',
                                        'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — هندسة البرمجيات»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — إدارة الأعمال»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — التصميم»، اقرأ الدعوة الحالية والموعد النهائي، '
                                              'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — الاتصالات»، اقرأ الدعوة الحالية والموعد النهائي، '
                                              'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — الهندسة الإلكترونية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-ort-merit-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'جامعة ORT أوروجواي — العمارة»، اقرأ الدعوة الحالية والموعد النهائي، '
                                              'وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://www.ort.edu.uy/becas',
                                      'where': 'صفحة المنح الرسمية Becas — جامعة ORT أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-1'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — الفيزياء»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-2'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — الكيمياء»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-3'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — الرياضيات»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-4'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — البيولوجيا»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-5'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — علوم الأرض»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pedeciba-6'): {'fill': 'دور في الموقع الرسمي بكلمة: becas posgrado وافتح صفحة المنح/الدراسات '
                                             'العليا المطابقة لـ«برنامج PEDECIBA للعلوم الأساسية — المعلوماتية»، واقرأ '
                                             'الدعوة الحالية وقدم بالمستندات المطلوبة قبل الإغلاق',
                                     'note': 'مفيش صفحة منح عميقة مؤكدة وقت التدقيق — الرابط للموقع الرسمي وكلمة البحث '
                                             'بالضبط، وتأكد من الدعوة الحالية',
                                     'url': 'https://www.pedeciba.edu.uy',
                                     'where': 'الموقع الرسمي لبرنامج PEDECIBA أوروجواي'},
 ('uruguay', 'uruguay-pharmacist-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: químico farmacéutico وفلتر بالمدينة '
                                                     'وقدم على العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                             'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-public-sector-uruguay'): {'fill': 'ابحث في النداءات المفتوحة بكلمة: llamados públicos، افتح '
                                                        'النداء واقرأ الشروط وقدم من حسابك قبل الإغلاق',
                                                'note': 'دي بوابة مسابقات الوظائف الحكومية نفسها — كل نداء ليه موعد '
                                                        'إغلاق',
                                                'url': 'https://www.uruguayconcursa.gub.uy',
                                                'where': 'بوابة Uruguay Concursa الرسمية — وظائف القطاع العام'},
 ('uruguay', 'uruguay-renewable-engineer-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: energías renovables وفلتر '
                                                             'بالمدينة وقدم على العرض المناسب',
                                                     'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                             'مجانية',
                                                     'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-researcher-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: investigador وفلتر بالمدينة وقدم على '
                                                     'العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                             'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-retail-manager-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: gerente de tienda وفلتر بالمدينة '
                                                         'وقدم على العرض المناسب',
                                                 'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                         'مجانية',
                                                 'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-sales-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: ventas وفلتر بالمدينة وقدم على العرض '
                                                'المناسب',
                                        'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                        'url': 'https://viatrabajo.mtss.gub.uy',
                                        'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-school-teacher-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: docente وفلتر بالمدينة وقدم على '
                                                         'العرض المناسب',
                                                 'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                         'مجانية',
                                                 'url': 'https://viatrabajo.mtss.gub.uy',
                                                 'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-software-developer-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: desarrollador de software '
                                                             'وفلتر بالمدينة وقدم على العرض المناسب',
                                                     'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                             'مجانية',
                                                     'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-tour-guide-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: guía de turismo وفلتر بالمدينة وقدم '
                                                     'على العرض المناسب',
                                             'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                             'url': 'https://viatrabajo.mtss.gub.uy',
                                             'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-truck-driver-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: chofer de camión وفلتر بالمدينة '
                                                       'وقدم على العرض المناسب',
                                               'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                               'url': 'https://viatrabajo.mtss.gub.uy',
                                               'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-ucu-merit-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — إدارة الأعمال»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-ucu-merit-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — القانون»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-ucu-merit-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — علم النفس»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-ucu-merit-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — الهندسة»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-ucu-merit-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — الاتصالات»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-ucu-merit-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«منحة جدارة '
                                              'الجامعة الكاثوليكية UCU — التربية»، اقرأ الدعوة الحالية والموعد '
                                              'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                      'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز الورق',
                                      'url': 'https://postgrados.ucu.edu.uy/programas/postgrados',
                                      'where': 'برامج ومنح الدراسات العليا الرسمية — الجامعة الكاثوليكية UCU أوروجواي '
                                               '(منح Líderes del Futuro)'},
 ('uruguay', 'uruguay-udelar-graduate-1'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — الطب»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-udelar-graduate-2'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — الهندسة»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-udelar-graduate-3'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — العلوم»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-udelar-graduate-4'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — الحقوق»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-udelar-graduate-5'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — العلوم الاجتماعية»، اقرأ الدعوة '
                                                    'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة قبل '
                                                    'الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-udelar-graduate-6'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق لـ«دراسات '
                                                    'عليا Udelar شبه المجانية — الزراعة»، اقرأ الدعوة الحالية والموعد '
                                                    'النهائي، وقدم أونلاين بالمستندات المطلوبة قبل الإغلاق',
                                            'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل تجهيز '
                                                    'الورق',
                                            'url': 'https://www.posgrados.udelar.edu.uy/portada.php',
                                            'where': 'بوابة الدراسات العليا الرسمية Posgrados — جامعة الجمهورية Udelar '
                                                     'أوروجواي'},
 ('uruguay', 'uruguay-university-faculty-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: docente universitario وفلتر '
                                                             'بالمدينة وقدم على العرض المناسب',
                                                     'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة '
                                                             'مجانية',
                                                     'url': 'https://viatrabajo.mtss.gub.uy',
                                                     'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('uruguay', 'uruguay-welder-uruguay'): {'fill': 'سجل وكمل ملفك، وابحث بكلمة: soldador وفلتر بالمدينة وقدم على العرض '
                                                 'المناسب',
                                         'note': 'دي بوابة التوظيف العامة نفسها — التسجيل أولًا، والخدمة مجانية',
                                         'url': 'https://viatrabajo.mtss.gub.uy',
                                         'where': 'بوابة Vía Trabajo الرسمية — وزارة العمل أوروجواي'},
 ('usa', 'immigration'): {'fill': 'اختار فئة الهجرة المناسبة (عائلة/عمل/استثمار/قرعة) واتبع خطوات الالتماس ثم المقابلة '
                                  'القنصلية أو تعديل الوضع',
                          'note': 'الهجرة الدائمة ليها فئات محددة قانونًا — مفيش تقديم عام واحد',
                          'url': 'https://www.uscis.gov/green-card',
                          'where': 'صفحة الجرين كارد الرسمية USCIS'},
 ('usa', 'investment-visa'): {'fill': 'اختار فئة المستثمر EB-5 من القائمة واقرأ مبلغ الاستثمار وخلق الوظائف، وقدم '
                                      'الالتماس I-526E عبر محامي هجرة',
                              'note': 'احذر مشاريع EB-5 الوهمية — تحقق من المركز الإقليمي في قائمة USCIS',
                              'url': 'https://www.uscis.gov/green-card/green-card-eligibility-categories',
                              'where': 'فئات أهلية الجرين كارد الرسمية USCIS — منها المستثمر EB-5'},
 ('usa', 'study-visa'): {'fill': 'هات قبول جامعة معتمدة ونموذج I-20، ادفع رسم SEVIS، املأ DS-160، واحجز مقابلة السفارة',
                         'note': 'دي صفحة نوع الفيزا نفسه مش الصفحة العامة',
                         'url': 'https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html',
                         'where': 'صفحة فيزا الطالب F/M الرسمية — وزارة الخارجية الأمريكية'},
 ('usa', 'tourist-visa'): {'fill': 'اقرأ شروط B1/B2، املأ DS-160 على CEAC، ادفع رسم MRV، واحجز مقابلة السفارة/القنصلية',
                           'note': 'دي صفحة نوع الفيزا نفسه مش الصفحة العامة',
                           'url': 'https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html',
                           'where': 'صفحة فيزا الزائر B1/B2 الرسمية — وزارة الخارجية الأمريكية'},
 ('usa', 'usa-topup-emory-woodruff-scholarship'): {'fill': 'من الصفحة دي اختار برنامج/منحة الدراسات العليا المطابق '
                                                           'لـ«منحة Woodruff الكاملة في Emory University»، اقرأ الدعوة '
                                                           'الحالية والموعد النهائي، وقدم أونلاين بالمستندات المطلوبة '
                                                           'قبل الإغلاق',
                                                   'note': 'تأكد من موعد الدعوة الحالية وشروط الجنسية على الصفحة قبل '
                                                           'تجهيز الورق',
                                                   'url': 'https://apply.emory.edu/financial-aid/scholar-program',
                                                   'where': 'صفحة برامج المنح الرسمية Scholar Programs (منحة Woodruff) '
                                                            '— جامعة Emory'},
 ('usa', 'visa-dv-lottery'): {'fill': ['لما التسجيل يفتح رسميًا، ادخل على الموقع الرسمي dvprogram.state.gov بس واملأ نموذج الدخول E-DV ببياناتك زي جواز سفرك بالحرف',
                                        'ارفع صورة شخصية حديثة مطابقة للمواصفات الرسمية بالحرف — أغلب الاستبعاد بييجي من الصورة',
                                        'راجع كل البيانات قبل الإرسال — التسجيل المكرر أو غلطة في البيانات بتلغي طلبك',
                                        'ادفع رسم التسجيل الرسمي 1 دولار بس من نفس الموقع الرسمي واحتفظ بالإيصال',
                                        'احفظ رقم التأكيد (Confirmation Number) في مكان آمن — هو الطريقة الوحيدة لمعرفة النتيجة',
                                        'تابع النتيجة على نفس الموقع الرسمي برقم التأكيد لما تظهر في مايو'],
                              'note': 'رسم التسجيل 1 دولار بس على الموقع الرسمي من قرعة DV-2027 — أي موقع يطلب مبلغ أكبر أو يسجلك من موقع تاني نصب. التسجيل لسه ما فتحش، فتابع الفتح الرسمي هنا بس',
                              'btn': '🎰 التسجيل مغلق حاليًا — تابع الفتح الرسمي من موقع القرعة',
                              'head': '🎰 قرعة الهجرة DV — التسجيل مغلق حاليًا، وده اللينك الرسمي للمتابعة',
                              'url': 'https://dvprogram.state.gov/',
                              'where': 'موقع قرعة التنوع الرسمي DV Lottery — وزارة الخارجية الأمريكية'},
 ('usa', 'work-visa'): {'fill': 'اختار فئة العمل المناسبة (مؤقت/دائم)، صاحب الشغل الأمريكي بيقدم الالتماس أولًا، وبعد '
                                'الموافقة تكمل DS-160 والمقابلة في السفارة',
                        'note': 'معظم فيز العمل محتاجة صاحب شغل/راعٍ أمريكي يبدأ',
                        'url': 'https://www.uscis.gov/working-in-the-united-states',
                        'where': 'صفحة العمل في أمريكا الرسمية USCIS'}}
