"""Per-page SEO text (from seo/mazaya-keywords.xlsx) and the new pages' content.

Internal links are written as "#/route" and turned into real relative links by build.py.
No prices, photos or claims that the company has not confirmed.
"""
import html

E = html.escape

SEO = {
    "": {
        "h1": "أبواب وشبابيك UPVC في القاهرة الجديدة والمنيا",
        "meta": {
            "title": "شبابيك وأبواب UPVC في القاهرة الجديدة والمنيا | مزايا",
            "desc": "أبواب وشبابيك UPVC وتقفيل بلكونات للشقق والفيلات بخبرة تقارب ٢٠ سنة. مقرنا في الرحاب، القاهرة الجديدة، ومصنعنا في مدينة بدر. اطلب عرض سعر على واتساب.",
        },
    },
    "products/": {
        "meta": {
            "title": "أبواب وشبابيك UPVC وتقفيل بلكونات | مزايا UPVC",
            "desc": "شبابيك UPVC مفصلي وجرّار، أبواب بلكونات وتراسات، وتقفيلات بلكونات مستقيمة وركنية بزجاج سنجل أو دبل. اختار طريقة الفتح واطلب عرض سعر.",
        },
    },
    "windows/": {
        "eyebrow": "الشبابيك",
        "h1": "شبابيك UPVC جرّار ومفصلي",
        "lead": "شبابيك UPVC جرّارة ومفصلية وقلّابة، بزجاج سنجل أو دبل عازل للصوت والحرارة، وألوان أبيض وجوزي وذهبي أوك ورمادي أنثراسيت. ابعت مقاساتك وخد عرض سعر.",
        "meta": {
            "title": "شبابيك UPVC جرار ومفصلي بزجاج دبل | مزايا UPVC",
            "desc": "شبابيك UPVC جرار ومفصلي قلاب بزجاج دبل عازل للصوت والحرارة، بألوان أبيض وخشبي ورمادي. اطلب معاينة وعرض سعر.",
        },
        "extra": [
            ("شبابيك عازلة للصوت", "لو البيت على شارع زحمة، أكتر حاجة بتفرق هي الزجاج الدبل (المزدوج) مع ضلفة بتقفل بإحكام. الشباك المفصلي بيضغط على الكاوتش وهو مقفول، فعزله للصوت أعلى من الجرّار، والزجاج بسماكات مختلفة بيزوّد العزل أكتر."),
            ("جرّار ولا مفصلي؟", "الجرّار مش بياخد أي مساحة من الأوضة ومناسب لو قدام الشباك سرير أو مكتب أو في المطبخ. المفصلي محتاج مساحة لحركة الضلفة، لكن بيقفل أحكم وبيفتح الفتحة كلها، والقلّاب منه بيسمح بتهوية من فوق والشباك مقفول."),
            ("الألوان", "الشبابيك متاحة أبيض، وبألوان خشبي زي الجوزي والذهبي أوك، ورمادي أنثراسيت. اسألنا على اللون اللي يناسب واجهتك."),
        ],
        "cta_title": "عايز سعر شبابيك لشقتك؟",
        "cta_text": "ابعت عدد الشبابيك والمقاسات التقريبية، أو صورة الفتحات على واتساب.",
        "wa": "السلام عليكم، عايز عرض سعر شبابيك UPVC. عدد الشبابيك والمقاسات التقريبية: ",
    },
    "doors/": {
        "eyebrow": "الأبواب",
        "h1": "أبواب UPVC للبلكونات والتراسات",
        "lead": "أبواب بلكونات وتراسات UPVC مفصلية وجرّارة، بزجاج دبل وقفل متعدد النقاط، للشقق والفيلات.",
        "meta": {
            "title": "أبواب بلكونات UPVC مفصلي وجرار | مزايا UPVC",
            "desc": "أبواب بلكونات وتراسات UPVC مفصلية وجرارة بزجاج دبل وقفل متعدد النقاط، للشقق والفيلات. اطلب معاينة وعرض سعر.",
        },
        "extra": [
            ("باب بلكونة مفصلي", "مناسب لمعظم البلكونات: بيفتح للداخل، ممكن يكون زجاج كامل أو بنص سفلي مصمت، وبقفل متعدد النقاط بيقفل الضلفة من أكتر من مكان عشان الأمان والعزل."),
            ("باب جرّار للتراس والفتحات الكبيرة", "لو الفتحة عريضة أو قدامها مساحة ضيقة، الباب الجرّار بيدّيك ضلف زجاج كبيرة بتتحرك على مجرى من غير ما تاخد مساحة، ونور أكتر للمكان."),
        ],
        "cta_title": "عايز سعر باب بلكونة؟",
        "cta_text": "ابعت مقاس الفتحة ونوع الفتح اللي يناسبك، وفريق مزايا هيجهّز لك عرض السعر.",
        "wa": "السلام عليكم، عايز عرض سعر باب بلكونة UPVC. مقاس الفتحة التقريبي: ",
    },
    "balcony-enclosure/": {
        "eyebrow": "تقفيل البلكونات",
        "h1": "تقفيل بلكونات UPVC",
        "lead": "تقفيل بلكونات UPVC مستقيمة وركنية بأجزاء ثابتة وضلف متحركة، يمنع التراب والصوت ويخليك تستفيد بمساحة البلكونة. ابعت صورة البلكونة على واتساب واعرف التكلفة.",
        "meta": {
            "title": "تقفيل بلكونات UPVC مستقيمة وركنية | مزايا",
            "desc": "تقفيل بلكونات UPVC مستقيمة وركنية بأجزاء ثابتة ومتحركة، تمنع التراب والصوت. ابعت صورة البلكونة على واتساب واعرف التكلفة.",
        },
        "extra": [
            ("تقفيل بلكونة ركنية أو مضلعة", "لو البلكونة على ناصية أو واجهتها بزوايا، بنعمل التقفيلة متعددة الأضلاع: جوانب ثابتة وواجهة بضلف جرّارة أو مفصلية، وكل ضلع بمقاسه."),
            ("تقفيل البلكونة بيتكلف كام؟", "التكلفة بتتحدد حسب عرض وارتفاع البلكونة، وعدد الأجزاء الثابتة والمتحركة، ونوع الزجاج واللون. أسرع طريقة تعرف السعر: صوّر البلكونة من برة ومن جوه وابعت الصور مع المقاسات التقريبية على واتساب."),
        ],
        "cta_title": "صوّر البلكونة وابعتها",
        "cta_text": "صورة من برة وصورة من جوه مع المقاسات التقريبية كفاية نبدأ نحسب لك التكلفة.",
        "wa": "السلام عليكم، عايز أعرف تكلفة تقفيل بلكونة UPVC. هبعت صور البلكونة والمقاسات.",
    },
    "factory-supplies/": {
        "h1": "توريدات مصانع UPVC: قطاعات وإكسسوارات وحديد تقوية",
        "meta": {
            "title": "قطاعات UPVC تركي Wintech وإكسسوارات وحديد تقوية | مزايا",
            "desc": "توريد قطاعات Wintech التركية والإكسسوارات التركية وحديد التقوية لمصانع وورش UPVC، من مصنعنا في مدينة بدر ومخازن القطاعات في المنيا. اطلب الأسعار على واتساب.",
        },
    },
    "factory-supplies/wintech/": {
        "h1": "قطاعات Wintech التركية لمصانع UPVC",
        "lead": "قطاعات حلق وضلفة ووسط وجرّار من Wintech التركية، بالكود والألوان حسب الكتالوج المعتمد. ابعت الأصناف والكميات واطلب التسعير.",
        "meta": {
            "title": "قطاعات Wintech التركية UPVC للمصانع | مزايا UPVC",
            "desc": "توريد قطاعات Wintech التركية لمصانع وورش UPVC: حلق، ضلفة، وسط وقطاعات جرّار. ابعت الأصناف والكميات واطلب قائمة الأسعار على واتساب.",
        },
        "wa": "السلام عليكم، عايز تسعير قطاعات Wintech التركية لمصنعي. الأصناف والكميات: ",
    },
    "factory-supplies/accessories/": {
        "h1": "إكسسوارات UPVC تركية للمصانع",
        "lead": "مقابض ومفصلات وأطقم غلق متعددة النقاط وعجل وإكسسوارات جرّار تركية لمصانع وورش الـUPVC.",
        "meta": {
            "title": "اكسسوارات UPVC تركي: مقابض ومفصلات وأطقم غلق | مزايا",
            "desc": "إكسسوارات شبابيك وأبواب UPVC تركية للمصانع والورش: مقابض، مفصلات، أطقم غلق متعددة النقاط وعجل جرّار. اطلب التسعير على واتساب.",
        },
        "wa": "السلام عليكم، عايز تسعير إكسسوارات UPVC تركية لمصنعي. الأصناف والكميات: ",
    },
    "factory-supplies/steel/": {
        "h1": "حديد تقوية قطاعات UPVC",
        "lead": "حديد تقوية للحلق والضلفة والوسط، بيحافظ على استقامة القطاع وقوة الشباك مع الوقت. ابعت الأصناف والكميات واطلب التسعير.",
        "meta": {
            "title": "حديد تقوية UPVC للحلق والضلفة والوسط | مزايا UPVC",
            "desc": "توريد حديد تقوية قطاعات UPVC للحلق والضلفة والوسط لمصانع وورش الـUPVC في القاهرة والصعيد. ابعت الكميات واطلب التسعير على واتساب.",
        },
        "wa": "السلام عليكم، عايز تسعير حديد تقوية UPVC لمصنعي. الأصناف والكميات: ",
    },
    "projects/": {
        "h1": "أعمال مزايا في UPVC",
        "meta": {
            "title": "أعمالنا في شبابيك وتقفيل بلكونات UPVC | مزايا",
            "desc": "صور حقيقية لشبابيك وأبواب UPVC من تنفيذ مزايا. شوف التنفيذ اللي يشبه مساحتك واطلب تنفيذ مشابه على واتساب.",
        },
    },
    "about/": {
        "meta": {
            "title": "عن مزايا: مصنع UPVC في مدينة بدر | خبرة ٢٠ سنة",
            "desc": "مزايا للأبواب والشبابيك MAZAYA U-PVC: المقر الرئيسي في الرحاب، القاهرة الجديدة، والمصنع في مدينة بدر، ومخازن قطاعات في المنيا. تنفيذ أبواب وشبابيك UPVC وتوريد Wintech التركية.",
        },
    },
    "contact/": {
        "meta": {
            "title": "اطلب عرض سعر أبواب وشبابيك UPVC | مزايا UPVC",
            "desc": "ابعت نوع الشبابيك أو الأبواب والمقاسات التقريبية واطلب عرض سعر من مزايا. واتساب واتصال: 01008082544. المقر الرئيسي: الرحاب، القاهرة الجديدة.",
        },
    },
    "contact/factory/": {
        "meta": {
            "title": "اطلب تسعير توريد قطاعات وإكسسوارات UPVC | مزايا",
            "desc": "ابعت قائمة الأصناف والكميات لمصنعك (قطاعات Wintech التركية، إكسسوارات تركية، حديد تقوية) واطلب التسعير على واتساب.",
        },
    },
}


