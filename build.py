#!/usr/bin/env python3
"""Builds the static Siya’s School Furniture site into dist/.
Edit the data below (products, FAQs, contact) and run: python3 build.py (writes the site into docs/)
Text in [square brackets] is a placeholder that the client still has to confirm."""
import json, html, urllib.parse as up
from pathlib import Path

OUT = Path(__file__).parent / 'docs'
SITE = 'Siya’s School Furniture'
PHONE_DISPLAY = '081 704 2312'
PHONE_TEL = '+27817042312'
EMAIL = 'siyasschoolfurnituressf@gmail.com'
ADDRESS = '575 Servaas St, Pretoria West, 0183'
HOURS = 'Weekdays, 8am to 8pm'
INSTAGRAM = 'https://www.instagram.com/siyas_school_furnitures/'
FACEBOOK = 'https://www.facebook.com/profile.php?id=100095042851447'
WA = 'https://wa.me/27817042312?text='
SITE_URL = 'https://siyasschoolfuniture.co.za'

def wa(t): return WA + up.quote(t)
e = html.escape

IMG = {k: f'assets/img/{v}.webp' for k, v in {
    'hero': 'hero-classroom', 'workshop': 'workshop', 'dcombo': 'double-combo', 'scombo': 'single-combo',
    'wchair': 'wood-chair', 'tdesk': 'teacher-desk', 'sdesk': 'single-desk', 'ddesk': 'double-desk',
    'pchair': 'poly-chair', 'tablet': 'tablet-chair', 'stool': 'lab-stool', 'kround': 'kiddies-round',
    'hex': 'hexagon', 'tchair': 'teacher-chair', 'trap': 'trapezoid', 'train': 'training-table', 'opchair': 'operator-chair', 'bank': 'seating-bank', 'uphol': 'upholstered-chair', 'range': 'chair-range'}.items()}

# Chemcraft photos, used with Chemcraft's permission (confirmed by Sakhile, Dec 16). Loaded from chemcraft.co.za.
CC = 'https://chemcraft.co.za/wp-content/uploads/'
IMG.update({
    'p325': CC + '2025/08/Polyshell-325mm-Red.jpg', 'p325b': CC + '2025/08/Polyshell-325mm-Blue-1.jpg',
    'p375': CC + '2025/08/Ployshell-375mm-Blue.jpg', 'p375r': CC + '2025/08/Polyshell-375mm-Red.jpg',
    'p400': CC + '2025/08/POLYSHELLS-SMALL-CLOSED-BACK-Orange-1.png',
    'p450': CC + '2025/09/Polyshell-450mm-Black.jpg', 'p450b': CC + '2025/09/Polyshell-450mm-Blue.jpg',
    'p450u': CC + '2025/09/Polyshell-450mm-Burgundy.jpg', 'p450c': CC + '2025/09/Polyshell-450mm-Charcoal.jpg',
    'p450r': CC + '2025/09/Polyshell-450mm-Red.jpg',
    'ccombo': CC + '2025/08/DOUBLE-COMBINATION-DESK.png',
    'csdesk': CC + '2025/08/SINGLE-SECONDARY-EXAM-DESK-STACKABLE.png', 'csdesk2': CC + '2025/08/6-SINGLE-SECONDARY-EXAM-DESK-2.png',
    'cddesk': CC + '2025/08/DOUBLE-SECONDARY-DESK.png',
    'ctdesk': CC + '2025/08/TEACHERS-DESK.png', 'ctdesk2': CC + '2025/08/83.png', 'ctdesk3': CC + '2025/09/TEACHERS-DESK-Saligna.jpg',
    'ctrap': CC + '2025/08/trapezoid_table-2.jpg', 'cptrap': CC + '2025/08/trapezoid_table-3.jpg',
    'cbaby': CC + '2025/08/68.png', 'cbaby2': CC + '2025/08/70.png', 'cbaby3': CC + '2025/08/84.png', 'cbaby4': CC + '2025/08/69.png',
    'cjolly': CC + '2025/08/JOLLY-TABLE.png',
})

CATS = [('gradeR', 'Grade R and crèche'), ('foundation', 'Foundation phase'), ('primary', 'Intermediate and senior phase'),
        ('high', 'High school'), ('staff', 'Teachers and training rooms')]
