#!/usr/bin/env python3
"""Split the single-file MAZAYA site into real static pages for SEO.

Usage: python3 _build/build.py <single-file index.html> <output dir>

The source is the original single-file build (git show baa2894:index.html).
Each hash route (#/products, #/products/sliding-window, ...) becomes its own
folder with an index.html, its own <title>, description, canonical URL and
structured data, so Google can index every page. Shared CSS, fonts and JS move
to assets/. Old #/ links keep working: site.js redirects them.
"""
import base64
import html
import json
import os
import re
import sys
from urllib.parse import parse_qsl, quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content  # noqa: E402  (new pages and per-page SEO text)

SRC, OUT = sys.argv[1], sys.argv[2]
BASE = "https://aelattar1477-oss.github.io/mazayaupvc/"
WA = "201008082544"
TODAY = "2026-12-13"

s = open(SRC, encoding="utf-8").read()

# ---------- assets: css + fonts ----------
css = re.search(r"<style>(.*?)</style>", s, re.S).group(1)
os.makedirs(f"{OUT}/assets/fonts", exist_ok=True)
font_names = ["cairo-arabic", "cairo-latin-ext", "cairo-latin"]
fonts = re.findall(r"url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)", css)
assert len(fonts) == 3, len(fonts)
for name, data in zip(font_names, fonts):
    open(f"{OUT}/assets/fonts/{name}.woff2", "wb").write(base64.b64decode(data))
    css = css.replace(f"url(data:font/woff2;base64,{data})", f"url(fonts/{name}.woff2)", 1)
open(f"{OUT}/assets/site.css", "w", encoding="utf-8").write(css)
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{OUT}/assets/projects", exist_ok=True)
for f in os.listdir(os.path.join(HERE, "projects")):
    open(f"{OUT}/assets/projects/{f}", "wb").write(open(os.path.join(HERE, "projects", f), "rb").read())
for asset in ("favicon.png", "logo.png", "logo-mark.png", "og-image.jpg"):
    open(f"{OUT}/assets/{asset}", "wb").write(open(os.path.join(HERE, asset), "rb").read())

header = re.search(r"<header.*?</header>", s, re.S).group(0)
footer = re.search(r"<footer.*?</footer>", s, re.S).group(0)
wa_float = re.search(r"</footer>\s*(<a href=\"https://wa.me.*?</a>)", s, re.S).group(1)
T = {m.group(1): m.group(2) for m in re.finditer(r'<template data-route="([^"]*)">(.*?)</template>', s, re.S)}

# ---------- route mapping ----------
CAT = {"casement": "windows/#casement", "sliding": "windows/#sliding", "door": "doors/", "balcony": "balcony-enclosure/"}
GROUP = {"profile": "wintech", "accessory": "accessories", "steel": "steel"}


def map_route(r):
    r = html.unescape(r)
    anchor = None
    if "@" in r:
        r, anchor = r.split("@", 1)
    path, _, q = r.partition("?")
    p = dict(parse_qsl(q))
    if path == "/products" and anchor in CAT:
        return CAT[anchor]
    if path in ("", "/"):
        out = ""
    elif path == "/factory-supplies" and p.get("group") in GROUP:
        out = f"factory-supplies/{GROUP[p['group']]}/"
    elif path.startswith("/projects/") and path.split("/")[2] not in {x["slug"] for x in content.PROJECTS}:
        out = "projects/"  # old sample projects were removed
    elif path == "/projects":
        out = "projects/"
    elif path == "/contact":
        out = "contact/factory/" if p.get("type") == "factory" else "contact/"
        extra = {k: v for k, v in p.items() if k in ("product", "project", "item")}
        if extra:
            out += "?" + "&".join(f"{k}={quote(v)}" for k, v in extra.items())
    else:
        out = path.strip("/") + "/"
    return out + (f"#{anchor}" if anchor else "")


def relink(fragment, root):
    def rep(m):
        target = map_route(m.group(1))
        return f'href="{html.escape(root + target if target else root or "./")}"'
    return re.sub(r'href="#(/[^"]*)"', rep, fragment)


