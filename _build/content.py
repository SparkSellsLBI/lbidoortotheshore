# Content for lbidoortotheshore.com. Edit here, then run: python3 -I _build/build.py
# Rules: no em dashes, no invented numbers. Unknown stays blank ("Confirming").

SITE = "https://lbidoortotheshore.com"
PHONE = "(609) 618-3102"
PHONE_RAW = "+16096183102"
EMAIL = "Mspark@serhant.com"
CALENDLY = "https://calendly.com/lbidoortotheshore/15min"
ZILLOW = "https://www.zillow.com/profile/LBIdoortotheshore"
INSTAGRAM = "https://www.instagram.com/doortotheshore"
FACEBOOK = "https://www.facebook.com/LBIDOORTOTHESHORE"
LINKEDIN = "https://www.linkedin.com/in/lbidoortotheshore"
PHOTO_SITE = "https://www.msparkphoto.com"
ADDRESS = {"street": "256 W 9th St, Unit A", "city": "Ship Bottom", "state": "NJ", "zip": "08008"}
CHECKED = "December 4, 2026"
# Property search lives on the brokerage site (no IDX on this site).
SEARCH_URL = "https://beachhouserealtylbi.com/"

# Images still served from the old Luxury Presence site. To move one in house, save it as
# assets/img/<name>.jpg (or .png): the build uses the local file whenever it exists.
# Run  python3 _build/fetch_assets.py  on your Mac to download them all at once.
LP = "https://media-production.lp-cdn.com/cdn-cgi/image/format=auto%2Cquality=85%2Cwidth=1920/https://media-production.lp-cdn.com/media/"
REMOTE = {
    "logo-white.png": LP + "fwxjv000xkmx9biry2fv",
    "island-map.png": LP + "u6besadddz5qujkpozx5",
    "testimonial-bg.jpg": LP + "eb4snhggvjdkt6v2vchx",
    "testimonial-logo.jpg": LP + "eydk1ozrftffakw69jtd",
    "chat-bg.jpg": LP + "o40dn0ckx30jhioqg1cu",
    "realtor-eho.png": LP + "b2dbc068-c13a-4c2e-931a-bceb95358853",
    "hero-poster.jpg": "https://res.cloudinary.com/luxuryp/videos/f_auto,q_auto/so_0,eo_0/e53feeo7coih0t7tjb4o/beachclip_landingpage.jpg",
    "hero.mp4": "https://res.cloudinary.com/luxuryp/videos/f_mp4,vc_h264,q_auto:best,w_1920,c_limit/e53feeo7coih0t7tjb4o/beachclip_landingpage.mp4",
}
# Photo for each active listing, keyed by street address.
LISTING_PHOTO = {
    "2 E Cumberland Ave": "https://dlajgvw9htjpb.cloudfront.net/cms/4888b504-eb28-4f00-9325-6829b7f0e7d2/NJOC2041298/-6604965022563815296_2048.jpg",
}

