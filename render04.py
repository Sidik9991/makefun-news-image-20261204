# render04.py — draws the 4 December 2026 FULL-DAY atlas edition (1024x1024).
# Pure PIL, stdlib + Pillow only, fully deterministic: fixed seed, no network,
# no timestamps in the image. Run: python3 render04.py [out.png]
import sys
from PIL import Image, ImageDraw, ImageFont

import data04 as D

W, H = 1024, 1024
INK = (17, 17, 17)
PAPER = (255, 255, 255)
GREY = (90, 90, 90)
LGREY = (217, 217, 217)
RULE = (150, 150, 150)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
TEAL = (13, 110, 110)
OCHRE = (180, 83, 9)
GREEN = (21, 101, 52)
SKY = (186, 214, 235)
SAND = (238, 226, 196)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, s, f_path, size, max_w, max_lines):
    """Shrink font until text wraps to max_lines; returns (font, lines)."""
    while size >= 7:
        f = font(f_path, size)
        lines = wrap(draw, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    return font(f_path, 7), wrap(draw, s, font(f_path, 7), max_w)[:max_lines]


def spaced(draw, xy, s, f, fill, tracking=3):
    """Draw text with letter tracking."""
    x, y = xy
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


# ---------------------------------------------------------------- scenes
def scene(draw, key, x, y, w, h):
    """Small flat-colour pictorial scene for a story. All geometry is local."""
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=(238, 238, 236))
    if key == "kyiv":
        draw.rectangle([x, y, x + w, y + h * 0.55], fill=(43, 58, 84))
        for i, bh in enumerate([0.30, 0.44, 0.36, 0.52, 0.27]):
            bx = x + 8 + i * (w - 16) / 5
            bw = (w - 16) / 5 - 6
            draw.rectangle([bx, y + h * 0.62 - h * bh, bx + bw, y + h * 0.62], fill=(20, 26, 40))
        cx, cy = x + w * 0.68, y + h * 0.30
        for dx, dy in [(0, -26), (18, -18), (26, 0), (18, 18), (0, 26), (-18, 18), (-26, 0), (-18, -18)]:
            draw.line([cx, cy, cx + dx, cy + dy], fill=(255, 150, 40), width=4)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 190, 60))
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 120, 116))
    elif key == "bitcoin":
        draw.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
        cx, cy, r = x + w * 0.30, y + h * 0.52, min(w, h) * 0.30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
        draw.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72], outline=(255, 255, 255), width=2)
        bf = font(SANS_B, int(r))
        draw.text((cx, cy), "B", font=bf, fill=(255, 255, 255), anchor="mm")
        pts = [(x + w * 0.52, y + h * 0.30), (x + w * 0.64, y + h * 0.45), (x + w * 0.76, y + h * 0.38),
               (x + w * 0.88, y + h * 0.62), (x + w * 0.97, y + h * 0.78)]
        draw.line(pts, fill=(220, 60, 60), width=4)
        draw.polygon([(pts[-1][0] - 9, pts[-1][1] - 2), (pts[-1][0] + 2, pts[-1][1] - 9), (pts[-1][0] + 2, pts[-1][1] + 9)],
                     fill=(220, 60, 60))
    elif key == "senate":
        draw.rectangle([x, y, x + w, y + h], fill=(38, 52, 74))
        for i in range(5):
            cx = x + w * (0.12 + i * 0.19)
            draw.rectangle([cx - 5, y + h * 0.30, cx + 5, y + h * 0.62], fill=(210, 205, 190))
            draw.ellipse([cx - 8, cy if False else y + h * 0.22, cx + 8, y + h * 0.34], fill=(210, 205, 190))
        draw.rectangle([x + w * 0.06, y + h * 0.62, x + w * 0.94, y + h * 0.78], fill=(120, 72, 40))
        draw.rectangle([x + w * 0.44, y + h * 0.78, x + w * 0.56, y + h], fill=(90, 54, 30))
        draw.ellipse([x + w * 0.47, y + h * 0.44, x + w * 0.53, y + h * 0.52], fill=(250, 200, 90))
    elif key == "summit":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
        for fx, col in [(0.22, (200, 30, 30)), (0.72, (220, 30, 30))]:
            px = x + w * fx
            draw.line([px, y + h * 0.18, px, y + h * 0.80], fill=INK, width=3)
            draw.polygon([(px, y + h * 0.18), (px + w * 0.20, y + h * 0.28), (px, y + h * 0.38)], fill=col)
        draw.rectangle([x + w * 0.36, y + h * 0.55, x + w * 0.64, y + h * 0.62], fill=(120, 90, 60))
        draw.arc([x + w * 0.30, y + h * 0.30, x + w * 0.70, y + h * 0.70], 200, 340, fill=INK, width=3)
    elif key == "parliament":
        draw.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
        draw.rectangle([x + w * 0.14, y + h * 0.42, x + w * 0.86, y + h * 0.80], fill=(150, 40, 40))
        draw.pieslice([x + w * 0.36, y + h * 0.14, x + w * 0.64, y + h * 0.48], 180, 360, fill=(150, 40, 40))
        for i in range(5):
            cx = x + w * (0.22 + i * 0.14)
            draw.rectangle([cx - 3, y + h * 0.55, cx + 3, y + h * 0.80], fill=(240, 235, 220))
        draw.rectangle([x, y + h * 0.80, x + w, y + h], fill=(90, 90, 86))
    elif key == "elnino":
        draw.rectangle([x, y, x + w, y + h], fill=(255, 236, 190))
        cx, cy, r = x + w * 0.24, y + h * 0.30, h * 0.20
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 140, 30))
        for yy in (0.62, 0.74, 0.86):
            pts = [(x + 6 + i * 10, y + h * yy + (4 if i % 2 else -4)) for i in range(int(w / 10))]
            draw.line(pts, fill=(29, 110, 180), width=3)
        draw.rectangle([x + w * 0.82, y + h * 0.18, x + w * 0.88, y + h * 0.72], fill=(255, 255, 255), outline=INK)
        draw.rectangle([x + w * 0.82, y + h * 0.50, x + w * 0.88, y + h * 0.72], fill=(200, 40, 40))
    elif key == "nobel":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 232, 210))
        cx, cy, r = x + w * 0.5, y + h * 0.52, h * 0.30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 175, 55), outline=(140, 110, 20), width=3)
        draw.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], outline=(140, 110, 20), width=2)
        draw.polygon([(cx - 14, y + h * 0.20), (cx + 14, y + h * 0.20), (cx + 6, y + h * 0.32), (cx - 6, y + h * 0.32)],
                     fill=(30, 60, 140))
    elif key == "desert":
        draw.rectangle([x, y, x + w, y + h * 0.55], fill=(250, 220, 160))
        cx, cy, r = x + w * 0.78, y + h * 0.26, h * 0.18
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 150, 40))
        draw.polygon([(x, y + h), (x + w * 0.45, y + h * 0.55), (x + w, y + h)], fill=(214, 164, 90))
        draw.polygon([(x, y + h), (x + w * 0.70, y + h * 0.68), (x + w, y + h)], fill=(190, 140, 70))
    elif key == "grain":
        draw.rectangle([x, y, x + w, y + h], fill=(244, 238, 220))
        for i in range(5):
            sx = x + w * (0.14 + i * 0.18)
            draw.line([sx, y + h * 0.88, sx, y + h * 0.30], fill=(150, 120, 40), width=3)
            for j in range(4):
                gy = y + h * (0.32 + j * 0.10)
                draw.ellipse([sx - 5, gy - 3, sx + 5, gy + 3], fill=(200, 160, 50))
        draw.rectangle([x, y + h * 0.88, x + w, y + h], fill=(120, 90, 50))
    elif key == "chess":
        s = min(w, h) / 4
        ox, oy = x + (w - 4 * s) / 2, y + (h - 4 * s) / 2
        for r in range(4):
            for c in range(4):
                fill = INK if (r + c) % 2 == 0 else PAPER
                draw.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=fill)
        draw.rectangle([ox, oy, ox + 4 * s, oy + 4 * s], outline=INK, width=2)
    elif key == "storm":
        draw.rectangle([x, y, x + w, y + h], fill=(70, 85, 110))
        draw.ellipse([x + w * 0.14, y + h * 0.14, x + w * 0.52, y + h * 0.46], fill=(220, 225, 235))
        draw.ellipse([x + w * 0.42, y + h * 0.08, x + w * 0.86, y + h * 0.44], fill=(200, 208, 222))
        for i in range(4):
            rx = x + w * (0.22 + i * 0.18)
            draw.line([rx, y + h * 0.55, rx - 5, y + h * 0.72], fill=(140, 190, 255), width=3)
        draw.polygon([(x + w * 0.60, y + h * 0.82), (x + w * 0.72, y + h * 0.60), (x + w * 0.84, y + h * 0.82)],
                     fill=(190, 150, 100))
        draw.polygon([(x + w * 0.66, y + h * 0.60), (x + w * 0.72, y + h * 0.50), (x + w * 0.78, y + h * 0.60)],
                     fill=(160, 120, 80))
    elif key == "quake":
        draw.rectangle([x, y, x + w, y + h], fill=(232, 228, 218))
        draw.rectangle([x + w * 0.16, y + h * 0.30, x + w * 0.42, y + h * 0.66], fill=(120, 120, 116))
        draw.rectangle([x + w * 0.58, y + h * 0.22, x + w * 0.84, y + h * 0.66], fill=(100, 100, 96))
        draw.line([(x + w * 0.48, y + h * 0.66), (x + w * 0.42, y + h * 0.78), (x + w * 0.55, y + h * 0.86),
                   (x + w * 0.46, y + h), (x + w * 0.58, y + h)], fill=INK, width=3)
        draw.line([(x + w * 0.52, y + h * 0.66), (x + w * 0.62, y + h * 0.80), (x + w * 0.56, y + h * 0.92)],
                  fill=INK, width=2)
    elif key == "gavel":
        draw.rectangle([x, y, x + w, y + h], fill=(235, 230, 220))
        draw.rectangle([x + w * 0.20, y + h * 0.30, x + w * 0.80, y + h * 0.46], fill=(110, 70, 40))
        draw.line([x + w * 0.50, y + h * 0.46, x + w * 0.72, y + h * 0.78], fill=(110, 70, 40), width=6)
        draw.rectangle([x + w * 0.14, y + h * 0.78, x + w * 0.86, y + h * 0.86], fill=(90, 60, 35))
    elif key == "boat":
        draw.rectangle([x, y, x + w, y + h * 0.60], fill=(200, 222, 240))
        cx, cy, r = x + w * 0.80, y + h * 0.22, h * 0.14
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 150, 40))
        draw.polygon([(x + w * 0.16, y + h * 0.62), (x + w * 0.84, y + h * 0.62),
                      (x + w * 0.72, y + h * 0.80), (x + w * 0.28, y + h * 0.80)], fill=(120, 70, 40))
        draw.line([x + w * 0.50, y + h * 0.62, x + w * 0.50, y + h * 0.34], fill=INK, width=3)
        draw.polygon([(x + w * 0.50, y + h * 0.34), (x + w * 0.50, y + h * 0.58), (x + w * 0.72, y + h * 0.58)],
                     fill=(240, 240, 235))
        for yy in (0.88, 0.95):
            pts = [(x + 4 + i * 9, y + h * yy + (3 if i % 2 else -3)) for i in range(int(w / 9))]
            draw.line(pts, fill=(29, 110, 180), width=2)
    elif key == "shield":
        draw.rectangle([x, y, x + w, y + h], fill=(222, 232, 240))
        cx, cy = x + w * 0.5, y + h * 0.48
        draw.polygon([(cx - w * 0.30, cy - h * 0.28), (cx + w * 0.30, cy - h * 0.28),
                      (cx + w * 0.30, cy + h * 0.05), (cx, cy + h * 0.36), (cx - w * 0.30, cy + h * 0.05)],
                     fill=(29, 78, 180), outline=INK)
        draw.line([(cx - w * 0.14, cy + h * 0.02), (cx - w * 0.02, cy + h * 0.14), (cx + w * 0.16, cy - h * 0.12)],
                  fill=(255, 255, 255), width=4)
    elif key == "flag":
        # Tricolour flag (yellow / blue / red horizontal bands) on a pole,
        # light sky, small sun — Caracas / González return lead.
        draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
        cx, cy, r = x + w * 0.80, y + h * 0.24, h * 0.13
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 150, 40))
        px = x + w * 0.20
        draw.line([px, y + h * 0.14, px, y + h * 0.92], fill=INK, width=3)
        fw, fh = w * 0.56, h * 0.52
        fx, fy = px + 3, y + h * 0.14
        draw.rectangle([fx, fy, fx + fw, fy + fh / 3], fill=(252, 209, 22))
        draw.rectangle([fx, fy + fh / 3, fx + fw, fy + 2 * fh / 3], fill=(0, 56, 147))
        draw.rectangle([fx, fy + 2 * fh / 3, fx + fw, fy + fh], fill=(207, 20, 43))
        draw.rectangle([x, y + h * 0.92, x + w, y + h], fill=(120, 120, 116))
    elif key == "nuclear":
        # Dark slate background, atom nucleus + three elliptical orbits.
        draw.rectangle([x, y, x + w, y + h], fill=(38, 44, 58))
        cx, cy = x + w * 0.5, y + h * 0.52
        rx, ry = w * 0.36, h * 0.30
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(200, 120, 60), width=2)
        draw.ellipse([cx - rx * 0.45, cy - ry * 1.05, cx + rx * 0.45, cy + ry * 1.05],
                     outline=(220, 170, 60), width=2)
        draw.ellipse([cx - rx * 1.05, cy - ry * 0.45, cx + rx * 1.05, cy + ry * 0.45],
                     outline=(180, 80, 60), width=2)
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(245, 150, 40))
        for ex, ey in [(cx + rx, cy), (cx - rx * 0.45, cy - ry * 1.05), (cx + rx * 1.05, cy)]:
            draw.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 220, 130))


