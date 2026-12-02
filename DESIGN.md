---
name: Morgan Escott Portfolio
description: A lamp-lit creative desk at night, set in plum, marigold and raspberry on warm paper.
colors:
  midnight-plum: "#5e1b5a"
  deep-ink: "#371332"
  marigold: "#f0b505"
  raspberry-rose: "#d1296d"
  blush-paper: "#fff3ec"
  tangerine: "#f67c09"
  amber-glow: "#fb9600"
  neon-pink: "#ff79b7"
  berry: "#842153"
  rose-mist: "#f6e4e7"
  petal: "#fae1e6"
  wheat: "#f7dfb5"
  apricot: "#ffca79"
  highlighter: "#fdff00"
  plum-rule: "#5e1b5a38"
typography:
  display:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(3.1rem, 6.2vw, 6rem)"
    fontWeight: 550
    lineHeight: 1.02
    letterSpacing: "-0.038em"
  display-hero:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(2.7rem, 7.2vw, 8rem)"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "0em"
  display-sign-off:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(4rem, 10vw, 10rem)"
    fontWeight: 550
    lineHeight: 1.02
    letterSpacing: "-0.038em"
  headline:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(2.5rem, 5.5vw, 5rem)"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "-0.065em"
  title:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(1.65rem, 2.9vw, 3rem)"
    fontWeight: 550
    lineHeight: 1.15
    letterSpacing: "-0.022em"
  metric:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "clamp(2.3rem, 4.1vw, 4.2rem)"
    fontWeight: 550
    lineHeight: 1.08
    letterSpacing: "-0.04em"
  body:
    fontFamily: "'Inter Variable', Arial, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "'Space Grotesk Variable', Arial, sans-serif"
    fontSize: "0.79rem"
    fontWeight: 650
    letterSpacing: "0.085em"
rounded:
  sm: "0.85rem"
  md: "1rem"
  lg: "1.25rem"
  xl: "1.5rem"
  pill: "2rem"
  full: "999px"
spacing:
  gutter: "5vw"
  container: "78rem"
  reading: "68ch"
  header: "4.6rem"
  band: "clamp(3.5rem, 7.5vw, 8rem)"
  card: "clamp(1.4rem, 3vw, 2.8rem)"
components:
  button-primary:
    backgroundColor: "{colors.tangerine}"
    textColor: "{colors.blush-paper}"
    rounded: "{rounded.pill}"
    padding: "0.65rem 1.2rem"
  button-plum:
    backgroundColor: "{colors.midnight-plum}"
    textColor: "{colors.blush-paper}"
    rounded: "{rounded.pill}"
    padding: "0.65rem 1.2rem"
  button-marigold:
    backgroundColor: "{colors.marigold}"
    textColor: "{colors.deep-ink}"
    rounded: "{rounded.pill}"
    padding: "0.65rem 1.2rem"
  nav-link:
    textColor: "{colors.amber-glow}"
    padding: "0.5rem 0"
  nav-link-current:
    textColor: "{colors.blush-paper}"
  nav-contact:
    textColor: "{colors.amber-glow}"
    rounded: "{rounded.pill}"
    padding: "0.3em 0.9em"
  tag:
    textColor: "{colors.deep-ink}"
    rounded: "{rounded.md}"
    padding: "0.2rem 0.65rem"
  work-card:
    backgroundColor: "{colors.petal}"
    rounded: "{rounded.lg}"
  work-card-alt:
    backgroundColor: "{colors.wheat}"
    rounded: "{rounded.lg}"
  archive-card:
    backgroundColor: "{colors.blush-paper}"
    rounded: "{rounded.md}"
    padding: "1.35rem"
  role-match-badge:
    backgroundColor: "{colors.raspberry-rose}"
    textColor: "{colors.blush-paper}"
    rounded: "{rounded.full}"
    padding: "0.22rem 0.6rem"
  case-heading:
    backgroundColor: "{colors.midnight-plum}"
    textColor: "{colors.blush-paper}"
    rounded: "{rounded.xl}"
    padding: "clamp(1.5rem, 5vw, 4rem)"
  role-picker:
    backgroundColor: "{colors.blush-paper}"
    textColor: "{colors.midnight-plum}"
    rounded: "{rounded.xl}"
    padding: "0.5rem 1rem"
---

# Design System: Morgan Escott Portfolio

## Overview

**Creative North Star: "The Neon Desk After Hours"**

The site feels like a creative workspace late in the evening. The lamp is on, the desk glows pink and violet, the work is spread out, and the person who made it is easy to talk to. That warmth is the main thing. Cream paper, first-person copy, a smiling portrait and soft pill-shaped controls make the site approachable before it impresses. Two equal ideas support the North Star. The first is **ink on infrastructure**: expressive color and type sit on tidy rules, grids and visible numbers, the same way Morgan's copy rides on the systems she builds. The second is **the sunset studio palette**: plum dusk, marigold light and raspberry highlights carry the mood from one section to the next.

