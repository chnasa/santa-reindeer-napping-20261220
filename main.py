#!/usr/bin/env python3
"""One wordless picture: Santa's reindeer caught napping on the job.

Deterministic Pillow drawing (fixed seed, no network, no text or letters
anywhere). Draws at 2x and downscales to 1024x1024, writing one PNG to
/output/entry.png (or to the path given as argv[1], for local checks).
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw

SS = 2
W = H = 1024

NAVY = (16, 32, 64); TEAL = (24, 74, 96); SNOW = (240, 246, 252)
SNOW_SH = (196, 216, 238); PINE = (18, 64, 58); PINE_D = (12, 44, 44)
BROWN = (146, 92, 54); BROWN_D = (110, 64, 36); BROWN_L = (186, 132, 82)
CREAM = (244, 222, 188); RED = (196, 36, 44); RED_D = (150, 24, 34)
GOLD = (244, 184, 64); GOLD_D = (196, 132, 28); INK = (38, 28, 34)
SKIN = (248, 196, 160); WHITE = (252, 250, 246)

img = Image.new('RGB', (W * SS, H * SS), NAVY)
d = ImageDraw.Draw(img, 'RGBA')


def P(x, y):
    return (x * SS, y * SS)


def box(x0, y0, x1, y1):
    return [x0 * SS, y0 * SS, x1 * SS, y1 * SS]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def poly(pts, **kw):
    d.polygon([P(x, y) for x, y in pts], **kw)


def line(pts, fill, w=6):
    d.line([P(x, y) for x, y in pts], fill=fill, width=int(w * SS), joint='curve')
    for x, y in pts:
        ell(x - w / 2, y - w / 2, x + w / 2, y + w / 2, fill=fill)


def arc(x0, y0, x1, y1, a0, a1, fill, w=6):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(w * SS))


def rell(cx, cy, rx, ry, ang, fill=None, outline=None, w=5):
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        x = rx * math.cos(t); y = ry * math.sin(t)
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang),
                    cy + x * math.sin(ang) + y * math.cos(ang)))
    poly(pts, fill=fill, outline=outline, width=int(w * SS))
    return pts


def circ(cx, cy, r, **kw):
    ell(cx - r, cy - r, cx + r, cy + r, **kw)


# ---- night sky gradient, stars, moon ----
for y in range(H):
    t = y / H
    col = tuple(int(NAVY[i] + (TEAL[i] - NAVY[i]) * t) for i in range(3))
    d.line([(0, y * SS), (W * SS, y * SS)], fill=col, width=SS)
rng = random.Random(20261220)
for _ in range(140):
    x, y = rng.uniform(10, 1014), rng.uniform(10, 560)
    circ(x, y, rng.uniform(1.2, 3.2), fill=(255, 246, 214, 220))
for x, y in [(150, 120), (420, 80), (700, 150), (900, 90), (560, 210)]:
    line([(x - 11, y), (x + 11, y)], (255, 240, 190), 3)
    line([(x, y - 11), (x, y + 11)], (255, 240, 190), 3)
    circ(x, y, 4, fill=(255, 248, 220))
circ(118, 118, 58, fill=(250, 232, 170))
circ(146, 100, 50, fill=(20, 44, 78))

# pine garland across the top corners, with ornaments
for cx in range(-20, 360, 44):
    circ(cx, 18 + 10 * math.sin(cx / 60), 34, fill=PINE_D)
for cx in range(680, 1060, 44):
    circ(cx, 16 + 10 * math.cos(cx / 60), 34, fill=PINE_D)
for (x, y, c) in [(70, 52, RED), (170, 44, GOLD), (270, 54, (64, 150, 220)),
                  (750, 46, GOLD), (850, 54, RED), (950, 44, (64, 150, 220))]:
    circ(x, y, 13, fill=c, outline=INK, width=3 * SS)
    circ(x - 4, y - 4, 4, fill=(255, 255, 255, 200))


def pine(cx, base, h, col):
    w = h * 0.42
    for i in range(3):
        yy = base - h * i / 3.2; ww = w * (1 - i * 0.24)
        poly([(cx - ww / 2, yy), (cx + ww / 2, yy), (cx, yy - h / 2.1)], fill=col)
    d.rectangle(box(cx - 7, base - 6, cx + 7, base + 26), fill=(70, 44, 30))


for cx, h in [(40, 300), (105, 215), (960, 320), (1010, 240), (880, 190)]:
    pine(cx, 745, h, PINE_D)

# ---- snow ground, sleigh tracks, soft shadows ----
poly([(0, 766), (220, 736), (520, 758), (800, 738), (1024, 762),
      (1024, 1024), (0, 1024)], fill=SNOW)
ell(-120, 760, 520, 900, fill=(226, 238, 250))
ell(560, 780, 1140, 930, fill=(228, 240, 252))
arc(640, 800, 1080, 920, 8, 80, SNOW_SH, 7)
arc(640, 838, 1080, 958, 8, 80, SNOW_SH, 7)
ell(90, 742, 600, 822, fill=(170, 196, 228, 150))
ell(600, 748, 990, 826, fill=(170, 196, 228, 150))

# ============================================================ SLEIGH (waiting)
line([(628, 806), (700, 822), (930, 822), (972, 792)], GOLD_D, 11)
line([(628, 806), (606, 778), (624, 758)], GOLD_D, 10)
line([(690, 790), (700, 820)], GOLD_D, 9)
line([(880, 790), (890, 820)], GOLD_D, 9)
poly([(626, 640), (660, 724), (720, 772), (880, 772), (950, 724), (966, 636),
      (900, 664), (760, 676), (672, 662)], fill=RED, outline=INK, width=6 * SS)
poly([(626, 640), (672, 662), (760, 676), (900, 664), (966, 636), (950, 612),
      (880, 640), (720, 646), (650, 618)], fill=RED_D, outline=INK, width=5 * SS)
arc(700, 676, 820, 756, 15, 300, GOLD, 7)
circ(760, 716, 11, fill=GOLD, outline=INK, width=3 * SS)
line([(648, 700), (720, 736), (880, 736), (944, 696)], GOLD, 6)
# gift sack and boxes piled in the sleigh
rell(842, 586, 96, 86, -0.25, fill=(138, 96, 56), outline=INK, w=6)
poly([(790, 520), (842, 486), (896, 522), (868, 548), (816, 548)],
     fill=(112, 76, 44), outline=INK, width=5 * SS)
line([(812, 540), (872, 540)], GOLD, 8)
rell(842, 612, 34, 28, 0.3, fill=(168, 124, 78))
circ(800, 580, 9, fill=GOLD); circ(884, 556, 8, fill=(255, 220, 120))
arc(884, 452, 936, 516, 180, 360, WHITE, 15)
line([(936, 484), (936, 548)], WHITE, 15)
arc(884, 452, 936, 516, 205, 245, RED, 15)
arc(884, 452, 936, 516, 285, 325, RED, 15)
line([(928, 512), (944, 512)], RED, 15)
line([(928, 540), (944, 540)], RED, 15)
for (x, y, s, col, rib) in [(700, 560, 74, (64, 110, 190), GOLD),
                            (752, 600, 58, (146, 64, 160), (255, 220, 120)),
                            (676, 612, 52, (240, 150, 44), RED)]:
    d.rounded_rectangle(box(x, y, x + s, y + s), radius=8 * SS,
                        fill=col, outline=INK, width=5 * SS)
    line([(x + s / 2, y), (x + s / 2, y + s)], rib, 8)
    line([(x, y + s / 2), (x + s, y + s / 2)], rib, 8)
# lantern hanging on the sleigh front, warm glow
circ(632, 596, 44, fill=(255, 190, 80, 70))
circ(632, 596, 30, fill=(255, 205, 110, 90))
d.rounded_rectangle(box(612, 566, 652, 626), radius=10 * SS,
                    fill=(255, 214, 120), outline=INK, width=5 * SS)
line([(632, 566), (632, 540)], INK, 5)
circ(632, 588, 10, fill=(255, 150, 50))
line([(620, 626), (644, 626)], INK, 6)

# ============================================================ REINDEER (asleep)
rell(548, 612, 44, 26, -0.7, fill=CREAM, outline=INK, w=5)          # tail
line([(470, 700), (560, 742), (616, 720)], BROWN, 44)               # hind leg sprawled
rell(624, 714, 30, 20, -0.4, fill=BROWN_D, outline=INK, w=5)        # hoof up
line([(452, 724), (520, 772), (576, 766)], BROWN_D, 36)
rell(584, 762, 28, 18, -0.2, fill=(70, 44, 28), outline=INK, w=5)
rell(338, 636, 228, 118, 0.10, fill=BROWN, outline=INK, w=7)         # big loaf body
rell(352, 676, 196, 84, 0.10, fill=BROWN_L)
rell(300, 576, 150, 58, 0.12, fill=(168, 112, 66))
for (x, y, r) in [(250, 600, 13), (330, 572, 10), (430, 606, 12), (382, 640, 9)]:
    circ(x, y, r, fill=(214, 168, 116, 170))
line([(196, 716), (150, 770), (226, 786)], BROWN, 40)               # pillow paws
line([(250, 730), (228, 788), (306, 792)], BROWN_D, 36)
rell(238, 788, 34, 19, 0.05, fill=BROWN_D, outline=INK, w=5)
rell(318, 792, 34, 19, 0.05, fill=(70, 44, 28), outline=INK, w=5)
rell(196, 606, 86, 70, 0.5, fill=BROWN, outline=INK, w=6)            # neck
rell(150, 632, 96, 66, 0.28, fill=BROWN, outline=INK, w=7)          # head low
rell(96, 664, 58, 40, 0.28, fill=CREAM, outline=INK, w=5)           # muzzle
circ(58, 678, 21, fill=(226, 44, 52), outline=INK, width=5 * SS)    # red nose, dim
circ(51, 670, 6, fill=(255, 170, 170))
arc(78, 682, 132, 716, 20, 120, INK, 5)                              # sleepy smile
arc(128, 606, 190, 652, 15, 165, INK, 8)                             # closed eye
line([(140, 640), (130, 652)], INK, 5)
line([(162, 646), (158, 660)], INK, 5)
circ(196, 664, 17, fill=(240, 150, 130, 150))                        # cheek blush
rell(226, 566, 52, 24, 0.85, fill=BROWN_D, outline=INK, w=5)         # flopped ear
rell(228, 570, 34, 13, 0.85, fill=(232, 170, 150))


def antler(base, pts, tines):
    line([base] + pts, (226, 198, 150), 15)
    for a, b in tines:
        line([a, b], (226, 198, 150), 11)


antler((196, 560), [(176, 470), (150, 392)],
       [((182, 500), (128, 462)), ((164, 438), (112, 404)), ((154, 404), (196, 356))])
antler((238, 556), [(252, 462), (286, 390)],
       [((248, 492), (306, 452)), ((268, 430), (330, 404)), ((282, 398), (258, 344))])
line([(286, 390), (286, 424)], GOLD, 4)                              # dangling ornament
circ(286, 442, 19, fill=(64, 150, 220), outline=INK, width=4 * SS)
circ(279, 434, 6, fill=(220, 240, 255))
# floppy nightcap tipped sideways, pompom by the ear
poly([(132, 594), (196, 486), (268, 540), (228, 600), (164, 610)],
     fill=RED, outline=INK, width=6 * SS)
poly([(196, 486), (292, 470), (316, 528), (268, 540)],
     fill=RED_D, outline=INK, width=5 * SS)
circ(322, 540, 23, fill=WHITE, outline=INK, width=5 * SS)
rell(186, 596, 80, 23, 0.10, fill=WHITE, outline=INK, w=5)
for (x, y) in [(198, 536), (238, 518), (282, 500)]:
    circ(x, y, 7, fill=GOLD)

# ---- harness half on: askew chest strap, one trace connected, one loose ----
poly([(238, 560), (292, 548), (356, 742), (300, 758)],
     fill=RED, outline=INK, width=6 * SS)
poly([(252, 600), (300, 592), (318, 650), (272, 660)], fill=RED_D)
for (x, y) in [(268, 586), (292, 648), (316, 712)]:
    circ(x, y, 17, fill=GOLD, outline=INK, width=4 * SS)
    circ(x - 5, y - 5, 5, fill=(255, 240, 190))
    line([(x - 10, y + 6), (x + 10, y + 6)], GOLD_D, 4)
d.rounded_rectangle(box(330, 724, 378, 762), radius=8 * SS,
                    outline=GOLD_D, width=8 * SS)                    # open buckle
pts = [(340, 690), (440, 724), (540, 716), (626, 668)]               # connected trace
for i in range(len(pts) - 1):
    line([pts[i], pts[i + 1]], (120, 70, 36), 10)
for (x, y) in [(452, 720), (548, 712)]:
    circ(x, y, 13, fill=GOLD, outline=INK, width=4 * SS)
arc(360, 756, 520, 838, 0, 330, (120, 70, 36), 11)                   # loose strap coil
arc(392, 772, 492, 826, 0, 330, (146, 88, 44), 9)
line([(500, 792), (566, 820)], (120, 70, 36), 10)
d.rounded_rectangle(box(560, 806, 604, 840), radius=7 * SS,
                    outline=GOLD_D, width=7 * SS)
circ(428, 806, 12, fill=GOLD, outline=INK, width=4 * SS)

# untouched carrot by the muzzle: even snacks cannot wake him
poly([(96, 756), (196, 786), (104, 796)], fill=(242, 128, 36),
     outline=INK, width=5 * SS)
line([(100, 764), (78, 736)], (44, 150, 74), 8)
line([(104, 778), (76, 766)], (44, 150, 74), 8)
line([(108, 790), (84, 796)], (44, 150, 74), 8)
line([(140, 772), (136, 788)], (190, 88, 24), 5)
line([(168, 780), (164, 792)], (190, 88, 24), 5)

# sleep bubbles rising from the nose (empty circles, no letters)
for (x, y, r, a) in [(86, 612, 13, 190), (64, 556, 19, 160), (92, 486, 27, 130)]:
    circ(x, y, r, fill=(210, 232, 255, a), outline=(255, 255, 255, 220), width=4 * SS)
    circ(x - r * 0.35, y - r * 0.35, r * 0.28, fill=(255, 255, 255, 200))

# dream bubble: he is dreaming of a beach holiday (the fresh, specific gag)
for (x, y, r) in [(150, 470, 12), (196, 420, 17), (252, 378, 23)]:
    circ(x, y, r, fill=(255, 255, 255, 235), outline=INK, width=3 * SS)
for (x, y, rx, ry) in [(360, 322, 128, 74), (282, 348, 70, 52),
                       (438, 348, 72, 52), (360, 282, 84, 54)]:
    rell(x, y, rx, ry, 0, fill=(255, 255, 255, 242))
rell(360, 322, 128, 74, 0, fill=None, outline=INK, w=4)
circ(292, 292, 24, fill=GOLD, outline=INK, width=3 * SS)            # dream sun
rell(360, 362, 104, 34, 0, fill=(250, 222, 150))                    # sand
rell(360, 340, 104, 26, 0, fill=(84, 178, 220))                     # sea
line([(338, 388), (362, 316)], INK, 6)                               # umbrella pole
d.pieslice(box(302, 272, 422, 356), 180, 360, fill=RED,
           outline=INK, width=4 * SS)
line([(362, 274), (362, 314)], WHITE, 5)
line([(326, 288), (344, 314)], WHITE, 5)
line([(398, 288), (380, 314)], WHITE, 5)
poly([(376, 378), (430, 388), (382, 394)], fill=(242, 128, 36),      # carrot on towel
     outline=INK, width=3 * SS)
line([(378, 382), (362, 366)], (44, 150, 74), 6)

# ============================================================ SANTA (exasperated)
sx = 622
line([(sx - 6, 716), (sx - 14, 786)], RED_D, 34)
line([(sx + 44, 716), (sx + 58, 780)], RED_D, 34)
rell(sx - 26, 794, 32, 16, 0, fill=INK)
rell(sx + 74, 788, 32, 16, -0.25, fill=INK)
arc(sx + 66, 736, sx + 128, 798, -60, 60, (120, 150, 190), 5)        # tapping foot
arc(sx + 84, 724, sx + 158, 810, -55, 55, (120, 150, 190), 5)
rell(sx + 18, 646, 72, 92, 0, fill=RED, outline=INK, w=7)            # round belly
rell(sx + 2, 668, 44, 62, 0, fill=(214, 52, 60))
line([(sx - 2, 574), (sx - 6, 716)], WHITE, 15)
d.rectangle(box(sx - 52, 676, sx + 88, 712), fill=INK)               # belt
d.rounded_rectangle(box(sx - 2, 680, sx + 40, 708), radius=5 * SS,
                    outline=GOLD, width=7 * SS)
line([(sx + 76, 606), (sx + 118, 662), (sx + 84, 700)], RED, 32)     # hand on hip
circ(sx + 82, 702, 17, fill=SKIN, outline=INK, width=4 * SS)
line([(sx - 38, 612), (sx - 104, 640)], RED, 32)                     # arm out to reindeer
circ(sx - 112, 642, 17, fill=SKIN, outline=INK, width=4 * SS)
circ(sx + 16, 512, 54, fill=SKIN, outline=INK, width=6 * SS)          # head
poly([(sx - 30, 540), (sx + 62, 540), (sx + 48, 624), (sx + 16, 652),
      (sx - 16, 624)], fill=WHITE, outline=INK, width=5 * SS)        # beard
circ(sx - 14, 524, 7, fill=INK)
circ(sx + 34, 524, 7, fill=INK)
line([(sx - 34, 502), (sx - 2, 514)], WHITE, 12)                     # annoyed brows
line([(sx + 54, 502), (sx + 22, 514)], WHITE, 12)
circ(sx + 10, 540, 13, fill=(240, 150, 130), outline=INK, width=3 * SS)
arc(sx - 12, 548, sx + 32, 578, 200, 340, INK, 6)                    # frown
circ(sx - 30, 542, 13, fill=(240, 150, 130, 150))
circ(sx + 50, 542, 13, fill=(240, 150, 130, 150))
poly([(sx - 40, 488), (sx + 14, 408), (sx + 76, 482), (sx + 30, 504),
      (sx - 22, 504)], fill=RED, outline=INK, width=6 * SS)         # hat
rell(sx + 16, 492, 62, 20, -0.06, fill=WHITE, outline=INK, w=5)
circ(sx + 80, 458, 22, fill=WHITE, outline=INK, width=5 * SS)

# alarm clock in the extended hand (ticks only, no numerals)
cx, cy = sx - 158, 600
circ(cx - 34, cy - 44, 17, fill=GOLD, outline=INK, width=4 * SS)
circ(cx + 34, cy - 44, 17, fill=GOLD, outline=INK, width=4 * SS)
circ(cx, cy, 56, fill=(255, 248, 230), outline=RED_D, width=10 * SS)
for a in range(0, 360, 30):
    x1 = cx + 34 * math.cos(math.radians(a)); y1 = cy + 34 * math.sin(math.radians(a))
    x2 = cx + 40 * math.cos(math.radians(a)); y2 = cy + 40 * math.sin(math.radians(a))
    line([(x1, y1), (x2, y2)], INK, 4)
line([(cx, cy), (cx, cy - 26)], INK, 7)
line([(cx, cy), (cx + 20, cy + 12)], INK, 7)
circ(cx, cy, 6, fill=RED)
line([(cx - 26, cy + 40), (cx - 36, cy + 58)], INK, 7)
line([(cx + 26, cy + 40), (cx + 36, cy + 58)], INK, 7)
arc(cx - 92, cy - 52, cx - 18, cy + 52, 125, 235, (255, 196, 84), 7)  # ringing
arc(cx + 18, cy - 52, cx + 92, cy + 52, -55, 55, (255, 196, 84), 7)

# foreground drifts only, so the small-size silhouette stays clean
ell(-160, 880, 420, 1060, fill=(226, 238, 250))
ell(640, 900, 1180, 1080, fill=(222, 236, 250))
for _ in range(90):                                                  # falling snow
    x, y = rng.uniform(0, 1024), rng.uniform(0, 1000)
    circ(x, y, rng.uniform(2, 5), fill=(255, 255, 255, 190))

out = img.resize((W, H), Image.LANCZOS)
path = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.png'
os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
out.save(path, optimize=True)
print(path, out.size)
