#!/usr/bin/env python3
"""
Medical Virology Portal — Authored Question Bank Expansion Script
=================================================================
Adds 5 high-yield, bilingual (FA/EN) authored MCQs with detailed clinical
rationales and section links to each of the 16 modules (+80 questions total),
then synchronizes `quizCount` in `js/modules/catalog.js`.
"""

from __future__ import annotations

import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = PROJECT_ROOT / "js" / "modules"
CATALOG_JS = MOD_DIR / "catalog.js"


def q(
    qid: str,
    section_id: str,
    stem_fa: str,
    stem_en: str,
    options: list[tuple[str, str]],
    correct_index: int,
    rat_fa: str,
    rat_en: str,
) -> dict:
    return {
        "id": qid,
        "source": "authored",
        "sectionId": section_id,
        "stemFa": stem_fa,
        "stemEn": stem_en,
        "options": [{"fa": fa, "en": en} for fa, en in options],
        "correctIndex": correct_index,
        "rationaleFa": rat_fa,
        "rationaleEn": rat_en,
    }


NEW_QUESTIONS: dict[str, list[dict]] = {
    "mod01.js": [
        q(
            "g1-auth-101", "g1-structure",
            "کدام ویژگی باعث می‌شود ویروس‌های بدون پوشش (Naked) نسبت به ویروس‌های پوشش‌دار در محیط پایدارتر باشند؟",
            "Which property makes non-enveloped (naked) viruses more environmentally stable than enveloped viruses?",
            [
                ("داشتن پوشش لیپیدی دولایه مقاوم به اتر", "Possessing an ether-resistant lipid bilayer"),
                ("فقدان غشای لیپیدی حساس به شوینده‌ها، صفرا و خشکی", "Lack of a lipid membrane vulnerable to detergents, bile, and drying"),
                ("وجود ریبوزوم‌های ترمیم‌کننده در کپسید", "Presence of repair ribosomes inside the capsid"),
                ("داشتن ژنوم دیپلوئید در تمام موارد", "Having a diploid genome in all cases"),
            ],
            1,
            "پوشش لیپیدی ویروس‌های پوشش‌دار به‌سرعت توسط اتر، کلروفرم، اسید معده، نمک‌های صفراوی و خشکی تخریب می‌شود؛ بنابراین ویروس‌های بدون پوشش پایداری محیطی بالاتری دارند و اغلب از راه مدفوعی-دهانی منتقل می‌شوند.",
            "Lipid envelopes are rapidly disrupted by ether, detergents, gastric acid, bile salts, and desiccation; naked capsids withstand harsh environments and frequently transmit via the fecal–oral route.",
        ),
        q(
            "g1-auth-102", "g1-genome",
            "در طبقه‌بندی بالتیمور، کدام گروه ویروسی برای شروع رونویسی بلافاصله پس از ورود به سلول میزبان، ناگزیر است آنزیم RdRp را درون ویریون خود حمل کند؟",
            "In the Baltimore classification, which viral group must package its own RNA-dependent RNA polymerase (RdRp) inside the virion to initiate transcription?",
            [
                ("ویروس‌های +ssRNA (گروه IV)", "Positive-sense ssRNA viruses (Group IV)"),
                ("ویروس‌های −ssRNA (گروه V)", "Negative-sense ssRNA viruses (Group V)"),
                ("ویروس‌های dsDNA هسته‌ای (گروه I)", "Nuclear dsDNA viruses (Group I)"),
                ("پاروویروس‌های ssDNA (گروه II)", "ssDNA parvoviruses (Group II)"),
            ],
            1,
            "ژنوم RNA منفی نمی‌تواند مستقیماً توسط ریبوزوم میزبان ترجمه شود و سلول میزبان نیز آنزیم RdRp ندارد؛ بنابراین تمام ویروس‌های −ssRNA باید RdRp را درون ویریون همراه خود بیاورند.",
            "Negative-sense RNA cannot be translated directly by host ribosomes, and host cells lack RdRp; thus −ssRNA viruses must carry virion-associated RdRp.",
        ),
        q(
            "g1-auth-103", "g1-replication",
            "دورهٔ خفا (Eclipse phase) در منحنی رشد تک‌مرحله‌ای ویروس به چه معناست؟",
            "What defines the eclipse phase in a one-step viral growth curve?",
            [
                ("زمانی که ویریون‌های جدید در حال جوانه‌زنی از غشا هستند", "The period when progeny virions bud from the membrane"),
                ("فاصلهٔ پس از پوشش‌برداری تا پیش از مونتاژ نخستین ویریون‌های عفونی داخل سلول", "The interval after uncoating before the first infectious progeny virions are assembled"),
                ("دورهٔ نهفتگی مادام‌العمر در گانگلیون عصبی", "Lifelong latency inside sensory ganglia"),
                ("زمان لازم برای تولید آنتی‌بادی IgG توسط میزبان", "The time required for host IgG seroconversion"),
            ],
            1,
            "پس از ورود و پوشش‌برداری، ساختار ویریون کامل از هم می‌پاشد و تا پیش از سنتز و مونتاژ نخستین ذرات عفونی جدید، هیچ ویروس عفونی کاملی در داخل سلول قابل کشف نیست (دورهٔ خفا).",
            "Following entry and uncoating, intact infectious virions disappear until newly synthesized genomes and capsids assemble into the first infectious progeny.",
        ),
        q(
            "g1-auth-104", "g1-families",
            "کدام جفت از خانواده‌های ویروسی به‌ترتیب «استثنای تکثیر DNA در سیتوپلاسم» و «استثنای تکثیر RNA در هسته» محسوب می‌شوند؟",
            "Which pair of viral families represents the 'cytoplasmic DNA replication exception' and a 'nuclear RNA replication exception', respectively?",
            [
                ("هرپس‌ویریده و پیکورناویریده", "Herpesviridae and Picornaviridae"),
                ("پاکس‌ویریده و اورتومیکسوویریده (آنفلوانزا)", "Poxviridae and Orthomyxoviridae (Influenza)"),
                ("آدنوویریده و کروناویریده", "Adenoviridae and Coronaviridae"),
                ("پارووویریده و پارامیکسوویریده", "Parvoviridae and Paramyxoviridae"),
            ],
            1,
            "پاکس‌ویروس‌ها تنها ویروس‌های DNA هستند که تمام چرخهٔ خود را در سیتوپلاسم طی می‌کنند، و آنفلوانزا (اورتومیکسوویریده) همراه با رتروویروس‌ها استثناهای تکثیر RNA در هسته هستند.",
            "Poxviruses are the only DNA viruses replicating exclusively in the cytoplasm, while Orthomyxoviruses (influenza) and Retroviruses are the classic RNA viruses with nuclear replication steps.",
        ),
        q(
            "g1-auth-105", "g1-taxonomy",
            "کدام خانوادهٔ ویروسی دارای ژنوم DNA تک‌رشته‌ای (ssDNA) و کوچک‌ترین اندازه در میان ویروس‌های DNA انسانی است؟",
            "Which viral family possesses a single-stranded DNA (ssDNA) genome and is the smallest human DNA virus?",
            [
                ("پولیوماویریده", "Polyomaviridae"),
                ("پاپیلوماویریده", "Papillomaviridae"),
                ("پارووویریده", "Parvoviridae"),
                ("هپادناویریده", "Hepadnaviridae"),
            ],
            2,
            "پارووویریده (مانند پاروویروس B19) تنها خانوادهٔ ویروس‌های DNA انسانی با ژنوم تک‌رشته‌ای (ssDNA) و فاقد پوشش است.",
            "Parvoviridae (including Parvovirus B19) is the only medically important human DNA virus family with a single-stranded DNA genome.",
        ),
    ],
    "mod02.js": [
        q(
            "g2-auth-101", "g2-immunity",
            "کدام مکانیسم اصلی اینترفرون‌های تیپ I (IFN-α/β) برای ایجاد «حالت ضدویروسی» در سلول‌های مجاور است؟",
            "What is the primary mechanism by which Type I interferons (IFN-α/β) induce an antiviral state in neighboring cells?",
            [
                ("تخریب مستقیم کپسید ویروس در فضای خارج‌سلولی", "Direct lysis of viral capsids extracellularly"),
                ("القای آنزیم‌های PKR و RNase L جهت مهار ترجمه و تخریب mRNA ویروسی", "Induction of PKR and RNase L to halt translation and degrade viral mRNA"),
                ("افزایش تولید IgE توسط ماست‌سل‌ها", "Stimulating IgE release from mast cells"),
                ("کاهش بیان مولکول‌های MHC کلاس I", "Downregulating MHC class I expression"),
            ],
            1,
            "اینترفرون‌های تیپ I با القای پروتئین کیناز PKR (توقف سنتز پروتئین) و مسیر ۲′-۵′ اولیگوآدنیلات سنتتاز / RNase L (تخریب mRNA) سلول‌های مجاور را در برابر تکثیر ویروس مقاوم می‌کنند.",
            "Type I IFNs induce PKR (inhibiting protein synthesis via eIF2α phosphorylation) and OAS/RNase L (degrading viral mRNA), while upregulating MHC class I.",
        ),
        q(
            "g2-auth-102", "g2-antivirals",
            "علت انتخابی‌بودن داروی آسیکلوویر برای سلول‌های آلوده به HSV و VZV چیست؟",
            "Why is acyclovir selectively active in cells infected with HSV or VZV?",
            [
                ("فقط توسط آنزیم تیمیدین کیناز (TK) ویروسی به فرم مونوفسفات فعال می‌شود", "It requires viral thymidine kinase (TK) for initial monophosphorylation"),
                ("مستقیماً پروتئین پوشش لیپیدی ویروس را حل می‌کند", "It directly dissolves the viral lipid envelope"),
                ("فقط به ریبوزوم‌های ویروسی متصل می‌شود", "It binds exclusively to viral ribosomes"),
                ("تنها در سلول‌های کبدی فعال می‌گردد", "It is activated exclusively in hepatocytes"),
            ],
            0,
            "مرحلهٔ نخست فسفریلاسیون آسیکلوویر وابسته به تیمیدین کیناز (TK) ویروسی در HSV/VZV است؛ سپس کینازهای میزبان آن را به تری‌فسفات تبدیل کرده و موجب خاتمهٔ زنجیرهٔ DNA ویروسی می‌شود.",
            "Initial monophosphorylation of acyclovir depends on viral thymidine kinase (TK); host kinases then form acyclovir triphosphate, which terminates viral DNA chain elongation.",
        ),
        q(
            "g2-auth-103", "g2-vaccines",
            "تجویز واکسن‌های زندهٔ ضعیف‌شده (مانند MMR و واریسلا) به‌طور کلی در کدام گروه از بیماران منع مصرف دارد؟",
            "Live attenuated vaccines (such as MMR and varicella) are generally contraindicated in which patient group?",
            [
                ("افراد سالم بالای ۵۰ سال", "Healthy adults over 50 years old"),
                ("زنان باردار و بیماران دچار نقص ایمنی شدید سلولی", "Pregnant women and patients with severe cellular immunodeficiency"),
                ("بیماران مبتلا به سرماخوردگی خفیف بدون تب", "Patients with a mild afebrile common cold"),
                ("کارکنان آزمایشگاه‌های تشخیص طبی", "Clinical laboratory personnel"),
            ],
            1,
            "واکسن‌های زندهٔ ضعیف‌شده قابلیت تکثیر محدود در بدن دارند و در بارداری (خطر بالقوه برای جنین) و نقص ایمنی شدید (خطر عفونت منتشر واکسنی) منع مصرف دارند.",
            "Because live attenuated vaccines replicate in vivo, they are contraindicated during pregnancy and in severely immunocompromised individuals.",
        ),
        q(
            "g2-auth-104", "g2-prions",
            "کدام تغییر بیوشیمیایی اساس بیماری‌زایی پریون‌ها (تبدیل PrPᶜ به PrPˢᶜ) را تشکیل می‌دهد؟",
            "Which biochemical change underlies prion pathogenesis (conversion of PrPᶜ to PrPˢᶜ)?",
            [
                ("جهش در ژنوم RNA دو‌رشته‌ای پریون", "Mutation of the prion's dsRNA genome"),
                ("تبدیل ساختار فضایی غنی از مارپیچ آلفا (α-helix) به صفحهٔ بتا (β-sheet) مقاوم به پروتئاز", "Conformational shift from α-helix-rich PrPᶜ to protease-resistant β-sheet-rich PrPˢᶜ"),
                ("حذف غشای لیپیدی اطراف کپسید پریون", "Loss of the prion's lipid envelope"),
                ("ادغام DNA پریون در کروموزوم نورون", "Integration of prion DNA into neuronal chromosomes"),
            ],
            1,
            "پریون‌ها فاقد هرگونه اسید نوکلئیک هستند؛ PrPˢᶜ به‌عنوان الگو عمل کرده و پروتئین طبیعی PrPᶜ را از ساختار آلفا-هلیکس حساس به پروتئاز به ساختار بتا-شیت نامحلول و مقاوم تبدیل می‌کند.",
            "Prions contain no nucleic acid; misfolded β-sheet-rich PrPˢᶜ templates the conversion of normal α-helix-rich PrPᶜ into protease-resistant amyloid aggregates.",
        ),
        q(
            "g2-auth-105", "g2-outcomes",
            "کدام گزینه بهترین مثال برای «عفونت نهفته» (Latent infection) با دوره‌های عود علامت‌دار است؟",
            "Which of the following is the classic example of a latent viral infection with periodic symptomatic reactivation?",
            [
                ("عفونت ویروس هپاتیت A", "Hepatitis A virus infection"),
                ("عفونت هرپس سیمپلکس (HSV-1) در گانگلیون تری‌ژمینال", "Herpes simplex virus (HSV-1) in the trigeminal ganglion"),
                ("عفونت راینوویروس در مخاط بینی", "Rhinovirus infection of nasal mucosa"),
                ("عفونت روتاویروس در انتروسیت‌ها", "Rotavirus infection of enterocytes"),
            ],
            1,
            "در عفونت نهفته مانند HSV-1، ژنوم ویروس بدون تولید ذرات عفونی در گانگلیون حسی باقی می‌ماند و در اثر استرس، تب یا نور UV دوباره فعال می‌شود.",
            "In latent infections like HSV-1, the viral genome persists silently in sensory ganglia without active virion production until reactivated by triggers.",
        ),
    ],
    "mod03.js": [
        q(
            "g3-auth-101", "hsv-hsv12",
            "شایع‌ترین علت آنسفالیت ویروسی اسپورادیک کشنده با درگیری کلاسیک لوب تمپورال کدام ویروس است؟",
            "Which virus is the most common cause of fatal sporadic viral encephalitis classically affecting the temporal lobe?",
            [
                ("CMV", "Cytomegalovirus (CMV)"),
                ("HSV-1", "Herpes simplex virus type 1 (HSV-1)"),
                ("HHV-6", "Human herpesvirus 6 (HHV-6)"),
                ("EBV", "Epstein-Barr virus (EBV)"),
            ],
            1,
            "HSV-1 شایع‌ترین عامل آنسفالیت هرپسی اسپورادیک در بزرگسالان است که به‌طور تیپیک لوب تمپورال را درگیر می‌کند و تشخیص آن با PCR مایع مغزی-نخاعی و درمان فوری با آسیکلوویر وریدی است.",
            "HSV-1 is the leading cause of sporadic necrotizing temporal lobe encephalitis, diagnosed by CSF PCR and treated emergently with IV acyclovir.",
        ),
        q(
            "g3-auth-102", "hsv-vzv",
            "کدام ویژگی راش پوستی، آبله‌مرغان (VZV) را از آبله (Variola) متمایز می‌کند؟",
            "Which rash characteristic distinguishes varicella (VZV) from smallpox (variola)?",
            [
                ("تمام ضایعات در یک مرحلهٔ هم‌زمان هستند", "All lesions are in the exact same synchronous stage"),
                ("ضایعات ناهم‌زمان (ماکول، پاپول، وزیکول و کراست هم‌زمان) و با توزیع مرکزی‌تر روی تنه", "Asynchronous lesions in all stages simultaneously with a centripetal trunk distribution"),
                ("درگیری اختصاصی کف دست و کف پا بدون درگیری تنه", "Exclusive palm and sole involvement sparing the trunk"),
                ("عدم وجود خارش و وزیکول", "Complete absence of pruritus or vesicles"),
            ],
            1,
            "در آبله‌مرغان ضایعات به‌صورت موجی ظاهر می‌شوند، بنابراین ماکول، پاپول، وزیکول («شبنم روی گلبرگ رز») و کراست هم‌زمان دیده می‌شوند و توزیع عمدتاً مرکزی (تنه) دارد.",
            "Varicella produces successive crops of lesions so macules, papules, vesicles, and crusts coexist simultaneously, concentrated mainly on the trunk.",
        ),
        q(
            "g3-auth-103", "hsv-ebv",
            "گیرندهٔ سطحی اختصاصی ویروس اپشتین-بار (EBV) برای ورود به لنفوسیت‌های B کدام است؟",
            "Which surface receptor does Epstein-Barr virus (EBV) use to enter B lymphocytes?",
            [
                ("CD4", "CD4"),
                ("CD21 (CR2)", "CD21 (complement receptor 2)"),
                ("ICAM-1", "ICAM-1"),
                ("ACE2", "ACE2"),
            ],
            1,
            "ویروس EBV از طریق گلیکوپروتئین gp350 به گیرندهٔ CD21 (گیرندهٔ کمپلمان نوع ۲) روی سطح لنفوسیت‌های B متصل شده و وارد سلول می‌شود.",
            "EBV binds CD21 (CR2) on B lymphocytes via viral glycoprotein gp350 to initiate entry and B-cell immortalization.",
        ),
        q(
            "g3-auth-104", "hsv-cmv",
            "نوزادی با میکروسفالی، کلسیفیکاسیون‌های دور بطنی (Periventricular) در CT مغز، کری حسی-عصبی و پتشی متولد شده است. محتمل‌ترین عامل کدام است؟",
            "A neonate presents with microcephaly, periventricular brain calcifications, sensorineural hearing loss, and petechiae. What is the most likely pathogen?",
            [
                ("سایتومگالوویروس (CMV)", "Cytomegalovirus (CMV)"),
                ("پاروویروس B19", "Parvovirus B19"),
                ("HSV-2", "Herpes simplex virus type 2"),
                ("HHV-8", "Human herpesvirus 8"),
            ],
            0,
            "CMV شایع‌ترین علت عفونت مادرزادی ویروسی است و تریاد کلاسیک کلسیفیکاسیون دور بطنی، کری حسی-عصبی و کوریورتینیت همراه با سلول‌های چشم جغد ایجاد می‌کند.",
            "CMV is the most common congenital viral infection, classically causing periventricular calcifications, sensorineural hearing loss, and petechiae.",
        ),
        q(
            "g3-auth-105", "hsv-diag-tx",
            "در بیمار مبتلا به عفونت HSV مقاوم به آسیکلوویر به علت جهش در ژن تیمیدین کیناز (TK)، داروی انتخابی جایگزین کدام است؟",
            "In a patient with acyclovir-resistant HSV due to a viral thymidine kinase (TK) mutation, which alternative drug is indicated?",
            [
                ("والاسیکلوویر", "Valacyclovir"),
                ("فوسکارنت (Foscarnet)", "Foscarnet"),
                ("اوسلتامیویر", "Oseltamivir"),
                ("آمانتادین", "Amantadine"),
            ],
            1,
            "فوسکارنت یک آنالوگ پیروفسفات است که بدون نیاز به فعال‌سازی توسط تیمیدین کیناز ویروسی، مستقیماً DNA پلیمراز ویروس را مهار می‌کند.",
            "Foscarnet is a pyrophosphate analog that directly inhibits viral DNA polymerase without requiring activation by viral thymidine kinase.",
        ),
    ],
    "mod04.js": [
        q(
            "g4-auth-101", "hpv-oncogenesis",
            "مکانیسم دقیق انکوپروتئین‌های E6 و E7 در تیپ‌های پرخطر HPV (مانند ۱۶ و ۱۸) به‌ترتیب چیست؟",
            "What are the exact oncogenic mechanisms of high-risk HPV E6 and E7 proteins, respectively?",
            [
                ("E6 مهارکنندهٔ pRb و E7 تخریب‌کنندهٔ p53", "E6 inhibits pRb and E7 degrades p53"),
                ("E6 تخریب‌کنندهٔ p53 و E7 مهارکنندهٔ pRb", "E6 degrades p53 and E7 inhibits pRb"),
                ("هر دو باعث فعال‌شدن بیش‌ازحد p53 می‌شوند", "Both hyperactivate p53"),
                ("هر دو آنزیم‌های ترانس‌کریپتاز معکوس هستند", "Both function as reverse transcriptases"),
            ],
            1,
            "پروتئین E6 با تخریب پروتئین سرکوبگر تومور p53 مانع آپوپتوز می‌شود و پروتئین E7 با مهار pRb فاکتور رونویسی E2F را آزاد کرده و تکثیر بی‌مهار سلولی را القا می‌کند.",
            "HPV E6 promotes ubiquitin-mediated degradation of p53 (blocking apoptosis), while E7 binds and inactivates pRb (releasing E2F to drive S-phase entry).",
        ),
        q(
            "g4-auth-102", "hpv-clinical",
            "کدام تیپ‌های HPV عامل بیش از ۹۰٪ موارد زگیل‌های تناسلی (کندیلوما آکومیناتا) و پاپیلوماتوز راجعهٔ حنجره هستند؟",
            "Which HPV genotypes cause >90% of genital warts (condyloma acuminata) and recurrent respiratory papillomatosis?",
            [
                ("تیپ‌های ۱۶ و ۱۸", "Types 16 and 18"),
                ("تیپ‌های ۶ و ۱۱", "Types 6 and 11"),
                ("تیپ‌های ۱ و ۴", "Types 1 and 4"),
                ("تیپ‌های ۳۱ و ۳۳", "Types 31 and 33"),
            ],
            1,
            "تیپ‌های کم‌خطر HPV-6 و HPV-11 عامل اصلی زگیل‌های تناسلی و پاپیلوماتوز حنجره در نوزادان هستند، در حالی که تیپ‌های ۱۶ و ۱۸ عوامل اصلی سرطان دهانهٔ رحم‌اند.",
            "Low-risk HPV-6 and HPV-11 cause most condyloma acuminata and laryngeal papillomatosis, whereas high-risk HPV-16 and HPV-18 drive cervical carcinoma.",
        ),
        q(
            "g4-auth-103", "hpv-prevention",
            "ترکیب آنتی‌ژنی اصلی در واکسن‌های نوترکیب HPV (مانند گارداسیل) چیست؟",
            "What is the antigenic component used in recombinant HPV vaccines (such as Gardasil)?",
            [
                ("ویروس زندهٔ ضعیف‌شدهٔ HPV", "Live attenuated HPV virions"),
                ("ذرات شبه‌ویروس (VLP) ساخته‌شده از پروتئین کپسید اصلی L1", "Virus-like particles (VLPs) assembled from the major capsid protein L1"),
                ("انکوپروتئین‌های خالص‌شدهٔ E6 و E7", "Purified E6 and E7 oncoproteins"),
                ("پلاسمید DNA حاوی کل ژنوم ویروس", "DNA plasmid carrying the full viral genome"),
            ],
            1,
            "واکسن‌های HPV از پروتئین ساختاری L1 تشکیل شده‌اند که خودبه‌خود به ذرات شبه‌ویروس (VLP) فاقد DNA تبدیل می‌شوند و آنتی‌بادی خنثی‌کنندهٔ قوی القا می‌کنند.",
            "HPV vaccines consist of self-assembled virus-like particles (VLPs) made from recombinant L1 capsid protein, containing no viral DNA.",
        ),
        q(
            "g4-auth-104", "polyoma-jc-bk",
            "بیمار مبتلا به AIDS با CD4 کمتر از ۵۰ دچار ضعف پیشروندهٔ نیمهٔ بدن، اختلال بینایی و ضایعات متعدد مادهٔ سفید مغز بدون اثر توده‌ای در MRI شده است. عامل محتمل کدام است؟",
            "An AIDS patient with CD4 <50 develops progressive hemiparesis, visual deficits, and multifocal non-enhancing white-matter lesions on MRI. Which virus is responsible?",
            [
                ("پولیوماویروس JC (عامل PML)", "JC polyomavirus (causing PML)"),
                ("پولیوماویروس BK", "BK polyomavirus"),
                ("ویروس پاپیلومای انسانی تیپ ۱۶", "HPV type 16"),
                ("پاروویروس B19", "Parvovirus B19"),
            ],
            0,
            "فعال‌شدن مجدد ویروس JC در نقص ایمنی شدید سلولی باعث تخریب الیگودندروسیت‌ها و دمیلیناسیون پیشروندهٔ مادهٔ سفید مغز (PML) می‌شود.",
            "Reactivation of latent JC virus in severe cellular immunodeficiency destroys oligodendrocytes, producing progressive multifocal leukoencephalopathy (PML).",
        ),
        q(
            "g4-auth-105", "polyoma-jc-bk",
            "فعال‌شدن مجدد ویروس BK در گیرندگان پیوند کلیه و پیوند مغز استخوان به‌ترتیب چه عوارضی ایجاد می‌کند؟",
            "Reactivation of BK polyomavirus in kidney transplant and bone marrow transplant recipients classically causes which complications?",
            [
                ("آنسفالیت تمپورال و پنومونی", "Temporal encephalitis and pneumonia"),
                ("نفروپاتی پیوند کلیه و سیستیت هموراژیک", "Polyomavirus transplant nephropathy and hemorrhagic cystitis"),
                ("سرطان دهانهٔ رحم و زگیل پوستی", "Cervical carcinoma and cutaneous warts"),
                ("هپاتیت برق‌آسا و سیروز", "Fulminant hepatitis and cirrhosis"),
            ],
            1,
            "ویروس BK در اپی‌تلیوم توبول‌های کلیوی نهفته است و در سرکوب ایمنی پیوند کلیه موجب نفروپاتی/رد پیوند و در پیوند مغز استخوان موجب سیستیت هموراژیک می‌شود.",
            "Latent BK virus reactivates under transplant immunosuppression to cause BK nephropathy in renal transplants and hemorrhagic cystitis in HSCT patients.",
        ),
    ],
    "mod05.js": [
        q(
            "g5-auth-101", "pad-b19-patho",
            "چرا پاروویروس B19 اختصاصاً پیش‌سازهای گلبول قرمز (اریتروبلاست‌ها) را تخریب می‌کند؟",
            "Why does Parvovirus B19 selectively destroy erythroid progenitor cells?",
            [
                ("به دلیل اتصال به گیرندهٔ CD4 روی اریتروبلاست‌ها", "It binds CD4 receptors on erythroblasts"),
                ("به دلیل اتصال به آنتی‌ژن P گروه خونی (گلوبوزید) و نیاز به سلول‌های در حال تقسیم سریع", "It binds blood group P antigen (globoside) and requires rapidly dividing S-phase cells"),
                ("زیرا تنها سلول‌های دارای هموگلوبین دارای آنزیم RdRp هستند", "Only hemoglobin-containing cells express RdRp"),
                ("زیرا B19 فقط در سلول‌های بدون هسته تکثیر می‌شود", "Because B19 replicates only in anucleate cells"),
            ],
            1,
            "پاروویروس B19 فاقد پلیمراز است و به فاز S تقسیم سلولی وابسته است؛ گیرندهٔ اصلی آن گلوبوزید (آنتی‌ژن P) است که به‌وفور روی پیش‌سازهای اریتروئید بیان می‌شود.",
            "B19 lacks its own DNA polymerase (requiring S-phase dividing cells) and enters erythroid precursors via the globoside (blood group P) receptor.",
        ),
        q(
            "g5-auth-102", "pad-b19-clinical",
            "کودک مبتلا به کم‌خونی داسی‌شکل ناگهان دچار افت شدید هموگلوبین و کاهش شدید رتیکولوسیت‌ها (رتیکولوسیتوپنی) شده است. محتمل‌ترین عامل ویروسی کدام است؟",
            "A child with sickle cell disease suddenly develops severe anemia with profound reticulocytopenia. Which virus is the most likely trigger?",
            [
                ("آدنوویروس تیپ ۴۰", "Adenovirus type 40"),
                ("پاروویروس B19 (بحران آپلازی گذرا)", "Parvovirus B19 (transient aplastic crisis)"),
                ("ویروس سرخجه", "Rubella virus"),
                ("راینوویروس", "Rhinovirus"),
            ],
            1,
            "توقف گذرای خون‌سازی توسط B19 در بیماران با عمر کوتاه RBC (سیکل‌سل، تالاسمی، اسفروسیتوز) باعث «بحران آپلازی» خطرناک با افت هموگلوبین و رتیکولوسیت می‌شود.",
            "In patients with shortened RBC lifespan (sickle cell disease, hereditary spherocytosis), B19-induced arrest of erythropoiesis triggers a life-threatening transient aplastic crisis.",
        ),
        q(
            "g5-auth-103", "pad-b19-clinical",
            "ابتلای مادر باردار به پاروویروس B19 در سه‌ماههٔ دوم بارداری می‌تواند منجر به کدام عارضهٔ کلاسیک جنینی شود؟",
            "Maternal Parvovirus B19 infection during the second trimester classically risks which fetal complication?",
            [
                ("آب‌مروارید و PDA قلبی", "Cataracts and patent ductus arteriosus"),
                ("کم‌خونی شدید جنینی و هیدروپس فتالیس غیرایمنی", "Severe fetal anemia and non-immune hydrops fetalis"),
                ("کلسیفیکاسیون دور بطنی مغز", "Periventricular cerebral calcifications"),
                ("پاپیلوماتوز حنجرهٔ نوزاد", "Neonatal laryngeal papillomatosis"),
            ],
            1,
            "عبور B19 از جفت و تخریب پیش‌سازهای RBC در کبد جنین منجر به آنمی شدید، نارسایی قلبی با برون‌ده بالا و ادم جنینی (هیدروپس فتالیس غیرایمنی) می‌شود.",
            "Transplacental B19 infection suppresses fetal liver erythropoiesis, causing severe anemia, high-output cardiac failure, and non-immune hydrops fetalis.",
        ),
        q(
            "g5-auth-104", "pad-adeno-structure",
            "کدام ساختار منحصربه‌فرد در کپسید بیست‌وجهی آدنوویروس مسئول اتصال به گیرندهٔ سلولی و ویژگی هماگلوتیناسیون است؟",
            "Which distinctive structural component of the icosahedral adenovirus capsid mediates host attachment and hemagglutination?",
            [
                ("پوشش لیپیدی حاوی gp120", "Lipid envelope containing gp120"),
                ("رشته‌های فایبر (Fiber) متصل به پنتون در ۱۲ رأس کپسید", "Fiber spikes projecting from the penton bases at the 12 vertices"),
                ("اجسام جانبی دمبلی‌شکل", "Dumbbell-shaped lateral bodies"),
                ("کانال یونی M2", "M2 proton channel"),
            ],
            1,
            "کپسید بدون پوشش آدنوویروس دارای ۲۵۲ کپسومر است و در هر یک از ۱۲ رأس آن، پایهٔ پنتون همراه با یک زائدهٔ رشته‌ای (Fiber) قرار دارد که اتصال به سلول میزبان را انجام می‌دهد.",
            "Each of the 12 vertices of the naked 252-capsomere adenovirus capsid carries a penton base with a projecting fiber spike responsible for attachment.",
        ),
        q(
            "g5-auth-105", "pad-adeno-clinical",
            "سروتیپ‌های ۴ و ۷ آدنوویروس به‌طور کلاسیک عامل کدام سندروم بوده و چه واکسنی برای پیشگیری از آن‌ها استفاده می‌شود؟",
            "Adenovirus serotypes 4 and 7 classically cause which syndrome, and what vaccine prevents it?",
            [
                ("گاستروانتریت نوزادان — واکسن تزریقی کشته‌شده", "Infant gastroenteritis — killed injectable vaccine"),
                ("بیماری تنفسی حاد (ARD) در سربازان — واکسن زندهٔ خوراکی با پوشش روده‌ای", "Acute respiratory disease (ARD) in military recruits — live oral enteric-coated vaccine"),
                ("کراتوکونژنکتیویت اپیدمیک — واکسن mRNA", "Epidemic keratoconjunctivitis — mRNA vaccine"),
                ("سیستیت هموراژیک — آنتی‌بادی مونوکلونال", "Hemorrhagic cystitis — monoclonal antibody"),
            ],
            1,
            "آدنوویروس تیپ ۴ و ۷ موجب طغیان ARD در پادگان‌های نظامی می‌شود و واکسن زندهٔ خوراکی با کپسول مقاوم به اسید باعث ایمنی مخاطی بدون ایجاد عفونت تنفسی می‌گردد.",
            "Adenovirus types 4 and 7 cause military ARD outbreaks; a live oral enteric-coated tablet replicates safely in the GI tract to induce protective immunity.",
        ),
    ],
    "mod06.js": [
        q(
            "g6-auth-101", "pox-overview",
            "چرا پاکس‌ویروس‌ها با وجود داشتن ژنوم dsDNA قادرند کل چرخهٔ تکثیر خود را در سیتوپلاسم انجام دهند؟",
            "How are poxviruses able to complete their entire dsDNA replication cycle inside the cytoplasm?",
            [
                ("زیرا از RNA پلیمراز میتوکندری استفاده می‌کنند", "They borrow mitochondrial RNA polymerase"),
                ("زیرا آنزیم‌های کلیدی از جمله RNA پلیمراز وابسته به DNA را در ویریون خود حمل می‌کنند", "They package their own DNA-dependent RNA polymerase and transcription enzymes inside the virion"),
                ("زیرا غشای هسته را به‌طور کامل حل می‌کنند", "They dissolve the host nuclear membrane"),
                ("زیرا ژنوم آن‌ها مستقیماً مانند mRNA ترجمه می‌شود", "Their DNA genome is translated directly as mRNA"),
            ],
            1,
            "پاکس‌ویروس‌ها به‌علت تکثیر در سیتوپلاسم به آنزیم‌های هسته‌ای میزبان دسترسی ندارند، بنابراین RNA پلیمراز وابسته به DNA اختصاصی خود را درون ویریون حمل می‌کنند.",
            "Because poxviruses replicate in the cytoplasm away from host nuclear polymerases, they package their own virion-associated DNA-dependent RNA polymerase.",
        ),
        q(
            "g6-auth-102", "pox-smallpox",
            "کدام مجموعه عوامل باعث شد آبله (Smallpox) نخستین و تنها بیماری ویروسی انسانی کاملاً ریشه‌کن‌شده در جهان باشد؟",
            "Which combination of factors enabled the global eradication of smallpox?",
            [
                ("داشتن مخزن حیوانی گسترده و واکسن نیازمند دوز سالانه", "Wide animal reservoirs and annual booster vaccines"),
                ("میزبان منحصراً انسانی، نبود ناقل مزمن/خاموش، یک سروتیپ واحد و واکسن پایدار مؤثر", "Human-only host, no asymptomatic carriers, single serotype, and a stable effective vaccine"),
                ("درمان کامل با آنتی‌بیوتیک‌های بتالاکتام", "Curative therapy with beta-lactam antibiotics"),
                ("انتقال منحصراً از طریق نیش پشه", "Transmission exclusively by mosquito vectors"),
            ],
            1,
            "نداشتن مخزن حیوانی، مشخص‌بودن بالینی همهٔ مبتلایان (بدون ناقل خاموش)، ثبات آنتی‌ژنی (تک‌سروتیپ) و واکسن واکسینیای بسیار مؤثر، ریشه‌کنی آبله در سال ۱۹۸۰ را ممکن ساخت.",
            "Lack of an animal reservoir, absence of silent carriers, a single stable serotype, and the heat-stable vaccinia vaccine made eradication possible by 1980.",
        ),
        q(
            "g6-auth-103", "pox-zoonoses",
            "کدام علامت بالینی به‌طور کلاسیک به افتراق Mpox (آبلهٔ میمون) از آبلهٔ کلاسیک (Variola) کمک می‌کند؟",
            "Which clinical finding classically helps differentiate Mpox (monkeypox) from classic smallpox?",
            [
                ("لنفادنوپاتی برجسته (تورم غدد لنفاوی)", "Prominent lymphadenopathy"),
                ("عدم وجود تب در فاز پرودروم", "Absence of prodromal fever"),
                ("پاپول‌های ناف‌دار بدون التهاب", "Non-inflammatory umbilicated papules"),
                ("درگیری اختصاصی مخاط دهان", "Isolated oral mucosal involvement"),
            ],
            0,
            "تورم واضح غدد لنفاوی (لنفادنوپاتی) در فاز پرودروم یکی از نشانه‌های افتراقی مهم Mpox نسبت به آبلهٔ انسانی (Variola) است.",
            "Prominent lymphadenopathy during the prodrome is a hallmark clinical feature distinguishing Mpox from classic smallpox.",
        ),
        q(
            "g6-auth-104", "pox-molluscum",
            "کودکی با چندین پاپول گنبدی‌شکل مرواریدی و هم‌رنگ پوست با فرورفتگی مرکزی (Umbilicated) روی تنه مراجعه کرده است. تشخیص و نمای پاتولوژی آن چیست؟",
            "A child presents with pearly, dome-shaped, flesh-colored papules with central umbilication on the trunk. What is the diagnosis and histologic hallmark?",
            [
                ("هرپس سیمپلکس — اجسام Cowdry A", "Herpes simplex — Cowdry A bodies"),
                ("مولوسکوم کونتاژیوزوم — اجسام سیتوپلاسمی مولوسکوم (Henderson-Paterson)", "Molluscum contagiosum — intracytoplasmic molluscum bodies"),
                ("اورف — اجسام نگری", "Orf — Negri bodies"),
                ("زگیل معمولی — کویلوسیت هسته‌ای", "Common wart — nuclear koilocytes"),
            ],
            1,
            "پاپول‌های مرواریدی با فرورفتگی مرکزی نمای پاتوگنومونیک مولوسکوم کونتاژیوزوم (از پاکس‌ویریده) است و در پاتولوژی اجسام انکلوزیونی سیتوپلاسمی بزرگ (مولوسکوم) دیده می‌شود.",
            "Pearly umbilicated papules are diagnostic of molluscum contagiosum, characterized histologically by large eosinophilic intracytoplasmic molluscum bodies.",
        ),
        q(
            "g6-auth-105", "pox-cam",
            "در روش کلاسیک کشت پاکس‌ویروس‌ها روی غشای کوریوآلانتوئیک (CAM) تخم‌مرغ جنین‌دار، چه ضایعاتی شکل می‌گیرد؟",
            "In classic laboratory propagation of poxviruses on the chick embryo chorioallantoic membrane (CAM), what characteristic lesions develop?",
            [
                ("پلاک‌های برجسته یا «پاک» (Pocks) با مورفولوژی اختصاصی گونه", "Distinct raised pocks with species-characteristic morphology"),
                ("تشکیل سلول‌های چشم جغد در زرده", "Owl's-eye inclusions in the yolk sac"),
                ("هماادزورپشن بدون تغییر ظاهری غشا", "Hemadsorption without visible membrane lesions"),
                ("لیز کامل پوستهٔ آهکی تخم‌مرغ", "Dissolution of the eggshell"),
            ],
            0,
            "کشت پاکس‌ویروس‌ها روی غشای CAM جنین مرغ موجب ایجاد پلاک‌های سفید یا هموراژیک (Pock) می‌شود که شکل آن‌ها به افتراق واریولا، واکسینیا و کاوپاکس کمک می‌کرد.",
            "Poxviruses produce characteristic white or hemorrhagic pocks on the chick embryo CAM, historically used to differentiate variola, vaccinia, and cowpox.",
        ),
    ],
    "mod07.js": [
        q(
            "g7-auth-101", "flu-replication",
            "پدیدهٔ «Cap-snatching» در چرخهٔ تکثیر ویروس آنفلوانزا در کدام بخش سلول رخ داده و چه هدفی دارد؟",
            "Where does 'cap-snatching' occur during influenza replication and what is its purpose?",
            [
                ("در سیتوپلاسم برای ساخت پوشش لیپیدی", "In the cytoplasm to build the lipid envelope"),
                ("در هسته برای ربودن کلاهک ۵′ از mRNA سلول میزبان به‌عنوان پرایمر رونویسی ویروسی", "In the nucleus to steal 5' methylated caps from host pre-mRNAs as primers for viral transcription"),
                ("در غشای پلاسمایی برای اتصال به اسید سیالیک", "At the plasma membrane to bind sialic acid"),
                ("در دستگاه گلژی برای برش پروتئین HA", "In the Golgi to cleave HA"),
            ],
            1,
            "کمپلکس پلیمراز آنفلوانزا (PB2/PA) در هسته، قطعهٔ کلاهک ۵′ mRNA میزبان را بریده و به‌عنوان پرایمر شروع رونویسی mRNA ویروسی استفاده می‌کند (هدف داروی بالوکسویر).",
            "Influenza polymerase cleaves 5'-capped oligonucleotides from host nuclear pre-mRNAs to prime viral mRNA synthesis (targeted by baloxavir).",
        ),
        q(
            "g7-auth-102", "flu-drift-shift",
            "چرا «شیفت آنتی‌ژنی» (Antigenic Shift) و ایجاد پاندمی‌های جهانی منحصراً در آنفلوانزا تیپ A رخ می‌دهد؟",
            "Why do antigenic shift and global pandemics occur exclusively with Influenza A virus?",
            [
                ("زیرا تیپ B و C ژنوم قطعه‌قطعه ندارند", "Because Types B and C lack segmented genomes"),
                ("زیرا تیپ A علاوه بر انسان دارای مخازن حیوانی (پرندگان آبزی و خوک) برای بازآرایی قطعات ژنومی است", "Because Type A infects animal reservoirs (waterfowl, swine) allowing reassortment with human strains"),
                ("زیرا تیپ A دارای ژنوم DNA دو‌رشته‌ای است", "Because Type A has a dsDNA genome"),
                ("زیرا تیپ A فاقد پروتئین هماگلوتینین است", "Because Type A lacks hemagglutinin"),
            ],
            1,
            "تیپ A مخزن حیوانی گسترده (به‌ویژه پرندگان آبزی و خوک به‌عنوان ظرف اختلاط) دارد؛ عفونت هم‌زمان با دو سویهٔ متفاوت باعث تبادل قطعات RNA (Reassortment) و پیدایش زیرتیپ جدید پاندمیک می‌شود.",
            "Influenza A circulates in avian and swine reservoirs; coinfection in a mixing vessel (e.g., pigs) permits RNA segment reassortment creating novel pandemic subtypes.",
        ),
        q(
            "g7-auth-103", "flu-structure",
            "نقش اصلی آنزیم نورآمینیداز (NA) در سطح ویروس آنفلوانزا چیست؟",
            "What is the primary function of neuraminidase (NA) on the influenza virion surface?",
            [
                ("اتصال اولیهٔ ویروس به اسید سیالیک", "Initial attachment to host sialic acid"),
                ("برش اسید سیالیک برای آزادسازی ویریون‌های جدید و جلوگیری از تجمع آن‌ها", "Cleavage of sialic acid to release progeny virions and prevent self-aggregation"),
                ("اسیدی‌کردن داخل ویریون برای پوشش‌برداری", "Acidifying the virion interior for uncoating"),
                ("رونویسی معکوس RNA به DNA", "Reverse transcription of RNA to DNA"),
            ],
            1,
            "نورآمینیداز پیوند اسید سیالیک را می‌شکند تا ویریون‌های تازه‌ساخته‌شده از سطح سلول آلوده جدا شوند و در موکوس تنفسی به هم نچسبند (هدف داروهای اوسلتامیویر و زانامیویر).",
            "NA cleaves terminal sialic acid residues so budding progeny virions escape the host cell membrane and respiratory mucus (target of oseltamivir/zanamivir).",
        ),
        q(
            "g7-auth-104", "flu-clinical",
            "کدام عارضهٔ خطرناک در کودکان مبتلا به آنفلوانزا یا آبله‌مرغان در صورت مصرف آسپرین (سالیسیلات) ممکن است رخ دهد؟",
            "Which serious complication can occur in children with influenza or varicella who are given aspirin?",
            [
                ("سندروم گیلن-باره", "Guillain-Barré syndrome"),
                ("سندروم ری (آنسفالوپاتی حاد + دژنراسیون چربی کبد)", "Reye syndrome (acute encephalopathy + hepatic steatosis)"),
                ("سندروم همولیتیک اورمیک", "Hemolytic uremic syndrome"),
                ("پان‌آنسفالیت اسکلروزان تحت‌حاد (SSPE)", "Subacute sclerosing panencephalitis (SSPE)"),
            ],
            1,
            "مصرف آسپرین در عفونت‌های ویروسی کودکان به‌ویژه آنفلوانزا و VZV با خطر سندروم ری (آسیب میتوکندریایی کبد و ادم مغزی) همراه است.",
            "Salicylate use in children with influenza or varicella is strongly associated with Reye syndrome (acute liver fatty degeneration and encephalopathy).",
        ),
        q(
            "g7-auth-105", "flu-antivirals",
            "چرا داروهای مهارکنندهٔ کانال یونی M2 (آمانتادین و ریمانتادین) امروزه برای درمان آنفلوانزای فصلی توصیه نمی‌شوند؟",
            "Why are M2 ion-channel blockers (amantadine, rimantadine) no longer recommended for seasonal influenza?",
            [
                ("فقط بر آنفلوانزا B اثر دارند", "They only act against Influenza B"),
                ("مقاومت گسترده در سویه‌های در گردش آنفلوانزا A و بی‌اثری کامل بر تیپ B", "Widespread resistance in circulating Influenza A strains and complete lack of activity against Type B"),
                ("نیاز به تزریق داخل‌نخاعی دارند", "They require intrathecal administration"),
                ("باعث مهار واکسن‌های غیرفعال می‌شوند", "They neutralize inactivated vaccines"),
            ],
            1,
            "بیش از ۹۹٪ سویه‌های در گردش آنفلوانزا A به دلیل جهش در پروتئین M2 به آمانتادین مقاوم شده‌اند و تیپ B اساساً کانال M2 کلاسیک ندارد.",
            "Circulating Influenza A strains carry near-universal M2 resistance mutations, and Influenza B lacks the classic M2 proton channel.",
        ),
    ],
    "mod08.js": [
        q(
            "g8-auth-101", "pmx-overview",
            "تفاوت کلیدی پروتئین‌های سطحی در RSV (پنوموویریده) نسبت به ویروس‌های پاراآنفلوانزا و اوریون چیست؟",
            "How do the surface glycoproteins of RSV (Pneumoviridae) differ from those of parainfluenza and mumps?",
            [
                ("RSV دارای پروتئین HN است ولی پروتئین F ندارد", "RSV has HN but lacks F protein"),
                ("RSV دارای پروتئین اتصالی G و پروتئین ادغام F است و فاقد فعالیت هماگلوتینین (H) و نورآمینیداز (N) می‌باشد", "RSV has attachment protein G and fusion protein F, lacking both hemagglutinin (H) and neuraminidase (N)"),
                ("RSV فاقد پوشش لیپیدی است", "RSV is non-enveloped"),
                ("RSV دارای ۸ قطعه RNA است", "RSV has an 8-segment RNA genome"),
            ],
            1,
            "در RSV پروتئین اتصالی G نام دارد و نه فعالیت هماگلوتینین دارد و نه نورآمینیداز؛ پروتئین F آن موجب تشکیل سنسیشیوم در سلول‌های تنفسی می‌شود.",
            "RSV expresses attachment glycoprotein G (lacking H and N activities) plus fusion protein F, which drives syncytia formation.",
        ),
        q(
            "g8-auth-102", "pmx-measles-clinical",
            "کدام یافتهٔ مخاطی پاتوگنومونیک (اختصاصی) ۲۴ تا ۴۸ ساعت پیش از ظهور راش سرخک در مخاط گونه مقابل دندان‌های مولر دیده می‌شود؟",
            "Which pathognomonic mucosal finding appears 24–48 hours before the measles rash on the buccal mucosa opposite the molars?",
            [
                ("پلاک‌های خاکستری دیفتری", "Grayish diphtheritic pseudomembranes"),
                ("لکه‌های کوپلیک (نقاط سفید-آبی روی زمینهٔ قرمز)", "Koplik spots (bluish-white dots on an erythematous base)"),
                ("وزیکول‌های هرپانژینا روی کام نرم", "Herpangina vesicles on the soft palate"),
                ("لکوپلاکی مویی زبان", "Oral hairy leukoplakia"),
            ],
            1,
            "لکه‌های کوپلیک همراه با سه‌گانهٔ 3C (سرفه، آبریزش بینی، کونژنکتیویت) علامت کلاسیک و پاتوگنومونیک فاز پرودروم سرخک است.",
            "Koplik spots paired with the 3C prodrome (cough, coryza, conjunctivitis) are pathognomonic for measles.",
        ),
        q(
            "g8-auth-103", "pmx-measles-care",
            "تجویز کدام ریزمغذی در کودکان مبتلا به سرخک به‌طور ثابت‌شده‌ای مرگ‌ومیر و شدت عوارض چشمی را کاهش می‌دهد؟",
            "Supplementation with which micronutrient significantly reduces pediatric mortality and ocular complications in measles?",
            [
                ("ویتامین K", "Vitamin K"),
                ("ویتامین A", "Vitamin A"),
                ("ویتامین B12", "Vitamin B12"),
                ("فولیک اسید", "Folic acid"),
            ],
            1,
            "سازمان جهانی بهداشت تجویز دو دوز ویتامین A را برای همهٔ کودکان مبتلا به سرخک توصیه می‌کند زیرا به ترمیم اپی‌تلیوم تنفسی و قرنیه کمک کرده و مرگ‌ومیر را کاهش می‌دهد.",
            "WHO recommends high-dose Vitamin A for all children with acute measles to restore epithelial integrity and reduce morbidity and mortality.",
        ),
        q(
            "g8-auth-104", "pmx-croup",
            "کودک ۲ ساله‌ای شب‌هنگام با سرفهٔ پارس‌مانند، گرفتگی صدا و استریدور دمی مراجعه کرده و در گرافی گردن «علامت مناره» (Steeple sign) دارد. شایع‌ترین عامل کدام است؟",
            "A 2-year-old develops a barking cough, hoarseness, inspiratory stridor, and a 'steeple sign' on neck radiograph. What is the most common pathogen?",
            [
                ("ویروس پاراآنفلوانزا (تیپ ۱ و ۲)", "Parainfluenza virus (types 1 and 2)"),
                ("ویروس اوریون", "Mumps virus"),
                ("ویروس سرخجه", "Rubella virus"),
                ("آدنوویروس تیپ ۴۱", "Adenovirus type 41"),
            ],
            0,
            "پاراآنفلوانزا (به‌ویژه تیپ ۱) شایع‌ترین عامل کروپ (لارنگوتراکئوبرونشیت حاد) است که با ادم ناحیهٔ ساب‌گلوتیک نمای مناره در رادیوگرافی ایجاد می‌کند.",
            "Parainfluenza virus (especially type 1) is the leading cause of croup, producing subglottic edema visible as the steeple sign.",
        ),
        q(
            "g8-auth-105", "pmx-rsv",
            "کدام اقدام پیشگیرانهٔ نوین برای محافظت از شیرخواران در برابر برونشیولیت شدید ناشی از RSV به کار می‌رود؟",
            "Which modern preventive strategy protects infants against severe RSV bronchiolitis?",
            [
                ("تجویز آنتی‌بادی مونوکلونال طولانی‌اثر (نیرسویماب) یا واکسیناسیون مادر در بارداری", "Long-acting monoclonal antibody (nirsevimab) or maternal RSV vaccination during pregnancy"),
                ("تزریق واکسن زندهٔ MMR در بدو تولد", "Live MMR vaccination at birth"),
                ("پروفیلاکسی روزانه با آسیکلوویر", "Daily acyclovir prophylaxis"),
                ("مصرف خوراکی ریباویرین برای همهٔ نوزادان", "Universal oral ribavirin for neonates"),
            ],
            0,
            "آنتی‌بادی‌های مونوکلونال علیه پروتئین F (پالیویزوماب و نسل جدید طولانی‌اثر نیرسویماب) و نیز واکسن RSV مادران در سه‌ماههٔ سوم بارداری از شیرخواران محافظت می‌کنند.",
            "Anti-F monoclonal antibodies (nirsevimab/palivizumab) and maternal RSV vaccination in late pregnancy provide passive protection for young infants.",
        ),
    ],
    "mod09.js": [
        q(
            "g9-auth-101", "cov-overview",
            "کدام ویژگی ژنومی در خانوادهٔ کروناویریده منحصربه‌فرد بوده و باعث می‌شود نرخ جهش آن نسبت به سایر RNA ویروس‌ها کمی مهارشده‌تر باشد؟",
            "Which genomic feature is unique to Coronaviridae and moderates its mutation rate compared with other RNA viruses?",
            [
                ("داشتن بزرگ‌ترین ژنوم RNA (~۳۰ kb) همراه با آنزیم تصحیح خطای اگزوریبونوکلئاز (nsp14)", "Largest +ssRNA genome (~30 kb) coupled with an exonuclease proofreading enzyme (nsp14)"),
                ("داشتن ژنوم DNA دورشته‌ای حلقوی", "Circular dsDNA genome"),
                ("داشتن ۱۱ قطعه dsRNA", "11-segment dsRNA genome"),
                ("ادغام در کروموزوم هسته میزبان", "Integration into host nuclear DNA"),
            ],
            0,
            "کروناویروس‌ها بزرگ‌ترین ژنوم RNA شناخته‌شده (~۳۰ کیلوباز) را دارند و برای حفظ پایداری این ژنوم بزرگ، دارای آنزیم ۳′→۵′ اگزوریبونوکلئاز (nsp14) با قابلیت Proofreading هستند.",
            "Coronaviruses possess the largest +ssRNA genome (~30 kb) and uniquely encode an nsp14 3'-to-5' exoribonuclease for RNA proofreading.",
        ),
        q(
            "g9-auth-102", "cov-pathogenesis",
            "گیرندهٔ سلولی اصلی ویروس MERS-CoV در مقایسه با SARS-CoV-1 و SARS-CoV-2 به‌ترتیب کدام است؟",
            "What is the primary host cell receptor for MERS-CoV compared with SARS-CoV-1 and SARS-CoV-2?",
            [
                ("ACE2 برای MERS و DPP4 برای SARS-CoV-2", "ACE2 for MERS and DPP4 for SARS-CoV-2"),
                ("DPP4 (CD26) برای MERS و ACE2 برای SARS-CoV-1/2", "DPP4 (CD26) for MERS and ACE2 for SARS-CoV-1/2"),
                ("اسید سیالیک برای هر سه", "Sialic acid for all three"),
                ("CD21 برای MERS و CD4 برای SARS-CoV-2", "CD21 for MERS and CD4 for SARS-CoV-2"),
            ],
            1,
            "SARS-CoV-1 و SARS-CoV-2 هر دو از گیرندهٔ ACE2 استفاده می‌کنند، در حالی که MERS-CoV (با مخزن شتر یک‌کوهانه) از طریق گیرندهٔ DPP4 (CD26) وارد سلول می‌شود.",
            "SARS-CoV-1 and SARS-CoV-2 both bind ACE2, whereas MERS-CoV (dromedary camel reservoir) uses dipeptidyl peptidase 4 (DPP4/CD26).",
        ),
        q(
            "g9-auth-103", "cov-pathogenesis",
            "نقش پروتئاز غشایی میزبان TMPRSS2 در ورود SARS-CoV-2 به سلول‌های تنفسی چیست؟",
            "What is the role of host transmembrane serine protease TMPRSS2 in SARS-CoV-2 entry?",
            [
                ("تخریب RNA ویروس پیش از ترجمه", "Degrading viral RNA prior to translation"),
                ("برش و فعال‌سازی پروتئین اسپایک (S) برای ادغام غشای ویروس با سلول میزبان", "Priming/cleaving the Spike (S) protein to trigger viral-host membrane fusion"),
                ("تبدیل RNA ویروس به cDNA", "Reverse transcribing viral RNA into cDNA"),
                ("ساخت آنتی‌بادی خنثی‌کننده در آلوئول", "Generating neutralizing antibodies in alveoli"),
            ],
            1,
            "پس از اتصال دامنهٔ RBD پروتئین اسپایک به ACE2، آنزیم TMPRSS2 پروتئین S را برش داده و ادغام مستقیم غشا را فعال می‌کند.",
            "After Spike RBD binds ACE2, host TMPRSS2 cleaves Spike at the S2' site, exposing the fusion peptide for plasma-membrane entry.",
        ),
        q(
            "g9-auth-104", "cov-diagnosis",
            "داروی خوراکی پکسلووید (نیرماترلویر/ریتوناویر) در درمان مراحل اولیهٔ کووید ۱۹ کدام هدف ویروسی را مهار می‌کند؟",
            "Which viral target is inhibited by Paxlovid (nirmatrelvir/ritonavir) in early COVID-19 therapy?",
            [
                ("پروتئاز اصلی ویروس (Mpro / 3CLpro) همراه با مهار CYP3A4 توسط ریتوناویر", "Viral main protease (Mpro / 3CLpro), boosted by ritonavir via CYP3A4 inhibition"),
                ("کانال یونی M2", "M2 ion channel"),
                ("آنزیم اینتگراز هسته‌ای", "Nuclear integrase"),
                ("گیرندهٔ ACE2 روی پنوموسیت‌ها", "Host ACE2 receptor"),
            ],
            0,
            "نیرماترلویر پروتئاز اصلی SARS-CoV-2 (3CLpro) را مهار می‌کند و ریتوناویر با مهار متابولیسم کبدی CYP3A4 سطح خونی آن را بالا نگه می‌دارد.",
            "Nirmatrelvir inhibits the SARS-CoV-2 main protease (Mpro/3CLpro), while ritonavir boosts its plasma concentration by inhibiting CYP3A4.",
        ),
        q(
            "g9-auth-105", "cov-diagnosis",
            "در بیمار بستری مبتلا به کووید ۱۹ شدید و نیازمند اکسیژن کمکی (فاز بیش‌التهابی/ARDS)، کدام دارو کاهش قطعی مرگ‌ومیر را نشان داده است؟",
            "In hospitalized patients with severe hypoxemic COVID-19 (hyperinflammatory phase), which therapy has proven mortality reduction?",
            [
                ("دگزامتازون (کورتیکواستروئید سیستمیک)", "Dexamethasone (systemic corticosteroid)"),
                ("آسیکلوویر خوراکی", "Oral acyclovir"),
                ("آزیترومایسین به‌تنهایی", "Azithromycin monotherapy"),
                ("آمانتادین", "Amantadine"),
            ],
            0,
            "در فاز التهابی شدید و نیاز به اکسیژن، دگزامتازون با مهار طوفان سایتوکاینی مرگ‌ومیر را به‌طور معناداری کاهش می‌دهد (برخلاف بیماران سرپایی بدون هیپوکسمی).",
            "Dexamethasone significantly reduces mortality in oxygen-requiring severe COVID-19 by blunting hyperinflammation and alveolar injury.",
        ),
    ],
    "mod10.js": [
        q(
            "g10-auth-101", "tog-taxonomy",
            "در طبقه‌بندی جدید ویروس‌شناسی، ویروس سرخجه (Rubella) از خانوادهٔ Togaviridae جدا شده و در کدام خانواده قرار گرفته است؟",
            "In modern viral taxonomy, Rubella virus was separated from Togaviridae and placed into which family?",
            [
                ("Matonaviridae (جنس Rubivirus)", "Matonaviridae (genus Rubivirus)"),
                ("Paramyxoviridae", "Paramyxoviridae"),
                ("Flaviviridae", "Flaviviridae"),
                ("Nairoviridae", "Nairoviridae"),
            ],
            0,
            "ویروس سرخجه برخلاف آلفاویروس‌های Togaviridae یک آربوویروس نیست (انتقال تنفسی دارد) و امروزه در خانوادهٔ مستقل Matonaviridae طبقه‌بندی می‌شود.",
            "Unlike mosquito-borne alphaviruses in Togaviridae, rubella transmits via respiratory droplets and now belongs to its own family, Matonaviridae.",
        ),
        q(
            "g10-auth-102", "tog-alpha-clinical",
            "کدام آلفاویروس منتقله از پشهٔ Aedes با تب ناگهانی و پلی‌آرتریت شدید و طولانی‌مدت مفاصل (نمای خمیده) شناخته می‌شود؟",
            "Which Aedes-borne alphavirus classically presents with sudden fever and severe, debilitating polyarthritis?",
            [
                ("ویروس چیکونگونیا (Chikungunya)", "Chikungunya virus"),
                ("ویروس سرخجه", "Rubella virus"),
                ("ویروس هاری", "Rabies virus"),
                ("ویروس نیل غربی", "West Nile virus"),
            ],
            0,
            "چیکونگونیا یک آلفاویروس آرتریت‌زا است که نام آن در زبان محلی به معنای «خم‌شونده از درد مفاصل» است.",
            "Chikungunya is an arthritogenic alphavirus transmitted by Aedes mosquitoes, famous for severe persistent polyarthralgia.",
        ),
        q(
            "g10-auth-103", "tog-rubella-clinical",
            "کدام نشانهٔ بالینی در معاینهٔ فیزیکی به‌طور کلاسیک به افتراق سرخجهٔ اکتسابی از سرخک کمک می‌کند؟",
            "Which physical exam finding classically distinguishes postnatal rubella from measles?",
            [
                ("لکه‌های کوپلیک در مخاط دهان", "Koplik spots on buccal mucosa"),
                ("لنفادنوپاتی برجستهٔ پشت‌گوشی (Postauricular) و پس‌سری با راش ظریف سه‌روزه", "Prominent postauricular/suboccipital lymphadenopathy with a mild 3-day rash"),
                ("سرفهٔ پارس‌مانند و استریدور", "Barking cough and stridor"),
                ("وزیکول‌های هم‌زمان در کف دست و پا", "Synchronous vesicles on palms and soles"),
            ],
            1,
            "بزرگی غدد لنفاوی پشت‌گوشی و پس‌سری همراه با بیماری خفیف و نبود لکه‌های کوپلیک از نشانه‌های شاخص سرخجه است.",
            "Postauricular and suboccipital lymphadenopathy with a brief mild rash and absence of Koplik spots characterize rubella.",
        ),
        q(
            "g10-auth-104", "tog-crs",
            "سه‌گانهٔ کلاسیک سندروم سرخجهٔ مادرزادی (CRS) در نوزادانی که مادرشان در سه‌ماههٔ اول مبتلا شده کدام است؟",
            "What is the classic triad of Congenital Rubella Syndrome (CRS) following first-trimester maternal infection?",
            [
                ("کلسیفیکاسیون دور بطنی، رتینیت و هپاتومگالی", "Periventricular calcifications, retinitis, and hepatomegaly"),
                ("کری حسی-عصبی، آب‌مروارید (کاتاراکت) و مجرای شریانی باز (PDA)", "Sensorineural deafness, cataracts, and patent ductus arteriosus (PDA)"),
                ("هیدروپس فتالیس، آپلازی مغز استخوان و راش توری", "Hydrops fetalis, aplastic crisis, and lacy rash"),
                ("فلج شل نامتقارن، میوکاردیت و هرپانژینا", "Asymmetric flaccid paralysis, myocarditis, and herpangina"),
            ],
            1,
            "سه‌گانهٔ گرگ (Gregg triad) در CRS شامل کری حسی-عصبی (شایع‌ترین)، آب‌مروارید/رتینوپاتی و ناهنجاری قلبی (به‌ویژه PDA) است.",
            "The classic CRS triad consists of sensorineural deafness, congenital cataracts, and cardiac defects (especially PDA).",
        ),
        q(
            "g10-auth-105", "tog-rubella-dx",
            "در زن بارداری که تست IgM سرخجهٔ او مثبت شده، کدام آزمایش به افتراق عفونت حاد اخیر از مثبت کاذب یا عفونت قدیمی کمک می‌کند؟",
            "In a pregnant woman with a positive rubella IgM, which assay helps distinguish true recent primary infection from past infection or false positivity?",
            [
                ("آزمون Avidity آنتی‌بادی IgG (Avidity پایین = عفونت اخیر)", "Rubella IgG avidity testing (low avidity = recent primary infection)"),
                ("تست مونواسپات", "Monospot heterophile test"),
                ("اسمیر تزانک", "Tzanck smear"),
                ("شمارش رتیکولوسیت", "Reticulocyte count"),
            ],
            0,
            "در اوایل عفونت اولیه، آنتی‌بادی‌های IgG میل ترکیبی (Avidity) پایینی دارند و با گذشت چند ماه Avidity بالا می‌رود؛ بنابراین Avidity بالا عفونت اخیر در سه‌ماههٔ اول را رد می‌کند.",
            "Low IgG avidity indicates recent primary infection, whereas high IgG avidity reliably excludes acute infection within the preceding months.",
        ),
    ],
    "mod11.js": [
        q(
            "g11-auth-101", "arb-flavi",
            "پدیدهٔ «تشدید وابسته به آنتی‌بادی» (ADE) که باعث بروز تب دنگی شدید و شوک در عفونت دوم می‌شود چگونه رخ می‌دهد؟",
            "How does Antibody-Dependent Enhancement (ADE) lead to severe dengue/shock during a secondary infection?",
            [
                ("آنتی‌بادی‌های غیرخنثی‌کننده از سروتیپ قبلی به سروتیپ جدید متصل شده و ورود آن را به ماکروفاژها از طریق گیرندهٔ Fc تسهیل می‌کنند", "Cross-reactive non-neutralizing antibodies from a prior serotype enhance Fc-receptor-mediated entry into macrophages"),
                ("واکسن تب زرد باعث جهش ویروس دنگی می‌شود", "Yellow fever vaccine mutates dengue virus"),
                ("پشهٔ آئدس هم‌زمان ۴ سروتیپ را تزریق می‌کند", "Aedes mosquitoes inject all 4 serotypes simultaneously"),
                ("ویروس دنگی مستقیم لنفوسیت‌های B را لیز می‌کند", "Dengue directly lyses B lymphocytes"),
            ],
            0,
            "در عفونت ثانویه با سروتیپ متفاوت دنگی، آنتی‌بادی‌های قبلی ویروس را خنثی نمی‌کنند بلکه از طریق گیرنده‌های Fc ورود آن به مونوسیت/ماکروفاژ را افزایش داده و طوفان سایتوکاینی و نشت پلاسما ایجاد می‌کنند.",
            "Sub-neutralizing cross-reactive antibodies from a prior serotype opsonize the new dengue serotype and increase macrophage infection via Fcγ receptors, triggering vascular leak.",
        ),
        q(
            "g11-auth-102", "arb-flavi",
            "کدام یافتهٔ هیستوپاتولوژیک کبدی و واکسن زندهٔ ضعیف‌شده به‌ترتیب با تب زرد (Yellow Fever) مرتبط هستند؟",
            "Which hepatic histologic finding and live attenuated vaccine are classically associated with Yellow Fever?",
            [
                ("اجسام نگری و واکسن سالک", "Negri bodies and Salk vaccine"),
                ("اجسام کانسیلمن (هپاتوسیت‌های آپوپتوتیک ائوزینوفیلیک) و واکسن سویهٔ 17D", "Councilman bodies (eosinophilic apoptotic hepatocytes) and the 17D live vaccine"),
                ("اجسام گوارنیری و واکسن واکسینیا", "Guarnieri bodies and vaccinia vaccine"),
                ("سلول چشم جغد و واکسن RA 27/3", "Owl's-eye cells and RA 27/3 vaccine"),
            ],
            1,
            "در تب زرد نکروز میانی لوبول کبدی با اجسام کانسیلمن دیده می‌شود و پیشگیری آن با واکسن زندهٔ ضعیف‌شدهٔ بسیار مؤثر 17D انجام می‌گیرد.",
            "Yellow fever produces midzonal hepatic necrosis with eosinophilic Councilman bodies and is prevented by the live attenuated 17D vaccine.",
        ),
        q(
            "g11-auth-103", "arb-bunya",
            "ناقل و مخزن اصلی تب خونریزی‌دهندهٔ کریمه-کنگو (CCHF) و یک اقدام ساده برای غیرفعال‌کردن ویروس در لاشهٔ دام ذبح‌شده چیست؟",
            "What is the primary vector/reservoir of CCHF and a practical food-safety measure that inactivates the virus in livestock carcasses?",
            [
                ("پشهٔ آنوفل — انجماد فوری", "Anopheles mosquito — immediate freezing"),
                ("کنهٔ سخت هیالوما — نگهداری لاشه به مدت ۲۴ ساعت در یخچال ۴°C (اسیدی‌شدن بافت)", "Hyalomma hard tick — aging carcasses for 24 h at 4°C (post-mortem acidification)"),
                ("موش خانگی — شست‌وشو با آب ساده", "House mouse — plain water rinsing"),
                ("خفاش میوه‌خوار — خشک‌کردن در آفتاب", "Fruit bat — sun drying"),
            ],
            1,
            "کنهٔ هیالوما ناقل اصلی CCHF است و نگهداری گوشت تازه به مدت ۲۴ ساعت در دمای ۴ درجه با تولید اسید لاکتیک و کاهش pH باعث غیرفعال‌شدن ویروس CCHF می‌شود.",
            "Hyalomma ticks maintain CCHF; holding fresh meat at 4°C for 24 hours lowers tissue pH via rigor mortis lactic acid, inactivating the virus.",
        ),
        q(
            "g11-auth-104", "arb-arena-filo",
            "کدام ویژگی مورفولوژیک در میکروسکوپ الکترونی و کدام عارضهٔ دیررس به‌طور کلاسیک در تب لاسا (آرناویریده) دیده می‌شود؟",
            "Which EM appearance and late clinical sequela are classically linked to Lassa fever (Arenaviridae)?",
            [
                ("نمای آجری — نابینایی", "Brick shape — blindness"),
                ("نمای شنی (وجود ریبوزوم‌های میزبان در ویریون) — کری حسی-عصبی", "'Sandy' appearance (host ribosomes inside virion) — sensorineural hearing loss"),
                ("شکل گلوله‌ای — آب‌ترسی", "Bullet shape — hydrophobia"),
                ("شکل چرخ‌مانند — اسهال آبکی", "Wheel-like shape — watery diarrhea"),
            ],
            1,
            "آرناویروس‌ها (Arena به معنای شن) ریبوزوم‌های میزبان را در داخل ویریون جای می‌دهند و تب لاسا در حدود یک‌سوم بازماندگان موجب کری حسی-عصبی می‌شود.",
            "Arenaviruses incorporate host ribosomes giving a sandy EM appearance; Lassa fever frequently causes unilateral or bilateral sensorineural deafness.",
        ),
        q(
            "g11-auth-105", "arb-bunya",
            "کدام ویروس زیر عضو راستهٔ Bunyavirales بوده اما برخلاف آربوویروس‌ها توسط بندپایان منتقل نمی‌شود بلکه از استنشاق ادرار/مدفوع جوندگان منتقل می‌گردد؟",
            "Which Bunyavirales member is NOT arthropod-borne, instead transmitting via aerosolized rodent excreta?",
            [
                ("ویروس CCHF", "CCHF virus"),
                ("هانتاویروس (عامل HFRS و سندروم ریوی HPS)", "Hantavirus (causing HFRS and HPS)"),
                ("ویروس تب درهٔ ریفت", "Rift Valley fever virus"),
                ("ویروس دنگی", "Dengue virus"),
            ],
            1,
            "هانتاویروس‌ها توسط جوندگان حمل شده و از راه استنشاق ذرات معلق ادرار و مدفوع خشک‌شده منتقل می‌شوند و سندروم کلیوی (HFRS) یا سندروم ریوی شدید (HPS) می‌دهند.",
            "Hantaviruses are rodent-borne (no arthropod vector) and transmitted by inhaling aerosolized excreta, causing HFRS or hantavirus pulmonary syndrome (HPS).",
        ),
    ],
    "mod12.js": [
        q(
            "g12-auth-101", "rab-pathogenesis",
            "ویروس هاری پس از گزش حیوان هار از کدام مسیر خود را از محل زخم به سیستم عصبی مرکزی (CNS) می‌رساند؟",
            "How does rabies virus travel from the peripheral bite site to the central nervous system (CNS)?",
            [
                ("ویرمی شدید و عبور مستقیم از سد خونی-مغزی", "High-titer viremia crossing the blood-brain barrier"),
                ("انتقال آکسونی رتروگراد در اعصاب محیطی (بدون فاز ویرمی)", "Retrograde axonal transport along peripheral nerves (without viremia)"),
                ("مهاجرت درون لنفوسیت‌های B", "Migration inside B lymphocytes"),
                ("انتشار از طریق مجاری لنفاوی به ریه", "Lymphatic spread to the lungs"),
            ],
            1,
            "ویروس هاری پس از اتصال به گیرنده‌های استیل‌کولین در NMJ وارد آکسون اعصاب محیطی شده و با موتور داینئین به‌صورت رتروگراد به نخاع و مغز صعود می‌کند و ویرمی ندارد.",
            "Rabies binds nAChR at the neuromuscular junction and ascends peripheral nerves via dynein-mediated retrograde axonal transport with no hematogenous phase.",
        ),
        q(
            "g12-auth-102", "rab-overview",
            "کدام پروتئین ویروس هاری مسئول اتصال به گیرنده‌های عصبی و هدف اصلی آنتی‌بادی‌های خنثی‌کنندهٔ واکسن است؟",
            "Which rabies virus protein mediates receptor binding and is the sole target of neutralizing antibodies?",
            [
                ("پروتئین ماتریکس M", "Matrix protein M"),
                ("گلیکوپروتئین سطحی G", "Surface glycoprotein G"),
                ("نوکلئوپروتئین N", "Nucleoprotein N"),
                ("فسفوپروتئین P", "Phosphoprotein P"),
            ],
            1,
            "گلیکوپروتئین G خارهای سطحی پوشش ویروس هاری را تشکیل می‌دهد و تنها آنتی‌ژن القاکنندهٔ آنتی‌بادی خنثی‌کنندهٔ محافظتی است.",
            "Glycoprotein G forms the surface spikes of the bullet-shaped virion and is the primary target for protective neutralizing antibodies.",
        ),
        q(
            "g12-auth-103", "rab-diagnosis",
            "اجسام نگری (Negri bodies) در هاری دقیقاً در کجای سلول و در کدام نواحی مغز بیشتر دیده می‌شوند؟",
            "Where are Negri bodies located intracellularly and in which brain regions are they most abundant?",
            [
                ("داخل هستهٔ الیگودندروسیت‌ها در مادهٔ سفید", "Intranuclear in white-matter oligodendrocytes"),
                ("داخل سیتوپلاسم نورون‌های هرمی هیپوکامپ (شاخ آمون) و سلول‌های پورکنژ مخچه", "Intracytoplasmic in hippocampal pyramidal neurons (Ammon's horn) and cerebellar Purkinje cells"),
                ("در فضای خارج‌سلولی لوب پیشانی", "Extracellular in the frontal cortex"),
                ("در داخل ماکروفاژهای آلوئولی ریه", "Inside pulmonary alveolar macrophages"),
            ],
            1,
            "اجسام نگری انکلوزیون‌های ائوزینوفیلیک سیتوپلاسمی پاتوگنومونیک هاری هستند که بیشتر در هیپوکامپ و سلول‌های پورکنژ مخچه یافت می‌شوند.",
            "Negri bodies are eosinophilic intracytoplasmic inclusions pathognomonic for rabies, most prominent in hippocampal pyramidal and cerebellar Purkinje neurons.",
        ),
        q(
            "g12-auth-104", "rab-prevention",
            "فردی واکسینه‌نشده توسط سگ ولگرد از ناحیهٔ دست دچار گزش عمیق و خونریزی‌دهنده (تماس Category III) شده است. کدام اقدام کامل و صحیح است؟",
            "An unvaccinated person sustains a deep bleeding dog bite on the hand (WHO Category III). What is the complete correct PEP management?",
            [
                ("فقط شست‌وشوی زخم و بخیهٔ فوری", "Wound washing and immediate tight suturing only"),
                ("شست‌وشوی فوری ۱۵ دقیقه‌ای با آب و صابون + تزریق واکسن در دلتوئید + تزریق ایمونوگلوبولین (RIG) در اطراف زخم", "Immediate 15-min soap/water irrigation + deltoid rabies vaccine series + RIG infiltrated around the wound"),
                ("تزریق واکسن در عضلهٔ گلوتئال بدون نیاز به RIG", "Gluteal rabies vaccination without RIG"),
                ("تزریق هم‌زمان واکسن و RIG در یک سرنگ واحد", "Mixing vaccine and RIG in the same syringe"),
            ],
            1,
            "در تماس ردهٔ III علاوه بر شست‌وشوی فوری ۱۵ دقیقه‌ای، هم واکسن (در عضلهٔ دلتوئید، هرگز گلوتئال) و هم RIG (در اطراف زخم و در محل آناتومیک جدا از واکسن) الزامی است.",
            "Category III exposure mandates immediate 15-minute wound washing, RIG infiltration into/around the wound, and deltoid rabies vaccination at a separate site.",
        ),
        q(
            "g12-auth-105", "rab-clinical",
            "علت بروز علامت کلاسیک «آب‌ترسی» (Hydrophobia) در فاز نورولوژیک حاد هاری چیست؟",
            "What causes the classic symptom of hydrophobia in furious rabies?",
            [
                ("آسیب مستقیم به غدد بزاقی و خشکی دهان", "Direct destruction of salivary glands"),
                ("اسپاسم‌های شدید و بسیار دردناک عضلات حلق و حنجره هنگام بلع یا حتی دیدن آب", "Violent, painful spasms of pharyngeal and laryngeal muscles triggered by swallowing or the sight of water"),
                ("نارسایی حاد کلیوی و احتباس مایعات", "Acute renal failure and fluid overload"),
                ("فلج کامل عصب بینایی", "Complete optic nerve paralysis"),
            ],
            1,
            "درگیری هسته‌های ساقهٔ مغز باعث رفلکس شدید و اسپاسم دردناک عضلات بلع و تنفس هنگام تلاش برای نوشیدن آب می‌شود که به ترس شدید از آب (آب‌ترسی) می‌انجامد.",
            "Brainstem involvement causes violent, painful laryngopharyngeal inspiratory spasms upon attempting to swallow, conditioning an intense terror of water.",
        ),
    ],
    "mod13.js": [
        q(
            "g13-auth-101", "gas-rotavirus-patho",
            "پروتئین غیرساختاری NSP4 در روتاویروس چه نقش منحصربه‌فردی در پاتوژنز اسهال دارد؟",
            "What unique role does Rotavirus non-structural protein NSP4 play in diarrheal pathogenesis?",
            [
                ("به‌عنوان نخستین انتروتوکسین ویروسی شناخته‌شده با افزایش کلسیم داخل‌سلولی باعث ترشح کلر و آب می‌شود", "Acts as the first known viral enterotoxin, raising intracellular Ca²⁺ to drive chloride/water secretion"),
                ("باعث نکروز کبدی و یرقان می‌شود", "Causes hepatic necrosis and jaundice"),
                ("گیرندهٔ CD155 را تخریب می‌کند", "Destroys the CD155 receptor"),
                ("باعث مهار اسید معده می‌گردد", "Inhibits gastric acid secretion"),
            ],
            0,
            "NSP4 نخستین انتروتوکسین ویروسی کشف‌شده است که با افزایش Ca²⁺ سیتوپلاسمی در انتروسیت‌ها و تحریک سیستم عصبی روده‌ای موجب اسهال ترشحی شدید می‌شود.",
            "NSP4 functions as a viral enterotoxin that elevates intracellular Ca²⁺ in enterocytes, promoting Cl⁻/water secretion and enteric nervous system activation.",
        ),
        q(
            "g13-auth-102", "gas-noro-astro",
            "طغیان ناگهانی استفراغ پرتابی و اسهال آبکی در یک خوابگاه دانشجویی با دورهٔ کمون ۲۴ ساعته و سرایت بسیار بالا رخ داده است. شایع‌ترین عامل کدام است؟",
            "A sudden outbreak of projectile vomiting and watery diarrhea strikes a dormitory with a 24-hour incubation and high attack rate. Which virus is most likely?",
            [
                ("نوروویروس (Caliciviridae)", "Norovirus (Caliciviridae)"),
                ("هپاتیت B", "Hepatitis B virus"),
                ("آدنوویروس تیپ ۴", "Adenovirus type 4"),
                ("پولیوویروس", "Poliovirus"),
            ],
            0,
            "نوروویروس با دوز عفونی بسیار پایین (< ۲۰ ویریون) و مقاومت بالا به ضدعفونی‌کننده‌های الکلی، عامل شمارهٔ یک طغیان‌های گاستروانتریت بزرگسالان و محیط‌های بسته است.",
            "Norovirus has an ultra-low infectious dose, resists alcohol sanitizers, and is the #1 cause of explosive vomiting/diarrhea outbreaks in closed settings.",
        ),
        q(
            "g13-auth-103", "pic-structure",
            "کدام تفاوت فیزیکوشیمیایی کلیدی راینوویروس‌ها را از انتروویروس‌ها در خانوادهٔ پیکورناویریده متمایز می‌کند؟",
            "Which key physicochemical property differentiates rhinoviruses from enteroviruses within Picornaviridae?",
            [
                ("راینوویروس پوشش‌دار است ولی انتروویروس بدون پوشش است", "Rhinoviruses are enveloped whereas enteroviruses are naked"),
                ("راینوویروس حساس به اسید (pH < 5) و سازگار با دمای ۳۳°C بینی است؛ انتروویروس مقاوم به اسید معده است", "Rhinoviruses are acid-labile and replicate best at 33°C, whereas enteroviruses are acid-stable"),
                ("راینوویروس ژنوم DNA دارد", "Rhinoviruses possess DNA genomes"),
                ("انتروویروس فقط در دمای ۳۳°C رشد می‌کند", "Enteroviruses replicate only at 33°C"),
            ],
            1,
            "حساسیت راینوویروس به اسید و دمای بهینهٔ ۳۳ درجه آن را به دستگاه تنفس فوقانی محدود می‌کند، در حالی که مقاومت انتروویروس‌ها به اسید معده اجازهٔ عبور به روده را می‌دهد.",
            "Acid lability and a 33°C optimum restrict rhinoviruses to the upper airway, whereas acid stability allows enteroviruses to survive gastric transit.",
        ),
        q(
            "g13-auth-104", "pic-polio-vaccines",
            "مزیت اصلی واکسن خوراکی فلج اطفال (OPV / سابین) نسبت به واکسن تزریقی (IPV / سالک) و عارضهٔ نادر آن چیست؟",
            "What is the major advantage of oral polio vaccine (OPV) over inactivated polio vaccine (IPV), and its rare adverse risk?",
            [
                ("القای قوی IgA مخاطی روده و قطع انتقال ویروس — خطر بسیار نادر فلج ناشی از واکسن (VAPP)", "Strong intestinal secretory IgA interrupting transmission — rare vaccine-associated paralytic poliomyelitis (VAPP)"),
                ("نداشتن هیچ خطر برگشت ویرولانس — عدم نیاز به زنجیرهٔ سرد", "Zero risk of reversion — no cold chain needed"),
                ("ایجاد ایمنی فقط علیه سروتیپ ۱ — ایجاد سندروم ری", "Immunity against type 1 only — causes Reye syndrome"),
                ("تزریق عضلانی آسان — بدون تولید IgG سرمی", "Easy intramuscular delivery — no serum IgG"),
            ],
            0,
            "OPV زندهٔ خوراکی با تکثیر در روده IgA مخاطی قوی و ایمنی جمعی ایجاد می‌کند اما به‌ندرت می‌تواند دچار بازگشت ویرولانس و VAPP شود (برخلاف IPV که کاملاً کشته‌شده است).",
            "Live oral OPV induces robust gut IgA and herd immunity but carries a rare risk of reversion to neurovirulence (VAPP), whereas killed IPV has zero VAPP risk.",
        ),
        q(
            "g13-auth-105", "pic-other-diseases",
            "کدام ویروس عامل کلاسیک میوکاردیت ویروسی و بیماری برنهولم (پلورودینی اپیدمیک) است؟",
            "Which enterovirus is the classic cause of viral myocarditis and Bornholm disease (epidemic pleurodynia)?",
            [
                ("کوکساکی ویروس گروه B", "Coxsackievirus group B"),
                ("روتاویروس گروه A", "Rotavirus group A"),
                ("آستروویروس", "Astrovirus"),
                ("راینوویروس تیپ ۱", "Rhinovirus type 1"),
            ],
            0,
            "کوکساکی B عامل کلاسیک میوکاردیت/پریکاردیت و پلورودینی (درد شدید قفسهٔ سینه) است، در حالی که کوکساکی A بیشتر با هرپانژینا و بیماری دست-پا-دهان همراه است.",
            "Coxsackievirus B classically causes viral myocarditis, pericarditis, and pleurodynia, whereas Coxsackievirus A causes herpangina and HFMD.",
        ),
    ],
    "mod14.js": [
        q(
            "g14-auth-101", "hep-b-serology",
            "نتیجهٔ سرولوژی یک بیمار به صورت HBsAg (−)، Anti-HBs (−)، IgM anti-HBc (+) و Anti-HCV (−) گزارش شده است. تفسیر دقیق چیست؟",
            "A patient's serology shows HBsAg (−), Anti-HBs (−), IgM anti-HBc (+), and Anti-HCV (−). What is the exact interpretation?",
            [
                ("ایمنی ناشی از واکسیناسیون هپاتیت B", "Immunity from HBV vaccination"),
                ("دورهٔ پنجره (Window period) در هپاتیت B حاد", "Window period of acute Hepatitis B infection"),
                ("هپاتیت B مزمن با سرایت‌پذیری بالا", "High-infectivity chronic Hepatitis B"),
                ("بهبودی کامل قدیمی از هپاتیت B", "Resolved past Hepatitis B"),
            ],
            1,
            "در دورهٔ پنجرهٔ هپاتیت B حاد، HBsAg پاک شده ولی Anti-HBs هنوز به سطح قابل‌تشخیص نرسیده است و تنها مارکر مثبت، IgM anti-HBc است.",
            "During the HBV serological window period, HBsAg has fallen below detection while Anti-HBs has not yet appeared, leaving IgM anti-HBc as the sole positive marker.",
        ),
        q(
            "g14-auth-102", "hep-b-serology",
            "الگوی سرولوژیک فردی که صرفاً واکسن نوترکیب هپاتیت B دریافت کرده و هرگز به ویروس آلوده نشده کدام است؟",
            "Which serologic profile represents immunity strictly from recombinant HBV vaccination without prior infection?",
            [
                ("Anti-HBs (+) و IgG anti-HBc (+)", "Anti-HBs (+) and IgG anti-HBc (+)"),
                ("فقط Anti-HBs (+) و منفی‌بودن HBsAg و anti-HBc", "Anti-HBs (+) ONLY, with negative HBsAg and negative anti-HBc"),
                ("فقط HBsAg (+)", "HBsAg (+) only"),
                ("Anti-HBe (+) و IgM anti-HBc (+)", "Anti-HBe (+) and IgM anti-HBc (+)"),
            ],
            1,
            "واکسن هپاتیت B تنها حاوی آنتی‌ژن سطحی نوترکیب (HBsAg) است، بنابراین فقط Anti-HBs مثبت می‌شود و آنتی‌بادی ضد هسته (anti-HBc) منفی باقی می‌ماند.",
            "Recombinant HBV vaccine contains only HBsAg, so vaccinated individuals develop isolated Anti-HBs positivity while remaining anti-HBc negative.",
        ),
        q(
            "g14-auth-103", "hep-c",
            "کدام ویروس هپاتیت بالاترین میزان مزمن‌شدن (~۷۵ تا ۸۵٪) را دارد و امروزه با داروهای خوراکی DAA بیش از ۹۵٪ درمان قطعی می‌شود؟",
            "Which hepatitis virus has the highest chronicity rate (~75–85%) yet achieves >95% cure with oral Direct-Acting Antivirals (DAAs)?",
            [
                ("هپاتیت A", "Hepatitis A virus"),
                ("هپاتیت C", "Hepatitis C virus"),
                ("هپاتیت E", "Hepatitis E virus"),
                ("هپاتیت D", "Hepatitis D virus"),
            ],
            1,
            "هپاتیت C به‌دلیل تنوع ژنتیکی شدید واکسن ندارد و نرخ مزمن‌شدن آن بسیار بالاست، اما رژیم‌های DAA (مانند سوفوسبوویر + ولپاتاسویر) پاسخ ویروسی پایدار (SVR) بالای ۹۵٪ ایجاد می‌کنند.",
            "HCV has the highest rate of chronic progression among hepatitis viruses, but pangenotypic oral DAAs (e.g., sofosbuvir/velpatasvir) cure >95% of patients.",
        ),
        q(
            "g14-auth-104", "hep-e",
            "عفونت با کدام ویروس هپاتیت از راه آب آلوده منتقل شده و به‌طور کلاسیک در زنان باردار (سه‌ماههٔ سوم) با خطر بالای هپاتیت برق‌آسا و مرگ‌ومیر (۱۵–۲۵٪) همراه است؟",
            "Which waterborne hepatitis virus classically carries a 15–25% risk of fulminant hepatic failure in third-trimester pregnant women?",
            [
                ("هپاتیت A", "Hepatitis A"),
                ("هپاتیت E", "Hepatitis E"),
                ("هپاتیت B", "Hepatitis B"),
                ("هپاتیت C", "Hepatitis C"),
            ],
            1,
            "ویروس هپاتیت E (خانوادهٔ Hepeviridae) از راه مدفوعی-دهانی منتقل می‌شود و در بارداری (به‌ویژه سه‌ماههٔ سوم) می‌تواند موجب نارسایی برق‌آسای کبد شود.",
            "Hepatitis E virus (Hepeviridae) spreads via contaminated water and is notorious for causing fulminant hepatitis with high mortality in pregnant women.",
        ),
        q(
            "g14-auth-105", "hep-d",
            "تفاوت بالینی «عفونت سوارشده» (Superinfection) هپاتیت D نسبت به «عفونت هم‌زمان» (Coinfection) با هپاتیت B چیست؟",
            "How does HDV superinfection differ clinically from HBV/HDV coinfection?",
            [
                ("Superinfection روی ناقل مزمن HBsAg+ رخ می‌دهد و خطر بسیار بالاتری برای هپاتیت برق‌آسا و پیشرفت سریع به سیروز دارد", "Superinfection occurs in a chronic HBsAg+ carrier and carries a far higher risk of fulminant hepatitis and rapid cirrhosis"),
                ("Superinfection خفیف‌تر است و همیشه خودبه‌خود بهبود می‌یابد", "Superinfection is milder and always self-limiting"),
                ("در Superinfection نیازی به حضور HBsAg نیست", "Superinfection does not require HBsAg"),
                ("Coinfection فقط از راه آب آلوده منتقل می‌شود", "Coinfection transmits only via contaminated water"),
            ],
            0,
            "در Superinfection، ویروس HDV وارد کبدی می‌شود که از پیش مملو از HBsAg است؛ بنابراین تکثیر آن به‌شدت بالا رفته و خطر هپاتیت برق‌آسا و مزمن‌شدن بسیار بیشتر از Coinfection است.",
            "In HDV superinfection of a chronic HBV carrier, abundant pre-existing HBsAg fuels massive HDV replication, causing severe acute flares and accelerated cirrhosis.",
        ),
    ],
    "mod15.js": [
        q(
            "g15-auth-101", "hiv-tropism",
            "افراد هموزیگوت برای جهش حذفی CCR5-Δ32 نسبت به کدام مرحله از عفونت HIV مقاومت قابل‌توجهی دارند؟",
            "Individuals homozygous for the CCR5-Δ32 deletion show marked resistance to which step of HIV infection?",
            [
                ("اتصال و ورود سویه‌های ماکروفاژتروپیک (R5-tropic) HIV-1", "Entry of macrophage-tropic (R5-tropic) HIV-1 strains"),
                ("رونویسی معکوس توسط RT", "Reverse transcription by RT"),
                ("برش پلی‌پروتئین توسط پروتئاز", "Polyprotein cleavage by HIV protease"),
                ("جوانه‌زنی ویروس از غشا", "Virion budding"),
            ],
            0,
            "سویه‌های اولیهٔ منتقل‌شوندهٔ HIV عمدتاً از کمک‌گیرندهٔ CCR5 استفاده می‌کنند؛ نبود این کمک‌گیرنده در جهش هموزیگوت CCR5-Δ32 مانع ورود ویروس به سلول می‌شود.",
            "Transmitted HIV-1 strains predominantly use the CCR5 co-receptor; homozygous CCR5-Δ32 deletion prevents R5-tropic viral entry.",
        ),
        q(
            "g15-auth-102", "hiv-diagnosis",
            "مزیت اصلی آزمایش غربالگری نسل چهارم HIV نسبت به نسل سوم چیست؟",
            "What is the primary advantage of 4th-generation HIV screening assays over 3rd-generation assays?",
            [
                ("تشخیص هم‌زمان آنتی‌ژن p24 و آنتی‌بادی‌های HIV-1/2 که دورهٔ پنجره را به حدود ۲ هفته کاهش می‌دهد", "Simultaneous detection of p24 antigen and HIV-1/2 antibodies, shortening the window period to ~2 weeks"),
                ("جایگزینی کامل اندازه‌گیری شمارش CD4", "Replacing CD4 T-cell counts entirely"),
                ("تعیین مقاومت دارویی به پروتئاز", "Detecting protease inhibitor resistance"),
                ("فقط آنتی‌بادی IgM را می‌سنجد", "Measuring IgM antibodies exclusively"),
            ],
            0,
            "آنتی‌ژن کپسیدی p24 پیش از ظهور آنتی‌بادی در خون ظاهر می‌شود؛ بنابراین ترکیب Ag p24 + Ab HIV-1/2 در نسل چهارم، تشخیص عفونت حاد را بسیار جلو می‌اندازد.",
            "p24 capsid antigen appears before seroconversion; detecting both p24 Ag and HIV-1/2 Ab significantly narrows the diagnostic window period.",
        ),
        q(
            "g15-auth-103", "hiv-treatment",
            "داروی دولوتگراویر (Dolutegravir) که ستون اصلی رژیم‌های خط اول HAART امروزی است، به کدام کلاس دارویی تعلق دارد؟",
            "Dolutegravir, a cornerstone of modern first-line HAART regimens, belongs to which antiretroviral drug class?",
            [
                ("مهارکنندهٔ اینتگراز (INSTI)", "Integrase strand transfer inhibitor (INSTI)"),
                ("مهارکنندهٔ ادغام gp41", "gp41 fusion inhibitor"),
                ("آنالوگ نوکلئوزیدی RT (NRTI)", "Nucleoside reverse transcriptase inhibitor (NRTI)"),
                ("مهارکنندهٔ نورآمینیداز", "Neuraminidase inhibitor"),
            ],
            0,
            "دولوتگراویر و بیکتگراویر مهارکننده‌های نسل دوم اینتگراز (INSTI) با سد مقاومتی بسیار بالا هستند و همراه با دو NRTI رژیم خط اول استاندارد HIV را می‌سازند.",
            "Dolutegravir is a second-generation INSTI with a high barrier to resistance, paired with two NRTIs as standard first-line ART.",
        ),
        q(
            "g15-auth-104", "hiv-stages",
            "در بیمار مبتلا به HIV با شمارش CD4 زیر ۲۰۰ سلول بر میکرولیتر، پروفیلاکسی استاندارد (کوتریموکسازول) برای پیشگیری از کدام عفونت فرصت‌طلب کلاسیک آغاز می‌شود؟",
            "In an HIV patient whose CD4 count falls below 200 cells/µL, TMP-SMX prophylaxis is initiated to prevent which classic opportunistic infection?",
            [
                ("پنومونی ناشی از پنوموسیستیس جیرووسی (PCP)", "Pneumocystis jirovecii pneumonia (PCP)"),
                ("رتینیت CMV", "CMV retinitis"),
                ("عفونت منتشر مایکوباکتریوم آویوم (MAC)", "Disseminated Mycobacterium avium complex (MAC)"),
                ("تب زرد", "Yellow fever"),
            ],
            0,
            "آستانهٔ کلاسیک CD4 < 200 با خطر پنومونی PCP همراه است (پروفیلاکسی با TMP-SMX)، در حالی که MAC و رتینیت CMV معمولاً در CD4 < 50 بروز می‌کنند.",
            "CD4 <200/µL marks high risk for Pneumocystis jirovecii pneumonia (PCP), warranting TMP-SMX prophylaxis; MAC and CMV retinitis occur mainly at CD4 <50.",
        ),
        q(
            "g15-auth-105", "hiv-htlv",
            "ویروس HTLV-1 (که در بخش‌هایی از ایران مانند خراسان بومی است) عامل کدام دو بیماری اصلی انسانی است؟",
            "HTLV-1 (endemic in regions such as northeastern Iran and Japan) causes which two principal human diseases?",
            [
                ("سارکوم کاپوزی و لنفوم بورکیت", "Kaposi sarcoma and Burkitt lymphoma"),
                ("لوسمی/لنفوم سلول T بالغین (ATLL) و میلوپاتی اسپاستیک گرمسیری (HAM/TSP)", "Adult T-cell leukemia/lymphoma (ATLL) and HTLV-1-associated myelopathy (HAM/TSP)"),
                ("سرطان دهانهٔ رحم و زگیل تناسلی", "Cervical cancer and genital warts"),
                ("آنسفالیت تمپورال و زونا", "Temporal encephalitis and shingles"),
            ],
            1,
            "HTLV-1 یک دلتارتروویروس آنکوژن است که با عفونت لنفوسیت‌های CD4+ موجب بدخیمی ATLL (با سلول‌های گل‌مانند) و بیماری نورولوژیک HAM/TSP می‌شود.",
            "HTLV-1 is an oncogenic deltaretrovirus causing Adult T-cell Leukemia/Lymphoma (flower cells) and progressive spastic paraparesis (HAM/TSP).",
        ),
    ],
    "mod16.js": [
        q(
            "g16-auth-101", "lab-specimen",
            "چرا برای نمونه‌گیری جهت انجام PCR ویروسی نباید از سواب با دستهٔ چوبی یا نوک آلژینات کلسیم استفاده کرد؟",
            "Why should wooden-shaft or calcium-alginate swabs be avoided when collecting specimens for viral PCR?",
            [
                ("زیرا مواد موجود در چوب و آلژینات کلسیم هم ویروس‌ها را غیرفعال می‌کنند و هم مهارکنندهٔ آنزیم PCR هستند", "Substances in wood and calcium alginate inactivate viruses and inhibit PCR polymerases"),
                ("زیرا باعث رشد بیش‌ازحد ویروس در لوله می‌شوند", "They cause excessive viral overgrowth in the tube"),
                ("زیرا فقط برای ویروس‌های DNA مناسب‌اند", "They work only for DNA viruses"),
                ("زیرا رنگ محیط VTM را تغییر می‌دهند", "They discolor Viral Transport Medium"),
            ],
            0,
            "سواب‌های استاندارد ویروس‌شناسی باید با دستهٔ پلاستیکی و نوک داکرون، نایلون (Flocked) یا ریون در محیط VTM ارسال شوند تا مهار PCR و تخریب ویروس رخ ندهد.",
            "Plastic-shaft flocked nylon, Dacron, or rayon swabs in VTM are required because wood and calcium alginate contain PCR inhibitors and virucidal compounds.",
        ),
        q(
            "g16-auth-102", "lab-specimen",
            "بهترین دمای نگهداری کوتاه‌مدت (تا ۴۸ ساعت) و طولانی‌مدت (ماه‌ها) برای حفظ زنده‌مانی ویروس‌ها در نمونهٔ آزمایشگاهی به‌ترتیب چیست؟",
            "What are the optimal short-term (≤48 h) and long-term storage temperatures for preserving viral viability?",
            [
                ("دمای اتاق (۲۵°C) و فریزر خانگی (−۲۰°C)", "Room temperature (25°C) and −20°C"),
                ("یخچال (۴°C) برای کوتاه‌مدت و فریزر فوق‌سرد (−۷۰°C) برای طولانی‌مدت (پرهیز از −۲۰°C)", "Refrigeration (4°C) for short-term and ultra-low freezing (−70°C) for long-term (avoid −20°C)"),
                ("انکوباتور ۳۷°C برای هر دو", "37°C incubator for both"),
                ("جوشاندن در ۱۰۰°C", "Boiling at 100°C"),
            ],
            1,
            "نگهداری در −۲۰°C به‌علت تشکیل کریستال‌های یخ بزرگ باعث تخریب شدید بسیاری از ویروس‌های پوشش‌دار می‌شود؛ بنابراین ۴°C برای ارسال سریع و −۷۰°C برای ذخیرهٔ بلندمدت استاندارد است.",
            "Storage at −20°C destroys many enveloped viruses via ice crystal formation; 4°C is used for short transport and −70°C for long-term preservation.",
        ),
        q(
            "g16-auth-103", "lab-serology",
            "در سرولوژی جفت‌شده (Paired sera) میان فاز حاد و فاز نقاهت (۲ تا ۳ هفته بعد)، چه میزان افزایش تیتر IgG نشانهٔ قطعی عفونت اخیر است؟",
            "In paired acute and convalescent serology (2–3 weeks apart), what fold increase in IgG titer confirms recent infection?",
            [
                ("افزایش ۲ برابری", "A 2-fold rise"),
                ("افزایش ۴ برابری یا بیشتر (≥ 4-fold rise)", "A 4-fold or greater rise (≥4-fold)"),
                ("هرگونه ثابت‌ماندن تیتر IgG", "Any unchanged IgG titer"),
                ("کاهش ۲ برابری تیتر", "A 2-fold decrease"),
            ],
            1,
            "تغییر ۲ برابری می‌تواند ناشی از خطای رقت‌سازی سریالی باشد؛ بنابراین افزایش حداقل ۴ برابری تیتر IgG بین سرم حاد و نقاهت معیار استاندارد تشخیص عفونت حاد است.",
            "Because a 2-fold difference lies within serial-dilution assay variability, a ≥4-fold rise in IgG titer between acute and convalescent sera is diagnostic.",
        ),
        q(
            "g16-auth-104", "lab-molecular",
            "در آزمایش کمی Real-Time PCR، مقدار عدد Ct (Cycle threshold) پایین‌تر چه مفهومی دارد؟",
            "In quantitative Real-Time PCR, what does a lower Ct (Cycle threshold) value indicate?",
            [
                ("بار ویروسی (Viral load) اولیه در نمونه بالاتر بوده است", "A higher initial viral load in the specimen"),
                ("نمونه فاقد اسید نوکلئیک ویروسی است", "Absence of viral nucleic acid"),
                ("خطای حتمی در استخراج RNA رخ داده است", "Guaranteed RNA extraction failure"),
                ("ویروس حتماً از نوع DNA است", "The virus must be a DNA virus"),
            ],
            0,
            "Ct تعداد چرخه‌های لازم برای عبور سیگنال فلورسانس از آستانه است؛ هرچه مقدار اولیهٔ ژنوم ویروس در نمونه بیشتر باشد، سیگنال در چرخهٔ کمتری به آستانه می‌رسد (Ct پایین‌تر = بار ویروسی بالاتر).",
            "Ct is the cycle number at which fluorescence crosses threshold; higher starting viral nucleic acid crosses threshold earlier, yielding a lower Ct value.",
        ),
        q(
            "g16-auth-105", "lab-methods",
            "برای تشخیص یک ویروس RNA (مانند SARS-CoV-2، آنفلوانزا یا HCV) با روش PCR، کدام مرحلهٔ اضافی پیش از تکثیر ضروری است؟",
            "Before amplifying an RNA virus (such as SARS-CoV-2, influenza, or HCV) by PCR, which essential step must occur first?",
            [
                ("تبدیل RNA ویروسی به cDNA توسط آنزیم ترانس‌کریپتاز معکوس (RT-PCR)", "Conversion of viral RNA to complementary DNA (cDNA) via reverse transcriptase (RT-PCR)"),
                ("رنگ‌آمیزی گرم نمونه", "Gram staining the specimen"),
                ("کشت ۲ هفته‌ای روی آگار خون‌دار", "2-week culture on blood agar"),
                ("افزودن پروتئیناز K برای حذف DNA", "Adding proteinase K to destroy DNA"),
            ],
            0,
            "آنزیم Taq DNA پلیمراز فقط روی الگوی DNA کار می‌کند؛ بنابراین در ویروس‌های RNA ابتدا با آنزیم Reverse Transcriptase نسخهٔ cDNA ساخته می‌شود (RT-PCR).",
            "DNA polymerases require a DNA template; therefore RNA viruses must first be reverse-transcribed into cDNA prior to PCR amplification (RT-PCR).",
        ),
    ],
}