CATSHORT = {'gradeR': 'Grade R', 'foundation': 'Grade 1 to 3', 'primary': 'Grade 4 to 7', 'high': 'Grade 8 to 12', 'staff': 'Staff and adults'}
CATNAME = dict(CATS)
# code, name, school phase, grades, short description, image key. Names and wording are Siya's own.
PRODS = [
    ('SSF-H01', 'Little learner chair 325', 'gradeR', 'Grade R and crèche', 'A light, low chair that small hands can carry and stack at the end of the day. Wipe clean seat on a steel frame.', 'p325'),
    ('SSF-K01', 'Little learner table', 'gradeR', 'Grade R and crèche', 'Low table with a smooth white top that cleans easily after paint and play dough. Steel legs in black or red.', 'cbaby'),
    ('SSF-K02', 'Play corner table 750', 'gradeR', 'Grade R and crèche', 'Square 750mm table at 500mm high, sized for four little learners working together.', 'cjolly'),
    ('SSF-K03', 'Little learner group table', 'gradeR', 'Grade R and crèche', 'Low group table with an oak or supawood top. Push a few together to make a circle for story time.', 'cptrap'),
    ('SSF-H02', 'Foundation classroom chair 375', 'foundation', 'Grade 1 to 3', 'Sized for the first school years so feet sit flat on the floor. Stacks away for cleaning.', 'p375'),
    ('SSF-D01', 'Foundation learner desk', 'foundation', 'Grade 1 to 3', 'One learner desk at the right height for Grade 1 to 3, with a shelf for books and lunch boxes.', 'csdesk'),
    ('SSF-D04', 'Foundation pair desk', 'foundation', 'Grade 1 to 3', 'One desk for two learners, a good fit for busy classrooms where space is tight. Split shelf underneath.', 'cddesk'),
    ('SSF-C01', 'Foundation combo desk, one seat', 'foundation', 'Grade 1 to 3', 'Desk and seat built into one frame, so nothing gets dragged around and rows stay neat.', 'ccombo'),
    ('SSF-C02', 'Foundation combo desk, two seats', 'foundation', 'Grade 1 to 3', 'Two learners share a desk and a fixed bench. Saves floor space in full classrooms.', 'ccombo'),
    ('SSF-H03', 'Primary classroom chair 400', 'primary', 'Grade 4 to 7', 'The step up chair for growing learners in the intermediate and senior phase. Stacks for storage.', 'p400'),
    ('SSF-D02', 'Primary learner desk', 'primary', 'Grade 4 to 7', 'One learner desk at a mid height for Grade 4 to 7, with an open shelf for books.', 'csdesk'),
    ('SSF-T02', 'Group work table', 'primary', 'All grades', 'Trapezoid table that joins with others into hexagons or long rows for group projects.', 'ctrap'),
    ('SSF-H04', 'High school chair 450', 'high', 'Grade 8 to 12 and adults', 'Full size chair for high school classrooms, exam halls and canteens. Comes in six colours.', 'p450c'),
    ('SSF-D03', 'High school learner desk', 'high', 'Grade 8 to 12', 'Full height single desk with a book shelf, built to last through years of exams.', 'csdesk'),
    ('SSF-D05', 'High school pair desk', 'high', 'Grade 8 to 12', 'Full height desk for two learners with a split shelf, for large high school classes.', 'cddesk'),
    ('SSF-C03', 'High school combo desk, one seat', 'high', 'Grade 8 to 12', 'Taller desk and seat in one frame. Rows stay straight for tests and exams.', 'ccombo'),
    ('SSF-C04', 'High school combo desk, two seats', 'high', 'Grade 8 to 12', 'Two senior learners share a desk and a fixed bench, with a shelf under the top.', 'ccombo'),
    ('SSF-E01', "Teacher's desk with lockable drawers", 'staff', 'Staff', 'Sturdy wood top with a three drawer pedestal that locks, so marking and keys stay safe.', 'ctdesk'),
    ('SSF-T01', 'Staff and training table', 'staff', 'Staff and adults', 'Long wood top table on a steel frame for staff rooms, libraries and training rooms.', 'ctrap'),
]
POLY_COLOURS = ['Charcoal', 'Blue', 'Burgundy', 'Orange', 'Red', 'Beige']
COLOUR_HEX = {'Charcoal': '#3A3F44', 'Blue': '#1E4FA0', 'Burgundy': '#7A1F2B', 'Orange': '#E8731A', 'Red': '#C62828', 'Beige': '#D9C4A0'}
LIGHT = {'Beige'}
# Extra details per product. Seat heights follow common South African school sizes. Colours need confirming with the client.
EXTRA = {
    'SSF-D01': {'gallery': ['csdesk2']}, 'SSF-D02': {'gallery': ['csdesk2']}, 'SSF-D03': {'gallery': ['csdesk2']},
    'SSF-E01': {'gallery': ['ctdesk2', 'ctdesk3']},
    'SSF-K01': {'gallery': ['cbaby2', 'cbaby3', 'cbaby4']},
    'SSF-H01': {'Seat height': '325mm', 'colours': POLY_COLOURS, 'gallery': ['p325b'], 'colour_imgs': {'Red': 'p325', 'Blue': 'p325b'}},
    'SSF-H02': {'Seat height': '375mm', 'colours': POLY_COLOURS, 'gallery': ['p375r'], 'colour_imgs': {'Blue': 'p375', 'Red': 'p375r'}},
    'SSF-H03': {'Seat height': '400mm', 'colours': POLY_COLOURS, 'gallery': [], 'colour_imgs': {'Orange': 'p400'}},
    'SSF-H04': {'Seat height': '450mm', 'colours': POLY_COLOURS, 'gallery': ['p450b', 'p450u', 'p450r'], 'colour_imgs': {'Charcoal': 'p450c', 'Blue': 'p450b', 'Burgundy': 'p450u', 'Red': 'p450r'}},
}

def purl(code): return f'product-{code.lower()}.html'

PHASES = [('Grade R and crèche', 'Low tables and kiddies chairs for early learning centres.'),
          ('Foundation phase', 'Grade 1 to 3 desks and chairs at the right height for small learners.'),
          ('Intermediate phase', 'Grade 4 to 6 desks, combination desks and chairs.'),
          ('Senior and FET phase', 'Grade 7 to 12 desks and 450mm polyshell chairs.')]
