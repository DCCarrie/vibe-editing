#!/usr/bin/env python3
"""Build The Couples Playbook episode graphics (1920x1080 PNGs) to match the Tenn's-episode template.

Usage: python3 brand/episode_graphics.py <out_dir> [--chapters "Before We Met|When We Met|..."]
Writes: title_overlay.png, lt_seth.png, lt_tori.png, bug.png, card_ch1..N.png, card_reconnect.png, endscreen.png
"""
import argparse, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "plugins/vibe-editing/skills/caption-clips/fonts"
SERIF = str(FONTS / "PlayfairDisplay.ttf")
SANS = str(FONTS / "Montserrat-SemiBold.ttf")
SCRIPT = str(FONTS / "DancingScript.ttf")
LOGO_W = ROOT / "brand/logos/logo_white.png"
LOGO_B = ROOT / "brand/logos/logo_black.png"

W, H = 1920, 1080
GREEN_D, GREEN_L = (34, 44, 31), (92, 108, 78)
LT_GREEN = (52, 66, 46)
GOLD = (205, 182, 124)
CREAM = (246, 239, 224)
NUM = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight"]


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def tracked(draw, xy, text, fnt, fill, tracking=0.0, anchor="mm"):
    """Draw letter-spaced text centred (anchor mm) or left (lm) at xy."""
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = xy[0] - total / 2 if anchor == "mm" else xy[0]
    for c, w in zip(text, widths):
        draw.text((x, xy[1]), c, font=fnt, fill=fill, anchor="lm")
        x += w + tracking
    return total


def green_bg():
    img = Image.new("RGB", (W, H), GREEN_D)
    px = img.load()
    cx, cy = W * 0.62, H * 0.38
    maxd = math.hypot(W, H) * 0.62
    for y in range(H):
        for x in range(0, W):
            t = max(0.0, 1 - math.hypot(x - cx, y - cy) / maxd) ** 1.6
            px[x, y] = tuple(int(GREEN_D[i] + (GREEN_L[i] - GREEN_D[i]) * t) for i in range(3))
    return img


def glow_text(base, xy, text, fnt, fill, glow=(255, 236, 190), radius=14, alpha=150):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(xy, text, font=fnt, fill=glow + (alpha,), anchor="mm")
    base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)))
    ImageDraw.Draw(base).text(xy, text, font=fnt, fill=fill, anchor="mm")


def segment_card(bg, top, main, sub, out):
    img = bg.convert("RGBA")
    d = ImageDraw.Draw(img)
    cx, cy, r = W // 2, H // 2, 290
    for dx in (-150, 150):
        d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], outline=GOLD + (150,), width=3)
    tracked(d, (cx, cy - 130), top.upper(), font(SANS, 26), GOLD, tracking=7)
    mf = font(SERIF, 150 if len(main) <= 10 else 124, 500)
    glow_text(img, (cx, cy + 5), main.upper(), mf, CREAM)
    sf = font(SANS, 34)
    d = ImageDraw.Draw(img)
    tw = tracked(d, (cx, cy + 135), sub.upper(), sf, GOLD, tracking=9)
    for side in (-1, 1):
        x0 = cx + side * (tw / 2 + 30)
        d.line([(x0, cy + 135), (x0 + side * 150, cy + 135)], fill=GOLD, width=2)
    img.convert("RGB").save(out)


# ---- Cream & Olive cards (matches brand/episode_cards/how_we_fight_fair, the current house style) ----
CREAM_BG = ROOT / "brand/episode_cards/how_we_fight_fair/10_TCP_Plain_Background.png"
OLIVE, BROWN = (65, 75, 59), (134, 96, 66)


def _tracked_lt(draw, x_center, baseline, text, fnt, fill, tracking):
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = x_center - total / 2
    for c, w in zip(text, widths):
        draw.text((x, baseline), c, font=fnt, fill=fill, anchor="ls")
        x += w + tracking
    return x_center - total / 2, x_center + total / 2


def segment_card_cream(top, main, sub, out):
    """Two interlocking brown rings, olive serif title, tracked sans top line and subtitle with rules; the rings are
    knocked out behind the type. Measured from the How We Fight Fair cards (1920x1080)."""
    img = Image.open(CREAM_BG).convert("RGB").resize((W, H))
    cx, cy = 959.5, 539.5
    # type layer first, to know where to knock the rings out
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    boxes = []
    l, r = _tracked_lt(d, cx, 413, top.upper(), font(SANS, 27), OLIVE, 11.0); boxes.append((l - 26, 394 - 22, r + 26, 413 + 22))
    mf = font(SERIF, 170, 500)
    while d.textlength(main.upper(), font=mf) > 1380: mf = font(SERIF, mf.size - 4, 500)
    d.text((cx, 594), main.upper(), font=mf, fill=OLIVE, anchor="ms")
    bb = d.textbbox((cx, 594), main.upper(), font=mf, anchor="ms"); boxes.append((bb[0] - 30, 469 - 40, bb[2] + 30, 594 + 40))
    l, r = _tracked_lt(d, cx, 684, sub.upper(), font(SANS, 35), OLIVE, 11.7)
    for side, x0 in ((-1, l - 35), (1, r + 35)):
        d.line([(x0, 671.5), (x0 + side * 150, 671.5)], fill=BROWN, width=4)
    boxes.append((l - 35 - 150 - 12, 659 - 40, r + 35 + 150 + 12, 684 + 20))
    # rings, knocked out under the type
    ring = Image.new("L", (W * 2, H * 2), 0); rd = ImageDraw.Draw(ring)
    for dx in (-147.5, 147.5):
        x, rr = (cx + dx) * 2, 289.5 * 2
        rd.ellipse([x - rr, cy * 2 - rr, x + rr, cy * 2 + rr], outline=255, width=8)
    ring = ring.resize((W, H), Image.LANCZOS)
    km = Image.new("L", (W, H), 255); kd = ImageDraw.Draw(km)
    for b in boxes: kd.rectangle(b, fill=0)
    from PIL import ImageChops
    ring = ImageChops.multiply(ring, km)
    img.paste(Image.new("RGB", (W, H), BROWN), (0, 0), ring)
    img = img.convert("RGBA"); img.alpha_composite(txt)
    img.convert("RGB").save(out)