def clean(fragment):
    fragment = relocate(fragment.replace("<!--$--><!--/$-->", "").replace("<!-- -->", ""))
    fragment = re.sub(r'<input type="hidden" name="\$ACTION[^"]*"(?: value="[^"]*")?/>', "", fragment)
    fragment = re.sub(r'<form ([^>]*?) action="" encType="multipart/form-data" method="POST">', r"<form \1>", fragment)
    return fragment


MAP_CARD = re.compile(r'<div class="card overflow-hidden"><iframe title="موقع مزايا على الخريطة".*?الاتجاهات على الخريطة</a></div></div>', re.S)
PIN = re.search(r'<p class="flex items-center gap-2 font-bold">(<svg.*?</svg>)', s, re.S).group(1)
NAV_ICON = re.search(r'class="btn-outline py-2">(<svg.*?</svg>)', s, re.S).group(1)


def maps_dir(q):
    return "https://www.google.com/maps/dir/?api=1&amp;destination=" + quote(q)


def locations_card():
    hq = content.LOCATIONS[0][2]
    out = ('<div class="card overflow-hidden"><iframe title="المقر الرئيسي لمزايا على الخريطة" '
           f'src="https://www.google.com/maps?q={quote(hq)}&amp;output=embed&amp;hl=ar" class="h-80 w-full border-0" '
           'loading="lazy" referrerPolicy="no-referrer-when-downgrade"></iframe><div class="divide-y divide-black/5">')
    for label, addr, q in content.LOCATIONS:
        out += ('<div class="flex flex-wrap items-center justify-between gap-3 p-5">'
                f'<p class="flex items-center gap-2"><span class="text-brand">{PIN}</span><span><span class="font-bold">{label}:</span> {addr}</span></p>'
                f'<a href="{maps_dir(q)}" target="_blank" rel="noopener noreferrer" class="btn-outline py-2">{NAV_ICON} الاتجاهات</a></div>')
    return out + "</div></div>"


def relocate(fragment):
    fragment = MAP_CARD.sub(lambda m: locations_card(), fragment)
    fragment = fragment.replace("أو زورنا في المعرض.", "أو زورنا في المقر الرئيسي بالرحاب.")
    fragment = fragment.replace('placeholder="مثال: سمالوط، المنيا"', 'placeholder="مثال: القاهرة الجديدة"')
    return fragment


def wa_link(msg):
    return f"https://wa.me/{WA}?text={quote(msg)}"


