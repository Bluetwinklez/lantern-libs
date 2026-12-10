"""Lantern app icons: the lantern mark of Bluetwinklez/lantern (assets/brand/lantern-mark.svg)
with a per-app badge. One list of shapes, written as SVG and rasterised with Pillow."""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ACCENT = {"pdf": "#C8323C", "word": "#2F6BD8", "grid": "#23864F", "deck": "#D9661F", "design": "#C23B7A",
          "film": "#7048C8", "photo": "#138A94", "vector": "#B7791F", "fig": "#5A5FD6"}
IVORY, WHITE = "#F4E9D4", "#FFFFFF"


def cubic(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append(tuple(u**3 * p0[k] + 3 * u * u * t * p1[k] + 3 * u * t * t * p2[k] + t**3 * p3[k] for k in (0, 1)))
    return out


FLAME = (cubic((64, 61), (70.5, 68.5), (73, 74.5), (73, 80)) + cubic((73, 80), (73, 92), (55, 92), (55, 80))
         + cubic((55, 80), (55, 74.5), (57.5, 68.5), (64, 61)))
HANDLE = cubic((53, 33), (53, 18.5), (75, 18.5), (75, 33))


def badge(stem):
    """Shapes inside the badge, which occupies (74,74)-(122,122)."""
    s = [("rect", 73, 73, 50, 50, 14, "#0A1828"), ("rect", 76, 76, 44, 44, 11, ACCENT[stem])]
    w = WHITE
    if stem == "pdf":
        s += [("poly", [(87, 83), (103, 83), (111, 91), (111, 113), (87, 113)], w),
              ("poly", [(103, 83), (103, 91), (111, 91)], ACCENT[stem])]
        s += [("rect", 92, y, 14, 3.4, 1.5, ACCENT[stem]) for y in (95, 101, 107)]
    elif stem == "word":
        s += [("rect", 85, y, wd, 4, 2, w) for y, wd in ((85, 26), (93, 26), (101, 26), (109, 17))]
    elif stem == "grid":
        s += [("rect", 84 + 10 * i, 84 + 10 * j, 8, 8, 1.5, w) for i in range(3) for j in range(3)]
    elif stem == "deck":
        s += [("rect", 83, 85, 30, 21, 3, w), ("poly", [(94, 90), (104, 95.5), (94, 101)], ACCENT[stem]),
              ("rect", 96, 106, 4, 7, 1, w), ("rect", 89, 111, 18, 3.5, 1.5, w)]
    elif stem == "design":
        s += [("rect", 84, 84, 13, 28, 2, w), ("rect", 100, 84, 12, 12, 2, w), ("rect", 100, 99, 12, 13, 2, w)]
    elif stem == "film":
        s += [("rect", 83, 85, 30, 26, 3, w)]
        s += [("rect", x, y, 3.6, 3.6, 1, ACCENT[stem]) for x in (85.5, 92, 98.5, 105) for y in (87.5, 105)]
        s += [("rect", 85.5, 94, 25, 8, 1, ACCENT[stem])]
    elif stem == "photo":
        s += [("poly", [(83, 111), (94, 92), (101, 103), (105, 97), (113, 111)], w), ("circle", 105, 87, 4.5, w)]
    elif stem == "vector":
        s += [("line", [(86, 108), (98, 88), (110, 108)], 3.2, w)]
        s += [("rect", x, y, 9, 9, 1.5, w) for x, y in ((81.5, 104), (93.5, 83), (105.5, 104))]
    elif stem == "fig":
        s += [("rect", x, 83, 4, 30, 2, w) for x in (89, 103)]
        s += [("rect", 83, y, 30, 4, 2, w) for y in (89, 103)]
    return s


def mark(stem):
    return [
        ("bg", 4, 4, 120, 120, 28),
        ("halo", 64, 76, 50),
        ("line", HANDLE, 5, IVORY),
        ("poly", [(47, 46), (54, 34), (74, 34), (81, 46)], IVORY),
        ("rect", 42, 44, 44, 7, 3.5, IVORY),
        ("rect", 44, 49, 40, 49, 11, IVORY),
        ("glass", 48, 53, 32, 41, 7),
        ("poly", FLAME, WHITE),
        ("rect", 42, 96, 44, 7, 3.5, IVORY),
    ] + badge(stem)


def document(stem):
    """The icon of a saved document: a page carrying the mark."""
    page = [("poly", [(24, 6), (80, 6), (108, 34), (108, 122), (24, 122)], "#8A94A6"),
            ("poly", [(26, 8), (79, 8), (106, 35), (106, 120), (26, 120)], WHITE),
            ("poly", [(80, 8), (80, 34), (106, 34)], "#C9CFD9"),
            ("rect", 14, 66, 100, 34, 8, ACCENT[stem])]
    page += [("rect", 40, y, 48, 5, 2.5, "#C9CFD9") for y in (28, 40, 52)] if stem != "pdf" else [
        ("rect", 40, y, 48, 5, 2.5, "#C9CFD9") for y in (28, 40, 52)]
    # the badge glyph, moved onto the band
    for shape in badge(stem)[2:]:
        page.append(shift(shape, -34, -15))
    return page


def shift(shape, dx, dy):
    kind = shape[0]
    if kind == "rect":
        return (kind, shape[1] + dx, shape[2] + dy, *shape[3:])
    if kind == "circle":
        return (kind, shape[1] + dx, shape[2] + dy, *shape[3:])
    points = [(x + dx, y + dy) for x, y in shape[1]]
    return (kind, points, *shape[2:])


def svg(shapes, title):
    pts = lambda p: " ".join(f"{x:.2f},{y:.2f}" for x, y in p)
    body = []
    for s in shapes:
        k = s[0]
        if k == "bg":
            body.append(f'<rect x="{s[1]}" y="{s[2]}" width="{s[3]}" height="{s[4]}" rx="{s[5]}" fill="url(#bg)"/>')
        elif k == "halo":
            body.append(f'<circle cx="{s[1]}" cy="{s[2]}" r="{s[3]}" fill="url(#halo)"/>')
        elif k == "glass":
            body.append(f'<rect x="{s[1]}" y="{s[2]}" width="{s[3]}" height="{s[4]}" rx="{s[5]}" fill="url(#glass)"/>')
        elif k == "rect":
            body.append(f'<rect x="{s[1]}" y="{s[2]}" width="{s[3]}" height="{s[4]}" rx="{s[5]}" fill="{s[6]}"/>')
        elif k == "circle":
            body.append(f'<circle cx="{s[1]}" cy="{s[2]}" r="{s[3]}" fill="{s[4]}"/>')
        elif k == "poly":
            body.append(f'<polygon points="{pts(s[1])}" fill="{s[2]}"/>')
        else:
            body.append(f'<polyline points="{pts(s[1])}" fill="none" stroke="{s[3]}" stroke-width="{s[2]}" '
                        'stroke-linecap="round" stroke-linejoin="round"/>')
    defs = ('<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17395A"/>'
            '<stop offset="1" stop-color="#0A1828"/></linearGradient>'
            '<radialGradient id="halo" cx="64" cy="76" r="50" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#FFC861" stop-opacity="0.50"/><stop offset="0.6" stop-color="#FFC861" stop-opacity="0.12"/>'
            '<stop offset="1" stop-color="#FFC861" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="glass" cx="64" cy="78" r="26" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF6D6"/>'
            '<stop offset="0.45" stop-color="#FFCB5C"/><stop offset="1" stop-color="#E0811A"/></radialGradient></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="{title}">\n'
            f"<title>{title}</title>\n{defs}\n" + "\n".join(body) + "\n</svg>\n")


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def render(shapes, size=1024):
    side = size * 2
    k = side / 128
    img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    box = lambda x, y, w, h: [x * k, y * k, (x + w) * k - 1, (y + h) * k - 1]

    def masked(layer, x, y, w, h, r):
        mask = Image.new("L", (side, side), 0)
        ImageDraw.Draw(mask).rounded_rectangle(box(x, y, w, h), r * k, fill=255)
        layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
        img.alpha_composite(layer)

    def radial(cx, cy, r, stops):
        layer = Image.new("RGBA", (side, side), stops[-1][1])
        draw = ImageDraw.Draw(layer)
        steps = 96
        for i in range(steps, 0, -1):
            t = i / steps
            for (o0, c0), (o1, c1) in zip(stops, stops[1:]):
                if o0 <= t <= o1:
                    draw.ellipse([(cx - r * t) * k, (cy - r * t) * k, (cx + r * t) * k, (cy + r * t) * k],
                                 fill=mix(c0, c1, (t - o0) / (o1 - o0)))
                    break
        return layer

    for s in shapes:
        kind = s[0]
        if kind == "bg":
            layer = Image.new("RGBA", (side, side))
            draw = ImageDraw.Draw(layer)
            for y in range(side):
                t = min(max((y / k - s[2]) / s[4], 0), 1)
                draw.line([(0, y), (side, y)], fill=mix((23, 57, 90, 255), (10, 24, 40, 255), t))
            masked(layer, s[1], s[2], s[3], s[4], s[5])
        elif kind == "halo":
            gold = (255, 200, 97)
            img.alpha_composite(radial(s[1], s[2], s[3], [(0, gold + (128,)), (0.6, gold + (31,)), (1, gold + (0,))]))
        elif kind == "glass":
            glass = radial(64, 78, 26, [(0, (255, 246, 214, 255)), (0.45, (255, 203, 92, 255)), (1, (224, 129, 26, 255))])
            masked(glass, s[1], s[2], s[3], s[4], s[5])
        else:
            draw = ImageDraw.Draw(img)
            if kind == "rect":
                draw.rounded_rectangle(box(*s[1:5]), s[5] * k, fill=s[6])
            elif kind == "circle":
                draw.ellipse(box(s[1] - s[3], s[2] - s[3], 2 * s[3], 2 * s[3]), fill=s[4])
            elif kind == "poly":
                draw.polygon([(x * k, y * k) for x, y in s[1]], fill=s[2])
            else:
                points = [(x * k, y * k) for x, y in s[1]]
                draw.line(points, fill=s[3], width=round(s[2] * k), joint="curve")
                for x, y in (points[0], points[-1]):
                    r = s[2] * k / 2
                    draw.ellipse([x - r, y - r, x + r, y + r], fill=s[3])
    return img.resize((size, size), Image.LANCZOS)


def draw_app(tree, stem):
    """Replace every icon under assets/app-icon with the Lantern one, keeping names and sizes."""
    folder = Path(tree) / "assets" / "app-icon"
    title = f"Lantern {stem.upper() if stem == 'pdf' else stem.capitalize()}"
    app, doc = mark(stem), document(stem)
    masters = {False: render(app), True: render(doc)}
    count = 0
    for path in sorted(folder.rglob("*")):
        suffix = path.suffix.lower()
        if suffix not in (".png", ".ico", ".icns", ".svg"):
            continue
        is_doc = "document" in path.name
        master = masters[is_doc]
        if suffix == ".svg":
            path.write_text(svg(doc if is_doc else app, title), encoding="utf-8", newline="\n")
        elif suffix == ".png":
            with Image.open(path) as old:
                size = old.width
            master.resize((size, size), Image.LANCZOS).save(path)
        elif suffix == ".ico":
            master.resize((256, 256), Image.LANCZOS).save(path, sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)])
        else:
            master.save(path)
        count += 1
    brand = Path(tree) / "assets" / "brand"
    brand.mkdir(parents=True, exist_ok=True)
    (brand / "lantern-mark.svg").write_text(svg(app, title), encoding="utf-8", newline="\n")
    return count + 1


def draw_wordmark(tree, text):
    """`assets/brand/wordmark-{dark,light}-ink.png`: the mark and the app's name."""
    from PIL import ImageFont

    tree = Path(tree)
    fonts = sorted(tree.rglob("Inter-SemiBold.ttf")) or sorted(tree.rglob("Inter*.ttf"))
    font = ImageFont.truetype(str(fonts[0]), 150) if fonts else ImageFont.load_default(150)
    stem = text.split()[-1].lower()
    icon = render(mark(stem), 200)
    width = 200 + 40 + int(font.getlength(text)) + 8
    out = tree / "assets" / "brand"
    out.mkdir(parents=True, exist_ok=True)
    for name, ink in (("dark", (10, 24, 40, 255)), ("light", (244, 233, 212, 255))):
        img = Image.new("RGBA", (width, 200), (0, 0, 0, 0))
        img.alpha_composite(icon, (0, 0))
        ImageDraw.Draw(img).text((240, 100), text, font=font, fill=ink, anchor="lm")
        img.save(out / f"wordmark-{name}-ink.png")
