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
- End on a complete thought (the takeaway, punchline, or a warm moment between them) — then the
  end card: `python3 brand/add_endcard.py <delivered clip or 20_DELIVER folder>` (3s card: logo,
  couplesplaybook.com, @the.couples.playbook). Ship the `_branded.mp4` files.

## Editing preferences
- **Natural, let it breathe.** Remove dead air and false starts, but keep natural pauses, laughs, and
  reactions between the couple. Do NOT jump-cut every breath. Prefer front_trim / verbatim_lift over
  interior_trims.
- **Never cut anyone off mid-thought** — not at the end, and not when switching between the two of them.
- **Vary length by subject:** a quick tip can be 20–30s; a deeper topic can run 60–90s. Let the arc
  decide the length, not a fixed target.
- **Captions LARGE** (236px @4K, ~1.6x kit default; max 2 words / 12 chars per line), placed at 68% height (below the podcast mics), Montserrat Bold/ExtraBold/Black, white + gold.
- **No music** — voice only.

## Framing (podcast set)
- Wide shot: Seth left (~18% across), Tori right (~84%). The talking-head preset's search area stops at 80%, so set
  `stages.reframe.roi` to cover the active speaker's side (Tori-led clip: `[0.26,0.05,0.98,0.75]`) and check frames.
- Always point `stages.captions.preset` at `presets/spice.json` (the branded one) — init_manifest defaults to an unbranded preset.