def strip_tags(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


# ---------- reference data for the contact form prefill ----------
refs = {"product": {}, "project": {}, "item": {}}
for route, body in T.items():
    m = re.match(r"/contact\?type=home&(product|project)=(.+)$", route)
    if m:
        kind, slug = m.groups()
        name = re.search(rf'name="ref{kind.title()}" value="([^"]*)"', body).group(1)
        opt = re.search(r"<option selected=\"\">([^<]*)</option>", body)
        refs[kind][slug] = [html.unescape(name), html.unescape(opt.group(1)) if opt else ""]
for m in re.finditer(r'<h3 class="font-bold">([^<]*)</h3>.*?item=([a-z0-9]+)@quote', T["/factory-supplies"], re.S):
    refs["item"][m.group(2)] = html.unescape(m.group(1))

# ---------- shared chrome ----------
NAV_KEYS = ["", "products/", "factory-supplies/", "projects/", "about/", "contact/"]


LOGO_SVG = re.compile(r'<svg viewBox="0 0 48 48" class="h-11 w-11 shrink-0".*?</svg>', re.S)


def logo(fragment, root):
    img = (f'<img src="{root}assets/logo-mark.png" width="201" height="112" alt="" '
           'class="h-11 w-auto shrink-0">')
    return LOGO_SVG.sub(img, fragment)


def build_header(root, section):
    h = logo(header, root)
    for key in NAV_KEYS:
        target = f'href="#/{key.rstrip("/")}"' if key else 'href="#/"'
        cls_on, cls_off = "text-brand", "text-ink/80"
        pat = re.compile(r'(<a class="rounded-md [^"]*?)(text-brand|text-ink/80)(" ' + re.escape(target) + ")")
        h = pat.sub(lambda m: m.group(1) + (cls_on if key == section else cls_off) + m.group(3)
                    + (' aria-current="page"' if key == section else ""), h)
    links = re.findall(r'<a class="rounded-md [^"]*" href="(#/[^"]*)"[^>]*>([^<]*)</a>', h)
    mobile = '<nav id="mobile-nav" class="hidden border-t border-black/5 bg-white lg:hidden" aria-label="القائمة"><div class="container-x flex flex-col py-3">'
    for href, label in links:
        mobile += f'<a href="{href}" class="border-b border-black/5 py-3 text-lg font-semibold">{label}</a>'
    mobile += '<a href="#/contact@quote" class="btn-primary mt-4 justify-center">اطلب عرض سعر</a></div></nav>'
    h = h.replace("</header>", mobile + "</header>")
    return relink(h, root)


EXTRA_FOOTER_LINKS = [
    ("windows/", "شبابيك UPVC"), ("doors/", "أبواب UPVC"), ("balcony-enclosure/", "تقفيل بلكونات"),
    ("prices/", "سعر متر UPVC"), ("blog/upvc-vs-aluminum/", "UPVC ولا ألوميتال؟"),
    ("factory-supplies/wintech/", "قطاعات Wintech التركية"),
]


def build_footer(root):
    f = logo(clean(footer), root)
    m = re.search(r'<p class="flex items-center gap-2">(<svg.*?</svg>) قلوصنا، سمالوط، المنيا</p>', f, re.S)
    f = f.replace(m.group(0), "".join(
        f'<p class="flex items-center gap-2">{m.group(1)}<span><span class="font-bold text-white">{label}:</span> {addr}</span></p>'
        for label, addr, _ in content.LOCATIONS))
    extra = "".join(f'<li><a class="hover:text-accent" href="#/{p.rstrip("/")}">{t}</a></li>' for p, t in EXTRA_FOOTER_LINKS)
    f = f.replace('تواصل معنا</a></li></ul>', 'تواصل معنا</a></li>' + extra + "</ul>", 1)
    return relink(f, root)


def build_float(msg):
    return re.sub(r'href="https://wa.me/[^"]*"', f'href="{html.escape(wa_link(msg))}"', wa_float, count=1)


LOCAL_BUSINESS = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "@id": BASE + "#business",
    "name": "مزايا للأبواب والشبابيك",
    "alternateName": ["MAZAYA U-PVC", "مزايا UPVC"],
    "description": "أبواب وشبابيك UPVC وتقفيل بلكونات للشقق والفيلات، وتوريد قطاعات Wintech التركية والإكسسوارات التركية وحديد التقوية لمصانع UPVC. المقر الرئيسي في الرحاب، والمصنع في مدينة بدر، ومخازن القطاعات في المنيا.",
    "url": BASE,
    "logo": BASE + "assets/logo.png",
    "image": BASE + "assets/og-image.jpg",
    "telephone": "+201008082544",
    "address": {"@type": "PostalAddress", "streetAddress": "بجوار بوابة 24، الرحاب", "addressLocality": "القاهرة الجديدة",
                "addressRegion": "القاهرة", "addressCountry": "EG"},
    "areaServed": [{"@type": "City", "name": "القاهرة الجديدة"}, {"@type": "AdministrativeArea", "name": "محافظة القاهرة"},
                   {"@type": "AdministrativeArea", "name": "محافظة المنيا"}],
    "department": [
        {"@type": "LocalBusiness", "name": "مصنع مزايا UPVC", "telephone": "+201008082544",
         "address": {"@type": "PostalAddress", "streetAddress": "منطقة الـ250 فدان", "addressLocality": "مدينة بدر", "addressRegion": "القاهرة", "addressCountry": "EG"}},
        {"@type": "LocalBusiness", "name": "مخازن قطاعات مزايا", "telephone": "+201008082544",
         "address": {"@type": "PostalAddress", "addressLocality": "المنيا", "addressRegion": "المنيا", "addressCountry": "EG"}},
    ],
    "knowsAbout": ["شبابيك UPVC", "أبواب UPVC", "تقفيل بلكونات UPVC", "قطاعات Wintech التركية"],
}


def breadcrumb_ld(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)],
    }


