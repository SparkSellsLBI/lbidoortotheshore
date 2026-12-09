"""Builds lbidoortotheshore.com as static pages for GitHub Pages.
Run from the repo root:  python3 -I _build/build.py
"""
import json, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-04"
pages_built = []
# Test address on github.io serves the site under /lbidoortotheshore. On DNS move day set BASE = "".
BASE_FILE = os.path.join(ROOT, "_build", "base.txt")
BASE = open(BASE_FILE).read().strip() if os.path.exists(BASE_FILE) else ""

def based(doc):
    if not BASE: return doc
    for a in ('href="/', 'src="/', "url('/", 'content="0; url=/'):
        doc = doc.replace(a, a[:-1] + BASE + "/")
    return doc

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Playfair+Display:ital@0;1&display=swap" rel="stylesheet">'

def asset(name):
    """Local copy in assets/img if it exists, otherwise the old site's address."""
    if os.path.exists(os.path.join(ROOT, "assets", "img", name)):
        return "/assets/img/" + name
    return REMOTE[name]

EXT = 'target="_blank" rel="noopener"'
# Side menu, laid out like the original: (label, link) or (label, [(label, link), ...])
MENU = [("Home", "/"),
        ("About", [("Meet Michael", "/about/"), ("Testimonials", "/testimonials/")]),
        ("Properties", [("Active listings", "/active-listings/"), ("Past sales", "/past-sales/"), ("Search LBI listings", SEARCH_URL)]),
        ("Sell", [("Home valuation", "/home-valuation/"), ("Seller's guide", "/sellers-guide/")]),
        ("Buy", [("Start your search", SEARCH_URL), ("Buyer's guide", "/buyers-guide/")]),
        ("Building on LBI", [("Height and coverage by town", "/building-on-lbi/"), ("LBI FAQ", "/faq/")]),
        ("Let's schedule a chat", CALENDLY),
        ("Explore beach towns", "/neighborhoods/"),
        ("Contact", "/contact/")]

def link(u, t):
    return f'<a href="{u}"{" " + EXT if u.startswith("http") else ""}>{t}</a>'

def menu_html():
    out = ""
    for label, target in MENU:
        if isinstance(target, list):
            out += f'<details><summary>{label}</summary>{"".join(link(u, t) for t, u in target)}</details>'
        else:
            out += link(target, label)
    return out

ICONS = {
    "Facebook": '<path d="M14 8V6c0-.9.6-1.1 1-1.1h2.6V1h-3.6C10 1 9.2 3.9 9.2 5.8V8H7v4h2.2v11H14V12h3.2l.4-4z"/>',
    "Instagram": '<path d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zM12 7a5 5 0 100 10 5 5 0 000-10zm0 8.2a3.2 3.2 0 110-6.4 3.2 3.2 0 010 6.4zm5.2-9.6a1.2 1.2 0 100 2.4 1.2 1.2 0 000-2.4z"/>',
    "LinkedIn": '<path d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
    "Zillow": '<path d="M12 2 2 9.5V22h20V9.5zm4.5 15h-9l5-6.2H8V9h8.5l-5 6.2h5z"/>',
}

SCRIPT = '''<script>
(function(){var b=document.body,h=document.querySelector('.bar');
function s(){b.classList.toggle('scrolled',window.scrollY>40)}s();window.addEventListener('scroll',s,{passive:true});
document.querySelectorAll('[data-menu]').forEach(function(e){e.addEventListener('click',function(){b.classList.toggle('open')})});
document.addEventListener('keydown',function(e){if(e.key==='Escape')b.classList.remove('open')});
var f=document.querySelector('.vform');if(f)f.addEventListener('submit',function(e){e.preventDefault();
var a=f.querySelector('input').value.trim();location.href='sms:%s?&body='+encodeURIComponent("Hi Michael, what's my home worth? "+a)});
})();</script>'''