# ---------------------------------------------------------------- map
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47), (-70, 42),
           (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
           (-140, 60), (-155, 58), (-165, 60)],
    "SA": [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45),
           (-70, -54), (-73, -40), (-70, -20), (-80, -5)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55),
           (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (35, 45), (30, 42), (23, 40), (19, 42),
           (12, 44), (8, 44), (3, 42), (0, 39), (-9, 37)],
    "AF": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 11),
           (48, 2), (40, -10), (35, -20), (32, -28), (20, -35), (12, -18), (9, -1), (-8, 4), (-15, 11)],
    "AS": [(40, 68), (55, 72), (70, 73), (90, 76), (110, 77), (130, 72), (150, 70), (170, 66), (178, 65),
           (162, 60), (158, 52), (142, 50), (140, 40), (130, 33), (127, 35), (122, 30), (120, 23),
           (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15), (77, 8), (72, 20),
           (66, 25), (60, 25), (52, 28), (48, 30), (44, 30), (40, 36), (36, 36), (30, 36)],
    "OC": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38), (146, -39),
           (150, -37), (153, -27), (146, -19), (142, -11), (136, -12), (132, -11), (126, -14), (122, -17),
           (118, -20)],
}
# pin number -> (lon, lat)
PINS = {
    1: (30.5, 50.4),    # Kyiv
    2: (-74.0, 40.7),   # New York (markets)
    3: (-77.0, 38.9),   # Washington
    4: (116.4, 39.9),   # Beijing
    5: (77.2, 28.6),    # New Delhi
    6: (10.7, 59.9),    # Oslo
    7: (54.4, 24.5),    # Abu Dhabi
    8: (38.7, 9.0),     # Horn of Africa
    9: (6.1, 46.2),     # Geneva
    10: (34.5, 31.5),   # Gaza
    11: (34.8, 40.5),   # Çorum
    12: (-97.8, 31.1),  # Fort Hood, Texas
    13: (-66.9, 10.5),  # Caracas
    14: (43.3, 54.9),   # Sarov
    15: (114.2, 22.3),  # Hong Kong
}


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    scale = min(w / 360.0, h / 145.0)
    mw, mh = 360 * scale, 145 * scale
    ox, oy = x + (w - mw) / 2, y + (h - mh) / 2

    def proj(lon, lat):
        return (ox + (lon + 170) * scale, oy + (83 - lat) * scale)

    for poly in CONTINENTS.values():
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LGREY, outline=(60, 60, 60))
    for num, (lon, lat) in sorted(PINS.items()):
        px, py = proj(lon, lat)
        r = 8
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=PAPER, width=1)
        nf = font(SANS_B, 9)
        draw.text((px, py), str(num), font=nf, fill=PAPER, anchor="mm")