def hero(eyebrow, h1, lead):
    return (
        '<section class="relative overflow-hidden bg-ink text-white"><div class="absolute inset-y-0 left-0 w-1/2 '
        'bg-[radial-gradient(circle_at_left,rgba(215,25,32,.35),transparent_60%)]" aria-hidden="true"></div>'
        '<div class="container-x relative py-14 sm:py-20">'
        f'<span class="eyebrow text-accent">{E(eyebrow)}</span>'
        f'<h1 class="mt-2 max-w-3xl text-3xl font-black leading-tight sm:text-5xl">{E(h1)}</h1>'
        f'<p class="mt-4 max-w-2xl text-lg leading-8 text-white/80">{E(lead)}</p>'
        '<div class="mt-8 flex flex-wrap gap-3"><a class="btn-primary" href="#/contact@quote">اطلب عرض سعر</a>'
        '<a class="btn-light" href="#/prices">إيه اللي بيحدد السعر؟</a></div>'
        "</div></section>"
    )


def prose_section(items):
    out = '<section class="grid gap-6 sm:grid-cols-2">'
    for h2, p in items:
        out += f'<div class="card p-6"><h2 class="text-2xl font-black">{E(h2)}</h2><p class="mt-3 leading-8 text-ink/70">{E(p)}</p></div>'
    return out + "</section>"