def page(path, *, title, desc, body, section=None, wa_msg, noindex=False, ld=(), og_type="website", verify=False, og_image="assets/og-image.jpg"):
    depth = path.count("/")
    root = "../" * depth
    body = relink(clean(body), root)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    url = BASE + path
    head = [
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="google-site-verification" content="cpM1__xS6bJQYyUMquCq4VyeDI6Ags6RoJAWa284gac" />' if verify else "",
        f"<title>{html.escape(title)}</title>",
        f'<meta name="description" content="{html.escape(desc)}">',
        '<meta name="robots" content="noindex, follow">' if noindex else "",
        f'<link rel="canonical" href="{url}">',
        '<meta name="theme-color" content="#d71920">',
        f'<link rel="icon" href="{root}assets/favicon.png" type="image/png">',
        f'<link rel="apple-touch-icon" href="{root}assets/logo.png">',
        f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="ar_EG">',
        '<meta property="og:site_name" content="مزايا للأبواب والشبابيك MAZAYA U-PVC">',
        f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">',
        f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og_image}">',
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if og_image.endswith("og-image.jpg") else "",
        '<meta name="twitter:card" content="summary_large_image">',
        f'<link rel="preload" href="{root}assets/fonts/cairo-arabic.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="stylesheet" href="{root}assets/site.css">',
        ld_html,
    ]
    doc = (
        '<!DOCTYPE html>\n<html lang="ar" dir="rtl" class="pW5XIG_variable">\n<head>\n'
        + "\n".join(x for x in head if x)
        + f'\n</head>\n<body class="min-h-screen font-sans" data-root="{root or "./"}">\n'
        + build_header(root, section) + "\n"
        + f'<main id="main">{body}</main>\n'
        + build_footer(root) + "\n"
        + build_float(wa_msg) + "\n"
        + f'<script src="{root}assets/site.js" defer></script>\n</body>\n</html>\n'
    )
    os.makedirs(os.path.join(OUT, path), exist_ok=True)
    open(os.path.join(OUT, path, "index.html"), "w", encoding="utf-8").write(doc)
    PAGES.append((path, noindex))


def set_h1(body, text):
    return re.sub(r"(<h1[^>]*>).*?(</h1>)", lambda m: m.group(1) + text + m.group(2), body, count=1, flags=re.S)


def first_p(body):
    m = re.search(r"<h1[^>]*>.*?</h1>\s*<p[^>]*>(.*?)</p>", body, re.S)
    return strip_tags(m.group(1)) if m else ""


def h1_of(body):
    return strip_tags(re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S).group(1))


def clip(text, n=155):
    return text if len(text) <= n else text[: text.rfind(" ", 0, n)] + "…"


PAGES = []
SEO = content.SEO
MSG_HOME = "السلام عليكم، عايز أستفسر عن أبواب وشبابيك مزايا UPVC."
MSG_PRODUCTS = "السلام عليكم، عايز أعرف أسعار أبواب وشبابيك UPVC."
MSG_FACTORY = "السلام عليكم، عايز تسعير توريد لمصنعي (قطاعات Wintech التركية / إكسسوارات تركية / حديد تقوية)."
MSG_PROJECTS = "السلام عليكم، شفت أعمالكم وعايز تنفيذ مشابه."

# home
GRID_HOME = re.compile(r'<div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">(?:<a class="group card[^"]*" href="#/projects/.*?</a>)+</div>', re.S)
home = T["/"]
home = set_h1(home, SEO[""]["h1"])
home = home.replace("اختار نظام الفتح واللون والزجاج المناسب لمساحتك", "لبيت أهدى وأكثر راحة: اختار نظام الفتح واللون والزجاج المناسب لمساحتك", 1)
home = home.replace("</section><section class=\"container-x relative z-10 -mt-14", "</section><section class=\"container-x relative z-10 -mt-14", 1)
home = GRID_HOME.sub(lambda m: content.project_cards("", limit=3), home, count=1)
home += content.home_extra()
page("", **SEO[""]["meta"], body=home, section="", wa_msg=MSG_HOME, verify=True,
     ld=[LOCAL_BUSINESS, {"@context": "https://schema.org", "@type": "WebSite", "name": "مزايا للأبواب والشبابيك", "url": BASE, "inLanguage": "ar"}])

# products overview + category pages
prod = T["/products"]
page("products/", **SEO["products/"]["meta"], body=prod, section="products/", wa_msg=MSG_PRODUCTS,
     ld=[breadcrumb_ld([("الرئيسية", ""), ("الأبواب والشبابيك", "products/")])])

