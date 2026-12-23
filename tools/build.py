"""Builds every page of guaranteedautoxpress.com from tools/content.py.   python tools/build.py
Pages are plain HTML in this folder (GitHub Pages serves them). Edit content.py or this file, never the built pages."""
import hashlib, json, re, sys
from datetime import date
from html import escape as e
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from content import *

ROOT = Path(__file__).parent.parent
URL, TEL, PHONE = "https://guaranteedautoxpress.com", "tel:+18172468710", "817-246-8710"
SHOP = "ec07eab3-29d2-4644-bb6d-750f519b4053"
BOOK = f"https://booking.tekmetric.com/?shop={SHOP}"
CID = "https://www.google.com/maps?cid=15165557832638229674"
DIR = "https://www.google.com/maps/dir/?api=1&amp;destination=Guaranteed+Auto+Xpress,+8110+White+Settlement+Rd,+White+Settlement,+TX+76108"
TODAY = date.today().isoformat()
CSSV = hashlib.md5((ROOT / 'style.css').read_bytes()).hexdigest()[:8]  # new address whenever the look changes

BIZ = {"@type": "AutoRepair", "@id": URL + "/#shop", "name": "Guaranteed Auto Xpress", "alternateName": ["GAX", "Guaranteed Auto Express"], "url": URL + "/",
 "telephone": "+1-817-246-8710", "image": [URL + "/img/share.jpg", URL + "/logo.png"], "logo": URL + "/logo.png",
 "address": {"@type": "PostalAddress", "streetAddress": "8110 White Settlement Rd", "addressLocality": "White Settlement", "addressRegion": "TX", "postalCode": "76108", "addressCountry": "US"},
 "geo": {"@type": "GeoCoordinates", "latitude": 32.7601457, "longitude": -97.4568565}, "hasMap": CID, "sameAs": [CID],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:30"}],
 "paymentAccepted": "Credit card, debit card, contactless", "areaServed": ["White Settlement", "Fort Worth", "Benbrook", "Azle", "Saginaw", "Watauga", "Haltom City", "Forest Hill", "Crowley"],
 "potentialAction": {"@type": "ReserveAction", "target": BOOK, "name": "Book an appointment"},
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Auto repair services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": v[0], "url": f"{URL}/{k}/"}} for k, v in S.items()]}}

def book(cls="solid", text="Book appointment"): return f'<a class="btn {cls}" data-book href="{BOOK}">{text}</a>'
def call(cls="gold", text=f"Call {PHONE}"): return f'<a class="btn {cls}" href="{TEL}">{text}</a>'
def faqs(items): return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)
def faq_ld(items): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
def quotes(topic=None, n=None):
    q = [x for x in QUOTES if topic is None or topic in x[2].split()][:n]
    return "".join(f'<blockquote class="quote"><p>{e(t, False)}</p><footer>{e(w)}, Google review</footer></blockquote>' for t, w, _ in q)
def cards(skip=None): return "".join(f'<a class="card" href="/{k}/"><h3>{e(v[0])}</h3><p>{e(v[1])}</p><span class="go">Learn more &rarr;</span></a>' for k, v in S.items() if k != skip)
HOURS = '<table class="hours"><tr><td>Monday to Friday</td><td>8:00 AM to 5:30 PM</td></tr><tr><td>Saturday and Sunday</td><td>Closed</td></tr></table>'
MAP = '<iframe class="map" title="Map to Guaranteed Auto Xpress" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Guaranteed+Auto+Xpress,+8110+White+Settlement+Rd,+White+Settlement,+TX+76108&amp;output=embed"></iframe>'
FINAL = f'<section class="final"><div class="wrap"><h2>Let\'s get it fixed</h2><p>Tell us what it\'s doing. We\'ll tell you what it likely needs and when we can get you in.</p><div class="btns">{book("dark")}{call()}</div></div></section>'
NAV = [("Services", "/services/"), ("Reviews", "/reviews/"), ("About", "/about/"), ("Areas", "/service-areas/"), ("Contact", "/contact/")]

