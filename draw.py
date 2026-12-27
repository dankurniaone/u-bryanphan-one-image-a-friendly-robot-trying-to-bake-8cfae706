"""Draw the entry image: a tiny flour robot hugging a giant lopsided loaf.

Program-drawn with Pillow, disclosed as such in the README. Rendered at
twice size and downscaled so edges stay smooth at 1024x1024.
"""
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def pts(seq):
    return [(x * S, y * S) for x, y in seq]


# warm wall and floor
for i in range(720):
    t = i / 720
    d.line([(0, i * S), (W, i * S)],
           fill=(int(252 - 14 * t), int(236 - 30 * t), int(205 - 42 * t)))
d.rectangle(box(0, 720, 1024, 1024), fill=(196, 128, 78))
d.rectangle(box(0, 720, 1024, 742), fill=(222, 158, 102))
for x in range(-200, 1200, 180):
    d.line(pts([(x, 1024), (x + 260, 742)]), fill=(178, 112, 64), width=5 * S)

# soft shadow under the loaf
d.ellipse(box(120, 838, 920, 940), fill=(150, 88, 46, 120))

# flour footprint trail leading in from the lower left
for i, (x, y) in enumerate([(70, 955), (150, 920), (225, 945), (300, 905)]):
    d.ellipse(box(x, y, x + 52, y + 26), fill=(255, 252, 244, 215))
    d.ellipse(box(x + 34, y - 30, x + 82, y - 6), fill=(255, 252, 244, 190))

# robot arms behind the loaf, reaching around both sides
d.line(pts([(430, 470), (215, 560), (185, 650)]), fill=(70, 140, 150), width=64 * S)
d.line(pts([(640, 460), (830, 545), (855, 640)]), fill=(70, 140, 150), width=64 * S)

# the giant lopsided loaf: a high dome on the left slumping to the right
crust = (190, 108, 42)
d.polygon(pts([(95, 620), (120, 430), (230, 300), (400, 235), (560, 300),
               (760, 420), (905, 560), (925, 730), (840, 860), (220, 875),
               (110, 790)]), fill=crust)
d.ellipse(box(95, 330, 925, 885), fill=crust)
d.ellipse(box(95, 205, 590, 620), fill=crust)           # high left dome
d.ellipse(box(145, 285, 875, 840), fill=(224, 150, 72))
d.ellipse(box(145, 250, 560, 595), fill=(234, 166, 88))
# baked shading low on the loaf
d.pieslice(box(95, 330, 925, 885), start=15, end=165, fill=(170, 90, 34, 100))
# flour dusting across the top
for (x0, y0, x1, y1, a) in [(175, 250, 500, 345, 150), (640, 400, 830, 470, 110),
                            (210, 420, 400, 490, 75)]:
    d.ellipse(box(x0, y0, x1, y1), fill=(255, 246, 226, a))
