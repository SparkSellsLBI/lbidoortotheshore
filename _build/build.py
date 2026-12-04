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

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'

NAV = [("/neighborhoods/", "Towns"), ("/building-on-lbi/", "Building on LBI"), ("/faq/", "FAQ"),
       ("/buyers-guide/", "Buy"), ("/sellers-guide/", "Sell"), ("/past-sales/", "Sales"), ("/about/", "About")]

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

def page(path, title, desc, body, extra_ld="", image="/assets/img/home-shingle-exterior.jpg", hero=None):
    url = SITE + path
    nav = "".join(f'<a href="{u}"{" aria-current=page" if path.startswith(u) else ""}>{t}</a>' for u, t in NAV)
    hero_html = ""
    if hero:
        img, h1, sub, ctas = hero
        hero_html = f'''<header class="hero" style="background-image:linear-gradient(180deg,rgba(22,36,44,.15),rgba(22,36,44,.65)),url('{img}')">
<div class="wrap hero-in"><h1>{h1}</h1><p class="lede">{sub}</p><div class="ctas">{ctas}</div></div></header>'''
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
<div class="bar"><div class="wrap bar-in">
<a class="brand" href="/"><span class="b1">Door to the Shore</span><span class="b2">Michael Spark · LBI Realtor</span></a>
<button class="menu" aria-label="Menu" onclick="document.body.classList.toggle('open')">Menu</button>
<nav>{nav}<a class="btn small" href="sms:{PHONE_RAW}">Text me</a></nav>
</div></div>
{hero_html}
<main>{body}</main>
<section class="cta-band"><div class="wrap">
<h2>Questions about a house, a lot or a town?</h2>
<p>Text me. I answer fast, and I'll tell you what others won't.</p>
<div class="ctas"><a class="btn" href="sms:{PHONE_RAW}">Text {PHONE}</a><a class="btn ghost light" href="{CALENDLY}">Book a 15 minute call</a></div>
</div></section>
<footer><div class="wrap foot">
<div><img src="/assets/img/serhant-bhg-white.png" alt="SERHANT. The Beach House Group" width="260" loading="lazy">
<p>Michael Spark, REALTOR®<br>SERHANT. The Beach House Group<br>{ADDRESS["street"]}, {ADDRESS["city"]}, {ADDRESS["state"]} {ADDRESS["zip"]}<br>NJ License 2078629</p></div>
<div><p><a href="sms:{PHONE_RAW}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a href="{INSTAGRAM}">Instagram</a> · <a href="{FACEBOOK}">Facebook</a> · <a href="{LINKEDIN}">LinkedIn</a> · <a href="{ZILLOW}">Zillow</a></p>
<p>Photography: <a href="{PHOTO_SITE}">M Spark Photo</a></p></div>
<div><p><a href="/faq/">FAQ</a><br><a href="/building-on-lbi/">Building on LBI</a><br><a href="/neighborhoods/">Town guides</a><br><a href="/terms-and-conditions/">Privacy and terms</a></p></div>
</div><p class="wrap fine">Information here is a guide, not legal, engineering or insurance advice. Codes change. Confirm with the town and your professionals before you rely on it. Equal Housing Opportunity.</p></footer>
<a class="float" href="sms:{PHONE_RAW}">Text Michael</a>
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

