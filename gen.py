#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news sheet (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PLUM = (74, 16, 63)
PLUM2 = (110, 28, 92)
TEAL = (0, 105, 110)
TEAL_D = (0, 72, 82)
PAPER = (255, 246, 232)
INK = (38, 18, 36)
GOLD = (255, 196, 64)
WHITE = (255, 255, 255)
CREAM = (255, 238, 214)

B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def f(size, bold=True):
    return ImageFont.truetype(B if bold else R, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, leading=None, max_lines=99):
    leading = leading or int(font.size * 1.18)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---------- masthead: full-width plum ----------
d.rectangle([0, 0, W, 84], fill=PLUM)
d.rectangle([0, 84, W, 90], fill=TEAL)
d.text((16, 8), "FRIDAY 4 DECEMBER 2026", font=f(34), fill=WHITE)
d.text((18, 50), "WORLD NEWS IN ONE IMAGE", font=f(19), fill=GOLD)
d.rectangle([688, 0, W, 84], fill=TEAL_D)
d.text((700, 14), "41 STORIES", font=f(30), fill=GOLD)
d.text((702, 52), "13 LEADS + 28 ALSO", font=f(15), fill=WHITE)

# ---------- checker cards ----------
def card(x, y, w, h, num, kicker, body, src, dark):
    bg = PLUM if dark else WHITE
    fg = WHITE if dark else INK
    acc = GOLD if dark else TEAL
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=bg, outline=TEAL, width=2)
    d.ellipse([x + 6, y + 6, x + 30, y + 30], fill=TEAL if dark else PLUM)
    tw = d.textlength(str(num), font=f(14))
    d.text((x + 18 - tw / 2, y + 9), str(num), font=f(14), fill=WHITE)
    d.text((x + 36, y + 7), kicker, font=f(13), fill=acc)
    block(x + 9, y + 28, body + " " + src, f(11, False), w - 18, fg, 13, 4)

