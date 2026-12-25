"""Design tokens (proposal 24 Dec, round 11; from the consistency audit and its second review).

One set of sizes, gaps and corners for the whole site, so the same kind of thing looks the same on every page.
Applied after type_scale.apply. Accepted 24 Dec; checks/typescale.py fails when a page leaves these sizes.

  Page title        30 px on phone, grows with the screen to 46 px at 1440 px (no jump at 761 px)
  Section title     22 px on phone to 34 px at 1440 px
  Card title        Space Grotesk 600: 21 px (roles, featured), 18 px (cards, papers, albums), 16 px (small cards)
                    dense data rows (Education timeline) stay Inter
  Text              18 px page intro and the About essay, 16.5 px long reading text, 15 px text inside cards
  Mono labels       11, 12, 13.5 and 16.5 px; letter spacing .08em, eyebrows .14em
  Corners           10 px cards, 8 px inner boxes, 6 px pictures
  Section gap       about 120 px above each section title on desktop
"""
import os, re

ON = os.environ.get("ZH_TOKENS", "1") == "1"      # accepted by Zaid 24 Dec (round 11); ZH_TOKENS=0 shows the old sizes

MONO = (11, 12, 13.5, 16.5)


def _snap_mono(px):
    if px > 18:
        return px                      # big mono numbers (stats) keep their size
    if px < 11.5:
        return 11
    if px < 12.75:
        return 12
    if px < 15:
        return 13.5
    return 16.5


def _rem(px):
    return f"{px / 16:.4f}".rstrip("0").rstrip(".") + "rem"


_SIZE = re.compile(r"(font-size\s*:\s*|\bfont\s*:\s*[^;{}]*?)(\d+(?:\.\d+)?)(rem|px)")
_LS = re.compile(r"(letter-spacing\s*:\s*)(\d*\.?\d+)em")
_RAD = re.compile(r"(border-radius\s*:\s*)(12|14)px(?=\s*[;}!])")


def _rule(sel, body):
    if "IBM Plex Mono" in body:
        def size(m):
            v = float(m.group(2)) * (16 if m.group(3) == "rem" else 1)
            return m.group(1) + _rem(_snap_mono(v))
        body = _SIZE.sub(size, body)

        def ls(m):
            v = float(m.group(2))
            if v < .03:
                return m.group(0)
            return m.group(1) + (".08em" if v < .11 else ".14em")
        body = _LS.sub(ls, body)
    body = _RAD.sub(lambda m: m.group(1) + "10px", body)
    return sel + body


