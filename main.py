#!/usr/bin/env python3
"""Proud cat beside an overturned flowerpot. Wordless PIL illustration."""
import os, math, random
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (250, 243, 228))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

# wall + floor
d.rectangle([0, 0, W, 700], fill=(252, 240, 214))
d.rectangle([0, 700, W, H], fill=(222, 184, 135))
for y in range(720, H, 64):
    d.line([0, y, W, y], fill=(205, 165, 115), width=4)
# sun patch
d.ellipse([90, 70, 430, 400], fill=(255, 226, 150, 90))
# rug
d.ellipse([120, 760, 920, 990], fill=(196, 84, 70))
d.ellipse([170, 790, 870, 960], fill=(214, 110, 88))

# ---- overturned flowerpot (right) ----
# soil spill
d.ellipse([560, 800, 960, 920], fill=(96, 64, 42))
for _ in range(90):
    x, y = random.uniform(580, 940), random.uniform(810, 905)
    r = random.uniform(4, 13)
    d.ellipse([x-r, y-r*0.6, x+r, y+r*0.6], fill=random.choice([(80,52,34),(112,76,48),(70,45,30)]))
# pot on its side
d.polygon([(700,760),(880,800),(860,900),(720,880)], fill=(196, 96, 58))
d.polygon([(700,760),(880,800),(872,838),(706,800)], fill=(214, 116, 72))
d.ellipse([845, 790, 905, 905], fill=(160, 70, 42))
d.ellipse([858, 805, 892, 890], fill=(96, 64, 42))
# cracks
d.line([(740,790),(780,830),(760,865)], fill=(140,60,36), width=5)
# shards
for pts in [[(620,880),(665,860),(655,905)],[(905,905),(950,885),(945,925)],[(660,915),(700,900),(695,935)]]:
    d.polygon(pts, fill=(205,105,64))
# plant sprawled, leaves up like surrender
for ang in range(-70, 80, 18):
    rad = math.radians(ang)
    x2, y2 = 850 + 190*math.sin(rad), 845 - 190*math.cos(rad)
    d.line([(850,845),(x2,y2)], fill=(70,140,70), width=9)
    d.ellipse([x2-42, y2-24, x2+42, y2+24], fill=(92,168,84))
    d.ellipse([x2-26, y2-15, x2+26, y2+15], fill=(116,190,100))
# one flower, still cheerful
fx, fy = 905, 640
for a in range(0, 360, 60):
    rad = math.radians(a)
    d.ellipse([fx+44*math.cos(rad)-30, fy+44*math.sin(rad)-30, fx+44*math.cos(rad)+30, fy+44*math.sin(rad)+30], fill=(244,130,160))
d.ellipse([fx-26, fy-26, fx+26, fy+26], fill=(250,200,60))
# paw prints leading away from pot to cat
for (x, y) in [(640,905),(585,880),(530,905),(480,880)]:
    d.ellipse([x-16,y-12,x+16,y+12], fill=(96,64,42))
    for dx in (-18,-6,6,18):
        d.ellipse([x+dx-6,y-26,x+dx+6,y-14], fill=(96,64,42))

# ---- proud cat (left-center, sitting tall) ----
cx = 360
# tail curled neatly around front (very innocent)
d.arc([cx-190, 780, cx+210, 960], start=200, end=340, fill=(70,70,78), width=46)
for i in range(5):
    a = math.radians(215 + i*28)
    x, y = cx + 10 + 185*math.cos(a), 870 + 82*math.sin(a)
    d.line([(x-14,y-14),(x+14,y+14)], fill=(240,240,240), width=12)
# body
d.ellipse([cx-155, 520, cx+155, 910], fill=(84,84,94))
d.ellipse([cx-95, 610, cx+95, 900], fill=(238,238,240))  # white chest/belly
# front legs straight, paws together (model citizen)
d.rounded_rectangle([cx-78, 700, cx-18, 905], radius=28, fill=(84,84,94))
d.rounded_rectangle([cx+18, 700, cx+78, 905], radius=28, fill=(84,84,94))
d.ellipse([cx-88, 880, cx-8, 922], fill=(240,240,242))
d.ellipse([cx+8, 880, cx+88, 922], fill=(240,240,242))
# one paw has soil on it (the evidence)
d.ellipse([cx+30, 888, cx+80, 916], fill=(96,64,42))
# head held high
d.ellipse([cx-150, 270, cx+150, 560], fill=(84,84,94))
# ears
d.polygon([(cx-135,330),(cx-150,190),(cx-45,265)], fill=(84,84,94))
d.polygon([(cx+135,330),(cx+150,190),(cx+45,265)], fill=(84,84,94))
d.polygon([(cx-118,310),(cx-128,225),(cx-62,268)], fill=(244,170,180))
d.polygon([(cx+118,310),(cx+128,225),(cx+62,268)], fill=(244,170,180))
# white muzzle
d.ellipse([cx-85, 430, cx+85, 550], fill=(240,240,242))
# smug half-closed eyes looking away from mess (to the left)
for ex in (cx-72, cx+72):
    d.ellipse([ex-34, 380, ex+34, 432], fill=(255,255,255))
    d.ellipse([ex-26, 388, ex+2, 424], fill=(60,160,90))   # iris shifted left
    d.ellipse([ex-17, 394, ex-7, 418], fill=(20,20,24))
    d.rectangle([ex-36, 372, ex+36, 402], fill=(84,84,94))  # heavy lid
    d.arc([ex-36, 378, ex+36, 430], start=180, end=360, fill=(50,50,58), width=6)
# raised brow dots, nose, tiny smirk
d.ellipse([cx-14, 462, cx+14, 482], fill=(232,120,140))
d.arc([cx-38, 470, cx+2, 512], start=20, end=110, fill=(60,60,68), width=6)
d.arc([cx-2, 470, cx+44, 512], start=55, end=150, fill=(60,60,68), width=6)  # asymmetric smirk
# whiskers
for s in (-1, 1):
    for dy in (-14, 2, 18):
        d.line([(cx+s*70, 478+dy),(cx+s*185, 468+dy*2)], fill=(200,200,205), width=5)
# a leaf stuck on head (more evidence)
d.ellipse([cx+55, 238, cx+135, 282], fill=(92,168,84))
d.line([(cx+62,272),(cx+128,248)], fill=(70,140,70), width=5)
# soil speckles on chest (caught red-pawed)
for (x, y) in [(cx-40,700),(cx+25,745),(cx-10,790)]:
    d.ellipse([x-9,y-7,x+9,y+7], fill=(96,64,42))
# halo of innocence (small, ironic)
d.ellipse([cx-70, 128, cx+70, 168], outline=(250,200,60), width=13)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
img.save(os.path.join(out, "entry.png"))
print("wrote entry.png")