AGENT_LD = {
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    "@id": SITE + "/#agent",
    "name": "Michael Spark, LBI Door to the Shore",
    "url": SITE + "/",
    "image": SITE + "/assets/img/michael-spark.jpg",
    "logo": SITE + "/assets/img/logo-square.jpg",
    "telephone": PHONE,
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": ADDRESS["street"], "addressLocality": ADDRESS["city"],
                "addressRegion": ADDRESS["state"], "postalCode": ADDRESS["zip"], "addressCountry": "US"},
    "areaServed": [{"@type": "Place", "name": n + ", NJ"} for _, n, *_ in TOWNS] + [{"@type": "Place", "name": "Long Beach Island, NJ"}],
    "parentOrganization": {"@type": "RealEstateAgent", "name": "SERHANT. The Beach House Group"},
    "employee": {"@id": SITE + "/#michael"},
    "sameAs": [INSTAGRAM, FACEBOOK, LINKEDIN, ZILLOW, PHOTO_SITE],
}
PERSON_LD = {
    "@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#michael",
    "name": "Michael Spark", "jobTitle": "Realtor", "telephone": PHONE, "email": EMAIL,
    "image": SITE + "/assets/img/michael-spark.jpg",
    "worksFor": {"@id": SITE + "/#agent"},
    "homeLocation": {"@type": "Place", "name": "Barnegat Light, NJ"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Roger Williams University"},
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "New Jersey real estate license 2078629"},
                      {"@type": "EducationalOccupationalCredential", "name": "FAA Part 107 Remote Pilot"}],
    "knowsAbout": ["Long Beach Island real estate", "LBI new construction", "FEMA flood zones", "Elevation certificates",
                   "Real estate photography", "Drone photography"],
    "sameAs": [INSTAGRAM, FACEBOOK, LINKEDIN, ZILLOW, PHOTO_SITE],
}

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def crumbs(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]})

BANNERS = {
    "/faq/": ("/assets/img/home-shingle-exterior.jpg", "LBI FAQ"),
    "/building-on-lbi/": ("/assets/img/turret-home.jpg", "Building on LBI"),
    "/neighborhoods/": ("/assets/img/town-harvey-cedars.jpg", "Explore beach towns"),
    "/about/": ("/assets/img/living-fireplace.jpg", "Meet Michael"),
    "/testimonials/": ("/assets/img/great-room.jpg", "Testimonials"),
    "/past-sales/": ("/assets/img/home-shingle-exterior.jpg", "Past sales"),
    "/active-listings/": ("/assets/img/pool-pergola.jpg", "Active listings"),
    "/buyers-guide/": ("/assets/img/great-room.jpg", "Buyer's guide"),
    "/sellers-guide/": ("/assets/img/staircase.jpg", "Seller's guide"),
    "/home-valuation/": ("/assets/img/turret-home.jpg", "Home valuation"),
    "/contact/": ("/assets/img/pool-pergola.jpg", "Contact"),
    "/home-search/listings/": ("/assets/img/home-shingle-exterior.jpg", "Home search"),
}

def chat_band():
    return f'''<section class="photo-bg chat" style="background-image:url('{asset("chat-bg.jpg")}')">
<h2>Let's schedule a chat</h2><hr class="rule"><p style="color:#fff">Click below to schedule a 15 minute call</p>
<div class="ctas" style="justify-content:center">{btn(CALENDLY, "Schedule a call", "white", ext=True)}{btn("sms:" + PHONE_RAW, "Message me")}</div></section>'''

def page(path, title, desc, body, extra_ld="", image="/assets/img/home-shingle-exterior.jpg", hero=None, banner=None):
    """hero: full home-page hero html. banner: (image, short title) for inner pages, like the original."""
    url = SITE + path
    if banner is None and not hero:
        banner = BANNERS.get(path)
    top = ""
    if hero:
        top = hero
    elif banner:
        bimg, btitle = banner
        top = f'<div class="banner" style="background-image:url(\'{bimg}\')"><p>{btitle}</p></div>'
    social = "".join(f'<a href="{u}" {EXT} aria-label="{n}"><svg viewBox="0 0 24 24">{ICONS[n]}</svg></a>'
                     for n, u in (("Facebook", FACEBOOK), ("Instagram", INSTAGRAM), ("LinkedIn", LINKEDIN), ("Zillow", ZILLOW)))
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/logo-square.jpg">
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
{ld(AGENT_LD) if path == "/" else ""}{extra_ld}
</head>
<body>
<header class="bar{"" if top else " solid"}"><div class="bar-in">
<a class="brand" href="/"><img src="{asset("logo-white.png")}" alt="Door to the Shore, Michael Spark" width="78" height="74"></a>
<button class="burger" data-menu aria-label="Open menu"><span></span><span></span><span></span></button>
</div></header>
<div class="shade" data-menu></div>
<aside class="side" aria-label="Menu"><button class="x" data-menu aria-label="Close menu">&times;</button><nav>{menu_html()}</nav></aside>
{top}
<main{"" if top else ' class="plain"'}>{body}</main>
{chat_band()}
<footer>
<p class="name">Michael Spark</p>
<div class="fcols">
<div><h4>Email</h4><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><h4>Phone number</h4><a href="tel:{PHONE_RAW}">{PHONE}</a></div>
<div><h4>Address</h4><p>{ADDRESS["street"]}<br>{ADDRESS["city"]} {ADDRESS["state"]} {ADDRESS["zip"]}</p></div>
</div>
<img class="flogo" src="/assets/img/serhant-bhg-white.png" alt="SERHANT. The Beach House Group" loading="lazy">
<p class="disc">All information is deemed reliable but not guaranteed and should be independently reviewed and verified. Building and flood information is a guide, not legal, engineering or insurance advice. Confirm with the town and your professionals. NJ License 2078629.</p>
<div class="eho"><img src="{asset("realtor-eho.png")}" alt="REALTOR and Equal Housing Opportunity" loading="lazy"></div>
<div class="fbottom"><span>Photography by <a href="{PHOTO_SITE}" {EXT}>M Spark Photo</a></span>
<span class="flinks"><a href="/faq/">LBI FAQ</a>|<a href="/building-on-lbi/">Building on LBI</a>|<a href="/terms-and-conditions/">Privacy Policy</a>|<a href="/sitemap.xml">Sitemap</a></span>
<span>Copyright &copy; {TODAY[:4]}</span></div>
<div class="social">{social}</div>
</footer>
<a class="float" href="sms:{PHONE_RAW}">Text Michael</a>
{SCRIPT % PHONE_RAW}
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(based(doc))
    if path != "/404.html":
        pages_built.append(path)