ROLES = """
/* tokens · round 11 */
.zh main .h1{font-size:clamp(30px,calc(24.06px + 1.524vw),46px)!important}
.zh main .h2{font-size:clamp(22px,calc(17.54px + 1.143vw),34px)!important}
.zh .zaws i{font-size:11px!important}
/* Projects filter: the same ruled strip as the Gallery */
.zh .pq .tool{padding:0;border:0;border-radius:0;background:transparent;backdrop-filter:none;align-items:stretch}
.zh .pq .fl{gap:0!important;flex-wrap:wrap!important;overflow:hidden!important;border:1px solid var(--line2);border-radius:6px;background:var(--surface)}
.zh .pq .fl::before{content:"CATEGORY";display:flex;align-items:center;padding:0 10px;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:var(--muted);background:var(--surface2);box-shadow:1px 0 0 var(--line2)}
.zh .pq .fb{position:relative;height:34px!important;padding:0 12px!important;border:0;border-radius:0;background:transparent!important;box-shadow:-1px 0 0 var(--line),0 -1px 0 var(--line);
  font:600 12px 'IBM Plex Mono',monospace!important;letter-spacing:.08em;text-transform:uppercase;color:var(--body)!important;gap:6px}
.zh .pq .fb em{font:600 11px 'IBM Plex Mono',monospace!important;letter-spacing:.04em;color:var(--muted);opacity:1}
.zh .pq .fb::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
.zh .pq .fb:hover{color:var(--strong)!important}.zh .pq .fb:hover::after{transform:scaleX(.3)}
.zh .pq .fb.on{color:var(--strong)!important}.zh .pq .fb.on::after{transform:none}
.zh .pq .srch{height:34px;border-radius:6px}
@media (min-width:761px){
  .zh .zrldl h3,.zh .epj .tx h3,.zh .zawch h4{font:600 21px/1.3 'Space Grotesk',sans-serif!important;letter-spacing:-.005em}
  .zh .rcl .rit h3,.zh .xl .it h3,.zh .card h3,.zh .scard .top h3,.zh .abt h3,.zh .eths .tx h3,.zh .rzt h3,.zh .rzo h3,.zh .zvb h3{font:600 18px/1.35 'Space Grotesk',sans-serif!important}
  .zh .abg h4,.zh .xqc h4,.zh .zawm h4,.zh .zawx h4,.zh .cr .t{font:600 16px/1.35 'Space Grotesk',sans-serif!important}
  .zh .xqc p:not([class]),.zh .xqone p:not([class]),.zh .zvb p:not([class]),.zh .abg p:not([class]),.zh .card p:not([class]),
  .zh .rzt p:not([class]),.zh .rzo p:not([class]),.zh .it p:not([class]),.zh .scard p:not([class]){font-size:15px!important;line-height:1.6!important}
  .zh .sec{padding-top:73px}
  .zh .esc+.esc{margin-top:73px}
  .zh .pq .phg{align-items:start}.zh .pq .ph{padding-top:30px}                                   /* Projects: title starts where the other index pages start */
}
@media (max-width:760px){
  .zh .zrldl h3,.zh .epj .tx h3,.zh .zawch h4{font:600 18px/1.3 'Space Grotesk',sans-serif!important}
  .zh .rcl .rit h3,.zh .xl .it h3,.zh .card h3,.zh .scard .top h3,.zh .abt h3,.zh .eths .tx h3,.zh .rzt h3,.zh .rzo h3,.zh .zvb h3{font:600 16.5px/1.35 'Space Grotesk',sans-serif!important}
  .zh .abg h4,.zh .xqc h4,.zh .zawm h4,.zh .zawx h4,.zh .cr .t{font:600 15px/1.35 'Space Grotesk',sans-serif!important}
  .zh .cgrid .card .v,.zh .spec .k,.zh .scert,.zh .scard .c2 .scert,.zh .cgrid .cr .v,.zh .qbox .qh,.zh .eth div span,.zh .eth .bkb span{font-size:11px!important}
  .zh .ph2,.zh .ph2 b,.zh .ph2 .cat,.zh .csheet .plk,.zh .eth div b{font-size:12px!important}
  .zh .csheet .em{font-size:13.5px!important}
  .zh .pc.pcx .spec .k,.zh .zvj>span{font-size:11px!important}
  .zh .ppst b{font-size:13.5px!important}
  .zh .rlk a,.zh .rzl a{display:inline-block;padding:5px 0}          /* DOI, PDF, CITE: taller tap targets */
  .zh .est>div:nth-child(5):last-child{grid-column:1/-1}             /* a fifth stat spans the row */
}
"""


_LASTCLS = re.compile(r"\.([\w-]+)(?:::?[\w-]+(?:\([^)]*\))?)*\s*$")


def _last_classes(sel):
    out = set()
    for part in sel.split(","):
        m = _LASTCLS.search(part.strip())
        if m:
            out.add(m.group(1))
    return out


def _mono_classes(h):
    """classes whose rules set IBM Plex Mono: a size set for them elsewhere (phone rules) is a mono size too"""
    found = set()
    for css in re.findall(r"<style[^>]*>(.*?)</style>", h, flags=re.S):
        for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            if "IBM Plex Mono" in body:
                found |= _last_classes(sel)
    return found


def _rule2(sel, body, mono):
    if "IBM Plex Mono" not in body and "font-family" not in body and "font:" not in body.replace(" ", "") \
            and mono & _last_classes(sel) and "font-size" in body:
        body = _SIZE.sub(lambda m: m.group(1) + _rem(_snap_mono(float(m.group(2)) * (16 if m.group(3) == "rem" else 1))), body)
    return _rule(sel, body)


def apply(html):
    if not ON:
        return html
    svgs = []

    def keep(m):
        svgs.append(m.group(0))
        return f"\x00TSVG{len(svgs) - 1}\x00"
    h = re.sub(r"<svg\b.*?</svg>", keep, html, flags=re.S)
    mono = _mono_classes(h)
    h = re.sub(r"(<style[^>]*>)(.*?)(</style>)",
               lambda m: m.group(1) + re.sub(r"([^{}]+)(\{[^{}]*\})", lambda r: _rule2(r.group(1), r.group(2), mono), m.group(2)) + m.group(3),
               h, flags=re.S)
    h = re.sub(r"\x00TSVG(\d+)\x00", lambda m: svgs[int(m.group(1))], h)
    # the role rules go last so they win over page CSS
    idx = h.rfind("</style>")
    return h[:idx] + ROLES + h[idx:] if idx >= 0 else h
