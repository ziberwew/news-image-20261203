# Story data for "The World in One Day" - Thursday 3 December 2026 (UTC day).
# Every item was verified against wire/front-page reporting on 4 Dec 2026
# (Reuters, AP, BBC, NYT, Le Monde, CNBC, SCMP, NSA, Just Security).
# Confidence labels follow the council legend: OFFICIAL / CONFIRMED / REPORTED
# / CLAIM / ONGOING. Numbers are only those the cited sources printed.
# Tolls differ by outlet and scope - the DATE CHECK box says so.
# Supreme Court arguments on rifle bans were heard Wed 2 Dec; Thursday's
# news is the justices' signals, and the DATE CHECK box says so too.

DATE_LINE = "THURSDAY, 3 DECEMBER 2026"
PAPER_NAME = "THE WORLD IN ONE DAY"
TAGLINE = "The whole day on one page - every story checked, every claim labelled."

STATS = [
    ("KYIV MALL HIT", "5 killed", "53 injured, Kyiv region"),
    ("SYRIA OFFICERS", "4 killed", "navy chief dies in Saudi drill"),
    ("BITCOIN", "2-yr low", "slumps as NSA urges new crypto"),
    ("NOVEMBER HEAT", "warmest", "November on record, AP"),
    ("GAZA FORCE", "500 troops", "may deploy in 60 days"),
    ("WEST PAPUA", "37 dead", "unrest toll rises"),
]

TIMELINE = [
    ("OVERNIGHT", "Houthi missile debris hits central Riyadh"),
    ("EARLY", "Russian strike hits Kyiv mall; 5 killed"),
    ("MORNING", "Huang tells senators Nvidia chips are smuggled"),
    ("MIDDAY", "Senate backs release of more Epstein files"),
    ("AFTERNOON", "Justices signal doubt on AR-15 bans"),
    ("EVENING", "Bitcoin slides to a two-year low"),
    ("NIGHT", "Europa Clipper slingshots past Earth"),
    ("LATE", "Norway ousts Nobel committee chair"),
]

LEADS = [
    {
        "n": 1, "region": "EUROPE", "scene": "mall",
        "headline": "Russian strike hits a Kyiv shopping mall; at least five killed",
        "body": "Kyiv's mayor said at least four people were killed when a Russian "
                "strike hit a shopping centre in the Obolon district on Thursday "
                "morning; officials later put the toll at five, with 53 injured "
                "around the capital. The blast also damaged the German embassy and "
                "the area around the opera house. Kyiv will mourn on Friday.",
        "why": "A mall, an opera house and an embassy in one morning's strikes - "
               "the third diplomatic mission hit in under two weeks.",
        "tag": "CONFIRMED", "source": "AP / Reuters",
    },
    {
        "n": 2, "region": "SCIENCE-TECH", "scene": "chip",
        "headline": "Huang admits Nvidia chips are being smuggled, apologises to senators",
        "body": "Nvidia chief Jensen Huang told senators he believes the company's "
                "AI chips are being smuggled, and apologised for his affairs, as "
                "lawmakers said the firm's top lawyer contradicted him in separate "
                "closed-door testimony about chip sales and China. Documents reviewed "
                "by CNBC say Nvidia chips trained an Iranian-owned satellite AI.",
        "why": "The admission lands as Congress weighs new controls - and as the "
               "same chips are reported in a satellite AI aimed at US bases.",
        "tag": "CONFIRMED", "source": "Reuters / AP / CNBC",
    },
    {
        "n": 3, "region": "MIDDLE EAST", "scene": "tanker",
        "headline": "Tanker hits a mine leaving Hormuz; Iran says it struck ships and drones",
        "body": "Iran's Revolutionary Guard Navy said an oil tanker exploded and "
                "caught fire after hitting a sea mine while leaving the Strait of "
                "Hormuz through what the Guard calls the unauthorised southern "
                "route, covertly and under US air cover. Tehran also said it hit "
                "ships and American drones in the strait as Washington weighs a reply.",
        "why": "A mine in the world's busiest oil chokepoint - and both sides "
               "describing the same strait in opposite terms.",
        "tag": "REPORTED", "source": "Reuters / NYT",
    },
]

GRID = [
    (4, "MIDDLE EAST", "Eisenkot's bid to oust Netanyahu pushes past last-minute hurdles",
     "Bennett's six faction partners break with him and will negotiate directly with the PM-elect.", "CONFIRMED"),
    (5, "AMERICAS", "Senate unanimously backs forcing out more Epstein files",
     "Voice vote lets state attorneys general and victims sue for the records, a day after the House.", "OFFICIAL"),
    (6, "AMERICAS", "Supreme Court seems sceptical of bans on AR-15-style rifles",
     "Justices heard two major Second Amendment cases; a ruling against the bans would put others at risk.", "REPORTED"),
    (7, "EUROPE", "Russia summons UK and French envoys over a dubious call transcript",
     "Moscow claims a recording of Macron and Burnham plotting Ukraine aid; London and Paris call it fake.", "REPORTED"),
    (8, "MIDDLE EAST", "Syria's navy commander among four officers killed in Saudi drill",
     "Officials blame an error in a training exercise; a Houthi strike is also blamed, AP is told.", "REPORTED"),
    (9, "GLOBAL", "November heat shatters records at levels models did not expect for years",
     "Earth's average November temperature soared to a record, AP reports on Thursday morning.", "CONFIRMED"),
    (10, "MARKETS", "Bitcoin slumps to a two-year low as Big Tech backs the NSA's crypto call",
     "The NSA urges an immediate move to post-quantum cryptography; tech firms back the upgrade.", "REPORTED"),
    (11, "EUROPE", "End of Sanchez's tenure in Spain thrills Trump and Europe's far right",
     "The prime minister stepped down this week, reshaping Europe's political map, Reuters reports.", "REPORTED"),
    (12, "ASIA-PACIFIC", "China hosts Taiwan opposition after election setback, repeats reunification call",
     "Beijing invites the opposition as state planemaker AVIC unveils a light stealth fighter.", "CONFIRMED"),
]

