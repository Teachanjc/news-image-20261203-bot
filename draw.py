import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 33, 61)
INK = (24, 28, 36)
PAPER = (251, 247, 239)
CARD = (255, 255, 255)
GREY = (74, 82, 96)
LIGHT = (226, 232, 240)
YELLOW = (255, 196, 0)
RED = (176, 58, 46)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, spacing):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def tanker(draw, x, y, s):
    draw.rectangle([x, y + 62 * s, x + 130 * s, y + 92 * s], fill=(30, 41, 59))
    draw.rectangle([x + 8 * s, y + 34 * s, x + 52 * s, y + 62 * s], fill=(176, 58, 46))
    draw.rectangle([x + 58 * s, y + 42 * s, x + 96 * s, y + 62 * s], fill=(31, 78, 121))
    draw.rectangle([x + 100 * s, y + 30 * s, x + 122 * s, y + 62 * s], fill=(125, 102, 8))
    cx = x + 65 * s
    cy = y + 12 * s
    for dx, dy in [(0, -14), (12, -8), (14, 6), (4, 14), (-10, 10), (-14, -2)]:
        draw.ellipse([cx + dx * s - 7 * s, cy + dy * s - 7 * s, cx + dx * s + 7 * s, cy + dy * s + 7 * s], fill=(255, 196, 0))
    draw.ellipse([cx - 12 * s, cy - 12 * s, cx + 12 * s, cy + 12 * s], fill=(255, 120, 0))
    for i in range(3):
        wx = x + i * 46 * s
        draw.arc([wx, y + 96 * s, wx + 34 * s, y + 116 * s], 0, 180, fill=(31, 78, 121), width=4)


def mall(draw, x, y, s):
    draw.rectangle([x + 6 * s, y + 42 * s, x + 124 * s, y + 104 * s], fill=(93, 109, 126))
    draw.polygon([(x + 6 * s, y + 42 * s), (x + 65 * s, y + 14 * s), (x + 124 * s, y + 42 * s)], fill=(44, 62, 80))
    draw.line([x + 52 * s, y + 20 * s, x + 78 * s, y + 36 * s], fill=(255, 196, 0), width=5)
    for r in range(3):
        for c in range(4):
            wx = x + (16 + c * 28) * s
            wy = y + (54 + r * 16) * s
            col = (255, 213, 0) if (r + c) % 2 == 0 else (220, 235, 245)
            draw.rectangle([wx, wy, wx + 18 * s, wy + 10 * s], fill=col)
    for dx, dy, r in [(20, 2, 12), (38, -6, 9), (52, 4, 10)]:
        draw.ellipse([x + dx * s, y + dy * s, x + (dx + r) * s, y + (dy + r) * s], fill=(160, 170, 182))
    draw.rectangle([x, y + 104 * s, x + 130 * s, y + 108 * s], fill=(31, 78, 121))
    draw.rectangle([x, y + 108 * s, x + 65 * s, y + 112 * s], fill=(255, 213, 0))


def capitol(draw, x, y, s):
    draw.rectangle([x + 10 * s, y + 92 * s, x + 120 * s, y + 106 * s], fill=(44, 62, 80))
    for i in range(5):
        wx = x + (16 + i * 22) * s
        draw.rectangle([wx, y + 58 * s, wx + 10 * s, y + 92 * s], fill=(240, 240, 235))
    draw.rectangle([x + 10 * s, y + 52 * s, x + 120 * s, y + 58 * s], fill=(44, 62, 80))
    draw.pieslice([x + 40 * s, y + 8 * s, x + 90 * s, y + 58 * s], 180, 360, fill=(240, 240, 235))
    draw.rectangle([x + 62 * s, y + 2 * s, x + 68 * s, y + 12 * s], fill=(44, 62, 80))
    draw.rectangle([x + 96 * s, y + 78 * s, x + 126 * s, y + 106 * s], fill=(255, 255, 255), outline=(108, 52, 131), width=3)
    for i in range(3):
        ly = y + (86 + i * 7) * s
        draw.line([x + 101 * s, ly, x + 121 * s, ly], fill=(108, 52, 131), width=2)


def mountains(draw, x, y, s):
    draw.polygon([(x, y + 108 * s), (x + 48 * s, y + 30 * s), (x + 96 * s, y + 108 * s)], fill=(52, 101, 164))
    draw.polygon([(x + 34 * s, y + 52 * s), (x + 48 * s, y + 30 * s), (x + 62 * s, y + 52 * s)], fill=(255, 255, 255))
    draw.polygon([(x + 58 * s, y + 108 * s), (x + 102 * s, y + 46 * s), (x + 130 * s, y + 108 * s)], fill=(31, 78, 121))
    draw.polygon([(x + 90 * s, y + 64 * s), (x + 102 * s, y + 46 * s), (x + 114 * s, y + 64 * s)], fill=(255, 255, 255))
    for i in range(4):
        rx = x + (8 + i * 30) * s
        draw.line([rx, y + 6 * s, rx - 8 * s, y + 22 * s], fill=(31, 78, 121), width=3)
    draw.rectangle([x, y + 104 * s, x + 130 * s, y + 112 * s], fill=(93, 173, 226))


