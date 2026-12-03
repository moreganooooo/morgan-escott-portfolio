"""Step 3 + Step 4 work objects for the /home/ sequence.

Every pixel comes from Morgan's own files: the Strategy portfolio scans and the Presentation
Sampler PDF. Operations are crop, Lanczos resize, rotation, an alpha matte derived from the scan
itself (tees on white), and baked cast/contact shadows in the same light as strategy-plate.png.
No image generation. Provenance is written into each PNG's tEXt chunk and assets/PROVENANCE.md.

Run with a Python that has Pillow, numpy and PyMuPDF:
  ~/resume-builder/.venv/bin/python -I .impeccable/scripts/compose_step_objects.py
"""
import numpy as np
import pymupdf
from PIL import Image, ImageChops, ImageFilter, PngImagePlugin

KB = "/Users/morganescott/resume-builder/profiles/morgan/knowledge_base/Portfolio Items 2025/"
STRAT = KB + "Strategy/"
SAMPLER = KB + "Slide Decks/MorganEscott_PresentationSampler.pdf"
OUT = "assets/plates/"


def smooth_rotate(im, angle, ss=4):
    """Rotate with anti-aliased edges: premultiplied alpha (no dark or light fringe from the
    transparent fill), a transparent margin so the edge has room to blend, and 4x supersampling."""
    w, h = im.size
    padded = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
    padded.paste(im, (4, 4))
    big = padded.convert("RGBa").resize((padded.width * ss, padded.height * ss), Image.NEAREST)
    big = big.rotate(angle, resample=Image.BICUBIC, expand=True)
    small = big.resize((round(big.width / ss), round(big.height / ss)), Image.BOX)
    out = small.convert("RGBA")
    return out.crop(out.getbbox())


def shadowed(layers, pad=150):
    """layers: list of (RGBA image, x, y, angle). Returns one RGBA canvas with shadows baked."""
    placed = []
    for im, x, y, angle in layers:
        rot = smooth_rotate(im, angle)
        placed.append((rot, x - rot.width // 2, y - rot.height // 2))
    minx = min(px for _, px, _ in placed) - pad
    miny = min(py for _, _, py in placed) - pad
    maxx = max(px + r.width for r, px, _ in placed) + pad
    maxy = max(py + r.height for r, _, py in placed) + pad + 60
    canvas = Image.new("RGBA", (maxx - minx, maxy - miny), (0, 0, 0, 0))
    for rot, px, py in placed:
        ox, oy = px - minx, py - miny
        a = rot.split()[3]
        # soft cast shadow falling down-left, light from upper right (matches strategy-plate.png)
        base = Image.new("L", canvas.size, 0)
        base.paste(a, (ox - 30, oy + 58))
        far = base.filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * 0.9))
        sh = Image.new("RGBA", canvas.size, (18, 2, 20, 255))
        sh.putalpha(far)
        canvas.alpha_composite(sh)
        near = Image.new("L", canvas.size, 0)
        near.paste(a, (ox - 4, oy + 7))
        near = near.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.55))
        sh2 = Image.new("RGBA", canvas.size, (12, 0, 14, 255))
        sh2.putalpha(near)
        canvas.alpha_composite(sh2)
        canvas.alpha_composite(rot, (ox, oy))
    return canvas.crop(canvas.getbbox())


INSET = 2  # scan px trimmed from every side: the outermost row is a half-white blend with the scanner bed


def scan_crop(file, box, scale):
    x0, y0, x1, y1 = box
    im = Image.open(STRAT + file).convert("RGB").crop((x0 + INSET, y0 + INSET, x1 - INSET, y1 - INSET))
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(1.2, 40, 2)).convert("RGBA")


def tee(box, scale):
    """Cut a black tee off the white scan sheet. The sheet is the near-white, unsaturated pixels
    (min channel high), so the yellow and cyan print stays opaque; the matte is choked 1 scan px
    and rim pixels take the garment's own dark edge colour, so no white halo survives the resize."""
    im = Image.open(STRAT + "PORTFOLIO_Strategy_Tshirts.jpg").convert("RGB").crop(box)
    lo = np.asarray(im).min(axis=2)
    soft = Image.fromarray((np.clip((235 - lo.astype(float)) / 65, 0, 1) * 255).astype(np.uint8), "L")
    garment = soft.filter(ImageFilter.MinFilter(3))  # choke 1 px off the scan rim, edges stay anti-aliased
    rim = ImageChops.subtract(garment.filter(ImageFilter.MaxFilter(5)), garment.filter(ImageFilter.MinFilter(5))).point(lambda v: 255 if v > 8 else 0)
    dark = im.filter(ImageFilter.MinFilter(5))  # nearest garment colour for rim pixels
    rgb = Image.composite(dark, im, rim)
    size = (round(im.width * scale), round(im.height * scale))
    out = rgb.resize(size, Image.LANCZOS).convert("RGBA")
    out.putalpha(garment.resize(size, Image.LANCZOS))
    return out.crop(out.getbbox())


def save(img, name, source):
    meta = PngImagePlugin.PngInfo()
    meta.add_text("Source", source)
    meta.add_text("Provenance", "Morgan Escott's own work; crop, Lanczos resize, rotation, scan-derived matte and baked shadows only. No image generation.")
    img.save(OUT + name, pnginfo=meta, optimize=True)
    print(name, img.size)


S = 2  # canvas px per scan px, so CSS size == scan size at 2x density

# Step 3: mood board, thank-you cards, branded tees
mood = scan_crop("PORTFOLIO_Strategy_MoodBoard.jpg", (18, 19, 581, 383), S)
save(shadowed([(mood, 0, 0, -2.5)]), "strategy-moodboard.png", "PORTFOLIO_Strategy_MoodBoard.jpg (top board)")

ty_front = scan_crop("PORTFOLIO_Strategy_ThankYouCards.jpg", (26, 51, 289, 235), S)
ty_grow = scan_crop("PORTFOLIO_Strategy_ThankYouCards.jpg", (314, 246, 577, 430), S)
ty_back = scan_crop("PORTFOLIO_Strategy_ThankYouCards.jpg", (26, 480, 289, 664), S)
save(shadowed([(ty_back, 120, -40, 8), (ty_front, -150, 150, -9), (ty_grow, 260, 250, 4)]),
     "strategy-thankyous.png", "PORTFOLIO_Strategy_ThankYouCards.jpg (two fronts, one back)")

tee_front = tee((40, 380, 268, 680), S)
tee_back = tee((338, 380, 566, 680), S)
save(shadowed([(tee_back, 330, 40, 7), (tee_front, 0, 0, -5)]),
     "strategy-tees.png", "PORTFOLIO_Strategy_Tshirts.jpg (striped tee, front and back)")

# Step 4: Gwinnett PTA Council pitch and the PTA Council outreach training deck
doc = pymupdf.open(SAMPLER)


def slide(n, w=1120):
    pix = doc[n - 1].get_pixmap(matrix=pymupdf.Matrix(w / doc[n - 1].rect.width, w / doc[n - 1].rect.width))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return im.convert("RGBA")


save(shadowed([(slide(41), 0, 0, -5), (slide(4), 640, -60, 5), (slide(5), 330, 330, -2)]),
     "pta-decks.png", "MorganEscott_PresentationSampler.pdf slides 4, 5 (Gwinnett PTA Council pitch, Aug 2019) and 41 (PTA Council outreach training deck)")
