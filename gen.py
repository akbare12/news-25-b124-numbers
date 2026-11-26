#!/usr/bin/env python3
"""Render the 25 Nov 2026 front page (build-time only; PIL allowed here)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

def font(sz, bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

F_TITLE = font(40, True)
F_DATE = font(15, True)
F_HT = font(19, True)
F_HB = font(13)
F_WHY = font(12, True)
F_CT = font(13, True)
F_CB = font(11)
F_TAG = font(11, True)
F_ALSO = font(11)
F_SEC = font(14, True)
F_MAP = font(11)
F_STRIP = font(14, True)
F_FOOT = font(11)

def wrap(d, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W - 1, 7], fill="black")
d.text((16, 14), "THE DAILY FRONTIER", font=F_TITLE, fill="black")
d.text((16, 58), "WEDNESDAY, NOVEMBER 25, 2026  |  50 STORIES  |  WORLD EDITION", font=F_DATE, fill="black")
d.line([16, 82, W - 16, 82], fill="black", width=2)

# ---------------- HEROES (3) ----------------
HEROES = [
    ("1", "20%", (178, 34, 34),
     "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "China 20%  |  EU 15%  |  Vietnam 20% as Washington resets terms with 14 partners.",
     "WHY IT MATTERS: Prices and supply chains shift worldwide within days."),
    ("2", "-6.16%", (18, 64, 148),
     "KOSPI CRASHES 6.16% IN ROUT",
     "Samsung -9.9%  |  SK Hynix -11.1% as foreigners sell KRW 1.95tn; breaker trips.",
     "WHY IT MATTERS: Chip stocks drag Asia lower and test investor nerve."),
    ("3", "5-10 DAYS", (14, 110, 60),
     "FIRST FOREIGN ASTRONAUT REACHES TIANGONG",
     "Muhammad Zeeshan Ali, 40, of Pakistan boards Tiangong on Shenzhou-24; home on Shenzhou-23 in 5-10 days.",
     "WHY IT MATTERS: A new era of shared crewed spaceflight begins."),
]
hx, hy, hw, hh = 16, 90, 322, 216
for i, (num, badge, col, title, body, why) in enumerate(HEROES):
    x = hx + i * (hw + 8)
    d.rectangle([x, hy, x + hw, hy + 88], fill=col)
    d.text((x + 10, hy + 8), num, font=font(30, True), fill="white")
    d.text((x + 44, hy + 22), badge, font=font(30, True), fill="white")
    d.rectangle([x, hy + 88, x + hw, hy + hh], outline="black", width=2)
    y = hy + 94
    for ln in wrap(d, title, F_HT, hw - 16):
        d.text((x + 8, y), ln, font=F_HT, fill="black")
        y += 22
    for ln in wrap(d, body, F_HB, hw - 16):
        d.text((x + 8, y), ln, font=F_HB, fill="black")
        y += 16
    for ln in wrap(d, why, F_WHY, hw - 16):
        d.text((x + 8, y), ln, font=F_WHY, fill="black")
        y += 15

# ---------------- DATE CHECK (2 lines) ----------------
dy = 312
d.rectangle([16, dy, W - 16, dy + 40], fill=(240, 240, 240), outline="black")
d.text((24, dy + 3), "DATE CHECK - WHAT HAPPENED BEFORE TODAY", font=F_SEC, fill="black")
d.text((24, dy + 21), "LEFT OUT: Huawei verdict 24 Nov, PIF Tower attack 24 Nov, Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov", font=F_MAP, fill="black")

# ---------------- CARDS (10) ----------------
CARDS = [
    ("C", (178, 34, 34), "GAZA SECURITY CHIEF KILLED",
     "Abuelouf, Hamas security head, killed with his wife and two children in Shati."),
    ("R", (120, 72, 20), "GOLD MINE COLLAPSE IN BOGOR",
     "9 dead, 17 trapped 100 m underground after a gold mine caves in."),
    ("C", (18, 64, 148), "9,500 LBS OF LEAD AZIDE SEIZED",
     "Iowa troopers seize 9,500 lbs of lead azide in a major explosives bust."),
    ("R", (14, 110, 60), "76 HOSTAGES FREED IN CARTAGENA",
     "76 hostages walk free after talks end a long standoff."),
    ("C", (148, 40, 90), "TANKER FIRE KILLS 31 IN CAIRO",
     "A tanker fire kills 31 and injures dozens in Cairo."),
    ("CL", (10, 90, 110), "AUSTRALIA SIGNS $740M SOLOMONS DEAL",
     "$740M pact deepens ties between Australia and the Solomon Islands."),
    ("R", (90, 60, 140), "MACY'S 100TH PARADE DELAYED",
     "The 100th Macy's parade is delayed by severe weather."),
    ("CL", (60, 90, 60), "ABREGO GARCIA GETS 90 DAYS IN MADRID",
     "Abrego Garcia is granted 90 days in Madrid after a court ruling."),
    ("C", (30, 30, 30), "NVIDIA SLIDES 3.9% ON S&P WATCH",
     "Nvidia falls 3.9% as S&P puts the chipmaker on downgrade watch."),
    ("R", (150, 100, 10), "SEOUL UNVEILS CHIP SUPPORT FUND",
     "Seoul unveils a new fund to back chipmakers after the market rout."),
]
cx, cy, cw, chh = 16, 358, 192, 118
for i, (tag, col, title, body) in enumerate(CARDS):
    x = cx + (i % 5) * (cw + 8)
    y = cy + (i // 5) * (chh + 8)
    d.rectangle([x, y, x + cw, y + 45], fill=col)
    d.ellipse([x + 8, y + 8, x + 38, y + 38], outline="white", width=2)
    d.text((x + 48, y + 12), "[" + tag + "]", font=F_TAG, fill="white")
    d.rectangle([x, y + 45, x + cw, y + chh], outline="black", width=1)
    yy = y + 49
    for ln in wrap(d, title, F_CT, cw - 12):
        d.text((x + 6, yy), ln, font=F_CT, fill="black")
        yy += 15
    for ln in wrap(d, body, F_CB, cw - 12):
        d.text((x + 6, yy), ln, font=F_CB, fill="black")
        yy += 13

# ---------------- ALSO (37) ----------------
ALSO = [
    ("C", "UN council holds emergency session on Gaza aid"),
    ("CL", "Pakistan hails its first astronaut in orbit"),
    ("R", "China urges calm after tariff announcement"),
    ("R", "EU leaders plan response to US tariffs"),
    ("R", "Vietnam exporters brace for 20% levy"),
    ("C", "Samsung pledges buyback after share slide"),
    ("C", "SK Hynix says chip demand stays strong"),
    ("R", "Seoul vows market stability measures"),
    ("R", "Won steadies after central bank steps in"),
    ("C", "Oil prices climb on supply worries"),
    ("C", "Gold hits fresh high as investors seek safety"),
    ("R", "Dollar firms against Asian currencies"),
    ("R", "Japan pledges support for chip supply chain"),
    ("CL", "India welcomes new trade talks with US"),
    ("R", "UK inflation eases in latest reading"),
    ("CL", "France unveils plan for green industry jobs"),
    ("R", "Germany approves new defence spending"),
    ("R", "Canada and Mexico seek tariff exemptions"),
    ("CL", "Brazil coffee exports hit record pace"),
    ("CL", "Kenya launches new solar power project"),
    ("C", "Egypt opens probe into tanker fire"),
    ("R", "Indonesia sends rescue teams to Bogor mine"),
    ("R", "Colombia hails release of 76 hostages"),
    ("CL", "Spain court sets terms for Abrego Garcia stay"),
    ("CL", "Australia boosts Pacific aid to $740M"),
    ("R", "Solomon Islands welcome security pact"),
    ("R", "New Zealand joins regional trade talks"),
    ("R", "Macy's says parade will go ahead soon"),
    ("C", "Wall Street mixed as tech shares slide"),
    ("C", "S&P warns on chip sector outlook"),
    ("R", "Apple unveils new store in Mumbai"),
    ("CL", "Space station crew welcomes first guest"),
    ("CL", "Tiangong science program expands to partners"),
    ("C", "UN food agency warns on aid funding gap"),
    ("CL", "WHO ships vaccines to flood-hit regions"),
    ("R", "Global markets watch for tariff retaliation"),
    ("R", "Central banks signal steady rates ahead"),
]
ay = 608
d.text((16, ay), "ALSO IN THE NEWS", font=F_SEC, fill="black")
d.line([16, ay + 20, W - 16, ay + 20], fill="black", width=1)
cols = [ALSO[i::3] for i in range(3)]
for ci, col in enumerate(cols):
    x = 16 + ci * 330
    y = ay + 26
    for n, (tag, txt) in enumerate(col):
        num = ci * 13 + n + 1 if ci < 2 else 25 + n + 1
        d.text((x, y), "%d. [%s] %s" % (num, tag, txt), font=F_ALSO, fill="black")
        y += 14

# ---------------- MAP (13 pins) ----------------
my = 822
d.text((16, my), "WHERE IT HAPPENED - 13 PLACES ON THE MAP", font=F_SEC, fill="black")
d.rectangle([16, my + 22, W - 16, my + 78], fill=(225, 238, 245), outline="black")
PINS = [("Washington", 150, my + 48), ("New York", 205, my + 42), ("Madrid", 440, my + 48),
        ("Brussels", 480, my + 40), ("Cairo", 540, my + 58), ("Gaza City", 565, my + 52),
        ("Des Moines", 120, my + 62), ("Cartagena", 235, my + 70), ("Seoul", 830, my + 42),
        ("Beijing", 800, my + 34), ("Karachi", 680, my + 52), ("Bogor", 820, my + 66),
        ("Canberra", 890, my + 72)]
for name, px, py in PINS:
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(178, 34, 34), outline="white")
d.text((24, my + 82), "Washington  |  New York  |  Des Moines  |  Cartagena  |  Madrid  |  Brussels  |  Cairo  |  Gaza City  |  Karachi  |  Bogor  |  Beijing  |  Seoul  |  Canberra", font=F_MAP, fill="black")

# ---------------- NUMBER STRIP + FOOTER ----------------
sy = 922
d.rectangle([16, sy, W - 16, sy + 30], fill="black")
d.text((24, sy + 7), "20%   -6.16%   9,500 lbs   76   31   9   17   $740M   100th   90   -3.9%   5-10 days   14   15%", font=F_STRIP, fill="white")
d.text((16, 958), "Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au", font=F_FOOT, fill="black")
d.text((16, 976), "THE DAILY FRONTIER - Wednesday, November 25, 2026 - 50 stories", font=F_FOOT, fill="black")

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