# ---------------------------------------------------------------- page
def render(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- masthead
    y = 22
    f_small = font(SANS_B, 13)
    title_small = "THE WORLD IN ONE DAY"
    tw = sum(d.textlength(c, font=f_small) + 3 for c in title_small)
    spaced(d, ((W - tw) / 2, y), title_small, f_small, INK, tracking=3)
    y = 42
    f_date = font(SERIF_B, 66)
    ds = "4 DECEMBER 2026"
    d.text(((W - d.textlength(ds, font=f_date)) / 2, y), ds, font=f_date, fill=INK)
    y = 116
    f_sub = font(SANS, 12)
    sub = "FRIDAY  •  FULL-DAY EDITION  —  THE DAY'S WORLD NEWS IN ONE IMAGE"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub, font=f_sub, fill=GREY)
    y = 138
    d.line([(16, y), (W - 16, y)], fill=INK, width=2)
    f_spec = font(SANS_B, 11)
    spec = "41 DATED STORIES  •  13 REGIONS  •  15 PICTURED  •  ALL STORIES DATED 4 DEC 2026  •  DATE-CHECKED"
    d.text(((W - d.textlength(spec, font=f_spec)) / 2, y + 5), spec, font=f_spec, fill=INK)
    d.line([(16, y + 24), (W - 16, y + 24)], fill=INK, width=2)

    # ---- 3 large pictured leads
    ly, lw, lh, lgap = 172, 320, 232, 8
    lx0 = (W - (3 * lw + 2 * lgap)) / 2
    for i, lead in enumerate(D.LEADS):
        x = lx0 + i * (lw + lgap)
        scene(d, lead["scene"], int(x), ly, lw, 126)
        d.rectangle([x, ly, x + lw - 1, ly + 125], outline=INK, width=1)
        yy = ly + 132
        f_k = font(SANS_B, 10)
        d.text((x, yy), lead["kicker"], font=f_k, fill=RED)
        yy += 15
        f_h, lines = fit_lines(d, lead["headline"], SERIF_B, 19, lw, 3)
        for ln in lines:
            d.text((x, yy), ln, font=f_h, fill=INK)
            yy += int(f_h.size * 1.12)
        f_s, slines = fit_lines(d, lead["summary"], SANS, 11, lw, 2)
        for ln in slines:
            d.text((x, yy), ln, font=f_s, fill=(40, 40, 40))
            yy += int(f_s.size * 1.25)

    # ---- 12 pictured panels (4 cols x 3 rows)
    py, pw, ph = 420, 242, 62
    px0 = 16
    for i, p in enumerate(D.PANELS):
        col, row = i % 4, i // 4
        x = px0 + col * (pw + 8)
        yy = py + row * (ph + 8)
        scene(d, p["scene"], x, yy, 62, ph)
        d.rectangle([x, yy, x + 61, yy + ph - 1], outline=INK, width=1)
        tx, tw2 = x + 68, pw - 68
        f_r = font(SANS_B, 8)
        d.text((tx, yy + 1), p["region"], font=f_r, fill=RED)
        f_h, lines = fit_lines(d, p["headline"], SERIF_B, 11, tw2, 2)
        hy = yy + 12
        for ln in lines:
            d.text((tx, hy), ln, font=f_h, fill=INK)
            hy += int(f_h.size * 1.12)
        f_s, slines = fit_lines(d, p["summary"], SANS, 9, tw2, 1)
        for ln in slines:
            d.text((tx, hy + 1), ln, font=f_s, fill=(40, 40, 40))
            hy += int(f_s.size * 1.25)

    # ---- digest: 26 more stories, two columns, one line each
    dy = 626
    f_dh = font(SANS_B, 12)
    d.text((16, dy), "THE DAY IN BRIEF — 26 MORE STORIES, ALL 4 DECEMBER 2026", font=f_dh, fill=INK)
    d.line([(16, dy + 17), (W - 16, dy + 17)], fill=INK, width=1)
    col_w = 484
    f_tag = font(SANS_B, 9)
    for i, (region, text) in enumerate(D.DIGEST):
        col = i // 13
        row = i % 13
        x = 16 + col * (col_w + 8)
        yy = dy + 24 + row * 13
        tag = region + "  "
        d.text((x, yy), tag, font=f_tag, fill=RED)
        tx = x + d.textlength(tag, font=f_tag)
        f_item, lines = fit_lines(d, text, SANS, 10, col_w - (tx - x), 1)
        d.text((tx, yy), lines[0], font=f_item, fill=INK)

    # ---- bottom: map + region bar (left), timeline + date check (right)
    by = 824
    d.text((16, by), "WORLD MAP — PINNED STORIES 1–15", font=font(SANS_B, 11), fill=INK)
    draw_map(d, 16, by + 18, 524, 138)
    ry = by + 162
    f_reg = font(SANS, 9)
    reg_line = "REGIONS:  " + "  ·  ".join(f"{n} {c}" for n, c in D.REGION_COUNTS)
    for ln in wrap(d, reg_line, f_reg, 524):
        d.text((16, ry), ln, font=f_reg, fill=INK)
        ry += 11

    rx = 556
    d.text((rx, by), "UTC TIMELINE — 4 DECEMBER", font=font(SANS_B, 11), fill=INK)
    ty = by + 20
    f_t = font(SANS, 10)
    for hh, txt in D.TIMELINE:
        d.text((rx, ty), f"{hh:02d}:00", font=font(SANS_B, 10), fill=RED)
        d.text((rx + 44, ty), txt, font=f_t, fill=INK)
        ty += 14
    ty += 4
    d.text((rx, ty), "DATE CHECK — LEFT OUT (NOT 4 DEC NEWS)", font=font(SANS_B, 10), fill=RED)
    ty += 15
    f_dc = font(SANS, 9)
    dc_left = ["Aleutian M7.4 quake — 29 Nov, not 4 Dec",
               "M5.7 aftershock near Adak — 3 Dec",
               "Sarkozy verdict — 30 Nov"]
    dc_right = ["Davis Cup — 29 Nov",
                "Qatar GP — 29 Nov",
                "Mike Love dies — 29 Nov"]
    for i, item in enumerate(dc_left):
        d.text((rx, ty + i * 12), "×  " + item, font=f_dc, fill=(60, 60, 60))
    for i, item in enumerate(dc_right):
        d.text((rx + 232, ty + i * 12), "×  " + item, font=f_dc, fill=(60, 60, 60))

    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(out)
    print("wrote", out)