def page(path, title, desc, body, graph, preload="", index=True):
    assert len(title) <= 66, (len(title), title); assert 70 <= len(desc) <= 165, (len(desc), desc)
    canon = f"{URL}/{path}"
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == "/" + path else ""}>{t}</a>' for t, u in NAV)
    top4 = list(S.items())
    foot = lambda items: "".join(f'<a href="/{k}/">{e(v[0])}</a>' for k, v in items)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">{"" if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="Guaranteed Auto Xpress">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}/img/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#111111">
{preload}<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700&amp;family=Archivo+Black&amp;family=Kaushan+Script&amp;display=swap">
<link rel="stylesheet" href="/style.css?v={CSSV}">
<link rel="icon" href="/favicon.png" type="image/png">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><span class="hide">2-year / 24,000-mile warranty</span><a href="{DIR}" target="_blank" rel="noopener">8110 White Settlement Rd &middot; Mon&ndash;Fri 8:00&ndash;5:30</a></div></div>
<header><div class="wrap">
<a class="logo" href="/"><img src="/logo-header.webp" width="360" height="248" alt="Guaranteed Auto Xpress home"></a>
<nav aria-label="Main">{nav}</nav>
<div class="ctas">{book()}{call(text=PHONE)}</div>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div><b>Guaranteed Auto Xpress</b>8110 White Settlement Rd<br>White Settlement, TX 76108<a href="{TEL}">{PHONE}</a>Mon&ndash;Fri 8:00 AM&ndash;5:30 PM<br><br>&copy; {date.today().year} Guaranteed Auto Xpress</div>
<div><b>Services</b>{foot(top4[:6])}</div><div><b>&nbsp;</b>{foot(top4[6:])}</div>
<div><b>The shop</b>{"".join(f'<a href="{u}">{t}</a>' for t, u in NAV)}<a href="{DIR}" target="_blank" rel="noopener">Directions</a></div>
</div></footer>
<div class="mobile-bar"><a href="{TEL}">Call</a><a class="book" data-book href="{BOOK}">Book appointment</a></div>
<script src="/site.js" defer></script>
</body>
</html>
'''
    f = ROOT / path / "index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html, encoding="utf8", newline="\n")
    if index: PAGES.append(canon)
PAGES = []
def crumbs(*c):
    c = [("Home", "/")] + list(c)
    html = '<div class="crumbs">' + " / ".join(f'<a href="{u}">{t}</a>' if i < len(c) - 1 else t for i, (t, u) in enumerate(c)) + "</div>"
    return html, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": URL + u} for i, (t, u) in enumerate(c)]}
def head(cr, h1, intro): return f'<div class="page"><div class="wrap">{cr}<h1>{e(h1)}</h1><p>{e(intro)}</p><div class="btns">{book()}{call()}</div></div></div>'

# ---- home
home = f'''<div class="hero"><div class="hero-in">
<div class="hero-text"><div class="script">Guaranteed</div><h1>Auto repair in <em>White Settlement, TX</em></h1>
<p class="sub">Straight answers, a price before we start, and a {W} warranty on our work. Cars and trucks, import and domestic.</p>
<div class="btns">{book()}{call()}</div>
<a class="stars" href="{CID}" target="_blank" rel="noopener"><b aria-hidden="true">★★★★★</b><span>{RATING} from {REVIEWS} Google reviews</span></a></div>
<div class="hero-pic"><img src="/img/sign-1200.webp" srcset="/img/sign-700.webp 700w, /img/sign-1200.webp 1200w" sizes="(max-width:900px) 100vw, 50vw" width="1200" height="998" fetchpriority="high" alt="The Guaranteed Auto Xpress shop and yellow sign at 8110 White Settlement Rd"></div>
</div></div>
<div class="proof"><div class="wrap"><div><div><strong>{RATING} stars</strong>{REVIEWS} Google reviews</div></div><div><div><strong>25+ years</strong>fixing cars in White Settlement</div></div><div><div><strong>2 yr / 24k</strong>mile warranty, parts and labor</div></div><div><div><strong>ASE certified</strong>mechanics on duty</div></div></div></div>
<section id="services"><div class="wrap"><h2>What's it doing?</h2><p class="lead">Pick the closest match. If you're not sure, call and describe it. We'll tell you honestly what it likely needs.</p><div class="grid">{cards()}</div></div></section>
<section class="cream"><div class="wrap board-row"><div><h2>You'll know us by the sign</h2><p class="lead" style="margin-bottom:18px">The repairs are serious. The letter board out front isn't.</p><p>We're a neighborhood shop. We find the problem, explain it in plain words and give you the price. You approve it before we turn a wrench, and if something changes, we call you first.</p><p style="margin-top:22px"><a class="btn dark" href="/about/">Meet the shop</a></p></div>
<div class="board"><div class="board-top"><i>Guaranteed</i>AUTO XPRESS</div><div class="board-msg" id="board">Best place<br>to take a leak!</div></div></div></section>
<section class="night" id="reviews"><div class="wrap"><h2>Neighbors talk</h2><p class="lead">{RATING} stars across {REVIEWS} Google reviews. Here are a few, in their words.</p><div class="quotes">{quotes("home")}</div><div class="btns"><a class="btn gold" href="/reviews/">Read more reviews</a></div></div></section>
<section id="why"><div class="wrap"><h2>How it works</h2><p class="lead">No mystery, no pressure.</p><ol class="steps"><li><h3>Book or call</h3><p>Book online any time, or call us during shop hours.</p></li><li><h3>We find the cause</h3><p>We test first, so you don't pay for parts you didn't need.</p></li><li><h3>You approve the price</h3><p>You get an estimate and your options. Nothing happens without your OK.</p></li><li><h3>We fix it and back it</h3><p>Covered for 2 years or 24,000 miles, whichever comes first.</p></li></ol></div></section>
<section class="cream"><div class="wrap"><h2>Good questions</h2>{faqs(HOME_FAQ)}</div></section>
<section id="visit"><div class="wrap two"><div><h2>Come see us</h2><p><strong>8110 White Settlement Rd</strong><br>White Settlement, TX 76108</p>{HOURS}<p style="margin-bottom:20px">Serving White Settlement, west Fort Worth, Benbrook, Azle and <a href="/service-areas/">nearby areas</a>.</p><div class="btns"><a class="btn dark" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div></div>{MAP}</div></section>
{FINAL}'''
page("", "Auto Repair in White Settlement, TX | Guaranteed Auto Xpress", f"Honest auto repair in White Settlement, TX. {RATING} stars from {REVIEWS} Google reviews and a 2-year / 24,000-mile warranty. Book online or call {PHONE}.", home,
     [BIZ, {"@type": "WebSite", "@id": URL + "/#site", "url": URL + "/", "name": "Guaranteed Auto Xpress", "publisher": {"@id": URL + "/#shop"}}, faq_ld(HOME_FAQ)],
     '<link rel="preload" as="image" href="/img/sign-1200.webp" imagesrcset="/img/sign-700.webp 700w, /img/sign-1200.webp 1200w" imagesizes="(max-width:900px) 100vw, 50vw">\n')

# ---- services
for slug, (name, line, title, desc, h1, intro, topic, secs, qa) in S.items():
    cr, crld = crumbs(("Services", "/services/"), (e(name), f"/{slug}/"))
    art = "".join(f"<h2>{e(h)}</h2>" + ("<ul>" + "".join(f"<li>{e(x)}</li>" for x in b) + "</ul>" if isinstance(b, list) else f"<p>{e(b)}</p>") for h, b in secs)
    body = head(cr, h1, intro) + f'''<section><div class="wrap article"><div>{art}