sections = {m.group(1): m.group(0) for m in re.finditer(r'<section id="(\w+)" class="scroll-mt-28">.*?</section>', prod, re.S)}
choose = re.search(r'<section class="rounded-3xl bg-white p-6 sm:p-10">.*?</section>', prod, re.S).group(0)
for path, ids in (("windows/", ["casement", "sliding"]), ("doors/", ["door"]), ("balcony-enclosure/", ["balcony"])):
    cfg = SEO[path]
    body = content.hero(cfg["eyebrow"], cfg["h1"], cfg["lead"])
    body += '<div class="container-x space-y-20 py-16">' + "".join(sections[i] for i in ids)
    body += content.prose_section(cfg["extra"]) + choose + content.cta_block(cfg["cta_title"], cfg["cta_text"], "/contact@quote") + "</div>"
    page(path, **cfg["meta"], body=body, section="products/", wa_msg=cfg["wa"],
         ld=[breadcrumb_ld([("الرئيسية", ""), ("الأبواب والشبابيك", "products/"), (cfg["eyebrow"], path)])])

CAT_NAME = {"casement": ("الشبابيك المفصلية", "windows/"), "sliding": ("الشبابيك الجرّارة", "windows/"),
            "door": ("الأبواب", "doors/"), "balcony": ("تقفيلات البلكونات", "balcony-enclosure/")}
for route, body in T.items():
    m = re.match(r"/products/([\w-]+)$", route)
    if not m:
        continue
    slug = m.group(1)
    name = h1_of(body)
    cat = re.search(r'href="#/products@(\w+)"', body).group(1)
    cat_name, cat_path = CAT_NAME[cat]
    desc = clip(f"{name} UPVC من مزايا: {first_p(body) or ''}", 120) + " اطلب عرض سعر من مزايا."
    page(f"products/{slug}/", title=f"{name} UPVC | مزايا", desc=desc, body=body, section="products/",
         wa_msg=f"السلام عليكم، عايز عرض سعر {name}. المقاسات التقريبية: ",
         ld=[breadcrumb_ld([("الرئيسية", ""), ("الأبواب والشبابيك", "products/"), (cat_name, cat_path), (name, f"products/{slug}/")])])

# factory supplies
fs = set_h1(T["/factory-supplies"], SEO["factory-supplies/"]["h1"])
page("factory-supplies/", **SEO["factory-supplies/"]["meta"], body=fs + content.factory_extra(), section="factory-supplies/", wa_msg=MSG_FACTORY,
     ld=[breadcrumb_ld([("الرئيسية", ""), ("توريدات المصانع", "factory-supplies/")])])
for group, slug in GROUP.items():
    cfg = SEO[f"factory-supplies/{slug}/"]
    body = set_h1(T[f"/factory-supplies?group={group}"], cfg["h1"])
    body = re.sub(r'(</h1><p[^>]*>).*?(</p>)', lambda m: m.group(1) + cfg["lead"] + m.group(2), body, count=1, flags=re.S)
    page(f"factory-supplies/{slug}/", **cfg["meta"], body=body, section="factory-supplies/", wa_msg=cfg["wa"],
         ld=[breadcrumb_ld([("الرئيسية", ""), ("توريدات المصانع", "factory-supplies/"), (cfg["h1"], f"factory-supplies/{slug}/")])])

# projects: real photos from the company (the old sample projects were removed)
GRID = re.compile(r'<div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">(?:<a class="group card[^"]*" href="#/projects/.*?</a>)+</div>', re.S)
FILTERS = re.compile(r'<nav class="mb-10 flex flex-wrap gap-2" aria-label="تصفية الأعمال">.*?</nav>', re.S)
pj = set_h1(T["/projects"], SEO["projects/"]["h1"])
pj = GRID.sub(lambda m: content.project_cards("../"), FILTERS.sub("", pj), count=1)
page("projects/", **SEO["projects/"]["meta"], body=pj, section="projects/", wa_msg=MSG_PROJECTS,
     ld=[breadcrumb_ld([("الرئيسية", ""), ("أعمالنا", "projects/")])])
