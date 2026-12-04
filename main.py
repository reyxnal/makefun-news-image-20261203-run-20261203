import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (16, 32, 56)
GOLD = (212, 160, 32)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
GREEN = (34, 120, 60)
PURPLE = (96, 60, 140)
ORANGE = (200, 100, 20)
GREY = (110, 110, 110)
LIGHT = (255, 252, 244)
CARD = (255, 255, 255)
LINE = (200, 192, 170)

FONT = {
"A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
"B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
"C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
"D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
"E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
"F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
"G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
"H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
"I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
"J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
"K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
"L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
"M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
"N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
"O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
"P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
"Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
"R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
"S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
"T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
"U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
"V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
"W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
"X": ["10001", "01010", "00100", "00100", "00100", "01010", "10001"],
"Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
"Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
"0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
"1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
"2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
"3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
"4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
"5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
"6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
"7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
"8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
"9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
" ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
";": ["00000", "01100", "01100", "00000", "01100", "00100", "01000"],
"'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
"-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
"/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
"(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
"$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
"%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
"+": ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
"&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
"!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
"?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
}

px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i] = c[0]
        px[i + 1] = c[1]
        px[i + 2] = c[2]

def rect(x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            set_px(xx, yy, c)

def frame(x, y, w, h, c, t=1):
    rect(x, y, w, t, c)
    rect(x, y + h - t, w, t, c)
    rect(x, y, t, h, c)
    rect(x + w - t, y, t, h, c)

def disc(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            if (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy) <= r * r:
                set_px(xx, yy, c)

def line(x1, y1, x2, y2, c, t=1):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for s in range(steps + 1):
        xx = x1 + (x2 - x1) * s // steps
        yy = y1 + (y2 - y1) * s // steps
        rect(xx, yy, t, t, c)

def text(x, y, s, c, scale=1, bold=False):
    cx = x
    for ch in s.upper():
        g = FONT.get(ch, FONT["?"])
        for r in range(7):
            row = g[r]
            for col in range(5):
                if row[col] == "1":
                    rect(cx + col * scale, y + r * scale, scale, scale, c)
                    if bold:
                        rect(cx + col * scale + 1, y + r * scale, scale, scale, c)
        cx += 6 * scale
    return cx

def text_w(s, scale=1):
    return len(s) * 6 * scale

def wrap(s, max_chars):
    words = s.split()
    lines = []
    cur = ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def chip(x, y, label, c):
    w = text_w(label, 1) + 6
    rect(x, y, w, 11, c)
    text(x + 3, y + 2, label, (255, 255, 255), 1, True)
    return w

STATUS_COLORS = {
    "CONFIRMED": GREEN,
    "OFFICIAL": NAVY,
    "REPORTED": ORANGE,
    "CLAIMED": RED,
    "SCHEDULED": PURPLE,
}

REGION_COLORS = {
    "EUROPE": (30, 90, 160),
    "MIDEAST": (190, 90, 20),
    "ASIA": (170, 30, 60),
    "AFRICA": (30, 130, 80),
    "AMERICAS": (20, 120, 130),
    "BUSINESS": (90, 90, 90),
    "SPORT": (120, 60, 160),
    "CULTURE": (160, 120, 20),
    "SCIENCE": (20, 140, 160),
}

LEADS = [
    ("KYIV UNDER FIRE", "THURSDAY STRIKES KILL 5, MALL HIT; UKRAINE WEDNESDAY TOLL 24; GERMANY SUMMONS ENVOY", "AP/REUTERS", "CONFIRMED", "2-3 DEC"),
    ("HORMUZ SHIPPING WAR", "LNG CARRIER GLASGOW HIT 2 DEC, CREW SAFE; BRENT SETTLES $92.94, DOWN 2.5% ON US SUPPLY", "UKMTO/REUTERS", "CONFIRMED", "2-3 DEC"),
    ("KIM ENDS CHINA VISIT", "FIRST NORTH KOREAN STATE VISIT TO CHINA IN 44 YEARS ENDS; XI AND KIM PLEDGE DEEPER TIES", "XINHUA/REUTERS", "OFFICIAL", "1-3 DEC"),
]

STORIES = [
    ("EUROPE", "UKRAINIAN ATTACK KILLS 2, WOUNDS 3 IN BELGOROD, TASS SAYS", "TASS", "CLAIMED", "3 DEC"),
    ("EUROPE", "KREMLIN: POLAND SHOOTDOWN PLAN WOULD FORCE SYMMETRICAL ACTION", "INTERFAX", "OFFICIAL", "3 DEC"),
    ("EUROPE", "RUBIO TOLD NATO RUSSIA NOT SERIOUS ON PEACE DEAL", "REUTERS", "REPORTED", "2-3 DEC"),
    ("AMERICAS", "SALVADORAN TROOPS SECURE POWER SITE, COAST GUARD HQ IN CARREFOUR", "REUTERS", "REPORTED", "2-3 DEC"),
    ("EUROPE", "LATVIA TO TIGHTEN RUSSIA BORDER, RAIL CHECKS; CROSSINGS OPEN", "REUTERS", "OFFICIAL", "2-3 DEC"),
    ("EUROPE", "RUSSIA SUMMONS UK, FRENCH ENVOYS; ALLEGED CALL FAKE, LONDON AND PARIS SAY", "REUTERS", "CONFIRMED", "3 DEC"),
    ("EUROPE", "SLOVAKIA ORDERS 500+ ROMA EVACUATED; FIRE KILLED 3, LANDSLIDE FEARS", "REUTERS", "CONFIRMED", "2-3 DEC"),
    ("EUROPE", "TRUMP: LABOUR DENYING FRYDNES 2ND TERM PROVES PRIZE POLITICAL", "REUTERS", "OFFICIAL", "3 DEC"),
    ("MIDEAST", "RIYADH: INTERCEPTED HOUTHI MISSILE DEBRIS INJURES 4 IN OLAYA", "SAUDI CIVIL DEF", "OFFICIAL", "3 DEC"),
    ("AMERICAS", "TRUMP SAYS LOWER RATES; WARSH CALLED JUST TO SAY HELLO", "REUTERS", "OFFICIAL", "3 DEC"),
    ("MIDEAST", "IRAN SAYS TANKER EXPLODES ON MINE IN HORMUZ SOUTH ROUTE", "REUTERS", "CLAIMED", "3 DEC"),
    ("MIDEAST", "EISENKOT BACK ON TRACK AS SIX BENNETT LAWMAKERS BREAK OVER ARAB BACKING", "REUTERS", "REPORTED", "3 DEC"),
    ("MIDEAST", "SETTLERS RETURN AFTER SIX OUTPOSTS DEMOLISHED; 13 RELEASED", "REUTERS", "REPORTED", "2-3 DEC"),
    ("MIDEAST", "HEZBOLLAH PROTESTS 3RD DAY OVER 780KG EXPLOSIVES; AOUN URGES UNITY", "XINHUA", "CONFIRMED", "3 DEC"),
    ("MIDEAST", "UAE CENTRAL BANK FINDS AML, CTF BREACHES AT PAKISTANI UBL UAE BRANCHES", "REUTERS", "OFFICIAL", "3 DEC"),
    ("ASIA", "INDIA PASSES 50% SEAT EXPANSION, 33% WOMEN PLAN 177-65; STATES MUST RATIFY", "PARLIAMENT", "OFFICIAL", "3 DEC"),
    ("MIDEAST", "FOREIGN PEACEKEEPERS TO DEPLOY UP TO 500 TO RAFAH IN 60 DAYS", "REUTERS", "REPORTED", "3 DEC"),
    ("ASIA", "JAPAN PANEL MEMBERS WARN GROWTH RISKS, SIGNAL SPENDING SCOPE", "REUTERS", "REPORTED", "3 DEC"),
    ("ASIA", "PAPUA RIOTS: TOLL ABOUT 40, GOVT 38+, 80 HURT, 9,172 FLED", "REUTERS", "REPORTED", "3 DEC"),
    ("SCIENCE", "NOVEMBER FIRST MONTH ABOVE 2C AT 2.05C; WMO EL NINO PEAK DEC-JAN", "COPERNICUS/WMO", "REPORTED", "2-3 DEC"),
    ("ASIA", "NEPAL DECLARES 3,915 AUGUST FLOOD MISSING DEAD; TOLL 5,366", "NDRRMA/CNN", "OFFICIAL", "3 DEC"),
    ("AFRICA", "UAE LEAVES SUDAN QUAD, ROLE HUMANITARIAN ONLY; US URGES 60-90 DAY TRUCE", "UAE MOFA/REUTERS", "OFFICIAL", "2-3 DEC"),
    ("AFRICA", "SENEGAL POLICE ASK TIKTOK TO REMOVE MIGRANT-BOAT CONTENT", "REUTERS", "REPORTED", "2-3 DEC"),
    ("AFRICA", "GAMBIA CAMPAIGN ENDS; BARROW SEEKS 3RD TERM, LIMITS NEED MAJORITY", "REUTERS", "OFFICIAL", "2-3 DEC"),
    ("AMERICAS", "MEXICO OPPOSITION LEAVES INE; COUNCIL REJECTS MANDATORY IN-PERSON SESSIONS", "EL PAIS/INE", "OFFICIAL", "2-3 DEC"),
    ("AMERICAS", "BAJA CALIFORNIA FLOODS KILL 3; 2 MISSING IN TIJUANA", "CIVIL PROTECTION", "OFFICIAL", "1-3 DEC"),
    ("AMERICAS", "PARAGUAY EX-FIRST LADY UNDER HOUSE ARREST IN UENO LAUNDERING PROBE", "COURT", "OFFICIAL", "2-3 DEC"),
    ("AMERICAS", "CHILE FREES 14 FRENCH RUNNERS IN GEOGLYPH CASE; NEARLY $50K, 3-YEAR BAN", "AP", "OFFICIAL", "2-3 DEC"),
    ("AMERICAS", "IMPORTERS SUE FOR UP TO $31BN REFUNDS ON EXPIRED TARIFFS", "REUTERS", "REPORTED", "3 DEC"),
    ("AMERICAS", "FORT HOOD FIRING SQUAD SET SATURDAY; SUPREME COURT ASKED TO HALT", "AP/ARMY", "OFFICIAL", "2-3 DEC"),
    ("AFRICA", "RAMAPHOSA: BALL IN DA COURT AFTER LEADER RAISES QUITTING COALITION", "REUTERS", "REPORTED", "3 DEC"),
    ("EUROPE", "DENMARK SIGNS INTENT ON FRENCH NUCLEAR DETERRENCE; NO WEAPONS IN DENMARK", "REUTERS", "OFFICIAL", "3 DEC"),
    ("BUSINESS", "NVIDIA HUANG: CHIPS SMUGGLED TO CHINA, SUPPLY CHAIN TOO COMPLEX", "AP", "CONFIRMED", "3 DEC"),
    ("BUSINESS", "CRYPTO MARKET BELOW $2TN; BITCOIN AT 2-YEAR LOW ON ENCRYPTION WARNING", "REUTERS", "CONFIRMED", "3 DEC"),
    ("MIDEAST", "SYRIA NAVY CHIEF AMONG 4 DEAD, 7 HURT; STRIKE VS ACCIDENT DISPUTED", "AP/REUTERS", "REPORTED", "3 DEC"),
    ("BUSINESS", "BRAZIL SIGNS AIRLINE AID ORDER, UP TO $540M; CONGRESS VOTE IN 120 DAYS", "REUTERS", "CONFIRMED", "3 DEC"),
    ("SPORT", "CHESS: GAME 8 DRAWN; SINDAROV LEADS GUKESH 5-3", "MATCH REPORT", "CONFIRMED", "3 DEC"),
    ("SPORT", "CRICKET: PUNJAB 326/7, MUMBAI 256 SET T20 RECORD 582; ABHISHEK 140", "MATCH REPORT", "CONFIRMED", "2-3 DEC"),
    ("SPORT", "HAALAND 100TH HOME GOAL, 178TH FOR CITY IN 2-0 LEEDS WIN", "MATCH REPORT", "CONFIRMED", "2-3 DEC"),
    ("SPORT", "ARSENAL HELD 1-1 AT BRENTFORD; TITLE LEAD CUT TO 4 POINTS", "MATCH REPORT", "CONFIRMED", "2-3 DEC"),
    ("SPORT", "BOXING: UZBEKISTAN TOPS TASHKENT FINALS, 8 GOLDS, 15 MEDALS", "WORLD BOXING", "CONFIRMED", "3 DEC"),
    ("SPORT", "HAMILTON: MONEY IN WRONG PLACES AS GAZA CHILDREN STARVE", "REUTERS", "CONFIRMED", "3 DEC"),
    ("CULTURE", "KING CHARLES, IDRIS ELBA AT LONDON PREMIERE OF THE TRUST, 50 YEARS ON", "REUTERS", "CONFIRMED", "3 DEC"),
]

def draw_skyline(x, y, w, h):
    rect(x, y, w, h, (24, 24, 40))
    for i, bh in enumerate([34, 52, 28, 62, 40, 56, 30, 48]):
        bx = x + 12 + i * 38
        rect(bx, y + h - bh - 8, 26, bh, (70, 70, 95))
        rect(bx + 4, y + h - bh - 2, 4, 4, GOLD)
        rect(bx + 14, y + h - bh + 8, 4, 4, GOLD)
    disc(x + w - 40, y + 22, 10, ORANGE)
    line(x + w - 40, y + 22, x + 60, y + 48, RED, 2)
    rect(x + 52, y + 44, 16, 8, RED)

def draw_ship(x, y, w, h):
    rect(x, y, w, h, (18, 60, 90))
    rect(x, y + h - 22, w, 22, (10, 90, 130))
    rect(x + 60, y + h - 46, 180, 16, (200, 60, 40))
    rect(x + 90, y + h - 62, 30, 18, (240, 240, 240))
    rect(x + 150, y + h - 58, 60, 14, (240, 200, 60))
    disc(x + 250, y + 26, 9, ORANGE)
    line(x + 250, y + 26, x + 190, y + 44, GOLD, 2)
    for i in range(6):
        rect(x + 16 + i * 52, y + h - 12, 30, 3, (160, 220, 240))

def draw_train(x, y, w, h):
    rect(x, y, w, h, (30, 50, 40))
    rect(x, y + h - 16, w, 4, (120, 120, 120))
    rect(x + 40, y + h - 52, 220, 30, (30, 110, 60))
    rect(x + 40, y + h - 60, 220, 8, (200, 40, 40))
    for i in range(6):
        rect(x + 52 + i * 34, y + h - 46, 22, 12, (240, 230, 160))
    disc(x + 70, y + h - 14, 7, INK)
    disc(x + 230, y + h - 14, 7, INK)
    rect(x + w - 60, y + 12, 34, 22, RED)
    text(x + w - 52, y + 20, "44Y", (255, 255, 255), 1, True)

def main():
    rect(0, 0, W, H, PAPER)
    rect(0, 0, W, 86, NAVY)
    text(24, 10, "THE WORLD IN ONE DAY", (255, 255, 255), 5, True)
    text(24, 52, "THURSDAY 3 DECEMBER 2026", GOLD, 3, True)
    text(650, 14, "46 DATED STORIES", (255, 255, 255), 2, True)
    text(650, 34, "9 REGIONS/FIELDS", (255, 255, 255), 2, True)
    text(650, 54, "SOURCE+STATUS EACH", (255, 255, 255), 2, True)
    rect(0, 86, W, 4, GOLD)

    lead_draw = [draw_skyline, draw_ship, draw_train]
    for i, (title, body, src, status, dt) in enumerate(LEADS):
        x = 16 + i * 336
        y = 98
        rect(x, y, 320, 168, CARD)
        frame(x, y, 320, 168, LINE, 2)
        lead_draw[i](x + 6, y + 6, 308, 76)
        text(x + 10, y + 88, title, INK, 2, True)
        lines = wrap(body, 50)
        for j, ln in enumerate(lines[:3]):
            text(x + 10, y + 108 + j * 10, ln, INK, 1)
        text(x + 10, y + 142, src, GREY, 1, True)
        chip(x + 150, y + 140, status, STATUS_COLORS[status])
        text(x + 268, y + 142, dt, GREY, 1, True)

    y = 274
    rect(16, y, 992, 70, (232, 238, 245))
    frame(16, y, 992, 70, LINE, 2)
    text(26, y + 6, "WHERE IT HAPPENED - 3 DECEMBER 2026", NAVY, 2, True)
    pins = [("MEXICO", 110, 34), ("WASHINGTON", 215, 30), ("LONDON", 460, 28), ("KYIV", 520, 28), ("RIYADH", 545, 42), ("HORMUZ", 605, 32), ("SUDAN", 490, 44), ("INDIA", 665, 42), ("BEIJING", 720, 28), ("PAPUA", 800, 44)]
    for name, px_, py_ in pins:
        disc(16 + px_, y + py_, 4, RED)
        text(16 + px_ + 7, y + py_ - 3, name, INK, 1, True)
    text(26, y + 56, "EVERY STORY BELOW IS DATED, SOURCED AND STATUS-TAGGED. CLAIMS ARE MARKED CLAIMED, NOT FACT.", GREY, 1)

    cols = 3
    col_w = 330
    card_h = 34
    start_y = 352
    per_col = (len(STORIES) + cols - 1) // cols
    for idx, (region, head, src, status, dt) in enumerate(STORIES):
        col = idx // per_col
        row = idx % per_col
        x = 16 + col * (col_w + 6)
        y = start_y + row * (card_h + 2)
        rect(x, y, col_w, card_h, CARD)
        frame(x, y, col_w, card_h, LINE, 1)
        rect(x, y, 5, card_h, REGION_COLORS[region])
        num = str(idx + 4)
        text(x + 9, y + 3, num, REGION_COLORS[region], 1, True)
        lines = wrap(head, 48)
        for j, ln in enumerate(lines[:2]):
            text(x + 30, y + 3 + j * 9, ln, INK, 1, j == 0)
        text(x + 30, y + 22, region + " - " + src, GREY, 1)
        chip(x + 196, y + 21, status, STATUS_COLORS[status])
        text(x + 282, y + 23, dt, GREY, 1)

    by = start_y + per_col * (card_h + 2) + 6
    rect(16, by, 500, 64, (255, 248, 220))
    frame(16, by, 500, 64, GOLD, 2)
    text(26, by + 6, "DATE CHECK - NOT 3 DEC NEWS", RED, 2, True)
    text(26, by + 26, "BUFFETT DIED 1 DEC (BERKSHIRE) - EXCLUDED ABOVE", INK, 1)
    text(26, by + 36, "SPAIN VOTE 29 NOV; FEIJOO FORMING GOVT", INK, 1)
    text(26, by + 46, "ESPINOSA QUIT 1 DEC; ESTONIA GATES SHUT 30 NOV", INK, 1)

    rect(524, by, 484, 64, (235, 245, 235))
    frame(524, by, 484, 64, GREEN, 2)
    text(534, by + 6, "3 DEC TIMELINE", NAVY, 2, True)
    text(534, by + 26, "22:59Z WED RIYADH DEBRIS (01:59 LOCAL) - BRENT SETTLES $92.94, DOWN 2.5%", INK, 1)
    text(534, by + 36, "KYIV THU TOLL 5; UKRAINE WED 24 - INDIA PASSES 177-65", INK, 1)
    text(534, by + 46, "STATUS: GREEN CONFIRMED NAVY OFFICIAL", INK, 1)
    text(534, by + 56, "ORANGE REPORTED RED CLAIMED", INK, 1)

    fy = by + 70
    rect(0, fy, W, H - fy, NAVY)
    text(24, fy + 8, "ONE DAY: THURSDAY 3 DECEMBER 2026 - EVENTS HAPPENED OR FIRST REPORTED THIS DAY", (255, 255, 255), 1, True)
    text(24, fy + 20, "SOURCES NAMED PER STORY. UNVERIFIED CLAIMS STAY LABELLED CLAIMED.", GOLD, 1)

    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw.extend(px[yy * W * 3:(yy + 1) * W * 3])

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        c += struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)
        return c

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)

if __name__ == "__main__":
    main()