INDEX = [
    (13, "MIDDLE EAST", "Gaza force chief: up to 500 troops could deploy within 60 days, from Rafah"),
    (14, "EUROPE", "Norway ousts the Nobel committee chair"),
    (15, "MIDDLE EAST", "Houthi missile debris hits central Riyadh"),
    (16, "AMERICAS", "Army review: every effort made despite radars missing the Kuwait drone"),
    (17, "ASIA-PACIFIC", "Treasury cuts off Pakistani lender UBL's UAE branches over Iran sanctions"),
    (18, "ASIA-PACIFIC", "Nvidia chips trained an Iranian-owned satellite AI, documents show"),
    (19, "AMERICAS", "Carney concedes Canada will miss its 2030 climate target"),
    (20, "AFRICA", "Drone strike hits a UN guesthouse in Nyala, South Darfur"),
    (21, "AFRICA", "Ethiopia clears the way for Abiy to become president"),
    (22, "ASIA-PACIFIC", "At least 37 dead in West Papua unrest"),
    (23, "AMERICAS", "Salvadoran and Haitian forces retake sites in Carrefour; Gonzalez returns"),
    (24, "MIDDLE EAST", "Beirut clashes enter a third day; Gaza hospitals have days of fuel left"),
    (25, "SCIENCE-TECH", "NASA's Europa Clipper slingshots past Earth on its way to Jupiter"),
    (26, "AFRICA", "41 elephants found dead in Botswana, apparently from lack of water"),
    (27, "EUROPE", "Vatican finds 'exploding' caseload of clergy abused by superiors"),
    (28, "AMERICAS", "Trump called Schumer to offer congratulations"),
    (29, "ASIA-PACIFIC", "What we know about China's recent test of a space weapon"),
    (30, "SCIENCE-TECH", "Perplexity caught an autonomous AI hacker trying to steal tokens"),
    (31, "SCIENCE-TECH", "NSA advises immediate transition to post-quantum cryptography"),
    (32, "AMERICAS", "Ocean County mourns an officer and two children after shootings"),
    (33, "EUROPE", "Rubio told NATO Russia isn't serious about peace; warns war could spread"),
    (34, "OCEANIA", "Cyclone Xavier re-forms; icebreaker Polar Star heads for McMurdo"),
    (35, "SCIENCE-TECH", "Megaspeed: $13.3bn in deals for export-controlled Nvidia hardware"),
    (36, "MIDDLE EAST", "Iran criticises Guterres for calling the war a 'miscalculation'"),
]

REGIONS = [
    ("EUROPE", 6), ("MIDDLE EAST", 7), ("AFRICA", 3), ("AMERICAS", 7),
    ("ASIA-PACIFIC", 5), ("MARKETS", 1), ("SCIENCE-TECH", 5), ("OCEANIA", 1),
    ("GLOBAL", 1),
]

# (number, lon, lat) for the 12 pictured stories on the map (1-3 leads, 4-12 grid).
PINS = [
    (1, 30.5, 50.4), (2, -77.0, 38.9), (3, 56.5, 26.5), (4, 34.8, 31.0),
    (5, -77.0, 38.9), (6, -77.0, 38.9), (7, 37.6, 55.7), (8, 46.7, 24.6),
    (9, 0.0, 0.0), (10, -74.0, 40.7), (11, -3.7, 40.4), (12, 121.5, 25.0),
]

DATE_CHECK = ("Day covered: Thursday 3 December 2026 (UTC). Supreme Court "
              "arguments on rifle bans were heard Wednesday 2 Dec - Thursday's "
              "news is the justices' signals. Kyiv tolls differ by outlet and "
              "scope: AP reports 5 killed at the mall, Le Monde counts 25 killed "
              "across Ukraine that day. Stories from 2 Dec or earlier are left out.")

LEGEND = [
    ("OFFICIAL", "said by an authority on record"),
    ("CONFIRMED", "verified by the source named"),
    ("REPORTED", "reported, not independently verified"),
    ("CLAIM", "one side's assertion, disputed"),
    ("ONGOING", "still unfolding at press time"),
]

FOOTER = ("Sources: Reuters, AP, BBC, NYT, Le Monde, CNBC, SCMP, NSA, Just Security. "
          "Rendered locally by render.py; main.py only copies entry.png to /output. "
          "No network, no photographs - scenes are drawn.")