def btn(href, text, cls=""):
    return f'<a class="btn {cls}" href="{href}">{text}</a>'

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
    towns = "".join(f'<a class="town" href="/neighborhoods/{s}/"><img src="/assets/img/{img or "home-shingle-exterior"}.jpg" alt="{n}, Long Beach Island" loading="lazy"><span>{n}</span></a>' for s, n, img, *_ in TOWNS)
    faq_pick = "".join(f'<li><a href="/faq/#{qid(q)}">{q}</a></li>' for _, q, _ in FAQ[:2] + FAQ[6:9])
    body = f'''
<section class="wrap intro two">
<div><p class="eyebrow">Born and raised in Barnegat Light</p>
<h2>An island local for buying, selling and building on Long Beach Island.</h2>
<p>I'm Michael Spark, a Realtor with SERHANT. The Beach House Group in Ship Bottom. I grew up on LBI, the son of a builder and a realtor, and I photograph houses for a living, too. So when you ask about a flood zone, a height limit or what a lot will really allow, you get a straight answer from someone who has stood on it.</p>
<div class="ctas">{btn("/about/", "Meet Michael", "ghost")}{btn("/faq/", "Read the LBI FAQ", "ghost")}</div></div>
<img src="/assets/img/michael-spark.jpg" alt="Michael Spark, LBI Realtor, SERHANT. The Beach House Group" loading="lazy" class="portrait">
</section>
<section class="band"><div class="wrap">
<p class="eyebrow">The questions everyone asks</p><h2>Flood zones, heights and lot coverage, answered.</h2>
<ul class="qlist">{faq_pick}</ul>
<div class="ctas">{btn("/building-on-lbi/", "Building on LBI, town by town")}{btn("/faq/", "All questions", "ghost")}</div>
</div></section>
<section class="wrap"><p class="eyebrow">Town guides</p><h2>Find your end of the island.</h2><div class="towns">{towns}</div></section>
<section class="wrap"><p class="eyebrow">For sale</p><h2>Active</h2>{sales_cards(ACTIVE, "For sale")}
<p class="eyebrow" style="margin-top:2.5rem">Recently sold</p><h2>Past sales</h2>{sales_cards(PAST_SALES[:3], "Sold")}
<div class="ctas">{btn("/past-sales/", "All past sales", "ghost")}</div></section>
<section class="band quote"><div class="wrap"><blockquote>&ldquo;{TESTIMONIALS[0][1][:260].rsplit(" ",1)[0]}&hellip;&rdquo;<cite>{TESTIMONIALS[0][0]}, seller</cite></blockquote>{btn("/testimonials/", "Read more", "ghost")}</div></section>
<section class="wrap gallery"><img src="/assets/img/great-room.jpg" alt="Great room in a coastal LBI home" loading="lazy"><img src="/assets/img/pool-pergola.jpg" alt="Pool and pergola at an LBI home" loading="lazy"><img src="/assets/img/staircase.jpg" alt="Staircase with white paneled walls" loading="lazy"></section>
'''
    page("/", "LBI Real Estate | Michael Spark, Long Beach Island Realtor | Door to the Shore",
         "Long Beach Island, NJ homes, building rules and flood zone answers from Michael Spark, an LBI native and Realtor with SERHANT. The Beach House Group in Ship Bottom.",
         body, ld(PERSON_LD),
         hero=("/assets/img/home-shingle-exterior.jpg", "Long Beach Island real estate, from a local.",
               "Buy, sell or build on LBI with Michael Spark. Barnegat Light to Beach Haven.",
               btn("sms:" + PHONE_RAW, "Text Michael") + btn("/neighborhoods/", "Explore the towns", "ghost light")))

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
<p class="lede dark">FEMA flood zones, elevation certificates, height limits, lot coverage and the rest. Short, local and sourced. If yours isn't here, text me and I'll add it.</p>
<p class="toc">{toc}</p>{sections}</section>'''
    page("/faq/", "LBI Real Estate FAQ: Flood Zones, Height Limits, Lot Coverage | Michael Spark",
         "Answers to the most common Long Beach Island questions: FEMA flood zones, elevation certificates, the 50% rule, max building height and lot coverage by town, topographic surveys and more.",
         body, ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}) + crumbs([("Home", "/"), ("FAQ", "/faq/")]))

def building():
    keys = [(s, n, k) for s, n, _, k, _ in TOWNS if s not in ("love-ladies", "north-beach")]
    body = f'''<section class="wrap narrow"><p class="eyebrow">Building on LBI</p><h1>Height limits, lot coverage and flood rules, town by town.</h1>
