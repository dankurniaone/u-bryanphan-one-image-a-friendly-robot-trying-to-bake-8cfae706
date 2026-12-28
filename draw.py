"""Program-drawn entry: a tiny flour-dusted robot weightlifting its loaf.

The loaf is the joke. One dome rose like a champion, the other side
collapsed and flops down nearly to the floor, and the robot holds the
whole thing overhead anyway, leaning back, one foot sliding in the
flour it spilled. A trail of flour footprints runs from the tipped
sack to its feet, so the mess has a culprit.

Drawn with Pillow at double size, then downscaled to 1024x1024.
Run: python3 draw.py  (writes entry.png next to this file)
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = 1024
random.seed(28)

INK = (74, 42, 28)


def sc(box):
    return [v * S for v in box]


def pts(points):
    return [(x * S, y * S) for x, y in points]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def smooth(points, closed=True, steps=14):
    """Catmull-Rom spline through points, for organic silhouettes."""
    p = points
    out = []
    n = len(p)
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = p[(i - 1) % n] if closed else p[max(i - 1, 0)]
        p1 = p[i]
        p2 = p[(i + 1) % n] if closed else p[min(i + 1, n - 1)]
        p3 = p[(i + 2) % n] if closed else p[min(i + 2, n - 1)]
        for j in range(steps):
            t = j / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t
                       + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                       + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                for k in (0, 1)))
    return out


def layer():
    return Image.new("RGBA", (W * S, W * S), (0, 0, 0, 0))


def soft_blob(base, box, color, alpha, blur=18):
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.ellipse(sc(box), fill=color + (alpha,))
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur * S)))


def background(img):
    d = ImageDraw.Draw(img)
    top, mid, low = (255, 226, 178), (252, 199, 148), (240, 166, 116)
    for y in range(W * S):
        t = y / (W * S)
        col = lerp(top, mid, t * 1.6) if t < 0.62 else lerp(mid, low, (t - 0.62) / 0.38)
        d.line([(0, y), (W * S, y)], fill=col + (255,))
    # window light, upper left
    soft_blob(img, [-260, -180, 560, 620], (255, 248, 220), 150, 60)
    soft_blob(img, [620, -220, 1180, 420], (255, 214, 160), 90, 70)
    # floor
    d = ImageDraw.Draw(img)
    d.rectangle(sc([0, 848, W, W]), fill=(176, 112, 66, 255))
    for i, y in enumerate(range(848, W, 44)):
        d.line(pts([(0, y), (W, y)]), fill=(150, 90, 50, 255), width=3 * S)
        for x in range((i * 173) % 340, W, 340):
            d.line(pts([(x, y), (x - 26, y + 44)]), fill=(150, 90, 50, 160), width=3 * S)
    soft_blob(img, [60, 820, 980, 1010], (255, 220, 170), 70, 40)
    # wall/floor seam shadow
    soft_blob(img, [-40, 812, 1064, 880], (140, 80, 45), 90, 16)


def shadow(img):
    soft_blob(img, [120, 880, 920, 992], (90, 45, 25), 130, 22)
    soft_blob(img, [700, 800, 940, 900], (90, 45, 25), 80, 18)


def flour_trail(img):
    d = ImageDraw.Draw(img)
    # footprints from the sack to the robot
    steps = [(238, 952, -18), (292, 922, 14), (338, 950, -12),
             (392, 918, 16), (440, 944, -10)]
    for x, y, ang in steps:
        lay = layer()
        ld = ImageDraw.Draw(lay)
        ld.ellipse(sc([x - 17, y - 10, x + 17, y + 10]), fill=(255, 250, 240, 185))
        ld.ellipse(sc([x + 14, y - 7, x + 30, y + 7]), fill=(255, 250, 240, 190))
        img.alpha_composite(lay.rotate(ang, center=(x * S, y * S),
                                       resample=Image.BILINEAR))
    # spilled flour the sliding foot is skating through
    soft_blob(img, [540, 918, 790, 992], (255, 250, 240), 235, 10)
    soft_blob(img, [590, 900, 730, 962], (255, 253, 246), 220, 8)
    d = ImageDraw.Draw(img)
    for _ in range(46):
        x = random.gauss(665, 95)
        y = random.gauss(940, 26)
        r = random.uniform(2, 6)
        d.ellipse(sc([x - r, y - r, x + r, y + r]), fill=(255, 252, 244, 230))


def sack(img):
    d = ImageDraw.Draw(img)
    body = smooth([(36, 968), (30, 888), (86, 838), (168, 826),
                   (224, 866), (226, 940), (180, 976), (96, 980)])
    d.polygon(pts(body), fill=(214, 178, 128, 255), outline=INK + (255,), width=6 * S)
    soft_blob(img, [40, 830, 190, 930], (240, 212, 160), 120, 14)
    # folded mouth, flour pouring out
    d.ellipse(sc([150, 838, 248, 892]), fill=(238, 220, 184, 255),
              outline=INK + (255,), width=6 * S)
    d.ellipse(sc([168, 850, 232, 882]), fill=(255, 250, 240, 255))
    soft_blob(img, [176, 876, 322, 968], (255, 250, 240), 175, 7)
    # a wheat stalk printed on the sack, no words
    d.line(pts([(118, 952), (118, 884)]), fill=(166, 118, 52, 255), width=5 * S)
    for i in range(4):
        y = 892 + i * 15
        d.line(pts([(118, y + 12), (96, y - 4)]), fill=(166, 118, 52, 255), width=5 * S)
        d.line(pts([(118, y + 12), (140, y - 4)]), fill=(166, 118, 52, 255), width=5 * S)


LOAF = [(128, 438), (92, 318), (150, 178), (300, 84), (492, 58),
        (656, 104), (764, 218), (838, 386), (892, 584), (884, 748),
        (812, 824), (752, 752), (728, 560), (706, 448), (560, 478),
        (340, 476), (196, 466)]


def loaf(img):
    shape = smooth(LOAF)
    mask = Image.new("L", (W * S, W * S), 0)
    ImageDraw.Draw(mask).polygon(pts(shape), fill=255)
    crust = Image.new("RGBA", (W * S, W * S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(crust)
    hi, mid, deep = (238, 168, 82), (205, 122, 48), (150, 76, 30)
    for y in range(W * S):
        t = y / (W * S)
        col = lerp(hi, mid, min(t * 1.7, 1)) if t < 0.55 else lerp(mid, deep, (t - 0.55) / 0.45)
        cd.line([(0, y), (W * S, y)], fill=col + (255,))
    img.paste(crust, (0, 0), mask)
    # sunlit dome and shaded flop, clipped to the loaf
    for box, col, alpha, blur in (
            ([120, 40, 620, 360], (255, 214, 140), 165, 34),
            ([640, 300, 940, 860], (120, 58, 24), 120, 30),
            ([90, 380, 760, 540], (122, 62, 26), 105, 22),
            ([210, 90, 520, 300], (255, 232, 180), 130, 26)):
        lay = layer()
        ImageDraw.Draw(lay).ellipse(sc(box), fill=col + (alpha,))
        lay = lay.filter(ImageFilter.GaussianBlur(blur * S))
        lay.putalpha(Image.composite(lay.split()[3],
                                     Image.new("L", lay.size, 0), mask))
        img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    # scored slashes opening pale on the dome
    for cx, cy, ln, ang in [(300, 190, 190, -24), (452, 150, 210, -16),
                            (592, 196, 170, -6), (250, 292, 150, -30)]:
        lay = layer()
        ld = ImageDraw.Draw(lay)
        ld.ellipse(sc([cx - ln / 2, cy - 15, cx + ln / 2, cy + 17]),
                   fill=(146, 80, 34, 255))
        ld.ellipse(sc([cx - ln / 2 + 12, cy - 13, cx + ln / 2 - 12, cy + 9]),
                   fill=(255, 236, 190, 255))
        img.alpha_composite(lay.rotate(ang, center=(cx * S, cy * S),
                                       resample=Image.BILINEAR))
    # a sad crease where the flop folded over, kept well inside the crust
    d.arc(sc([736, 380, 856, 540]), start=112, end=182,
          fill=(110, 52, 22, 170), width=8 * S)
    # flour dust settled on top
    for box in ([170, 70, 470, 190], [430, 60, 680, 170], [120, 200, 330, 300]):
        lay = layer()
        ImageDraw.Draw(lay).ellipse(sc(box), fill=(255, 250, 240, 120))
        lay = lay.filter(ImageFilter.GaussianBlur(20 * S))
        lay.putalpha(Image.composite(lay.split()[3],
                                     Image.new("L", lay.size, 0), mask))
        img.alpha_composite(lay)
    # crust speckles
    d = ImageDraw.Draw(img)
    for _ in range(420):
        x, y = random.uniform(90, 910), random.uniform(55, 830)
        if mask.getpixel((int(x * S), int(y * S))):
            r = random.uniform(1.5, 4.5)
            col = random.choice([(120, 62, 26), (255, 214, 150), (170, 96, 40)])
            d.ellipse(sc([x - r, y - r, x + r, y + r]), fill=col + (72,))
    # flour smeared where small hands grabbed the loaf and slipped
    for box in ([196, 356, 300, 428], [540, 404, 648, 468]):
        soft_blob(img, box, (255, 250, 240), 150, 9)
    # outline last so the silhouette pops at thumbnail size
    d.line(pts(shape + [shape[0]]), fill=INK + (255,), width=7 * S, joint="curve")


def steam(img):
    for cx, top in [(330, 6), (520, 0)]:
        lay = layer()
        ld = ImageDraw.Draw(lay)
        wave = [(cx + 26 * math.sin(i / 2.4), top + i * 13) for i in range(7)]
        ld.line(pts(wave), fill=(255, 255, 255, 150), width=17 * S, joint="curve")
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7 * S)))


def arm(img, shoulder, elbow, hand):
    d = ImageDraw.Draw(img)
    for a, b in [(shoulder, elbow), (elbow, hand)]:
        d.line(pts([a, b]), fill=INK + (255,), width=46 * S)
        d.line(pts([a, b]), fill=(94, 178, 172, 255), width=34 * S)
        d.line(pts([(a[0] - 7, a[1]), (b[0] - 7, b[1])]),
               fill=(150, 216, 208, 255), width=11 * S)
    for x, y in (shoulder, elbow):
        d.ellipse(sc([x - 27, y - 27, x + 27, y + 27]),
                  fill=(255, 241, 214, 255), outline=INK + (255,), width=6 * S)
        d.ellipse(sc([x - 9, y - 9, x + 9, y + 9]), fill=(214, 96, 74, 255))
    # mitten hand pressed flat under the loaf, fingers splayed
    hx, hy = hand
    for dx in (-30, -10, 11, 31):
        d.line(pts([(hx + dx * 0.5, hy + 16), (hx + dx, hy - 26)]),
               fill=INK + (255,), width=19 * S)
        d.line(pts([(hx + dx * 0.5, hy + 16), (hx + dx, hy - 26)]),
               fill=(255, 241, 214, 255), width=12 * S)
    d.ellipse(sc([hx - 34, hy - 8, hx + 34, hy + 38]),
              fill=(255, 241, 214, 255), outline=INK + (255,), width=6 * S)
    soft_blob(img, [hx - 36, hy - 14, hx + 36, hy + 30], (255, 250, 240), 150, 5)


def robot(img):
    d = ImageDraw.Draw(img)
    # legs: one braced, one skating away in the flour
    d.line(pts([(392, 852), (356, 918)]), fill=INK + (255,), width=42 * S)
    d.line(pts([(392, 852), (356, 918)]), fill=(94, 178, 172, 255), width=30 * S)
    d.line(pts([(486, 852), (592, 918)]), fill=INK + (255,), width=42 * S)
    d.line(pts([(486, 852), (592, 918)]), fill=(94, 178, 172, 255), width=30 * S)
    for box in ([292, 902, 404, 950], [560, 902, 682, 950]):
        d.rounded_rectangle(sc(box), radius=22 * S, fill=(198, 70, 52, 255),
                            outline=INK + (255,), width=6 * S)
        d.rectangle(sc([box[0], box[3] - 14, box[2], box[3]]), fill=(255, 241, 214, 255))
    soft_blob(img, [292, 906, 404, 940], (255, 250, 240), 95, 6)
    soft_blob(img, [556, 906, 686, 942], (255, 250, 240), 105, 6)
    # body, leaning back under the load
    body = smooth([(330, 726), (452, 700), (552, 726), (566, 842),
                   (500, 884), (366, 884), (306, 838)])
    d.polygon(pts(body), fill=(94, 178, 172, 255))
    d.line(pts(body + [body[0]]), fill=INK + (255,), width=7 * S, joint="curve")
    soft_blob(img, [318, 706, 500, 830], (170, 228, 220), 130, 16)
    d.rounded_rectangle(sc([376, 748, 506, 852]), radius=34 * S,
                        fill=(255, 241, 214, 255), outline=INK + (255,), width=5 * S)
    # chest gauge spun into the red, and a flour smear across the belly
    d.ellipse(sc([414, 764, 468, 818]), fill=(255, 255, 255, 255),
              outline=INK + (255,), width=5 * S)
    d.pieslice(sc([420, 770, 462, 812]), start=-52, end=38, fill=(232, 84, 64, 255))
    d.line(pts([(441, 791), (458, 776)]), fill=INK + (255,), width=6 * S)
    soft_blob(img, [352, 806, 540, 872], (255, 250, 240), 165, 8)
    # arms up to the loaf
    arm(img, (336, 748), (262, 606), (252, 470))
    arm(img, (548, 748), (612, 612), (606, 478))
    d = ImageDraw.Draw(img)
    # ear caps and antenna
    for box in ([238, 574, 296, 656], [588, 574, 646, 656]):
        d.rounded_rectangle(sc(box), radius=24 * S, fill=(214, 96, 74, 255),
                            outline=INK + (255,), width=6 * S)
    d.line(pts([(442, 452), (478, 402)]), fill=INK + (255,), width=9 * S)
    d.ellipse(sc([460, 372, 500, 412]), fill=(255, 196, 64, 255),
              outline=INK + (255,), width=6 * S)
    soft_blob(img, [448, 360, 512, 424], (255, 220, 120), 120, 10)
    # head: big, cream, flour-dusted, chin up with pride
    head = smooth([(442, 448), (566, 478), (606, 584), (566, 692),
                   (442, 728), (318, 692), (278, 584), (318, 478)])
    d.polygon(pts(head), fill=(255, 241, 214, 255))
    d.line(pts(head + [head[0]]), fill=INK + (255,), width=7 * S, joint="curve")
    soft_blob(img, [292, 462, 520, 620], (255, 255, 248), 150, 18)
    soft_blob(img, [470, 620, 612, 726], (240, 205, 160), 110, 16)
    # flour all over the head, heaviest on top
    for box, alpha in [([300, 446, 560, 540], 200), ([282, 540, 410, 640], 130),
                       ([500, 520, 606, 630], 120)]:
        soft_blob(img, box, (255, 252, 244), alpha, 12)
    d = ImageDraw.Draw(img)
    for _ in range(70):
        x, y = random.gauss(442, 120), random.gauss(540, 86)
        if 292 < x < 592 and 462 < y < 712:
            r = random.uniform(2, 6)
            d.ellipse(sc([x - r, y - r, x + r, y + r]), fill=(255, 252, 244, 190))
    # tiny chef hat, knocked sideways by the effort
    hat = layer()
    hd = ImageDraw.Draw(hat)
    for box in ([300, 392, 392, 478], [356, 368, 466, 470], [424, 396, 508, 478]):
        hd.ellipse(sc(box), fill=(255, 255, 255, 255), outline=INK + (255,), width=6 * S)
    hd.rounded_rectangle(sc([316, 452, 492, 500]), radius=16 * S,
                         fill=(255, 255, 255, 255), outline=INK + (255,), width=6 * S)
    hd.rectangle(sc([316, 478, 492, 500]), fill=(238, 228, 210, 255))
    img.alpha_composite(hat.rotate(13, center=(404 * S, 470 * S),
                                   resample=Image.BILINEAR))
    d = ImageDraw.Draw(img)
    # face: eyes up at the loaf, brows high, huge proud grin
    for cx in (378, 506):
        d.ellipse(sc([cx - 43, 536, cx + 43, 640]), fill=(255, 255, 255, 255),
                  outline=INK + (255,), width=6 * S)
        d.ellipse(sc([cx - 25, 540, cx + 25, 606]), fill=(43, 52, 64, 255))
        d.ellipse(sc([cx - 14, 546, cx + 6, 572]), fill=(255, 255, 255, 255))
        d.ellipse(sc([cx + 6, 580, cx + 18, 594]), fill=(255, 255, 255, 220))
        d.arc(sc([cx - 46, 492, cx + 46, 552]), start=196, end=344,
              fill=INK + (255,), width=10 * S)
    soft_blob(img, [300, 618, 392, 676], (255, 150, 138), 165, 10)
    soft_blob(img, [492, 618, 584, 676], (255, 150, 138), 165, 10)
    d = ImageDraw.Draw(img)
    # open grin
    d.pieslice(sc([384, 618, 500, 716]), start=8, end=172, fill=(122, 44, 38, 255),
               outline=INK + (255,), width=6 * S)
    d.pieslice(sc([408, 656, 476, 714]), start=14, end=166, fill=(240, 120, 116, 255))
    # a flour blob right on the nose spot
    soft_blob(img, [424, 596, 462, 634], (255, 252, 244), 225, 4)
    # effort drops flying off: proud, but the loaf is winning on weight
    d = ImageDraw.Draw(img)
    for cx, cy, flip in [(196, 548, -1), (692, 528, 1)]:
        drop = smooth([(cx, cy - 34), (cx + 20 * flip, cy + 6),
                       (cx + 8 * flip, cy + 30), (cx - 14 * flip, cy + 26),
                       (cx - 18 * flip, cy - 2)])
        d.polygon(pts(drop), fill=(150, 216, 232, 235))
        d.line(pts(drop + [drop[0]]), fill=INK + (255,), width=5 * S, joint="curve")
        d.ellipse(sc([cx - 8, cy - 2, cx + 4, cy + 16]), fill=(255, 255, 255, 220))


def finish(img):
    # warm vignette and a little grain so it is not flat vector colour
    vig = Image.new("L", (W * S, W * S), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse(sc([-180, -180, W + 180, W + 180]), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120 * S))
    dark = Image.new("RGBA", (W * S, W * S), (70, 34, 18, 120))
    dark.putalpha(Image.composite(Image.new("L", dark.size, 0),
                                  dark.split()[3], vig))
    img.alpha_composite(dark)
    d = ImageDraw.Draw(img)
    for _ in range(2600):
        x, y = random.uniform(0, W), random.uniform(0, W)
        col = random.choice([(255, 255, 255), (90, 50, 28)])
        d.point((x * S, y * S), fill=col + (26,))


def main():
    img = Image.new("RGBA", (W * S, W * S), (255, 226, 178, 255))
    background(img)
    shadow(img)
    flour_trail(img)
    sack(img)
    loaf(img)
    steam(img)
    robot(img)
    finish(img)
    out = img.convert("RGB").resize((W, W), Image.LANCZOS)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(path, optimize=True)
    print(path, out.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