def redirect(path, to):
    out = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(based(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head><body><p><a href="{to}">This page moved.</a></p></body></html>'))

def btn(href, text, cls="", ext=None):
    if ext is None:
        ext = href.startswith("http")
    return f'<a class="btn {cls}" href="{href}"{" " + EXT if ext else ""}>{text}</a>'

def sales_cards(rows, label):
    return '<div class="sales">' + "".join(
        f'<div class="sale"><span class="tag">{label}</span><h3>{a}</h3><p>{t}, NJ</p><p class="muted">{d}</p><p class="price">{p}</p></div>'
        for a, t, d, p in rows) + '</div>'

def rules_table(keys_names):
    rows = ""
    for slug, name, key in keys_names:
        r = TOWN_RULES[key]
        src = f'<a href="{r["source"]}">{r["source_name"]}</a>' if r["source"] else "Confirming"
        rows += f'<tr><th scope="row"><a href="/neighborhoods/{slug}/">{name}</a></th><td>{r["height"]}</td><td>{r.get("measured", "Confirming")}</td><td>{r["coverage"]}</td><td>{src}</td></tr>'
    return f'''<div class="tablewrap"><table class="rules"><thead><tr><th>Town</th><th>Max height</th><th>Measured from</th><th>Lot or building coverage</th><th>Source</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted">Single-family residential zones. Checked against each town's code on {CHECKED}. Codes change, zones differ, and corner, oceanfront and undersized lots have their own rules. Confirm with the zoning office before you design.</p>'''

# ---------------- Pages ----------------
def home():
    pick = ("barnegat-light", "harvey-cedars", "love-ladies", "north-beach", "surf-city", "beach-haven")
    hoods = "".join(f'<a class="hood" href="/neighborhoods/{s}/"><img src="/assets/img/{img}.jpg" alt="{n}, Long Beach Island" loading="lazy"><span>{n}</span></a>'
                    for s, n, img, *_ in TOWNS if s in pick)
    props = "".join(f'''<a class="prop" href="/active-listings/"><div class="ph"><img src="{LISTING_PHOTO.get(a, "/assets/img/home-shingle-exterior.jpg")}" alt="{a}, {t}, NJ" loading="lazy"><span class="tag">For sale</span></div>
<div class="info"><p class="price">{p}</p><p class="addr">{a}, {t}</p><p class="meta">{d}</p></div></a>''' for a, t, d, p in ACTIVE)
    quote = TESTIMONIALS[0][1][:250].rsplit(" ", 1)[0]
    pin = '<svg class="pin" viewBox="0 0 16 20"><path d="M8 0a8 8 0 00-8 8c0 6 8 12 8 12s8-6 8-12a8 8 0 00-8-8zm0 11a3 3 0 110-6 3 3 0 010 6z"/></svg>'
    body = f'''
<section class="expert" style="background-image:url('{asset("island-map.png")}')">
<h2 style="margin-top:0">Talk with an island expert</h2><p>The most trusted agent on island is waiting to help you.</p>
<div class="ctas" style="justify-content:center">{btn("/contact/", "Let's connect")}</div></section>
<section class="wrap meet">
<img src="/assets/img/michael-spark.jpg" alt="Michael Spark, LBI Realtor, SERHANT. The Beach House Group" loading="lazy">
<div><h2 style="margin-top:0">Meet Michael</h2>
<p>Native to Long Beach Island, NJ, Michael has an extensive knowledge of living at the Jersey Shore. Growing up with parents heavily involved in building and selling homes on the Jersey Shore, it was without question that Michael would absorb important information relative to the trade.</p>
<div class="ctas">{btn("/about/", "Learn more")}</div></div></section>
<section class="photo-bg" style="background-image:url('{asset("testimonial-bg.jpg")}')">
<h2>Testimonials</h2>
<div class="tcard"><img src="{asset("testimonial-logo.jpg")}" alt="Door to the Shore" loading="lazy"><h3>{TESTIMONIALS[0][0]}</h3>
<p>{quote}&hellip;</p><div class="ctas" style="justify-content:center;margin-top:26px">{btn("/testimonials/", "Read more")}</div></div></section>
<section class="tiles">
<a class="tile" href="/buyers-guide/"><img src="/assets/img/great-room.jpg" alt="Living room with a wood-trimmed fireplace" loading="lazy"><span>Buyer</span></a>
<a class="tile" href="/sellers-guide/"><img src="/assets/img/staircase.jpg" alt="Wooden staircase with white paneled walls" loading="lazy"><span>Seller</span></a>
<a class="tile" href="/contact/"><img src="/assets/img/pool-pergola.jpg" alt="Pool beside a modern home with a white pergola" loading="lazy"><span>Let's connect</span></a>
</section>
<section class="wrap" style="padding-top:20px"><h2 style="margin-top:0">Featured properties</h2><div class="featured">{props}</div>
<div class="ctas" style="justify-content:center">{btn(SEARCH_URL, "Search LBI listings")}{btn("/past-sales/", "Past sales", "ghost")}</div></section>
<section class="cream center"><div class="wrap narrow" style="padding:0">
<h2 style="margin-top:0">Building on LBI</h2>
<p class="lede" style="margin:0 auto">Height limits, lot coverage and flood rules change from town to town. See every town side by side, with a link to each town's code, plus straight answers on flood zones and elevation certificates.</p>
<div class="ctas">{btn("/building-on-lbi/", "Town by town")}{btn("/faq/", "LBI FAQ", "ghost")}</div></div></section>
<section class="center"><div class="wrap narrow" style="padding:0">
<h2 style="margin-top:0">Receive exclusive listings in your inbox</h2>
<p>Are you interested in buying a home? Text me what you're looking for, and I'll send matches, including the ones that never hit the big sites.</p>
<div class="ctas">{btn("sms:" + PHONE_RAW + "&body=Hi%20Michael%2C%20please%20send%20me%20LBI%20listings.%20I%27m%20looking%20for%3A%20", "Text me to get listings")}{btn(SEARCH_URL, "Search LBI listings", "ghost")}</div></div></section>
<section class="valuation" style="background-image:url('/assets/img/turret-home.jpg')"><div class="wrap" style="padding:0">
<h2>What's your LBI home worth?</h2>
<ul class="checks"><li>Local pricing</li><li>Expert advice</li><li>Sell for more</li></ul>
<form class="vform">{pin}<input type="text" placeholder="Enter your home address&hellip;" aria-label="Home address"><button class="btn" type="submit">Get a free home valuation</button></form>
<p class="fine-print">Online home valuations give a general estimate. They miss what makes an island house different: the flood zone, the elevation, renovations and the view. Send me your address and I'll give you a real number.</p></div></section>
<section class="full" style="padding-bottom:70px"><h2 class="center" style="margin-top:0">Neighborhood guides</h2>
<div class="hoods">{hoods}</div><div class="ctas" style="justify-content:center">{btn("/neighborhoods/", "View all")}</div></section>
'''
    hero = f'''<section class="hero" style="background-image:url('{asset("hero-poster.jpg")}')">
<video autoplay muted loop playsinline poster="{asset("hero-poster.jpg")}"><source src="{asset("hero.mp4")}" type="video/mp4"></video>
<div class="hero-in"><h1>Michael Spark</h1><p class="sub">LBI Door to the Shore - Serhant. Beach House Group New Jersey</p>
<div class="ctas">{btn("/home-valuation/", "Sell your home", "outline-light")}{btn(SEARCH_URL, "Search LBI listings", "white")}</div></div></section>'''
    page("/", "LBI Real Estate | Michael Spark, Long Beach Island Realtor | Door to the Shore",
         "Long Beach Island, NJ homes, building rules and flood zone answers from Michael Spark, an LBI native and Realtor with SERHANT. The Beach House Group in Ship Bottom.",
         body, ld(PERSON_LD), hero=hero)

def qid(q):
    return "".join(c if c.isalnum() else "-" for c in q.lower()).strip("-").replace("--", "-")[:60]

def faq():
    sections, ents, cur = "", [], None
    for sec, q, a in FAQ:
        if sec != cur:
            if cur: sections += "</div>"
            sections += f'<h2 id="{qid(sec)}">{sec}</h2><div class="faq">'
            cur = sec
        sections += f'<details id="{qid(q)}"><summary>{q}</summary>{a}</details>'
        ents.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    sections += "</div>"
    toc = " · ".join(f'<a href="#{qid(s)}">{s}</a>' for s in dict.fromkeys(s for s, *_ in FAQ))
    body = f'''<section class="wrap narrow"><p class="eyebrow">Long Beach Island FAQ</p><h1>Buying, selling and building on LBI: the real answers.</h1>
<p class="lede">FEMA flood zones, elevation certificates, height limits, lot coverage and the rest. Short, local and sourced. If yours isn't here, text me and I'll add it.</p>
<p class="toc">{toc}</p>{sections}</section>'''
    page("/faq/", "LBI Real Estate FAQ: Flood Zones, Height Limits, Lot Coverage | Michael Spark",
         "Answers to the most common Long Beach Island questions: FEMA flood zones, elevation certificates, the 50% rule, max building height and lot coverage by town, topographic surveys and more.",
         body, ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}) + crumbs([("Home", "/"), ("FAQ", "/faq/")]))