def cta_block(title, text, route):
    return (
        f'<div class="mt-10 rounded-3xl bg-ink p-8 text-center text-white"><p class="text-2xl font-black">{E(title)}</p>'
        f'<p class="mt-2 text-white/75">{E(text)}</p><a class="btn-primary mt-6" href="#{route}">ابعت مقاسك واطلب سعر</a></div>'
    )


def link_cards(links):
    out = '<div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">'
    for route, title, text in links:
        out += (f'<a class="group card p-6 transition hover:-translate-y-1 hover:shadow-lg" href="#{route}">'
                f'<h3 class="text-xl font-bold group-hover:text-brand">{E(title)}</h3>'
                f'<p class="mt-2 leading-7 text-ink/70">{E(text)}</p></a>')
    return out + "</div>"


GUIDE_LINKS = [
    ("/windows", "شبابيك UPVC", "جرّار ومفصلي وقلّاب، بزجاج سنجل أو دبل وألوان متعددة."),
    ("/doors", "أبواب بلكونات UPVC", "مفصلي أو جرّار، بزجاج دبل وقفل متعدد النقاط."),
    ("/balcony-enclosure", "تقفيل بلكونات UPVC", "مستقيمة وركنية، بأجزاء ثابتة وضلف متحركة."),
    ("/prices", "سعر متر UPVC", "إيه اللي بيحدد السعر، وإزاي تاخد عرض سعر دقيق."),
    ("/blog/upvc-vs-aluminum", "UPVC ولا ألوميتال؟", "مقارنة بسيطة تساعدك تختار لبيتك."),
    ("/factory-supplies/wintech", "قطاعات Wintech التركية", "لأصحاب مصانع وورش الـUPVC: قطاعات وإكسسوارات وحديد تقوية."),
]

