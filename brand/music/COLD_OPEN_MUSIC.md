# Cold open & title music — The Couples Playbook

First used on **Ep 01 "Our Story"** (approved 22 Dec 2026). Keep these as the go-to for future cold opens / title cards.
The audio files themselves are licensed and are **not** in this repo — see "Files" below.

## The open, in one line
Pensive bed under the cold open → title card wipes on and "Together We Rise" takes over (vocal-free intro, blending
into the Vintage version) → **title fades to white at :12** → the music carries on, dipped under Seth, and **fades out
over his first line** ("Hey everybody, welcome to The Couples Playbook"). 12 s on Ep 01 (7.2 s cold open + 4.8 s title).
Don't hold the title to the song's quiet closing "We rise": that made it feel like the show was ending.

## 1. Under the cold open — DaniHaDani, "Secret No. 1 (No Backing Vocals)"
- Source: Artlist — https://artlist.io/royalty-free-music/song/secret-no-1/125739 (album *Songs of the Secret Garden*).
  Tags: ambient, piano/pads/synth, mysterious/peaceful, 93 BPM. Original key: D.
- **Use the very start of the track (0:00 onward).** Later sections (e.g. ~0:47 on) bring in a small cricket-like
  instrument the team didn't like.
- **Raise it a half step to E-flat** so it blends into "Together We Rise" (E-flat major). Pitch only, speed unchanged
  (ffmpeg `rubberband=pitch=1.0594631:pitchq=quality`).
- Level: well under the dialogue — the start of the track is about -30 LUFS; it was used at about -0.5 dB, fading in
  over 1 s, and out over ~0.5 s just as the title wipes on.
- The track has a big entry at 0:54.6 — avoid it under dialogue.

## 2. Under the title card — "Together We Rise"
Two versions are used, cut together on the beat (both E-flat major, ~103.4 BPM):
- **"Together We Rise (Without Lead Vocal)"** — its opening (from 0:00.8) under the start of the title, about +3 dB.
- **"Together We Rise (Vintage)"** — its quiet closing section (≈3:53–4:00, the soft final "We rise") at about -4 dB.
  Note: the two files are different arrangements with different lyrics; only their tempo and key match.

How they join (Ep 01):
- Vocal-free 0.8 s → blends over 1.5 s (~:11 in the open) into Vintage, beat-aligned: Vintage time = title time + 230.006 s.
- Final "We rise" ~2.5 dB softer; horns at that moment softened (EQ -4 dB @ 1.8 kHz, -2 dB @ 900 Hz).
- One beat (0.581 s) cut at 5.06 s into the title music to drop a stray note.
- Title fades to white at 4.83 s into the title music (:12 in the open). The music keeps going: it dips ~12 dB as Seth
  starts talking, the horn range is cut further under him (EQ -7 dB @ 1.8 kHz, -4 dB @ 900 Hz and 3.2 kHz), and it fades
  out over his first line (~2.6 s into the welcome). The closing "We rise" never plays.
- In the episode build the open's music is mixed over the finished soundtrack as one piece (after the lip-sync fix),
  so it runs continuously from the open into the welcome.

What didn't work (so we don't retry it): the full chorus "Together we rise" at 2:27 straight after the cold open
(too hard), the 3:05 breakdown build, and the first chorus — all felt too big or like an ending.

## Files
- Song files: `~/Desktop/TOGETHER WE RISE/Together We Rise/` (Vintage, Without Lead Vocal, original).
- DaniHaDani file: `~/Desktop/DaniHaDani - Secret No 1 - No Backing Vocals.mp3` (re-download from Artlist if missing).
- Ep 01 working files and the render script: `10_WORK/ourstory/open_music/` (`open_v2.py`, `bed_secret_start_Eb.wav`,
  `song_B9.wav` = song_B5 + the extra horn cut, `README.md`), called from `10_WORK/ourstory/build.py` → `opening()`. (10_WORK is not in git.)