def building():
    keys = [(s, n, k) for s, n, _, k, _ in TOWNS if s not in ("love-ladies", "north-beach")]
    body = f'''<section class="wrap narrow"><p class="eyebrow">Building on LBI</p><h1>Height limits, lot coverage and flood rules, town by town.</h1>
<p class="lede">Every town on Long Beach Island writes its own zoning code. Here's what each one allows for a single-family home, with a link to the source, plus the surveys and certificates you'll need from first plan to certificate of occupancy.</p>
<h2>Max height and lot coverage by town</h2>{rules_table(keys)}
<p>Loveladies, North Beach, Brant Beach and Holgate fall under Long Beach Township's rules.</p>
<h2>From survey to CO: the order</h2>
<ol class="steps"><li><strong>Boundary survey.</strong> Where the lot lines really are.</li>
<li><strong>Topographic survey.</strong> LBI towns are now asking for one with new building plans. It maps grades and spot elevations across the lot, which feed height, drainage and flood design.</li>
<li><strong>Flood zone and design flood elevation.</strong> Look up the FEMA zone and base flood elevation, then add the town's freeboard. That sets your lowest floor.</li>
<li><strong>Plans and permits.</strong> Town zoning and construction permits, and a state coastal permit (CAFRA) if your lot needs one. Variances go to the land use board.</li>
<li><strong>Elevation certificate, three times.</strong> On the drawings, after the foundation, and when the house is finished.</li>
<li><strong>Certificate of occupancy.</strong> Final inspections, final elevation certificate, then you move in.</li></ol>
<h2>Good to know</h2>
<ul><li>Height limits start from different points: the crown of the road, the street center line, or the ground on your lot. Ask which one before you design, because a lot that sits below the road can lose real height.</li>
<li>In V and VE zones, homes go up on open foundations. Long Beach Township does not allow solid perimeter foundation walls there.</li>
<li>Spending 50% or more of a home's value on a renovation can trigger FEMA's substantial improvement rule, and the whole house has to meet today's flood code. <a href="/faq/#{qid("What's the 50 percent rule?")}">More on the 50% rule</a>.</li>
<li>New Jersey is moving to a higher state elevation standard for new coastal construction. Ask me where it stands before you design.</li></ul>
<p>Buying a lot or a teardown? I grew up in a builder's family. Let's walk it with your builder before you sign.</p>
</section>'''
    page("/building-on-lbi/", "Building on LBI: Max Height and Lot Coverage by Town | Michael Spark",
         "Max building height and lot coverage for Barnegat Light, Harvey Cedars, Surf City, Ship Bottom, Long Beach Township and Beach Haven, plus the survey, topo map and elevation certificate steps to a CO.",
         body, crumbs([("Home", "/"), ("Building on LBI", "/building-on-lbi/")]))

