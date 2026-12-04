# data04.py — story data for the 4 December 2026 morning atlas edition.
# Every story was first reported on Friday 4 December 2026 (see RESEARCH.md).
# Fields: region, kicker, headline, summary, scene (drawn-picture key),
# pin (map pin number, 0 = no pin), utc (timeline hour or None).

LEADS = [
    {
        "region": "EUROPE",
        "kicker": "KYIV  •  WAR IN UKRAINE",
        "headline": "KYIV MALL HIT AS RUSSIA STRIKES FOR THIRD DAY",
        "summary": "At least 25 killed across Ukraine; Kyiv declares 4 December a day of mourning.",
        "scene": "kyiv",
        "pin": 1,
        "utc": 3,
    },
    {
        "region": "MARKETS",
        "kicker": "CRYPTO  •  QUANTUM WARNING",
        "headline": "BITCOIN CRASHES 14% TO $51,000",
        "summary": "Lowest since August 2024 after the US quantum-encryption warning; $2bn+ in longs liquidated.",
        "scene": "bitcoin",
        "pin": 2,
        "utc": 14,
    },
    {
        "region": "NORTH AMERICA",
        "kicker": "WASHINGTON  •  SENATE HEARING",
        "headline": "NVIDIA CHIEF GRILLED IN THE SENATE",
        "summary": "Jensen Huang admits an affair and faces questions on chips diverted to China; DOJ subpoenas Nvidia.",
        "scene": "senate",
        "pin": 3,
        "utc": 18,
    },
]

PANELS = [
    {
        "region": "EAST ASIA",
        "headline": "KIM ENDS CHINA VISIT AFTER MEETING XI",
        "summary": "Kim ends his Beijing state visit.",
        "scene": "summit",
        "pin": 4,
        "utc": 8,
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
        "headline": "GUKESH DRAWS GAME 8, TRAILS 3–5",
        "summary": "Champion holds Sindarov; Game 9 today.",
        "scene": "chess",
        "pin": 9,
        "utc": 16,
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
        "region": "NORTH AMERICA",
        "headline": "FORT HOOD EXECUTION PAUSED",
        "summary": "Judge halts firing squad; high court asked to act.",
        "scene": "gavel",
        "pin": 12,
        "utc": 20,
    },
    {
        "region": "AFRICA",
        "headline": "SENEGAL BOAT TRAGEDY PROBED",
        "summary": "Record 15,754 reached Canaries in Nov.",
        "scene": "boat",
        "pin": 13,
        "utc": 15,
    },
    {
        "region": "TECH",
        "headline": "TECH FIRMS URGE AI SECURITY OVERHAUL",
        "summary": "Anthropic delays its next model by six weeks.",
        "scene": "shield",
        "pin": 0,
        "utc": 19,
    },
]

# Digest: one line each, region + headline + short clause.
DIGEST = [
    ("EUROPE", "Zelensky offers a ceasefire along the front line as the Kremlin hopes for talks."),
    ("N. AMERICA", "Trump signs the affordability and jobs act; permit reviews cut to about two years."),
    ("MARKETS", "Fed seen hiking 25bp on 9 Dec — 92% priced; US payrolls due today."),
    ("MARKETS", "Stocks rally for a sixth day; Nikkei up 1.6%, Asia-Pacific leads."),
    ("MARKETS", "Gold hits $3,679.59; silver climbs to $45.43."),
    ("MARKETS", "Strategy shares fall 17%; unrealised Bitcoin loss now $19.7bn."),
    ("MARKETS", "Spot Bitcoin ETFs take in $190m, ending a 10-day outflow streak."),
    ("EUROPE", "UK welfare systems offline after a cyberattack on the benefits department."),
    ("EAST ASIA", "China cracks down on microdrama tropes as the industry booms."),
    ("CULTURE", "Bad Bunny tops Spotify 2026 with nearly 20 billion streams."),
    ("SCIENCE", "Japanese robot solves a Rubik's Cube in 0.0810 seconds — a world record."),
    ("SOUTH ASIA", "Sheikh Hasina says she plans to return to Bangladesh around 16 Dec."),
    ("EUROPE", "Macron urges firms to keep hiring young workers despite AI."),
    ("SOUTH ASIA", "Nepal's August-flood death toll rises to 5,366."),
    ("SOUTH ASIA", "ADB approves a $350m education package for Bangladesh."),
    ("SOUTH ASIA", "Nepal launches Kathmandu Valley Vision 2040."),
    ("EUROPE", "Sweden signals continued strategic partnership with India."),
    ("SPORT", "Gagan Narang elected Indian Olympic Association president."),
    ("SOUTH ASIA", "Flipkart names Rohit Bhagat as new chief executive."),
    ("SOUTH ASIA", "Four tigers found dead at a Maharashtra wildlife sanctuary."),
    ("CULTURE", "India Biennale 2026 opens in New Delhi — 108 days of art."),
    ("MIDDLE EAST", "US issues new security alerts for Kuwait over Houthi and Iran threats."),
    ("EUROPE", "Berlin invites a Russian diplomat while pledging more missiles to Ukraine."),
    ("LATIN AMERICA", "Crime gangs tighten their grip across the Brazilian Amazon."),
]

# Region counts, consolidated into 11 region groups (each story counted once;
# India Biennale counted under South Asia, not Culture).
REGION_COUNTS = [
    ("Europe", 8),
    ("South Asia", 8),
    ("Markets", 6),
    ("N. America", 3),
    ("Middle East", 3),
    ("East Asia", 2),
    ("Africa", 2),
    ("Sport & Culture", 3),
    ("Science & Tech", 2),
    ("Climate", 1),
    ("Latin Am.", 1),
]

# Stories deliberately left out because they are NOT 4 December news.
LEFT_OUT = [
    "Aleutian M7.4 quake + tsunami warning — Sun 29 Nov (a rival lead uses it as 4 Dec news)",
    "Aleutian M5.7 aftershock near Adak — 3 Dec",
    "Sarkozy Libya-conviction appeal verdict — Mon 30 Nov",
    "Italy win fourth straight Davis Cup — Sun 29 Nov",
    "Antonelli wins Qatar Grand Prix — Sun 29 Nov",
    "Beach Boys' Mike Love dies at 85 — Sat 29 Nov",
]

TIMELINE = [
    (3, "Kyiv mall strike in third day of attacks"),
    (5, "M5.5 quake in Turkey's Çorum"),
    (9, "UN: strongest El Niño on record to peak"),
    (11, "India passes women's reservation bills"),
    (14, "Bitcoin crashes 14% to $51,000"),
    (18, "Huang grilled in US Senate"),
    (20, "Fort Hood execution paused"),
]

TOTAL_STORIES = len(LEADS) + len(PANELS) + len(DIGEST)  # 39
PICTURED = len(LEADS) + len(PANELS)  # 15
