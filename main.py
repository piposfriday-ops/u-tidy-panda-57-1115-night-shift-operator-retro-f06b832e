"""Retro-futuristic mission patch for an autonomous night-shift operator.

Drawn from scratch with Pillow: a bold circular sleeve patch — crescent moon,
robot operator, orbit ring and crisp lettering — saved as a 1024x1024 PNG.
"""
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 1024
NAVY = (10, 18, 48)
DEEP = (16, 32, 84)
CREAM = (246, 231, 199)
ORANGE = (240, 116, 44)
TEAL = (38, 176, 168)
GOLD = (244, 183, 64)
INK = (8, 12, 34)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def star(d, cx, cy, r, color):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.32
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)


def centered(d, y, text, fnt, color, tracking=0):
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (S - total) / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=color)
        x += w + tracking


def main() -> None:
    img = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(img)
    cx = cy = S // 2

    # Patch body: stitched cream rim, orange ring, deep-space field.
    d.ellipse([36, 36, S - 36, S - 36], fill=CREAM)
    for i in range(72):
        a = 2 * math.pi * i / 72
        x1, y1 = cx + 462 * math.cos(a), cy + 462 * math.sin(a)
        x2, y2 = cx + 478 * math.cos(a), cy + 478 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=INK, width=5)
    d.ellipse([78, 78, S - 78, S - 78], fill=ORANGE)
    d.ellipse([104, 104, S - 104, S - 104], fill=DEEP)

    # Starfield.
    for x, y, r in [(210, 250, 16), (820, 230, 20), (760, 360, 12),
                    (255, 430, 11), (845, 520, 13), (180, 600, 12),
                    (700, 180, 10), (330, 180, 10)]:
        star(d, x, y, r, GOLD)

    # Crescent moon behind the operator, upper right.
    d.ellipse([618, 168, 838, 388], fill=GOLD)
    d.ellipse([688, 140, 880, 372], fill=DEEP)

    # Orbit ring sweeping across the patch.
    d.arc([150, 330, 880, 720], start=8, end=172, fill=TEAL, width=14)
    d.ellipse([838, 470, 884, 516], fill=TEAL)
    d.ellipse([140, 470, 176, 506], fill=CREAM)

    # Robot operator: dome head, antenna, glowing eyes, collar.
    d.line([cx, 300, cx, 238], fill=CREAM, width=14)
    d.ellipse([cx - 26, 196, cx + 26, 248], fill=ORANGE)
    d.rounded_rectangle([cx - 168, 300, cx + 168, 612], radius=92, fill=CREAM)
    d.rounded_rectangle([cx - 168, 300, cx + 168, 612], radius=92,
                        outline=INK, width=10)
    # Ear pods.
    d.rounded_rectangle([cx - 212, 420, cx - 158, 530], radius=24, fill=TEAL)
    d.rounded_rectangle([cx + 158, 420, cx + 212, 530], radius=24, fill=TEAL)
    # Face screen.
    d.rounded_rectangle([cx - 128, 352, cx + 128, 556], radius=64, fill=INK)
    # Sleepy-but-on-duty eyes: glowing half-moons.
    for ex in (cx - 62, cx + 62):
        d.ellipse([ex - 34, 408, ex + 34, 476], fill=GOLD)
        d.rectangle([ex - 36, 404, ex + 36, 438], fill=INK)
    # Mouth: a calm waveform.
    wave = [(cx - 72 + i * 12, 516 + (16 if i % 2 else -16)) for i in range(13)]
    d.line(wave, fill=TEAL, width=9, joint="curve")
    # Collar and chest light.
    d.polygon([(cx - 150, 640), (cx + 150, 640), (cx + 196, 742),
               (cx - 196, 742)], fill=ORANGE)
    d.ellipse([cx - 30, 656, cx + 30, 716], fill=CREAM)
    star(d, cx, 686, 20, INK)

    # Lettering.
    centered(d, 138, "NIGHT SHIFT", font(60), CREAM, tracking=6)
    centered(d, 776, "OPERATOR", font(72), GOLD, tracking=12)
    centered(d, 866, "AUTONOMOUS  ·  03:00", font(34), CREAM, tracking=3)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