def chip(draw, x, y, s):
    draw.rectangle([x + 26 * s, y + 26 * s, x + 104 * s, y + 104 * s], fill=(20, 33, 61))
    draw.rectangle([x + 46 * s, y + 46 * s, x + 84 * s, y + 84 * s], fill=(255, 196, 0))
    draw.text((x + 56 * s, y + 56 * s), "AI", font=font(BOLD, 22), fill=NAVY)
    for i in range(4):
        px = x + (38 + i * 18) * s
        draw.rectangle([px, y + 12 * s, px + 8 * s, y + 26 * s], fill=(74, 82, 96))
        draw.rectangle([px, y + 104 * s, px + 8 * s, y + 118 * s], fill=(74, 82, 96))
        py = y + (38 + i * 18) * s
        draw.rectangle([x + 12 * s, py, x + 26 * s, py + 8 * s], fill=(74, 82, 96))
        draw.rectangle([x + 104 * s, py, x + 118 * s, py + 8 * s], fill=(74, 82, 96))
    draw.ellipse([x + 92 * s, y + 4 * s, x + 126 * s, y + 38 * s], outline=(14, 102, 85), width=5)
    draw.line([x + 118 * s, y + 30 * s, x + 130 * s, y + 42 * s], fill=(14, 102, 85), width=5)


def knesset(draw, x, y, s):
    draw.rectangle([x + 8 * s, y + 52 * s, x + 122 * s, y + 106 * s], fill=(220, 228, 236))
    draw.polygon([(x + 8 * s, y + 52 * s), (x + 65 * s, y + 26 * s), (x + 122 * s, y + 52 * s)], fill=(44, 62, 80))
    for i in range(5):
        wx = x + (16 + i * 21) * s
        draw.rectangle([wx, y + 62 * s, wx + 9 * s, y + 96 * s], fill=(255, 255, 255), outline=(44, 62, 80), width=2)
    cx = x + 65 * s
    cy = y + 12 * s
    r = 11 * s
    draw.polygon([(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)], outline=(31, 78, 121), width=3)
    draw.polygon([(cx, cy + r), (cx + r, cy - r), (cx - r, cy - r)], outline=(31, 78, 121), width=3)


PANELS = [
    ("1  |  STRAIT OF HORMUZ", (176, 58, 46), "Tanker hits mine in the Strait of Hormuz",
     "An oil tanker explodes and burns after striking a sea mine while leaving the strait, Iran's Revolutionary Guard says.", tanker),
    ("2  |  UKRAINE", (31, 78, 121), "Russian strike kills 4 at Kyiv mall",
     "Germany summons Russia's envoy after its Kyiv embassy is damaged in the same wave of strikes.", mall),
    ("3  |  UNITED STATES", (108, 52, 131), "Congress passes Epstein files bill",
     "The Senate approves it unanimously after the House vote of 419-4. The bill now goes to President Trump.", capitol),
    ("4  |  NEPAL", (125, 102, 8), "Nepal flood death toll rises to 5,366",
     "Nearly 4,000 people missing since August's floods are declared dead, so families can get death certificates.", mountains),
    ("5  |  TECHNOLOGY", (14, 102, 85), "Nvidia chief faces Senate on China chips",
     "Jensen Huang testifies in public; his top lawyer's closed-door account contradicted his own, lawmakers say.", chip),
    ("6  |  ISRAEL", (21, 67, 96), "Eisenkot coalition bid back on track",
     "Allied lawmakers break with Bennett and open direct coalition talks with the PM-elect to replace Netanyahu.", knesset),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=YELLOW)
    d.text((24, 22), "THE WORLD IN ONE DAY", font=font(BOLD, 24), fill=YELLOW)
    d.text((24, 52), "3 DECEMBER 2026", font=font(BOLD, 56), fill=(255, 255, 255))
    d.text((1000, 28), "THURSDAY", font=font(BOLD, 28), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 64), "WORLD NEWS", font=font(BOLD, 28), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 104), "6 stories from around the world", font=font(REG, 19), fill=(200, 210, 225), anchor="ra")
    margin = 16
    gap = 12
    pw = (W - margin * 2 - gap) // 2
    ph = 238
    top0 = 164
    for i, (tag, color, head, sub, icon) in enumerate(PANELS):
        col = i % 2
        row = i // 2
        x = margin + col * (pw + gap)
        y = top0 + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=CARD, outline=LIGHT, width=2)
        d.rectangle([x, y, x + pw, y + 38], fill=color)
        d.text((x + 14, y + 8), tag, font=font(BOLD, 19), fill=(255, 255, 255))
        hf = font(BOLD, 28)
        lines = wrap(d, head, hf, pw - 28)
        draw_lines(d, lines[:2], x + 14, y + 50, hf, INK, 4)
        hy = y + 50 + len(lines[:2]) * 32 + 6
        d.line([x + 14, hy, x + pw - 14, hy], fill=LIGHT, width=2)
        icon(d, x + 14, hy + 10, 0.88)
        sf = font(REG, 19)
        slines = wrap(d, sub, sf, pw - 170)
        draw_lines(d, slines[:4], x + 162, hy + 12, sf, GREY, 3)
    fy = 914
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.rectangle([0, fy, W, fy + 6], fill=YELLOW)
    ff = font(REG, 18)
    bf = font(BOLD, 19)
    d.text((24, fy + 14), "ALSO TODAY:", font=bf, fill=YELLOW)
    ticker = ("Houthi missile debris injures 4 in Riyadh  |  Denmark and France sign a nuclear "
              "deterrence declaration  |  Nobel Peace Prize chair ousted in Norway  |  November: "
              "first month past 2C of warming (WMO)")
    tlines = wrap(d, ticker, ff, W - 48)
    draw_lines(d, tlines[:2], 24, fy + 40, ff, (255, 255, 255), 3)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    main()