STEPS = [('Build your order list', 'Browse the catalogue and add the desks, chairs and tables your school needs.'),
         ('Send it on WhatsApp', 'One tap sends your list to us. We reply with your quote, delivery cost and lead time.'),
         ('Delivery or collection', 'We deliver to your school anywhere in South Africa, or you collect in Pretoria.')]
FAQS = [('Can I buy on the website?', 'No. The website is our catalogue. Orders are placed on WhatsApp so we can confirm stock, delivery and your quote directly.'),
        ('Do you supply government and private schools?', 'Yes. We supply public schools, independent schools, crèches and training centres.'),
        ('Where do you deliver?', 'Nationwide, to schools in every province of South Africa.'),
        ('Can I collect my order?', 'Yes. Collection is from 575 Servaas St, Pretoria West, at a time we arrange with you.'),
        ('What are your hours?', 'Weekdays from 8am to 8pm.'),
        ('How long does an order take?', 'It depends on the size of the order and the time of year. We give you the lead time with your quote on WhatsApp, before you commit.'),
        ('Can you make custom sizes or colours?', 'Send us the size, colour or quantity you need on WhatsApp. We will tell you what we can make and quote for it.')]
TAGLINE = 'Every learner deserves a proper desk. We build ours in Pretoria to stand up to years of daily classroom use.'

WAI = '<svg width="20" height="20" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M72 104a32 32 0 0 1 32-32l16 32-12.32 18.47a48.19 48.19 0 0 0 25.85 25.85L152 136l32 16a32 32 0 0 1-32 32A80 80 0 0 1 72 104Z"/><path d="M79.93 211.11a96 96 0 1 0-35-35l-11.4 34.2a8 8 0 0 0 10.12 10.12Z"/></svg>'
ARROW = '<svg width="16" height="16" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M40 128h176M144 56l72 72-72 72"/></svg>'
LIST = '<svg width="20" height="20" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M40 64h176M40 128h176M40 192h176"/></svg>'

NAV = [('index.html', 'Home'), ('catalogue.html', 'Products'), ('book.html', 'Book a visit'), ('book.html#contact', 'Contact')]


def page(fname, title, desc, body, current=None, drawer=True, home=False, image=None, ld=None):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{t}</a></li>' for h, t in NAV)
    mlinks = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    _im = image or IMG['hero']
    og = _im if _im.startswith('http') else SITE_URL + '/' + _im
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    robots = '<meta name="robots" content="noindex">\n' if fname == '404.html' else ''
    if fname == 'index.html': robots += f'<link rel="preload" as="image" href="{IMG["hero"]}" fetchpriority="high">\n'
    canon = SITE_URL + '/' + ('' if fname == 'index.html' else fname)
    dr = ''
    if drawer:
        dr = f'''
<button type="button" class="btn btn-primary olbtn" data-open-list>{LIST}<span>Order list · <span data-count>0</span> items</span></button>
<div class="drawer" id="orderlist" aria-hidden="true">
<div class="scrim" data-close-list></div>
<section class="sheet" role="dialog" aria-modal="true" aria-labelledby="ol-title">
<header><div><h2 id="ol-title" class="heading-6">Your order list</h2><p class="body-6 muted">We reply on WhatsApp with your quote.</p></div><button type="button" class="iconbtn" data-close-list aria-label="Close order list">×</button></header>
<div class="items"></div>
<form novalidate>
<div class="field"><label for="ol-school">School or organisation</label><input class="input" id="ol-school" autocomplete="organization" aria-describedby="ol-school-err"><span class="error" id="ol-school-err" aria-live="polite"></span></div>
<div class="field"><label for="ol-town">Town or city</label><input class="input" id="ol-town" autocomplete="address-level2" aria-describedby="ol-town-err"><span class="error" id="ol-town-err" aria-live="polite"></span></div>
<fieldset class="pills"><legend class="legend" style="margin-bottom:8px">Delivery or collection</legend>
<label><input type="radio" name="ol-how" value="Delivery" checked><span>Delivery</span></label>
<label><input type="radio" name="ol-how" value="Collection in Pretoria"><span>Collect in Pretoria</span></label></fieldset>
<button class="btn btn-primary btn-block" type="submit">{WAI} Send list on WhatsApp</button>
<p class="caption-2 muted">This opens WhatsApp with your list. Nothing is paid on this website.</p>
</form>
</section>
</div>'''
    return f'''<!doctype html>
<html lang="en-ZA" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og}">
<meta property="og:locale" content="en_ZA">
{ldh}
<meta property="og:url" content="{canon}">
<link rel="canonical" href="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2F5D57">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/assets/img/favicon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/assets/img/favicon-192.png" type="image/png" sizes="192x192">
<link rel="manifest" href="/site.webmanifest">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
<nav class="navbar" aria-label="Main">
<a class="brand" href="index.html"><img src="assets/img/logo-128.webp" alt="Siya’s School Furniture logo" width="40" height="40"><span>Siya’s</span></a>
<ul class="navlinks">{links}</ul>
<a class="btn btn-primary btn-sm" href="{wa('Hello Siya’s School Furniture, I would like a quote for school furniture.')}" target="_blank" rel="noopener" aria-label="Order on WhatsApp">{WAI}<span class="ctatext">Order on WhatsApp</span></a>
<button type="button" class="menubtn" aria-expanded="false" aria-controls="mpanel" aria-label="Open menu"><span></span><span></span></button>
</nav>
</header>
<div class="mpanel" id="mpanel">{mlinks}<a class="btn btn-primary" href="{wa('Hello Siya’s School Furniture, I would like a quote for school furniture.')}" target="_blank" rel="noopener">{WAI} Order on WhatsApp</a></div>
<main id="main">
{body}
</main>
<footer class="footer">
<div class="wrap cols">
<div><img src="assets/img/logo-128.webp" alt="Siya’s School Furniture logo" width="64" height="64" style="margin-bottom:12px"><h2>{SITE}</h2><p>School furniture manufacturer in Pretoria. Delivery across South Africa.</p></div>
<div><h2>Contact</h2><p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h2>Workshop</h2><p>{ADDRESS}</p><p>{HOURS}</p></div>
<div><h2>Follow</h2><p><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></p><p><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></p></div>
</div>
<div class="wrap legal"><span>© 2026 {SITE}</span><span><a href="privacy.html">Privacy policy</a></span></div>
</footer>{dr}
<script src="assets/js/products.js"></script>
<script src="assets/js/site.js"></script>
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''


def pcard(p, i, shop=False):
    code, n, cat, gr, d, im = p
    if shop:
        ctl = f'''<div class="foot" data-add="{code}">
