/* ==========================================================================
   MEDICAL VIROLOGY PORTAL — 16-SESSION MINDMAP DATA (js/mindmap-data.js)
   Instructor: Dr. Hadi Ghaffari | Authors: Shayan Zahmatkesh, Setayesh Javidpour | SEMUMS
   ========================================================================== */
window.VIRO_MINDMAPS = {
  mod1: {
    id: "mod1",
    fileKey: "mod01",
    order: 1,
    titleFa: "مبحث ۱: مبانی ویروس‌شناسی ۱",
    titleEn: "Module 1: Virology Foundations I",
    subtitleFa: "ماهیت، ساختار، طبقه‌بندی و تکثیر ویروس‌ها",
    subtitleEn: "Nature, Structure, Taxonomy & Replication",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ماهیت و تفاوت با باکتری",
        titleEn: "Nature & vs. Bacteria",
        items: [
          { fa: "انگل اجباری داخل‌سلولی (بدون ریبوزوم و ATP)", en: "Obligate intracellular parasite (no ribosomes/ATP)" },
          { fa: "ژنوم فقط DNA یا RNA (هرگز هر دو هم‌زمان)", en: "Either DNA or RNA genome (never both)" },
          { fa: "تکثیر با مونتاژ اجزا (فاقد تقسیم دوتایی)", en: "Replication by assembly (no binary fission)" },
          { fa: "فیلترپذیر، مقاوم به آنتی‌بیوتیک‌ها، اندازه ۲۰–۳۰۰ nm", en: "Filterable, antibiotic-resistant, 20–300 nm" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "ساختار ویریون و تقارن",
        titleEn: "Virion Structure & Symmetry",
        items: [
          { fa: "نوکلئوکپسید = ژنوم + کپسید پروتئینی (کپسومر)", en: "Nucleocapsid = genome + protein capsid" },
          { fa: "تقارن بیست‌وجهی (Icosahedral): ۲۰ وجه، ۱۲ رأس", en: "Icosahedral symmetry: 20 faces, 12 vertices" },
          { fa: "تقارن مارپیچی (Helical): عمدتاً RNAهای پوشش‌دار", en: "Helical symmetry: mostly enveloped RNA viruses" },
          { fa: "پوشش لیپیدی (Envelope): حساس به اتر، صفرا، خشکی", en: "Lipid envelope: sensitive to ether, bile, drying" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "طبقه‌بندی و ژنوم (بالتیمور)",
        titleEn: "Baltimore Classification",
        items: [
          { fa: "گروه I (dsDNA) و II (ssDNA — فقط پارووویریده)", en: "Group I (dsDNA) & II (ssDNA — Parvoviridae only)" },
          { fa: "گروه III (dsRNA — رئوویریده/روتاویروس)", en: "Group III (dsRNA — Reoviridae / Rotavirus)" },
          { fa: "گروه IV (+ssRNA: ترجمهٔ مستقیم) و V (−ssRNA: نیازمند RdRp)", en: "Group IV (+ssRNA) & V (−ssRNA: carries RdRp)" },
          { fa: "گروه VI (رترو: RT) و VII (هپادنا: dsDNA با واسطهٔ RNA)", en: "Group VI (Retro: RT) & VII (Hepadna: RNA intermediate)" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "مراحل چرخهٔ تکثیر",
        titleEn: "Replication Cycle",
        items: [
          { fa: "۱. اتصال (Attachment) اختصاصی به گیرنده ← تعیین تروپیسم", en: "1. Specific receptor attachment → determines tropism" },
          { fa: "۲. ورود (ادغام یا اندوسیتوز) و ۳. پوشش‌برداری (Uncoating)", en: "2. Entry (fusion/endocytosis) & 3. Uncoating" },
          { fa: "دورهٔ خفا (Eclipse): عدم وجود ویریون عفونی کامل در سلول", en: "Eclipse phase: no intact infectious virions inside cell" },
          { fa: "سنتز ماکرومولکول، مونتاژ و رهایش (لیز یا جوانه‌زنی)", en: "Macromolecule synthesis, assembly & release (lysis/budding)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "استثناهای امتحانی کلیدی",
        titleEn: "High-Yield Exceptions",
        items: [
          { fa: "تکثیر DNA در سیتوپلاسم ← فقط پاکس‌ویروس‌ها (Poxviridae)", en: "Cytoplasmic DNA replication → Poxviridae only" },
          { fa: "تکثیر RNA در هسته ← آنفلوانزا و رتروویروس‌ها", en: "Nuclear RNA replication → Influenza & Retroviruses" },
          { fa: "DNAهای بدون پوشش: پاروو، پاپیلوما، پولیوما، آدنو", en: "Naked DNA viruses: Parvo, Papilloma, Polyoma, Adeno" },
          { fa: "RNAهای بدون پوشش: پیکورنا، کالیسی، رئو، هپه‌ویریده", en: "Naked RNA viruses: Picorna, Calici, Reo, Hepeviridae" }
        ]
      }
    ]
  },

  mod2: {
    id: "mod2",
    fileKey: "mod02",
    order: 2,
    titleFa: "مبحث ۲: مبانی ویروس‌شناسی ۲",
    titleEn: "Module 2: Virology Foundations II",
    subtitleFa: "پاتوژنز، ایمنی، تشخیص، ضدویروس‌ها، واکسن‌ها و پریون‌ها",
    subtitleEn: "Pathogenesis, Immunity, Antivirals, Vaccines & Prions",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "پاتوژنز و تروپیسم",
        titleEn: "Pathogenesis & Tropism",
        items: [
          { fa: "مراحل: ورود، تکثیر موضعی، ویرمی اولیه/ثانویه، اندام هدف", en: "Steps: entry, local replication, primary/secondary viremia" },
          { fa: "تروپیسم وابسته به گیرندهٔ سطحی، پروتئازها و فاکتورهای رونویسی", en: "Tropism depends on receptors, proteases & host factors" },
          { fa: "آسیب مستقیم (لیز، سنسیشیوم، اجسام انکلوزیونی) یا ایمونوپاتولوژی", en: "Direct CPE (lysis, syncytia, inclusions) vs. immunopathology" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "ایمنی ذاتی و اکتسابی",
        titleEn: "Innate & Adaptive Immunity",
        items: [
          { fa: "اینترفرون تیپ I (IFN-α/β): القای حالت ضدویروسی (PKR، RNase L)", en: "Type I IFN (α/β): induces antiviral state (PKR, RNase L)" },
          { fa: "سلول‌های NK: حذف سلول‌های با کاهش MHC-I در ساعات اولیه", en: "NK cells: kill MHC-I-downregulated infected cells early" },
          { fa: "ایمنی هومورال: آنتی‌بادی خنثی‌کننده (IgA مخاطی، IgG سرمی)", en: "Humoral: neutralizing Ab (mucosal IgA, serum IgG)" },
          { fa: "ایمنی سلولی: لنفوسیت‌های CD8+ CTL برای پاک‌سازی سلول آلوده", en: "Cellular: CD8+ CTLs clear intracellularly infected cells" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "الگوهای عفونت ویروسی",
        titleEn: "Infection Patterns",
        items: [
          { fa: "حاد (Acute): تکثیر سریع و پاک‌سازی کامل (آنفلوانزا، راینو)", en: "Acute: rapid replication & clearance (Influenza, Rhino)" },
          { fa: "نهفته (Latent): ژنوم خاموش و عود دوره‌ای (HSV، VZV)", en: "Latent: silent genome with periodic reactivation (HSV, VZV)" },
          { fa: "مزمن (Chronic): تولید مداوم ویروس (HBV، HCV، HIV)", en: "Chronic: continuous shedding (HBV, HCV, HIV)" },
          { fa: "ترانسفورماسیون و سرطان‌زایی (HPV، EBV، HBV، HTLV-1)", en: "Oncogenic transformation (HPV, EBV, HBV, HTLV-1)" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "ضدویروس‌ها و واکسن‌ها",
        titleEn: "Antivirals & Vaccines",
        items: [
          { fa: "آنالوگ‌های نوکلئوزیدی: آسیکلوویر (نیاز به TK ویروسی)، رمدسیویر", en: "Nucleoside analogs: Acyclovir (viral TK), Remdesivir" },
          { fa: "مهارکنندهٔ پروتئاز (HIV/HCV)، اینتگراز و نورآمینیداز (اوسلتامیویر)", en: "Protease, Integrase & Neuraminidase (Oseltamivir) inhibitors" },
          { fa: "واکسن زندهٔ ضعیف‌شده (MMR، OPV): ایمنی قوی ولی منع در بارداری/نقص ایمنی", en: "Live attenuated (MMR, OPV): strong immunity, avoid in pregnancy" },
          { fa: "کشته‌شده (IPV، هاری)، زیرواحدی (HBV، HPV) و mRNA (کووید ۱۹)", en: "Inactivated (IPV, Rabies), Subunit (HBV, HPV) & mRNA" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "پریون‌ها و ویروئیدها",
        titleEn: "Prions & Viroids",
        items: [
          { fa: "پریون: صرفاً پروتئین فاقد اسید نوکلئیک؛ تبدیل PrPᶜ (α) ← PrPˢᶜ (β)", en: "Prion: protein-only, no nucleic acid; PrPᶜ (α) → PrPˢᶜ (β)" },
          { fa: "مقاوم به اتوکلاو معمولی، UV و پروتئاز؛ فاقد التهاب در مغز", en: "Resistant to standard autoclave, UV & proteases; no inflammation" },
          { fa: "بیماری‌ها: CJD، vCJD، کورو، FFI؛ نمای اسفنجی (Spongiform)", en: "Diseases: CJD, vCJD, Kuru, FFI; spongiform encephalopathy" }
        ]
      }
    ]
  },

  mod3: {
    id: "mod3",
    fileKey: "mod03",
    order: 3,
    titleFa: "مبحث ۳: هرپس‌ویریده (Herpesviridae)",
    titleEn: "Module 3: Herpesviridae",
    subtitleFa: "HSV-1/2، VZV، EBV، CMV و HHV-6/7/8",
    subtitleEn: "HSV-1/2, VZV, EBV, CMV & HHV-6/7/8",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ویژگی‌های مشترک و نهفتگی",
        titleEn: "Shared Features & Latency",
        items: [
          { fa: "dsDNA خطی بزرگ، کپسید بیست‌وجهی، تگومنت و پوشش از غشای هسته", en: "Large linear dsDNA, icosahedral, tegument, nuclear-derived envelope" },
          { fa: "نهفتگی مادام‌العمر و فعال‌شدن مجدد در استرس/نقص ایمنی", en: "Lifelong latency with reactivation during stress/immunosuppression" },
          { fa: "زیرخانواده‌ها: آلفا (نورون)، بتا (لنفوریتکولار)، گاما (لنفوسیت B)", en: "Subfamilies: Alpha (neurons), Beta (myeloid), Gamma (B cells)" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "HSV-1 و HSV-2",
        titleEn: "HSV-1 & HSV-2",
        items: [
          { fa: "HSV-1: تبخال دهانی، کراتوکونژنکتیویت، آنسفالیت لوب تمپورال (نهفتگی تری‌ژمینال)", en: "HSV-1: oral herpes, keratitis, temporal lobe encephalitis (trigeminal)" },
          { fa: "HSV-2: تبخال تناسلی و هرپس نوزادی هنگام زایمان (نهفتگی ساکرال)", en: "HSV-2: genital herpes & neonatal herpes (sacral ganglia)" },
          { fa: "اسمیر تزانک (Tzanck): سلول‌های غول‌پیکر چند‌هسته‌ای + Cowdry A", en: "Tzanck smear: multinucleated giant cells + Cowdry A inclusions" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "VZV (آبله‌مرغان و زونا)",
        titleEn: "Varicella-Zoster Virus",
        items: [
          { fa: "عفونت اولیه: آبله‌مرغان (راش ناهم‌زمان؛ همه مراحل هم‌زمان روی تنه)", en: "Primary: Varicella (asynchronous rash: papules/vesicles/crusts)" },
          { fa: "عود: زونا (Herpes Zoster) — وزیکول‌های دردناک درماتومی یک‌طرفه", en: "Reactivation: Shingles — painful unilateral dermatomal vesicles" },
          { fa: "عوارض: نورالژی پس از زونا (PHN)، سندروم ری با آسپرین", en: "Complications: postherpetic neuralgia (PHN), Reye syndrome" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "EBV (اپشتین-بار)",
        titleEn: "Epstein-Barr Virus",
        items: [
          { fa: "اتصال به گیرندهٔ CD21 روی لنفوسیت B؛ انتقال از بزاق (بیماری بوسه)", en: "Binds CD21 on B cells; saliva transmission (kissing disease)" },
          { fa: "مونونوکلئوز عفونی: تب، فارنژیت، لنفادنوپاتی، اسپلنومگالی، لنفوسیت آتیپیک", en: "Infectious mononucleosis: fever, pharyngitis, atypical CD8+ T cells" },
          { fa: "تست مونواسپات (آنتی‌بادی هتروفیل مثبت)؛ راش پس از آمپی‌سیلین", en: "Monospot (heterophile Ab+) positive; ampicillin rash" },
          { fa: "بدخیمی‌ها: لنفوم بورکیت، کارسینوم نازوفارنکس، لنفوم هوچکین", en: "Malignancies: Burkitt lymphoma, nasopharyngeal carcinoma" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "CMV و HHV-6/7/8",
        titleEn: "CMV & HHV-6/7/8",
        items: [
          { fa: "CMV: شایع‌ترین علت عفونت مادرزادی (کلسیفیکاسیون دور بطنی، کری)", en: "CMV: leading congenital viral infection (periventricular calcifications)" },
          { fa: "نمای چشم جغد (Owl's eye)؛ رتینیت در AIDS؛ مونواسپات منفی", en: "Owl's-eye inclusions; AIDS retinitis; Monospot-negative mono" },
          { fa: "HHV-6: روزئولا اینفانتوم (تب بالا ← قطع ناگهانی تب ← راش)", en: "HHV-6: Roseola infantum (high fever then defervescence rash)" },
          { fa: "HHV-8 (KSHV): سارکوم کاپوزی (ضایعات عروقی بنفش در HIV)", en: "HHV-8: Kaposi sarcoma (violaceous vascular plaques in HIV)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "تشخیص و درمان",
        titleEn: "Diagnosis & Therapy",
        items: [
          { fa: "استاندارد طلایی آنسفالیت و ضایعات: PCR (به‌ویژه CSF)", en: "Gold standard for encephalitis/lesions: PCR (especially CSF)" },
          { fa: "آسیکلوویر / والاسیکلوویر برای HSV و VZV (نیازمند TK ویروسی)", en: "Acyclovir / Valacyclovir for HSV & VZV (viral TK dependent)" },
          { fa: "گانسیکلوویر / والگانسیکلوویر برای CMV؛ فوسکارنت در مقاومت به TK", en: "Ganciclovir for CMV; Foscarnet for TK-mutant resistance" }
        ]
      }
    ]
  },

  mod4: {
    id: "mod4",
    fileKey: "mod04",
    order: 4,
    titleFa: "مبحث ۴: پاپیلوما و پولیوما ویروس‌ها",
    titleEn: "Module 4: Papilloma & Polyomaviruses",
    subtitleFa: "HPV (E6/E7، سرطان سرویکس، واکسن) و BK/JC",
    subtitleEn: "HPV (E6/E7, Cervical Cancer, Vaccines) & BK/JC",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار و ژنوم HPV",
        titleEn: "HPV Structure & Genome",
        items: [
          { fa: "dsDNA حلقوی، بدون پوشش (مقاوم به محیط)، کپسید بیست‌وجهی", en: "Circular dsDNA, non-enveloped (stable), icosahedral capsid" },
          { fa: "تروپیسم اختصاصی به اپی‌تلیوم سنگفرشی پوست و مخاط (لایهٔ بازال)", en: "Strict tropism for basal squamous epithelium of skin & mucosa" },
          { fa: "پروتئین کپسید L1: پایهٔ ساخت واکسن‌های نوترکیب VLP", en: "Major capsid protein L1: basis of recombinant VLP vaccines" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "انکوپروتئین‌های E6 و E7",
        titleEn: "E6 & E7 Oncogenesis",
        items: [
          { fa: "تیپ‌های پرخطر (High-Risk): HPV-16 و HPV-18 (~۷۰٪ سرطان سرویکس)", en: "High-risk types: HPV-16 & HPV-18 (~70% of cervical cancers)" },
          { fa: "پروتئین E6 ← تخریب p53 ← توقف آپوپتوز و ترمیم DNA", en: "E6 protein → degrades p53 → blocks apoptosis & DNA repair" },
          { fa: "پروتئین E7 ← مهار pRb ← آزادسازی E2F و ورود بی‌مهار به فاز S", en: "E7 protein → inhibits pRb → releases E2F → uncontrolled S phase" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "تظاهرات بالینی HPV",
        titleEn: "Clinical Manifestations",
        items: [
          { fa: "زگیل پوستی (۱، ۲، ۴) و زگیل تناسلی / کندیلوما آکومیناتا (۶ و ۱۱)", en: "Cutaneous warts (1,2,4) & genital warts / condyloma (6, 11)" },
          { fa: "پاپیلوماتوز راجعهٔ حنجره (تیپ ۶ و ۱۱ — انتقال حین زایمان)", en: "Recurrent respiratory papillomatosis (types 6 & 11)" },
          { fa: "سرطان دهانهٔ رحم، مقعد، اوروفارنکس؛ سلول کویلوسیت در پاپ‌اسمیر", en: "Cervical, anal & oropharyngeal cancer; koilocytes on Pap smear" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "غربالگری و واکسیناسیون",
        titleEn: "Screening & Vaccines",
        items: [
          { fa: "غربالگری: پاپ‌اسمیر (سیتولوژی) + تست مولکولی HPV DNA", en: "Screening: Pap smear cytology + high-risk HPV DNA testing" },
          { fa: "واکسن گارداسیل ۹-ظرفیتی (۶، ۱۱، ۱۶، ۱۸ + ۳۱، ۳۳، ۴۵، ۵۲، ۵۸)", en: "Gardasil 9-valent VLP vaccine (6,11,16,18,31,33,45,52,58)" },
          { fa: "پیشگیرانه است (نه درمانی)؛ بهترین زمان پیش از شروع فعالیت جنسی", en: "Prophylactic (not therapeutic); ideal prior to sexual debut" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "پولیوماویروس‌ها (BK و JC)",
        titleEn: "Polyomaviruses (BK & JC)",
        items: [
          { fa: "dsDNA حلقوی بدون پوشش؛ نهفتگی در کلیه و سیستم ادراری", en: "Naked circular dsDNA; lifelong latency in renal tubules" },
          { fa: "ویروس JC ← لکوانسفالوپاتی چندکانونی پیشرونده (PML) در AIDS (تخریب الیگودندروسیت)", en: "JC virus → Progressive Multifocal Leukoencephalopathy (PML) in AIDS" },
          { fa: "ویروس BK ← نفروپاتی پیوند کلیه و سیستیت هموراژیک در پیوند مغز استخوان", en: "BK virus → transplant nephropathy & hemorrhagic cystitis" },
          { fa: "ویروس مرکل (MCPyV): کارسینوم سلول مرکل پوست", en: "Merkel cell polyomavirus (MCPyV): aggressive skin carcinoma" }
        ]
      }
    ]
  },

  mod5: {
    id: "mod5",
    fileKey: "mod05",
    order: 5,
    titleFa: "مبحث ۵: پاروو و آدنوویروس‌ها",
    titleEn: "Module 5: Parvo & Adenoviruses",
    subtitleFa: "پاروویروس B19 و خانوادهٔ آدنوویریده",
    subtitleEn: "Parvovirus B19 & Adenoviridae",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار و تکثیر پاروویروس B19",
        titleEn: "Parvovirus B19 Structure",
        items: [
          { fa: "کوچک‌ترین ویروس DNA انسانی؛ تنها ویروس ssDNA پزشکی (بدون پوشش)", en: "Smallest human DNA virus; ONLY ssDNA medical virus (naked)" },
          { fa: "بسیار مقاوم به حرارت و حلال‌ها؛ نیازمند سلول در حال تقسیم (فاز S)", en: "Highly heat/solvent resistant; requires dividing S-phase cells" },
          { fa: "گیرندهٔ اختصاصی: آنتی‌ژن P گروه خونی (گلوبوزید) روی پیش‌ساز RBC", en: "Specific receptor: P blood group antigen (globoside) on erythroid precursors" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "طیف بالینی B19",
        titleEn: "B19 Clinical Spectrum",
        items: [
          { fa: "کودکان سالم: بیماری پنجم (اریتما اینفکتیوزوم) — راش سیلی‌خورده + توری", en: "Children: Fifth disease (erythema infectiosum) — slapped-cheek & lacy rash" },
          { fa: "بزرگسالان: پلی‌آرترالژی/آرتریت متقارن (واسطهٔ کمپلکس ایمنی)", en: "Adults: symmetric polyarthralgia/arthritis (immune-complex mediated)" },
          { fa: "کم‌خونی همولیتیک (سیکل‌سل): بحران آپلازی گذرا (افت شدید رتیکولوسیت)", en: "Hemolytic anemia (sickle cell): transient aplastic crisis" },
          { fa: "بارداری: آنمی شدید جنینی و هیدروپس فتالیس غیرایمنی؛ نقص ایمنی: PRCA", en: "Pregnancy: non-immune hydrops fetalis; immunocompromised: chronic PRCA" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "ساختار آدنوویروس",
        titleEn: "Adenovirus Structure",
        items: [
          { fa: "dsDNA خطی، بدون پوشش، کپسید بیست‌وجهی با ۲۵۲ کپسومر", en: "Linear dsDNA, non-enveloped, icosahedral (252 capsomeres)" },
          { fa: "پروتئین‌های فایبر (Fiber) متصل به پنتون ← اتصال به گیرنده و هماگلوتیناسیون", en: "Penton-anchored fiber spikes → attachment & hemagglutination" },
          { fa: "مقاوم به اسید معده، صفرا و خشکی ← انتقال تنفسی، مدفوعی-دهانی و استخر", en: "Acid/bile stable → respiratory, fecal-oral & swimming pool spread" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "بیماری‌های بالینی آدنوویروس",
        titleEn: "Adenovirus Clinical Syndromes",
        items: [
          { fa: "تنفسی: فارنژیت حاد، ARD در سربازان (تیپ ۴ و ۷)، پنومونی", en: "Respiratory: pharyngitis, military ARD (types 4 & 7), pneumonia" },
          { fa: "چشمی: تب فارنگوکونژنکتیوال (استخر) و کراتوکونژنکتیویت اپیدمیک (۸، ۱۹)", en: "Ocular: pharyngoconjunctival fever & epidemic keratoconjunctivitis" },
          { fa: "گوارشی و ادراری: گاستروانتریت نوزادان (۴۰، ۴۱) و سیستیت هموراژیک (۱۱، ۲۱)", en: "GI/Urinary: infant gastroenteritis (40, 41) & hemorrhagic cystitis" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "انکوژنز، واکسن و وکتور ژن‌درمانی",
        titleEn: "Oncogenesis & Vectors",
        items: [
          { fa: "ژن‌های E1A (مهار pRb) و E1B (مهار p53): تومورزا در جوندگان (نه انسان)", en: "E1A (inhibits pRb) & E1B (inhibits p53): oncogenic in rodents only" },
          { fa: "واکسن خوراکی زندهٔ پوشش‌دار روده‌ای (تیپ ۴ و ۷) ویژهٔ نظامیان", en: "Live oral enteric-coated vaccine (types 4 & 7) for military recruits" },
          { fa: "کاربرد گسترده به‌عنوان وکتور ژن‌درمانی و واکسن‌های کووید (آسترازنکا)", en: "Widely used as gene therapy & viral-vector vaccine platform" }
        ]
      }
    ]
  },

  mod6: {
    id: "mod6",
    fileKey: "mod06",
    order: 6,
    titleFa: "مبحث ۶: پاکس‌ویریده (Poxviridae)",
    titleEn: "Module 6: Poxviridae",
    subtitleFa: "آبله، واکسینیا، Mpox، اورف و مولوسکوم",
    subtitleEn: "Smallpox, Vaccinia, Mpox, Orf & Molluscum",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار آجری و تکثیر سیتوپلاسمی",
        titleEn: "Brick Structure & Cytoplasmic Cycle",
        items: [
          { fa: "بزرگ‌ترین و پیچیده‌ترین ویروس انسانی (قابل رؤیت با میکروسکوپ نوری)", en: "Largest, most complex human virus (visible by light microscopy)" },
          { fa: "شکل آجری، هستهٔ دمبلی (Dumbbell core) و دو جسم جانبی (Lateral bodies)", en: "Brick-shaped, dumbbell-shaped core & two lateral bodies" },
          { fa: "تنها ویروس DNA با تکثیر کامل در سیتوپلاسم (همراه با RNA پلیمراز خود)", en: "ONLY DNA virus replicating entirely in cytoplasm (carries own RNA pol)" },
          { fa: "اجسام انکلوزیونی سیتوپلاسمی گوارنیری (Guarnieri bodies)", en: "Intracytoplasmic eosinophilic Guarnieri inclusion bodies" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "آبله (Variola) و ریشه‌کنی",
        titleEn: "Smallpox & Eradication",
        items: [
          { fa: "راش هم‌زمان (Synchronous) و مرکزگریز (بیشتر روی صورت و اندام‌ها، کف دست/پا)", en: "Synchronous centrifugal rash (face, extremities, palms & soles)" },
          { fa: "تنها بیماری انسانی کاملاً ریشه‌کن‌شده (۱۹۸۰) به دلیل: میزبان فقط انسان، بدون ناقل خاموش، واکسن مؤثر", en: "Only eradicated human disease (1980): human-only host, no silent carriers, effective vaccine" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "واکسینیا، Mpox، اورف و کاوپاکس",
        titleEn: "Vaccinia, Mpox, Orf & Cowpox",
        items: [
          { fa: "واکسینیا: سویهٔ واکسن آبله؛ عوارض شامل اگزما واکسیناتوم و واکسینیای پیشرونده", en: "Vaccinia: vaccine strain; complications include eczema vaccinatum" },
          { fa: "Mpox (آبلهٔ میمون): زئونوز با لنفادنوپاتی برجسته (افتراق کلیدی از آبله)", en: "Mpox: zoonosis with prominent lymphadenopathy (key vs. smallpox)" },
          { fa: "اورف (گوسفند/بز) و ندول شیردوشان (گاو): ندول منفرد روی دست", en: "Orf (sheep/goats) & milker's nodule (cattle): solitary hand nodule" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "مولوسکوم کونتاژیوزوم",
        titleEn: "Molluscum Contagiosum",
        items: [
          { fa: "پاپول‌های گنبدی مرواریدی با فرورفتگی مرکزی (Umbilicated)", en: "Pearly dome-shaped papules with central umbilication" },
          { fa: "انتقال تماسی مستقیم (کودکان، استخر، تماس جنسی)؛ شدید در HIV", en: "Direct skin/sexual contact; widespread persistent lesions in HIV" },
          { fa: "اجسام انکلوزیونی سیتوپلاسمی بزرگ (Molluscum / Henderson-Paterson bodies)", en: "Large eosinophilic cytoplasmic molluscum bodies" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "تشخیص و کشت CAM",
        titleEn: "Diagnosis & CAM Pocks",
        items: [
          { fa: "تشخیص نوین: PCR اختصاصی از مایع وزیکول یا پوستهٔ ضایعه", en: "Modern diagnosis: lesion-fluid or crust PCR" },
          { fa: "میکروسکوپ الکترونی (نمای آجری) و کشت روی غشای کوریوآلانتوئیک (CAM) جنین مرغ (ایجاد پلاک/Pock)", en: "EM (brick virions) & chick embryo CAM culture forming characteristic pocks" },
          { fa: "درمان موارد شدید Mpox/آبله: تکوویریمات (Tecovirimat) و سیدوفوویر", en: "Severe Mpox/smallpox therapy: Tecovirimat & Cidofovir" }
        ]
      }
    ]
  },

  mod7: {
    id: "mod7",
    fileKey: "mod07",
    order: 7,
    titleFa: "مبحث ۷: آنفلوانزا (Orthomyxoviridae)",
    titleEn: "Module 7: Influenza (Orthomyxoviridae)",
    subtitleFa: "ساختار ۸ قطعه‌ای، دریفت/شیفت، بالین، واکسن و دارو",
    subtitleEn: "8-Segment RNA, Drift/Shift, Clinical, Vaccines & Drugs",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار ویریون",
        titleEn: "Virion Architecture",
        items: [
          { fa: "RNA تک‌رشته‌ای منفی، ۸ قطعه مجزا (در تیپ A و B)، پوشش‌دار، تقارن مارپیچی", en: "8-segment −ssRNA (types A & B), enveloped, helical nucleocapsid" },
          { fa: "هماگلوتینین (HA): اتصال به اسید سیالیک (α2,6 انسان / α2,3 پرندگان) و ادغام", en: "Hemagglutinin (HA): binds sialic acid & mediates fusion" },
          { fa: "نورآمینیداز (NA): برش اسید سیالیک و رهایش ویریون‌های جدید", en: "Neuraminidase (NA): cleaves sialic acid for progeny release" },
          { fa: "کانال یونی M2 (فقط تیپ A): اسیدی‌کردن داخل ویریون برای پوشش‌برداری", en: "M2 proton channel (Type A only): acidification for uncoating" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "تکثیر هسته‌ای و Cap-Snatching",
        titleEn: "Nuclear Replication",
        items: [
          { fa: "استثنای RNA: رونویسی و همانندسازی در هستهٔ سلول میزبان", en: "RNA exception: transcription & replication occur in host nucleus" },
          { fa: "پدیدهٔ Cap-Snatching: ربودن کلاهک ۵′ از mRNA سلول میزبان به‌عنوان پرایمر", en: "Cap-snatching: steals 5' methylated cap from host mRNA as primer" },
          { fa: "تکثیر با کمپلکس پلیمراز PB1/PB2/PA (فاقد تصحیح خطا ← جهش بالا)", en: "PB1/PB2/PA polymerase lacks proofreading → high mutation rate" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "دریفت در برابر شیفت آنتی‌ژنی",
        titleEn: "Antigenic Drift vs. Shift",
        items: [
          { fa: "دریفت (Drift): جهش نقطه‌ای تدریجی در HA/NA ← همه‌گیری فصلی (تیپ A و B)", en: "Drift: point mutations in HA/NA → seasonal epidemics (Types A & B)" },
          { fa: "شیفت (Shift): بازآرایی قطعات RNA (Reassortment) بین سویه‌ها ← پاندمی (فقط تیپ A)", en: "Shift: RNA segment reassortment → pandemics (Type A only)" },
          { fa: "خوک به‌عنوان «ظرف اختلاط» (دارای هر دو گیرندهٔ α2,3 و α2,6)", en: "Pigs act as mixing vessels (express both α2,3 and α2,6 receptors)" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "بالین، عوارض و تشخیص",
        titleEn: "Clinical & Diagnosis",
        items: [
          { fa: "شروع ناگهانی تب بالا، میالژی، سردرد و سرفهٔ خشک", en: "Abrupt high fever, myalgia, headache & dry cough" },
          { fa: "عوارض: پنومونی ویروسی اولیه، پنومونی باکتریایی ثانویه (S. aureus / S. pneumoniae)، سندروم ری", en: "Complications: secondary bacterial pneumonia, Reye syndrome (aspirin)" },
          { fa: "تشخیص: RT-PCR سواب نازوفارنکس (استاندارد طلایی) و تست سریع آنتی‌ژن", en: "Diagnosis: nasopharyngeal RT-PCR (gold standard) & rapid Ag test" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "واکسن‌ها و داروهای ضدویروس",
        titleEn: "Vaccines & Antivirals",
        items: [
          { fa: "به‌روزرسانی سالانهٔ واکسن (کشته‌شدهٔ تزریقی یا زندهٔ استنشاقی LAIV)", en: "Annual vaccine update (inactivated IIV or live intranasal LAIV)" },
          { fa: "مهارکننده‌های NA: اوسلتامیویر (خوراکی) و زانامیویر — مؤثر در ۴۸ ساعت اول", en: "NA inhibitors: Oseltamivir, Zanamivir (best within 48 hours)" },
          { fa: "بالوکسویر (مهار اندونوکلئاز Cap-snatching)؛ آمانتادین (مقاومت گسترده در M2)", en: "Baloxavir (endonuclease inhibitor); Amantadine (widespread M2 resistance)" }
        ]
      }
    ]
  },

  mod8: {
    id: "mod8",
    fileKey: "mod08",
    order: 8,
    titleFa: "مبحث ۸: پارامیکسو و پنوموویریده",
    titleEn: "Module 8: Paramyxo & Pneumoviridae",
    subtitleFa: "سرخک، اوریون، پاراآنفلوانزا، RSV و هنیپاویروس‌ها",
    subtitleEn: "Measles, Mumps, Parainfluenza, RSV & Henipaviruses",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار و افتراق خانواده‌ها",
        titleEn: "Structure & Family Split",
        items: [
          { fa: "RNA منفی تک‌قطعه (غیرقطعه ← بدون شیفت آنتی‌ژنی)، پوشش‌دار، تکثیر سیتوپلاسمی", en: "Non-segmented −ssRNA (no antigenic shift), enveloped, cytoplasmic" },
          { fa: "پروتئین ادغام (F) ← تشکیل سلول‌های غول‌پیکر چند‌هسته‌ای (سنسیشیوم)", en: "Fusion (F) protein → multinucleated giant cells (syncytia)" },
          { fa: "پروتئین اتصالی: پاراآنفلوانزا/اوریون (HN)، سرخک (H)، RSV (G — فاقد H و N)", en: "Attachment: Parainfluenza/Mumps (HN), Measles (H), RSV (G only)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "سرخک (Measles / Rubeola)",
        titleEn: "Measles (Morbillivirus)",
        items: [
          { fa: "پرودروم ۳C: سرفه (Cough)، آبریزش (Coryza)، کونژنکتیویت + لکه‌های کوپلیک", en: "3C prodrome (Cough, Coryza, Conjunctivitis) + pathognomonic Koplik spots" },
          { fa: "راش ماکولوپاپولار از خط رویش مو و صورت به پایین؛ سلول وارتین-فینکلدی", en: "Descending maculopapular rash from hairline; Warthin-Finkeldey cells" },
          { fa: "عوارض: پنومونی (شایع‌ترین علت مرگ)، آنسفالیت، SSPE (سال‌ها بعد)", en: "Complications: pneumonia, encephalitis, fatal late SSPE" },
          { fa: "تجویز ویتامین A باعث کاهش چشمگیر مرگ‌ومیر کودکان می‌شود؛ پیشگیری با MMR", en: "Vitamin A reduces pediatric mortality; prevented by MMR vaccine" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "پاراآنفلوانزا و کروپ",
        titleEn: "Parainfluenza & Croup",
        items: [
          { fa: "شایع‌ترین علت کروپ (لارنگوتراکئوبرونشیت حاد) در کودکان (تیپ ۱ و ۲)", en: "Leading cause of croup (laryngotracheobronchitis, types 1 & 2)" },
          { fa: "تنگی ساب‌گلوتیک ← سرفهٔ پارس‌مانند، استریدور دمی و علامت مناره (Steeple sign)", en: "Subglottic narrowing → barking cough, inspiratory stridor & steeple sign" },
          { fa: "درمان حمایتی: دگزامتازون و اپی‌نفرین نبولایز در موارد متوسط/شدید", en: "Supportive care: dexamethasone & nebulized epinephrine" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "اوریون (Mumps)",
        titleEn: "Mumps (Rubulavirus)",
        items: [
          { fa: "تورم دردناک غدهٔ پاروتید (یک‌طرفه یا دوطرفه) با محو زاویهٔ فک", en: "Painful parotitis obscuring the angle of the mandible" },
          { fa: "عوارض: ارکیت (پس از بلوغ ← خطر نادر ناباروری)، پانکراتیت، مننژیت آسپتیک", en: "Complications: orchitis, pancreatitis, aseptic meningitis" },
          { fa: "تنها یک سروتیپ دارد ← ایمنی مادام‌العمر با واکسن MMR", en: "Single serotype → durable immunity via MMR vaccine" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "RSV و هنیپاویروس‌ها",
        titleEn: "RSV & Henipaviruses",
        items: [
          { fa: "RSV (پنوموویریده): شایع‌ترین علت برونشیولیت و پنومونی نوزادان (ویزینگ)", en: "RSV (Pneumoviridae): #1 cause of infant bronchiolitis & wheezing" },
          { fa: "پیشگیری RSV: آنتی‌بادی مونوکلونال (نیرسویماب / پالیویزوماب) و واکسن مادران/سالمندان", en: "RSV prevention: Nirsevimab/Palivizumab mAb & maternal/older-adult vaccines" },
          { fa: "ویروس نیپا و هندرا: مخزن خفاش میوه‌خوار ← آنسفالیت و نارسایی تنفسی کشنده", en: "Nipah & Hendra: fruit bat reservoir → fatal encephalitis/pneumonia" }
        ]
      }
    ]
  },

  mod9: {
    id: "mod9",
    fileKey: "mod09",
    order: 9,
    titleFa: "مبحث ۹: کروناویریده (Coronaviridae)",
    titleEn: "Module 9: Coronaviridae",
    subtitleFa: "ساختار، پاتوژنز ACE2، مقایسهٔ SARS/MERS/COVID-19، تشخیص و درمان",
    subtitleEn: "Structure, ACE2 Pathogenesis, SARS/MERS/COVID-19 & Therapy",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "طبقه‌بندی و ساختار",
        titleEn: "Taxonomy & Structure",
        items: [
          { fa: "بزرگ‌ترین ژنوم RNA تک‌رشته‌ای مثبت (~۳۰ kb)، پوشش‌دار، تاج‌دار (Corona)", en: "Largest +ssRNA genome (~30 kb), enveloped, crown-like spikes" },
          { fa: "پروتئین‌های ساختاری: اسپایک (S)، غشایی (M)، پوششی (E)، نوکلئوکپسید (N)", en: "Structural proteins: Spike (S), Membrane (M), Envelope (E), Nucleocapsid (N)" },
          { fa: "آلفا و بتاکروناویروس‌های انسانی (۴ سویه سرماخوردگی + ۳ سویه شدید)", en: "Human alpha & beta CoVs (4 seasonal cold + 3 severe betacoronaviruses)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "پاتوژنز و طوفان سایتوکاینی",
        titleEn: "Pathogenesis & Cytokine Storm",
        items: [
          { fa: "اتصال RBD اسپایک به ACE2 (در SARS و COVID-19) و برش توسط TMPRSS2", en: "Spike RBD binds ACE2 (SARS/COVID-19) + TMPRSS2 priming" },
          { fa: "تأخیر در پاسخ اینترفرون تیپ I ← تکثیر شدید ← فاز بیش‌التهابی", en: "Delayed type I IFN → high viral load → hyperinflammatory phase" },
          { fa: "طوفان سایتوکاینی (IL-6، TNF-α) ← آسیب آلوئولی، ترومبوز عروقی و ARDS", en: "Cytokine storm (IL-6, TNF-α) → diffuse alveolar damage & ARDS" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "مقایسهٔ SARS، MERS و COVID-19",
        titleEn: "SARS vs. MERS vs. COVID-19",
        items: [
          { fa: "SARS-CoV-1 (۲۰۰۲): مخزن خفاش/زباد، گیرنده ACE2، مرگ‌ومیر ~۱۰٪", en: "SARS-CoV-1 (2002): bat/civet, ACE2, CFR ~10%" },
          { fa: "MERS-CoV (۲۰۱۲): مخزن شتر یک‌کوهانه، گیرنده DPP4 (CD26)، مرگ‌ومیر ~۳۵٪", en: "MERS-CoV (2012): dromedary camel, DPP4 receptor, CFR ~35%" },
          { fa: "SARS-CoV-2 (۲۰۱۹): انتقال پیش‌علامتی بسیار بالا، واریانت‌های نگران‌کننده (اومیکرون)", en: "SARS-CoV-2 (2019): high pre-symptomatic spread, Omicron variants" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "تشخیص، درمان و واکسن‌ها",
        titleEn: "Diagnosis, Therapy & Vaccines",
        items: [
          { fa: "تشخیص استاندارد طلایی: RT-PCR سواب نازوفارنکس؛ تست سریع آنتی‌ژن", en: "Gold standard: nasopharyngeal RT-PCR; rapid antigen tests" },
          { fa: "ضدویروس‌های فاز اولیه: پکسلووید (نیرماترلویر/ریتوناویر) و رمدسیویر", en: "Early antivirals: Paxlovid (Mpro inhibitor) & Remdesivir (RdRp)" },
          { fa: "فاز هیپوکسمیک/التهابی: دگزامتازون و مهارکننده‌های IL-6 (توسیلیزوماب)", en: "Hypoxemic phase: Dexamethasone & anti-IL-6 (Tocilizumab)" },
          { fa: "واکسن‌ها: mRNA (فایزر/مدرنا)، وکتور آدنوویروسی، پروتئینی و کشته‌شده", en: "Vaccines: mRNA, adenoviral-vector, protein subunit & inactivated" }
        ]
      }
    ]
  },

  mod10: {
    id: "mod10",
    fileKey: "mod10",
    order: 10,
    titleFa: "مبحث ۱۰: آلفاویروس‌ها و سرخجه",
    titleEn: "Module 10: Alphaviruses & Rubella",
    subtitleFa: "Togaviridae در برابر Matonaviridae، آلفاویروس‌ها و CRS",
    subtitleEn: "Togaviridae vs. Matonaviridae, Alphaviruses & CRS",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "افتراق تاکسونومیک و ساختار",
        titleEn: "Taxonomy & Structure",
        items: [
          { fa: "آلفاویروس‌ها ← خانوادهٔ Togaviridae (آربوویروسِ منتقله با پشه)", en: "Alphaviruses → Togaviridae (mosquito-borne arboviruses)" },
          { fa: "ویروس سرخجه ← جنس Rubivirus، خانوادهٔ مستقل Matonaviridae (انتقال تنفسی)", en: "Rubella virus → genus Rubivirus, family Matonaviridae (respiratory)" },
          { fa: "هر دو: +ssRNA خطی، کپسید بیست‌وجهی، پوشش‌دار، تکثیر سیتوپلاسمی", en: "Both: linear +ssRNA, icosahedral capsid, enveloped, cytoplasmic" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "آلفاویروس‌های مهم",
        titleEn: "Clinically Important Alphaviruses",
        items: [
          { fa: "گروه آرتریت‌زا: چیکونگونیا (ناقل Aedes ← تب و پلی‌آرتریت شدید ناتوان‌کننده)", en: "Arthritogenic: Chikungunya (Aedes → severe debilitating polyarthritis)" },
          { fa: "گروه آنسفالیت‌زا (قارهٔ آمریکا): آنسفالیت اسبی شرقی (EEE — شدیدترین)، غربی (WEE)، ونزوئلایی (VEE)", en: "Encephalitic: Eastern (EEE — most lethal), Western (WEE) & Venezuelan (VEE)" },
          { fa: "درمان حمایتی و کنترل ناقل (پشه)؛ فاقد درمان ضدویروسی اختصاصی", en: "Supportive management & mosquito vector control" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "سرخجهٔ اکتسابی (پس از تولد)",
        titleEn: "Postnatal Acquired Rubella",
        items: [
          { fa: "انتقال از قطرات تنفسی؛ بیماری خفیف‌تر و کوتاه‌تر از سرخک (۳ روزه)", en: "Respiratory droplet spread; milder & shorter than measles (3-day)" },
          { fa: "مشخصهٔ کلیدی: لنفادنوپاتی پشت‌گوشی (Postauricular) و پس‌سری + راش ظریف", en: "Hallmark: postauricular & suboccipital lymphadenopathy + fine rash" },
          { fa: "آرترالژی/آرتریت شایع در زنان بالغ؛ فاقد لکه‌های کوپلیک", en: "Arthralgia common in adult women; NO Koplik spots" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "سندروم سرخجهٔ مادرزادی (CRS)",
        titleEn: "Congenital Rubella Syndrome",
        items: [
          { fa: "خطر تراتوژنیک بسیار بالا در سه‌ماههٔ اول بارداری (به‌ویژه < ۱۲ هفته)", en: "Highest teratogenic risk in 1st trimester (especially <12 weeks)" },
          { fa: "سه‌گانهٔ کلاسیک (Gregg): کری حسی-عصبی، آب‌مروارید (کاتاراکت)، PDA قلبی", en: "Classic triad: sensorineural deafness, cataracts & patent ductus arteriosus" },
          { fa: "نمای پوستی «مافین بلوبری» (خون‌سازی خارج مغز استخوان) و میکروسفالی", en: "Blueberry muffin rash (extramedullary hematopoiesis) & microcephaly" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "سرولوژی و واکسن MMR",
        titleEn: "Serology & MMR Vaccine",
        items: [
          { fa: "تست IgM اختصاصی و Avidity پایین IgG برای تشخیص عفونت حاد در بارداری", en: "Rubella IgM & low IgG avidity confirm acute maternal infection" },
          { fa: "واکسن زندهٔ ضعیف‌شده سویهٔ RA 27/3 (در قالب MMR)", en: "Live attenuated RA 27/3 strain in MMR vaccine" },
          { fa: "منع مصرف در بارداری؛ اجتناب از بارداری تا ۱ ماه پس از واکسیناسیون", en: "Contraindicated in pregnancy; avoid conception for 1 month post-vaccine" }
        ]
      }
    ]
  },

  mod11: {
    id: "mod11",
    fileKey: "mod11",
    order: 11,
    titleFa: "مبحث ۱۱: آربوویروس‌ها و تب‌های خونریزی‌دهنده",
    titleEn: "Module 11: Arboviruses & Hemorrhagic Fevers",
    subtitleFa: "فلاوی‌ویریده، بونیاویرالس (CCHF/هانتا)، آرنا و فیلوویریده",
    subtitleEn: "Flaviviridae, Bunyavirales (CCHF/Hanta), Arena & Filoviridae",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "مفهوم آربوویروس و VHF",
        titleEn: "Arbovirus & VHF Concept",
        items: [
          { fa: "Arbovirus = ویروس‌های منتقله توسط بندپایان خون‌خوار (پشه، کنه، پشه‌خاکی)", en: "Arthropod-borne viruses replicating in both vector & vertebrate host" },
          { fa: "تب‌های خونریزی‌دهنده (VHF): آسیب اندوتلیال، نشت عروقی، ترومبوسیتوپنی و DIC", en: "VHFs: endothelial injury, capillary leak, thrombocytopenia & DIC" },
          { fa: "انسان اغلب میزبان بن‌بست (Dead-end) است (استثنا: دنگی، تب زرد شهری، چیکونگونیا)", en: "Humans usually dead-end hosts (exceptions: urban Dengue & Yellow Fever)" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "فلاوی‌ویریده (Flaviviridae)",
        titleEn: "Flaviviridae (+ssRNA)",
        items: [
          { fa: "دنگی (Aedes aegypti): تب استخوان‌شکن؛ عفونت دوم ← ADE ← دنگی شدید/شوک", en: "Dengue (Aedes): breakbone fever; secondary infection → ADE → shock" },
          { fa: "تب زرد (Aedes): یرقان، استفراغ سیاه، اجسام کانسیلمن؛ واکسن زندهٔ 17D", en: "Yellow Fever: jaundice, black vomit, Councilman bodies; 17D vaccine" },
          { fa: "زیکا: انتقال پشه‌ای + جنسی ← میکروسفالی جنینی و گیلن‌باره", en: "Zika: Aedes + sexual spread → congenital microcephaly & GBS" },
          { fa: "نیل غربی (Culex — پرندگان) و آنسفالیت ژاپنی (Culex — خوک/پرندگان)", en: "West Nile & Japanese Encephalitis (Culex mosquitoes)" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "نایرو، هانتا و فنوویریده (بونیا)",
        titleEn: "Bunyavirales (3-Segment RNA)",
        items: [
          { fa: "CCHF (نایروویریده): کنهٔ هیالوما و تماس با خون دام ذبح‌شده؛ بسیار مهم در ایران؛ ریباویرین", en: "CCHF (Nairoviridae): Hyalomma tick & livestock blood; Ribavirin" },
          { fa: "هانتاویریده: استنشاق ادرار/مدفوع جوندگان (بدون بندپا) ← HFRS کلیوی یا HPS ریوی", en: "Hantaviridae: rodent excreta aerosols (no arthropod) → HFRS or HPS" },
          { fa: "تب درهٔ ریفت (RVF — فنوویریده): پشه و تماس با دام سقط‌کرده", en: "Rift Valley Fever (Phenuiviridae): mosquitoes & livestock aerosols" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "آرناویریده (Arenaviridae)",
        titleEn: "Arenaviridae (Ambisense RNA)",
        items: [
          { fa: "ژنوم دو‌قطعه Ambisense؛ حاوی ریبوزوم میزبان ← نمای شنی (Sandy) در EM", en: "Bisegmented ambisense RNA; host ribosomes give 'sandy' EM look" },
          { fa: "تب لاسا (غرب آفریقا — موش Mastomys): عارضهٔ کلاسیک کری حسی-عصبی؛ پاسخ به ریباویرین", en: "Lassa fever (Mastomys rat): sensorineural deafness; responds to Ribavirin" },
          { fa: "LCMV: مننژیت لنفوسیتی از تماس با همستر/موش خانگی", en: "LCMV: lymphocytic choriomeningitis from rodents/hamsters" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "فیلوویریده (ابولا و ماربورگ)",
        titleEn: "Filoviridae (Ebola & Marburg)",
        items: [
          { fa: "ویروس‌های رشته‌ای (Filamentous) با ژنوم −ssRNA؛ مخزن طبیعی خفاش میوه‌خوار", en: "Filamentous −ssRNA virions; fruit bat natural reservoir" },
          { fa: "انتقال انسان‌به‌انسان از طریق تماس مستقیم با خون و مایعات بدن (حتی متوفی)", en: "Human-to-human via direct blood/body-fluid exposure" },
          { fa: "مرگ‌ومیر بسیار بالا (۵۰–۹۰٪)؛ واکسن rVSV-ZEBOV و آنتی‌بادی‌های مونوکلونال", en: "Very high CFR (50–90%); rVSV-ZEBOV vaccine & mAb therapies" }
        ]
      }
    ]
  },

  mod12: {
    id: "mod12",
    fileKey: "mod12",
    order: 12,
    titleFa: "مبحث ۱۲: رابدوویریده (هاری / Rabies)",
    titleEn: "Module 12: Rhabdoviridae (Rabies)",
    subtitleFa: "ساختار گلوله‌ای، انتقال آکسونی، فازهای بالینی، تشخیص و PEP",
    subtitleEn: "Bullet Structure, Axonal Transport, Clinical Phases & PEP",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار گلوله‌ای و پروتئین‌ها",
        titleEn: "Bullet Virion & Proteins",
        items: [
          { fa: "شکل گلوله‌ای (Bullet-shaped)، پوشش‌دار، −ssRNA تک‌قطعه مارپیچی", en: "Bullet-shaped, enveloped, non-segmented helical −ssRNA" },
          { fa: "۵ پروتئین (N, P, M, G, L)؛ گلیکوپروتئین G مسئول اتصال و القای آنتی‌بادی خنثی‌کننده", en: "5 proteins (N,P,M,G,L); Glycoprotein G mediates entry & neutralizing Ab" },
          { fa: "گیرندهٔ کلیدی در محل اتصال عصبی-عضلانی: گیرندهٔ نیکوتینی استیل‌کولین (nAChR)", en: "Key NMJ receptor: nicotinic acetylcholine receptor (nAChR)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "پاتوژنز (انتقال آکسونی رتروگراد)",
        titleEn: "Retrograde Axonal Pathogenesis",
        items: [
          { fa: "ورود از گزش حیوان هار (سگ، روباه، گرگ، خفاش) ← تکثیر اولیه در عضله", en: "Inoculation via rabid bite → local muscle replication" },
          { fa: "حرکت آکسونی رتروگراد (داینئین) به نخاع و مغز (بدون ویرمی!)", en: "Retrograde axonal transport (dynein) to CNS (NO viremia!)" },
          { fa: "دورهٔ کمون متغیر (۱ تا ۳ ماه؛ کوتاه‌تر در گزش سر و گردن)", en: "Variable incubation (1–3 mo; shorter for head/neck bites)" },
          { fa: "انتشار گریز از مرکز به غدد بزاقی (ترشح ویروس در بزاق) و قرنیه", en: "Centrifugal spread to salivary glands & cornea" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "سه فاز بالینی هاری",
        titleEn: "Three Clinical Phases",
        items: [
          { fa: "۱. پرودروم: تب، بی‌حالی، پارستزی و درد در محل گزش التیام‌یافته", en: "1. Prodrome: fever, malaise, paresthesia at healed bite site" },
          { fa: "۲. فاز نورولوژیک حاد: فرم خشمگین (آب‌ترسی، بادترسی، اسپاسم حلق) یا فرم فلجی", en: "2. Acute neurologic: furious (hydrophobia, aerophobia) or paralytic" },
          { fa: "۳. کما و مرگ (تقریباً ۱۰۰٪ کشنده پس از شروع علائم بالینی)", en: "3. Coma & death (~100% fatal once clinical signs appear)" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "تشخیص آزمایشگاهی",
        titleEn: "Laboratory Diagnosis",
        items: [
          { fa: "اجسام نگری (Negri bodies): انکلوزیون سیتوپلاسمی ائوزینوفیلیک در هیپوکامپ و پورکنژ", en: "Negri bodies: eosinophilic cytoplasmic inclusions in hippocampus/Purkinje" },
          { fa: "آزمون DFA (ایمونوفلورسانس مستقیم) روی بیوپسی پوست پس گردن یا مغز حیوان", en: "Direct fluorescent antibody (DFA) on nuchal skin biopsy or animal brain" },
          { fa: "RT-PCR از بزاق و CSF؛ سرولوژی خون/CSF در بیماران واکسینه‌نشده", en: "RT-PCR on saliva/CSF; serology in unvaccinated patients" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "پروتکل PEP (پیشگیری پس از گزش)",
        titleEn: "WHO Post-Exposure Prophylaxis",
        items: [
          { fa: "فوری‌ترین اقدام: شست‌وشوی ۱۵ دقیقه‌ای زخم با آب و صابون فراوان + بتادین", en: "Immediate 15-min washing with soap, water & povidone-iodine" },
          { fa: "واکسن کشته‌شدهٔ سلولی (دلتوئید؛ هرگز گلوتئال!) در روزهای ۰، ۳، ۷، ۱۴", en: "Inactivated cell-culture vaccine (deltoid, NEVER gluteal) days 0,3,7,14" },
          { fa: "در تماس Category III (خونریزی/مخاط/خفاش): افزودن ایمونوگلوبولین (RIG) در اطراف زخم", en: "Category III exposure: infiltrate Rabies Immunoglobulin (RIG) around wound" }
        ]
      }
    ]
  },

  mod13: {
    id: "mod13",
    fileKey: "mod13",
    order: 13,
    titleFa: "مبحث ۱۳: گاستروانتریت و پیکورناویریده",
    titleEn: "Module 13: Gastroenteritis & Picornaviridae",
    subtitleFa: "روتاویروس، نورو/آسترو، پولیو، کوکساکی و راینوویروس",
    subtitleEn: "Rotavirus, Noro/Astro, Polio, Coxsackie & Rhinovirus",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "روتاویروس (Reoviridae)",
        titleEn: "Rotavirus (Reoviridae)",
        items: [
          { fa: "۱۱ قطعه dsRNA، بدون پوشش، کپسید دو/سه‌لایه شبیه چرخ (Wheel-like)", en: "11-segment dsRNA, non-enveloped, triple-layered wheel-like capsid" },
          { fa: "پروتئین NSP4: اولین انتروتوکسین ویروسی شناخته‌شده (افزایش Ca²⁺ ← اسهال ترشحی)", en: "NSP4 viral enterotoxin (↑Ca²⁺ → secretory watery diarrhea)" },
          { fa: "شایع‌ترین علت اسهال شدید دهیدراته‌کننده در شیرخواران و کودکان (< ۵ سال)", en: "Leading cause of severe dehydrating diarrhea in infants (<5 yrs)" },
          { fa: "درمان: جایگزینی مایعات (ORS)؛ واکسن‌های خوراکی زنده (Rotarix، RotaTeq)", en: "Therapy: ORS rehydration; live oral vaccines (Rotarix, RotaTeq)" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "نوروویروس، آسترو و آدنو انتریک",
        titleEn: "Noro, Astro & Enteric Adeno",
        items: [
          { fa: "نوروویروس (Caliciviridae): +ssRNA بدون پوشش؛ دوز عفونی بسیار کم؛ طغیان کشتی/مدرسه با استفراغ شدید", en: "Norovirus: naked +ssRNA, ultra-low infectious dose, explosive vomiting outbreaks" },
          { fa: "آستروویروس: نمای ستاره‌ای ۵ یا ۶ پر در EM؛ اسهال خفیف کودکان", en: "Astrovirus: 5- or 6-pointed star on EM; mild pediatric diarrhea" },
          { fa: "آدنوویروس انتریک (سروتیپ ۴۰ و ۴۱): اسهال طولانی‌تر در کودکان", en: "Enteric Adenovirus (types 40 & 41): prolonged childhood diarrhea" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "پیکورناویریده: راینو در برابر انترو",
        titleEn: "Picornaviridae: Rhino vs. Entero",
        items: [
          { fa: "ویروس‌های بسیار کوچک (Pico)، بدون پوشش، +ssRNA (پلی‌پروتئین واحد)", en: "Tiny non-enveloped +ssRNA translating a single polyprotein" },
          { fa: "راینوویروس: حساس به اسید (pH < 5)، دمای بهینه ۳۳°C، گیرنده ICAM-1 ← سرماخوردگی", en: "Rhinovirus: acid-labile, optimal 33°C, ICAM-1 receptor → common cold" },
          { fa: "انتروویروس‌ها (پولیو، کوکساکی، اکو): مقاوم به اسید معده ← تکثیر گوارشی و انتشار خونی", en: "Enteroviruses: acid-stable → GI replication & hematogenous spread" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "پولیوویروس و واکسن‌های IPV/OPV",
        titleEn: "Poliovirus & IPV vs. OPV",
        items: [
          { fa: "گیرنده CD155؛ تخریب نورون‌های حرکتی شاخ قدامی نخاع ← فلج شل حاد نامتقارن (بدون اختلال حسی)", en: "CD155 receptor; anterior horn motor neuron lysis → asymmetric flaccid paralysis" },
          { fa: "IPV (سالک — کشته‌شدهٔ تزریقی): IgG سرمی، بدون خطر VAPP، ایمنی مخاطی کمتر", en: "IPV (Salk, killed): serum IgG, zero VAPP risk, limited gut IgA" },
          { fa: "OPV (سابین — زندهٔ خوراکی): القای قوی IgA روده‌ای و ایمنی جمعی، خطر نادر VAPP", en: "OPV (Sabin, live oral): strong mucosal IgA & herd immunity, rare VAPP" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "کوکساکی، اکو و انتروویروس ۷۰/۷۱",
        titleEn: "Coxsackie, Echo & EV-70/71",
        items: [
          { fa: "کوکساکی A: هرپانژینا (وزیکول کام نرم) و بیماری دست-پا-دهان (HFMD)", en: "Coxsackie A: herpangina & hand-foot-and-mouth disease (HFMD)" },
          { fa: "کوکساکی B: میوکاردیت، پریکاردیت و پلورودینی (بیماری برنهولم)", en: "Coxsackie B: myocarditis, pericarditis & pleurodynia (Bornholm)" },
          { fa: "اکوویروس: شایع‌ترین علت مننژیت آسپتیک؛ EV-70: کونژنکتیویت هموراژیک حاد", en: "Echovirus: leading aseptic meningitis; EV-70: acute hemorrhagic conjunctivitis" }
        ]
      }
    ]
  },

  mod14: {
    id: "mod14",
    fileKey: "mod14",
    order: 14,
    titleFa: "مبحث ۱۴: هپاتیت‌های ویروسی A تا E",
    titleEn: "Module 14: Viral Hepatitis A–E",
    subtitleFa: "مقایسهٔ پنج ویروس، تفسیر سرولوژی HBV، HCV/DAA و HDV",
    subtitleEn: "Comparison, HBV Serology, HCV/DAAs & HDV",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "HAV و HEV (انتقال مدفوعی-دهانی)",
        titleEn: "HAV & HEV (Fecal-Oral)",
        items: [
          { fa: "هر دو بدون پوشش، RNA مثبت، فقط هپاتیت حاد (بدون مزمن‌شدن در فرد سالم)", en: "Both naked +ssRNA, acute self-limited hepatitis (no chronicity in immunocompetent)" },
          { fa: "HAV (پیکورناویریده): IgM anti-HAV = حاد؛ واکسن کشته‌شده مؤثر", en: "HAV (Picornaviridae): IgM anti-HAV = acute; effective killed vaccine" },
          { fa: "HEV (هپه‌ویریده): مرگ‌ومیر بالا (۱۵–۲۵٪) در سه‌ماههٔ سوم بارداری", en: "HEV (Hepeviridae): high maternal mortality (15–25%) in 3rd trimester" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "HBV: ساختار و چرخهٔ تکثیر",
        titleEn: "HBV Structure & Replication",
        items: [
          { fa: "تنها ویروس DNA هپاتیت (Hepadnaviridae)؛ dsDNA حلقوی نیمه‌کامل + پلیمراز دارای RT", en: "ONLY DNA hepatitis virus; partially dsDNA replicating via RNA intermediate & RT" },
          { fa: "ذرهٔ دین (Dane particle) عفونی + رشته‌ها و کرات غیرعفونی HBsAg", en: "Infectious Dane particle + abundant non-infectious HBsAg spheres/filaments" },
          { fa: "انتقال: خون، جنسی و عمودی (۹۰٪ احتمال مزمن‌شدن در نوزادان!)", en: "Transmission: parenteral, sexual & vertical (~90% neonatal chronicity)" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "تفسیر طلایی سرولوژی HBV",
        titleEn: "HBV Serology Interpretation",
        items: [
          { fa: "حاد: HBsAg (+) و IgM anti-HBc (+) | دورهٔ پنجره: فقط IgM anti-HBc (+)", en: "Acute: HBsAg+ & IgM anti-HBc+ | Window: IgM anti-HBc+ ONLY" },
          { fa: "مزمن: HBsAg (+) بیش از ۶ ماه + IgG anti-HBc (+) | HBeAg (+) = سرایت‌پذیری بالا", en: "Chronic: HBsAg+ >6 mo + IgG anti-HBc+ | HBeAg+ = high infectivity" },
          { fa: "بهبودی: Anti-HBs (+) و IgG anti-HBc (+) | واکسینه: فقط Anti-HBs (+)", en: "Recovered: Anti-HBs+ & IgG anti-HBc+ | Vaccinated: Anti-HBs+ ONLY" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "HCV و درمان انقلابی DAA",
        titleEn: "HCV & DAA Cure",
        items: [
          { fa: "فلاوی‌ویریده (+ssRNA پوشش‌دار)؛ تنوع ژنتیکی شدید (فاقد واکسن)", en: "Flaviviridae (enveloped +ssRNA); extreme quasispecies diversity (no vaccine)" },
          { fa: "بالاترین نرخ مزمن‌شدن (~۷۵–۸۵٪) ← سیروز، HCC و کرایوگلوبولینمی", en: "Highest chronicity rate (~75–85%) → cirrhosis, HCC & cryoglobulinemia" },
          { fa: "غربالگری با Anti-HCV و تأیید عفونت فعال با HCV RNA PCR", en: "Screen with Anti-HCV; confirm active infection via HCV RNA PCR" },
          { fa: "درمان قطعی (>۹۵٪ SVR) با داروهای DAA (سوفوسبوویر، لدپاسویر، ولپاتاسویر)", en: "Curative (>95% SVR) Direct-Acting Antivirals (Sofosbuvir, Velpatasvir)" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "HDV (دلتا) و پیشگیری",
        titleEn: "HDV & Prevention",
        items: [
          { fa: "ویروس ناقص (Defective RNA) نیازمند پوشش HBsAg ویروس هپاتیت B", en: "Defective circular −ssRNA requiring HBV's HBsAg envelope" },
          { fa: "عفونت سوارشده (Superinfection روی ناقل HBV) ← بسیار شدیدتر از Coinfection", en: "Superinfection on chronic HBV → far higher fulminant/cirrhosis risk" },
          { fa: "واکسیناسیون نوترکیب هپاتیت B هم‌زمان از HBV و HDV پیشگیری می‌کند (+ HBIG در نوزاد)", en: "Recombinant HBsAg vaccine prevents BOTH HBV & HDV (+ neonatal HBIG)" }
        ]
      }
    ]
  },

  mod15: {
    id: "mod15",
    fileKey: "mod15",
    order: 15,
    titleFa: "مبحث ۱۵: رتروویروس‌ها و HIV/AIDS",
    titleEn: "Module 15: Retroviruses & HIV/AIDS",
    subtitleFa: "ساختار HIV، تروپیسم، سیر بالینی، تشخیص، HAART و HTLV-1",
    subtitleEn: "HIV Structure, Tropism, Clinical Course, Diagnosis, ART & HTLV-1",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "ساختار و ژنوم HIV",
        titleEn: "HIV Structure & Genome",
        items: [
          { fa: "رتروویریده (لنتی‌ویروس)؛ ژنوم دیپلوئید (۲ نسخه +ssRNA یکسان)، کپسید مخروطی (p24)", en: "Lentivirus; diploid genome (2 identical +ssRNA), conical p24 capsid" },
          { fa: "۳ ژن ساختاری اصلی: gag (p24/p17)، pol (RT، اینتگراز، پروتئاز)، env (gp120/gp41)", en: "Core genes: gag (p24), pol (RT, integrase, protease), env (gp120/gp41)" },
          { fa: "آنزیم RT فاقد تصحیح خطا ← جهش سریع و فرار ایمنی/دارویی", en: "Error-prone Reverse Transcriptase → rapid immune & drug escape" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "تروپیسم و ورود به سلول",
        titleEn: "Tropism & Entry",
        items: [
          { fa: "اتصال gp120 به گیرندهٔ اصلی CD4 (لنفوسیت T کمک‌کننده و ماکروفاژ)", en: "gp120 binds primary CD4 receptor (Th cells & macrophages)" },
          { fa: "کمک‌گیرندهٔ CCR5 (سویه‌های R5 ماکروفاژتروپیک در فاز اولیه؛ جهش CCR5-Δ32 مقاوم)", en: "CCR5 co-receptor (early R5 strains; CCR5-Δ32 homozygotes resistant)" },
          { fa: "کمک‌گیرندهٔ CXCR4 (سویه‌های X4 در فازهای دیررس)؛ gp41 مسئول ادغام غشا", en: "CXCR4 co-receptor (late X4 strains); gp41 mediates membrane fusion" }
        ]
      },
      {
        color: "#8f4a3f",
        titleFa: "سیر بالینی و عفونت‌های فرصت‌طلب",
        titleEn: "Clinical Course & OIs",
        items: [
          { fa: "۱. سندروم رتروویرال حاد (شبیه مونونوکلئوز، ویرمی بسیار بالا) ← ۲. نهفتگی بالینی", en: "1. Acute retroviral syndrome (high viremia) → 2. Clinical latency" },
          { fa: "۳. AIDS: شمارش CD4 < 200 یا بروز بیماری‌های تعریف‌کنندهٔ ایدز", en: "3. AIDS: CD4 <200/µL or AIDS-defining opportunistic conditions" },
          { fa: "CD4 < 200: پنومونی PCP | < 100: توکسوپلاسموز، کریپتوکوک | < 50: MAC، رتینیت CMV", en: "CD4 <200: PCP | <100: Toxo, Cryptococcus | <50: MAC, CMV retinitis" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "تشخیص و درمان (HAART)",
        titleEn: "Diagnosis & HAART",
        items: [
          { fa: "آزمایش نسل چهارم (Ag p24 + Ab HIV-1/2): کوتاه‌کردن دورهٔ پنجره به ~۲ هفته", en: "4th-gen combo (p24 Ag + HIV-1/2 Ab): narrows window to ~2 weeks" },
          { fa: "تأیید با تست افتراقی HIV-1/2 و اندازه‌گیری بار ویروسی (HIV RNA PCR)", en: "Confirm with HIV-1/2 differentiation assay & HIV RNA viral load" },
          { fa: "رژیم استاندارد: ۲ NRTI + ۱ INSTI (دولوتگراویر)؛ U=U (بار غیرقابل‌تشخیص = غیرقابل‌انتقال)", en: "First-line ART: 2 NRTIs + 1 INSTI; U=U (Undetectable = Untransmittable)" }
        ]
      },
      {
        color: "#5b528c",
        titleFa: "HTLV-1 (آنکوویروس انسانی)",
        titleEn: "HTLV-1",
        items: [
          { fa: "رتروویروس دلتارتروویروس (بومی در بخش‌هایی از ایران مانند خراسان و ژاپن)", en: "Deltaretrovirus (endemic in parts of Iran e.g. Khorasan & Japan)" },
          { fa: "ایجاد لوسمی/لنفوم سلول T بالغین (ATLL — سلول‌های گل‌مانند) و میلوپاتی اسپاستیک (HAM/TSP)", en: "Causes Adult T-cell Leukemia/Lymphoma (flower cells) & HAM/TSP" }
        ]
      }
    ]
  },

  mod16: {
    id: "mod16",
    fileKey: "mod16",
    order: 16,
    titleFa: "مبحث ۱۶: تشخیص آزمایشگاهی ویروس‌ها",
    titleEn: "Module 16: Laboratory Diagnosis of Viruses",
    subtitleFa: "انتخاب نمونه، ۵ روش تشخیصی، دورهٔ پنجره و PCR",
    subtitleEn: "Specimen Selection, 5 Methods, Window Period & PCR",
    branches: [
      {
        color: "#2f6b46",
        titleFa: "اصول انتخاب و انتقال نمونه",
        titleEn: "Specimen Selection & Transport",
        items: [
          { fa: "نمونه‌گیری در فاز حاد (اوج دفع ویروس) و از اندام هدف مطابق تروپیسم", en: "Collect early in acute phase from target site matching tropism" },
          { fa: "استفاده از محیط انتقال ویروسی (VTM) و حفظ زنجیرهٔ سرد (۴°C یا −۷۰°C برای طولانی‌مدت)", en: "Use Viral Transport Medium (VTM) at 4°C (or −70°C long-term; never −20°C)" },
          { fa: "اجتناب از سواب چوبی/آلژینات کلسیم (مهارکنندهٔ PCR و سمی برای ویروس)", en: "Avoid wooden/calcium-alginate swabs (inhibit PCR & viral viability)" }
        ]
      },
      {
        color: "#1d6b60",
        titleFa: "کشت سلولی و میکروسکوپ",
        titleEn: "Cell Culture & Microscopy",
        items: [
          { fa: "اثر سیتوپاتیک (CPE): گردشدن، لیز، سنسیشیوم (پارامیکسو/HSV)، هماادزورپشن", en: "Cytopathic effect (CPE): rounding, lysis, syncytia, hemadsorption" },
          { fa: "سیتولوژی نوری: اجسام انکلوزیونی (نگری، چشم جغد، Cowdry A، تزانک)", en: "Light cytology: Negri, owl's-eye, Cowdry A, Tzanck giant cells" },
          { fa: "میکروسکوپ الکترونی (EM): تشخیص ویروس‌های غیرقابل‌کشت گوارشی و پاکس (نیاز به تیتر بالا)", en: "Electron microscopy: unculturable GI/pox viruses (needs high titer)" }
        ]
      },
      {
        color: "#7d6a22",
        titleFa: "تشخیص آنتی‌ژن و سرولوژی",
        titleEn: "Antigen Tests & Serology",
        items: [
          { fa: "تست‌های سریع آنتی‌ژن (ELISA، DFA، ایمونوکروماتوگرافی): سریع ولی حساسیت کمتر از PCR", en: "Rapid Ag tests (ELISA, DFA, lateral flow): fast, lower sensitivity than PCR" },
          { fa: "تشخیص عفونت حاد: IgM اختصاصی یا افزایش ≥ ۴ برابری تیتر IgG بین فاز حاد و نقاهت", en: "Acute diagnosis: specific IgM or ≥4-fold rise in paired IgG titers" },
          { fa: "دورهٔ پنجره (Window Period): فاصلهٔ عفونت تا مثبت‌شدن آنتی‌بادی (نیاز به PCR/آنتی‌ژن)", en: "Window period: Ab-negative early phase requiring PCR or Ag testing" },
          { fa: "Avidity پایین IgG ← عفونت اخیر | Avidity بالا ← عفونت قدیمی", en: "Low IgG avidity = recent infection | High avidity = past infection" }
        ]
      },
      {
        color: "#2b5c8f",
        titleFa: "روش‌های مولکولی (PCR و Real-Time)",
        titleEn: "Molecular Diagnostics (PCR)",
        items: [
          { fa: "استاندارد طلایی نوین با بالاترین حساسیت و ویژگی حتی در ویروس‌های غیرقابل‌کشت", en: "Modern gold standard with highest sensitivity & specificity" },
          { fa: "RT-PCR برای ویروس‌های RNA (تبدیل RNA به cDNA پیش از تکثیر)", en: "RT-PCR for RNA viruses (reverse transcription to cDNA first)" },
          { fa: "Real-Time PCR (کمی): پایش بار ویروسی (HIV، HBV، HCV، CMV)؛ مقدار Ct کمتر = بار بیشتر", en: "Quantitative Real-Time PCR: viral load monitoring; lower Ct = higher load" },
          { fa: "پانل‌های Multiplex PCR: تشخیص هم‌زمان چند پاتوژن تنفسی یا مننژیت", en: "Multiplex PCR panels: simultaneous syndromic pathogen detection" }
        ]
      }
    ]
  }
};
