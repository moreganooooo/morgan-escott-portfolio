# Handoff: /home/ "The page is a sequence" build (written 2026-12-02)

Repo `/Users/morganescott/morgan-escott-portfolio`, branch `polish/next-level`, Astro 7 + Tailwind v4.
Local commits are unpushed (adb1d78, da22e64, 458b9fb, 7c784c4). **Ask before pushing.**

## Where the build stands
- Impeccable comp-led build (`impeccable build-phase status`). Phases done: spec, plates, **hero (approved by Morgan, round 5)**. Current phase: **sections**. Then motion, responsive, review/finish.
- Approved comp: `.impeccable/mocks/decision/r2-the-sequence.png`. Surface brief with the direction contract: `.impeccable/surfaces/src-pages-home-astro.md`.
- Built so far: `src/components/sequence.astro` (Steps 1–3), rendered on the temporary route `src/pages/sequence-preview.astro` (the build's artifact). In the sections phase the section moves under `<DeskHero />` in `src/pages/home.astro`, and the preview route is deleted at the end.
- Plates: `assets/plates/ground-glow.png` (derived from the comp, $0) and `assets/plates/strategy-plate.png` (Morgan's real scans, Lanczos only, provenance embedded). Plate-match waiver recorded in Morgan's words: "Waive the plate match for the Strategy cards." Card crops: `assets/work/strategy/`.
- Helper scripts: `.impeccable/scripts/compose_strategy.py` (card spread, panel-wide 2266x572 canvas with cast plus contact shadows), `pack_hero.py` (packages `dist/sequence-preview/` for `component-review` hero captures), `cleanglow.py`. Pillow/numpy venv was in a session scratchpad; recreate one if needed.

## Approved visual details (keep)
- Unit: `--u = min(100vw,1536px)/1536`; everything is sized in comp pixels × `--u`.
- Rail and node centres sit at x=120u, directly under the masthead star. Rail: a 6u gold neon core with an orange halo. Nodes: gold ring `#ffd23a`, digits the same gold, red fill.
- Step labels `#ffd84a`, caps, Space Grotesk 700.
- Email card: asymmetric magenta glow (strong lower-left, almost none upper-right). Meta text light purple (`#cf8fd9` / `#e7b6ef`).
- Merge-field chips: left-to-right rust gradient, soft edge, yellow text `#ffe866`.
- Send pill: filled yellow plane `#ffd23a`, faint lower-left magenta glow. Copy reads "In Contract Sequence · 34% reply rate".
- Header: wordmark `#f77ca0`, star `#fb9a10`, nav gold `--nav-gold: #f9ae25`, masthead-inner `min(100% - 13vw, 83.5rem)`.
- The review capture runs with reduced motion, so the Pause Animation button is hidden there **by design**. Don't "fix" this.

## Morgan's decisions
- Fonts: keep Space Grotesk + Inter through the redesign (font review afterwards). Hook ignores are set.
- Same contact email the case studies already link (`src/components/case-study.astro`).
- Replies/testimonials: build **both** treatments (inbox-style and plain) to compare side by side.
- No track chosen = mixed sequence of each track's strongest step. Ship a real résumé PDF; `/resume/` stays printable.
- Subpages share the rail, step headers and Show-the-system control, so pages never feel like a separate world.
- Approved section lineup (2026-12-02, "Yes to all of the above"):
  - Mixed default: 1 Day 0 Email 3 (done) · 2 Day 3 track picker (done) · 3 Day 7 Strategy system (cards done; add thank-yous, tees, mood board) · 4 Day 10 PTA Council 74% open / 22% reply / 0 opt-outs + Gwinnett deck · 5 Day 14 129-sequence library + 14-category QA · 6 Day 21 Replies (both treatments) · 7 Day 30 "Meet the sender" (folds About, results, Experience, Education, Tools; links /resume/ + PDF) · Final "Reply to Morgan" (email, copy address, PDF).
  - Track swaps for Steps 3–5:
    - Sales Ops: Jan 2022 suite (63% open, 3,337 enrolled), PTA Council, $1.5M+ sourced, $3M+ stale-account audit labeled potential value.
    - Marketing: In Contract 34% reply, CommunityAmerica, Hill's/PetSmart, VML decks.
    - Creative: Strategy, client logos, Reach/Unisource tailgate, Lied/Paws/Bak; label spec/contest work.
    - Admin: SDR process map, QA checklist, Outreach Variables deck, sequence library, USitek.
  - Every step: Show the system toggle (merge logic, wait, audience, result), short caption, verified numbers only.
  - Morgan approved preparing scans and decks from their own files the same way (crop, blur private details, provenance, no image generation).

## Rules that still bind
- Claims and metrics come only from the career KB (`resume-builder/profiles/morgan/knowledge_base/`, `verified_metrics.json`). Email copy is verbatim from `~/Downloads/PreviousPortfolios/Morgan Escott Portfolio Copy Archive.md`; read it with the Read tool, because RTK garbles quoted text.
- Never name the Mercor model (NDA). Never mention the 2024–25 gap. No compensation or phone numbers. Banned claims: renewals, health scores, expansion/upsell, Iterable, Asana.
- Exclude stock-watermarked pieces (Rover banners, "hb" birthday cards). Blur old personal contact details on client pieces.
- Don't read `.env` or `.linkedin_cookie` in resume-builder. Never echo the OpenAI key. State the image count before any paid generation.
- **Process:** stop for Morgan's review between steps. After handing off a review, **wait for Morgan's cue**; don't poll or check back.
