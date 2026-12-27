"""Render entry.png: a flour-dusted robot presenting a lopsided loaf.

Disclosed program-drawn picture. Rendered at 2x, downscaled for clean
edges, composed so robot plus loaf fill most of the frame and the lean of
the loaf reads at thumbnail size.
"""

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S


def b(box):
    return [v * S for v in box]


def pt(x, y):
    return (x * S, y * S)


def loaf_layer():
    """The loaf on its own layer so it can lean as one piece."""
    layer = Image.new("RGBA", (760 * S, 420 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # big domed body, one end sagging lower than the other
    d.ellipse(b([30, 90, 730, 400]), fill=(196, 122, 58, 255))
    d.ellipse(b([30, 60, 640, 360]), fill=(222, 152, 78, 255))
    d.ellipse(b([90, 84, 520, 300]), fill=(238, 178, 104, 255))
    # pale scored slashes across the crust
    for x in (180, 320, 460):
        d.arc(b([x - 70, 120, x + 90, 300]), 200, 330,
              fill=(250, 230, 196, 255), width=20 * S)
    # flour dusting on top
    rng = random.Random(11)
    for _ in range(60):
        x, y = rng.uniform(90, 620), rng.uniform(80, 220)
        r = rng.uniform(4, 14)
        d.ellipse(b([x - r, y - r / 2, x + r, y + r / 2]),
                  fill=(255, 250, 238, 170))
    # drooping end blob
    d.ellipse(b([600, 220, 750, 410]), fill=(206, 134, 66, 255))
    d.ellipse(b([624, 238, 726, 380]), fill=(228, 162, 88, 255))
    return layer.rotate(-13, resample=Image.BICUBIC, expand=True)


def main():
    rng = random.Random(5)
    img = Image.new("RGB", (W, W), (250, 238, 220))
    d = ImageDraw.Draw(img, "RGBA")
    # warm kitchen arch behind him
    d.rounded_rectangle(b([110, 60, 914, 980]), 220 * S, fill=(246, 214, 178, 255))
    d.rounded_rectangle(b([160, 110, 864, 980]), 190 * S, fill=(252, 228, 196, 255))
    # floor and a rug of spilled flour
    d.rectangle(b([0, 884, 1024, 1024]), fill=(214, 164, 122, 255))
    d.ellipse(b([170, 872, 860, 1000]), fill=(255, 250, 240, 255))
    d.ellipse(b([260, 896, 770, 986]), fill=(255, 253, 246, 255))

    # tray held overhead, loaf leaning on it
    loaf = loaf_layer()
    img.paste(loaf, (int(128 * S), int(6 * S)), loaf)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(b([196, 352, 828, 392]), 20 * S, fill=(150, 156, 168, 255))
    d.rounded_rectangle(b([196, 352, 828, 370]), 9 * S, fill=(196, 202, 214, 255))

    # arms stretched up to the tray
    metal = (168, 196, 196, 255)
    dark_metal = (116, 150, 152, 255)
    d.polygon([pt(368, 660), pt(252, 398), pt(316, 378), pt(420, 624)], fill=metal)
    d.polygon([pt(656, 660), pt(772, 398), pt(708, 378), pt(604, 624)], fill=metal)
    d.ellipse(b([226, 356, 306, 424]), fill=dark_metal)   # hands under tray
    d.ellipse(b([718, 356, 798, 424]), fill=dark_metal)

    # body, chest puffed out
    d.rounded_rectangle(b([348, 612, 676, 908]), 90 * S, fill=metal)
    d.rounded_rectangle(b([396, 656, 628, 852]), 60 * S, fill=(232, 242, 240, 255))
    d.ellipse(b([476, 706, 548, 778]), fill=(244, 148, 74, 255))  # chest light
    d.ellipse(b([496, 722, 528, 754]), fill=(255, 214, 140, 255))
    # little legs and feet in the flour
    d.rounded_rectangle(b([404, 884, 478, 946]), 24 * S, fill=dark_metal)
    d.rounded_rectangle(b([546, 884, 620, 946]), 24 * S, fill=dark_metal)
    d.ellipse(b([376, 930, 506, 976]), fill=(90, 118, 122, 255))
    d.ellipse(b([518, 930, 648, 976]), fill=(90, 118, 122, 255))

    # head: round, earnest, eyes fixed on the loaf
    d.rounded_rectangle(b([312, 392, 712, 660]), 130 * S, fill=(188, 216, 212, 255))
    d.rounded_rectangle(b([356, 436, 668, 620]), 90 * S, fill=(40, 52, 66, 255))
    for cx in (452, 572):  # eyes looking up
        d.ellipse(b([cx - 42, 478, cx + 42, 562]), fill=(255, 255, 255, 255))
        d.ellipse(b([cx - 20, 476, cx + 20, 524]), fill=(34, 40, 54, 255))
        d.ellipse(b([cx - 8, 482, cx + 8, 498]), fill=(255, 255, 255, 255))
    d.arc(b([472, 548, 552, 606]), 20, 160, fill=(255, 214, 140, 255), width=10 * S)
    d.ellipse(b([386, 552, 446, 592]), fill=(246, 150, 140, 200))
    d.ellipse(b([578, 552, 638, 592]), fill=(246, 150, 140, 200))
    # antenna with a warm bulb, ear caps
    d.line([pt(512, 396), pt(512, 330)], fill=dark_metal, width=12 * S)
    d.ellipse(b([482, 292, 542, 352]), fill=(255, 196, 84, 255))
    d.ellipse(b([284, 496, 340, 584]), fill=dark_metal)
    d.ellipse(b([684, 496, 740, 584]), fill=dark_metal)

    # flour everywhere: cap on his head, splotches, a handprint on the belly
    d.ellipse(b([340, 378, 560, 452]), fill=(255, 252, 244, 255))
    d.ellipse(b([470, 364, 680, 440]), fill=(255, 252, 244, 235))
    for _ in range(46):
        x = rng.uniform(330, 700)
        y = rng.uniform(420, 900)
        r = rng.uniform(5, 22)
        d.ellipse(b([x - r, y - r / 2, x + r, y + r / 2]),
                  fill=(255, 252, 244, 190))
    d.ellipse(b([560, 760, 626, 836]), fill=(255, 252, 244, 255))  # palm print
    for dx in (-28, -9, 10, 29):
        d.ellipse(b([593 + dx - 9, 716, 593 + dx + 9, 766]),
                  fill=(255, 252, 244, 255))
    # flour footprints trailing off
    for i, (x, y) in enumerate([(300, 958), (228, 978), (700, 962), (782, 982)]):
        d.ellipse(b([x - 26, y - 13, x + 26, y + 13]),
                  fill=(255, 252, 244, 220))

    soft = img.filter(ImageFilter.GaussianBlur(0.6 * S))
    out = Path(__file__).resolve().parent / "entry.png"
    soft.resize((1024, 1024), Image.LANCZOS).save(out, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()