<h2>What it costs</h2><p>It depends on the vehicle and what we find, so we won't throw out a number that changes later. You get an estimate first, and nothing is done without your OK.</p>
<h2>Common questions</h2>{faqs(qa)}</div>
<aside class="side"><h2>Backed for 2 years</h2><p>Parts and labor are covered for 2 years or 24,000 miles, whichever comes first, unless your invoice says otherwise. Used and customer-supplied parts aren't covered.</p><p><strong>{RATING} stars</strong> from {REVIEWS} Google reviews</p>{book()}{call("dark")}</aside></div></section>
<section class="night"><div class="wrap"><h2>From our customers</h2><div class="quotes" style="columns:{min(3, len([q for q in QUOTES if topic in q[2].split()]))} 280px">{quotes(topic, 3)}</div></div></section>
<section class="cream"><div class="wrap"><h2>More we can fix</h2><div class="grid">{cards(slug)}</div></div></section>{FINAL}'''
    page(slug + "/", title, desc, body, [{"@type": "Service", "name": h1, "serviceType": name, "description": desc, "url": f"{URL}/{slug}/", "provider": {"@id": URL + "/#shop"}, "areaServed": BIZ["areaServed"]}, BIZ, crld, faq_ld(qa)])

cr, crld = crumbs(("Services", "/services/"))
page("services/", "Auto Repair Services in White Settlement, TX | GAX", f"AC, brakes, check engine, engine, transmission, oil changes, emissions and more at one shop in White Settlement, TX. 2-year warranty. Call {PHONE}.",
     head(cr, "Auto repair services", "One shop for the whole car. Pick what you need, or call and tell us what it's doing.") + f'<section><div class="wrap"><div class="grid">{cards()}</div></div></section>{FINAL}', [BIZ, crld])
cr, crld = crumbs(("Reviews", "/reviews/"))
page("reviews/", "Reviews | Guaranteed Auto Xpress, White Settlement, TX", f"{RATING} stars from {REVIEWS} Google reviews. Read what White Settlement and Fort Worth drivers say about Guaranteed Auto Xpress, in their own words.",
     head(cr, "What our customers say", f"{RATING} stars from {REVIEWS} Google reviews as of December 2026. These are real excerpts. Read all of them on Google.") + f'<section class="light"><div class="wrap"><div class="quotes">{quotes()}</div><div class="btns"><a class="btn dark" href="{CID}" target="_blank" rel="noopener">See every review on Google</a></div></div></section>{FINAL}', [BIZ, crld])
cr, crld = crumbs(("About", "/about/"))
page("about/", "About Our White Settlement Auto Repair Shop | GAX", "A family-run auto repair shop at 8110 White Settlement Rd. ASE certified mechanics, 25+ years in business and a 2-year / 24,000-mile warranty.",
     head(cr, "Your neighborhood shop on White Settlement Rd", "Family-run, and run by experienced master technicians, so the people making the call know what's under the hood.") + f'''<section><div class="wrap two"><img src="/img/front-1200.webp" srcset="/img/front-700.webp 700w, /img/front-1200.webp 1200w" sizes="(max-width:900px) 100vw, 550px" width="1200" height="682" loading="lazy" alt="Front of Guaranteed Auto Xpress with its official vehicle inspection station sign">
