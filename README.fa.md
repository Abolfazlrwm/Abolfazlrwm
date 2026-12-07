<div dir="rtl">

# ابوالفضل رنجبران

**مهندس فول‌استک، هوش مصنوعی و DevOps** · اصفهان، ایران · علوم کامپیوتر، دانشگاه صنعتی اصفهان  
[English](https://github.com/Abolfazlrwm/Abolfazlrwm/blob/main/README.md) · [LinkedIn](https://www.linkedin.com/in/abolfazl-ranjbaran-8307b1353/) · [دموهای Hugging Face](https://huggingface.co/Abol0pati) · [ایمیل](mailto:ranjbaran.ar85@gmail.com)

برای فارسی‌زبان‌ها نرم‌افزار می‌سازم و روی زیرساخت پشت آن هم کار می‌کنم. دو نمونه از مسئله‌هایی که دنبالش رفته‌ام: چطور می‌شود پیام صوتی را بدون آپلود به متن تبدیل کرد؟ و اگر دو نفر هم‌زمان یک نوبت را رزرو کنند، بک‌اند چطور جلوی ثبت دوباره را می‌گیرد؟

## پروژه‌های منتخب

**[نوبت](https://github.com/Abolfazlrwm/nobat)** — سامانهٔ نوبت‌دهی برای کسب‌وکارهای فارسی‌زبان. مشتری زمان را در تقویم شمسی انتخاب می‌کند؛ بک‌اند Laravel رکورد پرسنل را هنگام ثبت رزرو قفل می‌کند تا یک نوبت به دو نفر نرسد. رابط رزرو با Vue 3 ساخته شده و پرداخت در محیط آزمایشی زرین‌پال قابل امتحان است.  
[تصویر صفحهٔ رزرو](https://github.com/Abolfazlrwm/nobat/blob/main/docs/screenshots/home.png)

**[سخن](https://github.com/Abolfazlrwm/sokhan)** — پیام صوتی فارسی را به متن یا زیرنویس تبدیل می‌کند. در نسخهٔ مرورگر، صدا از دستگاه خارج نمی‌شود؛ نسخهٔ خودمیزبان با FastAPI امکان جست‌وجو در آرشیو متن‌ها را هم می‌دهد.  
[تبدیل یک نمونهٔ صوتی به متن](https://huggingface.co/spaces/Abol0pati/sokhan-fa-demo)

**[یادگیری ماشین](https://github.com/Abolfazlrwm/Machine-Learning)** — دو نمونه برای دیدن سازوکار مدل‌های زبانی: در دستیار فارسی می‌توان پاسخ را تا قطعه‌متن‌هایی دنبال کرد که جست‌وجوی ترکیبی پیدا کرده؛ در TinyGPT می‌توان با ترنسفورمری متن تولید کرد که موتور مشتق‌گیری خودکارش را با NumPy نوشته‌ام.  
[دموی دستیار فارسی](https://huggingface.co/spaces/Abol0pati/farsi-rag-assistant) · [دموی TinyGPT](https://huggingface.co/spaces/Abol0pati/tiny-gpt-fa)

**[DocuBot](https://github.com/Abolfazlrwm/docubot)** — از PDFهای بارگذاری‌شده سؤال بپرسید و از هر ارجاع به صفحهٔ منبع برسید. Django و Celery پردازش سند را انجام می‌دهند؛ جست‌وجوی متنی PostgreSQL و جست‌وجوی برداری pgvector قطعه‌های مرتبط را پیدا می‌کنند و API پاسخ را به‌تدریج همراه با ارجاع می‌فرستد.  
[مستندات پروژه](https://abolfazlrwm.github.io/docubot/)

**[FlowForge](https://github.com/Abolfazlrwm/flowforge)** — موتور اجرای کارهای وابسته به هم. اگر یک اجراکننده از دسترس خارج شود، مهلت اجرای آن تمام می‌شود؛ شناسهٔ کنترل مالکیت مانع می‌شود که اجرای قدیمی نتیجهٔ اجرای جایگزین را بازنویسی کند. با Django، PostgreSQL و RabbitMQ ساخته شده و برای استقرار، چارت Helm دارد.  
[مستندات موتور اجرا](https://abolfazlrwm.github.io/flowforge/)

**[MyGit](https://github.com/Abolfazlrwm/My-Git)** — یک سیستم کنترل نسخهٔ محلی که از صفر با C++17 نوشته‌ام. می‌توان مسیر یک کامیت را از ذخیره‌شدن اشیا با SHA-256 تا مقایسهٔ تغییرات و ادغام سه‌طرفه دنبال کرد. هدفش یادگیری سازوکار Git است، نه جایگزینی آن.  
[نسخه‌های منتشرشده](https://github.com/Abolfazlrwm/My-Git/releases/latest)

## مهارت‌ها در عمل

| حوزه | ابزارهایی که استفاده می‌کنم | نمونهٔ استفاده |
| --- | --- | --- |
| توسعهٔ فول‌استک | PHP, Laravel, Vue, TypeScript, Next.js, Django, HTMX | [Nobat](https://github.com/Abolfazlrwm/nobat) · [Football Battle Arena](https://github.com/Abolfazlrwm/football-battle-arena) · [GrowthPlanner](https://github.com/Abolfazlrwm/growthplanner) |
| یادگیری ماشین و پردازش زبان | Python, NumPy, scikit-learn, FastAPI, Whisper, RAG, pgvector | [TinyGPT & RAG](https://github.com/Abolfazlrwm/Machine-Learning) · [Sokhan](https://github.com/Abolfazlrwm/sokhan) · [DocuBot](https://github.com/Abolfazlrwm/docubot) |
| سیستم‌های توزیع‌شده | Go, gRPC, Redis, RabbitMQ, PostgreSQL | [FlowForge](https://github.com/Abolfazlrwm/flowforge) · [RateGate](https://github.com/Abolfazlrwm/rategate) |
| استقرار و نگهداری سرویس | Docker Compose, GitHub Actions, Helm, Prometheus | [StackSmith](https://github.com/Abolfazlrwm/stacksmith) · [FlowForge](https://github.com/Abolfazlrwm/flowforge) |
| برنامه‌نویسی سیستم | C++17, Qt, SQLite | [MyGit](https://github.com/Abolfazlrwm/My-Git) · [IUT Food](https://github.com/Abolfazlrwm/IUT_Food) · [Car Rental System](https://github.com/Abolfazlrwm/Car-Rental-System) |

## پروژه‌های دیگر

<details>
<summary>فهرست بقیهٔ نمونه‌کارها به تفکیک موضوع</summary>

### محصولات فارسی و برنامه‌های وب

- [نسیم](https://github.com/Abolfazlrwm/Nasim) — فهرست شهرهای ایران، پیش‌بینی هوا و دسترسی آفلاین به شعر حافظ.
- [GrowthPlanner](https://github.com/Abolfazlrwm/growthplanner) — برنامه‌ریز روزانهٔ دوزبانه با تقویم شمسی، Django و HTMX.
- [IUT Food](https://github.com/Abolfazlrwm/IUT_Food) — سامانهٔ سفارش غذای دانشگاه با کلاینت Qt، سرور C++ و ذخیره‌سازی آفلاین در SQLite.
- [Football Battle Arena](https://github.com/Abolfazlrwm/football-battle-arena) — شبیه‌ساز مسابقه با Next.js؛ با همان بذر تصادفی، حتی دقیقهٔ گل‌ها هم قابل بازپخش است.
- [تباه](https://github.com/Abolfazlrwm/tabah) — افزونهٔ Chrome برای اندازه‌گیری زمان مرور فعال، بدون ارسال تاریخچه به سرور.

### هوش مصنوعی، ارزیابی و پیش‌بینی

- [PersianEval](https://github.com/Abolfazlrwm/persianeval) — بنچمارک مدل‌های زبانی برای ظرافت‌های فارسی، از نیم‌فاصله تا زبان محاوره و اصطلاحات.
- [ForecastForge](https://github.com/Abolfazlrwm/forecastforge) — ارزیابی پیش‌بینی سری زمانی بدون نشت دادهٔ آینده به آموزش، همراه با پایش تغییر توزیع داده‌ها (بتا).
- [NexusAgent](https://github.com/Abolfazlrwm/nexusagent) — هستهٔ اجرای عامل‌های هوش مصنوعی با کتابخانهٔ استاندارد Python و رابط‌های همگام و ناهمگام.
- [NexusHub](https://github.com/Abolfazlrwm/NexusHub) — پلتفرمی در مرحلهٔ آلفا بر پایهٔ NexusAgent، با درگاه FastAPI، کلیدهای API و ثبت گام‌های هر اجرا.

### زیرساخت، شبکه و امنیت دفاعی

- [StackSmith](https://github.com/Abolfazlrwm/stacksmith) — استقرار DocuBot روی یک سرور مجازی، با انتشار آبی‌ـ‌سبز، پایش سرویس و تمرین بازیابی نسخهٔ پشتیبان.
- [RateGate](https://github.com/Abolfazlrwm/rategate) — محدودسازی توزیع‌شدهٔ نرخ درخواست برای سرویس‌های Go با Redis، REST و gRPC.
- [SecureSync](https://github.com/Abolfazlrwm/SecureSync) — همگام‌سازی رمزنگاری‌شدهٔ همتا‌به‌همتا که به‌جای کل فایل، قطعه‌های تغییر‌یافته را منتقل می‌کند.
- [NetScope](https://github.com/Abolfazlrwm/netscope) — عیب‌یابی شبکه با تفکیک «خرابی ثبت‌شده» از «نبود داده برای تشخیص».
- [Live Attack Map](https://github.com/Abolfazlrwm/live-attack-map) — داشبورد نمایش داده‌های هانی‌پات SSH روی نقشه، همراه با حالت دموی آفلاین.
- [Security](https://github.com/Abolfazlrwm/Security) — ابزارهای Python و Go برای ارزیابی امنیتی مجاز و گزارش ممیزی.

### ابزارهای توسعه و علوم کامپیوتر

- [Devloom](https://github.com/Abolfazlrwm/Devloom) — بررسی فقط‌خواندنی پروژه در VS Code و CI؛ راه‌حل پیشنهاد می‌دهد، اما آن را اجرا نمی‌کند.
- [hyperfinder](https://github.com/Abolfazlrwm/hyperfinder) — جست‌وجوی موازی فایل در C++17 با تعداد ثابتی اجراکننده و تشخیص حلقه در پیوندهای نمادین.
- [سامانهٔ اجارهٔ خودرو](https://github.com/Abolfazlrwm/Car-Rental-System) — سامانهٔ اجارهٔ خودرو در C++17 با پیاده‌سازی دستی درخت، جدول هش، هیپ و فهرست پیوندی.
- [Awesome Scripts](https://github.com/Abolfazlrwm/awesome-scripts) — مجموعهٔ گردآوری‌شدهٔ ربات‌های تلگرام، ابزارهای وب و برنامه‌های دسکتاپ با فهرست فارسی و انگلیسی.

</details>

## تماس و لینک‌ها

- **ایمیل:** [ranjbaran.ar85@gmail.com](mailto:ranjbaran.ar85@gmail.com)
- **ایمیل نگهداری پروژهٔ نسیم:** [abolfazlranjbaran.dev@gmail.com](mailto:abolfazlranjbaran.dev@gmail.com)
- **LinkedIn:** [ابوالفضل رنجبران](https://www.linkedin.com/in/abolfazl-ranjbaran-8307b1353/) · **تلگرام:** [@Abolfazl_rwm](https://t.me/Abolfazl_rwm)
- **GitHub:** [@Abolfazlrwm](https://github.com/Abolfazlrwm) · **Hugging Face:** [Abol0pati](https://huggingface.co/Abol0pati)
- **منابع پروژه‌ها:** [مستندات یادگیری ماشین](https://abolfazlrwm.github.io/Machine-Learning/) · [جدول نتایج PersianEval](https://abolfazlrwm.github.io/persianeval/) · [مستندات نسیم](https://abolfazlrwm.github.io/Nasim/)

</div>