# ---------- Town building rules ----------
# Only figures read in each town's own code. "Confirming" means not yet verified.
# Every row gets confirmed with the town zoning office before launch.
TOWN_RULES = {
    "long-beach-township": {
        "height": "Confirming",
        "coverage": "Confirming",
        "note": "Long Beach Township covers most of the island: Loveladies, North Beach, Brant Beach, Haven Beach, Holgate and more. In the township's V and VE flood zones, solid perimeter foundation walls are not allowed. Homes go up on open foundations.",
        "source": "https://ecode360.com/10305826",
        "source_name": "Long Beach Township Code, Ch. 205",
    },
    "harvey-cedars": {
        "height": "32 ft (sloped roof). 24 ft on lots with 30 ft of frontage or less.",
        "coverage": "Building footprint 29% (decks and open porches not counted). All structures more than 12 inches above grade: 33%.",
        "note": "Harvey Cedars measures lot coverage against upland lot area.",
        "source": "https://www.harveycedars.org/documents/Zoning/CHAPTER%2013%20Zoning.pdf",
        "source_name": "Harvey Cedars Code, Ch. 13 Zoning",
    },
    "ship-bottom": {
        "height": "Oceanfront lots: 35 ft. Other residential lots: Confirming.",
        "coverage": "R-2 single family: 35% building coverage, 75% lot coverage.",
        "note": "Ship Bottom splits building coverage (the house) from lot coverage (house plus driveway, patios and other hard surfaces).",
        "source": "https://ecode360.com/35825907",
        "source_name": "Ship Bottom Code, Ch. 16.28 R-2 District",
    },
    "surf-city": {
        "height": "30 ft, and the main building no more than 33 ft above the center line of the street it fronts.",
        "measured": "Center line of the street, for the 33 ft limit.",
        "coverage": "33.3% building coverage.",
        "note": "Elevator shafts and eaves up to 18 inches are not counted toward coverage.",
        "source": "https://ecode360.com/36054386",
        "source_name": "Surf City Code, Ch. 30 Zoning",
    },
    "barnegat-light": {
        "height": "32 ft (amended).",
        "measured": "Crown of the road.",
        "coverage": "33 1/3%.",
        "note": "Barnegat Light is my hometown. Ask me about any street up here.",
        "source": "https://ecode360.com/8932977",
        "source_name": "Barnegat Light Code, Ch. 215 Zoning",
    },
    "beach-haven": {
        "height": "Confirming",
        "coverage": "Confirming",
        "note": "Beach Haven has its own historic district rules on top of zoning in parts of town.",
        "source": "",
        "source_name": "",
    },
}

TOWNS = [
    # slug (keeps the old Luxury Presence address), name, image, rules key, intro
    ("barnegat-light", "Barnegat Light", "town-barnegat-light", "barnegat-light",
     "The north tip of the island. Ol' Barney, Viking Village, the inlet and the commercial fleet. Quiet in the best way, and where I grew up. Buyers here want the bay, the boat and the first light over the inlet."),
    ("love-ladies", "Loveladies", "town-loveladies", "long-beach-township",
     "Big lots and architect-designed homes, oceanfront to bayfront. Loveladies is part of Long Beach Township, so the township's zoning applies. Some of the island's most interesting modern houses live here."),
    ("harvey-cedars", "Harvey Cedars", "town-harvey-cedars", "harvey-cedars",
     "One of the narrowest stretches of the island, so you are never far from either water. Quiet, residential, with a small-town calendar of concerts, crab races and art shows. Harvey Cedars is its own borough with its own height and coverage rules."),
    ("north-beach", "North Beach", "town-north-beach", "long-beach-township",
     "A short run of oceanfront and ocean block homes between Harvey Cedars and Surf City. Part of Long Beach Township. Few listings, and they don't sit long."),
    ("surf-city", "Surf City", "town-surf-city", "surf-city",
     "Central island, walkable, a few minutes from the causeway. Year-round neighbors and a real town feel. A good fit for families who want the beach and the bay without the drive."),
    ("ship-bottom", "Ship Bottom", "", "ship-bottom",
     "Where the causeway lands. The island's front door, and where my office is. Easy on and off, close to everything, with a mix of year-round homes and summer places."),
    ("long-beach-township", "Long Beach Township", "", "long-beach-township",
     "The largest town on the island, in pieces: Loveladies and North Beach up north, Brant Beach, Haven Beach, the Dunes and Holgate down south. One set of township rules across all of it."),
    ("beach-haven", "Beach Haven", "town-beach-haven", "beach-haven",
     "The south end's downtown. Restaurants, the Surflight, Bay Village, and Victorian houses on the side streets. The most going on per block of anywhere on LBI."),
]

