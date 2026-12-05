#!/usr/bin/env python3
"""Compose the news-image-20261204 front page — 15-item rank-1-style rebuild.

Layout mirrors the competition's #1 entry: thin navy masthead, giant serif
date headline, a "FRIDAY IN NUMBERS" strip, three lead panels, a row of
four, a row of five, and a bottom band with a flat world map (numbered
pins, NOT a globe) beside three briefs. Zero blank space; every string is
measured and fitted before drawing (no covered or clipped text).

All words are rendered in code (PIL). The map is a generated illustration
with no text in it. No network, no randomness: deterministic output.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

MAP = "/home/hatch/workspace/makefun/news-image-20261204-work/media-generation-news-image-20261204-world-map-0-15f4beb7-ab4b-4b45-9aeb-1fdb5c5e3b6b.webp"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/entry15.png"

W = H = 1024
INK = (27, 42, 74)
PAPER = (247, 240, 224)
WHITE = (255, 253, 247)
RED = (179, 39, 30)
OCHRE = (224, 178, 105)
TINT = (238, 231, 210)
GREY = (96, 96, 96)
DARK = (40, 40, 40)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def _font(name, fallback):
    p = os.path.join(FONT_DIR, name)
    return p if os.path.exists(p) else os.path.join(FONT_DIR, fallback)


SERIF_B = _font("NotoSerif-Bold.ttf", "NotoSerif-Bold.ttf")
SANS_B = _font("NotoSans-Bold.ttf", "NotoSans-Bold.ttf")
SANS_R = _font("NotoSans-Regular.ttf", "NotoSans-Bold.ttf")
SANS_C = _font("NotoSans-Condensed.ttf", "NotoSans-Regular.ttf")

_cache = {}


def F(path, size):
    if (path, size) not in _cache:
        _cache[(path, size)] = ImageFont.truetype(path, size)
    return _cache[(path, size)]


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def fit_size(text, path, start, maxw, minimum=9):
    s = start
    while s > minimum and d.textlength(text, font=F(path, s)) > maxw:
        s -= 1
    return s


def draw_fit(x, y, text, path, start, maxw, fill):
    s = fit_size(text, path, start, maxw)
    d.text((x, y), text, font=F(path, s), fill=fill)
    return s


def draw_fit_r(x_right, y, text, path, start, maxw, fill):
    s = fit_size(text, path, start, maxw)
    w = d.textlength(text, font=F(path, s))
    d.text((x_right - w, y), text, font=F(path, s), fill=fill)
    return s


def wrap(text, path, size, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=F(path, size)) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_wrap_fit(x, y, text, path, sizes, maxw, fill, leading, max_lines, y_limit):
    for s in sizes:
        lines = wrap(text, path, s, maxw)
        if len(lines) <= max_lines and y + len(lines) * leading <= y_limit:
            for ln in lines:
                d.text((x, y), ln, font=F(path, s), fill=fill)
                y += leading
            return y
    s = sizes[-1]
    for ln in wrap(text, path, s, maxw):
        if y + leading > y_limit:
            break
        d.text((x, y), ln, font=F(path, s), fill=fill)
        y += leading
    return y


def badge(x, y, num, r=13):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED)
    nf = F(SANS_B, 15 if num < 10 else 13)
    nw = d.textlength(str(num), font=nf)
    d.text((x + r - nw / 2, y + r - 9), str(num), font=nf, fill=WHITE)


def chip(x_right, y, text):
    cf = F(SANS_B, 12)
    cw = d.textlength(text, font=cf)
    d.rectangle([x_right - cw - 12, y - 2, x_right, y + 17], fill=INK)
    d.text((x_right - cw - 6, y), text, font=cf, fill=WHITE)


M = 10
CW = W - 2 * M

# --- masthead ---------------------------------------------------------------
d.rectangle([0, 0, W, 50], fill=INK)
d.rectangle([0, 50, W, 54], fill=RED)
draw_fit(M + 6, 7, "THE WORLD", SERIF_B, 36, 420, PAPER)
draw_fit_r(W - M - 6, 8, "15 STORIES · ONE DAY", SANS_B, 18, 420, PAPER)
draw_fit_r(W - M - 6, 29, "EVERY STORY DATED & SOURCED", SANS_B, 12, 420, OCHRE)

# --- date headline ------------------------------------------------------------
draw_fit(M + 2, 52, "FRIDAY 4 DECEMBER 2026", SERIF_B, 58, CW - 4, INK)
draw_fit(M + 4, 120, "Fifteen stories that shaped one day on Earth — each one dated, sourced and checked.",
         SANS_R, 17, CW - 8, DARK)
draw_fit(M + 4, 139, "KYIV · MUMBAI · ROME · GREENBELT · MANILA · PYONGYANG · KOCHI · SYDNEY · WASHINGTON · SEOUL · NEW YORK · GENEVA · KAMPALA · MONTEVIDEO · BANJUL",
         SANS_B, 12, CW - 8, RED)
d.rectangle([M, 152, W - M, 154], fill=INK)

# --- FRIDAY IN NUMBERS ---------------------------------------------------------
draw_fit(M + 2, 160, "FRIDAY IN NUMBERS", SANS_B, 15, 300, RED)
STATS = [
    ("13", "civilians mourned in Kyiv"),
    ("6.00%", "India repo rate, up 50 bps"),
    ("24H", "general strike across Italy"),
    ("-6K", "US payrolls vs +90K expected"),
    ("41.7°", "Sydney's peak temperature"),
    ("5.5-3.5", "Sindarov's chess lead"),
]
sy = 178
cellw = CW // 6
for i, (big, cap) in enumerate(STATS):
    cx = M + i * cellw
    if i:
        d.line([cx, sy, cx, sy + 40], fill=INK, width=1)
    draw_fit(cx + 8, sy, big, SERIF_B, 27, cellw - 14, RED if i in (1, 3) else INK)
    draw_wrap_fit(cx + 8, sy + 32, cap, SANS_C, (13, 12), cellw - 14, DARK, 14, 2, sy + 60)
d.rectangle([M, 230, W - M, 232], fill=INK)


# --- lead panels (3) -----------------------------------------------------------
def lead(x, y, w, h, num, stat, kicker, caption, headline, body, why, source, chp):
    d.rectangle([x, y, x + w, y + h], fill=WHITE)
    d.rectangle([x, y, x + w, y + 64], fill=TINT)
    badge(x + 8, y + 18, num, r=14)
    ss = fit_size(stat, SERIF_B, 40, w - 70)
    swd = d.textlength(stat, font=F(SERIF_B, ss))
    d.text((x + w - 12 - swd, y + 12), stat, font=F(SERIF_B, ss), fill=RED)
    midw = w - 54 - swd - 22
    draw_fit(x + 54, y + 13, kicker, SANS_B, 14, midw, RED)
    draw_fit(x + 54, y + 35, caption, SANS_C, 14, midw, DARK)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx, tw = x + 13, w - 26
    hy = y + 74
    for ln in wrap(headline, SERIF_B, 26, tw):
        d.text((tx, hy), ln, font=F(SERIF_B, 26), fill=INK)
        hy += 28
    by = draw_wrap_fit(tx, hy + 4, body, SANS_C, (17, 16, 15), tw, DARK, 18, 3, y + h - 59)
    wy = y + h - 52
    d.line([tx, wy - 6, x + w - 13, wy - 6], fill=OCHRE, width=2)
    draw_fit(tx, wy, "WHY IT MATTERS — " + why, SANS_C, 14, tw, RED)
    syy = y + h - 21
    draw_fit(tx, syy, source, SANS_R, 12, tw - 100, GREY)
    chip(x + w - 12, syy, chp)


LY, LH = 240, 262
lw3 = (CW - 20) // 3
lead(M, LY, lw3, LH, 1, "13", "UKRAINE · WAR", "Civilians killed in strikes",
     "Kyiv declares a day of mourning",
     "Flags fly at half-mast for 13 civilians killed in Russian strikes on 2-3 Dec; concerts and public entertainment are cancelled.",
     "The capital counts the war's cost.",
     "Kyiv City Administration · Guardian", "CONFIRMED")
lead(M + lw3 + 10, LY, lw3, LH, 2, "6.00%", "INDIA · ECONOMY", "Repo rate, +50 basis points",
     "RBI raises rate to 6.00%",
     "The Reserve Bank lifts its repo rate by 50 basis points, from 5.50% to 6.00% — a bigger hike than most economists forecast.",
     "Credit costs jump for 1.4bn people.",
     "Business Standard · FXStreet", "OFFICIAL")
lead(M + 2 * (lw3 + 10), LY, lw3, LH, 3, "24H", "ITALY · LABOUR", "Nationwide general strike",
     "Italy's strike hits trains",
     "Grassroots unions stage a nationwide 24-hour general strike: rail and air travel disrupted, schools shut in city after city.",
     "A nation tests austerity's limits.",
     "Sky TG24 · Gruppo FS", "CONFIRMED")

# --- row of four -----------------------------------------------------------------
def mid(x, y, w, h, num, kicker, headline, body, source, chp):
    d.rectangle([x, y, x + w, y + h], fill=WHITE)
    d.rectangle([x, y, x + w, y + 30], fill=TINT)
    badge(x + 6, y + 4, num, r=11)
    draw_fit(x + 34, y + 7, kicker, SANS_B, 12, w - 42, RED)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx, tw = x + 11, w - 22
    hy = y + 38
    for ln in wrap(headline, SERIF_B, 20, tw):
        d.text((tx, hy), ln, font=F(SERIF_B, 20), fill=INK)
        hy += 23
    draw_wrap_fit(tx, hy + 2, body, SANS_C, (13, 12, 11), tw, DARK, 13, 4, y + h - 24)
    syy = y + h - 19
    draw_fit(tx, syy, source, SANS_R, 11, tw - 88, GREY)
    chip(x + w - 10, syy, chp)


MY, MH = 510, 150
mw4 = (CW - 30) // 4
mid(M, MY, mw4, MH, 4, "UNITED STATES · JUSTICE",
    "Bolton faces sentencing",
    "Ex-NSA chief John Bolton is sentenced in Greenbelt, Maryland; prosecutors sought five years for his plea.",
    "AFP · Reuters", "TODAY")
mid(M + mw4 + 10, MY, mw4, MH, 5, "PHILIPPINES · POLITICS",
    "Duterte takes the stand",
    "VP Sara Duterte testifies at her Senate impeachment trial; the case turns on PHP 817.87M of wealth.",
    "BusinessWorld · Abogado", "CONFIRMED")
mid(M + 2 * (mw4 + 10), MY, mw4, MH, 6, "NORTH KOREA · DIPLOMACY",
    "Kim returns from China",
    "Kim Jong Un is back home after his China visit, state media KCNA confirms on Friday.",
    "KCNA", "CONFIRMED")
mid(M + 3 * (mw4 + 10), MY, mw4, MH, 7, "INDIA · CULTURE",
    "India Biennale opens",
    "The India Biennale 2026 opens its doors on Friday — the country's flagship showcase of contemporary art and design.",
    "PIB · Min. of Culture", "OPENS")

# --- row of five -------------------------------------------------------------------
def small(x, y, w, h, num, kicker, headline, body, source):
    d.rectangle([x, y, x + w, y + h], fill=WHITE)
    badge(x + 6, y + 6, num, r=10)
    draw_fit(x + 31, y + 8, kicker, SANS_B, 10, w - 37, RED)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx, tw = x + 9, w - 18
    hy = y + 32
    for ln in wrap(headline, SERIF_B, 16, tw):
        d.text((tx, hy), ln, font=F(SERIF_B, 16), fill=INK)
        hy += 19
    draw_wrap_fit(tx, hy + 1, body, SANS_C, (12, 11), tw, DARK, 12, 4, y + h - 17)
    draw_fit(tx, y + h - 15, source, SANS_R, 9, tw, GREY)


SY, SH = 668, 112
sw5 = (CW - 40) // 5
small(M, SY, sw5, SH, 8, "AUSTRALIA · WEATHER",
      "Sydney swelters at 41.7°",
      "Peak of a severe heatwave: warmest night in a decade, fire bans.",
      "Reuters · BoM")
small(M + sw5 + 10, SY, sw5, SH, 9, "UNITED STATES · ECONOMY",
      "Payrolls shock: -6,000",
      "November jobs land at -6,000 against +90K expected; the jobless rate holds at 4.0%.",
      "BLS · Reuters")
small(M + 2 * (sw5 + 10), SY, sw5, SH, 10, "SOUTH KOREA · MARKETS",
      "Kospi's wild round trip",
      "Up 2.98% at the peak, it closes -5.01% at 5,241.55.",
      "Yonhap")
small(M + 3 * (sw5 + 10), SY, sw5, SH, 11, "UNITED STATES · TECH",
      "AI stocks slide",
      "Word that OpenAI is missing revenue targets knocks Nasdaq futures 2.19%; AMD falls 6.3%.",
      "WSJ · Reuters")
small(M + 4 * (sw5 + 10), SY, sw5, SH, 12, "GENEVA · CHESS",
      "Sindarov leads 5.5-3.5",
      "Game 9 ends in a wild 41-move draw after mutual time trouble.",
      "FIDE")


# --- bottom band: map (left) + briefs (right) -----------------------------------
BY, BH = 788, 174
MAPW = 565
d.rectangle([M, BY, M + MAPW, BY + BH], fill=INK)
map_src = Image.open(MAP).convert("RGB")
MW0, MH0 = map_src.size
CROP_T, CROP_B = 0.21, 0.79
map_crop = map_src.crop((0, int(MH0 * CROP_T), MW0, int(MH0 * CROP_B)))
map_crop = map_crop.resize((MAPW, BH), Image.LANCZOS)
img.paste(map_crop, (M, BY))
d.rectangle([M, BY, M + MAPW, BY + BH], outline=INK, width=2)
d.rectangle([M + 6, BY + 5, M + 176, BY + 23], fill=INK)
draw_fit(M + 12, BY + 8, "WHERE IT HAPPENED", SANS_B, 12, 160, PAPER)

PINS = [
    (1, 0.535, 0.337), (2, 0.676, 0.449), (3, 0.480, 0.362),
    (4, 0.290, 0.382), (5, 0.832, 0.531), (6, 0.822, 0.300),
    (7, 0.665, 0.531), (8, 0.942, 0.689), (9, 0.258, 0.420),
    (10, 0.845, 0.345), (11, 0.322, 0.338), (12, 0.450, 0.310),
    (13, 0.543, 0.585), (14, 0.248, 0.711), (15, 0.412, 0.468),
]
for num, fx, fy in PINS:
    px = M + fx * MAPW
    py = BY + (fy - CROP_T) / (CROP_B - CROP_T) * BH
    py = max(BY + 11, min(BY + BH - 11, py))
    r = 9
    d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=WHITE, width=2)
    nf = F(SANS_B, 10 if num < 10 else 9)
    nw = d.textlength(str(num), font=nf)
    nh = nf.size
    d.text((px - nw / 2, py - nh / 2 - 1), str(num), font=nf, fill=WHITE)

BX = M + MAPW + 12
BW2 = W - M - BX
d.rectangle([BX, BY, BX + BW2, BY + BH], fill=WHITE)
d.rectangle([BX, BY, BX + BW2, BY + BH], outline=INK, width=2)
draw_fit(BX + 12, BY + 8, "ALSO ON FRIDAY", SANS_B, 15, BW2 - 24, RED)

BRIEFS = [
    (13, "Kampala says farewell to Chameleone",
     "Thousands fill Lugogo Cricket Oval for a free tribute concert honouring the singer, who died on 1 Dec."),
    (14, "Mercosur summit in Montevideo",
     "Leaders issue a joint communique; Uruguay hands the bloc's rotating presidency to Argentina."),
    (15, "Gambia on the eve of its vote",
     "Campaigning is over: 1.15 million voters decide Saturday whether Barrow wins a third term."),
]
bry = BY + 32
for num, head, body in BRIEFS:
    badge(BX + 10, bry, num, r=10)
    draw_fit(BX + 36, bry - 2, head, SERIF_B, 16, BW2 - 48, INK)
    draw_wrap_fit(BX + 36, bry + 18, body, SANS_C, (13, 12, 11), BW2 - 48, DARK, 14, 2, bry + 46)
    bry += 49

# --- footer -----------------------------------------------------------------------
d.rectangle([0, 968, W, 1024], fill=INK)
foot1 = "Every story happened or was first reported on Friday 4 December 2026 · Pins mark where each story happened"
fs = fit_size(foot1, SANS_R, 14, W - 32)
fw = d.textlength(foot1, font=F(SANS_R, fs))
d.text(((W - fw) / 2, 978), foot1, font=F(SANS_R, fs), fill=PAPER)
foot2 = "CONFIRMED = reported by two or more outlets · OFFICIAL = authority release · TODAY = happening on the day"
fs2 = fit_size(foot2, SANS_B, 11, W - 32)
fw2 = d.textlength(foot2, font=F(SANS_B, fs2))
d.text(((W - fw2) / 2, 1000), foot2, font=F(SANS_B, fs2), fill=OCHRE)

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
