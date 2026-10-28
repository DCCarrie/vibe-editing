#!/usr/bin/env python3
"""add_endcard.py — append The Couples Playbook end card to finished vertical clips.

Runs AFTER a clip has passed reqc.py (so the false-ending gate judges the spoken clip, not the card).
Writes <name>_branded.mp4 next to each input, matching its resolution, fps and audio format.

Usage: python3 brand/add_endcard.py <clip.mp4 | 20_DELIVER/folder> [--seconds 3]
"""
import argparse, json, subprocess, sys
from pathlib import Path

CARD = Path(__file__).resolve().parent / "cta" / "endcard_vertical.png"


def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(p)],
                         capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"]
    v = next(x for x in s if x["codec_type"] == "video")
    a = next((x for x in s if x["codec_type"] == "audio"), None)
    return v, a


def brand(clip, seconds):
    out = clip.with_name(clip.stem + "_branded.mp4")
    v, a = probe(clip)
    w, h, fps = v["width"], v["height"], v["r_frame_rate"]
    sr = a["sample_rate"] if a else "48000"
    lay = a.get("channel_layout", "stereo") if a else "stereo"
    fc = (f"[1:v]scale={w}:{h},fps={fps},format=yuv420p,setsar=1,fade=in:st=0:d=0.35[card];"
          f"[0:v]format=yuv420p,setsar=1[main];"
          + ("[0:a]aresample=" + sr + "[ma];" if a else f"anullsrc=r={sr}:cl={lay}:d=0.01[ma];")
          + f"anullsrc=r={sr}:cl={lay},atrim=0:{seconds}[sil];"
          f"[main][ma][card][sil]concat=n=2:v=1:a=1[v][a]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(clip),
           "-loop", "1", "-t", str(seconds), "-i", str(CARD),
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(f"[endcard] ✅ {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--seconds", type=float, default=3.0)
    a = ap.parse_args()
    t = Path(a.target)
    clips = [t] if t.is_file() else sorted(p for p in t.rglob("*.mp4") if not p.stem.endswith("_branded"))
    if not clips:
        sys.exit(f"[endcard] no clips found at {t}")
    for c in clips:
        brand(c, a.seconds)


if __name__ == "__main__":
    main()
