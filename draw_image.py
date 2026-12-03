#!/usr/bin/env python3
"""Draw 'The Day in One Picture' for Thursday, December 3, 2026.

A newspaper front page summarising the day's world news, drawn with Pillow
from the facts baked in below. Deterministic: no network, no clock, no
randomness, so every run writes the same bytes.

Run: python3 draw_image.py   (writes entry.png in this directory)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm off-white
INK = (20, 20, 20)          # near-black text
NAVY = (20, 33, 61)         # header / dark panels
GOLD = (201, 162, 39)       # accent rule
RED = (178, 34, 34)         # negative / alert
GREEN = (27, 120, 55)       # positive
GREY = (90, 90, 90)         # captions
CARD = (255, 255, 255)      # panel fill
LINE = (120, 120, 120)      # panel border


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, path, start, minimum, max_w, max_h, spacing=1.18):
    """Largest font size (start..minimum) whose wrapped text fits max_w x max_h."""
    size = start
    while size >= minimum:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) * int(size * spacing) <= max_h:
            return fnt, lines
        size -= 1
    fnt = font(path, minimum)
    return fnt, wrap(draw, text, fnt, max_w)


def fit_line(draw, text, path, start, minimum, max_w):
    """Largest font size for a single line that fits max_w."""
    size = start
    while size > minimum:
        fnt = font(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 1
    return font(path, minimum)


def draw_lines(draw, lines, fnt, x, y, color, spacing=1.18):
    step = int(fnt.size * spacing)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += step
    return y


def panel(draw, x, y, w, h, fill=CARD, border=LINE, width=2):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=border, width=width)


def tag(draw, x, y, text, color=RED):
    fnt = font(SANS_B, 23)
    draw.text((x, y), text, font=fnt, fill=color)
    return fnt.size


def headline(draw, x, y, text, max_w, start=38):
    fnt = fit_line(draw, text, SANS_B, start, 24, max_w)
    draw.text((x, y), text, font=fnt, fill=INK)
    return y + fnt.size + 6


def body(draw, x, y, text, max_w, max_h, start=27):
    fnt, lines = fit_text(draw, text, SANS, start, 19, max_w, max_h)
    return draw_lines(draw, lines, fnt, x, y, INK)


def vbar_chart(draw, x, y, w, h, bars, floor=48000, ceil=60000):
    """Simple vertical bar chart. bars: list of (label, value, color)."""
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=(250, 248, 242), outline=LINE, width=1)
    n = len(bars)
    slot = w // n
    bw = min(58, slot - 26)
    lab_f = font(SANS, 17)
    val_f = font(SANS_B, 19)
    for i, (label, value, color) in enumerate(bars):
        cx = x + slot * i + slot // 2
        frac = (value - floor) / (ceil - floor)
        bh = int(frac * (h - 58))
        top = y + h - 30 - bh
        draw.rectangle([cx - bw // 2, top, cx + bw // 2, y + h - 30], fill=color)
        vt = f"${value:,}"
        draw.text((cx - draw.textlength(vt, font=val_f) / 2, top - 24), vt,
                  font=val_f, fill=INK)
        lt = label
        draw.text((cx - draw.textlength(lt, font=lab_f) / 2, y + h - 26), lt,
                  font=lab_f, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W - 1, 139], fill=NAVY)
    d.rectangle([0, 136, W - 1, 139], fill=GOLD)
    kick = font(SANS_B, 26)
    t = "THE DAY IN ONE PICTURE"
    d.text(((W - d.textlength(t, font=kick)) / 2, 18), t, font=kick, fill=GOLD)
    title = font(SERIF_B, 56)
    t = "Thursday, December 3, 2026"
    d.text(((W - d.textlength(t, font=title)) / 2, 52), t, font=title, fill=(255, 255, 255))

    # ---- lead: Bitcoin crash ----
    x, y, w, h = 24, 156, 976, 208
    panel(d, x, y, w, h)
    tx = x + 22
    ty = y + 14
    tag(d, tx, ty, "CRYPTO CRASH")
    ty = headline(d, tx, ty + 30, "Bitcoin crashes to a two-year low", 640, start=40)
    body(d, tx, ty, "Bitcoin plunged to about $50,860, its lowest since "
         "August 2024 and its biggest one-day drop since the FTX collapse, "
         "after U.S. warnings that AI threatens encryption. It bounced back "
         "to about $54,300 by 11:30 a.m.",
         640, 110, start=27)
    vbar_chart(d, x + 700, y + 16, 252, h - 32,
               [("Dec 2", 58935, GREY), ("Low", 50860, RED), ("11:30 a.m.", 54316, RED)],
               floor=48000, ceil=60000)

    # ---- row 2: Hormuz | Ukraine ----
    y2, h2 = 380, 216
    w2 = 478
    # Hormuz
    panel(d, 24, y2, w2, h2)
    tx = 24 + 20
    ty = y2 + 12
    tag(d, tx, ty, "WAR IN THE GULF")
    ty = headline(d, tx, ty + 30, "Tanker hits mine off Hormuz", w2 - 40, start=33)
    body(d, tx, ty, "An oil tanker exploded and caught fire after hitting a sea "
         "mine while leaving the Strait of Hormuz, Iran's Revolutionary "
         "Guard said. Brent crude held near $95 a barrel.",
         w2 - 40, 108, start=26)
    # Ukraine
    panel(d, 522, y2, w2, h2)
    tx = 522 + 20
    ty = y2 + 12
    tag(d, tx, ty, "UKRAINE")
    ty = headline(d, tx, ty + 30, "Strikes kill 25 across Ukraine", w2 - 40, start=33)
    body(d, tx, ty, "Russian strikes hit a Kyiv shopping center and a Kharkiv "
         "bus station, and damaged the German embassy in Kyiv. Germany "
         "summoned Russia's ambassador over the damage.",
         w2 - 40, 108, start=26)

    # ---- row 3: Epstein bill | Nvidia ----
    y3, h3 = 612, 216
    # Epstein
    panel(d, 24, y3, w2, h3)
    tx = 24 + 20
    ty = y3 + 12
    tag(d, tx, ty, "WASHINGTON")
    ty = headline(d, tx, ty + 30, "Epstein files bill passes", w2 - 40, start=33)
    body(d, tx, ty, "The Senate passed the Epstein Files Transparency Act II "
         "unanimously, a day after the House voted 419–4. The bill now "
         "goes to President Trump.",
         w2 - 40, 108, start=26)
    # Nvidia
    panel(d, 522, y3, w2, h3)
    tx = 522 + 20
    ty = y3 + 12
    tag(d, tx, ty, "TECH")
    ty = headline(d, tx, ty + 30, "Huang grilled by Senate", w2 - 40, start=33)
    body(d, tx, ty, "Senators grilled Huang over chips reaching China and his "
         "link to an alleged Chinese spy. He denied lying, saying he 'did "
         "not see clearly' Nvidia's place in geopolitics.",
         w2 - 40, 108, start=26)

    # ---- markets strip (text lines with coloured values) ----
    def segments(draw, x, y, parts, fnt):
        cx = x
        for text, color in parts:
            draw.text((cx, y), text, font=fnt, fill=color)
            cx += draw.textlength(text, font=fnt)
        return cx

    my, mh = 844, 100
    panel(d, 24, my, 976, mh)
    tx = 24 + 20
    ty = my + 10
    tag(d, tx, ty, "MARKETS — WALL STREET SLIDES AT MIDDAY")
    m_f = font(SANS_B, 19)
    segments(d, tx, ty + 32, [
        ("Dow ", INK), ("-0.6%", RED), ("  ·  ", INK),
        ("S&P 500 ", INK), ("-0.3%", RED), ("  ·  ", INK),
        ("Nasdaq ", INK), ("-0.2%", RED), ("  ·  ", INK),
        ("Nikkei ", INK), ("+1.6%", GREEN), ("  ·  ", INK),
        ("KOSPI ", INK), ("+2.2%", GREEN),
    ], m_f)
    segments(d, tx, ty + 62, [
        ("Salesforce ", INK), ("-10%", RED), ("  ·  ", INK),
        ("Gold ", INK), ("$3,673", INK), ("  +2.7%", GREEN), ("  ·  ", INK),
        ("Brent near ", INK), ("$95", INK), ("  ·  ", INK),
        ("Dollar ", INK), ("105.04", INK),
    ], m_f)

    # ---- footer: also today + sources ----
    fy = 952
    f_f = font(SANS_B, 21)
    a_f = font(SANS, 21)
    prefix = "ALSO TODAY:  "
    pw = d.textlength(prefix, font=f_f)
    items = ("Nepal flood toll 5,366  ·  Google launches Gemini 4 Live  ·  "
             "Nobel Peace Prize chair removed  ·  Migrant boat sinks off "
             "Mauritania, 100+ feared dead")
    lines = wrap(d, items, a_f, 976 - pw)
    y = fy
    d.text((24, y), prefix, font=f_f, fill=RED)
    d.text((24 + pw, y), lines[0], font=a_f, fill=INK)
    y += 25
    for extra in lines[1:]:
        d.text((24, y), extra, font=a_f, fill=INK)
        y += 25
    s_f = font(SANS, 17)
    d.text((24, y + 2), "Sources: Reuters, AP, WSJ, CoinDesk, CNBC, BBC, USA TODAY  —  Thursday, December 3, 2026",
           font=s_f, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