left = [
    (5, "IRAN · HORMUZ — CLAIM", "IRGC claims 3 tankers hit mines overnight and burned: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified.", "AP·Arab News — CLAIM"),
    (2, "RUSSIA · SAROV", "5 workers died at Sarov weapons centre. Thu-night blast disclosed Fri; gunpowder self-detonated, radiation normal.", "Reuters·AP — OFFICIAL"),
    (3, "UKRAINE · WAR", "Kyiv says it hit Sverdlov explosives plant, Dzerzhinsk, overnight into Fri, GRAU Arsenal 53 too; 2 sites damaged.", "Reuters·Gen. Staff — REPORTED"),
    (4, "GAZA · AID", "Committee Fri calls displacement sites \u201cdisaster zones\u201d, urges higher ground. 22,500-tents figure was Thursday's.", "Anadolu·ANTARA — REPORTED"),
    (6, "RUSSIA · UK/FRANCE", "Row grows Fri: UK envoy Casey calls Burnham–Macron text fake in Moscow; France summons Russian official.", "Reuters·AP — CONFIRMED"),
    (7, "USA · JOBS", "Nov payrolls fell 6,000 vs +90,000 expected; jobless 4.1% \u2192 4.0% as workforce shrank; Oct revised to +144,000.", "Reuters·BLS — OFFICIAL"),
]
for i, (n, k, b, s) in enumerate(left):
    cx = 12 + (i % 2) * 250
    cy = 98 + (i // 2) * 92
    card(cx, cy, 242, 88, n, k, b, s, dark=(i % 2 == 1))

# ---------- hero, upper right: Papua ----------
hx, hy, hw, hh = 520, 98, 492, 272
d.rounded_rectangle([hx, hy, hx + hw, hy + hh], 10, fill=CREAM, outline=GOLD, width=8)
# little highland scene
d.ellipse([hx + 372, hy + 18, hx + 442, hy + 88], fill=GOLD)
d.polygon([(hx + 250, hy + 150), (hx + 350, hy + 55), (hx + 470, hy + 150)], fill=TEAL)
d.polygon([(hx + 150, hy + 150), (hx + 260, hy + 75), (hx + 360, hy + 150)], fill=(0, 130, 128))
for i in range(5):
    bx = hx + 268 + i * 42
    d.rectangle([bx, hy + 128, bx + 28, hy + 150], fill=CREAM)
    d.polygon([(bx - 3, hy + 128), (bx + 14, hy + 112), (bx + 31, hy + 128)], fill=PLUM2)
d.text((hx + 16, hy + 10), "1 · INDONESIA · PAPUA", font=f(19), fill=PLUM)
d.text((hx + 14, hy + 36), "64 DEAD", font=f(58), fill=PLUM)
block(hx + 16, hy + 158,
      "Police said Fri: 62 killed in Papua plus 2 in Kendari (64 in the whole "
      "sequence), 69 injured, 11,111 displaced; Wamena alone counts 39 dead. "
      "The main unrest was 1–2 Dec — not all deaths happened Friday.",
      f(15, False), hw - 32, INK, 19, 4)
d.text((hx + 16, hy + hh - 24), "Reuters · AP — OFFICIAL", font=f(12), fill=TEAL_D)

# ---------- map, lower left (teal) ----------
mx, my, mw, mh = 12, 378, 356, 272
d.rounded_rectangle([mx, my, mx + mw, my + mh], 10, fill=TEAL, outline=PLUM, width=3)
d.text((mx + 12, my + 8), "MAP · WHERE IT HAPPENED", font=f(15), fill=WHITE)
# stylised continents
land = (168, 224, 205)
for pts in [
    [(30, 70), (95, 55), (120, 85), (95, 120), (60, 115), (35, 95)],          # N America
    [(95, 135), (125, 140), (115, 195), (95, 215), (85, 165)],               # S America
    [(165, 60), (215, 50), (225, 80), (195, 95), (170, 85)],                 # Europe
    [(175, 105), (220, 100), (235, 150), (205, 195), (180, 160)],            # Africa
    [(230, 55), (320, 45), (340, 85), (300, 120), (245, 105)],               # Asia
    [(295, 175), (340, 170), (345, 205), (305, 210)],                        # Oceania
]:
    d.polygon([(mx + px, my + py) for px, py in pts], fill=land)
pins = {1: (322, 168), 2: (262, 62), 3: (238, 72), 4: (232, 98), 5: (248, 108),
        6: (205, 66), 7: (70, 88), 8: (272, 112), 9: (62, 108), 10: (48, 96),
        11: (312, 92), 12: (318, 82), 13: (242, 122)}
for n, (px, py) in pins.items():
    d.ellipse([mx + px - 10, my + py - 10, mx + px + 10, my + py + 10], fill=PLUM, outline=WHITE, width=2)
    tw = d.textlength(str(n), font=f(11))
    d.text((mx + px - tw / 2, my + py - 7), str(n), font=f(11), fill=WHITE)
d.text((mx + 12, my + mh - 24), "Pins = the 13 lead stories", font=f(12, False), fill=WHITE)

# ---------- remaining leads, right of map ----------
mid = [
    (8, "INDIA · RATES", "RBI hikes repo 50bp Fri, 5.50% \u2192 6.00%, MPC 5–1; Oct CPI 6.09%, above the 6% ceiling. Stance: \u201ccalibrated tightening\u201d.", "RBI · Reuters — OFFICIAL"),
    (9, "CRYPTO · BITCOIN", "Bitcoin tested $50,000 Fri, near $51,100, lowest since Aug 2024; US spot BTC ETFs lost $715.6m Thu. Friday snapshot, not a close.", "CoinDesk · Reuters — TODAY"),
    (10, "TECH · OPENAI", "WSJ: OpenAI annualised revenue ~$50bn to end-Nov, flat ~2 months, ~20% under Q4 internal target; Nvidia fell ~4% early.", "WSJ · Investopedia — REPORTED"),
    (11, "S. KOREA · COURTS", "Seoul appeals court cuts Yoon Suk Yeol 30 \u2192 23 years Fri (drone-to-North case); Kim Yong-hyun 23 years, Yeo In-hyung 10.", "Reuters · Yonhap — CONFIRMED"),
    (12, "N. KOREA · SUB", "S. Korean military intel, revealed Fri: first nuclear-powered sub, said 8,700t, nearing final build; reactor/service date unclear.", "Reuters · Yonhap — REPORTED"),
    (13, "SAUDI · HOUTHI", "Saudi air defence intercepts a Houthi cruise missile toward Riyadh Fri, 2nd night running. Debris injuring 4 was Thursday.", "Al Jazeera · Gulf News/SPA — REPORTED"),
]
for i, (n, k, b, s) in enumerate(mid):
    cx = 380 + (i % 2) * 322
    cy = 378 + (i // 2) * 92
    card(cx, cy, 314, 88, n, k, b, s, dark=(i % 2 == 0))

d.rectangle([504, 90, 516, 378], fill=GOLD)
d.rectangle([368, 378, 378, 658], fill=GOLD)
d.rectangle([694, 378, 702, 658], fill=GOLD)
# ---------- ALSO ticker, middle band ----------
ay = 658
d.rectangle([0, ay, W, 922], fill=PLUM)
d.rectangle([512, ay + 30, 766, 922], fill=PAPER)
d.rectangle([766, ay + 30, W, 922], fill=TEAL_D)
d.rectangle([0, ay, W, ay + 30], fill=TEAL_D)
d.text((14, ay + 4), "ALSO TODAY · 28 MORE — ALL FRIDAY 4 DEC", font=f(17), fill=WHITE)
d.text((760, ay + 6), ">>> TICKER >>>", font=f(15), fill=GOLD)
also = [
    "14 OECD: world growth 3.2% in 2026, 3.3% 2027–28, out Fri — OECD·Reuters",
    "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters·MLex",
    "16 Mercosur meets Montevideo; Milei–Lula tension, joint vs solo trade — Reuters·CNA",
    "17 Abby Choi ex-husband + 2 ex-in-laws guilty in HK Fri, life prison — AP·BBC",
    "18 Ethiopia: amended constitution effective 8 Dec (amendment Thu) — Abay/Fana·EBC",
    "19 France+UK Paris talks, ~40 states, on Russia 'shadow fleet' — Reuters·Le Monde",
    "20 Estonia FM: would close Baltic to Russia if it attacks EU/NATO — Spiegel·DW",
    "21 Kyiv day of mourning Fri; sometimes 700 of 1,600 MW needed — Reuters·SRN",
    "22 4 Syrian officers' bodies home Fri; died Thu Saudi, officially accident — SANA·MEE",
    "23 Trump: Putin not expected at Florida G20 14–15 Dec; Russia sends senior — AP·NYP",
    "24 Bolton sentencing Fri 09:30 EST; sought 5 yrs + $2.25m, outcome unknown — Reuters·AP",
    "25 Japan weighs ¥70tn ($439bn) 5-yr defence vs ¥43tn plan; not final — Reuters",
    "26 France backs EU Tesla assisted-driving approval before 15 Dec vote — Reuters",
    "27 Six EU public banks plan ≥€500m defence-infrastructure funds, maybe 2027 — Reuters·Euronext",
    "28 Tesla sends assisted-driving upgrade to some China models Fri, ready 2–6 wks — Reuters",
    "29 Kioxia draft US listing + buyback up to 25%, ¥2.2tn, Fri — Reuters·Morningstar",
    "30 AirAsia carbon surcharge RM2–RM15 on intl flights from 15 Jan — Reuters·AFP",
    "31 Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — HinduBL·TradeBrains",
    "32 STOXX 600 −0.25% to 654.91 at 08:00 GMT after 6 up sessions — Reuters·Sharecast",
    "33 Brent ~$93, gold ~$3,735/oz Fri amid US–Iran tension — Moneycontrol·HinduBL",
    "34 Verstappen Abu Dhabi FP1 1:26.381; Leclerc +.254 Hamilton +.292 — BBC·F1i",
    "35 Real Madrid extends captain Valverde to 30 June 2031 — RM·Reuters",
    "36 Andhra 204/5 beat Punjab 203/8 by 5 wkts, first Syed Mushtaq final — IANS",
    "37 KL Rahul India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters·ESPNcricinfo",
    "38 Amarinder Singh quits BJP, returns to Congress Fri after 5 years — HinduBL",
    "39 Esther Wanja Muthoni home in Kenya Fri; 100-lash sentence quashed 28 Nov — People Daily",
    "40 M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Is., 10 km deep — USGS",
    "41 Baroda beat Vidarbha by 7 wkts, 167/3 vs 162; final v Andhra — Hollywoodbets",
]
ty = ay + 36
col_w = 250
for i, s in enumerate(also):
    cx = 12 + (i // 7) * 254
    cy = ty + (i % 7) * 31
    if (i % 7) % 2 == 0:
        d.rectangle([cx - 4, cy - 2, cx + col_w - 6, cy + 29], fill=(243, 230, 245) if (i // 7) == 2 else PLUM2)
    block(cx, cy, s, f(11, False), col_w - 14, INK if (i // 7) == 2 else WHITE, 13, 2)

# ---------- DATE CHECK band, bottom ----------
dy = 922
d.rectangle([0, dy, W, H], fill=TEAL_D)
d.rectangle([0, dy, W, dy + 5], fill=GOLD)
d.text((14, dy + 10), "DATE CHECK — NOT FRIDAY 4 DEC:", font=f(16), fill=GOLD)
block(14, dy + 36,
      "Thu 3 Dec, quarantined: 1-tanker Hormuz claim (3-tanker claim also seen 1 Dec) · Houthi debris injuring 4 · "
      "Gaza 22,500 tents (child drowned Wed) · González back in Venezuela · Carney 2030 emissions · Kyiv mall attack, 4 dead · "
      "Nepal 3,915 missing declared dead · WMO El Niño warning · Kim ends China trip · Huang Senate testimony · CARE Nyala drone · "
      "Bangladesh ambush · UBS billionaires · Europa Clipper flyby · Le Pen on Ukraine aid · Lukoil detail · Botswana elephants.",
      f(12, False), W - 28, WHITE, 15, 4)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