for p in content.PROJECTS:
    path = f"projects/{p['slug']}/"
    page(path, title=f"{p['title']} | أعمال مزايا UPVC", desc=clip(p["desc"] + " اطلب تنفيذ مشابه من مزايا."),
         body=content.project_page(p, "../../"), section="projects/", og_image=f"assets/projects/{p['slug']}-1200.jpg",
         wa_msg=f"السلام عليكم، شفت «{p['title']}» على موقعكم وعايز تنفيذ مشابه.",
         ld=[breadcrumb_ld([("الرئيسية", ""), ("أعمالنا", "projects/"), (p["title"], path)])])
refs["project"] = {p["slug"]: [p["title"], p["option"]] for p in content.PROJECTS}

# about / contact
page("about/", **SEO["about/"]["meta"], body=GRID_HOME.sub(lambda m: content.project_cards("../", limit=3), T["/about"], count=1), section="about/", wa_msg=MSG_HOME, ld=[LOCAL_BUSINESS])
page("contact/", **SEO["contact/"]["meta"], body=T["/contact"], section="contact/", wa_msg="السلام عليكم، عايز عرض سعر أبواب وشبابيك UPVC.", ld=[LOCAL_BUSINESS])
page("contact/factory/", **SEO["contact/factory/"]["meta"], body=T["/contact?type=factory"], section="contact/", wa_msg=MSG_FACTORY)

# new content pages
for path, cfg in content.ARTICLES.items():
    ld = [breadcrumb_ld(cfg["crumbs"])]
    if cfg.get("article"):
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": cfg["h1"], "inLanguage": "ar",
                   "datePublished": TODAY, "dateModified": TODAY, "mainEntityOfPage": BASE + path,
                   "image": BASE + "assets/og-image.jpg",
                   "author": {"@type": "Organization", "name": "مزايا للأبواب والشبابيك", "url": BASE},
                   "publisher": {"@type": "Organization", "name": "مزايا للأبواب والشبابيك", "logo": {"@type": "ImageObject", "url": BASE + "assets/logo.png"}}})
    page(path, **cfg["meta"], body=content.article(cfg), section=None, wa_msg=cfg["wa"], ld=ld,
         og_type="article" if cfg.get("article") else "website")

# 404
page("404-tmp/", title="الصفحة مش موجودة | مزايا", desc="الصفحة اللي بتدور عليها مش موجودة.", body=content.not_found(), wa_msg=MSG_HOME, noindex=True)
nf = open(f"{OUT}/404-tmp/index.html", encoding="utf-8").read()
# 404.html is served from any depth, so it needs absolute links.
nf = re.sub(r'(href|src)="(\.\./)+', r'\1="/mazayaupvc/', nf).replace('data-root="../"', 'data-root="/mazayaupvc/"')
nf = nf.replace(f'<link rel="canonical" href="{BASE}404-tmp/">', "")
open(f"{OUT}/404.html", "w", encoding="utf-8").write(nf)
os.remove(f"{OUT}/404-tmp/index.html"); os.rmdir(f"{OUT}/404-tmp")
PAGES[:] = [p for p in PAGES if p[0] != "404-tmp/"]

# ---------- js ----------
js = open(os.path.join(HERE, "site.js"), encoding="utf-8").read()
js = js.replace("__REFS__", json.dumps(refs, ensure_ascii=False)).replace("__PROJECTS__", json.dumps([p["slug"] for p in content.PROJECTS]))
open(f"{OUT}/assets/site.js", "w", encoding="utf-8").write(js)

# ---------- sitemap / robots ----------
urls = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p, noidx in PAGES if not noidx)
open(f"{OUT}/sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")

# ---------- check that every class used exists in the compiled CSS ----------
def css_has(c):
    esc = re.sub(r"([:/\[\]().,%#&>=+!*'])", r"\\\1", c)
    return ("." + esc) in css
missing = set()
for chunk in [content.home_extra(), content.factory_extra(), content.not_found()] + [content.article(c) for c in content.ARTICLES.values()] + [content.hero("a", "b", "c"), content.prose_section(SEO["windows/"]["extra"]), content.cta_block("a", "b", "/")]:
    for cl in re.findall(r'class="([^"]*)"', chunk):
        for c in cl.split():
            if not css_has(c):
                missing.add(c)
print("pages:", len(PAGES), "| classes missing from CSS:", sorted(missing))
