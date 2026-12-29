#!/usr/bin/env python3
"""@ck.builds.ai LIGHT premium detailed-news story template (1080x1920).

Design: design-spec.md v3. Paper #F7F5F0, ink #141414, accent #FF5C28.
Layout: kicker -> huge headline -> KYA HUA (3 bullets) ->
TUMHARE LIYE MATLAB card -> poll pills -> source footer.

Usage:
  python3 build_story.py --kicker "OPENAI · VOICE AI" \
    --headline "ChatGPT ab dekh sakta hai" --accent-word dekh \
    --bullets "b1|b2|b3" --matlab "1-2 line takeaway" \
    --prompt "Camera dikhaoge?" --options "Haan,Nahi" \
    --source "Source: OpenAI / MacRumors · 18 Dec 2026" --out story.jpg
Legacy --body still works (single paragraph instead of bullets+matlab).
"""
import argparse, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, MARGIN = 1080, 1920, 96
PAPER, INK, ACCENT, MUTED = (247, 245, 240), (20, 20, 20), (255, 92, 40), (138, 133, 124)
CARD = (252, 238, 230)          # soft accent tint for matlab card
FD = "/usr/share/fonts/truetype/noto/"
FONTS = {
    "bold": FD + "NotoSansDisplay-Bold.ttf",
    "semibold": FD + "NotoSans-SemiBold.ttf",
    "medium": FD + "NotoSans-Medium.ttf",
    "regular": FD + "NotoSans-Regular.ttf",
}

def font(kind, size):
    return ImageFont.truetype(FONTS[kind], size)

def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def spaced(draw, xy, text, fnt, fill, tracking=5):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x

def section_label(d, y, text):
    d.rectangle([MARGIN, y + 4, MARGIN + 34, y + 10], fill=ACCENT)
    spaced(d, (MARGIN + 52, y - 8), text, font("semibold", 32), MUTED, tracking=4)
    return y + 58

def build(kicker, headline, bullets, matlab, body, prompt, options,
          source, out, accent_word=None, brand="CK.BUILDS.AI · AI NEWS"):
    img = Image.new("RGB", (W, H), PAPER)
    glow = Image.new("RGB", (W, H), PAPER)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W - 620, -420, W + 320, 520], fill=(255, 214, 196))
    img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(180)), 0.55)
    random.seed(7)
    px = img.load()
    for _ in range(26000):
        x, y = random.randrange(W), random.randrange(H)
        r, g, b = px[x, y]
        dd = random.choice((-5, 5))
        px[x, y] = (max(0, min(255, r + dd)), max(0, min(255, g + dd)),
                    max(0, min(255, b + dd)))
    d = ImageDraw.Draw(img)
    cw = W - 2 * MARGIN

    spaced(d, (MARGIN, 168), brand, font("medium", 30), MUTED, tracking=5)

    y = 252
    d.ellipse([MARGIN, y + 8, MARGIN + 22, y + 30], fill=ACCENT)
    spaced(d, (MARGIN + 42, y), kicker.upper(), font("semibold", 34), INK, tracking=4)

    # headline auto-fit: prefer <=3 lines
    size = 96
    while size > 72:
        f = font("bold", size)
        lines = wrap(d, headline, f, cw)
        if len(lines) <= 3:
            break
        size -= 6
    f = font("bold", size)
    y = 332
    lh = int(size * 1.12)
    for line in lines:
        x = MARGIN
        for word in line.split():
            col = ACCENT if accent_word and word.strip(".,!").lower() == accent_word.lower() else INK
            d.text((x, y), word, font=f, fill=col)
            x += d.textlength(word + " ", font=f)
        y += lh
    y += 22
    d.line([MARGIN, y, MARGIN + 120, y], fill=ACCENT, width=5)
    y += 40

    if bullets:
        y = section_label(d, y, "KYA HUA")
        bf = font("regular", 40)
        for b in bullets[:3]:
            blines = wrap(d, b, bf, cw - 56)
            d.ellipse([MARGIN + 2, y + 16, MARGIN + 18, y + 32], fill=ACCENT)
            for line in blines:
                d.text((MARGIN + 56, y), line, font=bf, fill=INK)
                y += 52
            y += 16
        y += 14
    elif body:
        bf = font("regular", 44)
        for line in wrap(d, body, bf, cw):
            d.text((MARGIN, y), line, font=bf, fill=INK)
            y += 60
        y += 30

    if matlab:
        mf = font("regular", 40)
        mlines = wrap(d, matlab, mf, cw - 88)
        card_h = 54 + len(mlines) * 52 + 44
        d.rounded_rectangle([MARGIN, y, MARGIN + cw, y + card_h],
                            radius=28, fill=CARD)
        ly = y + 30
        d.rectangle([MARGIN + 44, ly + 4, MARGIN + 78, ly + 10], fill=ACCENT)
        spaced(d, (MARGIN + 96, ly - 8), "TUMHARE LIYE MATLAB",
               font("semibold", 30), MUTED, tracking=4)
        ty = ly + 52
        for line in mlines:
            d.text((MARGIN + 44, ty), line, font=mf, fill=INK)
            ty += 52
        y += card_h + 40

    # interactive block, anchored above footer
    if prompt or options:
        iy = max(y, 1488)
        if prompt:
            pf = font("semibold", 42)
            for line in wrap(d, prompt, pf, cw):
                d.text((MARGIN, iy), line, font=pf, fill=INK)
                iy += 58
            iy += 18
        if options:
            opts = [o.strip() for o in options.split(",") if o.strip()][:2]
            ph, gap = 104, 28
            pw = (cw - gap) // 2 if len(opts) == 2 else cw
            for i, opt in enumerate(opts):
                x0 = MARGIN + i * (pw + gap)
                d.rounded_rectangle([x0, iy, x0 + pw, iy + ph], radius=52,
                                    outline=INK, width=3)
                of = font("semibold", 42)
                tw = d.textlength(opt, font=of)
                d.text((x0 + (pw - tw) / 2, iy + (ph - 52) / 2), opt,
                       font=of, fill=INK)

    d.text((MARGIN, 1746), source, font=font("regular", 29), fill=MUTED)
    spaced(d, (MARGIN, 1796), "@CK.BUILDS.AI", font("medium", 29), MUTED, tracking=4)
    img.save(out, quality=92)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kicker", required=True)
    ap.add_argument("--headline", required=True)
    ap.add_argument("--bullets", default="", help="3 bullets separated by |")
    ap.add_argument("--matlab", default="")
    ap.add_argument("--body", default="")
    ap.add_argument("--prompt", default="")
    ap.add_argument("--options", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--accent-word", default=None)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    bullets = [b.strip() for b in a.bullets.split("|") if b.strip()]
    print(build(a.kicker, a.headline, bullets, a.matlab, a.body, a.prompt,
                a.options, a.source, a.out, a.accent_word))
