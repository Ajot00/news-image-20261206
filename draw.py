#!/usr/bin/env python3
"""Render THE WORLD — Sunday 6 December 2026 front page (1024x1024 PNG).

Fresh draw program for make.fun news-image-20261206, written in the build session.
Pillow, local render only. The graded entrypoint (main.py) is stdlib-only and only
copies the pre-rendered entry.png — see DESIGN.md / LEDGER.md for the story ledger.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 232)
INK = (25, 25, 25)
RED = (163, 22, 33)
GOLD = (185, 138, 47)
MUTED = (96, 90, 78)
FONT_DIR = "/usr/share/fonts/truetype/liberation"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "LiberationSerif-Regular.ttf"
SERIF_B = "LiberationSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(d, text, fnt, max_w):
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "...", font=fnt) > max_w:
        text = text[:-1]
    return text + "..."


def vgrad(d, x0, y0, x1, y1, top, bottom):
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / (n - 1) if n > 1 else 0
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def skyline(d, x, y_base, w, heights, color):
    # Row of flat-roofed buildings with a few lit windows.
    n = len(heights)
    bw = w / n
    for i, hh in enumerate(heights):
        bx = x + i * bw
        d.rectangle([bx + 1, y_base - hh, bx + bw - 1, y_base], fill=color)
        for wy in range(int(y_base - hh + 6), int(y_base - 4), 10):
            for wx in (bx + bw * 0.3, bx + bw * 0.65):
                if (i * 7 + int(wy)) % 3 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 130))


# ---------------------------------------------------------------- art: lead
def art_fort_hood(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (232, 165, 107), (122, 74, 107))
    # low sun
    d.ellipse([x + w - 110, y + 26, x + w - 46, y + 90], fill=(255, 226, 170))
    # base buildings + watchtower
    base = y + h
    d.rectangle([x, base - 74, x + 150, base], fill=(52, 44, 66))
    d.rectangle([x + 165, base - 96, x + 300, base], fill=(44, 38, 58))
    d.rectangle([x + 315, base - 130, x + 345, base], fill=(38, 32, 50))
    d.rectangle([x + 308, base - 146, x + 352, base - 130], fill=(38, 32, 50))
    d.rectangle([x + 360, base - 58, x + w, base], fill=(52, 44, 66))
    skyline(d, x + 8, base - 74, 140, [26, 34, 22, 30], (52, 44, 66))
    # flagpole, flag at half-mast
    fx = x + 52
    d.line([(fx, y + 34), (fx, base)], fill=(30, 28, 40), width=4)
    d.rectangle([fx + 4, y + 62, fx + 74, y + 96], fill=(178, 34, 52))
    for i in range(4):
        d.rectangle([fx + 4, y + 70 + i * 8, fx + 74, y + 73 + i * 8],
                    fill=(248, 243, 232))
    d.rectangle([fx + 4, y + 62, fx + 30, y + 80], fill=(38, 48, 96))
    # fence
    for px in range(x + 6, x + w - 4, 18):
        d.line([(px, base - 16), (px, base)], fill=(30, 28, 40), width=2)
    d.line([(x, base - 14), (x + w, base - 14)], fill=(30, 28, 40), width=2)


# ---------------------------------------------------------------- art: grid
def art_mine(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (238, 214, 170), (198, 158, 104))
    d.ellipse([x + w - 52, y + 8, x + w - 18, y + 42], fill=(255, 236, 180))
    d.polygon([(x, y + h), (x + w * 0.30, y + 12), (x + w * 0.55, y + h)],
              fill=(146, 104, 62))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.72, y + 6), (x + w, y + h)],
              fill=(120, 84, 50))
    # mine entrance + helmets
    d.polygon([(x + w * 0.44, y + h), (x + w * 0.50, y + h - 34),
               (x + w * 0.60, y + h - 34), (x + w * 0.66, y + h)],
              fill=(48, 36, 26))
    for hx in (0.52, 0.58):
        d.ellipse([x + w * hx - 5, y + h - 12, x + w * hx + 5, y + h - 2],
                  fill=(255, 200, 60))


def art_riyadh(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (222, 196, 150), (168, 120, 80))
    base = y + h
    # Kingdom Centre tower with its arch
    d.rectangle([x + w * 0.42, y + 8, x + w * 0.58, base], fill=(90, 78, 66))
    d.polygon([(x + w * 0.42, y + 8), (x + w * 0.50, y + 26),
               (x + w * 0.58, y + 8)], fill=(222, 196, 150))
    d.rectangle([x + w * 0.06, y + 34, x + w * 0.30, base], fill=(110, 96, 80))
    d.rectangle([x + w * 0.66, y + 26, x + w * 0.94, base], fill=(104, 90, 76))
    skyline(d, x + 4, base, w - 8, [18, 26, 14, 22], (90, 78, 66))
    # missile trails arcing up
    d.arc([x + 8, y + 0, x + 120, y + 60], 200, 340, fill=(255, 255, 255), width=2)
    d.arc([x + w - 130, y + 2, x + w - 10, y + 56], 200, 340,
          fill=(255, 255, 255), width=2)
    d.ellipse([x + 96, y + 4, x + 102, y + 10], fill=(255, 220, 120))
    d.ellipse([x + w - 34, y + 8, x + w - 28, y + 14], fill=(255, 220, 120))


def art_capitol(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (70, 96, 140), (168, 190, 214))
    base = y + h
    # dome
    d.ellipse([x + w * 0.38, y + 6, x + w * 0.62, y + 44], fill=(245, 240, 228))
    d.rectangle([x + w * 0.36, y + 40, x + w * 0.64, base], fill=(240, 234, 220))
    for cx in (0.38, 0.44, 0.50, 0.56, 0.62):
        d.rectangle([x + w * cx - 3, y + 48, x + w * cx + 3, base - 6],
                    fill=(210, 204, 190))
    d.rectangle([x + w * 0.30, y + 58, x + w * 0.70, base], fill=(226, 220, 206))
    # flag
    d.line([(x + w * 0.50, y + 2), (x + w * 0.50, y + 10)], fill=INK, width=2)
    # clock: funding deadline
    d.ellipse([x + 14, y + 10, x + 46, y + 42], fill=(248, 243, 232),
              outline=INK, width=2)
    d.line([(x + 30, y + 26), (x + 30, y + 16)], fill=INK, width=2)
    d.line([(x + 30, y + 26), (x + 40, y + 30)], fill=INK, width=2)


def art_kyiv(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (148, 158, 170), (96, 104, 118))
    base = y + h
    # St Sophia bell tower + gold domes
    d.rectangle([x + w * 0.10, y + 22, x + w * 0.24, base], fill=(214, 206, 188))
    d.polygon([(x + w * 0.08, y + 22), (x + w * 0.17, y + 6),
               (x + w * 0.26, y + 22)], fill=(120, 90, 50))
    for cx, cw in ((0.36, 0.10), (0.52, 0.12), (0.70, 0.10)):
        d.rectangle([x + w * cx, y + 40, x + w * (cx + cw), base],
                    fill=(226, 218, 200))
        d.ellipse([x + w * cx - 4, y + 26, x + w * (cx + cw) + 4, y + 46],
                  fill=(212, 160, 40))
    d.rectangle([x + w * 0.84, y + 30, x + w * 0.96, base], fill=(196, 188, 172))
    # grey clouds
    d.ellipse([x + 20, y + 6, x + 90, y + 20], fill=(190, 196, 204))
    d.ellipse([x + w - 110, y + 2, x + w - 40, y + 16], fill=(190, 196, 204))


def art_satellite(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (16, 24, 52), (44, 68, 110))
    for sx, sy in ((0.12, 0.2), (0.3, 0.12), (0.55, 0.28), (0.8, 0.14),
                   (0.92, 0.5), (0.2, 0.55), (0.68, 0.62)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3],
                  fill=(255, 255, 255))
    # satellite: body + panels
    cx, cy = x + w * 0.62, y + h * 0.42
    d.rectangle([cx - 26, cy - 8, cx - 4, cy + 8], fill=(150, 170, 210))
    d.rectangle([cx + 4, cy - 8, cx + 26, cy + 8], fill=(150, 170, 210))
    d.rectangle([cx - 10, cy - 12, cx + 10, cy + 12], fill=(220, 225, 235))
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(212, 160, 40))
    # interceptor arc + burst
    d.arc([x + 6, y + h - 30, x + w * 0.7, y + h], 300, 30,
          fill=(255, 220, 120), width=2)
    d.ellipse([x + 18, y + h - 18, x + 30, y + h - 6], fill=(255, 220, 120))
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([(x + w * 0.30 + 10 * math.cos(a), y + h * 0.30 + 10 * math.sin(a)),
                (x + w * 0.30 + 18 * math.cos(a), y + h * 0.30 + 18 * math.sin(a))],
               fill=(255, 220, 120), width=2)


def art_hormuz(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h * 0.62, (240, 214, 160), (190, 150, 100))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, sea_y, x + w, y + h], fill=(46, 110, 128))
    # Doha skyline
    skyline(d, x + 6, sea_y, w * 0.5, [20, 30, 16, 26], (120, 100, 80))
    # tanker + small boats
    d.rectangle([x + w * 0.55, sea_y + 8, x + w * 0.92, sea_y + 22],
                fill=(40, 36, 34))
    d.rectangle([x + w * 0.80, sea_y - 2, x + w * 0.88, sea_y + 8],
                fill=(40, 36, 34))
    # small sailboat: hull + mast + sail
    d.line([(x + w * 0.20, sea_y + 16), (x + w * 0.20, sea_y + 2)],
           fill=(60, 50, 44), width=2)
    d.polygon([(x + w * 0.20, sea_y + 3), (x + w * 0.20, sea_y + 15),
               (x + w * 0.28, sea_y + 15)], fill=(250, 244, 230))
    d.rectangle([x + w * 0.15, sea_y + 15, x + w * 0.25, sea_y + 21],
                fill=(90, 70, 50))
    # sun + waves (kept inside the art box)
    d.ellipse([x + w - 46, y + 6, x + w - 14, y + 38], fill=(255, 226, 170))
    for wy in (sea_y + 14, sea_y + 22):
        d.line([(x + 8, wy), (x + w - 8, wy)], fill=(140, 200, 210), width=2)

def art_f16(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (140, 180, 210), (210, 226, 238))
    # clouds
    d.ellipse([x + 12, y + 8, x + 80, y + 22], fill=(255, 255, 255))
    d.ellipse([x + w - 90, y + 46, x + w - 20, y + 60], fill=(255, 255, 255))
    # jet silhouette, nose right, banking
    cx, cy = x + w * 0.5, y + h * 0.5
    d.polygon([(cx - 66, cy + 2), (cx - 20, cy - 6), (cx + 52, cy - 2),
               (cx + 66, cy + 2), (cx + 52, cy + 6), (cx - 20, cy + 10)],
              fill=(52, 60, 72))
    d.polygon([(cx - 8, cy - 6), (cx + 8, cy - 26), (cx + 16, cy - 6)],
              fill=(52, 60, 72))
    d.polygon([(cx - 8, cy + 8), (cx + 2, cy + 26), (cx + 12, cy + 8)],
              fill=(52, 60, 72))
    # dashed flight path + question mark
    for i in range(0, 60, 12):
        d.line([(x + 10 + i, y + h - 14 - i // 3), (x + 18 + i, y + h - 14 - i // 3)],
               fill=(163, 22, 33), width=2)
    d.text((x + w - 34, y + 4), "?", font=font(SERIF_B, 26), fill=RED)


def art_crypto(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (18, 60, 66), (40, 100, 104))
    # circuit traces
    for ty in (12, 30, 52):
        d.line([(x + 8, y + ty), (x + w - 8, y + ty)], fill=(90, 160, 160), width=1)
        d.ellipse([x + w - 14, y + ty - 3, x + w - 8, y + ty + 3],
                  fill=(255, 220, 120))
    # padlock
    cx, cy = x + w * 0.5, y + h * 0.52
    d.arc([cx - 20, cy - 30, cx + 20, cy + 6], 180, 360, fill=(255, 220, 120),
          width=5)
    d.rounded_rectangle([cx - 28, cy - 6, cx + 28, cy + 28], radius=6,
                        fill=(240, 236, 224))
    d.ellipse([cx - 5, cy + 4, cx + 5, cy + 14], fill=(18, 60, 66))
    d.rectangle([cx - 2, cy + 12, cx + 2, cy + 22], fill=(18, 60, 66))
    # binary dots
    for bx, by in ((0.1, 0.75), (0.86, 0.2), (0.9, 0.78), (0.08, 0.3)):
        d.ellipse([x + w * bx, y + h * by, x + w * bx + 4, y + h * by + 4],
                  fill=(255, 220, 120))


def art_court(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (238, 228, 208), (200, 186, 158))
    base = y + h
    # courthouse pediment + columns
    d.polygon([(x + w * 0.12, y + 26), (x + w * 0.50, y + 4),
               (x + w * 0.88, y + 26)], fill=(186, 172, 138), outline=INK)
    d.rectangle([x + w * 0.12, y + 26, x + w * 0.88, y + 32], fill=(176, 162, 128))
    for cx in (0.20, 0.38, 0.56, 0.74):
        d.rectangle([x + w * cx - 6, y + 32, x + w * cx + 6, base - 8],
                    fill=(232, 222, 200), outline=(150, 142, 122))
    d.rectangle([x + w * 0.12, base - 8, x + w * 0.88, base], fill=(196, 184, 158))
    # letter, bottom right
    lx, ly = x + w * 0.66, y + h - 30
    d.rectangle([lx, ly, lx + 52, ly + 26], fill=(255, 255, 255),
                outline=INK, width=1)
    for i in range(3):
        d.line([(lx + 6, ly + 6 + i * 6), (lx + 46, ly + 6 + i * 6)],
               fill=(120, 116, 108), width=1)


def art_football(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (120, 150, 190), (170, 195, 220))
    # stands: crowd dots
    for row in range(3):
        for i in range(16):
            cc = (200, 60, 60) if (i + row) % 5 == 0 else (240, 236, 224)
            d.ellipse([x + 10 + i * 20, y + 8 + row * 10,
                       x + 18 + i * 20, y + 16 + row * 10], fill=cc)
    pitch_y = y + 36
    d.rectangle([x, pitch_y, x + w, y + h], fill=(56, 140, 70))
    d.line([(x, pitch_y + 16), (x + w, pitch_y + 16)], fill=(255, 255, 255),
           width=1)
    # goalposts + ball (kept inside the art box)
    d.rectangle([x + 14, pitch_y + 2, x + 20, pitch_y + 20], outline=(255, 255, 255),
                width=2)
    d.line([(x + 14, pitch_y + 2), (x + 58, pitch_y + 2)], fill=(255, 255, 255),
           width=2)
    d.ellipse([x + w - 52, pitch_y + 4, x + w - 28, pitch_y + 24],
              fill=(255, 255, 255), outline=INK, width=1)
    d.polygon([(x + w - 44, pitch_y + 10), (x + w - 36, pitch_y + 10),
               (x + w - 40, pitch_y + 18)], fill=INK)


def art_beirut(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (240, 196, 140), (196, 130, 84))
    base = y + h
    d.rectangle([x + w * 0.04, y + 18, x + w * 0.30, base], fill=(150, 116, 82))
    d.rectangle([x + w * 0.36, y + 8, x + w * 0.62, base], fill=(130, 98, 68))
    d.rectangle([x + w * 0.68, y + 22, x + w * 0.96, base], fill=(158, 122, 86))
    skyline(d, x + 4, base, w - 8, [22, 30, 18], (130, 98, 68))
    # protest banners on sticks
    for bx, col in ((0.22, (163, 22, 33)), (0.52, (240, 236, 224)),
                    (0.80, (38, 48, 96))):
        px = x + w * bx
        d.line([(px, y + 30), (px, base - 6)], fill=(60, 48, 38), width=2)
        d.rectangle([px, y + 30, px + 44, y + 44], fill=col, outline=INK, width=1)
    # crowd dots
    for i in range(12):
        d.ellipse([x + 12 + i * 26, base - 12, x + 20 + i * 26, base - 4],
                  fill=(52, 44, 40))


def art_temple(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (250, 228, 180), (226, 170, 100))
    base = y + h
    # gopuram: stepped tower, 6 steps of 8px so it fits the 62px art box
    cx = x + w * 0.5
    for i, (ww, hh) in enumerate(((120, 8), (104, 8), (88, 8), (72, 8),
                                  (56, 8), (40, 8))):
        yy = base - 6 - (i + 1) * 8
        col = (176, 84, 52) if i % 2 == 0 else (212, 160, 40)
        d.rectangle([cx - ww / 2, yy, cx + ww / 2, yy + 8], fill=col)
    d.polygon([(cx - 12, base - 54), (cx, base - 62), (cx + 12, base - 54)],
              fill=(212, 160, 40))
    # flags + lamps
    d.line([(cx - 74, y + 14), (cx - 74, y + 44)], fill=INK, width=2)
    d.polygon([(cx - 74, y + 14), (cx - 52, y + 20), (cx - 74, y + 26)],
              fill=(163, 22, 33))
    for lx in (0.2, 0.8):
        d.ellipse([x + w * lx - 4, base - 14, x + w * lx + 4, base - 6],
                  fill=(255, 220, 120))


# ---------------------------------------------------------------- layout
def draw_scene_cell(d, x, y, w, h, art_fn, headline, explainer, tag, why):
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)
    art_fn(d, x + 1, y + 1, w - 2, 62)
    d.line([(x + 1, y + 63), (x + w - 1, y + 63)], fill=GOLD, width=1)
    tx = x + 10
    tw = w - 20
    hl = wrap(d, headline, font(SERIF_B, 17), tw)[:2]
    yy = y + 68
    for ln in hl:
        d.text((tx, yy), ln, font=font(SERIF_B, 17), fill=INK)
        yy += 18
    ex = wrap(d, explainer, font(SERIF, 11), tw)[:2]
    yy = y + 106
    for ln in ex:
        d.text((tx, yy), ln, font=font(SERIF, 11), fill=INK)
        yy += 12
    d.text((tx, y + h - 26), tag, font=font(SERIF_B, 10), fill=RED)
    d.text((tx, y + h - 14), trunc(d, why, font(SERIF_I, 10), tw),
           font=font(SERIF_I, 10), fill=MUTED)


SCENES = [
    # (art, headline, explainer, tag, why)
    (art_mine,
     "8 HOSTAGES DEAD AS PAKISTAN MINE SIEGE ENDS",
     "All 7 gunmen killed at Barrick's Reko Diq camp; 1 Australian, 2 South Africans among the dead.",
     "CONFIRMED · AP, REUTERS",
     "Why: deadliest attack on a foreign-run mine in years."),
    (art_riyadh,
     "SAUDI COALITION HITS BACK AS HOUTHIS THREATEN RIYADH",
     "Riyadh vows a \u201cdecisive military response\u201d to Houthi attacks on Saudi soil.",
     "REPORTED · JAPAN TODAY",
     "Why: the Gulf war edges closer to the Saudi capital."),
    (art_capitol,
     "DEMOCRATS USE IRAN WAR AS SHUTDOWN LEVERAGE",
     "Party seeks curbs on Trump's war as the funding deadline looms.",
     "REPORTED · JAPAN TODAY",
     "Why: the war now drives the budget fight."),
    (art_kyiv,
     "600,000+ RUSSIAN TROOPS KILLED, SAYS UK SPY CHIEF",
     "MI6 head gives the starkest Western toll of the Ukraine war.",
     "REPORTED · JAPAN TODAY",
     "Why: the war's cost, stated in one number."),
    (art_satellite,
     "CHINA TESTED SATELLITE MISSILE SHOT \u2014 REUTERS",
     "Orbital projectile tried to hit a ground-fired missile in late October.",
     "REPORTED · REUTERS",
     "Why: a new rung in the space-weapons race."),
    (art_hormuz,
     "UN CHIEF: HORMUZ CAN REOPEN IF US RESPECTS IRAN",
     "Guterres names a deal in Doha: open the strait, accept enrichment.",
     "REPORTED · MING PAO",
     "Why: the clearest off-ramp since February."),
    (art_f16,
     "DID FRIENDLY FIRE DOWN THE F-16?",
     "US opens a probe into the jet lost near Iran; Tehran claims the rescue boat.",
     "REPORTED · WSJ",
     "Why: the answer reframes the first US jet loss."),
    (art_crypto,
     "AI LABS FIND CRACKS IN INTERNET CRYPTOGRAPHY",
     "OpenAI and Anthropic warn the maths guarding the web may not hold.",
     "REPORTED · THE VERGE",
     "Why: the builders of AI flag the risk themselves."),
    (art_court,
     "MANGIONE: \u2018NOT A HERO\u2019, ASKS FOR 25 YEARS",
     "In a letter to the judge he apologises; sentencing comes this month.",
     "CONFIRMED · BBC, SCMP",
     "Why: the healthcare-anger case reaches its end."),
    (art_football,
     "THIAGO'S 88TH-MINUTE STUNNER HOLDS MAN CITY",
     "Brentford 1\u20131 City: Haaland scores, then Thiago strikes late.",
     "CONFIRMED · DATELINE WIRE",
     "Why: the title race stays wide open."),
    (art_beirut,
     "HEZBOLLAH VOWS MORE PROTESTS AS UNREST HITS DAY 5",
     "Beirut street crisis becomes a sustained political standoff.",
     "REPORTED · DATELINE WIRE",
     "Why: day five, and no end in sight."),
    (art_temple,
     "MODI OPENS POLICE CHIEFS' MEET IN TIRUPATI",
     "61st DGP conference gathers India's top police leadership.",
     "REPORTED · JAGRAN",
     "Why: the year's biggest security review."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer border
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=2)
    # ---- masthead
    d.text((W / 2, 4), "THE WORLD", font=font(SERIF_B, 44), fill=INK,
           anchor="ma")
    d.line([(14, 54), (W - 14, 54)], fill=INK, width=1)
    d.text((14, 58), "SUNDAY, 6 DECEMBER 2026", font=font(SERIF_B, 17), fill=INK)
    d.text((W - 14, 60), "13 DRAWN SCENES · EVERY STORY SOURCED",
           font=font(SERIF_B, 12), fill=RED, anchor="ra")
    d.line([(14, 78), (W - 14, 78)], fill=INK, width=2)
    # ---- lead scene: Fort Hood
    lx, ly, lw, lh = 14, 84, 996, 200
    d.rectangle([lx, ly, lx + lw - 1, ly + lh - 1], outline=INK, width=1)
    art_fort_hood(d, lx + 1, ly + 1, 428, lh - 2)
    d.line([(lx + 429, ly + 1), (lx + 429, ly + lh - 1)], fill=GOLD, width=1)
    tx = lx + 444
    tw = lx + lw - 16 - tx
    d.text((tx, ly + 10), "FORT HOOD KILLER EXECUTED", font=font(SERIF_B, 29),
           fill=INK)
    d.text((tx, ly + 42), "BY FIRING SQUAD", font=font(SERIF_B, 29), fill=INK)
    d.text((tx, ly + 80), "Nidal Hasan, 56, dies at 1:17 p.m. \u2014 the first US military",
           font=font(SERIF, 14), fill=INK)
    d.text((tx, ly + 97), "execution since 1961 \u2014 at the base where he killed 13 in 2009.",
           font=font(SERIF, 14), fill=INK)
    d.text((tx, ly + 122), "CONFIRMED · AP, CNN, WSJ",
           font=font(SERIF_B, 11), fill=RED)
    d.text((tx, ly + 142), "Why: 65 years since the last military execution;",
           font=font(SERIF_I, 13), fill=MUTED)
    d.text((tx, ly + 159), "justice carried out at the scene of the crime.",
           font=font(SERIF_I, 13), fill=MUTED)
    d.text((tx, ly + 182), "14 soldiers fired \u2014 4 live rounds, 9 blanks, 1 officer in charge.",
           font=font(SERIF_B, 13), fill=INK)
    # ---- grid: 12 scenes, 3 cols x 4 rows
    gx, gy = 14, 290
    cw, ch, gap = 328, 160, 4
    for i, (art_fn, headline, explainer, tag, why) in enumerate(SCENES):
        cx = gx + (i % 3) * (cw + gap)
        cy = gy + (i // 3) * (ch + gap)
        draw_scene_cell(d, cx, cy, cw, ch, art_fn, headline, explainer, tag, why)
    # ---- footer: date-check panel
    fy = 946
    d.line([(14, fy), (W - 14, fy)], fill=INK, width=2)
    d.text((14, fy + 8), "DATE CHECK \u2014 NOT 6 DECEMBER NEWS, EXCLUDED:",
           font=font(SERIF_B, 11), fill=RED)
    dc = ("Fujian tunnel fire, 26 dead (Fri 4 Dec) · Hadjar's maiden F1 pole (Sat 5 Dec) · "
          "F-16 downed off Iran (Sat 5 Dec) · Waltz named press secretary (Fri 4 Dec) · "
          "John Wayne forest renaming (Fri 4 Dec) · Bolton jailed (Fri 4 Dec) · "
          "Gukesh\u2013Sindarov game 8 draw (Thu 3 Dec) · New Asia Forum, $194bn pipeline "
          "(3\u20134 Dec) · BioWare closure (21 Oct) · Trump\u2013Xi\u2013Putin summit (19 Nov)")
    lines = wrap(d, dc, font(SERIF, 11), W - 28)
    yy = fy + 24
    for ln in lines[:3]:
        d.text((14, yy), ln, font=font(SERIF, 11), fill=INK)
        yy += 14
    d.text((14, fy + 66),
           "Sources: AP · Reuters · WSJ · CNN · BBC · Japan Today · SCMP · The Verge · "
           "Dateline Wire · Jagran",
           font=font(SERIF, 10), fill=MUTED)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