<button type="button" class="btn btn-primary btn-sm btn-block addbtn" data-addcode="{code}">Add to order list</button>
<div class="addrow stepper" hidden><div class="qty"><button type="button" data-dec="{code}" aria-label="Fewer {e(n)}">−</button><input type="number" min="0" inputmode="numeric" value="0" data-set="{code}" aria-label="Quantity of {e(n)}"><button type="button" data-inc="{code}" aria-label="More {e(n)}">+</button></div><span class="inlist">In your list</span></div>
</div>'''
    else:
        ctl = f'<div class="foot"><a class="link btn-sm" href="{wa(f"Hello Siya’s School Furniture, I would like a quote for {n} ({code}). Quantity: ")}" target="_blank" rel="noopener">Order on WhatsApp {ARROW}</a></div>'
    text = f'{code} {n} {CATNAME[cat]} {gr} {d}'.lower()
    return f'''<article class="card pcard reveal" data-cat="{cat}" data-code="{code}" data-name="{e(n)}" data-order="{i}" data-text="{e(text)}">
<a class="ph cover" href="{purl(code)}"><img src="{IMG[im]}" alt="{e(n)}" loading="lazy" width="800" height="600"><span class="badge">{gr}</span></a>
<div class="body">
<span class="caption-4 muted">{code}</span>
<h3 class="title-2" style="font-weight:600"><a href="{purl(code)}" style="text-decoration:none">{e(n)}</a></h3>
<p class="body-6 muted">{e(d)}</p>
{ctl}
</div></article>'''


def write(name, s):
    (OUT / name).write_text(s, encoding='utf-8')


# ---------- products.js
(OUT / 'assets/js/products.js').write_text('window.SIYAS_PRODUCTS=' + json.dumps(
    [{'code': c, 'name': n, 'cat': k, 'grades': g, 'img': IMG[i], 'url': purl(c)} for c, n, k, g, d, i in PRODS],
    ensure_ascii=False) + ';\n', encoding='utf-8')

# Logo files live in docs/assets/img: logo.png, favicon.png, apple-touch-icon.png (cropped from the client logo).

# ---------- home
tiles = ''
for key, label in CATS:
    n = sum(1 for p in PRODS if p[2] == key)
    ex = next(p for p in PRODS if p[2] == key)
    tiles += f'''<a href="catalogue.html?cat={key}" class="card tile reveal" style="text-decoration:none">
