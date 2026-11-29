#!/usr/bin/env python3
"""Draw the front page of THE SATURDAY GLOBE for Saturday 28 November 2026.

One image, 1024x1024, drawn entirely in code with Pillow: 36 stories from
Saturday 28 November 2026 (events that happened, or were first reported,
that day), a world map with numbered pins, region tabs, a number strip and
a DATE CHECK box fencing off earlier days' news.

Deterministic: no randomness, no clock, no network. Two runs produce
byte-identical PNGs. If Pillow is unavailable, the committed entry.png
beside this file is copied to /output/entry.png instead.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
W, H = 1024, 1024

PAPER = (250, 246, 236)
INK = (24, 24, 24)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
NAVY = (28, 52, 96)
BLUE = (70, 110, 160)
SEA = (198, 222, 236)
LAND = (232, 219, 190)
LAND_EDGE = (150, 135, 105)
GREY = (110, 110, 108)
LIGHT = (238, 232, 220)
RULE = (24, 24, 24)

# ---------------------------------------------------------------- stories
# (number, headline, body, source, region)
LEADS = [
    (1, "Blast beside Afghan school kills 10",
     "An explosion at a mining-explosives depot beside a middle school in "
     "Asadabad, Kunar, killed 10 people, most of them students, and wounded "
     "about 110. Officials blamed negligence at the depot.",
     "AP / Reuters", "ASIA"),
    (2, "Russia claims record 1,246 drones downed",
     "Moscow says its air defences shot down 1,246 Ukrainian drones "
     "overnight, a record claim. Kyiv says nine civilians were killed and "
     "offers a Black Sea ceasefire so grain can flow.",
     "Reuters", "EUROPE"),
    (3, "Taiwan votes as China sends 33 jets",
     "Taiwan held local elections in 22 cities and counties, with a vote on "
     "reversing its nuclear-free policy, as China flew 33 warplanes and "
     "sailed eight warships around the island.",
     "AP / Reuters", "ASIA"),
]

FEATURES = [
    (4, "Houthi missile at Riyadh shot down",
     "Saudi air defences intercepted a Houthi cruise missile aimed at the "
     "capital, the third weapon type fired at the kingdom in 72 hours.",
     "AFP / SPA", "MIDDLE EAST"),
    (5, "Israeli strike kills two MSF staff in Gaza",
     "An Israeli strike killed two Médecins Sans Frontières staff outside a "
     "clinic in Gaza City; a strike on Nasser Hospital killed at least six.",
     "Reuters / BBC", "MIDDLE EAST"),
    (6, "Victoria landslide ends 12 years of Labor",
     "Australia's conservatives swept Victoria's state election. Liberal "
     "leader Jess Wilson will become the state's first popularly elected "
     "female premier.",
     "ABC / AAP", "OCEANIA"),
    (7, "Germany passes record €556bn budget",
     "The Bundestag approved a record 2027 budget by 317 votes to 260, "
     "with €210.4bn in new borrowing, the second-highest since the war.",
     "Reuters", "EUROPE"),
    (8, "Kenya cult leader guilty of 123 deaths",
     "Doomsday preacher Paul Mackenzie was found guilty of the manslaughter "
     "of 123 followers he told to fast to death in Shakahola forest.",
     "AP", "AFRICA"),
    (9, "Myanmar airstrike hits wedding, kills ~20",
     "A military airstrike on a wedding venue in a conflict area killed "
     "about 20 people, witnesses said. A school was also hit.",
     "Reuters", "ASIA"),
    (10, "Peru helicopter crash kills eight",
     "A Peruvian Air Force helicopter crashed during a rescue mission in "
     "the remote VRAEM valley. The pilot was the sole survivor.",
     "AP", "AMERICAS"),
    (11, "Tirana clashes on Independence Day",
     "Police used tear gas and water cannon as a student-led protest "
     "demanding PM Edi Rama's resignation turned violent.",
     "Reuters / AP", "EUROPE"),
    (12, "Macy's parade returns after rain delay",
     "The 100th Macy's Thanksgiving Day Parade marched on Saturday, a day "
     "late, after rain and high winds forced an unprecedented postponement.",
     "AP", "AMERICAS"),
    (13, "Black Friday: $9.7bn spent online",
     "US online Black Friday spending reached $9.7bn by Friday evening; "
     "Adobe put Thanksgiving Day online sales at $7.1bn, up 10.4%.",
     "Adobe / AP", "AMERICAS"),
]

ALSO = [
    (14, "Spain votes Sunday; right leads polls", "Reuters", "EUROPE"),
    (15, "EU defers €45bn Ukraine loan to year-end", "AP", "EUROPE"),
    (16, "Zelenskyy hits Trump's 'friendship' with Putin", "AP", "EUROPE"),
    (17, "Estonia to shut Russia border from 1 Dec", "Reuters", "EUROPE"),
    (18, "Russia commissions nuclear sub Perm", "Reuters", "EUROPE"),
    (19, "S&P cuts France's outlook to negative", "S&P", "EUROPE"),
    (20, "Italy reach Davis Cup final", "AP", "EUROPE"),
    (21, "Trump unsure if Putin will join G20", "Reuters", "AMERICAS"),
    (22, "NY Senate leader dies suddenly at 76", "AP", "AMERICAS"),
    (23, "Cyberattack halts part of US uranium plant", "Reuters", "AMERICAS"),
    (24, "El Niño floods strike Peru and Ecuador", "Reuters", "AMERICAS"),
    (25, "Eight bodies found on migrant boat", "AP", "EUROPE"),
    (26, "Falklands drilling bid rejected 18–3", "ITLOS / Reuters", "AMERICAS"),
    (27, "Netanyahu offers rotating premiership", "Reuters", "MIDDLE EAST"),
    (28, "Iran digs underground nuclear site", "Reuters", "MIDDLE EAST"),
    (29, "US Treasury shuts crime portals after breach", "Reuters", "AMERICAS"),
    (30, "Taiwan lifts growth forecast to 13.28%", "Reuters", "ASIA"),
    (31, "UN chief urges global AI rules in a year", "UN", "GLOBAL"),
    (32, "OpenAI claims nine maths breakthroughs", "OpenAI", "GLOBAL"),
    (33, "Sudan RSF kills 19 in Blue Nile strikes", "Reuters", "AFRICA"),
    (34, "UN warns hunger to deepen in Middle East", "UN", "MIDDLE EAST"),
    (35, "UN peacekeepers prepare to leave Lebanon", "AP", "MIDDLE EAST"),
    (36, "Altria weighs cash bid for Imperial", "Reuters", "GLOBAL"),
]

REGIONS = [("GLOBAL", 3), ("EUROPE", 11), ("AMERICAS", 9),
           ("MIDDLE EAST", 6), ("ASIA", 4), ("AFRICA", 2), ("OCEANIA", 1)]

NUMBERS = [("1,246", "drones Moscow says it downed"),
           ("10", "students killed in Kunar blast"),
           ("€556bn", "Germany's record 2027 budget"),
           ("$9.7bn", "US online Black Friday sales"),
           ("123", "deaths in Kenya cult verdict"),
           ("33", "Chinese warplanes near Taiwan")]

# (number, lon, lat)
PINS = [(1, 67.0, 35.0), (2, 30.5, 50.5), (3, 121.0, 25.0),
        (4, 46.7, 24.6), (5, 34.5, 31.5), (6, 145.0, -37.8),
        (7, 13.4, 52.5), (8, 39.7, -4.0), (9, 96.0, 21.0),
        (10, -73.0, -12.0), (11, 19.8, 41.3), (12, -74.0, 40.7),
        (14, -3.7, 40.4), (28, 51.4, 35.7)]

DATE_CHECK = [
    ("27 NOV (FRI)", "US tariffs on 14 economies · Russian missiles hit Kyiv "
     "mall, 7 hurt · Thanksgiving storm knocks out power · Ebola passes "
     "12,021 in DR Congo · EU summit fails on Ukraine loan · Wall St roars "
     "back · Trump calls GDP figures 'fake' · Air Force cloud breached · "
     "US disables ship Pacific Archer"),
    ("EARLIER", "26 NOV: Shenzhou-24 · Huawei · Macy's parade postponed · "
     "Cairo · Netanyahu Case 4000 · SpaceX 1m satellites · 25 NOV: NATO "
     "oath · Sanofi–Insmed $41bn · 24 NOV: Nvidia halts AI shipments · "
     "De Cos to lead ECB · 23 NOV: Nvidia +31% · AWACS · Cikande · 22 NOV: "
     "COP31 · 20 NOV: Anthropic IPO · GTA VI"),
]

# Rough continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 24),
     (-115, 30), (-120, 34), (-125, 40), (-125, 49), (-130, 55),
     (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 64), (-30, 68), (-22, 70), (-30, 76),
     (-55, 76), (-60, 74)],
    # South America
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -27), (-55, -35), (-65, -41),
     (-70, -50), (-74, -53), (-73, -44), (-72, -30), (-70, -18),
     (-77, -12), (-80, -4)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
     (32, 70), (40, 68), (44, 68), (40, 60), (32, 55), (28, 46),
     (23, 40), (19, 42), (12, 44), (8, 44), (3, 43), (-2, 37), (-6, 36)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-1, 51)],
    # Africa
    [(-6, 35), (-10, 31), (-17, 15), (-17, 12), (-12, 8), (-8, 5),
     (6, 4), (9, -1), (12, -5), (13, -12), (12, -18), (16, -28),
     (20, -35), (26, -34), (32, -26), (35, -18), (40, -11), (41, -2),
     (46, 0), (51, 11), (48, 11), (44, 13), (40, 15), (38, 18),
     (35, 22), (32, 31), (25, 32), (19, 33), (10, 34)],
    # Asia
    [(32, 36), (36, 36), (40, 38), (44, 39), (48, 30), (50, 29),
     (54, 26), (57, 25), (61, 25), (66, 25), (70, 24), (72, 20),
     (76, 10), (80, 8), (80, 13), (85, 19), (89, 22), (91, 22),
     (93, 16), (95, 15), (98, 10), (100, 8), (103, 2), (104, 1),
     (100, 7), (98, 12), (94, 17), (92, 21), (88, 22), (85, 20),
     (80, 15), (77, 8), (75, 12), (73, 16), (70, 20), (66, 25),
     (61, 25), (57, 27), (54, 29), (52, 29), (50, 30), (48, 30),
     (44, 29), (42, 33), (39, 36)],
    # Indonesia
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -4), (135, -3), (140, -8), (138, -2), (132, 0),
     (128, 2), (122, 0), (118, 2), (112, 1), (105, 3), (100, 5)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (147, -39), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
     (141, 41), (142, 44), (140, 42), (139, 38), (136, 35), (133, 34)],
    # New Zealand
    [(167, -45), (170, -42), (174, -41), (176, -38), (178, -38),
     (174, -41), (170, -44)],
]


def draw():
    from PIL import Image, ImageDraw, ImageFont

    def font(name, size):
        return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)

    f_name = font("DejaVuSerif-Bold.ttf", 46)
    f_date = font("DejaVuSans-Bold.ttf", 12)
    f_num = font("DejaVuSerif-Bold.ttf", 21)
    f_numlab = font("DejaVuSans.ttf", 9)
    f_lead_h = font("DejaVuSerif-Bold.ttf", 17)
    f_lead_b = font("DejaVuSans.ttf", 11)
    f_src = font("DejaVuSans-Bold.ttf", 9)
    f_feat_h = font("DejaVuSans-Bold.ttf", 12)
    f_feat_b = font("DejaVuSans.ttf", 11)
    f_sect = font("DejaVuSans-Bold.ttf", 12)
    f_also = font("DejaVuSans.ttf", 10)
    f_also_b = font("DejaVuSans-Bold.ttf", 10)
    f_tab = font("DejaVuSans-Bold.ttf", 11)
    f_tab_n = font("DejaVuSans.ttf", 11)
    f_dc_t = font("DejaVuSans-Bold.ttf", 11)
    f_dc = font("DejaVuSans.ttf", 10)
    f_foot = font("DejaVuSans.ttf", 10)
    f_pin = font("DejaVuSans-Bold.ttf", 9)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    def wrap(text, fnt, width):
        words, lines, cur = text.split(), [], ""
        for w_ in words:
            trial = (cur + " " + w_).strip()
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w_
        if cur:
            lines.append(cur)
        return lines

    def text_block(x, y, lines, fnt, fill=INK, leading=None):
        lh = leading or int(fnt.size * 1.32)
        for i, line in enumerate(lines):
            d.text((x, y + i * lh), line, font=fnt, fill=fill)
        return y + len(lines) * lh

    def hline(y, x0=16, x1=1008, width=2, fill=RULE):
        d.line([(x0, y), (x1, y)], fill=fill, width=width)

    # ---------------------------------------------------------- masthead
    d.text((16, 8), "THE SATURDAY GLOBE", font=f_name, fill=INK)
    d.text((16, 58), "SATURDAY, 28 NOVEMBER 2026  ·  36 STORIES FROM ONE DAY  ·  ALL SOURCED",
           font=f_date, fill=DARKRED)
    d.text((1008, 58), "ONE PAGE", font=f_date, fill=INK, anchor="ra")
    hline(76, width=3)

    # ------------------------------------------------------- number strip
    seg = 992 / 6
    for i, (val, lab) in enumerate(NUMBERS):
        x = 16 + i * seg
        d.text((x + 6, 79), val, font=f_num, fill=DARKRED)
        d.text((x + 6, 101), lab, font=f_numlab, fill=GREY)
        if i:
            d.line([(x, 82), (x, 106)], fill=(200, 192, 178), width=1)
    hline(112, width=1)

    # -------------------------------------------------------------- leads
    colw = (992 - 24) / 3
    for ci, (num, head, body, src, region) in enumerate(LEADS):
        x0 = 16 + ci * (colw + 12)
        y0 = 120
        # illustration panel
        panel = (int(x0), y0, int(x0 + colw), y0 + 96)
        if num == 1:
            d.rectangle(panel, fill=(233, 226, 214))
            # school building
            d.rectangle([panel[0] + 30, panel[1] + 52, panel[0] + 150, panel[1] + 96],
                        fill=(196, 178, 150), outline=INK, width=2)
            d.polygon([(panel[0] + 24, panel[1] + 54), (panel[0] + 90, panel[1] + 30),
                       (panel[0] + 156, panel[1] + 54)], fill=DARKRED)
            for wx in (44, 74, 104, 128):
                d.rectangle([panel[0] + wx, panel[1] + 64, panel[0] + wx + 12,
                             panel[1] + 78], fill=(60, 80, 110))
            # smoke plume
            for cx, cy, r in ((210, 30, 16), (228, 18, 20), (250, 32, 14),
                              (218, 44, 12)):
                d.ellipse([panel[0] + cx - r, panel[1] + cy - r,
                           panel[0] + cx + r, panel[1] + cy + r],
                          fill=(120, 116, 110))
            for cx, cy, r in ((236, 26, 8), (252, 38, 6)):
                d.ellipse([panel[0] + cx - r, panel[1] + cy - r,
                           panel[0] + cx + r, panel[1] + cy + r],
                          fill=(230, 120, 40))
            # sparks at the base of the plume
            for sx, sy in ((196, 48), (206, 56), (214, 44), (188, 62)):
                d.ellipse([panel[0] + sx - 2, panel[1] + sy - 2,
                           panel[0] + sx + 2, panel[1] + sy + 2],
                          fill=(230, 120, 40))
            # debris
            for px, py in ((170, 60), (190, 70), (200, 52), (160, 78)):
                d.ellipse([panel[0] + px - 2, panel[1] + py - 2,
                           panel[0] + px + 2, panel[1] + py + 2], fill=INK)
        elif num == 2:
            d.rectangle(panel, fill=(38, 52, 84))
            # radar arcs
            for r in (22, 40, 58):
                d.arc([panel[0] + 150 - r, panel[1] + 90 - r,
                       panel[0] + 150 + r, panel[1] + 90 + r],
                      start=180, end=360, fill=(140, 170, 210), width=1)
            # drones
            for dx, dy, s in ((60, 26, 1.0), (130, 52, 0.8), (200, 20, 1.0),
                              (250, 58, 0.7), (90, 70, 0.7)):
                bx, by = panel[0] + dx, panel[1] + dy
                d.ellipse([bx - 9 * s, by - 3, bx + 9 * s, by + 3], fill=(230, 230, 230))
                d.ellipse([bx - 2, by - 5, bx + 2, by + 5], fill=(230, 230, 230))
                for ox in (-11, 11):
                    d.ellipse([bx + ox * s - 3, by - 9, bx + ox * s + 3, by - 3],
                              fill=(180, 190, 200))
            # dashed flight path
            for i in range(0, 200, 14):
                d.line([(panel[0] + 30 + i, panel[1] + 84 - i * 0.18),
                        (panel[0] + 38 + i, panel[1] + 84 - (i + 8) * 0.18)],
                       fill=(230, 200, 80), width=2)
        else:
            d.rectangle(panel, fill=(226, 236, 226))
            # ballot box
            d.rectangle([panel[0] + 90, panel[1] + 34, panel[0] + 210, panel[1] + 92],
                        fill=NAVY, outline=INK, width=2)
            d.rectangle([panel[0] + 128, panel[1] + 30, panel[0] + 172, panel[1] + 36],
                        fill=(255, 255, 255))
            # a ballot slip sliding into the slot
            d.polygon([(panel[0] + 140, panel[1] + 32), (panel[0] + 148, panel[1] + 8),
                       (panel[0] + 158, panel[1] + 10), (panel[0] + 152, panel[1] + 32)],
                      fill=(255, 255, 255), outline=INK)
            d.line([(panel[0] + 146, panel[1] + 16), (panel[0] + 152, panel[1] + 17)],
                   fill=INK, width=1)
            d.text((panel[0] + 150, panel[1] + 58), "VOTE", font=f_src,
                   fill=(255, 255, 255), anchor="mm")
            # queue of voters
            for i, qx in enumerate((30, 52, 74)):
                d.ellipse([panel[0] + qx - 5, panel[1] + 62,
                           panel[0] + qx + 5, panel[1] + 72], fill=INK)
                d.rectangle([panel[0] + qx - 5, panel[1] + 72,
                             panel[0] + qx + 5, panel[1] + 92],
                            fill=(90, 110, 140) if i != 1 else DARKRED)
            # small sun / flag
            d.ellipse([panel[0] + 268, panel[1] + 14, panel[0] + 296, panel[1] + 42],
                      fill=(230, 180, 60))
        d.rectangle(panel, outline=INK, width=1)
        # headline + body + source
        y = y0 + 104
        y = text_block(x0, y, wrap(head, f_lead_h, colw), f_lead_h, leading=20)
        y = text_block(x0, y + 3, wrap(body, f_lead_b, colw), f_lead_b, leading=14)
        d.text((x0, y + 3), "%s  ·  %s" % (src, region), font=f_src, fill=DARKRED)
    hline(336, width=1)

    # ----------------------------------------------------------- features
    d.text((16, 342), "THE DAY IN BRIEF", font=f_sect, fill=DARKRED)
    fcolw = (992 - 16) / 2
    for fi, (num, head, body, src, region) in enumerate(FEATURES):
        col = fi % 2
        row = fi // 2
        x0 = 16 + col * (fcolw + 16)
        y0 = 360 + row * 40
        d.text((x0, y0), "%d." % num, font=f_feat_h, fill=DARKRED)
        d.text((x0 + 26, y0), head, font=f_feat_h, fill=INK)
        blines = wrap(body, f_feat_b, fcolw - 26)
        text_block(x0 + 26, y0 + 15, blines[:2], f_feat_b, leading=13)
    hline(562, width=1)

    # -------------------------------------------------------------- map
    d.text((16, 568), "WHERE IT HAPPENED — 14 PLACES", font=f_sect, fill=DARKRED)
    mx0, my0, mw, mh = 16, 586, 684, 114
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=SEA, outline=INK, width=1)

    def mx(lon):
        return mx0 + (lon + 180.0) * mw / 360.0

    def my(lat):
        return my0 + (85.0 - lat) * mh / 145.0

    for poly in CONTINENTS:
        pts = [(mx(lon), my(lat)) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # equator + graticule hints
    d.line([(mx0, my(0)), (mx0 + mw, my(0))], fill=(170, 190, 205), width=1)
    # Crowded Europe / Middle East pins get a leader line to an offset
    # badge so no two badges overlap; the rest sit on their true point.
    OFFSETS = {2: (-16, -13), 11: (-18, 9), 7: (-4, -15), 14: (-16, 11),
               5: (-13, 13), 28: (13, -13), 1: (15, -7), 4: (11, 13)}
    for num, lon, lat in PINS:
        px, py = mx(lon), my(lat)
        ox, oy = OFFSETS.get(num, (0, 0))
        bx, by = px + ox, py + oy
        if (ox, oy) != (0, 0):
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
            d.line([(px, py), (bx, by)], fill=RED, width=1)
        d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((bx, by), str(num), font=f_pin, fill=(255, 255, 255), anchor="mm")

    # region tabs, right of the map
    tx = 716
    d.text((tx, 568), "BY REGION", font=f_sect, fill=DARKRED)
    for i, (name, count) in enumerate(REGIONS):
        y = 588 + i * 16
        d.text((tx, y), name, font=f_tab, fill=INK)
        d.text((1008, y), str(count), font=f_tab_n, fill=DARKRED, anchor="ra")
        d.line([(tx, y + 13), (1008, y + 13)], fill=(215, 207, 190), width=1)

    # -------------------------------------------------------- also on page
    hline(708, width=1)
    d.text((16, 714), "ALSO ON THIS PAGE", font=f_sect, fill=DARKRED)
    acolw = (992 - 16) / 2
    for i, (num, head, src, region) in enumerate(ALSO):
        col = i // 12
        row = i % 12
        x0 = 16 + col * (acolw + 16)
        y0 = 734 + row * 15
        d.text((x0, y0), "%d." % num, font=f_also_b, fill=DARKRED)
        d.text((x0 + 26, y0), head, font=f_also, fill=INK)
        w_ = d.textlength(head, font=f_also)
        d.text((x0 + 26 + w_ + 5, y0), "— " + src, font=f_also, fill=GREY)
    hline(920, width=1)

    # --------------------------------------------------------- date check
    d.rectangle([16, 928, 1008, 996], outline=DARKRED, width=2)
    d.text((28, 934), "DATE CHECK — NOT SATURDAY", font=f_dc_t, fill=DARKRED)
    y = 950
    for label, items in DATE_CHECK:
        line = label + ":  " + items
        lines = wrap(line, f_dc, 1008 - 28 - 170)
        # put label bold on first line, rest plain
        d.text((28, y), label + ":", font=f_dc_t, fill=INK)
        lx = 28 + d.textlength(label + ":  ", font=f_dc_t)
        first = lines[0][len(label) + 2:] if lines else ""
        d.text((lx, y), first, font=f_dc, fill=INK)
        for extra in lines[1:]:
            y += 11
            d.text((28, y), extra, font=f_dc, fill=INK)
        y += 11
    # -------------------------------------------------------------- footer
    d.text((16, 1002), "Drawn entirely in code  ·  Sources: AP, Reuters, AFP, BBC, ABC, AAP, "
           "S&P, UN, ITLOS, Adobe, OpenAI", font=f_foot, fill=GREY)
    d.text((1008, 1002), "THE SATURDAY GLOBE  ·  28 NOVEMBER 2026", font=f_foot,
           fill=GREY, anchor="ra")

    os.makedirs(OUT, exist_ok=True)
    img.save(os.path.join(OUT, "entry.png"))
    img.save(os.path.join(HERE, "entry.png"))
    return img


def main():
    try:
        from PIL import Image  # noqa: F401
    except Exception:
        src = os.path.join(HERE, "entry.png")
        os.makedirs(OUT, exist_ok=True)
        shutil.copyfile(src, os.path.join(OUT, "entry.png"))
        print("Pillow unavailable; copied committed entry.png")
        return 0
    draw()
    print("drew entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
