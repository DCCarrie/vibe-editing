# The Couples Playbook — Vibe Editing Team Guide

Everything an editor needs to cut vertical clips for **The Couples Playbook** with this kit.
Where a rule here conflicts with the kit's generic defaults, **this guide (and `brand/BRAND.md`) wins.**

---

## 1. Brand identity
| | |
|---|---|
| Name | **The Couples Playbook** (exact capitalization) |
| Web / handle | couplesplaybook.com · @the.couples.playbook |
| Logo | `brand/logos/logo_white.png` (dark footage) · `logo_black.png` (light footage) · source `original.webp` |
| Accent color | soft gold `#F2C46D` |
| Caption font | Montserrat Bold / ExtraBold / Black (bundled in `plugins/vibe-editing/skills/caption-clips/fonts/`) |
| URL font (logo reveal) | Montserrat SemiBold |
| Serif (matches logo) | EB Garamond, `brand/fonts/` (OFL license included) |

**Content:** relationship tips for couples — communication, conflict, intimacy, parenting, money,
handling change. Footage is usually the couple (Seth and Tori, 2 speakers) on the podcast set.

---

## 2. Clip rules

### Open
- Scroll-stopping hook in the first **~1.5s** (cut to the payoff, direct address, or a bold relatable claim).
- **Never** open on a literal question, a throat-clear, or "so…".

### Pacing — natural, let it breathe
- Remove dead air and false starts, but **keep** natural pauses, laughs, and reactions between the couple.
- Do **not** jump-cut every breath. Prefer `front_trim` / `verbatim_lift` over `interior_trims`.
- **Never cut anyone off mid-thought** — not at the end, and not when switching between the two of them.
- Treat the couple as one "speaker voice" when selecting moments.

### Length
- Let the arc decide. Quick tip: **20–30s**. Deeper topic/story: **60–90s**. No fixed target.

