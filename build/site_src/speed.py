"""Speed before the 25 Dec push. Neither part changes the look.

1  The Home FIG. A landscape has about 1570 shaded polygons that never move, and
three balls, trails and labels that do. In one svg every frame of the balls repainted all the polygons (about a fifth of
a desktop core, far more on a phone). Here the moving parts go into a second svg laid exactly over the first, and the
still surface sits on its own layer, so the browser paints it once and only the small moving parts each frame.
2  The Contact map outlines are written with relative steps ("l.9 1.1" in place of "L-13.4,-14.0"): the same points to
   the tenth, about half the text. The page HTML comes from GitHub Pages, which is slow from Bangladesh, so this matters.
"""
import re

CSS = """
.zh .lsvw{position:relative}
.zh .lsvw>.lsv:first-child{will-change:transform}
.zh .lsvw>.lsvo{position:absolute;left:0;top:0;pointer-events:none}
"""


def split_landscape(html):
    m = re.search(r'<svg class="lsv" viewBox="([^"]+)"([^>]*)>', html)
    if not m:
        return html
    end = html.index("</svg>", m.end())
    body = html[m.end():end]
    cut = body.find("<path class=\"trail")
    if cut < 0:
        return html
    still, moving = body[:cut], body[cut:]
    new = (f'<div class="lsvw">{m.group(0)}{still}</svg>'
           f'<svg class="lsv lsvo" viewBox="{m.group(1)}" aria-hidden="true">{moving}</svg></div>')
    h = html[:m.start()] + new + html[end + 6:]
    i = h.rfind("</style>")
    return h[:i] + CSS + h[i:] if i >= 0 else h


def _tenths(t):
    """a coordinate in tenths, written short: 15 -> 1.5, -3 -> -.3, 20 -> 2"""
    a = abs(t)
    txt = str(a // 10) if a % 10 == 0 else (f"{a // 10}.{a % 10}" if a >= 10 else f".{a % 10}")
    return ("-" if t < 0 else "") + txt


def _pair(dx, dy):
    a, b = _tenths(dx), _tenths(dy)
    return a + (b if b.startswith("-") else " " + b)


def relative_path(d):
    """M, L and Z with one decimal, rewritten as m (the first one is absolute), implicit l steps and z"""
    toks = re.findall(r"[MLZ]|-?\d+(?:\.\d)?", d)
    out, cx, cy, sx, sy, i = [], 0, 0, 0, 0, 0
    while i < len(toks):
        t = toks[i]
        if t == "Z":
            out.append("z"); cx, cy = sx, sy; i += 1
            continue
        x, y = round(float(toks[i + 1]) * 10), round(float(toks[i + 2]) * 10)
        i += 3
        seg = _pair(x - cx, y - cy)
        if t == "M":
            out.append("m" + seg); sx, sy = x, y
        else:
            out.append(seg if seg.startswith("-") or out[-1] == "z" else " " + seg)
            if out[-2] == "z":            # a step right after z needs its own command
                out[-1] = "l" + seg
        cx, cy = x, y
    return "".join(out)


def compact_map(html):
    st = html.find('<svg class="bdmap"')
    if st < 0:
        return html
    end = html.index("</svg>", st)

    def fix(m):
        d = m.group(2)
        if re.fullmatch(r"[MLZ0-9.,\s-]+", d) and not re.search(r"\.\d\d", d):
            return m.group(1) + relative_path(d) + '"'
        return m.group(0)
    part = re.sub(r'(<path class="(?:nb|bd)"[^>]*? d=")([^"]*)"', fix, html[st:end])
    return html[:st] + part + html[end:]


def apply(html):
    return compact_map(split_landscape(html))
