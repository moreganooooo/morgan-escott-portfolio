# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

People hiring Morgan Escott. The four role tracks in the site's role picker carry equal weight, and no single audience is primary:

- **Sales Operations & CRM**: hiring managers for sales enablement, RevOps, CRM, and marketing-ops roles.
- **Marketing & Copywriting**: hiring managers for lifecycle, email, content, and copywriting roles.
- **Branding & Creative**: hiring managers for brand, creative, and design-adjacent roles.
- **Executive & Admin Support**: hiring managers for administrative and operations-support roles.

Visitors are usually recruiters or hiring managers comparing candidates. They skim first, then read one or two case studies closely, and many of them leave with the résumé PDF. Morgan is looking for remote individual-contributor roles anywhere in the US, or on-site/hybrid roles near Buffalo, NY. Full-time is preferred and contract work is welcome. Director, VP, and people-management roles are not the target.

## Product Purpose

morganescott.com is Morgan's portfolio and résumé. A visitor should come away convinced that Morgan can do the job for the track they're hiring for, with proof they can check. Success means a visitor on any track finds work relevant to their role, believes the numbers, and gets in touch or downloads the résumé.

## Positioning

**Copy + systems.** Morgan writes copy that makes people feel understood and builds the systems that get it to the right person. Most email marketers can either write or run the stack, and most enablement people come from either sales or content. Morgan does both. Three tracks came together at Treering Yearbooks: journalism and writing (KU Journalism, Callahan Creek, VML), visual design (Element 8 / Strategy LLC), and sales and outreach (Inside Sales Team, then Treering). Every surface should support both halves of the claim. Neither half is filler for the other.

## Operating Context

- **Routes:** `/` is the full-screen ink-film opening. `/home/` is the portfolio, starting with the desk hero. `/project/` and `/project/<slug>/` hold the case studies. `/resume/` is the print-friendly résumé.
- **Role picker:** filters work, archive, career, and tools by track (`general`, `sales-ops`, `marketing`, `creative`, `admin`) and keeps the choice in `?role=`. A shared link can therefore show a hiring manager only the work for their track.
- **Résumé export:** visitors and Morgan export the PDF from `/resume/` using the browser's Print / Save as PDF.
- **Content sources:** `src/data/` (home, career, tools, projects) and `src/data/case-studies.ts`. TinaCMS is wired in for editing but isn't a binding constraint.
- **Hosting:** Vercel, with Vercel Analytics and Speed Insights.

## Capabilities and Constraints

- **Binding:** The ink opening at `/` and the desk hero at `/home/` stay. They are committed parts of the site's identity.
- **Binding:** `/resume/` must print cleanly to PDF.
- **Binding:** All four role tracks get equal treatment, Branding & Creative included. Design is a real track, not just supporting evidence.
- **Claims follow the career knowledge base.** The source of truth is `/Users/morganescott/resume-builder/profiles/morgan/knowledge_base/`, specifically `verified-claims.csv`, `verified_metrics.json`, and the `claims_ledger` in `profile.md`. Don't add metrics, tools, or outcomes the knowledge base doesn't support.
- **Banned topics (never claimed):** renewals or renewal management, customer health scores, expansion or upsell revenue, and hands-on use of Iterable or Asana.
- **Framing rules from the ledger:**
  - **Sourced revenue:** state it as "$1.5M+", a floor. $874,622.63 is a known-partial figure, not the all-time total.
  - **The $3M+ figure:** it's the estimated value of stale accounts surfaced by a Salesforce audit. It's potential value, never revenue earned or pipeline generated.
  - **Treering:** the work was almost entirely pre-sale. Post-sale outreach (win-back, referrals, former customers) is framed as special projects.
  - **Managing a team:** the 12-person SDR team at Inside Sales Team and coaching at Treering may appear, but the overall story stays individual contributor.
- **Confidentiality:** The Mercor project uses an unnamed frontier AI model under NDA, so never name it. The 2024–25 career gap is never mentioned on the site.

## Brand Commitments

- **Name:** Morgan Escott. Pronouns are she/her.
- **Voice:** first person, warm, plain, and specific. Respect the reader's time. Lead with the audience, not the institution. These lines from Morgan's own writing set the register:
  - "Journalism taught me to respect the reader's time — marketing taught me to earn it."
  - "I love building systems that work quietly in the background — so people don't have to."
  - "I've worn a lot of hats, but the common thread is clarity and connection."