FAQ = [
    ("يعني إيه UPVC؟", "UPVC هو بلاستيك PVC صلب (غير ملدّن) بيتعمل منه قطاعات الشبابيك والأبواب. القطاع من جوه فيه غرف هوا وحديد تقوية، ومع الكاوتش والزجاج الدبل بيدي عزل كويس للصوت والحرارة، ومش بيصدّي ولا محتاج دهان."),
    ("سعر متر الـUPVC بكام؟", "السعر بيختلف حسب القطاع ونوع الزجاج وطريقة الفتح والمقاس واللون والإكسسوارات، عشان كده بنحسبه لكل فتحة. ابعت المقاسات التقريبية على واتساب وخد عرض سعر لمقاساتك."),
    ("أختار شباك جرّار ولا مفصلي؟", "الجرّار مش بياخد مساحة من الأوضة ومناسب لو قدام الشباك أثاث. المفصلي بيقفل أحكم فعزله أعلى، والقلّاب منه بيسمح بالتهوية من فوق."),
    ("بتوردوا قطاعات وإكسسوارات للمصانع؟", "أيوه، بنورّد قطاعات Wintech التركية والإكسسوارات التركية وحديد التقوية لأصحاب مصانع وورش الـUPVC. ابعت قائمة الأصناف والكميات واطلب التسعير."),
]


def faq_html(items):
    out = '<div class="mt-8 space-y-3">'
    for q, a in items:
        out += (f'<details class="card p-5"><summary class="cursor-pointer text-lg font-bold">{E(q)}</summary>'
                f'<p class="mt-3 leading-8 text-ink/70">{E(a)}</p></details>')
    return out + "</div>"