<p class="lede dark">Every town on Long Beach Island writes its own zoning code. Here's what each one allows for a single-family home, with a link to the source, plus the surveys and certificates you'll need from first plan to certificate of occupancy.</p>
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
<p class="lede dark">{intro}</p>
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
             hero=(f"/assets/img/{img or 'home-shingle-exterior'}.jpg", n, "Long Beach Island, New Jersey", "") if img else None)

def about():
    body = f'''<section class="wrap intro two"><div><p class="eyebrow">About</p><h1>Michael Spark</h1>
<p class="lede dark">Born and raised in Barnegat Light. Son of a builder and a realtor. I live what I sell.</p>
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
         f'<section class="wrap narrow"><p class="eyebrow">Buyer\'s guide</p><h1>Buying on Long Beach Island</h1><p class="lede dark">Six steps, island version.</p>{steps(buy)}<div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn("/faq/", "Buyer FAQ", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Buyer's guide", "/buyers-guide/")]))
    page("/sellers-guide/", "Selling Your LBI Home: A Local's Guide | Michael Spark",
         "How to sell a Long Beach Island home for the right price: pricing, prep, photography and closing, from LBI native Realtor Michael Spark.",
         f'<section class="wrap narrow"><p class="eyebrow">Seller\'s guide</p><h1>Selling on Long Beach Island</h1><p class="lede dark">Five steps, done right.</p>{steps(sell)}<div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn("/home-valuation/", "What&rsquo;s my home worth?", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Seller's guide", "/sellers-guide/")]))
    page("/home-valuation/", "What's My LBI Home Worth? | Michael Spark",
         "Get a real valuation of your Long Beach Island home from a local Realtor, not an algorithm.",
         f'<section class="wrap narrow"><p class="eyebrow">Home valuation</p><h1>What\'s your LBI home worth?</h1><p class="lede dark">Text me the address. I\'ll walk it and send you a straight number, built from the sales that actually compare.</p><div class="ctas">{btn("sms:" + PHONE_RAW + "&body=Hi%20Michael%2C%20what%27s%20my%20home%20worth%3F%20Address%3A%20", "Text me your address")}{btn(CALENDLY, "Book a 15 minute call", "ghost")}</div></section>',
         crumbs([("Home", "/"), ("Home valuation", "/home-valuation/")]))
    page("/contact/", "Contact Michael Spark | LBI Realtor | Ship Bottom, NJ",
         "Text, call or email Michael Spark, Realtor with SERHANT. The Beach House Group, 256 W 9th St, Ship Bottom, NJ.",
         f'''<section class="wrap narrow"><p class="eyebrow">Contact</p><h1>Let's talk</h1><p class="lede dark">Text is fastest.</p>
<dl class="facts"><dt>Text or call</dt><dd><a href="sms:{PHONE_RAW}">{PHONE}</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Office</dt><dd>{ADDRESS["street"]}, {ADDRESS["city"]}, NJ {ADDRESS["zip"]}</dd><dt>Book a call</dt><dd><a href="{CALENDLY}">15 minutes on my calendar</a></dd></dl></section>''',
         crumbs([("Home", "/"), ("Contact", "/contact/")]))
    page("/home-search/listings/", "Search LBI Homes for Sale | Michael Spark",
         "Search Long Beach Island homes for sale, or text Michael Spark for listings before they hit the big sites.",
         f'<section class="wrap narrow"><p class="eyebrow">Home search</p><h1>Looking for a house on LBI?</h1><p class="lede dark">Text me what you want: town, budget, water. I\'ll send matches, including the ones that never make the big sites.</p><div class="ctas">{btn("sms:" + PHONE_RAW, "Text Michael")}{btn(ZILLOW, "My Zillow profile", "ghost")}</div></section>')
    page("/terms-and-conditions/", "Privacy and Terms | lbidoortotheshore.com",
         "Privacy and terms for lbidoortotheshore.com.",
         f'''<section class="wrap narrow"><h1>Privacy and terms</h1>
<p>This site has no sign-in and no forms. If you text, call or email me, I use what you send only to answer you and help with your real estate questions. I don't sell it.</p>
<p>The site uses Google Fonts. Your browser loads them from Google.</p>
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