# ---------- FAQ ----------
# (section, question, answer html). Answers are short, plain and true.
FAQ = [
    ("Flood zones and FEMA", "What flood zone is my LBI home in?",
     "<p>Look up the address on FEMA's Flood Map Service Center (<a href=\"https://msc.fema.gov/portal/search\">msc.fema.gov</a>). On LBI you will mostly see three zones: <strong>VE</strong> (coastal high hazard, waves), <strong>AE</strong> (flooding without the big wave action) and <strong>X</strong> (lower risk). The zone and the base flood elevation (BFE) on that map drive how high a new home has to sit and what flood insurance costs. Text me the address and I'll pull it for you.</p>"),
    ("Flood zones and FEMA", "What's the difference between a VE zone and an AE zone?",
     "<p>VE is the coastal high hazard area, where FEMA expects breaking waves. New homes there go up on open foundations like pilings, with nothing solid underneath that a wave could push against. Long Beach Township, for one, does not allow solid perimeter foundation walls in V and VE zones. AE zones flood too, but with less wave energy, so the foundation options are wider.</p>"),
    ("Flood zones and FEMA", "What is an elevation certificate, and when do I need one?",
     "<p>An elevation certificate is a FEMA form, filled out by a licensed surveyor, that records how high your lowest floor and equipment sit compared to the base flood elevation. You'll want one:</p><ul><li>When you buy, to price flood insurance. Ask the seller for theirs.</li><li>When you build, usually three times: on the plans, once the foundation is in, and when the house is finished, before your certificate of occupancy (CO).</li></ul>"),
    ("Flood zones and FEMA", "How high does a new house on LBI have to be built?",
     "<p>Every new home has to put its lowest floor at or above the town's design flood elevation. That's FEMA's base flood elevation plus extra height called freeboard, and each town sets it in its flood code. Long Beach Township, for example, sets mapped VE 13 areas at 14 feet NAVD88 plus one foot of freeboard. New Jersey is also moving to a higher state standard for new coastal construction. Its start date has already moved once, so ask me where it stands before you design.</p>"),
    ("Flood zones and FEMA", "What's the 50 percent rule?",
     "<p>If you renovate or repair a home in a flood zone, and the work costs 50 percent or more of the building's market value, FEMA calls it a <em>substantial improvement</em> (or substantial damage after a storm). The whole house then has to meet current flood rules, which often means lifting it. This decides a lot of \"renovate or rebuild\" questions on LBI. Your town's floodplain manager makes the call.</p>"),
    ("Flood zones and FEMA", "Do I need flood insurance on LBI?",
     "<p>If you have a federally backed mortgage and the house is in a high-risk zone (VE or AE), yes, your lender will require it. If you pay cash it's your call, but on a barrier island most owners carry it. A National Flood Insurance Program policy can usually be transferred to the buyer, which can be worth real money. Ask for the seller's current policy and elevation certificate early.</p>"),

    ("Building and renovating", "What's the maximum building height in each LBI town?",
     "<p>Each town sets its own, and where the measurement starts matters as much as the number. Barnegat Light, for example, measures from the crown of the road, so a lot that sits below the road loses usable height and a high lot gains it. Others measure from grade or from the street center line. See the town-by-town table on <a href=\"/building-on-lbi/\">Building on LBI</a>, with a link to each town's code. Always confirm with the town zoning office before you design.</p>"),
    ("Building and renovating", "What's the lot coverage limit on LBI?",
     "<p>Usually around a third of the lot for the house itself, but every town counts it differently. Some count only the building, some count decks, some add a second limit for driveways and patios. The <a href=\"/building-on-lbi/\">Building on LBI</a> page has each town's numbers, straight from their codes.</p>"),
    ("Building and renovating", "Do I need a topographic survey to build?",
     "<p>Plan on it. LBI towns are now asking for a topographic survey with new building plans. A topo map shows the grades and spot elevations across the lot, which feed building height, drainage and flood design. Order it with your boundary survey so your architect has both from day one. The same surveyor can usually handle your elevation certificates through the CO.</p>"),
    ("Building and renovating", "What's the order of surveys and certificates when I build?",
     "<ol><li><strong>Boundary survey</strong>: where the lot lines are.</li><li><strong>Topographic survey</strong>: grades and elevations across the lot.</li><li><strong>Plans</strong> go to the town (and to the state, if a coastal permit applies), with an elevation certificate based on the drawings.</li><li><strong>Foundation</strong> goes in, then a second elevation certificate confirms the height.</li><li><strong>Finished house</strong>: final elevation certificate, final inspections, then your certificate of occupancy.</li></ol>"),
    ("Building and renovating", "Do I need a state permit to build on LBI?",
     "<p>Often, yes. Homes near the ocean and bay can need approval from New Jersey's coastal program (CAFRA, run by NJDEP) on top of the town's zoning and building permits. Your architect or engineer will know which applies to your lot. Budget the time for it.</p>"),
    ("Building and renovating", "Can I tear down and rebuild?",
     "<p>Usually, as long as the new house meets today's zoning and flood rules. Older lots that don't meet the current minimums, or a design that needs more height or coverage than the code allows, go to the town's land use board for a variance. I grew up in a builder's family. Before you buy a teardown, let's walk it with your builder and check what the lot will really allow.</p>"),

    ("Buying on LBI", "Which LBI town is right for me?",
     "<p>Quiet and on the water: Barnegat Light, Loveladies, Harvey Cedars. Walkable and central: Surf City and Ship Bottom. Restaurants, theater and things to do: Beach Haven. Lots of choice in one township: Long Beach Township. See the <a href=\"/neighborhoods/\">town guides</a>, then let's drive it together.</p>"),
    ("Buying on LBI", "Oceanfront, ocean block, bayfront or lagoon: what's the difference?",
     "<p><strong>Oceanfront</strong> sits on the dune. <strong>Ocean block</strong> is the block between the boulevard and the beach. <strong>Bayfront</strong> sits on Barnegat Bay with the sunsets. <strong>Lagoon</strong> homes have a dock on a canal off the bay, built for boaters. Each one prices, insures and builds differently, and flood zones change street to street.</p>"),
    ("Buying on LBI", "Can I rent out my LBI home?",
     "<p>Many owners do. Each town has its own rental registration, inspection and permit rules, and they change. Tell me how you plan to use the house and I'll point you to the towns and streets that fit.</p>"),
    ("Buying on LBI", "Can I buy on LBI if I don't live nearby?",
     "<p>Yes. Second-home buyers do it all the time. I'm a published real estate photographer and FAA-licensed drone pilot, so I can send you real video and aerials of a house and its street before you make the drive.</p>"),

    ("Selling on LBI", "What's my LBI home worth?",
     "<p>Text me the address. I'll walk the house, pull the recent sales that matter, and give you a straight number. No automatic estimate. Those miss what makes an island house different, like the flood zone, the elevation and the view.</p>"),
    ("Selling on LBI", "Who photographs my listing?",
     "<p>I do. I shoot interiors, twilights and drone aerials for my own listings, and for builders, designers and other agents across the island. Your house gets marketed by the same eye that sees it in person. See my work at <a href=\"https://www.msparkphoto.com\">msparkphoto.com</a>.</p>"),
]

