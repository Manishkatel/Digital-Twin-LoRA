"""Construction safety slide deck (1920x1080), drawn with PIL so the same code makes the
static slides and the frames of the final video. The narrator video sits in a framed panel
on the right; the current script line is shown as a caption under it."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
FONTS = r"C:\Windows\Fonts"
INK = (30, 35, 41)
MUTED = (96, 104, 112)
PAPER = (244, 241, 234)
YELLOW = (245, 184, 0)
PANEL = (1010, 262, 1010 + 810, 262 + 456)   # video area, 16:9 (810x456)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


F_TITLE = font("bahnschrift.ttf", 78)
F_KICK = font("seguisb.ttf", 26)
F_BUL = font("segoeui.ttf", 40)
F_BUL_B = font("seguisb.ttf", 40)
F_CAP = font("segoeui.ttf", 30)
F_SMALL = font("segoeui.ttf", 24)
F_EMOJI = font("seguiemj.ttf", 109)   # color emoji font renders at bitmap size 109

SLIDES = [
    dict(kicker="SAFETY BRIEFING", title="Construction Site\nSafety Basics", icon="\U0001f477",
         bullets=["A short refresher for everyone on site", "Simple habits that prevent most injuries"]),
    dict(kicker="01  PERSONAL PROTECTIVE EQUIPMENT", title="Gear Up Every Time", icon="\U0001f9ba",
         bullets=["Hard hat, safety boots, hi-vis vest", "Safety glasses when cutting or grinding", "Gloves when handling materials"]),
    dict(kicker="02  WORKING AT HEIGHT", title="Prevent Falls", icon="\U0001faa2",
         bullets=["Falls are the leading cause of serious injury", "Above 6 ft: guardrails or a harness", "Tie off to a rated anchor point"]),
    dict(kicker="03  LADDERS AND SCAFFOLDS", title="Check Before You Climb", icon="\U0001fa9c",
         bullets=["Inspect the ladder before every use", "Keep three points of contact", "Only use scaffolds that are tagged"]),
    dict(kicker="04  TOOLS AND ELECTRICAL", title="Respect the Power", icon="\u26a1",
         bullets=["Check tools and cords for damage", "Never remove a safety guard", "Stay clear of power lines and moving plant"]),
    dict(kicker="05  HOUSEKEEPING AND HAZARDS", title="Keep It Clear, Speak Up", icon="\U0001f6a7",
         bullets=["Keep walkways free of trip hazards", "See a hazard: stop, report, fix", "Never assume someone else will"]),
    dict(kicker="06  WRAP UP", title="Everyone Goes\nHome Safe", icon="\U0001f91d",
         bullets=["Safety is everyone's job", "Look out for yourself and your team", "Questions? Ask your supervisor"]),
]


def hazard_stripe(d, y0, h):
    d.rectangle([0, y0, W, y0 + h], fill=YELLOW)
    step = 46
    for x in range(-h * 2, W + h * 2, step):
        d.polygon([(x, y0 + h), (x + 22, y0 + h), (x + 22 + h, y0), (x + h, y0)], fill=INK)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def base(i):
    s = SLIDES[i]
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    hazard_stripe(d, 0, 22)
    d.rectangle([0, H - 64, W, H], fill=INK)
    d.text((100, H - 48), "Construction Site Safety Basics", font=F_SMALL, fill=(200, 200, 200))
    d.text((W - 100, H - 48), f"{i + 1} / {len(SLIDES)}", font=F_SMALL, fill=(200, 200, 200), anchor="ra")
    # icon tile
    tile = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    ImageDraw.Draw(tile).rounded_rectangle([0, 0, 149, 149], 28, fill=YELLOW)
    em = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    ImageDraw.Draw(em).text((75, 78), s["icon"], font=F_EMOJI, embedded_color=True, anchor="mm")
    em = em.resize((112, 112), Image.LANCZOS)
    tile.alpha_composite(em, (19, 19))
    im.paste(tile, (100, 150), tile)
    d.text((100, 330), s["kicker"], font=F_KICK, fill=(176, 128, 0))
    y = 375
    for ln in s["title"].split("\n"):
        d.text((96, y), ln, font=F_TITLE, fill=INK)
        y += 92
    y += 40
    for b in s["bullets"]:
        lines = wrap(d, b, F_BUL, 800)
        d.rounded_rectangle([102, y + 16, 122, y + 36], 4, fill=YELLOW)
        for ln in lines:
            d.text((150, y), ln, font=F_BUL, fill=INK)
            y += 54
        y += 22
    # video panel frame + shadow
    x0, y0, x1, y1 = PANEL
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 - 6, y0 + 4, x1 + 14, y1 + 24], 30, fill=(0, 0, 0, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], 28, fill=YELLOW)
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=(52, 58, 66))
    d.text((x0 + 4, y1 + 26), "NARRATOR", font=F_KICK, fill=(176, 128, 0))
    return im


_mask = None


def compose(slide_img, frame=None, caption=None):
    """slide_img: PIL base slide. frame: PIL RGB narrator frame (any size, cropped to 16:9)."""
    global _mask
    im = slide_img.copy()
    x0, y0, x1, y1 = PANEL
    pw, ph = x1 - x0, y1 - y0
    if frame is not None:
        fw, fh = frame.size
        tw = fh * pw / ph
        if fw > tw:
            frame = frame.crop((int((fw - tw) / 2), 0, int((fw + tw) / 2), fh))
        frame = frame.resize((pw, ph), Image.LANCZOS)
        if _mask is None:
            _mask = Image.new("L", (pw, ph), 0)
            ImageDraw.Draw(_mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 22, fill=255)
        im.paste(frame, (x0, y0), _mask)
    if caption:
        d = ImageDraw.Draw(im)
        lines = wrap(d, caption, F_CAP, pw - 20)
        y = y1 + 70
        for ln in lines:
            d.text((x0 + 4, y), ln, font=F_CAP, fill=MUTED)
            y += 40
    return im


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "slides")
    os.makedirs(out, exist_ok=True)
    pages = []
    for i in range(len(SLIDES)):
        im = base(i)
        im.save(os.path.join(out, f"slide_{i + 1:02d}.png"))
        pages.append(im)
    pages[0].save(os.path.join(out, "construction_safety_slides.pdf"), save_all=True, append_images=pages[1:], resolution=144)
    print("ok", out)
