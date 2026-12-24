# The Couples Playbook — brand rules (set 2026-10-23)

These OVERRIDE the kit's generic defaults wherever they conflict. Read before every /edit run.

## Identity
- Name: **The Couples Playbook** (exact capitalization)
- Logo: `brand/logos/logo_white.png` (dark video) / `logo_black.png` (light) — elegant serif, black & white
- Accent color: soft gold `#F2C46D`
- Web: couplesplaybook.com · Handle: @the.couples.playbook

## Content
- Relationship tips for couples: communication, conflict, intimacy, parenting, managing money,
  handling change, and related themes. Footage is usually the couple (2 speakers) talking.

## Clip OPEN
- A strong, scroll-stopping hook in the first ~1.5s (cut_to_payoff / direct_address / bold relatable
  claim). Never open on a literal question, a throat-clear, or "so…".

## Clip END
- End on a complete thought (the takeaway, punchline, or a warm moment between them).
- **Standard branding = logo reveal (set 2026-11-12), NOT the black end card.** Over the last ~3s of
  the clip, the white logo + couplesplaybook.com (drop shadow) fade/rise on in ~0.5s and hold:
  `python3 brand/add_logo_reveal.py <clip> <out> --cx <x> --top <y> --width <w> [--shadow 1.8]`
  - Place it per clip on open background: no faces, no existing on-screen text or captions.
    Defaults: centred, width 470. Shrink (~300–330) when space is tight.
  - Always Instagram-safe: clear of the top 220px, the bottom 420px, and the right-hand button column
    (x>940 below y=1000). The script refuses placements that break this.
  - Busy backgrounds (bookshelves, foliage): `--shadow 1.8`.
  - If the speaker is still talking when the footage runs out (or the ending has a CTA to remove),
    cover the last words with a related b-roll shot (e.g. an anonymous couple) and reveal the logo on it.
  - Check frames through the reveal: nothing (hands, captions) may cross the logo.
- `brand/add_endcard.py` (3s black card) is retired — use only if asked.

## Editing preferences
- **Natural, let it breathe.** Remove dead air and false starts, but keep natural pauses, laughs, and
  reactions between the couple. Do NOT jump-cut every breath. Prefer front_trim / verbatim_lift over
  interior_trims.
- **Never cut anyone off mid-thought** — not at the end, and not when switching between the two of them.
- **Vary length by subject:** a quick tip can be 20–30s; a deeper topic can run 60–90s. Let the arc
  decide the length, not a fixed target.
- **Captions LARGE** (236px @4K, ~1.6x kit default; max 2 words / 12 chars per line), placed at 68% height (below the podcast mics), Montserrat Bold/ExtraBold/Black, white + gold.
- **No music** — voice only.

## Full episodes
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

## Framing (podcast set)
- Wide shot: Seth left (~18% across), Tori right (~84%). The talking-head preset's search area stops at 80%, so set
  `stages.reframe.roi` to cover the active speaker's side (Tori-led clip: `[0.26,0.05,0.98,0.75]`) and check frames.
- Always point `stages.captions.preset` at `presets/spice.json` (the branded one) — init_manifest defaults to an unbranded preset.
