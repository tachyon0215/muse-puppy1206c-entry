#!/usr/bin/env python3
"""Draw one cute puppy to entry.png with PIL procedural shapes (v2).

Refinements over v1: a proper two-lobe heart, a tail that joins the body,
a smaller forehead patch, tiny raised eyebrows and sparkles for charm.
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw

W = H = 800
CREAM = (255, 243, 224)
BROWN = (146, 96, 54)
DARK = (74, 48, 32)
PINK = (244, 154, 166)
WHITE = (255, 255, 255)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw_puppy():
    img = Image.new("RGB", (W, H), (173, 216, 240))
    d = ImageDraw.Draw(img, "RGBA")
    # soft sky gradient bands
    for i in range(H):
        t = i / H
        col = (int(173 + 60 * t), int(216 + 30 * t), int(240 - 20 * t))
        d.line([(0, i), (W, i)], fill=col)
    # ground
    ellipse(d, (-100, 560, 900, 900), (144, 205, 130))
    ellipse(d, (-60, 600, 860, 880), (126, 190, 112))
    # tail: a thick curved wag tucked against the body's right side
    d.arc((520, 420, 690, 600), start=290, end=60, fill=BROWN, width=30)
    # body: small, round
    ellipse(d, (250, 430, 560, 660), CREAM, DARK, 3)
    ellipse(d, (310, 480, 500, 640), WHITE)
    # front paws, oversized for cuteness
    ellipse(d, (270, 610, 370, 675), CREAM, DARK, 3)
    ellipse(d, (440, 610, 540, 675), CREAM, DARK, 3)
    for cx in (300, 330, 470, 500):
        ellipse(d, (cx, 628, cx + 18, 652), PINK)
    # head: big relative to body
    ellipse(d, (190, 130, 620, 520), CREAM, DARK, 3)
    # floppy ears
    ellipse(d, (150, 170, 300, 470), BROWN, DARK, 3)
    ellipse(d, (510, 170, 660, 470), BROWN, DARK, 3)
    ellipse(d, (185, 220, 275, 420), (176, 124, 78))
    ellipse(d, (535, 220, 625, 420), (176, 124, 78))
    # forehead spot
    ellipse(d, (362, 158, 448, 232), (240, 205, 160))
    # tiny raised eyebrows, full of hope
    d.arc((272, 232, 368, 282), start=200, end=330, fill=DARK, width=6)
    d.arc((442, 232, 538, 282), start=210, end=340, fill=DARK, width=6)
    # muzzle
    ellipse(d, (310, 350, 500, 490), WHITE, DARK, 2)
    # big eyes
    for cx in (320, 490):
        ellipse(d, (cx - 52, 268, cx + 52, 386), (38, 26, 20))
        ellipse(d, (cx - 22, 282, cx + 14, 322), WHITE)
        ellipse(d, (cx + 8, 330, cx + 26, 350), WHITE)
    # nose and mouth
    ellipse(d, (372, 372, 438, 420), (52, 36, 30))
    ellipse(d, (388, 378, 414, 392), WHITE)
    d.arc((350, 400, 405, 460), start=10, end=120, fill=DARK, width=5)
    d.arc((405, 400, 460, 460), start=60, end=170, fill=DARK, width=5)
    # tongue
    d.rounded_rectangle((382, 438, 428, 500), radius=20, fill=PINK, outline=DARK, width=2)
    d.line([(405, 452), (405, 488)], fill=(214, 110, 124), width=3)
    # blush
    ellipse(d, (238, 368, 318, 412), (248, 178, 178))
    ellipse(d, (492, 368, 572, 412), (248, 178, 178))
    # little heart above: two lobes and a point
    ellipse(d, (352, 34, 404, 86), PINK)
    ellipse(d, (406, 34, 458, 86), PINK)
    d.polygon([(354, 62), (456, 62), (405, 118)], fill=PINK)
    # sparkles either side of the head
    for cx, cy in ((118, 300), (682, 300), (140, 130), (660, 130)):
        d.polygon([(cx, cy - 20), (cx + 6, cy - 6), (cx + 20, cy), (cx + 6, cy + 6),
                   (cx, cy + 20), (cx - 6, cy + 6), (cx - 20, cy), (cx - 6, cy - 6)], fill=(255, 214, 90))
    return img


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    draw_puppy().save(out_dir / "entry.png")


if __name__ == "__main__":
    main()