Mood, in priority order: warm and human first. Bold, saturated color and playful craft share second place. Organized credibility comes third. It's always present in the rules, grids and metrics, but it never sets the tone. Density is generous. Sections are full-bleed color bands with large display type and plenty of air, and the detail lives in cards, chips and hairline-ruled lists inside them.

The glow comes from photography and film, not from CSS effects. The ink-drop opening and the neon desk photograph supply all of the site's luminous color. The interface around them stays flat, warm and solid.

**Key Characteristics:**
- Full-bleed color bands that change with every section: plum, paper, rose mist, deep ink, rose mist, marigold.
- Space Grotesk display headlines where the second line turns italic raspberry.
- Pill-shaped controls, softly rounded cards, and hairline plum rules.
- Playful details that reward attention: the spinning starburst, the highlighter swipe, the blob-shaped portrait frame, the drifting marquee.
- Metrics set as typography. Numbers carry their own visual weight.
- Every animation has a reduced-motion fallback and a visible pause control.

## Colors

A sunset palette over warm paper: plum and deep ink for night, marigold and tangerine for lamplight, raspberry and neon pink for the glow.

### Primary
- **Midnight Plum** (#5e1b5a): The brand's anchor. It fills the sticky masthead, the About band, the hero track and the case-study heading block. At 22% alpha it also forms the hairline rules (`plum-rule`). Wherever the page needs to say "this is Morgan's space", it's plum.

### Secondary
- **Marigold** (#f0b505): Lamplight. It fills the closing contact band and the opening intro behind the ink film, and it's the background of the default button. It's a destination color, used where the page wraps up or makes an ask.

### Tertiary
- **Raspberry Rose** (#d1296d): The highlight. It's the italic second line of section headlines, the period after "Experience." and "Let's talk.", the role-match border and badge, and the enter arrow on the opening. Small amounts, high contrast.

### Neutral
- **Blush Paper** (#fff3ec): The default page background and the text color on plum and ink bands. It's warm, never white.
- **Deep Ink** (#371332): Body text on light surfaces and the background of the Tools band. It's the darkest value in the system, and it's a plum, not a black.
- **Rose Mist** (#f6e4e7): Background for the Experience and Testimonials bands, a quiet pink step down from Blush Paper.
- **Petal** (#fae1e6) and **Wheat** (#f7dfb5): Featured work cards alternate between these two, and case-study highlight chips use Petal.
- **Plum Rule** (#5e1b5a38): Hairline borders, dividers, and the outlines of cards and chips on light bands.

### Accent supporting cast
- **Tangerine** (#f67c09): The starburst, tool icons, the portrait ring, and the start of the hero button gradient.
- **Amber Glow** (#fb9600): Nav links on plum and the drifting hero headline over the desk photo.
- **Neon Pink** (#ff79b7): Kicker labels on plum surfaces and the role-match border on tool chips.
- **Berry** (#842153): Link labels and kickers on light surfaces ("Read case study →", the back links).
- **Apricot** (#ffca79): Metric figures on dark metric covers and inline links on the About band.
- **Highlighter** (#fdff00): Used only for the marker swipe under "build" on the opening screen.

### Named Rules
**The Band Rhythm Rule.** Each top-level section gets its own full-bleed band, and two adjacent sections never share a background. The home page runs plum, then paper, rose mist, deep ink, rose mist, and closes on marigold. A new section picks the color that keeps that alternation going.

**The Glow Is Photographed Rule.** Neon light comes from the ink film and the desk photo. Don't recreate it in CSS with outer glows, neon text-shadows or glassmorphism over flat color. The only translucent blurred surface is the hero spotlight, and it sits over the photograph.

**The Gradient Budget Rule.** Gradients appear in exactly two places: the two hero buttons (tangerine to raspberry, and plum to magenta) and the dark metric covers. Everything else is flat color.

## Typography

**Display Font:** Space Grotesk Variable (with Arial, sans-serif)
**Body Font:** Inter Variable (with Arial, sans-serif)

**Character:** Space Grotesk brings the personality, with quirky terminals, tight negative tracking and confident mid-weights. Inter stays out of the way and reads well at length. The display face covers headlines, kickers, buttons, chips and metrics. Inter covers everything you read in sentences.

### Hierarchy
- **Display** (550, clamp(3.1rem, 6.2vw, 6rem), 1.02): Section headlines ("Copy with heart.", "Experience."). Tracking is tight at -0.038em.
- **Display Hero** (400 italic, clamp(2.7rem, 7.2vw, 8rem), 1.1): The drifting areas-of-work line over the desk photo, in Amber Glow with a soft plum text-shadow so it reads over the image.
- **Display Sign-off** (550, clamp(4rem, 10vw, 10rem)): The closing "Let's talk." line, the largest type on the page.
- **Headline** (600, clamp(2.5rem, 5.5vw, 5rem), 1.0, -0.065em): Case-study and résumé titles.
- **Title** (550, clamp(1.65rem, 2.9vw, 3rem), 1.15): Work-card titles, company names in Experience, and tool-group names.
- **Metric** (550, clamp(2.3rem, 4.1vw, 4.2rem), 1.08, -0.04em): The four results figures on the About band, in Apricot over plum.
- **Body** (400, 1rem, 1.65): All running text. Case-study copy is capped at 68ch, and intros at 40–50rem.
- **Label** (650, 0.79rem, 0.085em, uppercase): Kickers above every headline and card title ("SELECTED PROJECTS & WRITING"). The role-match badge and testimonial labels use the same style at 0.68–0.72rem.

### Named Rules
**The Second Line Turns Rose Rule.** A two-part section headline sets its first line upright in the band's text color and its second line in italic Raspberry Rose ("Work with a little / *something behind it.*"). A one-word headline gets a raspberry period instead ("Experience.", "Let's talk.").

**The Kicker Rule.** Every section headline and card title has an uppercase Label kicker above it. On plum surfaces the kicker is Neon Pink, and on light surfaces it's Berry or Deep Ink.

## Layout

The page is one centered column, `min(100% - 10vw, 78rem)` wide, with a 5vw gutter on each side. Bands pad vertically with `clamp(3.5rem, 7.5vw, 8rem)`. The masthead is sticky at 4.6rem (3.8rem on small screens), and every section has a matching scroll margin so anchored jumps clear it.

Inside the column, content falls into a few repeating grids:
- **Two-up feature cards** for selected work.
- **Three-up archive cards**, dropping to two below 900px.
- **A label/content split** (about 1fr : 1.6fr) for Experience entries and tool groups, with a hairline rule between rows.
- **Four-up metrics**, dropping to two below 900px and to stacked rows below 680px.
- **Two-up testimonial cards.**

Case studies narrow to a 52rem column with body copy at 68ch. The résumé uses a 68rem column and has its own print stylesheet: letter size, 0.55in margins and 8.4–9.8pt type, and items never break across pages.

The main breakpoint is 680px, where every grid collapses to one column and the nav scrolls sideways instead of wrapping. A second step at 370px tightens the masthead. In portrait orientation the desk photo shifts its focal point so the keyboard stays in frame.

## Elevation & Depth

The system is flat by default and uses tonal layering. Depth comes from changing band colors, tinted card fills on top of bands, and hairline Plum Rule borders, not from shadows. Shadows appear in only three places, each for a specific reason:

### Shadow Vocabulary
- **Spotlight lift** (`box-shadow: 0 1rem 2.5rem #1e071c55` with `backdrop-filter: blur(10px)`): The hero spotlight card that floats over the desk photograph.
- **Role-match lift** (`box-shadow: 0 .8rem 1.8rem #5e1b5a26`): A work card that matches the selected role. The card also lifts 0.25rem and gets a 3px raspberry border.
- **Hero text halo** (`text-shadow: 0 2px 14px #2b0b29b8`): Keeps the drifting hero headline legible over the photo.

### Named Rules
**The Lift Means Something Rule.** Surfaces are flat at rest. Cards lift (translateY -0.15 to -0.25rem) only on hover or when they match the selected role, so a lift always tells the visitor something.

## Shapes

The shapes are soft and friendly. Everything interactive is a pill: buttons, nav contact, the motion toggle, the role picker and every chip (2rem, or 999px for small badges). Containers get gentle, generous corners: 1.25rem for work and testimonial cards, 1.5rem for the case-study heading, 1rem for archive cards, and 0.85rem for highlight chips. Borders are 1px Plum Rule hairlines on light bands and 1px translucent white on dark ones.

**The Portrait Exception.** The profile photo is the one deliberately odd shape. It has three round corners and one nearly square corner (`border-radius: 50% 50% .25rem 50%`), with a thick 0.55rem Tangerine ring. It's a signature shape. Don't reuse it for other images.

## Components

### Buttons
Soft, confident pills in display type.
- **Shape:** Full pill (2rem radius), 0.65rem × 1.2rem padding, weight 550.
- **Primary (hero):** A tangerine-to-raspberry gradient (145deg, #f67c09 → #c12a70 at 68%) with white text and a trailing icon whose SVG path changes shape on hover.
- **Plum (hero secondary):** A plum-to-magenta gradient (145deg, #5e1b5a → #ac1c6b) with white text.
- **Marigold (default):** Flat Marigold with Deep Ink text, used for the résumé's Print / Save as PDF button.
- **Hover / Focus:** Focus shows a 3px currentColor outline offset by 4px. Hero button icons morph on hover.

### Chips / Tags
- **Style:** A transparent pill with a 1px Plum Rule border and 0.77rem text. On the dark Tools band, chips get a translucent white border and fill plus a Tangerine icon.
- **State:** When a role is selected, matching tool chips switch to a Neon Pink border with a translucent raspberry fill, and the rest fade to 64% opacity.

### Cards / Containers
- **Work card:** Petal or Wheat fill (alternating), 1.25rem radius, 1px Plum Rule border. A cover image or metric cover sits on top, and the copy is padded `clamp(1.4rem, 3vw, 2.8rem)`. Hover lifts the card and underlines its title.
- **Metric cover:** For work with no photography, the cover is typography. The figure is set in Apricot display type over a Deep Ink-to-Plum gradient with a soft raspberry or tangerine radial glow in one corner.
- **Archive card:** Lighter paper fill (#fff9f5), 1rem radius. On hover it lifts and the border turns raspberry.
- **Testimonial card:** Translucent Blush Paper on Rose Mist, 1.25rem radius, at least 15rem tall, with the attribution pinned to the bottom.
- **Case heading:** A solid Midnight Plum block, 1.5rem radius, with a Neon Pink kicker and a paper-colored Headline.

### Inputs / Fields
- **Role picker:** The site's only form control. It's a pill-shaped select with a Plum Rule border, Blush Paper fill, and Midnight Plum text in the display face, with a small "Highlight by role" label above it.

### Navigation
- **Masthead:** A sticky Midnight Plum bar with a faint pink bottom rule. The wordmark is a raspberry-red uppercase "MORGAN ESCOTT" set at -0.06em with a spinning Tangerine starburst.
- **Links:** Amber Glow, 0.95rem. Hover and the current section get an underline (offset 0.24em). The current section's link also turns Blush Paper.
- **Contact:** "Let's talk ↗" is an outlined Amber Glow pill at the end of the nav.
- **Mobile:** At 680px and below, the nav keeps every link and scrolls sideways with the scrollbar hidden.

### Role Match (signature)
Choosing a track in the role picker re-weights the whole page without hiding anything. Matching work cards get a 3px raspberry border, a lift, a slight saturation boost and a "ROLE MATCH" pill badge. Non-matching work cards drop to 78% opacity and slightly desaturate. Career rows and tool chips follow the same pattern, so a hiring manager sees their track light up across every section.

### Motion
Motion is playful but always optional:
- **Highlighter swipe:** under "build", eased with `cubic-bezier(.74,.22,.26,.96)`.
- **Underline wipe:** under "beautiful", eased the same way.
- **Hero headline drift:** 84s per loop.
- **Marquee drift:** 30s per loop.
- **Starburst spin:** 7s per turn.
- **Scroll-driven entrances:** for the quote, the About headline and the metrics.

Every animation is wrapped in `prefers-reduced-motion: no-preference`. Visitors who prefer reduced motion get static versions with the motion controls hidden, and everyone else gets a visible Pause Animation control. Off-screen animations pause automatically.

## Do's and Don'ts

### Do:
- **Do** give each new top-level section its own full-bleed band, chosen to keep the plum / paper / rose mist / ink / marigold alternation going.
- **Do** set two-part section headlines with the second line in italic Raspberry Rose (#d1296d), and end one-word headlines with a raspberry period.
- **Do** put an uppercase Label kicker (0.79rem, 650, 0.085em) above every section headline and card title.
- **Do** make every interactive control a pill (2rem radius) and every content container a soft rounded card (1–1.5rem).
- **Do** use a typographic metric cover (Apricot figure on the Deep Ink-to-Plum gradient) when a piece of work has no real imagery.
- **Do** wrap every animation in `prefers-reduced-motion: no-preference` and give continuous motion a visible pause control.
- **Do** keep the résumé's print stylesheet working: letter size, 0.55in margins, and no item split across pages.

### Don't:
- **Don't** recreate the neon glow in CSS (outer glows, neon text-shadows, glassmorphism). The light comes from the ink film and the desk photograph.
- **Don't** add gradients beyond the two hero buttons and the metric covers.
- **Don't** use pure white (#ffffff) or pure black (#000000) as a surface. Paper is Blush Paper (#fff3ec), and the darkest surface is Deep Ink (#371332).
- **Don't** add shadows to cards at rest. Lift is only for hover and role matches.
- **Don't** reuse the portrait's blob shape or its Tangerine ring for other images.
- **Don't** use stock photography or the starter `blog-placeholder-*` images as work covers.
- **Don't** let the organized side of the system (grids, rules, metrics) set the tone. It supports the warmth and color; it never replaces them.