def home_extra():
    return (
        '<section class="container-x mt-24"><span class="eyebrow">دليلك قبل ما تختار</span>'
        '<h2 class="mt-2 mb-8 text-3xl font-black">كل اللي محتاج تعرفه عن الـUPVC</h2>'
        + link_cards(GUIDE_LINKS) + "</section>"
        '<section class="container-x mt-24 max-w-3xl"><span class="eyebrow">أسئلة شائعة</span>'
        '<h2 class="mt-2 text-3xl font-black">أسئلة بتتسأل كتير</h2>' + faq_html(FAQ) + "</section>"
    )


def factory_extra():
    return (
        '<section class="container-x mt-14"><div class="rounded-3xl bg-white p-6 sm:p-10">'
        '<h2 class="text-2xl font-black sm:text-3xl">موزّع قطاعات وخامات UPVC للمصانع</h2>'
        '<p class="mt-3 max-w-3xl text-lg leading-8 text-ink/70">لو عندك مصنع أو ورشة UPVC في القاهرة أو المنيا أو أي محافظة في الصعيد، '
        'بنورّد من مصنعنا في مدينة بدر ومخازن القطاعات في المنيا. '
        'ابعت قائمة الأصناف والكميات (صورة أو ملف Excel) على واتساب، ونرد عليك بالتسعير والمتاح. '
        'وخد بالك: القطاعات اللي بنوردها هي Wintech التركية.</p>'
        '<div class="mt-6 flex flex-wrap gap-3">'
        '<a class="btn-primary" href="#/factory-supplies/wintech">قطاعات Wintech التركية</a>'
        '<a class="btn-light" href="#/factory-supplies/accessories">إكسسوارات تركية</a>'
        '<a class="btn-light" href="#/factory-supplies/steel">حديد تقوية</a></div></div></section>'
    )


