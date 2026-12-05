#!/usr/bin/env python3
"""Draw one cute puppy to entry.png with pure standard-library code (v3).

The grader's pinned Python image has no PIL, so v3 draws with its own
tiny rasteriser: a bytearray canvas, bbox-limited ellipse / polygon /
arc-band fills, and a PNG written with zlib + struct. No network, no
randomness, no clock: two runs are byte-identical.
Design (from v1/v2): oversized round head and eyes, long floppy brown
ears, a tiny cream body with oversized paws and pink toe beans, a
wagging tail, blush, a stuck-out tongue and a small pink heart.
"""
import math
import os
import struct
import zlib
from pathlib import Path

W = H = 800
CREAM = (255, 243, 224)
BROWN = (146, 96, 54)
INNER_EAR = (176, 124, 78)
DARK = (74, 48, 32)
EYE = (38, 26, 20)
PINK = (244, 154, 166)
BLUSH = (248, 178, 178)
TONGUE_LINE = (214, 110, 124)
SPOT = (240, 205, 160)
GOLD = (255, 214, 90)
WHITE = (255, 255, 255)

canvas = bytearray(W * H * 3)


def put(x, y, col):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i:i + 3] = bytes(col)


def ellipse(cx, cy, rx, ry, col, outline=None, ow=3):
    if outline is not None:
        ellipse(cx, cy, rx + ow, ry + ow, outline)
    x0, x1 = max(0, int(cx - rx)), min(W - 1, int(cx + rx))
    y0, y1 = max(0, int(cy - ry)), min(H - 1, int(cy + ry))
    for y in range(y0, y1 + 1):
        dy = (y - cy) / ry
        for x in range(x0, x1 + 1):
            dx = (x - cx) / rx
            if dx * dx + dy * dy <= 1.0:
                put(x, y, col)


def polygon(points, col):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    x0, x1 = max(0, int(min(xs))), min(W - 1, int(max(xs)))
    y0, y1 = max(0, int(min(ys))), min(H - 1, int(max(ys)))
    n = len(points)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            inside = False
            j = n - 1
            for i in range(n):
                xi, yi = points[i]
                xj, yj = points[j]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                put(x, y, col)


def arc_band(cx, cy, rx, ry, a0, a1, width, col):
    r_max = max(rx, ry) + width
    x0, x1 = max(0, int(cx - r_max)), min(W - 1, int(cx + r_max))
    y0, y1 = max(0, int(cy - r_max)), min(H - 1, int(cy + r_max))
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx, dy = x - cx, y - cy
            if dx == 0 and dy == 0:
                continue
            ang = math.degrees(math.atan2(dy, dx)) % 360
            if not (a0 <= ang <= a1):
                continue
            d = math.hypot(dx / rx, dy / ry)
            if abs(d - 1.0) * min(rx, ry) <= width / 2:
                put(x, y, col)


def rounded_rect(x0, y0, x1, y1, r, col, outline=None, ow=2):
    if outline is not None:
        rounded_rect(x0 - ow, y0 - ow, x1 + ow, y1 + ow, r + ow, outline)
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        for x in range(max(0, x0), min(W - 1, x1) + 1):
            qx = min(max(x, x0 + r), x1 - r)
            qy = min(max(y, y0 + r), y1 - r)
            if (x - qx) ** 2 + (y - qy) ** 2 <= r * r or (x0 + r <= x <= x1 - r) or (y0 + r <= y <= y1 - r):
                if x0 <= x <= x1 and y0 <= y <= y1:
                    put(x, y, col)


def vline(x, y0, y1, width, col):
    for y in range(y0, y1 + 1):
        for dx in range(-width // 2, width // 2 + 1):
            put(x + dx, y, col)


def draw_puppy():
    # sky gradient, row by row
    for y in range(H):
        t = y / H
        col = bytes((int(173 + 60 * t), int(216 + 30 * t), int(240 - 20 * t)))
        canvas[y * W * 3:(y + 1) * W * 3] = col * W
    # ground
    ellipse(400, 730, 500, 170, (144, 205, 130))
    ellipse(400, 740, 460, 140, (126, 190, 112))
    # tail: thick curved wag against the body's right side
    arc_band(605, 510, 85, 90, 290, 420, 30, BROWN)
    # body and belly
    ellipse(405, 545, 155, 115, CREAM, DARK)
    ellipse(405, 560, 95, 80, WHITE)
    # oversized front paws with toe beans
    ellipse(320, 642, 50, 32, CREAM, DARK)
    ellipse(490, 642, 50, 32, CREAM, DARK)
    for cx in (309, 339, 479, 509):
        ellipse(cx, 640, 9, 12, PINK)
    # head
    ellipse(405, 325, 215, 195, CREAM, DARK)
    # floppy ears and inner ears
    ellipse(225, 320, 75, 150, BROWN, DARK)
    ellipse(585, 320, 75, 150, BROWN, DARK)
    ellipse(230, 320, 45, 100, INNER_EAR)
    ellipse(580, 320, 45, 100, INNER_EAR)
    # forehead patch and raised eyebrows
    ellipse(405, 195, 43, 37, SPOT)
    arc_band(320, 257, 48, 25, 200, 330, 6, DARK)
    arc_band(490, 257, 48, 25, 210, 340, 6, DARK)
    # big eyes with double highlights
    for cx in (320, 490):
        ellipse(cx, 327, 52, 59, EYE)
        ellipse(cx - 15, 302, 14, 20, WHITE)
        ellipse(cx + 17, 340, 9, 10, WHITE)
    # muzzle, nose, mouth, tongue
    ellipse(405, 420, 95, 70, WHITE, DARK, 2)
    ellipse(405, 396, 33, 24, (52, 36, 30))
    ellipse(401, 385, 13, 7, WHITE)
    arc_band(377, 420, 28, 30, 10, 120, 5, DARK)
    arc_band(433, 420, 28, 30, 60, 170, 5, DARK)
    rounded_rect(382, 438, 428, 500, 20, PINK, DARK)
    vline(405, 452, 488, 3, TONGUE_LINE)
    # blush
    ellipse(278, 390, 40, 22, BLUSH)
    ellipse(532, 390, 40, 22, BLUSH)
    # heart overhead: two lobes and a point
    ellipse(378, 60, 26, 26, PINK)
    ellipse(432, 60, 26, 26, PINK)
    polygon([(354, 62), (456, 62), (405, 118)], PINK)
    # sparkles
    for cx, cy in ((118, 300), (682, 300), (140, 130), (660, 130)):
        polygon([(cx, cy - 20), (cx + 6, cy - 6), (cx + 20, cy), (cx + 6, cy + 6),
                 (cx, cy + 20), (cx - 6, cy + 6), (cx - 20, cy), (cx - 6, cy - 6)], GOLD)


def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += canvas[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def main() -> None:
    draw_puppy()
    data = png_bytes()
    if len(data) > 1_048_576:
        raise ValueError("image over the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