TESTIMONIALS = [
    ("Frank R.", "Mike and his team were incredible to work with. Not only was he able to list my house for more than we thought was possible, but he and his wonderful team were able to get us a cash offer nearly 10% higher than the listing. Not only is Mike a professional realtor with excellent communication skills; but he's also a phenomenal photographer. Our pictures and edited video of our home almost made us want to stay! It was easily the reason why our home had multiple offers within hours. We look forward to using Mike and his team with the future purchase of our next home!"),
]

# From his live site's Past Sales page (2026-12-04).
PAST_SALES = [
    ("356 Dusty Miller Dr", "Long Beach Township", "5 bd, 4 ba, 3,226 sq ft", "$3,799,000"),
    ("47 Harbor Ln", "Long Beach Township", "5 bd, 5 ba, 3,664 sq ft", "$3,100,000"),
    ("115 W Kimberly Ave", "Long Beach Township", "6 bd, 5 ba, 3,443 sq ft", "$2,999,999"),
    ("46 S 2nd St", "Surf City", "4 bd, 4 ba, 2,613 sq ft", "$2,295,000"),
    ("6801 Norfolk Pl", "Harvey Cedars", "4 bd, 3 ba, 3,150 sq ft", "$2,205,000"),
    ("33 W 87th St", "Long Beach Township", "4 bd, 3 ba, 2,184 sq ft", "$2,100,000"),
]

ACTIVE = [
    ("2 E Cumberland Ave", "Harvey Cedars", "5 bd, 5 ba, 3,126 sq ft", "$3,999,999"),
]