ARTICLES = {
    "prices/": {
        "eyebrow": "الأسعار",
        "h1": "سعر متر UPVC: العوامل اللي بتحدده",
        "lead": "مفيش سعر واحد ثابت لمتر الـUPVC، لأن كل فتحة ليها مواصفات مختلفة. هنا هتعرف إيه اللي بيرفع أو يقلل السعر، وإزاي تاخد عرض سعر دقيق لمقاساتك.",
        "meta": {
            "title": "سعر متر الشباك UPVC وإيه اللي بيحدده | مزايا",
            "desc": "إيه اللي بيحدد سعر متر شبابيك UPVC: القطاع، الزجاج، طريقة الفتح، اللون والإكسسوارات. اطلب عرض سعر دقيق لمقاساتك.",
        },
        "wa": "السلام عليكم، عايز أعرف سعر متر UPVC لمقاساتي. نوع الفتحة والمقاسات: ",
        "crumbs": [("الرئيسية", ""), ("سعر متر UPVC", "prices/")],
        "sections": [
            ("١. القطاع", ["نوع القطاع وعرضه وعدد الغرف اللي جواه بيفرق في السعر وفي العزل. القطاع الأعرض بيعزل أحسن وبيستحمل مقاسات أكبر، وحديد التقوية جواه بيحافظ على استقامة الضلفة."]),
            ("٢. الزجاج", ["الزجاج السنجل أرخص، والزجاج الدبل (المزدوج) أغلى لكنه بيعزل الصوت والحرارة بشكل أوضح. الزجاج الفاميه أو العاكس بيزوّد التكلفة شوية حسب النوع."]),
            ("٣. طريقة الفتح", ["الجرّار والمفصلي والقلّاب ليهم إكسسوارات وطريقة تصنيع مختلفة، فسعرهم مختلف. والشباك اللي فيه أجزاء ثابتة غير اللي كل ضلفه متحركة."]),
            ("٤. المقاس وعدد الضلف", ["السعر بيتحسب على المتر، لكن الفتحات الصغيرة جدًا أو العريضة جدًا ممكن تحتاج تقسيم مختلف أو قطاع أقوى."]),
            ("٥. اللون", ["الأبيض هو الأساسي، والألوان الخشبي زي الجوزي والذهبي أوك والرمادي الأنثراسيت ليها تكلفة إضافية."]),
            ("٦. الإكسسوارات والتركيب", ["المقابض وأطقم الغلق ومكان التركيب والدور كلها بتأثر على السعر النهائي. والتركيب المظبوط هو اللي بيحافظ على العزل ويمنع تسريب التراب والمية."]),
            ("إزاي تاخد سعر دقيق؟", ["ابعت لنا على واتساب: نوع كل فتحة (شباك، باب، تقفيلة بلكونة)، المقاسات التقريبية بالسنتيمتر، عدد الفتحات، اللون ونوع الزجاج لو محدد، والمنطقة. ولو مش متأكد من المواصفات، صوّر الفتحات وإحنا نساعدك تختار."]),
        ],
        "related": [GUIDE_LINKS[0], GUIDE_LINKS[2], GUIDE_LINKS[4]],
    },
    "blog/upvc-vs-aluminum/": {
        "article": True,
        "eyebrow": "مقارنات",
        "h1": "UPVC ولا ألوميتال؟",
        "lead": "سؤال بيسأله كل واحد بيشطّب شقته. الاتنين ليهم مميزات، والاختيار بيعتمد على مكان الفتحة ومقاسها واحتياجك من العزل. دي مقارنة بسيطة تساعدك تقرر.",
        "meta": {
            "title": "الفرق بين UPVC والألوميتال: أيهما أفضل لبيتك؟ | مزايا",
            "desc": "مقارنة واضحة بين شبابيك UPVC والألوميتال في العزل والسعر والعمر والصيانة، وإمتى تختار كل نوع.",
        },
        "wa": "السلام عليكم، محتار بين UPVC والألوميتال وعايز استشارة وعرض سعر.",
        "crumbs": [("الرئيسية", ""), ("UPVC ولا ألوميتال؟", "blog/upvc-vs-aluminum/")],
        "sections": [
            ("العزل الحراري", ["الـUPVC مادة بطيئة جدًا في توصيل الحرارة، والقطاع من جوه مقسوم لغرف هوا، فالشباك بيحافظ على برودة البيت في الصيف ودفاه في الشتا. الألوميتال معدن بيوصّل الحرارة، إلا لو القطاع فيه عازل حراري (Thermal Break) وده بيزوّد التكلفة."]),
            ("عزل الصوت", ["عزل الصوت بيعتمد على الزجاج وإحكام الغلق أكتر من الخامة نفسها. لكن شبابيك الـUPVC المفصلية بتقفل على كاوتش من كل الجهات، فمع الزجاج الدبل بتدي هدوء واضح لو البيت على شارع زحمة."]),
            ("الصيانة والعمر", ["الـUPVC مش بيصدّي ولا بيحتاج دهان، وكفاية تنضفه بمية وصابون. الألوميتال برضه مش بيصدّي، لكن الدهان أو الطلاء ممكن يتخدش مع الوقت. في الحالتين، جودة القطاع والإكسسوارات والتركيب هي اللي بتحدد العمر الحقيقي."]),
            ("الشكل والمقاسات", ["الألوميتال قوي ونحيف، فبيناسب الواجهات الزجاج الكبيرة جدًا والقطاعات الرفيعة. الـUPVC قطاعه أعرض شوية، ومع حديد التقوية بيناسب شبابيك وأبواب البيوت وتقفيلات البلكونات، ومتاح بألوان خشبي ورمادي غير الأبيض."]),
            ("السعر", ["السعر في الاتنين بيختلف حسب القطاع والزجاج والإكسسوارات، فالأفضل تقارن عرضين لنفس المواصفات (نفس نوع الزجاج وطريقة الفتح). شوف صفحة سعر متر UPVC عشان تعرف العوامل اللي بتأثر على السعر."]),
            ("تختار إيه؟", ["اختار UPVC لو أهم حاجة عندك العزل الحراري والصوت وقلة الصيانة لشبابيك وأبواب الشقة أو تقفيل البلكونة. واختار ألوميتال لو محتاج واجهة زجاج كبيرة جدًا بقطاعات رفيعة. ولو محتار، ابعت لنا صور الفتحات وإحنا نساعدك تختار."]),
        ],
        "related": [GUIDE_LINKS[0], GUIDE_LINKS[3], GUIDE_LINKS[2]],
    },
}


