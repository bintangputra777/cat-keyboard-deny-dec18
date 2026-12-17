#!/usr/bin/env python3
"""Render: cat caught on keyboard, total denial. PIL, 2x supersample."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
INK = (38, 32, 48)
random.seed(7)

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

img = Image.new("RGB", (W, H), (24, 42, 58))
d = ImageDraw.Draw(img, "RGBA")

# --- room: wall gradient + desk ---
for y in range(0, 760, 4):
    t = y / 760
    d.rectangle(box(0, y, 1024, y + 4),
                fill=(int(24 + 26 * t), int(42 + 34 * t), int(58 + 40 * t)))
d.rectangle(box(0, 740, 1024, 1024), fill=(112, 74, 52))
d.rectangle(box(0, 740, 1024, 762), fill=(140, 96, 66))
for x in range(60, 1024, 170):
    d.line([sc(x), sc(770), sc(x - 40), sc(1024)], fill=(96, 62, 44), width=sc(5))

# --- monitor with glowing gibberish ---
d.rounded_rectangle(box(150, 46, 896, 512), radius=sc(26), fill=(18, 20, 30),
                    outline=INK, width=sc(7))
d.rounded_rectangle(box(176, 72, 870, 486), radius=sc(14), fill=(168, 236, 214))
d.rounded_rectangle(box(176, 72, 870, 486), radius=sc(14), outline=(90, 190, 165), width=sc(4))
# screen glow spilling down
for i in range(6):
    d.polygon(pts([(200, 512), (850, 512), (950, 760), (110, 760)]),
              fill=(170, 240, 215, 12))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", sc(44))
font_big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", sc(58))
rows = ["asdfghjkl;;;;;;", "qqqqwwww asdf ;;", "zxcvbnm,,,,,,,,",
        "ppppoooo 1111111"]
for i, row in enumerate(rows):
    d.text((sc(206), sc(92 + i * 56)), row, font=font, fill=(22, 92, 78))
d.text((sc(206), sc(322)), "ENTER ENTER!!", font=font_big, fill=(196, 52, 60))
# cursor block
d.rectangle(box(812, 420, 848, 472), fill=(22, 92, 78))
# monitor stand
d.polygon(pts([(478, 512), (568, 512), (596, 600), (450, 600)]), fill=(30, 32, 44), outline=INK)
d.rounded_rectangle(box(392, 592, 654, 624), radius=sc(14), fill=(30, 32, 44), outline=INK, width=sc(5))

# --- keyboard (perspective slab) ---
kb = [(86, 700), (938, 700), (992, 968), (32, 968)]
d.polygon(pts(kb), fill=(52, 56, 78), outline=INK)
d.line(pts(kb + [kb[0]]), fill=INK, width=sc(8), joint="curve")
key_cols = [(238, 240, 248), (220, 226, 240), (200, 210, 232)]
for r in range(4):
    y0 = 722 + r * 58
    inset = 26 - r * 4
    for c in range(13):
        x0 = 96 + inset + c * 64
        wdt = 52
        col = key_cols[(r + c) % 3]
        if r == 3 and 3 <= c <= 8:
            if c > 3:
                continue
            wdt = 52 + 5 * 64
            col = (250, 205, 90)  # spacebar, being sat on
        d.rounded_rectangle(box(x0, y0, x0 + wdt, y0 + 44), radius=sc(9),
                            fill=col, outline=(70, 76, 100), width=sc(3))
# popped keycaps flying
for (x, y, a) in [(150, 640, -20), (862, 622, 24), (916, 700, 40), (96, 724, -34)]:
    cap = Image.new("RGBA", (sc(64), sc(64)), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cap)
    cd.rounded_rectangle([sc(6), sc(14), sc(58), sc(52)], radius=sc(10),
                         fill=(250, 205, 90, 255), outline=INK + (255,), width=sc(4))
    cap = cap.rotate(a, resample=Image.BICUBIC, expand=True)
    img.paste(cap, (sc(x), sc(y)), cap)
    d = ImageDraw.Draw(img, "RGBA")

CAT = (244, 158, 74)       # orange tabby
CAT_D = (214, 118, 48)
CREAM = (255, 238, 214)
PINK = (248, 150, 160)

# --- tail curling round to press ENTER at right ---
tail = [(742, 830), (858, 846), (922, 800), (918, 736), (866, 716)]
d.line(pts(tail), fill=CAT, width=sc(52), joint="curve")
for p in tail:
    d.ellipse(box(p[0] - 26, p[1] - 26, p[0] + 26, p[1] + 26), fill=CAT)
for (x, y) in [(884, 830), (920, 776), (900, 722)]:
    d.line([sc(x - 18), sc(y - 14), sc(x + 16), sc(y + 16)], fill=CAT_D, width=sc(11))
d.ellipse(box(826, 686, 906, 752), fill=CAT, outline=INK, width=sc(6))  # tail tip on keys
for dx in (-18, 0, 18):
    d.line([sc(866 + dx), sc(700), sc(866 + dx), sc(724)], fill=CAT_D, width=sc(6))

# --- body sprawled over keyboard ---
d.ellipse(box(238, 560, 806, 952), fill=CAT, outline=INK, width=sc(8))
d.ellipse(box(330, 700, 714, 940), fill=CREAM)  # belly
for (x, y, a) in [(300, 640, 30), (716, 640, -30), (330, 760, 55), (700, 760, -55)]:
    d.line([sc(x), sc(y), sc(x + 44 * math.cos(math.radians(a))),
            sc(y + 44 * math.sin(math.radians(a)))], fill=CAT_D, width=sc(13))

# hind leg kicked out left, toes splayed
d.line(pts([(300, 880), (176, 916)]), fill=CAT, width=sc(74), joint="curve")
d.ellipse(box(96, 862, 226, 962), fill=CAT, outline=INK, width=sc(7))
for dx in (-38, 0, 38):
    d.ellipse(box(140 + dx, 848, 186 + dx, 900), fill=CREAM, outline=INK, width=sc(5))
d.ellipse(box(132, 902, 192, 946), fill=PINK, outline=INK, width=sc(4))

# --- front paw STILL planted on keys (right, pressing) ---
d.line(pts([(664, 790), (724, 892)]), fill=CAT, width=sc(66), joint="curve")
d.ellipse(box(656, 858, 792, 948), fill=CAT, outline=INK, width=sc(7))
for dx in (-40, 0, 40):
    d.line([sc(724 + dx), sc(880), sc(724 + dx), sc(916)], fill=CAT_D, width=sc(8))
# pressure stars where paw presses
for (x, y) in [(640, 880), (806, 872), (724, 962)]:
    for a in range(0, 360, 60):
        d.line([sc(x), sc(y), sc(x + 22 * math.cos(math.radians(a))),
                sc(y + 22 * math.sin(math.radians(a)))], fill=(250, 205, 90), width=sc(7))

# --- other paw raised: "wasn't me!" ---
d.line(pts([(372, 740), (252, 612)]), fill=CAT, width=sc(62), joint="curve")
d.ellipse(box(176, 516, 318, 648), fill=CAT, outline=INK, width=sc(7))
for dx in (-44, -15, 15, 44):
    d.ellipse(box(222 + dx, 500, 266 + dx, 562), fill=CREAM, outline=INK, width=sc(5))
d.ellipse(box(214, 562, 282, 618), fill=PINK, outline=INK, width=sc(4))
# denial motion arcs by raised paw
for r in (104, 138):
    d.arc(box(247 - r, 582 - r, 247 + r, 582 + r), start=200, end=300,
          fill=(255, 255, 255, 200), width=sc(9))

# --- head: huge, caught, innocent ---
d.polygon(pts([(330, 470), (356, 318), (470, 404)]), fill=CAT, outline=INK)
d.polygon(pts([(694, 470), (668, 318), (554, 404)]), fill=CAT, outline=INK)
d.polygon(pts([(362, 438), (378, 356), (442, 406)]), fill=PINK)
d.polygon(pts([(662, 438), (646, 356), (582, 406)]), fill=PINK)
d.ellipse(box(300, 372, 724, 742), fill=CAT, outline=INK, width=sc(8))
# forehead stripes
for dx in (-56, 0, 56):
    d.line([sc(512 + dx), sc(392), sc(512 + dx), sc(448)], fill=CAT_D, width=sc(13))
# muzzle
d.ellipse(box(404, 580, 620, 716), fill=CREAM)
# wide innocent eyes, pupils slid sideways toward viewer-left (caught!)
for cx in (424, 600):
    d.ellipse(box(cx - 62, 478, cx + 62, 602), fill=(255, 255, 255), outline=INK, width=sc(7))
    d.ellipse(box(cx - 52, 506, cx + 8, 584), fill=(40, 90, 60))       # iris slid left
    d.ellipse(box(cx - 40, 520, cx - 6, 570), fill=(16, 16, 22))       # pupil
    d.ellipse(box(cx - 34, 514, cx - 12, 536), fill=(255, 255, 255))   # shine
# raised innocent brows
d.arc(box(356, 430, 492, 512), start=195, end=335, fill=INK, width=sc(11))
d.arc(box(532, 430, 668, 512), start=205, end=345, fill=INK, width=sc(11))
# nose + tiny 'o' mouth of innocence
d.polygon(pts([(488, 606), (536, 606), (512, 634)]), fill=PINK, outline=INK)
d.ellipse(box(494, 646, 530, 684), fill=(120, 52, 60), outline=INK, width=sc(5))
d.ellipse(box(504, 666, 520, 680), fill=PINK)
# whiskers, stiff with alarm
for (x0, y0, x1, y1) in [(398, 616, 268, 588), (398, 640, 272, 644), (398, 664, 288, 700),
                          (626, 616, 756, 588), (626, 640, 752, 644), (626, 664, 736, 700)]:
    d.line([sc(x0), sc(y0), sc(x1), sc(y1)], fill=(255, 255, 255), width=sc(6))
# blush
d.ellipse(box(330, 596, 404, 640), fill=(248, 150, 160, 130))
d.ellipse(box(620, 596, 694, 640), fill=(248, 150, 160, 130))
# crooked halo of innocence
halo = Image.new("RGBA", (sc(340), sc(120)), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([sc(16), sc(26), sc(324), sc(94)], outline=(255, 214, 84, 255), width=sc(17))
halo = halo.rotate(14, resample=Image.BICUBIC, expand=True)
img.paste(halo, (sc(348), sc(238)), halo)
d = ImageDraw.Draw(img, "RGBA")
# sweat drop of guilt
d.polygon(pts([(724, 420), (700, 478), (748, 478)]), fill=(140, 205, 250), outline=INK)
d.ellipse(box(698, 462, 750, 506), fill=(140, 205, 250), outline=INK, width=sc(4))

out = os.path.join(os.path.dirname(__file__), "..", "assets", "entry.png")
img.resize((1024, 1024), Image.LANCZOS).save(out, optimize=True)
print("wrote", out, os.path.getsize(out))