<div class="ph"><img src="{IMG[ex[5]]}" alt="{e(ex[1])}" loading="lazy" width="800" height="600"></div>
<div class="tfoot"><div class="stack-4"><span class="title-2" style="font-weight:600">{label}</span><span class="caption-2 muted">{CATSHORT[key]} · {n} products</span></div><span class="tile-go" aria-hidden="true">{ARROW}</span></div></a>'''
tiles += f'''<a href="{wa('Hello Siya’s School Furniture, please help me choose furniture for my school. Grades and learner numbers: ')}" target="_blank" rel="noopener" class="card tile tile-help reveal" style="text-decoration:none">
<div class="stack-12" style="padding:32px;flex-grow:1;justify-content:center"><p class="eyebrow">Not sure what you need?</p><p class="heading-5">Send us your grades and learner numbers. We’ll put the list together for you.</p></div>
<div class="tfoot"><span class="title-3" style="font-weight:600">Ask on WhatsApp</span><span class="tile-go" aria-hidden="true">{ARROW}</span></div></a>'''
BYCODE = {p[0]: p for p in PRODS}
feat = ''.join(pcard(BYCODE[c], i) for i, c in enumerate(['SSF-C04', 'SSF-H04', 'SSF-E01', 'SSF-K01']))
phases = ''.join(f'<div class="panel stack-8 reveal"><h3 class="heading-6">{t}</h3><p class="body-6 muted">{d}</p></div>' for t, d in PHASES)
steps = ''.join(f'<div class="stack-12 reveal"><span class="num">{i + 1}</span><h3 class="heading-6">{t}</h3><p class="muted">{d}</p></div>' for i, (t, d) in enumerate(STEPS))
faqs = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
words = ' '.join(f'<span class="w">{w}</span>' for w in TAGLINE.split())
faq_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQS if '[' not in a]}, ensure_ascii=False)
biz_ld = json.dumps({'@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': SITE, 'url': SITE_URL, 'image': SITE_URL + '/assets/img/logo.png', 'telephone': PHONE_TEL, 'email': EMAIL,
    'address': {'@type': 'PostalAddress', 'streetAddress': '575 Servaas St', 'addressLocality': 'Pretoria West', 'addressRegion': 'Gauteng', 'postalCode': '0183', 'addressCountry': 'ZA'},
    'openingHours': 'Mo-Fr 08:00-20:00', 'sameAs': [INSTAGRAM, FACEBOOK], 'logo': SITE_URL + '/assets/img/logo.png',
    'description': 'School furniture manufacturer in Pretoria West. School desks, combination desks, polyshell chairs and classroom tables, delivered across South Africa.',
    'areaServed': {'@type': 'Country', 'name': 'South Africa'}, 'hasMap': 'https://www.google.com/maps/search/?api=1&query=575+Servaas+St,+Pretoria+West,+0183',
    'address_region_placeholder': None}, ensure_ascii=False)

home = f'''<section class="hero" aria-label="Introduction">
<img src="{IMG['hero']}" alt="Classroom with rows of wooden school desks" width="1024" height="1280" fetchpriority="high">
<div class="wrap">
<p class="eyebrow" style="color:#E5E5E5">School furniture manufacturer, Pretoria</p>
<h1 class="grad-dark">School furniture for<br>South African classrooms.</h1>
<div class="hero-row">
<p class="sub">Desks, chairs and tables for every phase, from Grade R to Grade 12. Made in our Pretoria workshop and delivered to schools nationwide.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-light" href="catalogue.html">Browse the catalogue {ARROW}</a><a class="btn btn-ghost-light" href="{wa('Hello Siya’s School Furniture, I would like a quote for school furniture.')}" target="_blank" rel="noopener">{WAI} WhatsApp us</a></div>
</div>
<ul class="hero-facts"><li>Nationwide delivery</li><li>Collection in Pretoria</li><li>Orders on WhatsApp</li><li>{HOURS}</li></ul>
</div>
</section>

<section class="section"><div class="wrap stack-48">
<div class="sechead reveal"><div class="stack-12"><p class="eyebrow">Shop by school phase</p><h2 class="heading-2 grad">Furniture sized for<br>every grade</h2></div><a class="link" href="catalogue.html">View all {len(PRODS)} products {ARROW}</a></div>
<div class="grid grid-3">{tiles}</div>
</div></section>


<section class="section"><div class="wrap stack-48">
<div class="sechead reveal"><div class="stack-12"><p class="eyebrow">Most ordered</p><h2 class="heading-2 grad">Popular with schools</h2></div><a class="link" href="catalogue.html">Full catalogue {ARROW}</a></div>
<div class="grid grid-4">{feat}</div>
</div></section>

<section class="section" style="border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="wrap"><p class="tagline">{words}</p></div></section>

<section class="section"><div class="wrap stack-48">
<div class="split reveal">
<a class="about-photo" href="product-ssf-h04.html?colour=Blue" aria-label="View the blue polyshell chair"><img src="{IMG['p450b']}" alt="Blue polyshell school chair on a steel frame" loading="lazy" width="800" height="800"></a>
<div class="stack-16"><p class="eyebrow">About us</p><h2 class="heading-3 grad">A Pretoria workshop building<br>for South African schools</h2>
<p class="muted">Siya’s School Furniture started in Pretoria West with one aim: give schools sturdy classroom furniture at prices that fit a school budget.</p>
<p class="muted">Because we make every piece ourselves, we keep quality consistent across large school orders and keep prices fair for school budgets.</p></div>
</div>
</div></section>

<section class="section soft"><div class="wrap stack-48">
<div class="stack-12 reveal"><p class="eyebrow">How ordering works</p><h2 class="heading-2 grad">Three steps, no checkout</h2></div>
<div class="steps">{steps}</div>
</div></section>