# the scored slash: one curved pale opening across the high dome
d.arc(box(185, 300, 560, 620), start=190, end=300, fill=(170, 90, 34), width=46 * S)
d.arc(box(185, 300, 560, 620), start=190, end=300, fill=(252, 228, 180), width=34 * S)
d.arc(box(185, 300, 560, 620), start=195, end=295, fill=(255, 242, 210), width=16 * S)
# two smaller slashes down the slumping right side
d.arc(box(590, 420, 800, 600), start=195, end=285, fill=(252, 228, 180, 220), width=24 * S)
d.arc(box(650, 520, 850, 690), start=195, end=285, fill=(252, 228, 180, 200), width=22 * S)
# soft baked mottling, kept faint so the loaf never reads as a potato
for (x, y, r) in [(330, 600, 46), (540, 700, 54), (720, 640, 42), (430, 780, 40)]:
    d.ellipse(box(x - r, y - r // 2, x + r, y + r // 2), fill=(205, 128, 56, 90))

# legs and boots in front of the loaf bottom, kicking with the effort
d.line(pts([(450, 815), (425, 890)]), fill=(70, 140, 150), width=54 * S)
d.line(pts([(600, 820), (640, 885)]), fill=(70, 140, 150), width=54 * S)
d.rounded_rectangle(box(340, 872, 470, 938), radius=28 * S, fill=(214, 74, 62))
d.rounded_rectangle(box(598, 862, 732, 928), radius=28 * S, fill=(214, 74, 62))
d.rectangle(box(340, 920, 470, 938), fill=(150, 44, 38))
d.rectangle(box(598, 910, 732, 928), fill=(150, 44, 38))

# mitten hands gripping the loaf edges, flour dusted
for (cx, cy, flip) in [(168, 660, 1), (862, 645, -1)]:
    d.ellipse(box(cx - 62, cy - 66, cx + 62, cy + 66), fill=(240, 246, 246))
    d.ellipse(box(cx - 62, cy - 66, cx + 62, cy + 66), outline=(70, 140, 150), width=11 * S)
    for dy in (-38, 0, 38):
        d.arc(box(cx - 55, cy + dy - 26, cx + 55, cy + dy + 26),
              start=300 if flip > 0 else 120, end=60 if flip > 0 else 240,
              fill=(70, 140, 150), width=9 * S)
    d.ellipse(box(cx - 34, cy - 62, cx + 38, cy - 14), fill=(255, 252, 244, 205))

# robot head peeking over the top, proud of the whole thing
d.line(pts([(540, 235), (540, 165)]), fill=(70, 140, 150), width=16 * S)
d.ellipse(box(512, 118, 568, 174), fill=(244, 178, 60))
d.ellipse(box(512, 118, 568, 174), outline=(180, 120, 30), width=7 * S)
# ears
d.rounded_rectangle(box(368, 300, 420, 385), radius=20 * S, fill=(70, 140, 150))
d.rounded_rectangle(box(662, 300, 714, 385), radius=20 * S, fill=(70, 140, 150))
# head shell
d.rounded_rectangle(box(405, 215, 678, 470), radius=105 * S, fill=(240, 246, 246))
d.rounded_rectangle(box(405, 215, 678, 470), radius=105 * S,
                    outline=(70, 140, 150), width=13 * S)
# flour cap dusted over one side of the head
d.pieslice(box(405, 190, 640, 400), start=180, end=300, fill=(255, 252, 244, 235))
d.ellipse(box(430, 215, 585, 300), fill=(255, 252, 244, 220))
# face screen
d.rounded_rectangle(box(445, 275, 640, 430), radius=70 * S, fill=(38, 58, 72))
# big proud eyes looking up at the loaf top
for cx in (500, 588):
    d.ellipse(box(cx - 34, 305, cx + 34, 385), fill=(255, 255, 255))
    d.ellipse(box(cx - 15, 300, cx + 17, 348), fill=(30, 40, 52))
    d.ellipse(box(cx - 6, 306, cx + 8, 322), fill=(255, 255, 255))
# raised happy brows
d.arc(box(458, 282, 542, 340), start=200, end=330, fill=(140, 220, 225), width=11 * S)
d.arc(box(546, 282, 630, 340), start=200, end=330, fill=(140, 220, 225), width=11 * S)
# open proud smile
d.pieslice(box(512, 368, 576, 432), start=0, end=180, fill=(255, 214, 170))
d.arc(box(512, 368, 576, 432), start=0, end=180, fill=(140, 220, 225), width=8 * S)
# rosy cheeks, one with a flour handprint smudge
d.ellipse(box(452, 385, 502, 420), fill=(244, 150, 140, 190))
d.ellipse(box(584, 385, 634, 420), fill=(244, 150, 140, 190))
d.ellipse(box(596, 378, 646, 418), fill=(255, 252, 244, 170))

# a few sparkles of pride
for (x, y, r) in [(150, 180, 26), (880, 210, 30), (810, 110, 20), (250, 95, 18)]:
    d.polygon(pts([(x, y - r), (x + r // 4, y - r // 4), (x + r, y),
                   (x + r // 4, y + r // 4), (x, y + r), (x - r // 4, y + r // 4),
                   (x - r, y), (x - r // 4, y - r // 4)]), fill=(244, 178, 60))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written")