def article(cfg):
    body = hero(cfg["eyebrow"], cfg["h1"], cfg["lead"]).replace(
        '<a class="btn-light" href="#/prices">إيه اللي بيحدد السعر؟</a>', "")
    body += '<div class="container-x py-16"><article class="max-w-3xl space-y-8">'
    for h2, paras in cfg["sections"]:
        body += f'<section><h2 class="text-2xl font-black sm:text-3xl">{E(h2)}</h2>'
        body += "".join(f'<p class="mt-3 text-lg leading-9 text-ink/75">{E(p)}</p>' for p in paras)
        body += "</section>"
    body += "</article>"
    body += cta_block("ابعت مقاساتك وخد عرض سعر", "ابعت نوع الفتحات والمقاسات التقريبية على واتساب، وفريق مزايا هيرد عليك.", "/contact@quote")
    body += '<section class="mt-14"><h2 class="mb-6 text-2xl font-black">اقرأ كمان</h2>' + link_cards(cfg["related"]) + "</section></div>"
    return body


def not_found():
    return (
        '<section class="container-x py-20 text-center"><h1 class="text-3xl font-black sm:text-5xl">الصفحة دي مش موجودة</h1>'
        '<p class="mt-4 text-lg leading-8 text-ink/70">ممكن الرابط اتغيّر. جرّب الصفحة الرئيسية أو كلّمنا على واتساب.</p>'
        '<div class="mt-8 flex flex-wrap justify-center gap-3"><a class="btn-primary" href="#/">الصفحة الرئيسية</a>'
        '<a class="btn-light" href="#/products">الأبواب والشبابيك</a></div></section>'
    )


# Real project photos (sent by the company, 2026-12-13). Location not confirmed, so none is stated.
PROJECTS = [
    {"slug": "residential-building", "title": "شبابيك UPVC لواجهة عمارة سكنية", "type": "شبابيك", "prop": "عمارات",
     "desc": "شبابيك وأبواب بلكونات UPVC بيضاء بضلفتين في كل أدوار واجهة عمارة سكنية.",
     "alt": "واجهة عمارة سكنية فيها شبابيك وأبواب بلكونات UPVC بيضاء من تنفيذ مزايا", "option": "أكتر من نوع", "w": 974, "h": 844},
    {"slug": "villa-facade", "title": "شبابيك وأبواب UPVC لواجهة فيلا", "type": "أبواب وشبابيك", "prop": "فيلات",
     "desc": "أبواب جرّارة بزجاج كبير في الدور الأرضي وشبابيك UPVC في الدور العلوي لواجهة فيلا.",
     "alt": "واجهة فيلا فيها أبواب جرّارة وشبابيك UPVC من تنفيذ مزايا", "option": "أكتر من نوع", "w": 1200, "h": 900},
    {"slug": "kitchen-window", "title": "شباك UPVC أبيض بتقسيمات — مطبخ", "type": "شبابيك", "prop": "فيلات",
     "desc": "شباك UPVC أبيض بتقسيمات في الزجاج، متركّب في مطبخ مودرن.",
     "alt": "شباك UPVC أبيض بتقسيمات في مطبخ من تنفيذ مزايا", "option": "", "w": 1200, "h": 900},
    {"slug": "balcony-door", "title": "باب بلكونة UPVC أبيض بتقسيمات", "type": "أبواب", "prop": "فيلات",
     "desc": "باب بلكونة UPVC أبيض بضلفتين وتقسيمات في الزجاج، بيدخّل نور طبيعي للأوضة.",
     "alt": "باب بلكونة UPVC أبيض بضلفتين وتقسيمات من تنفيذ مزايا", "option": "باب بلكونة / تراس", "w": 1200, "h": 1600},
    {"slug": "villa-garden-doors", "title": "أبواب جرّارة UPVC على الجنينة — فيلا", "type": "أبواب", "prop": "فيلات",
     "desc": "أبواب UPVC جرّارة بزجاج كبير في الدور الأرضي بتفتح على جنينة الفيلا.",
     "alt": "أبواب UPVC جرّارة في الدور الأرضي لفيلا على الجنينة من تنفيذ مزايا", "option": "باب بلكونة / تراس", "w": 1200, "h": 1600},
]