def towns():
    cards = "".join(f'<a class="town" href="/neighborhoods/{s}/"><img src="/assets/img/{img or "home-shingle-exterior"}.jpg" alt="{n}, LBI" loading="lazy"><span>{n}</span></a>' for s, n, img, *_ in TOWNS)
    page("/neighborhoods/", "Long Beach Island Towns Guide | Barnegat Light to Beach Haven | Michael Spark",
         "A local's guide to every Long Beach Island town: Barnegat Light, Loveladies, Harvey Cedars, North Beach, Surf City, Ship Bottom, Long Beach Township and Beach Haven.",
         f'<section class="wrap"><p class="eyebrow">Town guides</p><h1>Eighteen miles, one island, very different towns.</h1><div class="towns">{cards}</div></section>',
         crumbs([("Home", "/"), ("Towns", "/neighborhoods/")]))
    for s, n, img, key, intro in TOWNS:
        r = TOWN_RULES[key]
        src = f'<a href="{r["source"]}">{r["source_name"]}</a>' if r["source"] else "Confirming with the town"
        body = f'''<section class="wrap narrow"><p class="eyebrow">Long Beach Island town guide</p><h1>{n}, NJ real estate</h1>
<p class="lede">{intro}</p>
<h2>Building in {n}</h2>
<dl class="facts"><dt>Max height</dt><dd>{r["height"]}</dd><dt>Measured from</dt><dd>{r.get("measured", "Confirming")}</dd><dt>Coverage</dt><dd>{r["coverage"]}</dd><dt>Source</dt><dd>{src}, checked {CHECKED}</dd></dl>
<p>{r["note"]}</p>
<p class="muted">Confirm with the zoning office before you design. See <a href="/building-on-lbi/">Building on LBI</a> for every town side by side, and the <a href="/faq/">FAQ</a> for flood zones and elevation certificates.</p>
<h2>Thinking about {n}?</h2><p>Text me what you're looking for. I'll send what's coming up, including the homes that never hit the big sites.</p>
<div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn(ZILLOW, "See my Zillow profile", "ghost")}</div></section>'''
        page(f"/neighborhoods/{s}/", f"{n}, NJ Real Estate and Building Rules | LBI | Michael Spark",
             f"{n} on Long Beach Island: what it's like to live there, max building height, lot coverage and flood rules, from LBI native Realtor Michael Spark.",
             body, crumbs([("Home", "/"), ("Towns", "/neighborhoods/"), (n, f"/neighborhoods/{s}/")]),
             image=f"/assets/img/{img or 'home-shingle-exterior'}.jpg",
             banner=(f"/assets/img/{img or 'home-shingle-exterior'}.jpg", n))