<section class="section"><div class="wrap faq">
<div class="stack-12 reveal"><p class="eyebrow">Questions</p><h2 class="heading-2 grad">Frequently asked</h2><p class="muted">Anything else, call or WhatsApp {PHONE_DISPLAY}.</p></div>
<div class="reveal">{faqs}</div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap"><div class="cta reveal">
<div><h2 class="heading-3 grad-dark">Furnishing classrooms<br>for the new school year?</h2><p>Build your order list in the catalogue and send it to us on WhatsApp for a full quote.</p></div>
<a class="btn btn-light" href="catalogue.html">Browse the catalogue {ARROW}</a>
</div></div></section>
<script type="application/ld+json">{biz_ld}</script>
<script type="application/ld+json">{faq_ld}</script>'''
write('index.html', page('index.html', f'School furniture in Pretoria | Desks, chairs and tables | Siya’s',
      'School furniture manufacturer in Pretoria West. School desks, polyshell chairs and classroom tables for Grade R to Grade 12, delivered across South Africa.', home, 'index.html'))

# ---------- catalogue
catbtns = f'<li><button type="button" data-cat="all" aria-pressed="true"><span>All products</span><span class="n">{len(PRODS)}</span></button></li>' + ''.join(
    f'<li><button type="button" data-cat="{k}" aria-pressed="false"><span>{l}</span><span class="n">{sum(1 for p in PRODS if p[2] == k)}</span></button></li>' for k, l in CATS)
cards = ''.join(pcard(p, i, True) for i, p in enumerate(PRODS))
CAT_LD = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'School furniture catalogue', 'itemListElement': [
    {'@type': 'ListItem', 'position': i + 1, 'url': SITE_URL + '/' + purl(p[0]), 'name': p[1]} for i, p in enumerate(PRODS)]}
cat = f'''<div class="wrap" style="padding-top:48px;padding-bottom:96px">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">Catalogue</span></nav>
<div class="sechead" style="margin-top:16px;margin-bottom:40px"><div class="stack-12"><h1 class="heading-2 grad">School furniture</h1><p class="lead" style="font-size:16px;line-height:24px">Add items to your order list, then send it to us on WhatsApp for a quote. Nothing is paid on this website.</p></div>
<button type="button" class="btn btn-primary" data-open-list>Order list · <span data-count>0</span> items</button></div>
<div class="shop">
<aside class="stack-24" aria-label="Categories"><div class="stack-8"><p class="eyebrow" style="color:var(--muted)">Categories</p><ul class="cats">{catbtns}</ul></div>
<div class="panel stack-8"><h2 class="title-3" style="font-weight:600">Need help choosing?</h2><p class="body-6 muted">Tell us your grades and learner numbers and we'll put the list together for you.</p><a class="link btn-sm" href="{wa('Hello Siya’s School Furniture, please help me choose furniture. Grades: , Learners per class: ')}" target="_blank" rel="noopener">{WAI} Ask on WhatsApp</a></div></aside>
<section aria-label="Products">
<div class="tools"><label for="search" class="skip" style="position:absolute;left:-9999px">Search products</label><input type="search" id="search" class="input" placeholder="Search desks, chairs, tables" autocomplete="off">
<span id="shown" class="caption-2 muted" aria-live="polite">{len(PRODS)} products</span>
<label for="sort" style="position:absolute;left:-9999px">Sort products</label><select id="sort" class="select"><option value="featured">Sort: Featured</option><option value="name">Sort: Name</option><option value="code">Sort: Product code</option></select></div>
<div class="grid grid-3" id="products">{cards}</div>
<div class="empty" id="noresults" hidden><p class="title-3" style="color:var(--ink)">No products match your search</p><p class="body-6" style="margin-top:8px">Try another word, or ask us on WhatsApp. We also make to order.</p><button type="button" class="btn btn-secondary btn-sm" id="clearsearch" style="margin-top:16px">Clear search</button></div>
</section></div></div>'''
write('catalogue.html', page('catalogue.html', f'School furniture catalogue: desks, chairs and tables | Siya’s',
      'Browse school desks, combination desks, polyshell chairs, classroom tables and preschool furniture made in Pretoria. Send your list on WhatsApp for a quote.', cat, 'catalogue.html', ld=[CAT_LD]))

# ---------- product pages
for p in PRODS:
    code, n, k, gr, d, im = p
    rel = [q for q in PRODS if q[2] == k and q[0] != code][:2]
    rel += [q for q in PRODS if q not in rel and q[0] != code and q[2] != k][:4 - len(rel)]
    relh = ''.join(f'''<a href="{purl(q[0])}" class="card reveal" style="text-decoration:none"><div class="ph"><img src="{IMG[q[5]]}" alt="{e(q[1])}" loading="lazy" width="800" height="600"></div>
<div class="body" style="gap:4px"><span class="caption-4 muted">{q[0]} · {q[3]}</span><span class="title-3" style="font-weight:600">{e(q[1])}</span></div></a>''' for q in rel)
    ex = EXTRA.get(code, {})
    gallery = [(IMG[im], n)] + [(IMG[g], n + ', another view') for g in ex.get('gallery', [])]
    cols = ex.get('colours', [])
    colh = ''
    if len(cols) > 1:
        cimg = {c: IMG[k] for c, k in ex.get('colour_imgs', {}).items()}
        first = next((c for c in cols if cimg.get(c) == IMG[im]), cols[0])
        colh = '<fieldset class="pills swatches" id="pcolour"><legend class="legend" style="margin-bottom:8px">Colour</legend>' + ''.join(
            f'<label><input type="radio" name="pcol" value="{e(c)}"' + (f' data-img="{cimg[c]}"' if c in cimg else '') + (' checked' if c == first else '')
            + f'><span style="--c:{COLOUR_HEX[c]}"' + (' data-light' if c in LIGHT else '') + f'><i class="dot" aria-hidden="true"></i>{e(c)}</span></label>' for c in cols) + '</fieldset>'
    extra_rows = ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in ex.items() if k not in ('colours', 'gallery', 'colour_imgs'))
    if cols: extra_rows += f'<tr><th scope="row">Colours</th><td>{", ".join(cols)}</td></tr>'
    thumbs = ''.join(f'<button type="button" data-src="{s}" data-alt="{e(a)}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Show photo {i + 1}"><img src="{s}" alt="{e(a)}" loading="lazy"></button>' for i, (s, a) in enumerate(gallery))
    body = f'''<div class="wrap" style="padding-top:48px;padding-bottom:96px">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="catalogue.html">Catalogue</a><span aria-hidden="true">/</span><a href="catalogue.html?cat={k}">{CATNAME[k]}</a><span aria-hidden="true">/</span><span aria-current="page">{e(n)}</span></nav>
