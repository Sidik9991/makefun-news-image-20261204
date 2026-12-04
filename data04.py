# data04fd.py — story data for the 4 December 2026 FULL-DAY atlas edition.
# Fresh data, researched 4 Dec 2026 ~13:15 UTC (20:15 WIB) from BBC/Reuters
# wires, market wires and assembly digests. Every story happened on, or was
# first reported on, Friday 4 December 2026 — see RESEARCH-FULLDAY.md for
# the date-boundary notes (Kyiv mall hit, Huang hearing, Sarov fire and the
# Gonzalez landing are framed via their 4 Dec reporting/angle, not as if
# the underlying event itself fell on 4 Dec where it did not).
# Fields mirror data04.py: region, kicker, headline, summary, scene
# (drawn-picture key), pin (map pin number, 0 = no pin), utc (hour or None).
# NOTE: render04.py imports `data04`; to use this file the parent session
# either replaces data04.py with this content or re-points the import.

LEADS = [
    {
        "region": "EUROPE",
        "kicker": "KYIV  •  DAY OF MOURNING",
        "headline": "KYIV MOURNS AFTER THREE DAYS OF STRIKES",
        "summary": "Oasis mall hit kills 4–5; UN counts 33 dead in three days of attacks.",
        "scene": "kyiv",
        "pin": 1,
        "utc": 6,
    },
    {
        "region": "MARKETS",
        "kicker": "CRYPTO  •  QUANTUM FEARS",
        "headline": "BITCOIN SLIDES TOWARD $50,000",
        "summary": "Down 15% in 48 hours on the AI-encryption warning; ETFs see $715.6m outflows.",
        "scene": "bitcoin",
        "pin": 2,
        "utc": 9,
    },
    {
        "region": "LATIN AMERICA",
        "kicker": "CARACAS  •  RETURN FROM EXILE",
        "headline": "GONZÁLEZ RETURNS TO VENEZUELA",
        "summary": "Exiled election winner lands in Caracas after two years; crowds chant 'elections now'.",
        "scene": "flag",
        "pin": 13,
        "utc": 6,
    },
]

PANELS = [
    {
        "region": "EUROPE",
        "headline": "FIVE DIE IN SAROV NUCLEAR CENTRE FIRE",
        "summary": "Fire at arms-research site; no radiation risk.",
        "scene": "nuclear",
        "pin": 14,
        "utc": 3,
    },
    {
        "region": "N. AMERICA",
        "headline": "HUANG GRILLED IN THE SENATE",
        "summary": "Nvidia chief pressed on 'smuggled' chips.",
        "scene": "senate",
        "pin": 3,
        "utc": 18,
    },
    {
        "region": "SOUTH ASIA",
        "headline": "INDIA PASSES WOMEN'S RESERVATION BILLS",
        "summary": "Rajya Sabha clears package 177–65.",
        "scene": "parliament",
        "pin": 5,
        "utc": 11,
    },
    {
        "region": "EAST ASIA",
        "headline": "KIM ENDS CHINA VISIT AFTER MEETING XI",
        "summary": "Kim ends his Beijing state visit.",
        "scene": "summit",
        "pin": 4,
        "utc": 8,
    },
    {
        "region": "CLIMATE",
        "headline": "STRONGEST EL NIÑO ON RECORD TO PEAK",
        "summary": "UN warns it peaks in December–January.",
        "scene": "elnino",
        "pin": 0,
        "utc": 9,
    },
    {
        "region": "EUROPE",
        "headline": "NORWAY OUSTS NOBEL PEACE PRIZE CHAIR",
        "summary": "Committee chair removed in rare move.",
        "scene": "nobel",
        "pin": 6,
        "utc": 12,
    },
    {
        "region": "MIDDLE EAST",
        "headline": "UAE QUITS SUDAN QUAD GROUP",
        "summary": "Emirates withdraws, citing differences on peace.",
        "scene": "desert",
        "pin": 7,
        "utc": 10,
    },
    {
        "region": "AFRICA",
        "headline": "UN SEEKS $2.8BN TO FIGHT HUNGER",
        "summary": "Guterres appeals for the Horn of Africa.",
        "scene": "grain",
        "pin": 8,
        "utc": 13,
    },
    {
        "region": "SPORT",
        "headline": "GAME 9 TODAY AS SINDAROV LEADS 5–3",
        "summary": "Gukesh needs a win in Geneva today.",
        "scene": "chess",
        "pin": 9,
        "utc": 14,
    },
    {
        "region": "MIDDLE EAST",
        "headline": "GAZA STORM KILLS CHILD, WRECKS SHELTERS",
        "summary": "Winter rain damages homes of 5,000 families.",
        "scene": "storm",
        "pin": 10,
        "utc": 6,
    },
    {
        "region": "EUROPE",
        "headline": "QUAKE SHAKES TURKEY'S ÇORUM",
        "summary": "Magnitude 5.5 tremor strikes central Turkey.",
        "scene": "quake",
        "pin": 11,
        "utc": 5,
    },
    {
        "region": "EAST ASIA",
        "headline": "ABBY CHOI VERDICT: EX-HUSBAND GUILTY",
        "summary": "Court convicts ex-husband and in-laws.",
        "scene": "gavel",
        "pin": 15,
        "utc": 4,
    },
]

