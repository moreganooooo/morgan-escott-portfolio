"""Per-track résumé PDFs for the site, from the reviewed benchmark gold résumés in resume-builder.

Source: ~/resume-builder/data/morgan/benchmark/gold/<job>/ (revised versions of the Oct 11-18
handcrafted experiment, output/morgan/experiment_handcrafted/). Body text is kept as written.
Web edits only:
  - Mercor updated for project 2 (Nov 2026 - present, ongoing contract; cv.md and
    user-background-guide.md), and the Sales Ops version gets back the bullet that introduces the challenge
  - tagline and the summary's opening noun phrase retitled from the job posting to the track
  - "carried a bag" removed (banned phrase in profile.yml)
  - the posting-specific "Why <Company>?" section removed
  - the Career Note removed (the site never mentions the 2024-25 gap)
Renders with resume-builder's own scripts/generate-pdf.mjs so layout and fonts match its output.

Run from the portfolio root:  python3 .impeccable/scripts/build_track_resumes.py
"""
import glob
import os
import re
import shutil
import subprocess
import tempfile

RB = os.path.expanduser("~/resume-builder")
GOLD = f"{RB}/data/morgan/benchmark/gold"
FONTS = f"{RB}/output/morgan/experiment_handcrafted/fonts"
OUT = "public/resume"

TRACKS = {
    "sales-ops": {
        "src": "tailscale",
        "tagline": "SALES OPS &amp; ENABLEMENT",
        "tagline2": "ONBOARDING, TRAINING &amp; CRM",
        "lead_from": "Enablement Program Specialist who builds onboarding and training programs",
        "lead_to": "Sales operations and enablement specialist who builds the onboarding, training and processes",
        "extra": [("I&#x27;ve carried a bag, so I know", "I started as a rep myself, so I know")],
    },
    "marketing": {
        "src": "twinkl",
        "tagline": "LIFECYCLE &amp; CAMPAIGN MARKETING",
        "tagline2": "SCHOOL &amp; PARENT JOURNEYS",
        "lead_from": "Campaign Marketing Manager who turns busy parents and educators into engaged, loyal customers through lifecycle email, segmentation and testing.",
        "lead_to": "Lifecycle and campaign marketer who turns busy parents and educators into engaged, loyal customers through email, segmentation and testing.",
        "extra": [],
    },
    "creative": {
        "src": "viv",
        "tagline": "COPYWRITER &amp; CONTENT STRATEGIST",
        "tagline2": "BRAND &amp; STORYTELLING",
        "lead_from": None,
        "lead_to": None,
        "extra": [],
    },
    "admin": {
        "src": "summit",
        "tagline": "ADMINISTRATIVE &amp; OPERATIONS SUPPORT",
        "tagline2": "RECORDS &amp; DATA",
        "lead_from": "Clerical Team Member who keeps",
        "lead_to": "Administrative professional who keeps",
        "extra": [],
    },
}


def must_sub(pattern, repl, s, flags=re.S):
    out, n = re.subn(pattern, repl, s, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"pattern not found: {pattern[:80]}")
    return out


def must_replace(old, new, s):
    if old not in s:
        raise SystemExit(f"text not found: {old[:80]}")
    return s.replace(old, new, 1)


# Mercor project 2 (cv.md: "Record narrated screen workflows..."), rewritten without the pronoun
# because bullets carry no pronouns. Present tense: the contract is ongoing.
MERCOR_NOW = ("Record narrated screen workflows of real sales and marketing work, explaining what each step "
              "does, where it happens and why, to train AI models on real-world digital work")
INTRO_SRC = "twinkl"  # its Mercor list opens with the bullet that sets up the challenge


def mercor_block(s):
    i = s.index("Mercor (~")
    meta_start = s.rfind('<div class="job-meta">', 0, i)
    ul_end = s.index("</ul>", i) + len("</ul>")
    return meta_start, ul_end


def mercor(s, track):
    a, b = mercor_block(s)
    block = s[a:b]
    block = must_sub(r"Short-Term Contract", "Ongoing Contract", block)
    block = must_sub(r"08/2025 – 08/2025", "08/2025, 11/2026 – Present", block)
    first_li = block.index("<li>")
    add = f"<li>{MERCOR_NOW}</li>"
    if track == "sales-ops":
        src = open(glob.glob(f"{GOLD}/{INTRO_SRC}/*.html")[0], encoding="utf-8").read()
        sa, sb = mercor_block(src)
        intro = re.search(r"<li>Designed .*?</li>", src[sa:sb]).group(0)
        add += intro
    block = block[:first_li] + add + block[first_li:]
    return s[:a] + block + s[b:]


os.makedirs(OUT, exist_ok=True)
for track, t in TRACKS.items():
    src = glob.glob(f"{GOLD}/{t['src']}/*.html")[0]
    s = open(src, encoding="utf-8").read()
    s = must_sub(r'<div class="header-tagline">.*?</div>',
                 f'<div class="header-tagline">{t["tagline"]} <span class="tagline-sep">|</span> {t["tagline2"]}</div>', s)
    s = mercor(s, track)
    if t["lead_from"]:
        s = must_replace(t["lead_from"], t["lead_to"], s)
    for old, new in t["extra"]:
        s = must_replace(old, new, s)
    s = must_sub(r'<div class="career-note">.*?</div>', "", s)
    s = must_sub(r'<div class="section[^"]*"><div class="section-title">Why [^<]*\?</div><div class="why-text">.*?</div></div>', "", s)
    for banned in ("carried a bag", "Career Note", "Why "):
        if banned in re.sub(r"<style.*?</style>", "", s, flags=re.S):
            raise SystemExit(f"{track}: '{banned}' still present")

    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(FONTS, f"{tmp}/fonts")
        html = f"{tmp}/resume.html"
        open(html, "w", encoding="utf-8").write(s)
        pdf = os.path.abspath(f"{OUT}/morgan-escott-resume-{track}.pdf")
        subprocess.run(["node", "scripts/generate-pdf.mjs", html, pdf, "--format=letter"], cwd=RB, check=True,
                       stdout=subprocess.DEVNULL)
    print(track, "<-", os.path.relpath(src, RB))