def logo(path, width):
    lg = Image.open(path).convert("RGBA")
    return lg.resize((width, int(lg.height * width / lg.width)), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--chapters", default="")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    # 1. Title overlay: cream wash + wordmark + "with Seth & Tori Bolt" (left-centre, like the template)
    t = Image.new("RGBA", (W, H), CREAM + (205,))
    lg = logo(LOGO_B, 700)
    lx, ly = 600 - lg.width // 2, 250
    t.alpha_composite(lg, (lx, ly))
    d = ImageDraw.Draw(t)
    yw = ly + lg.height + 50
    wtw = tracked(d, (600, yw), "WITH", font(SANS, 26), (30, 30, 30), tracking=6)
    for side in (-1, 1):
        x0 = 600 + side * (wtw / 2 + 22)
        d.line([(x0, yw), (x0 + side * 250, yw)], fill=(30, 30, 30), width=3)
    d.text((600, yw + 85), "Seth & Tori Bolt", font=font(SCRIPT, 84), fill=(25, 25, 25), anchor="mm")
    t.save(a.out / "title_overlay.png")

    # 2. Lower thirds
    for name, fn in (("Seth Bolt", "lt_seth.png"), ("Tori Bolt", "lt_tori.png")):
        nf, rf = font(SERIF, 52, 600), font(SANS, 18)
        tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        bw = int(tmp.textlength(name.upper(), font=nf)) + 80
        lt = Image.new("RGBA", (bw + 30, 170), (0, 0, 0, 0))
        sh = Image.new("RGBA", lt.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([12, 18, bw + 12, 148], fill=(0, 0, 0, 120))
        lt.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        d = ImageDraw.Draw(lt)
        d.rectangle([6, 10, bw + 6, 140], fill=LT_GREEN + (240,))
        d.rectangle([6, 10, 12, 140], fill=GOLD)
        d.text((40, 62), name.upper(), font=nf, fill=CREAM, anchor="lm")
        tracked(d, (42, 112), "HOST", rf, GOLD, tracking=5, anchor="lm")
        lt.save(a.out / fn)

    # 3. Logo bug with a soft shadow (Tori's note: separation from the background)
    lg = logo(LOGO_W, 230)
    pad = 30
    bug = Image.new("RGBA", (lg.width + 2 * pad, lg.height + 2 * pad), (0, 0, 0, 0))
    shadow = Image.new("RGBA", bug.size, (0, 0, 0, 0))
    a_ch = lg.split()[3].point(lambda v: int(v * 0.85))
    shadow.paste((0, 0, 0, 255), (pad + 2, pad + 3), a_ch)
    bug.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(7)))
    bug.alpha_composite(lg, (pad, pad))
    bug.save(a.out / "bug.png")

    # 4. Segment cards
    bg = green_bg()
    chapters = [c.strip() for c in a.chapters.split("|") if c.strip()]
    for i, sub in enumerate(chapters):
        segment_card(bg, "The Couples Playbook", f"Chapter {NUM[i]}", sub, a.out / f"card_ch{i+1}.png")
    segment_card(bg, "The Couples Playbook", "Reconnect", "Round", a.out / "card_reconnect.png")

    # 5. End screen: Watch Next box + Subscribe circle (sized for YouTube end-screen elements)
    img = bg.convert("RGBA")
    d = ImageDraw.Draw(img)
    rx0, ry0, rx1, ry1 = 140, 250, 140 + 880, 250 + 495
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([rx0, ry0, rx1, ry1], 14, outline=(255, 230, 170, 200), width=10)
    cx, cy, cr = 1660, 420, 160
    gd.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], outline=(255, 230, 170, 200), width=10)
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([rx0, ry0, rx1, ry1], 14, fill=(22, 30, 21), outline=GOLD, width=3)
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(22, 30, 21), outline=GOLD, width=3)
    tracked(d, (rx0, ry0 - 40), "WATCH NEXT", font(SANS, 28), GOLD, tracking=6, anchor="lm")
    tracked(d, (cx, cy + cr + 60), "SUBSCRIBE", font(SANS, 28), GOLD, tracking=6)
    lg = logo(LOGO_W, 230)
    img.alpha_composite(lg, (cx - lg.width // 2, cy + cr + 100))
    img.convert("RGB").save(a.out / "endscreen.png")
    print("graphics ->", a.out)


if __name__ == "__main__":
    main()