# Digest: one line each, region + headline + short clause. 26 lines:
# 2 columns x 13 rows (render change: 13 rows, 13 px leading).
DIGEST = [
    ("EUROPE", "Zelensky offers a ceasefire along the front line; Kremlin hopes for talks."),
    ("N. AMERICA", "Trump signs the affordability and jobs act; permit reviews cut to about two years."),
    ("MARKETS", "Fed seen hiking 25bp on 9 Dec — 92% priced; payrolls due 13:30 UTC, ~90k expected."),
    ("MARKETS", "Stocks rally for a sixth day; Nikkei up 1.6%, Asia-Pacific leads."),
    ("MARKETS", "Gold hits $3,679.59; silver climbs to $45.43."),
    ("MARKETS", "Strategy shares fall 17%; Bitcoin ETFs see $715.6m outflows."),
    ("MARKETS", "Oil slides $2.50 on oversupply; Brent $92.94, WTI $84.36."),
    ("MARKETS", "Billionaires' wealth hits a record near $20tn, UBS says."),
    ("EUROPE", "UK welfare systems offline after a cyberattack on the benefits department."),
    ("EUROPE", "Russia summons UK and French envoys over a leaked leaders' call tape."),
    ("EUROPE", "EU states agree a watered-down asylum relocation pool for 2027."),
    ("EUROPE", "Serbia's ruling party to boycott the 27 Dec presidential election."),
    ("MIDDLE EAST", "Hormuz fighting fiercest since summer; Iran said to hit 15 ships, down 3 US drones."),
    ("MIDDLE EAST", "Eisenkot has until Sunday to form a government; Trump: no Iran strike till then."),
    ("N. AMERICA", "Fort Hood firing-squad execution paused; Supreme Court asked to act."),
    ("N. AMERICA", "New York City to ban fast e-bikes after fatal crashes."),
    ("EAST ASIA", "China cracks down on microdrama tropes as the industry booms."),
    ("EAST ASIA", "China proposes rules on people falling in love with robots."),
    ("SOUTH ASIA", "Sheikh Hasina says she plans to return to Bangladesh around 16 Dec."),
    ("SOUTH ASIA", "Nepal's August-flood death toll rises to 5,366."),
    ("SOUTH ASIA", "ADB approves a $350m education package for Bangladesh."),
    ("CULTURE", "Bad Bunny tops Spotify 2026 with nearly 20 billion streams."),
    ("SCIENCE", "Japanese robot solves a Rubik's Cube in 0.0810 seconds — a world record."),
    ("SCIENCE", "Gaia telescope maps the Milky Way in record detail."),
    ("OCEANIA", "Woolworths misled shoppers with fake discounts, Australian court rules."),
    ("LATIN AMERICA", "Crime gangs tighten their grip across the Brazilian Amazon."),
]

# Region counts, consolidated into 13 region groups (each story counted once).
REGION_COUNTS = [
    ("Europe", 9),
    ("Markets", 7),
    ("S. Asia", 4),
    ("N. Am.", 4),
    ("M. East", 4),
    ("E. Asia", 4),
    ("LatAm", 2),
    ("Science", 2),
    ("Africa", 1),
    ("Sport", 1),
    ("Climate", 1),
    ("Culture", 1),
    ("Oceania", 1),
]

# Stories deliberately left out because they are NOT 4 December news
# (same fence as the morning edition; the DATE CHECK box draws these).
LEFT_OUT = [
    "Aleutian M7.4 quake + tsunami warning — Sun 29 Nov (a rival lead uses it as 4 Dec news)",
    "Aleutian M5.7 aftershock near Adak — 3 Dec",
    "Sarkozy Libya-conviction appeal verdict — Mon 30 Nov",
    "Italy win fourth straight Davis Cup — Sun 29 Nov",
    "Antonelli wins Qatar Grand Prix — Sun 29 Nov",
    "Beach Boys' Mike Love dies at 85 — Sat 29 Nov",
]

TIMELINE = [
    (3, "Five die in Sarov nuclear centre fire"),
    (5, "González returns to Venezuela"),
    (8, "Bitcoin slides toward $50,000"),
    (9, "UN: strongest El Niño on record"),
    (11, "India passes women's reservation bills"),
    (13, "US jobs report due; Fed hike 92% priced"),
    (14, "Chess Game 9: Sindarov v Gukesh"),
]

TOTAL_STORIES = len(LEADS) + len(PANELS) + len(DIGEST)  # 41
PICTURED = len(LEADS) + len(PANELS)  # 15