def about():
    body = f'''<section class="wrap intro two"><div><p class="eyebrow">About</p><h1>Michael Spark</h1>
<p class="lede">Born and raised in Barnegat Light. Son of a builder and a realtor. I live what I sell.</p>
<p>I grew up at the north end of the island, around job sites and open houses. I'm the son of a builder and a realtor, so the questions buyers ask today about lots, flood zones and what a house will cost to keep up are the ones I heard at the dinner table.</p>
<p>I started out photographing houses. After enough of them, I figured if I'm shooting all these homes, I should be selling them too. Today I'm a Realtor with SERHANT. The Beach House Group in Ship Bottom, and I still shoot: my work runs in Design NJ, NJ HOME and Bay Magazine, and I fly drone under an FAA Part 107 license. Every listing I take gets the same eye.</p>
<p>I hold a bachelor's degree in Global Communications from Roger Williams University. When I'm not working, I'm on the water. I'm a USCG licensed captain, and Barnegat Bay is my backyard.</p>
<dl class="facts"><dt>Brokerage</dt><dd>SERHANT. The Beach House Group</dd><dt>Office</dt><dd>{ADDRESS["street"]}, {ADDRESS["city"]}, NJ {ADDRESS["zip"]}</dd><dt>License</dt><dd>NJ 2078629</dd><dt>Phone</dt><dd><a href="sms:{PHONE_RAW}">{PHONE}</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></dl>
</div><img src="/assets/img/michael-spark.jpg" alt="Michael Spark" class="portrait"></section>'''
    page("/about/", "About Michael Spark | LBI Native Realtor | SERHANT. The Beach House Group",
         "Michael Spark is a Long Beach Island native, Realtor with SERHANT. The Beach House Group, published real estate photographer and FAA Part 107 drone pilot.",
         body, ld(PERSON_LD) + crumbs([("Home", "/"), ("About", "/about/")]), image="/assets/img/michael-spark.jpg")