def project_img(p, root, size, cls, eager=False):
    h600 = round(p["h"] * 600 / p["w"])
    return (f'<img src="{root}assets/projects/{p["slug"]}-{size}.jpg" '
            f'srcset="{root}assets/projects/{p["slug"]}-600.jpg 600w, {root}assets/projects/{p["slug"]}-1200.jpg {p["w"]}w" '
            f'sizes="(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw" width="600" height="{h600}" '
            f'alt="{E(p["alt"])}" class="{cls}"{"" if eager else " loading=\"lazy\""} decoding="async">')


def project_cards(root, exclude=None, limit=None):
    out = '<div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">'
    for p in [x for x in PROJECTS if x["slug"] != exclude][:limit]:
        if p["slug"] == exclude:
            continue
        out += (f'<a class="group card overflow-hidden transition hover:-translate-y-1 hover:shadow-lg" href="#/projects/{p["slug"]}">'
                '<div class="relative aspect-[4/3] overflow-hidden bg-paper">'
                + project_img(p, root, 600, "h-full w-full object-cover") +
                '<div class="absolute inset-x-0 bottom-0 flex gap-2 bg-gradient-to-t from-black/60 to-transparent p-3">'
                f'<span class="rounded-full bg-white/95 px-3 py-1 text-xs font-bold">{E(p["type"])}</span>'
                f'<span class="rounded-full bg-accent px-3 py-1 text-xs font-bold text-ink">{E(p["prop"])}</span></div></div>'
                f'<div class="p-5"><h3 class="text-lg font-bold group-hover:text-brand">{E(p["title"])}</h3>'
                f'<p class="mt-2 line-clamp-2 leading-7 text-ink/70">{E(p["desc"])}</p></div></a>')
    return out + "</div>"


def project_page(p, root):
    return (
        '<article><div class="container-x pt-6"><nav class="flex items-center gap-1 text-sm text-ink/60" aria-label="مسار التصفح">'
        f'<a class="hover:text-brand" href="#/projects">أعمالنا</a><span aria-hidden="true">‹</span><span class="text-ink">{E(p["title"])}</span></nav></div>'
        '<section class="container-x mt-6 grid gap-10 lg:grid-cols-[1.15fr_1fr]">'
        '<div class="card overflow-hidden">' + project_img(p, root, 1200, "w-full", eager=True) + "</div>"
        f'<div><span class="eyebrow">{E(p["type"])}</span><h1 class="mt-2 text-3xl font-black leading-tight sm:text-4xl">{E(p["title"])}</h1>'
        f'<p class="mt-4 text-lg leading-9 text-ink/75">{E(p["desc"])}</p>'
        '<p class="mt-4 leading-8 text-ink/70">عجبك التنفيذ ده؟ ابعت مقاسات فتحاتك وصورها، ونجهّز لك عرض سعر لتنفيذ مشابه.</p>'
        f'<a class="btn-primary mt-8 w-full justify-center py-4 text-lg sm:w-auto" href="#/contact?type=home&amp;project={p["slug"]}@quote">اطلب تنفيذ مشابه</a>'
        "</div></section>"
        '<div class="container-x mt-20"><h2 class="mb-8 text-2xl font-black">أعمال تانية</h2>'
        + project_cards(root, exclude=p["slug"], limit=3) + "</div></article>"
    )


LOCATIONS = [
    ("المقر الرئيسي", "الرحاب، القاهرة الجديدة، بجوار بوابة 24", "بوابة 24 الرحاب القاهرة الجديدة"),
    ("المصنع", "منطقة الـ250 فدان، مدينة بدر", "منطقة 250 فدان مدينة بدر"),
    ("مخازن القطاعات", "المنيا", "المنيا، مصر"),
]