### Audio
- **No music** — voice only. (Overrides the kit's default music mix.)

### End
- End on a complete thought: the takeaway, the punchline, or a warm moment between them.
- Then add the **logo reveal** (section 4). The old black end card (`brand/add_endcard.py`) is retired — use only if asked.

---

## 3. Captions
Config: `plugins/vibe-editing/skills/caption-clips/presets/spice.json` (kit original kept in `spice.original.json`).

| Setting | Value |
|---|---|
| Size | **236px at 4K** (≈1.6× kit default — smaller was hard to read) |
| Line limits | max **2 words / 12 characters** per line (keeps large text inside the frame) |
| Position | **68% from top** — below the podcast mics |
| Weights | base Bold → strong/emphasis ExtraBold → payoff Black |
| Colors | white `#FFFFFF` (speaker) · gold `#F2C46D` (other voice + numbers) |
| Size bumps | subtle only: 110 / 115 / 120%, single-word captions only |
| Shadow | two-layer soft "Premiere" drop shadow (built into preset) |
| Auto-emphasis words | never, always, every, only, love, trust, listen, together, marriage, partner, respect, fight, forgive, sorry, feel, heard, safe, … (full list in preset) |

**Always** set `stages.captions.preset` to `presets/spice.json` — `init_manifest` defaults to an unbranded preset.

---

## 4. Logo reveal (standard clip ending)
Over the last ~3s, the white logo + couplesplaybook.com (drop shadow) fade/rise on in ~0.75s and hold.
Run it **after** the clip passes `reqc.py`:

```bash
python3 brand/add_logo_reveal.py <clip.mp4> <out.mp4> --cx <x> --top <y> --width <w> [--shadow 1.8]
```

| Flag | Meaning | Default |
|---|---|---|
| `--cx` | horizontal centre (px on a 1080-wide frame) | 540 |
| `--top` | top edge of the logo (px) | 760 |
| `--width` | logo width (URL scales with it) | 470 (use ~300–330 when tight) |
| `--lead` | seconds before the end the reveal starts | 3.0 |
| `--shadow` | shadow strength; **1.8** over busy backgrounds (bookshelves, foliage) | 1.0 |
| `--grow-to W` / `--grow-at S` | land small, then grow to width W about the same centre, S s before the end | — / 1.4 |
| `--grow-slow` | with `--grow-to`: grow steadily from landing to the last frame | off |

**Placement rules (per clip):**
- On open background — no faces, no existing on-screen text or captions.
- **Instagram-safe** (1080×1920): clear of the top **220px**, the bottom **420px**, and the right-hand
  button column (**x > 940 below y = 1000**). The script refuses placements that break this.
- Scrub frames through the reveal: nothing (hands, captions) may cross the logo.
- If the speaker is still talking when footage runs out (or there's a CTA to remove), cover the last
  words with a related b-roll shot (e.g. an anonymous couple) and reveal the logo on that.

---

## 5. Framing (podcast set)
- Wide shot: **Seth left (~18% across), Tori right (~84%)**.
- The talking-head preset's search area stops at 80%, so set `stages.reframe.roi` to cover the active
  speaker's side. Tori-led clip: `[0.26, 0.05, 0.98, 0.75]`. Always check frames.

---

## 6. Workflow
1. Read `brand/BRAND.md`, then follow `plugins/vibe-editing/skills/edit/SKILL.md` end-to-end
   (or just ask Claude Code: "make clips from <link or file>").
2. Folders per project: source in `00_SOURCE/`, scratch in `10_WORK/`, finished clips in `20_DELIVER/`
   (all git-ignored — never commit footage).
3. The pipeline mines moments, hand-cuts, face-tracks to 9:16, captions, renders, and runs a 6-gate
   self-audit. A clip that fails a gate doesn't ship.
4. After `reqc.py` passes → add the logo reveal (section 4) → review.
5. Never delete source footage. Re-renders overwrite the delivered clip in place.

**Horizontal 16:9 "mid" videos** (subscriber growth): `plugins/vibe-editing/skills/highlight/SKILL.md`.
Optional CTA outro at `brand/cta/outro.mp4`.

**Full episodes and Afterparties** (rules for every episode edit):
- Tighten any silence longer than 2 seconds down to 2 seconds.
- Flag retakes: if someone says "let me start that again", "let me try that again", "can we try that
  again" or similar, list the time and the line for review. The first take of the answer is usually cut,
  but a person decides that, not the pipeline.
- The share/newsletter call to action stays at the end of the episode.
- **Welcome and close favor Camera 1.** In the welcome (up to where the discussion starts) and the close (after the
  Reconnect Round: the couple's challenge, newsletter and sign-off), Seth and Tori are talking to Camera 1, the wide
  shot facing them. Keep Camera 1 as the main shot there (from the raw Camera 1 footage, frame-matched so the sound
  stays locked), with occasional short cutaways (about 3 s) to Cameras 2 and 3 to break it up. Use one of those
  close-ups wherever footage was trimmed, which on one camera would be a jump cut.
- **Screen cutaways in the close.** The sound carries on underneath both.
  - Newsletter mention: cut away to signing up at couplesplaybook.com. Ep 01 used the promo's sign-up shot
    (V2_Couples Playbook Promo, 1:08–1:12, name being typed), then a slow scroll down the sample newsletter at
    couplesplaybook.com/p/about-the-couples-playbook.
  - "Post it and tag us" on social: cut away to the Instagram profile header (instagram.com/the.couples.playbook)
    with the browser URL bar above it. Hide the posts / followers / following counts while they're still low.
- **Listener cutaways: facing the other person, nodding.** Any cutaway to the listener (Tori or Seth) shows
  them turned toward the one talking, ideally nodding, never glancing off toward the lens, sipping a drink or
  looking down. If the moment at the cut isn't like that, take a nearby stretch where it is (they mustn't be
  talking in it). Same for the auto-edit's own listener shots. Exceptions: when they're deliberately speaking
  to camera (welcome, close), and a real reaction worth keeping, e.g. Tori's "Right." to camera (Ep 101 1:21:49).
  For big tightening cuts, hold the cutaway long enough that no shot either side is a flash (about 1 s or
  more); on one camera with no good reaction, a slight push-in on the speaker hides the cut.
- **Filler words ("um", "uh").** Cut some, not all: only where a cutaway to the listener hides the cut, spaced
  out (Ep 101: 18 across 90 minutes), so the pacing doesn't get busy. Leave "like" alone unless it's plainly
  empty. The listener's close-up starts about 1 s before the cut and runs straight on across it (the
  listener's picture never jumps), then back to the speaker. Re-transcribe each join to check nothing else
  went (`10_WORK/ourstory/fillers.py`).
- **When someone is reading (the close), tighten it.** Cut the "um"s and shorten every pause over 0.5 s to
  about 0.3 s, so it sounds spoken, not read (`10_WORK/ourstory/close_trims.py`). Cover each cut:
  - same person talking either side → the listener's close-up, running straight across the cut;
  - change of speaker, or unsure → a close-up up to the cut, then back to the wide (in sync either way);
  - under a full-screen graphic → nothing needed, the graphic covers it.
- **Chapter cards come up before a close-up.** Dissolve the first chapter card on over the end of the welcome's
  wide shot. Don't open the chapter on a single and then bring the card up. Keep the title music under the card
  short, faded out before the song's piano comes in (song_B9, out by 2.5 s).
- **Old footage cutaways** (e.g. Tori's 2016 Fox 26 interview with NEEDTOBREATHE): picture only, their
  conversation carries on underneath, about 0.3 s dissolves. Use the moving clip rather than a still, and
  give it room: about 4–4.5 s.
- **Full-episode closes get the show-close graphics too.** On "Couples Playbook Insider community", the
  homepage with the quick push-in to box 03 (Insiders upgrade); on "the After Party", the gold-on-black After
  Party title card, held while they talk about it.
- **The show-close CTA ("If you can't wait a week…").** Approved model: the generic close built from the Dec 10 2026
  session 4 take (`10_WORK/show_close/build_close_A.py`, 46 s). Build each new one the same way:
  - **Start exactly on "If".** Trim any "and" or breath in front of it, and check the first word by transcribing it.
  - **Cameras:** cut to whoever is speaking. If they read it to their close-ups (Camera 2 = Tori, Camera 3 = Seth), cut
    between those, with a short Camera 1 wide to cover a jump cut. If they face Camera 1, favor Camera 1 (as in the
    welcome), with short close-up cutaways.
  - **Tighten:** cut side remarks (e.g. Seth's "we want to build a big community…") and end on "We'll see you next
    week." in the speaker's single. Let the last word before a cut ring out (no clipped "s"); fade the sound out
    over about 60 ms.
  - **Cover the read with graphics** (sound carries on underneath; about 0.3 s dissolves):
    - Newsletter / couplesplaybook.com: the newsletter sign-up shot, then the homepage card ("Sign up at
      couplesplaybook.com").
    - "Couples Playbook Insiders community": a quick push-in (about 0.5 s, eased) to box 03, "Couples Playbook
      Insiders · $8/mo · Upgrade now", held until the next graphic.
    - "The After Party": fade the gold-on-black After Party title card
      (`brand/episode_cards/afterparty/TCP_AfterParty_Title_Gold_on_Black.png`) in and out on the mention.
    - "Share it on social / tag us": the Instagram profile header ("Tag @the.couples.playbook"), held a beat, then a
      0.5 s dissolve to the Facebook page header ("Follow The Couples Playbook on Facebook"). Hide the follower /
      following counts and any dated line (e.g. "Premieres February 16, 2027").
    - Into the sign-off: the Facebook header dissolves off over a short held frame of the speaker's single (about
      0.6 s), so "We'll see you next week" comes in promptly but not abruptly.
  - **Music:** none under the read. "Together We Rise (Without Lead Vocal)" fades in right after the last line before
    the sign-off (e.g. "…topics like this") and builds under "We'll see you next week." Just before the final chorus,
    switch to the regular vocal mix ("Together We Rise"; same arrangement, 47 ms later, and the no-lead file is about
    4 dB quieter), so "Together we rise" (159.70 s in the song) lands as the Couples Playbook title wipes on. Hold the
    title through "…with every heart and every soul" (167.5 s), then fade the music and the picture to black. Don't
    use the Vintage mix here: it's a different arrangement and won't line up with the no-lead version.

---

## 7. Where each rule lives (change it here)
| Rule | File |
|---|---|
| Brand rules (source of truth) | `brand/BRAND.md` |
| What makes a clip worth cutting | `plugins/vibe-editing/skills/edit/prompts/clip_select.md` ("BRAND OVERRIDES" section) |
| Caption look | `plugins/vibe-editing/skills/caption-clips/presets/spice.json` |
| Logo reveal | `brand/add_logo_reveal.py` |
| Logos / fonts | `brand/logos/`, `brand/fonts/` |
| How Claude runs the project | `CLAUDE.md` |

---

## 8. Setup for a new editor
1. Clone the repo and open the folder in Claude Code.
2. Ask Claude to "set this up" — it runs `python3 plugins/vibe-editing/doctor.py` and installs what's
   missing (ffmpeg, yt-dlp, tesseract, rclone, the `.venv`). Details in `ONBOARDING.md`.
3. Optional: put your **own** free Groq key in `plugins/vibe-editing/config/keys.env` for ~10× faster
   transcription. **Never commit keys** — after adding one, run
   `git update-index --skip-worktree plugins/vibe-editing/config/keys.env`.