def testimonials():
    t = "".join(f'<blockquote>&ldquo;{q}&rdquo;<cite>{n}</cite></blockquote>' for n, q in TESTIMONIALS)
    page("/testimonials/", "Client Reviews | Michael Spark, LBI Realtor",
         "What sellers and buyers say about working with Michael Spark on Long Beach Island.",
         f'<section class="wrap narrow quote"><p class="eyebrow">Testimonials</p><h1>In their words</h1>{t}<p><a href="{ZILLOW}">More reviews on Zillow</a></p></section>',
         crumbs([("Home", "/"), ("Testimonials", "/testimonials/")]))

def sales():
    page("/past-sales/", "Past Sales on Long Beach Island | Michael Spark",
         "Homes Michael Spark has sold on Long Beach Island, NJ: Long Beach Township, Harvey Cedars, Surf City and more.",
         f'<section class="wrap"><p class="eyebrow">Track record</p><h1>Past sales</h1>{sales_cards(PAST_SALES, "Sold")}</section>',
         crumbs([("Home", "/"), ("Past sales", "/past-sales/")]))
    page("/active-listings/", "Active Listings on LBI | Michael Spark",
         "Michael Spark's current listings on Long Beach Island, NJ.",
         f'<section class="wrap"><p class="eyebrow">For sale</p><h1>Active listings</h1>{sales_cards(ACTIVE, "For sale")}<p>Text me for photos, video and a showing.</p></section>',
         crumbs([("Home", "/"), ("Active listings", "/active-listings/")]))