<div><h2>The name is the promise</h2><p>Guaranteed Auto Xpress has been in business for more than 25 years. Some customers have been coming in for 20 of them. Today it's run by owners Levi and Jason.</p><p style="margin-top:14px">Our standard warranty is 2 years or 24,000 miles, whichever comes first, on parts and labor unless your invoice says otherwise. It doesn't cover used parts or parts you bring us.</p></div></div></section>
<section class="cream"><div class="wrap"><h2>What you can expect</h2><ol class="steps"><li><h3>A real diagnosis</h3><p>We test before we replace parts.</p></li><li><h3>A price first</h3><p>You approve the estimate before work starts.</p></li><li><h3>A phone call</h3><p>If anything changes, we need your OK before we go further.</p></li><li><h3>A decent wait</h3><p>TV, cold drinks and Blue Bell. Wheelchair accessible throughout.</p></li></ol></div></section>
<section class="night"><div class="wrap"><h2>Longtime customers</h2><div class="quotes">{quotes("about")}{quotes("engine", 1)}{quotes("brakes", 1)}</div></div></section>{FINAL}''', [BIZ, crld])
cr, crld = crumbs(("Service areas", "/service-areas/"))
page("service-areas/", "Auto Repair Near West Fort Worth, Benbrook & Azle, TX | GAX", f"Auto repair for White Settlement, west Fort Worth, NAS JRB, Lockheed Martin, Benbrook, Azle, Saginaw and Watauga. Easy to reach off Loop 820. {PHONE}.",
     head(cr, "Auto repair for White Settlement and west Fort Worth", "One shop, easy to reach from Loop 820 and I-30.") + f'<section><div class="wrap two"><div>' + "".join(f"<h3>{e(a)}</h3><p style='margin-bottom:18px'>{e(d)}</p>" for a, d in AREAS) + f'</div>{MAP}</div></section>{FINAL}', [BIZ, crld])
cr, crld = crumbs(("Contact", "/contact/"))
page("contact/", "Contact & Hours | Guaranteed Auto Xpress, White Settlement", f"Call {PHONE}, book online or stop by 8110 White Settlement Rd, White Settlement, TX 76108. Open Monday to Friday, 8:00 AM to 5:30 PM.",
     head(cr, "Call, book or come by", "Online booking is open around the clock. We answer the phone during shop hours.") + f'<section><div class="wrap two"><div><h2>Hours and address</h2><p><strong>8110 White Settlement Rd</strong><br>White Settlement, TX 76108<br><a href="{TEL}"><strong>{PHONE}</strong></a></p>{HOURS}<p style="margin-bottom:20px">On-site parking. Wheelchair accessible parking, entrance, seating and restroom. We take credit, debit and contactless payments.</p><a class="btn dark" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div>{MAP}</div></section>', [BIZ, crld])

# ---- old site addresses -> closest new page (first match wins)
RULES = [("emission|smog|inspection", "emissions-inspection"), (r"\bac\b|air-?con|freon|cooling_ac|evaporator|condenser|compressor|expansion", "ac-repair"), ("brake", "brake-repair"), ("transmission|drivetrain", "transmission-repair"),
 ("electric|electronic|ignition", "electrical-repair"), ("engine|fuel|enginework", "engine-repair"), ("4x4|heavy-duty|fleet", "truck-4x4-repair"), ("undercar|suspension|frontend", "suspension-steering"), ("hoses", "cooling-system"),
 ("oil|lube|maintenance|preventive", "oil-change"), ("acura|honda|hyundai|isuzu|kia|mazda|mitsubishi|nissan|scion|subaru|suzuki|toyota|volkswagen|volvo|saab|import|asian", "import-repair"),
 ("testimonial", "reviews"), ("meet-the-team|ethics|guarantee|slideshow|customer-service", "about"), ("azle|benbrook|crowley|forest-hill|fort-worth|haltom|saginaw|watauga", "service-areas"), ("location|towing|roadside|broken-car", "contact")]
def target(n):
    n = n.lower().replace("guaranteed-auto-xpress", "gax").replace("white-settlement", "").replace("_", "-")
    return next((t for rx, t in RULES if re.search(rx, n)), "services")
moved = {n: target(n) for n in (ROOT / "tools/old-urls.txt").read_text().split() if n != "index.html"}
for n, t in moved.items():
    u = f"{URL}/{t}/"
    (ROOT / n).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | Guaranteed Auto Xpress</title><meta http-equiv="refresh" content="0; url={u}"><link rel="canonical" href="{u}"></head><body><a href="{u}">This page moved</a></body></html>\n', encoding="utf8", newline="\n")
short = {k: v for k, v in moved.items()}
page("404-build/", "Page Not Found | Guaranteed Auto Xpress", f"That page has moved. Find a service, book an appointment or call Guaranteed Auto Xpress in White Settlement at {PHONE}.",
     f'<div class="page"><div class="wrap"><h1>That page took a wrong turn</h1><p>Our site is new. Pick a service below, or call us.</p><div class="btns">{book()}{call()}</div></div></div><section><div class="wrap"><div class="grid">{cards()}</div></div></section><script>var m={json.dumps(short, separators=(",", ":"))},k=decodeURIComponent(location.pathname.slice(1)).replace(/ /g,"-").replace(/\\.php$/,".html");if(m[k])location.replace("/"+m[k]+"/");else if(/appointment|repair-shop\\.html/.test(k))location.replace("/contact/")</script>', [BIZ], index=False)
nf = ROOT / "404-build/index.html"; (ROOT / "404.html").write_text(nf.read_text(encoding="utf8").replace(f'<link rel="canonical" href="{URL}/404-build/">', ""), encoding="utf8", newline="\n"); nf.unlink(); nf.parent.rmdir()
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in PAGES) + "</urlset>\n", encoding="utf8", newline="\n")
print(len(PAGES), "pages,", len(moved), "old addresses forwarded")
