#!/usr/bin/env python3
"""add_logo_reveal.py — The Couples Playbook standard ending: white logo + URL with a drop shadow
that fades/rises on quickly near the end of a vertical clip (replaces the old black end card).

Placement is per clip: pick a spot with no faces or existing on-screen text. The script refuses
any placement that falls outside the Instagram Reels safe area (top 220px, bottom 420px, and the
right-hand button column are covered by Instagram's UI on a 1080x1920 frame).

Usage:
  python3 brand/add_logo_reveal.py <clip.mp4> <out.mp4> [--cx 540] [--top 760] [--width 470]
                                   [--lead 3.0] [--shadow 1.0]
  --cx     horizontal centre of the logo block (px, 1080-wide frame)
  --top    top edge of the logo (px)
  --width  logo width (px); URL size and spacing scale with it
  --lead   seconds before the end of the clip that the reveal starts
  --shadow drop-shadow strength (1.0 default; ~1.8 over busy backgrounds like bookshelves)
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


def shadowed(layer, strength=1.0):
    a = layer.getchannel("A")
    soft = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    soft.putalpha(a.filter(ImageFilter.GaussianBlur(10 * strength)).point(lambda v: min(255, int(v * 0.85 * strength))))
    tight = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    tight.putalpha(a.filter(ImageFilter.GaussianBlur(3)).point(lambda v: min(255, int(v * 0.55 * strength))))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    if strength > 1.2:  # busy background: add a wide, faint dark halo behind the whole block
        halo = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        halo.putalpha(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(28)).point(lambda v: min(255, int(v * 0.6))))
        out.alpha_composite(halo)
    out.alpha_composite(soft, (4, 6))
    out.alpha_composite(tight, (2, 3))
    out.alpha_composite(layer)
    return out


def probe(p):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)],
                                  capture_output=True, text=True, check=True).stdout)
    v = next(x for x in s["streams"] if x["codec_type"] == "video")
    return int(v["width"]), int(v["height"]), v["r_frame_rate"], float(s["format"]["duration"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip"); ap.add_argument("out")
    ap.add_argument("--cx", type=float, default=540)
    ap.add_argument("--top", type=float, default=760)
    ap.add_argument("--width", type=int, default=470)
    ap.add_argument("--lead", type=float, default=3.0)
    ap.add_argument("--shadow", type=float, default=1.0, help="shadow strength; ~1.8 for busy backgrounds")
    a = ap.parse_args()

    W, H, fps_s, dur = probe(a.clip)
    num, den = (int(x) for x in fps_s.split("/"))
    fps = num / den
    k = W / 1080  # scale layout for non-1080 sources
    logo = Image.open(LOGO).convert("RGBA"); logo = logo.crop(logo.getbbox())
    lw = round(a.width * k); logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    s = a.width / 470
    font = ImageFont.truetype(str(FONT), round(36 * s * k))
    cx, top = a.cx * k, a.top * k
    gap, rise_l, rise_u = 28 * s * k, 18 * s * k, 14 * s * k

    # safe-zone check on the landed block
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = d.textlength(URL, font=font)
    bw = max(lw, tw) + 20 * k
    x0, x1 = cx - bw / 2, cx + bw / 2
    y0, y1 = top - 6 * k, top + logo.height + gap + font.size * 1.2 + 10 * k
    bad = []
    if y0 < SAFE_TOP * k: bad.append("top bar")
    if y1 > SAFE_BOTTOM * k: bad.append("bottom caption/username area")
    if x1 > RIGHT_COL_X * k and y1 > RIGHT_COL_Y * k: bad.append("right-hand buttons")
    if x0 < 20 * k or x1 > W - 20 * k: bad.append("frame edge")
    if bad:
        sys.exit(f"[logo] ✗ placement hits Instagram UI: {', '.join(bad)} (block y {y0:.0f}-{y1:.0f}, x {x0:.0f}-{x1:.0f})")

    start = max(0.0, dur - a.lead)
    n = round(ANIM * fps) + 1
    tmp = Path(tempfile.mkdtemp())
    for i in range(n):
        t = i / fps
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        al = ease((t - 0.15) / 0.40)
        if al > 0:
            sc = 0.94 + 0.06 * al
            L = logo.resize((round(lw * sc), round(logo.height * sc)), Image.LANCZOS)
            lay.alpha_composite(L, (round(cx - L.width / 2), round(top + rise_l * (1 - al))))
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * al)))
        bl = ease((t - 0.40) / 0.35)
        if bl > 0:
            u = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(u).text((cx, top + logo.height + gap + rise_u * (1 - bl)), URL, font=font,
                                   fill=(255, 255, 255, int(255 * bl)), anchor="mt")
            lay = Image.alpha_composite(lay, u)
        shadowed(lay, a.shadow).save(tmp / f"o_{i:03d}.png")

    fc = (f"[1:v]format=rgba,setpts=PTS+{start:.3f}/TB[o];"
          f"[0:v][o]overlay=0:0:eof_action=repeat:format=auto,format=yuv420p[v]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.clip, "-framerate", fps_s, "-i", str(tmp / "o_%03d.png"),
           "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "16",
           "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"[logo] ✅ {a.out}  (reveal at {start:.2f}s, block y {y0:.0f}-{y1:.0f})")


if __name__ == "__main__":
    main()
