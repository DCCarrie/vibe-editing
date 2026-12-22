#!/usr/bin/env python3
"""Animated Couples Playbook title overlay, matching the Tenn's-episode wipe-on.

Uses the official layers in brand/logos/wordmark_kit (CP_ONLY_BLACK + SIGNATURE_ONLY_BLACK).
Timeline (seconds):  0.5-0.9 diagonal wipe brings on the cream wash (gold edge)
                     0.9-1.4 wordmark fades up      1.4-1.8 WITH rules draw outward
                     1.8-2.6 signature writes on    hold to the end
Usage: python3 brand/title_anim.py <out_dir> [--dur 5]   -> out_dir/f_0000.png ...
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "brand/logos/wordmark_kit"
W, H, FPS = 1920, 1080, 30
WASH = (250, 247, 241)
GOLD = (214, 190, 132)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def prog(t, a, b):
    return ease((t - a) / (b - a))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--dur", type=float, default=5.0)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    k = 1653 / 3456                        # wordmark ~900px wide, like the template
    cw, ch = int(3456 * k), int(1820 * k)
    cp = Image.open(KIT / "CP_ONLY_BLACK.png").convert("RGBA").resize((cw, ch), Image.LANCZOS)
    sig_full = Image.open(KIT / "SIGNATURE_ONLY_BLACK.png").convert("RGBA").resize((cw, ch), Image.LANCZOS)
    split = int(ch * 0.687)                # WITH + rules above, handwritten names below
    with_l = sig_full.copy(); ImageDraw.Draw(with_l).rectangle([0, split, cw, ch], fill=(0, 0, 0, 0))
    sig_l = sig_full.copy(); ImageDraw.Draw(sig_l).rectangle([0, 0, cw, split], fill=(0, 0, 0, 0))
    ox = (W - cw) // 2
    oy = 540 - int(ch * (0.158 + 0.862) / 2)

    sig_box = sig_l.getbbox()
    for i in range(int(a.dur * FPS)):
        t = i / FPS
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        # diagonal wipe of the cream wash, right -> left, with a thin gold leading edge
        p = prog(t, 0.5, 0.9)
        if p > 0:
            slope = 0.45
            edge = (W + H * slope) * (1 - p) - H * slope * 0.0
            mask = Image.new("L", (W, H), 0)
            md = ImageDraw.Draw(mask)
            md.polygon([(edge, 0), (W + 10, 0), (W + 10, H), (edge - H * slope, H)], fill=int(255 * 0.86))
            wash = Image.new("RGBA", (W, H), WASH + (255,)); wash.putalpha(mask)
            fr.alpha_composite(wash)
            if p < 1:
                ImageDraw.Draw(fr).line([(edge, 0), (edge - H * slope, H)], fill=GOLD + (255,), width=4)

        # wordmark fades up with a small rise
        p = prog(t, 0.9, 1.4)
        if p > 0:
            layer = cp.copy(); layer.putalpha(layer.split()[3].point(lambda v, p=p: int(v * p)))
            fr.alpha_composite(layer, (ox, oy + int(14 * (1 - p))))

        # WITH rules draw outward from the centre
        p = prog(t, 1.4, 1.8)
        if p > 0:
            half = int(cw / 2 * p)
            m = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(m).rectangle([cw // 2 - half, 0, cw // 2 + half, ch], fill=255)
            layer = with_l.copy()
            layer.putalpha(Image.composite(layer.split()[3], Image.new("L", (cw, ch), 0), m))
            fr.alpha_composite(layer, (ox, oy))

        # signature writes on left -> right (soft leading edge)
        p = prog(t, 1.8, 2.6)
        if p > 0 and sig_box:
            x0, _, x1, _ = sig_box
            reach = int(x0 + (x1 - x0 + 40) * p)
            m = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(m).rectangle([0, 0, reach, ch], fill=255)
            m = m.filter(ImageFilter.GaussianBlur(10))
            layer = sig_l.copy()
            layer.putalpha(Image.composite(layer.split()[3], Image.new("L", (cw, ch), 0), m))
            fr.alpha_composite(layer, (ox, oy))

        fr.save(a.out / f"f_{i:04d}.png", compress_level=1)
    print("title frames ->", a.out)


if __name__ == "__main__":
    main()
