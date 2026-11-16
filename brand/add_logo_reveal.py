#!/usr/bin/env python3
"""add_logo_reveal.py — The Couples Playbook standard ending: white logo + URL with a drop shadow
that fades/rises on quickly near the end of a vertical clip (replaces the old black end card).

Placement is per clip: pick a spot with no faces or existing on-screen text. The script refuses
any placement that falls outside the Instagram Reels safe area (top 220px, bottom 420px, and the
right-hand button column are covered by Instagram's UI on a 1080x1920 frame).

Usage:
  python3 brand/add_logo_reveal.py <clip.mp4> <out.mp4> [--cx 540] [--top 760] [--width 470]
                                   [--lead 3.0] [--shadow 1.0] [--grow-to W --grow-at 1.4]
  --cx     horizontal centre of the logo block (px, 1080-wide frame)
  --top    top edge of the logo (px)
  --width  logo width (px); URL size and spacing scale with it
  --lead   seconds before the end of the clip that the reveal starts
  --shadow drop-shadow strength (1.0 default; ~1.8 over busy backgrounds like bookshelves)
  --grow-to  when space is tight: land small (--width), then grow to this width about the same
             centre, starting --grow-at seconds before the end (0.6s ease)
  --grow-slow  with --grow-to: grow steadily the whole time from landing to the last frame
Audio is copied untouched.
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
LOGO = HERE / "logos" / "logo_white.png"
FONT = HERE.parent / "plugins/vibe-editing/skills/caption-clips/fonts/Montserrat-SemiBold.ttf"
URL = "couplesplaybook.com"
ANIM = 0.75          # seconds until fully landed
# Instagram Reels UI zones on a 1080x1920 frame
SAFE_TOP, SAFE_BOTTOM, RIGHT_COL_X, RIGHT_COL_Y = 220, 1500, 940, 1000


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def shadowed(layer, strength=1.0, q=1):
    """Drop shadow; q = supersample factor of `layer` (radii/offsets scale with it)."""
    a = layer.getchannel("A")
    soft = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    soft.putalpha(a.filter(ImageFilter.GaussianBlur(10 * strength * q)).point(lambda v: min(255, int(v * 0.85 * strength))))
    tight = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    tight.putalpha(a.filter(ImageFilter.GaussianBlur(3 * q)).point(lambda v: min(255, int(v * 0.55 * strength))))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    if strength > 1.2:  # busy background: add a wide, faint dark halo behind the whole block
        halo = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        halo.putalpha(a.filter(ImageFilter.MaxFilter(15 * q + (1 - q % 2))).filter(ImageFilter.GaussianBlur(28 * q)).point(lambda v: min(255, int(v * 0.6))))
        out.alpha_composite(halo)
    out.alpha_composite(soft, (4 * q, 6 * q))
    out.alpha_composite(tight, (2 * q, 3 * q))
    out.alpha_composite(layer)
    return out


def probe(p):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)],
                                  capture_output=True, text=True, check=True).stdout)
    v = next(x for x in s["streams"] if x["codec_type"] == "video")
    return int(v["width"]), int(v["height"]), v["r_frame_rate"], float(s["format"]["duration"])


def render_smooth_grow(a, base, layout, cx, centre_y, start, dur, fps, n, W, H, k, tmp):
    """Draw logo + URL ONCE at the final size, 4x supersampled with the shadow baked in. Each frame
    is placed at 4x with a float-precision affine transform and box-averaged down to 1x, so the
    grow is sub-pixel smooth with properly anti-aliased edges (no stepping or shimmer)."""
    q = 4
    Lf = layout(a.grow_to)
    pad = round(60 * q * k)
    lw, lh = Lf["lw"] * q, Lf["lh"] * q
    lb = Image.new("RGBA", (lw + 2 * pad, lh + 2 * pad), (0, 0, 0, 0))
    lb.alpha_composite(base.resize((lw, lh), Image.LANCZOS), (pad, pad))
    lb = shadowed(lb, a.shadow, q)
    lcx, lcy = pad + lw / 2, pad + lh / 2
    font = ImageFont.truetype(str(FONT), Lf["font"].size * q)
    tw = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(URL, font=font)
    ub = Image.new("RGBA", (round(tw) + 2 * pad, round(font.size * 1.4) + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(ub).text((ub.width / 2, pad), URL, font=font, fill=(255, 255, 255, 255), anchor="mt")
    ub = shadowed(ub, a.shadow, q)
    ucx, uty = ub.width / 2, pad

    # one fixed working region (frame coords) big enough for the fully grown block + shadow
    rw = int(max(lb.width, ub.width) / q) + 8
    rh = int((lb.height + ub.height) / q) + 8
    rx0 = int(cx - rw / 2)
    ry0 = int(centre_y - rh / 2)

    def place(block, bx, by, S, X, Y, alpha):
        """Block point (bx,by) -> frame point (X,Y); block pixels are 1/q frame px at S=1."""
        inv = 1 / S  # canvas is also q-supersampled, so canvas->block scale is 1/S
        ox, oy = (X - rx0) * q, (Y - ry0) * q
        img = block.transform((rw * q, rh * q), Image.AFFINE, (inv, 0, bx - ox * inv, 0, inv, by - oy * inv),
                              resample=Image.BICUBIC)
        img = img.reduce(q)  # exact box-average down to 1x = anti-aliasing
        if alpha < 1:
            img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
        return img

    span = max(0.1, (dur - start) - 0.15)
    for i in range(n):
        t = i / fps
        g = min(max((t - 0.15) / span, 0.0), 1.0)
        g = g * g * (3 - 2 * g) * 0.35 + g * 0.65              # gentle ease in/out, mostly linear
        S = (a.width + (a.grow_to - a.width) * g) / a.grow_to
        h = Lf["h"] * S
        top = centre_y - h / 2
        reg = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        al = ease((t - 0.15) / 0.40)
        if al > 0:
            sc = 0.94 + 0.06 * al
            Y = top + Lf["lh"] * S / 2 + 18 * Lf["s"] * k * S * (1 - al)
            reg = Image.alpha_composite(reg, place(lb, lcx, lcy, S * sc, cx, Y, al))
        bl = ease((t - 0.40) / 0.35)
        if bl > 0:
            Y = top + (Lf["lh"] + Lf["gap"]) * S + 14 * Lf["s"] * k * S * (1 - bl)
            reg = Image.alpha_composite(reg, place(ub, ucx, uty, S, cx, Y, bl))
        frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        frame.alpha_composite(reg, (rx0, ry0))
        frame.save(tmp / f"o_{i:03d}.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip"); ap.add_argument("out")
    ap.add_argument("--cx", type=float, default=540)
    ap.add_argument("--top", type=float, default=760)
    ap.add_argument("--width", type=int, default=470)
    ap.add_argument("--lead", type=float, default=3.0)
    ap.add_argument("--shadow", type=float, default=1.0, help="shadow strength; ~1.8 for busy backgrounds")
    ap.add_argument("--grow-to", type=int, default=0, help="optional: logo width to grow to near the end")
    ap.add_argument("--grow-at", type=float, default=1.4, help="seconds before the end the grow starts")
    ap.add_argument("--grow-slow", action="store_true",
                    help="grow steadily from the moment the logo lands until the last frame")
    a = ap.parse_args()

    W, H, fps_s, dur = probe(a.clip)
    num, den = (int(x) for x in fps_s.split("/"))
    fps = num / den
    k = W / 1080  # scale layout for non-1080 sources
    base = Image.open(LOGO).convert("RGBA"); base = base.crop(base.getbbox())
    ratio = base.height / base.width
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))

    def layout(width):
        """Geometry of the landed block at a given logo width (grows about the block centre)."""
        s = width / 470
        lw = round(width * k); lh = round(lw * ratio)
        font = ImageFont.truetype(str(FONT), max(8, round(36 * s * k)))
        gap = 28 * s * k
        return dict(s=s, lw=lw, lh=lh, font=font, gap=gap,
                    h=lh + gap + font.size * 1.2, tw=d.textlength(URL, font=font))

    cx = a.cx * k
    L0 = layout(a.width)
    centre_y = a.top * k + L0["h"] / 2

    def check(L, label):
        top = centre_y - L["h"] / 2
        bw = max(L["lw"], L["tw"]) + 20 * k
        x0, x1 = cx - bw / 2, cx + bw / 2
        y0, y1 = top - 6 * k, top + L["h"] + 10 * k
        bad = []
        if y0 < SAFE_TOP * k: bad.append("top bar")
        if y1 > SAFE_BOTTOM * k: bad.append("bottom caption/username area")
        if x1 > RIGHT_COL_X * k and y1 > RIGHT_COL_Y * k: bad.append("right-hand buttons")
        if x0 < 20 * k or x1 > W - 20 * k: bad.append("frame edge")
        if bad:
            sys.exit(f"[logo] ✗ {label} placement hits Instagram UI: {', '.join(bad)} "
                     f"(block y {y0:.0f}-{y1:.0f}, x {x0:.0f}-{x1:.0f})")
        return y0, y1

    y0, y1 = check(L0, "landed")
    if a.grow_to:
        check(layout(a.grow_to), "grown")

    start = max(0.0, dur - a.lead)
    grow_t0 = (dur - a.grow_at) - start
    n = (int((dur - start) * fps) + 2) if a.grow_to else round(ANIM * fps) + 1
    tmp = Path(tempfile.mkdtemp())
    if a.grow_to and a.grow_slow:
        render_smooth_grow(a, base, layout, cx, centre_y, start, dur, fps, n, W, H, k, tmp)
    cache = {}
    for i in (range(0) if (a.grow_to and a.grow_slow) else range(n)):
        t = i / fps
        width = a.width
        if a.grow_to and a.grow_slow:
            g = min(max((t - 0.15) / max(0.1, (dur - start) - 0.15), 0.0), 1.0)  # linear, land → end
            width = round(a.width + (a.grow_to - a.width) * g)
        elif a.grow_to:
            g = ease((t - grow_t0) / 0.6)
            width = round(a.width + (a.grow_to - a.width) * g)
        L = cache.get(width) or cache.setdefault(width, layout(width))
        top = centre_y - L["h"] / 2
        logo = base.resize((L["lw"], L["lh"]), Image.LANCZOS)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        al = ease((t - 0.15) / 0.40)
        if al > 0:
            sc = 0.94 + 0.06 * al
            Lg = logo.resize((round(L["lw"] * sc), round(L["lh"] * sc)), Image.LANCZOS)
            lay.alpha_composite(Lg, (round(cx - Lg.width / 2), round(top + 18 * L["s"] * k * (1 - al))))
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * al)))
        bl = ease((t - 0.40) / 0.35)
        if bl > 0:
            u = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(u).text((cx, top + L["lh"] + L["gap"] + 14 * L["s"] * k * (1 - bl)), URL,
                                   font=L["font"], fill=(255, 255, 255, int(255 * bl)), anchor="mt")
            lay = Image.alpha_composite(lay, u)
        shadowed(lay, a.shadow).save(tmp / f"o_{i:03d}.png")

    fc = (f"[1:v]format=rgba,setpts=PTS+{start:.3f}/TB[o];"
          f"[0:v][o]overlay=0:0:eof_action=repeat:format=auto,format=yuv420p[v]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.clip, "-framerate", fps_s, "-i", str(tmp / "o_%03d.png"),
           "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "16",
           "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"[logo] ✅ {a.out}  (reveal at {start:.2f}s, block y {y0:.0f}-{y1:.0f}"
          + ((f", grows steadily to {a.grow_to}px)" if a.grow_slow else f", grows to {a.grow_to}px at {dur - a.grow_at:.2f}s)")
             if a.grow_to else ")"))


if __name__ == "__main__":
    main()