def main() -> None:
    total_added = 0
    counts: dict[str, int] = {}

    for fname, new_qs in sorted(NEW_QUESTIONS.items()):
        path = MOD_DIR / fname
        text = path.read_text(encoding="utf-8")
        prefix = text[: text.find("{")]
        suffix = text[text.rfind("}") + 1 :]
        data = json.loads(text[text.find("{") : text.rfind("}") + 1])

        existing_ids = {item.get("id") for item in data.get("quiz", [])}
        valid_section_ids = {s.get("id") for s in data.get("sections", [])}
        fallback_sec = data["sections"][0]["id"] if data.get("sections") else ""

        added_here = 0
        for item in new_qs:
            if item["id"] in existing_ids:
                continue
            if item["sectionId"] not in valid_section_ids and fallback_sec:
                item["sectionId"] = fallback_sec
            data.setdefault("quiz", []).append(item)
            added_here += 1

        total_added += added_here
        counts[data["id"]] = len(data.get("quiz", []))

        new_text = prefix + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + suffix
        path.write_text(new_text, encoding="utf-8")

    # Sync quizCount inside js/modules/catalog.js
    cat_text = CATALOG_JS.read_text(encoding="utf-8")
    c_prefix = cat_text[: cat_text.find("{")]
    c_suffix = cat_text[cat_text.rfind("}") + 1 :]
    cat_data = json.loads(cat_text[cat_text.find("{") : cat_text.rfind("}") + 1])
    for mod_id, q_count in counts.items():
        if mod_id in cat_data:
            cat_data[mod_id]["quizCount"] = q_count
    CATALOG_JS.write_text(
        c_prefix + json.dumps(cat_data, ensure_ascii=False, separators=(",", ":")) + c_suffix,
        encoding="utf-8",
    )

    grand_total = sum(counts.values())
    print(f"Added {total_added} new bilingual authored MCQs across 16 modules.")
    print(f"Total question bank is now {grand_total} linked MCQs (catalog.js synchronized).")


if __name__ == "__main__":
    main()