<div class="pd" style="margin-top:24px">
<div class="gallery"><div class="main"><img src="{IMG[im]}" alt="{e(n)}" width="800" height="600"></div><div class="thumbs">{thumbs}</div></div>
<div class="stack-24">
<div class="stack-12"><div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center"><span class="gradebadge">Good for {gr}</span><span class="caption-4 muted">{code} · {CATNAME[k]}</span></div><h1 class="heading-3 grad">{e(n)}</h1><p class="muted">{e(d)}</p></div>
{colh}
<div class="stack-8"><span class="legend">Quantity</span><div class="classbtns" role="group" aria-label="Quick class sizes"><button type="button" data-class="30">Class of 30</button><button type="button" data-class="40">Class of 40</button><button type="button" data-class="120">Whole grade, 120</button></div><div class="addrow"><div class="qty"><button type="button" data-pstep="-1" aria-label="Fewer">−</button><input id="pqty" type="number" min="1" inputmode="numeric" value="30" aria-label="Quantity"><button type="button" data-pstep="1" aria-label="More">+</button></div></div></div>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a id="pwa" class="btn btn-primary" data-code="{code}" data-name="{e(n)}" href="{wa(f'Hello Siya’s School Furniture, I would like a quote for 30 x {n} ({code}).')}" target="_blank" rel="noopener">{WAI} Order on WhatsApp</a>
<button type="button" class="btn btn-secondary" data-addcode="{code}" data-qty-from="#pqty" data-open-after>Add to order list</button></div>
<div class="perks"><div><strong style="font-weight:600">Nationwide delivery</strong><br><span class="muted">Quoted with your order</span></div><div><strong style="font-weight:600">Collect in Pretoria</strong><br><span class="muted">{HOURS}</span></div></div>
<div class="stack-8"><h2 class="title-3" style="font-weight:600">Specifications</h2>
<table class="specs"><tbody>
<tr><th scope="row">Product code</th><td>{code}</td></tr>
<tr><th scope="row">Grades</th><td>{gr}</td></tr>
{extra_rows}
<tr><th scope="row">Delivery</th><td>Nationwide, or collect in Pretoria</td></tr>
</tbody></table></div>
</div></div>
<section class="stack-24" style="margin-top:96px"><h2 class="heading-5">Often ordered with</h2><div class="grid grid-4">{relh}</div></section>
</div>'''
    _d = f'{n} for {gr}. {d}'
    while len(_d) > 120 and _d.count('. ') > 1:
        _d = _d[:_d.rstrip('.').rfind('. ') + 1]
    _d += ' Made in Pretoria, delivered nationwide.'
    _bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Catalogue', 'item': SITE_URL + '/catalogue.html'},
        {'@type': 'ListItem', 'position': 3, 'name': n, 'item': SITE_URL + '/' + purl(code)}]}
    write(purl(code), page(purl(code), f'{n} | School furniture Pretoria | Siya’s', _d, body, 'catalogue.html', image=IMG[im], ld=[_bc]))

# ---------- book and contact
times = ''.join(f'<option>{h:02d}:00</option>' for h in range(8, 20))
book = f'''<div class="wrap" style="padding-top:64px;padding-bottom:96px">
<div class="split" style="align-items:start">
<div class="stack-24"><h1 class="heading-2 grad">Book a visit</h1><p class="lead">Arrange a collection, a showroom visit to see the furniture in person, or a call to quote for your school. We confirm every booking on WhatsApp.</p>
<img class="logo-panel" src="assets/img/logo-large.webp" alt="Siya’s School Furniture logo" loading="lazy" width="600" height="600"></div>
<form id="bookform" class="panel stack-24" novalidate style="padding:32px">
<fieldset class="pills"><legend class="legend" style="margin-bottom:8px">Type of booking</legend>
<label><input type="radio" name="b-type" value="Collection"><span>Collection</span></label>
<label><input type="radio" name="b-type" value="Showroom visit" checked><span>Showroom visit</span></label>
<label><input type="radio" name="b-type" value="Quote call"><span>Quote call</span></label></fieldset>
<div class="form-grid">
<div class="field"><label for="b-date">Day</label><input class="input" type="date" id="b-date" aria-describedby="b-date-err"><span class="error" id="b-date-err" aria-live="polite"></span></div>
<div class="field"><label for="b-time">Time</label><select class="select" id="b-time" aria-describedby="b-time-err"><option value="">Choose a time</option>{times}</select><span class="error" id="b-time-err" aria-live="polite"></span></div>
<div class="field"><label for="b-name">Your name</label><input class="input" id="b-name" autocomplete="name" aria-describedby="b-name-err"><span class="error" id="b-name-err" aria-live="polite"></span></div>
<div class="field"><label for="b-school">School or organisation</label><input class="input" id="b-school" autocomplete="organization" aria-describedby="b-school-err"><span class="error" id="b-school-err" aria-live="polite"></span></div>
</div>
<div class="field"><label for="b-notes">Notes (optional)</label><textarea class="input" id="b-notes" rows="3" placeholder="What would you like to see or discuss?"></textarea></div>
<div class="summary"><p class="caption-4 muted" style="text-transform:uppercase;letter-spacing:0.08em">Your booking</p><p class="title-3" id="b-summary" aria-live="polite" style="margin-top:4px">Showroom visit</p></div>
<button class="btn btn-primary btn-block" type="submit">{WAI} Request booking on WhatsApp</button>
<p class="caption-2 muted">Open weekdays, 8am to 8pm. Collection can be arranged.</p>
</form>
</div></div>
<section id="contact" class="section soft"><div class="wrap grid grid-4 contactgrid" style="align-items:start">
<div class="stack-8"><h2 class="heading-3">Contact</h2><p class="body-6 muted">Delivery across South Africa. Collection in Pretoria by arrangement.</p></div>
<div class="stack-8"><p class="eyebrow" style="color:var(--muted)">Phone and WhatsApp</p><a class="heading-6" href="tel:{PHONE_TEL}" style="text-decoration:none">{PHONE_DISPLAY}</a></div>
<div class="stack-8"><p class="eyebrow" style="color:var(--muted)">Email</p><a class="body-6" href="mailto:{EMAIL}" style="word-break:break-all">{EMAIL}</a></div>
<div class="stack-8"><p class="eyebrow" style="color:var(--muted)">Workshop</p><p class="body-6">{ADDRESS}</p><p class="body-6 muted">{HOURS}</p><a class="link btn-sm" href="https://www.google.com/maps/search/?api=1&amp;query={up.quote(ADDRESS)}" target="_blank" rel="noopener">Get directions {ARROW}</a></div>
</div></section>'''
write('book.html', page('book.html', f'Contact and visits | Siya’s School Furniture, Pretoria West',
      'Book a collection, showroom visit or quote call with Siya’s School Furniture in Pretoria West. Phone and WhatsApp 081 704 2312.', book, 'book.html'))

# ---------- privacy (placeholder) and 404
priv = f'''<div class="wrap stack-24" style="padding-top:64px;padding-bottom:96px;max-width:760px">
<h1 class="heading-2 grad">Privacy policy</h1>
<p>Siya’s School Furniture respects your privacy and follows the Protection of Personal Information Act (POPIA).</p>
<h2 class="heading-6">What we collect</h2>
<p>Only what you choose to send us on WhatsApp, by phone or by email: your name, school or organisation, town, contact number and the furniture you want.</p>
<h2 class="heading-6">Why we use it</h2>
<p>To reply to you, prepare your quote, arrange delivery or collection, and follow up on your order. We do not sell your information or use it for anything else.</p>
<h2 class="heading-6">Your rights</h2>
<p>You can ask us what information we hold about you, ask us to correct it, or ask us to delete it at any time.</p>
<p>This website does not take payments and does not store your details on a server. Your order list is kept only in your own browser. When you send an order or booking, it opens WhatsApp with a message that you choose to send to us.</p>
<p>Questions about your information: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>'''
write('privacy.html', page('privacy.html', f'Privacy policy | {SITE}', f'How {SITE} handles your information.', priv))
nf = f'''<div class="wrap center"><div class="stack-24" style="padding:96px 0"><p class="eyebrow">Page not found</p><h1 class="heading-1 grad">This page has<br>moved or never existed.</h1>
<p class="lead">The link may be old. Try the catalogue, or ask us on WhatsApp.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-primary" href="catalogue.html">Browse the catalogue</a><a class="btn btn-secondary" href="index.html">Back to home</a></div></div></div>'''
write('404.html', page('404.html', f'Page not found | {SITE}', 'This page could not be found.', nf, drawer=False).replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/'))

# ---------- icons, manifest, sitemap, robots
from PIL import Image
_logo = Image.open(OUT / 'assets/img/logo-large.webp').convert('RGBA')
_logo.save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
for _n in (192, 512):
    _logo.resize((_n, _n), Image.LANCZOS).save(OUT / f'assets/img/icon-{_n}.png')
write('site.webmanifest', json.dumps({'name': SITE, 'short_name': 'Siya’s', 'start_url': '/', 'display': 'standalone',
    'background_color': '#FFFFFF', 'theme_color': '#2F5D57',
    'icons': [{'src': f'/assets/img/icon-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png'} for n in (192, 512)]}, ensure_ascii=False, indent=1))
import datetime
_today = datetime.date.today().isoformat()
_pages = ['index.html', 'catalogue.html', 'book.html', 'privacy.html'] + sorted(p.name for p in OUT.glob('product-ssf-*.html'))
_urls = ''.join(f'<url><loc>{SITE_URL}/{"" if p == "index.html" else p}</loc><lastmod>{_today}</lastmod></url>\n' for p in _pages)
write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{_urls}</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
INDEXNOW_KEY = 'e9293b56c7d4ba65eb4d6b30ca609d96'
write(INDEXNOW_KEY + '.txt', INDEXNOW_KEY)
print('built', len(list(OUT.glob('*.html'))), 'pages')
