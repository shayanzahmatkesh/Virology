# پورتال جامع ویروس‌شناسی پزشکی

مجموعه‌ای یکپارچه، دوزبانه (فارسی/انگلیسی) و مبحث‌محور برای یادگیری و مرور ویروس‌شناسی پزشکی، همراه با مایندمپ اختصاصی هر جلسه و خروجی آمادهٔ PNG، PDF و Word (سایز A4 افقی).

**دانشگاه علوم پزشکی سمنان • دانشکدهٔ پزشکی • گروه میکروب‌شناسی**
استاد: دکتر هادی غفاری • نویسندگان: شایان زحمت‌کش، ستایش جاویدپور

## محتوا و امکانات

- **۱۶ مبحث آموزشی** کامل و دسته‌بندی‌شده
- **۱۲۵ بخش (فصل)** دوزبانه با جداول و نکات امتحانی
- **۲۸۰ سؤال چهارگزینه‌ای (سؤالات استاد + سؤالات علوم پایه)** لینک‌دار (سؤالات استاد + سؤالات تألیفی گسترده با پاسخ تشریحی)
- **۲۵۳ تصویر و شکل علمی** (شامل ۳۲ نمودار برداری SVG اصلاح‌شده و تکمیلی)
- **۱۶ مایندمپ تعاملی اختصاصی** (قابل باز شدن در تب جدید برای هر جلسه) با امکان زوم، جابه‌جایی، باز/بسته‌کردن شاخه‌ها و دانلود مستقیم در سه فرمت **PNG**، **PDF (A4 افقی)** و **Word `.docx` (A4 افقی)**
- **پشتیبانی واقعی از دکمهٔ بازگشت (Back/Forward)** در موبایل و دسکتاپ با استفاده از Browser History API
- **خلاصه‌های شب‌امتحانی** برای هر مبحث

## تکمیل و اصلاح بانک شکل‌ها

- همهٔ بخش‌های آموزشی دست‌کم یک شکل علمی دارند.
- تمام ۲۲ نمودار برداری قبلی در `figures/supplemental/` از نظر چیدمان، هم‌پوشانی متن با شماره، سرریز افقی/عمودی، ابعاد فلش‌ها و دقت علمی (از جمله منحنی سرولوژی IgM/IgG) بازسازی و اعتبارسنجی شدند.
- ۱۰ دیاگرام علمی برداری جدید (چرخهٔ تکثیر، تبدیل پریون، نهفتگی هرپس، تروپیسم B19، پاتوژنز ACE2 کرونا، چرخهٔ CCHF هیالوما، ماتریس VHF، پروتکل PEP هاری، مقایسهٔ سرولوژی هپاتیت B حاد/مزمن و اهداف داروهای ART در HIV) به مباحث اضافه شد.
- فهرست منابع و انتساب تصاویر در `منابع-شکل‌های-افزوده.md` آمده است.

## ساختار فایل‌ها و زبان‌های پروژه

این پروژه از ترکیب **Python**، **JavaScript**، **TypeScript**، **CSS**، **HTML**، **PowerShell**، **Shell** و **Makefile** بهره می‌برد:

```
index.html                      پورتال اصلی (مباحث، خلاصه، آزمون و History API)
mindmap.html                    صفحهٔ اختصاصی مایندمپ تعاملی هر ۱۶ جلسه (تب جداگانه)
css/style.css                   قالب اصلی پورتال (تم سبز جنگلی، روشن/تیره)
css/mindmap.css                 استایل صفحهٔ مایندمپ تعاملی و چاپ A4 افقی
js/app.js                       موتور اصلی پورتال + مسیریابی History API
js/mindmap-data.js              ساختار داده‌های مایندمپ هر ۱۶ جلسه (دوزبانه)
js/mindmap.js                   موتور تعاملی مایندمپ و دانلود دوحالته (API / استاتیک)
js/modules/catalog.js           فهرست مباحث برای بارگذاری تدریجی
js/modules/mod01..16.js         داده‌های هر مبحث (متن، تصاویر، خلاصه و سؤالات)
python/server.py                سرور محلی پایتون + REST API دانلود مایندمپ
python/generate_mindmaps.py     تولیدکنندهٔ خروجی PNG، PDF و Word (A4 افقی)
python/fix_svgs.py              اصلاح، بازسازی و اعتبارسنجی نمودارهای SVG
python/expand_questions.py      افزودن و همگام‌سازی سؤالات تألیفی دوزبانه
python/validate_portal.py       اسکریپت اعتبارسنجی کامل پروژه
src/types/portal.ts             تعاریف TypeScript ساختار داده‌های پورتال
scripts/build.ps1               اسکریپت PowerShell ساخت و اجرای پروژه در ویندوز
scripts/serve.sh                اسکریپت Bash اجرای سرور محلی
Makefile                        دستورهای استاندارد ساخت و اعتبارسنجی
exports/mindmaps/mod01..16/     خروجی آمادهٔ PNG، PDF و Word (A4 افقی) برای GitHub Pages
figures/                        تصاویر و نمودارهای علمی
```

## اجرا

### ۱. اجرا با سرور پایتون (پیشنهادی — همراه با API تولید لحظه‌ای مایندمپ)

```bash
pip install -r requirements.txt
python python/server.py
```

سپس در مرورگر: `http://127.0.0.1:8000`

### ۲. بازسازی نمودارها و خروجی‌های مایندمپ

```bash
python python/fix_svgs.py
python python/generate_mindmaps.py
python python/validate_portal.py
```

### ۳. انتشار روی GitHub Pages

1. همهٔ محتوای این پوشه (از جمله `.nojekyll` و پوشهٔ `exports/mindmaps/`) را در ریشهٔ مخزن قرار دهید.
2. در تنظیمات مخزن: **Settings → Pages → Source: Deploy from a branch** و شاخهٔ `main` و پوشهٔ `/ (root)` را انتخاب کنید.
3. در حالت استاتیک GitHub Pages، دکمه‌های دانلود مایندمپ به‌طور خودکار از فایل‌های آمادهٔ `exports/mindmaps/` استفاده می‌کنند و بدون نیاز به سرور پایتون کار می‌کنند.

## English

A comprehensive, bilingual (Persian/English), module-based medical virology learning portal from Semnan University of Medical Sciences (SEMUMS). Features 16 thematic modules, 125 bilingual sections, 280 linked interactive MCQs (Professor + Basic Sciences) with explanations, 253 scientific figures (including 32 validated vector schematics), 16 dedicated interactive mindmaps with pre-built and Python-generated PNG, PDF, and Word (.docx) exports in A4 landscape format, and full Browser History API back/forward navigation. Run locally with `python python/server.py` or publish directly on GitHub Pages.

## استفاده

این مجموعه برای استفادهٔ آموزشی تهیه شده است. در صورت استفاده یا اقتباس، منابع و نویسندگان را ذکر کنید.