- **Case-study pattern:** each one starts with a question about the audience and what they needed next. Most open with a human situation before any metric.
- **Banned phrases:** "resonates deeply", "self-taught", "carried a bag", and stock clichés like "results-driven professional".
- **Fixed assets:** the ink footage (a web-sized version of a Pixabay clip), the desk photograph and its foreground layer, the keyboard, the texture, and two featured-work illustrations from Morgan's Wix portfolios.

## Evidence on Hand

- **Case studies:** ten in `src/data/case-studies.ts`. They cover school outreach systems, time-specific follow-up, contract objections, district/PTA targeting, sample follow-up, and agency work: CommunityAmerica, Hill's, Carlson Hotels, Humane Society of Greater Kansas City, and Waste Management.
- **Verified metrics:**
  - PTA Council: 74% open, 22% reply, 0 opt-outs.
  - Private School / Title 1: 95% open, 54% reply. These come from a small set (43 prospects), and reps may have added non-niche prospects.
  - January 2022 suite: 63% average open across 3,337 prospects.
  - In-contract nurture: 34% reply.
  - Hot Zone Spring first touch: 85% open, 39% reply.
  - Volume: 129 Outreach sequences organized and a 14-category QA checklist.
  - Revenue: first outbound hire to pass $1M+ in sourced revenue, and Year 1 target beaten by 17%.
  - Recognition: Top Seller of the hiring class at Inside Sales Team.
- **Live artifact:** the SDR process map at https://escottmorgan.wixsite.com/processmap.
- **Testimonials:** four LinkedIn recommendations (Ray Mina, Ed Roche, Jason Wilson, Justin Lee) and four recommendation letters (Ferry Keizer, Jaime Goddard, Jason Jaworski, Robin Rowland). They're in `src/components/testimonials.astro`, and dated originals are in the knowledge base.
- **Credentials:**
  - BS, Journalism + Strategic Communication, University of Kansas.
  - AA, Journalism, Kansas City Kansas Community College.
  - HubSpot Email Marketing Software certification (2026).
  - Vidyard Video for Sales certification (2021).
- **Imagery:** the profile photo (`public/morgan-profile.webp`) and the desk/ink media in `public/neon/`.
- **Design work samples** (inventoried in `.impeccable/work-inventory.md`): employer work from Element 8 / Strategy LLC (the Strategy brand system, client logos, collateral), Unisource, USitek (Bak USA signage), Callahan Creek and the Lied Center, plus freelance spec and design-contest entries. Morgan confirmed (2026-12-01) that all of it, client names and logos included, is cleared to show; it has appeared in her past portfolios. Label the freelance pieces as spec or contest work, never as paid client engagements. Exclude anything carrying a stock watermark (the Rover banners and the "hb" birthday cards).
- **Copy archive:** `~/Downloads/PreviousPortfolios/Morgan Escott Portfolio Copy Archive.md` holds the full text of the earlier copyfol.io site and its ten case studies, including the email copy with its merge-field and conditional logic.
- **Absent, so don't fabricate:**
  - Most of the sales and lifecycle case studies have no screenshots of the live work; their evidence is the copy itself.
  - The `public/blog-placeholder-*` and `placeholder.jpeg` files are starter leftovers, not evidence.
  - There is no Salesforce certification.

## Product Principles

1. **Proof over adjectives.** Every claim on the site traces to a verified source. A specific number with honest framing beats a bigger one that's vague.
2. **Both halves, every time.** Copy and systems support each other on every surface. Neither is the side note.
3. **Every track is first-class.** A hiring manager on any of the four tracks should find a relevant path through the work without feeling sent to the leftovers.
4. **Write like Morgan.** The site is a writing sample, so the copy follows the voice above.
5. **The résumé is a deliverable.** `/resume/` ends up in an applicant tracking system and on a hiring manager's desk, so its print output matters as much as the screen version.

## Accessibility & Inclusion

No formal standard was confirmed. The site already has a skip link and `prefers-reduced-motion` alternatives for the ink film, the marquee, and the motion controls. Future work keeps these in place.