def guides():
    buy = [("Pick your end of the island.", "North end quiet, central and walkable, or the south end's action. Start with the <a href=\"/neighborhoods/\">town guides</a>."),
           ("Decide how you'll use it.", "Summer home, rental, full time or all three. It changes the towns, the streets and the flood zone you can live with."),
           ("Get pre-approved, and price the flood insurance.", "On LBI the insurance quote belongs in the budget from day one. Ask for the seller's elevation certificate early."),
           ("Tour with someone who knows the lots.", "I'll show you the house, and also the street, the elevation and what could be built next door."),
           ("Write a smart offer.", "I'll pull the sales that matter and tell you straight where the number should be."),
           ("Inspect, insure, close.", "Home inspection, flood quote, survey if needed, then the keys.")]
    sell = [("Get a real number.", "Not an automatic estimate. I walk the house, then pull the sales that match it: flood zone, elevation, block and view."),
            ("Prep the house.", "Small fixes, clean lines, staged for how buyers will use it at the shore."),
            ("Shoot it right.", "I photograph my own listings: interiors, twilight and drone. That's what gets the first showing."),
            ("Launch it.", "SERHANT. reach, my local sphere, social, and agents who bring buyers to LBI."),
            ("Negotiate and close.", "Qualified buyers, clean terms, and every step to the closing table handled.")]
    def steps(rows): return '<ol class="steps">' + "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in rows) + "</ol>"
    page("/buyers-guide/", "Buying a Home on Long Beach Island: A Local's Guide | Michael Spark",
         "How to buy a home or second home on LBI: choosing a town, flood insurance, elevation certificates, offers and closing.",
         f'<section class="wrap narrow"><p class="eyebrow">Buyer\'s guide</p><h1>Buying on Long Beach Island</h1><p class="lede">Six steps, island version.</p>{steps(buy)}<div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn("/faq/", "Buyer FAQ", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Buyer's guide", "/buyers-guide/")]))
    page("/sellers-guide/", "Selling Your LBI Home: A Local's Guide | Michael Spark",
         "How to sell a Long Beach Island home for the right price: pricing, prep, photography and closing, from LBI native Realtor Michael Spark.",
         f'<section class="wrap narrow"><p class="eyebrow">Seller\'s guide</p><h1>Selling on Long Beach Island</h1><p class="lede">Five steps, done right.</p>{steps(sell)}<div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn("/home-valuation/", "What&rsquo;s my home worth?", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Seller's guide", "/sellers-guide/")]))
    page("/home-valuation/", "What's My LBI Home Worth? | Michael Spark",
         "Get a real valuation of your Long Beach Island home from a local Realtor, not an algorithm.",
         f'<section class="wrap narrow"><p class="eyebrow">Home valuation</p><h1>What\'s your LBI home worth?</h1><p class="lede">Text me the address. I\'ll walk it and send you a straight number, built from the sales that actually compare.</p><div class="ctas">{btn("sms:" + PHONE_RAW + "&body=Hi%20Michael%2C%20what%27s%20my%20home%20worth%3F%20Address%3A%20", "Text me your address")}{btn(CALENDLY, "Book a 15 minute call", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Home valuation", "/home-valuation/")]))
    page("/contact/", "Contact Michael Spark | LBI Realtor | Ship Bottom, NJ",
         "Text, call or email Michael Spark, Realtor with SERHANT. The Beach House Group, 256 W 9th St, Ship Bottom, NJ.",
         f'''<section class="wrap narrow"><p class="eyebrow">Contact</p><h1>Let's talk</h1><p class="lede">Text is fastest.</p>
<dl class="facts"><dt>Text or call</dt><dd><a href="sms:{PHONE_RAW}">{PHONE}</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Office</dt><dd>{ADDRESS["street"]}, {ADDRESS["city"]}, NJ {ADDRESS["zip"]}</dd><dt>Book a call</dt><dd><a href="{CALENDLY}">15 minutes on my calendar</a></dd></dl></section>''',
         crumbs([("Home", "/"), ("Contact", "/contact/")]))
    page("/home-search/listings/", "Search LBI Homes for Sale | Michael Spark",
         "Search Long Beach Island homes for sale, or text Michael Spark for listings before they hit the big sites.",
         f'<section class="wrap narrow"><p class="eyebrow">Home search</p><h1>Looking for a house on LBI?</h1><p class="lede">Search every LBI listing on my brokerage\'s site, or text me what you want: town, budget, water. I\'ll send matches, including the ones that never make the big sites.</p><div class="ctas">{btn(SEARCH_URL, "Search all LBI listings")}{btn("sms:" + PHONE_RAW, "Text Michael", "ghost")}</div><p class="muted">Search opens on beachhouserealtylbi.com, my brokerage\'s site.</p></section>')
    page("/terms-and-conditions/", "Privacy and Terms | lbidoortotheshore.com",
         "Privacy and terms for lbidoortotheshore.com.",
         f'''<section class="wrap narrow"><h1>Privacy and terms</h1>
<p>This site has no sign-in, and nothing you type here is sent to me unless you choose to send the text message it opens. If you text, call or email me, I use what you send only to answer you and help with your real estate questions. I don't sell it.</p>
<p>The site uses Google Fonts, which your browser loads from Google. Property search opens on beachhouserealtylbi.com, which has its own privacy terms.</p>
<p>Everything here is general information, not legal, engineering, survey or insurance advice. Zoning and flood codes change. Confirm with the town and your professionals.</p>
<p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></section>''')

def misc():
    page("/404.html", "Page not found | Door to the Shore", "Page not found.",
         f'<section class="wrap narrow"><h1>That page isn\'t here.</h1><p>Try the <a href="/">home page</a>, the <a href="/faq/">FAQ</a>, or text me.</p></section>')
    redirect("/podcast/", "/")
    copy_pages = os.path.expanduser("~/Documents/GitHub/lbidoortotheshore-copy/urls.txt")
    if os.path.exists(copy_pages):
        for u in open(copy_pages).read().split():
            if "/properties/" in u:
                redirect(u.replace("https://lbidoortotheshore.com", ""), "/past-sales/")
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages_built)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    llms = [f"# Michael Spark, LBI Door to the Shore", "",
            "> Michael Spark is a Realtor with SERHANT. The Beach House Group in Ship Bottom, NJ, born and raised in Barnegat Light on Long Beach Island. He helps people buy, sell and build on LBI, and is a published real estate photographer and FAA Part 107 drone pilot.", "",
            f"- Phone and text: {PHONE}", f"- Email: {EMAIL}", f"- Office: {ADDRESS['street']}, {ADDRESS['city']}, NJ {ADDRESS['zip']}", "- NJ real estate license: 2078629", f"- Photography: {PHOTO_SITE}", "",
            "## Key pages", f"- [LBI FAQ: flood zones, elevation certificates, height and lot coverage]({SITE}/faq/)",
            f"- [Building on LBI: max height and lot coverage by town]({SITE}/building-on-lbi/)",
            f"- [Town guides]({SITE}/neighborhoods/)", f"- [About Michael]({SITE}/about/)", f"- [Past sales]({SITE}/past-sales/)", "",
            "## Towns served"] + [f"- [{n}, NJ]({SITE}/neighborhoods/{s}/)" for s, n, *_ in TOWNS]
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(llms) + "\n")

home(); faq(); building(); towns(); about(); testimonials(); sales(); guides(); misc()
print(f"Built {len(pages_built)} pages.")
