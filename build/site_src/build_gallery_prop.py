#!/usr/bin/env python3
"""Proposal: Gallery page. Same frame as Education, Research, Experience and Awards (stats strip, sticky index).
Four chapters (MAKING, COMPETITIONS, CAMPUS, PROFESSIONAL); each album is a short story:
a title block (album code, title, place, date), two or three lines of story, then the photos as numbered frames
with a one-line caption. Click a frame to enlarge it with its caption (CSS checkbox lightbox, no JS).
Rows are always full: the grid columns follow the photo count, and on phone an odd count lets the first photo span the row.
Writes GalleryProp* boards. Class prefix: zg."""
import build_edu_detail_prop as P
import gallery_data as G
import slideshow as S

CSS = """
/* ===== gallery page (prefix zg) ===== */
.zga{border:1px solid var(--line2);border-radius:12px;background:var(--surface);padding:18px 20px 20px;margin-top:16px;transition:border-color .35s ease,box-shadow .35s ease}
.zga:hover{border-color:var(--muted);box-shadow:0 14px 30px rgba(0,0,0,.14)}
.zgh{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:stretch;border:1px solid var(--line2);border-radius:8px;overflow:hidden;background:var(--surface2)}
.zgh>*{padding:9px 14px;min-width:0}
.zgc{display:flex;align-items:center;gap:8px;border-right:1px solid var(--line2);font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--acc-t);white-space:nowrap}
.zgc svg{width:15px;height:15px;flex:none;animation:zgspin 30s linear infinite}
.zga:hover .zgc svg{animation-duration:9s}
@keyframes zgspin{to{transform:rotate(360deg)}}
.zgh h3{margin:0;font:600 17px/1.3 'Space Grotesk',sans-serif;color:var(--strong)}
.zgh .zgp{margin-top:1px;font-size:13px;color:var(--muted)}
.zgd{display:flex;flex-direction:column;justify-content:center;align-items:flex-end;border-left:1px solid var(--line2);font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:var(--body);white-space:nowrap}
.zgd small{font-size:9.5px;letter-spacing:.12em;color:var(--muted);margin-top:2px}
.zgl{color:var(--strong);border-bottom:1px dotted var(--line2);white-space:nowrap;transition:color .25s ease}.zgl:hover{color:var(--acc-t)}
.zgrl{margin-top:18px;font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:var(--muted)}
.zgq{gap:10px 10px}.zgq .zgf span{font-size:0}.zgq .zgf span b{font-size:9.5px;margin:0}
.zgcr{margin-top:6px;font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.zgs{margin:14px 0 0;font-size:15px;line-height:1.6;color:var(--body);max-width:900px}
.zgg.zgn1{max-width:560px}
.zgg{display:grid;grid-template-columns:repeat(var(--zgc),minmax(0,1fr));gap:16px 12px;margin-top:16px}
.zgn14{--zgc:7}.zgn1{--zgc:1}.zgn2{--zgc:2}.zgn20{--zgc:5}.zgn15{--zgc:5}.zgn3{--zgc:3}.zgn4{--zgc:4}.zgn5{--zgc:5}.zgn8{--zgc:4}.zgn10{--zgc:5}.zgn12{--zgc:4}
.zgf{display:flex;flex-direction:column;gap:7px;min-width:0;cursor:zoom-in}
.zgf i{position:relative;display:block;border-radius:6px;overflow:hidden;border:1px solid var(--line)}
.zgf img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;filter:saturate(.92);transition:transform .5s ease,filter .5s ease}
.zgf:hover img{transform:scale(1.035);filter:none}
.zgf span{font-size:13px;line-height:1.4;color:var(--muted)}
.zgf span b{display:block;font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:var(--body);margin-bottom:1px;transition:color .25s ease}
.zgf:hover span b{color:var(--acc-t)}
.zgx{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:16px;padding:12px 16px;border:1px dashed var(--line2);border-radius:10px;font-size:14px;color:var(--body)}
.zgx a{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:var(--muted);border-bottom:1px dotted var(--line2);white-space:nowrap}
.zgx a:hover{color:var(--acc-t)}
@media (prefers-reduced-motion:reduce){.zgc svg{animation:none}.zgf img{transition:none}.zgf:hover img{transform:none}}
@media (max-width:1300px){.zgn12{--zgc:3}.zgn14{--zgc:7}.zgn20{--zgc:4}.zgn15{--zgc:3}.zgn4{--zgc:2}.zgn5{--zgc:3}.zgn5 .zgf:first-child{grid-column:span 2}}
@media (max-width:760px){
  .zga{padding:14px 12px 16px}
  .zgh{grid-template-columns:minmax(0,1fr) auto}
  .zgc{grid-column:1/-1;border-right:0;border-bottom:1px solid var(--line2);padding:7px 12px}
  .zgh>div{padding:8px 12px}
  .zgh h3{font-size:15.5px}
  .zgs{font-size:14px}
  .zgg{--zgc:2!important;gap:12px 8px}
  .zgg.zgn1{--zgc:1!important}
  .zgn3 .zgf:first-child,.zgn5 .zgf:first-child,.zgn15 .zgf:first-child{grid-column:1/-1}
  .zgf span{font-size:12px}
  .zgx{flex-direction:column;align-items:flex-start}
}
"""

COG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" '
       'd="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM10.6 2.5h2.8l.5 2.4 1.9.8 2-1.4 2 2-1.4 2 .8 1.9 2.3.4v2.8l-2.3.5-.8 1.9 1.4 2-2 2-2-1.4-1.9.8-.5 2.4h-2.8l-.4-2.4-1.9-.8-2 1.4-2-2 1.4-2-.8-1.9-2.4-.5v-2.8l2.4-.4.8-1.9-1.4-2 2-2 2 1.4 1.9-.8z"/></svg>')

LB = []

SHORT = {"a1": "Printer revival", "a2": "CAD to print", "a3": "Certificate day", "a4": "Lab set-up", "a5": "CNC on the VF-2",
         "b1": "Technomize 1.0", "b2": "CAD Rush 1.0", "b3": "MECHCELLENCE 1.0", "b4": "IGNITION 2023", "b5": "KitCAD 2024",
         "b6": "MindSparks 24", "c1": "DSW award", "c2": "Farewell 2K19", "c3": "Term project", "c4": "Thesis defence day",
         "d1": "CAD and CAM seminar", "d2": "BRACU FabLab session", "t1": "B.Sc. thesis",
         "f1": "ICECE 2026"}


def img(stem):
    if stem.startswith(("/_blob/", "/media/")):
        return stem
    if __import__("os").environ.get("GAL_LOCAL"):
        return f"file:///home/claude/zaid/source/photos/gallery/{stem}.webp"
    return G.GAL_IMG.get(stem, f"photos/gallery/{stem}.webp")


def album(a):
    n = len(a["photos"])
    feat = a.get("featured", 0)
    rest_cap = a.get("rest_caption", "")
    items = [(img(s), c or rest_cap) for s, c, _ in a["photos"]]
    rid, viewer = S.group(a["key"], items, a["code"])
    LB.append(viewer)
    ratio = a.get("ratio", "4/3")

    def frame(i, s, c, pos, cap=True):
        alt = c or rest_cap
        txt = f"<span><b>{i+1:02d}</b>{c}</span>" if cap else f"<span><b>{i+1:02d}</b></span>"
        return (f'<label class="zgf" for="{rid(i)}" title="Click to open the slideshow"><i><img src="{img(s)}" alt="{alt}" '
                f'style="object-position:{pos};aspect-ratio:{ratio}"></i>{txt}</label>')
    ph = a["photos"]
    if feat:
        top = "".join(frame(i, *ph[i]) for i in range(feat))
        rest = "".join(frame(i, *ph[i], cap=False) for i in range(feat, n))
        grids = (f'<div class="zgg zgn{feat}">{top}</div>'
                 f'<div class="zgrl">{a.get("rest_label", "MORE")} · {n - feat}</div><div class="zgg zgn{n - feat} zgq">{rest}</div>')
    else:
        grids = f'<div class="zgg zgn{n}">' + "".join(frame(i, *ph[i]) for i in range(n)) + "</div>"
    credit = f'<div class="zgcr">{a["credit"]}</div>' if a.get("credit") else ""
    return (f'<article class="zga zgn{n}"><div class="zgh"><span class="zgc">{COG}{a["code"]}</span>'
            f'<div><h3>{a["title"]}</h3><div class="zgp">{a["place"]}</div></div>'
            f'<div class="zgd">{a["date"]}<small>{n} PHOTO{"S" if n > 1 else ""}</small></div></div>'
            f'<p class="zgs">{a["story"]}</p>{credit}{grids}</article>')


# ---------------------------------------------------------------- album wall (proposal 23 Dec, round 7c)
# Zaid 23 Dec: one grid sorted by date (newest first), filters by section and by year, every row full in every filter.
# Sections: LAB AND FABRICATION, THESIS AND PROJECTS, ACHIEVEMENTS, EVENTS (content/gallery.yml chapters; "sort" = exact date).
# Which cards span two columns is worked out here for every filter (section x year) and written as CSS, so rows stay full
# at 3 columns (desktop) and 2 columns (tablet and phone) with no script.
import itertools
import re as _re
import people as PL

LAYOUT = "wall"          # "wall" (proposal) or "story" (the page approved on 20 Nov)
# the thesis album: the photo with the supervisor gets its own tile with a name strip, and a link to the thesis on Education
# how an album opens: "viewer" one by one, "grid" overview first, "strip" row of small photos, "both" (Zaid chose both, 23 Dec)
ALBUM_MODE = __import__("os").environ.get("ZH_ALBUM_MODE", "both")
SPOT = {"t1": ("WITH MY SUPERVISOR", "Md. Golam Kibria")}
MORE = {"f1": ("THE PAPER AND THE POSTER ON THE RESEARCH PAGE", "/research/#icece"), "t1": ("THESIS DETAILS ON THE EDUCATION PAGE", "/education/#b3"), "c3": ("THE TERM PROJECT ON THE EDUCATION PAGE", "/education/#b4")}
# which photos make the cover mosaic, big tile first (photo numbers as in the album, from 1); others take the first photos
COVER = {"f1": [1, 2, 3, 10, 7], "c2": [1, 2, 3, 9, 7], "d2": [1, 5, 3, 4, 7], "d1": [1, 10, 15, 3, 8], "a1": [4, 1, 2], "a2": [1, 6, 2], "a5": [12, 11, 8, 2, 4], "a3": [2, 1, 3],
         "b1": [1, 2, 5], "b2": [2, 1], "b5": [3, 2, 1], "c4": [2, 1, 7, 8, 3], "c1": [1, 4, 3], "t1": [1, 2]}
NAMES = sorted(set(PL.LINKS) | {"Rifat Rahman", "MD. Abdullah Al Mamun", "Nuzhatul Islam Renan", "Md. Abdus Shakur Siam", "Mr. Fahad Bin Amin",
                                "Engr. Md. Abdullah-Al-Zunaid", "Prof. Dr. Mohidus Samad Khan"}, key=len, reverse=True)


def names(t):
    """Keep every person's name on one line (site rule); link the names we have a profile for."""
    for n in NAMES:
        if n in t and f">{n}<" not in t:
            t = t.replace(n, "\x00" + str(NAMES.index(n)) + "\x00")
    return _re.sub("\x00(\\d+)\x00", lambda m: PL.a(NAMES[int(m.group(1))], f'<span style="white-space:nowrap">{NAMES[int(m.group(1))]}</span>'), t)


def plain(t):
    return _re.sub(r"<[^>]+>", "", t).replace('"', "&quot;")


WALL_CSS = """
/* ===== gallery album wall (prefix zv) ===== */
.zvr{position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none;margin:0}
.zvt{display:flex;flex-wrap:wrap;gap:10px 14px;margin-top:16px}
/* filter strip: a ruled tab strip like a drawing title block, not pills (Zaid 23 Dec) */
.zvj{display:flex;flex-wrap:wrap;align-items:stretch;border:1px solid var(--line2);border-radius:6px;background:var(--surface);overflow:hidden}
.zvj>span{display:flex;align-items:center;padding:0 10px;font:600 9px 'IBM Plex Mono',monospace;letter-spacing:.16em;color:var(--muted);
  background:var(--surface2);box-shadow:1px 0 0 var(--line2)}
.zvj label{position:relative;display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;box-shadow:-1px 0 0 var(--line),0 -1px 0 var(--line);
  font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.07em;color:var(--body);cursor:pointer;transition:color .2s,background .2s}
.zvj>span+label{margin-left:1px}
.zvj label em{font-style:normal;font-size:9px;letter-spacing:.04em;color:var(--muted)}
.zvj label::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
.zvj label:hover{color:var(--strong)}.zvj label:hover::after{transform:scaleX(.3)}
.zvg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:22px}
.zvy{grid-column:1/-1;display:flex;align-items:center;gap:12px;margin:14px 0 -4px;font:600 13px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:var(--strong)}
.zvy:first-child{margin-top:0}
.zvy::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line2),transparent)}
.zve{grid-column:1/-1;display:none;padding:28px;border:1px dashed var(--line2);border-radius:10px;text-align:center;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.zvc{display:flex;flex-direction:column;min-width:0;border:1px solid var(--line);border-radius:10px;background:var(--surface);backdrop-filter:var(--glass);overflow:hidden;
  transition:border-color .3s ease,box-shadow .3s ease}
.zvc:hover{border-color:var(--line2);box-shadow:0 14px 32px rgba(0,0,0,.16)}
.zvm{position:relative;display:grid;gap:3px;aspect-ratio:4/3;min-height:0;background:var(--line);grid-auto-rows:minmax(0,1fr)}
.zvm label{position:relative;display:block;overflow:hidden;cursor:zoom-in;min-height:0}
.zvm img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;filter:saturate(.94);transition:transform .6s ease,filter .6s ease}
.zvm label:hover img{transform:scale(1.04);filter:none}
.zvm b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(10,12,16,.55);
  font:600 15px 'IBM Plex Mono',monospace;letter-spacing:.06em;color:#F4F5F7;transition:background .3s ease}
.zvm label:hover b{background:rgba(10,12,16,.35)}
.zvm .t4,.zvm .t5,.zvm b.p5{display:none}
.zvm.k1{grid-template-columns:1fr}
.zvm.k2{grid-template-columns:1fr 1fr}
.zvm.k3{grid-template-columns:2fr 1fr;grid-template-rows:repeat(2,minmax(0,1fr))}.zvm.k3>.t1{grid-row:1/3}
.zvbd{position:absolute;top:10px;left:10px;z-index:2;padding:5px 9px;border-radius:4px;background:rgba(10,12,16,.72);border:1px solid rgba(244,245,247,.25);
  font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#F4F5F7;backdrop-filter:blur(4px);pointer-events:none}
.zvsp{position:absolute;left:0;right:0;bottom:0;z-index:1;padding:26px 12px 10px;background:linear-gradient(rgba(8,10,14,0),rgba(8,10,14,.85));
  font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#C9CED8}
.zvsp strong{display:block;margin-top:2px;font:600 14px/1.25 'Space Grotesk',sans-serif;letter-spacing:0;color:#F4F5F7}
.zvl{align-self:flex-start;margin-top:4px;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--acc-t);border-bottom:1px dotted var(--acc-t);padding-bottom:1px}
.zvl i{font-style:normal}.zvl:hover{color:var(--strong);border-bottom-color:var(--strong)}
.zvh{display:flex;justify-content:space-between;gap:12px;padding:11px 18px;border-bottom:1px solid var(--line);
  font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:var(--muted)}
.zvh b{color:var(--acc-t);font-weight:600}
.zvh span{white-space:nowrap}
.zvb{display:flex;flex-direction:column;gap:6px;padding:14px 18px 0;flex:1 1 auto}
.zvb h3{margin:0;font:600 18px/1.28 'Space Grotesk',sans-serif;color:var(--strong)}
.zvb h3 label{cursor:pointer}
.zvb .zvp{font-size:13.5px;color:var(--muted)}
.zvb p{margin:2px 0 0;font-size:14px;line-height:1.55;color:var(--body);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.zvb .zvcr{font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.zvo{display:flex;justify-content:space-between;align-items:center;margin:12px 18px 0;padding:12px 0 15px;border-top:1px solid var(--line);
  font:600 11.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted);cursor:pointer;transition:color .25s ease}
.zvo i{font-style:normal;transition:transform .25s ease}
.zvc:hover .zvo{color:var(--acc-t)}.zvc:hover .zvo i{transform:translateX(4px)}
@media (prefers-reduced-motion:reduce){.zvm img{transition:none}.zvm label:hover img{transform:none}}
@media (max-width:1100px){.zvg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){
  /* phone: two covers per row like a photo app; wide albums take the full row; the story is in the album (slideshow) */
  .zvt{gap:8px;margin-top:14px}.zvj{width:100%}.zvj>span{padding:0 9px;font-size:8.5px}
  .zvj label{height:29px;padding:0 9px;font-size:9.5px}
  .zvg{gap:10px;margin-top:16px}
  .zvm{grid-template-columns:1fr!important;grid-template-rows:1fr!important;aspect-ratio:1/1}
  .zvm>:not(.t1){display:none!important}.zvm>.zvbd{display:block!important}
  .zvbd{top:6px;left:6px;padding:3px 6px;font-size:8.5px}
  .zvh{flex-direction:column;gap:2px;padding:8px 10px;font-size:9.5px;letter-spacing:.06em}
  .zvb{padding:8px 10px 12px;gap:4px}
  .zvb h3{font-size:14.5px;line-height:1.3;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .zvb .zvp,.zvb p,.zvo{display:none}
  .zvb .zvcr{font-size:9px}
  .zvl{font-size:9.5px}
}
"""

# filters: id suffix, chip label
SECTIONS = [("all", "ALL")]          # filled from the content (chapters)
YEARS = [("all", "ALL")]


def wall_card(a, sec):
    n = len(a["photos"])
    rest_cap = a.get("rest_caption", "")
    items = [(img(s_), names(c or rest_cap)) for s_, c, _ in a["photos"]]
    credit = f'<em>{a["credit"]}</em>' if a.get("credit") else ""
    more = f'<a class="ssl" href="{MORE[a["key"]][1]}">{MORE[a["key"]][0]} →</a>' if a["key"] in MORE else ""
    intro = f'<span class="ssi"><strong>{a["title"]}</strong>{a["story"]}{credit}{more}</span>'
    rid, viewer = S.group(a["key"], items, a["code"], intro, mode=ALBUM_MODE)
    entry = rid("g") if ALBUM_MODE in ("grid", "both") else rid(0)   # the card opens the overview first, if there is one
    LB.append(viewer)
    cov = COVER.get(a["key"], [])
    order = [c - 1 for c in cov] + [i for i in range(n) if i + 1 not in cov]
    k = min(n, 5)
    tiles = ""
    for t, i in enumerate(order[:k], 1):
        src, cap, pos = a["photos"][i]
        over = ""
        if t == min(n, 3) and n > 3:
            over += f'<b class="p3">+{n - 3}</b>'
        if t == 5 and n > 5:
            over += f'<b class="p5">+{n - 5}</b>'
        spot = ""
        if t == 1 and a["key"] in SPOT:
            lab, who = SPOT[a["key"]]
            spot = f'<span class="zvsp">{lab}<strong>{who}</strong></span>'
        tiles += (f'<label class="t{t}" for="{entry if ALBUM_MODE in ("grid", "both") else rid(i)}" title="Open the album"><img src="{img(src)}" alt="{plain(cap or rest_cap)}" '
                  f'style="object-position:{pos}" loading="lazy">{spot}{over}</label>')
    badge = f'<span class="zvbd">{a["badge"]}</span>' if a.get("badge") else ""
    mosaic = f'<div class="zvm k{min(n, 3)}{" ksp" if a["key"] in SPOT else ""}">{badge}{tiles}</div>'
    cr = f'<span class="zvcr">{a["credit"]}</span>' if a.get("credit") else ""
    if a["key"] in MORE:
        cr += f'<a class="zvl" href="{MORE[a["key"]][1]}">{MORE[a["key"]][0]} <i>→</i></a>'
    y = a["sort"][:4]
    return (f'<article class="zvc s-{sec} y-{y} c-{a["key"]}">{mosaic}'
            f'<div class="zvh"><span>ALBUM <b>{a["code"]}</b></span><span>{a["date"]} · {n} PHOTO{"S" if n > 1 else ""}</span></div>'
            f'<div class="zvb"><h3><label for="{entry}">{a["title"]}</label></h3><div class="zvp">{a["place"]}</div>'
            f'<p>{a["story"]}</p>{cr}</div>'
            f'<label class="zvo" for="{entry}"><span>OPEN ALBUM</span><i>→</i></label></article>')


def _pack(cards, C):
    """cards: [(key, photo count)] in page order, one year group. Returns {key: span} (2 = wide, C = full row) so every row is full."""
    n = len(cards)
    if n == 0:
        return {}
    if n == 1:
        return {cards[0][0]: C}
    need = (C - n % C) % C          # extra columns to fill
    if need == 0:
        return {}
    best = None
    for wide in itertools.combinations(range(n), need):
        col, ok = 0, True
        for i in range(n):
            w = 2 if i in wide else 1
            if col + w > C:
                ok = False
                break
            col = (col + w) % C
        if ok and col == 0:
            score = sum(cards[i][1] for i in wide) - .01 * sum(wide)     # more photos first, then earlier
            if best is None or score > best[0]:
                best = (score, wide)
    if best is None:                  # cannot happen for C <= 3 and n >= 2, but never leave a gap
        return {cards[-1][0]: C - (n - 1) % C}
    return {cards[i][0]: 2 for i in best[1]}


def _layout_css(albums):
    """CSS for every filter: hide what does not match, year headings with nothing under them, and the spans that keep rows full."""
    css, d3, t2, p2 = [], [], [], []
    secs = [s for s, _ in SECTIONS]; years = [y for y, _ in YEARS]
    on = ",".join(f"#fs-{s}:checked~.zvt label[for=fs-{s}]" for s in secs) + "," + ",".join(f"#fy-{y}:checked~.zvt label[for=fy-{y}]" for y in years)
    on2 = ",".join(f"#fs-{s}:checked~.zvt label[for=fs-{s}]::after" for s in secs) + "," + ",".join(f"#fy-{y}:checked~.zvt label[for=fy-{y}]::after" for y in years)
    rules = "".join(f"#fs-{s}:checked~.zvg .zvc:not(.s-{s}){{display:none}}" for s in secs[1:])
    rules += "".join(f"#fy-{y}:checked~.zvg .zvc:not(.y-{y}){{display:none}}" for y in years[1:])
    rules += on + "{background:var(--acc-soft);color:var(--strong)}" + on2 + "{transform:scaleX(1)}"
    for s in secs:
        for y in years:
            sel = f"#fs-{s}:checked~#fy-{y}:checked~.zvg"
            vis = [a for a in albums if (s == "all" or a["_sec"] == s) and (y == "all" or a["sort"][:4] == y)]
            if not vis:
                rules += f"{sel} .zve{{display:block}}"
            for yy in years[1:]:
                if not any(a["sort"][:4] == yy for a in vis):
                    rules += f"{sel} .zvy-{yy}{{display:none}}"
            for C, out in ((3, d3), (2, t2)):
                for yy in years[1:]:
                    grp = [(a["key"], len(a["photos"])) for a in vis if a["sort"][:4] == yy]
                    for key, span in _pack(grp, C).items():
                        n = next(len(a["photos"]) for a in vis if a["key"] == key)
                        out.append((sel, key, span, n))
    def wide(sel, key, span, n, mode):
        col = "1/-1" if span >= (3 if mode == "d" else 2) else "span 2"
        r = f"{sel} .c-{key}{{grid-column:{col}}}"
        if mode == "p":
            r += f"{sel} .c-{key} .zvm{{aspect-ratio:16/9;grid-template-columns:2fr 1fr!important;grid-template-rows:repeat(2,minmax(0,1fr))!important}}"
            if n >= 3:
                r += f"{sel} .c-{key} .zvm>.t2,{sel} .c-{key} .zvm>.t3,{sel} .c-{key} .zvm>b{{display:block!important}}{sel} .c-{key} .zvm>.t1{{grid-row:1/3}}"
            elif n == 2:
                r += f"{sel} .c-{key} .zvm{{grid-template-columns:1fr 1fr!important;grid-template-rows:1fr!important}}{sel} .c-{key} .zvm>.t2{{display:block!important}}"
            else:
                r += f"{sel} .c-{key} .zvm{{grid-template-columns:1fr!important}}"
            r += f"{sel} .c-{key} .zvh{{flex-direction:row;padding:8px 12px}}"
            return r
        r += f"{sel} .c-{key} .zvm{{aspect-ratio:8/3}}"
        if n >= 5:
            r += (f"{sel} .c-{key} .zvm{{grid-template-columns:2fr 1fr 1fr}}{sel} .c-{key} .zvm>.t4,{sel} .c-{key} .zvm>.t5{{display:block}}"
                  f"{sel} .c-{key} .zvm>b.p3,{sel} .c-{key} .zvm b.p3{{display:none}}{sel} .c-{key} .zvm b.p5{{display:flex}}")
        if "ksp" and key in SPOT:
            r += f"{sel} .c-{key} .zvm{{grid-template-columns:1.15fr 1fr 1fr}}"
        return r
    out = rules
    out += "@media (min-width:1101px){" + "".join(wide(*w, "d") for w in d3) + "}"
    out += "@media (min-width:761px) and (max-width:1100px){" + "".join(wide(*w, "t") for w in t2) + "}"
    out += "@media (max-width:760px){" + "".join(wide(*w, "p") for w in t2) + "}"
    return out


def wall_body():
    LB.clear()
    global SECTIONS, YEARS
    albums = []
    for hid, eb, h2, items in G.CHAPTERS:
        for a in items:
            albums.append(dict(a, _sec=hid))
    albums.sort(key=lambda a: a["sort"], reverse=True)
    SECTIONS = [("all", "ALL")] + [(hid, eb) for hid, eb, h2, items in G.CHAPTERS]
    YEARS = [("all", "ALL")] + [(y, y) for y in sorted({a["sort"][:4] for a in albums}, reverse=True)]
    n_photo = sum(len(a["photos"]) for a in albums)
    radios = "".join(f'<input type="radio" class="zvr" name="zvfs" id="fs-{s}"{" checked" if s == "all" else ""} tabindex="-1">' for s, _ in SECTIONS)
    radios += "".join(f'<input type="radio" class="zvr" name="zvfy" id="fy-{y}"{" checked" if y == "all" else ""} tabindex="-1">' for y, _ in YEARS)
    cnt_s = {hid: len(items) for hid, eb, h2, items in G.CHAPTERS}
    cnt_y = {y: sum(1 for a in albums if a["sort"][:4] == y) for y, _ in YEARS[1:]}
    chips_s = "".join(f'<label for="fs-{s}">{lab}<em>{len(albums) if s == "all" else cnt_s[s]}</em></label>' for s, lab in SECTIONS)
    chips_y = "".join(f'<label for="fy-{y}">{lab}<em>{len(albums) if y == "all" else cnt_y[y]}</em></label>' for y, lab in YEARS)
    grid, last = "", None
    for a in albums:
        y = a["sort"][:4]
        if y != last:
            grid += f'<div class="zvy zvy-{y}">{y}</div>'
            last = y
        grid += wall_card(a, a["_sec"])
    grid += '<div class="zve">NO ALBUM IN THIS SECTION FOR THAT YEAR YET</div>'
    global SCOPE
    SCOPE = WALL_CSS + _layout_css(albums)
    years = YEARS[-1][0] + " to " + YEARS[1][0]
    return f"""
    <div class="epz">
      <div class="eph"><div class="crumb"><a href="#">HOME</a> / GALLERY</div><h1 class="h1">Gallery</h1>
        <p>Photos from the lab bench, contest days, campus and work, newest first. Open an album to see every photo with the story behind it.</p></div>
      <div class="est"><div><b>{len(albums)}</b><span>albums</span></div><div><b>{n_photo}</b><span>photos</span></div>
        <div><b>{len(SECTIONS) - 1}</b><span>sections</span></div><div><b>{years}</b><span>years covered</span></div></div>
      <div class="zvf">{radios}
        <div class="zvt"><div class="zvj" role="group" aria-label="Section"><span>SECTION</span>{chips_s}</div>
        <div class="zvj" role="group" aria-label="Year"><span>YEAR</span>{chips_y}</div></div>
        <div class="zvg">{grid}</div>
      </div>
    </div>"""


def page_body():
    if LAYOUT == "wall":
        return wall_body()
    return story_body()


def story_body():
    LB.clear()
    albums = [a for c in G.CHAPTERS for a in c[3]]
    n_photo = sum(len(a["photos"]) for a in albums)
    nav, secs, scope = [], [], []
    for ci, (hid, eb, h2, items) in enumerate(G.CHAPTERS, 1):
        tl = f"--g{ci}"
        scope.append(tl)
        body = P.head(f"{ci:02d}", eb, h2, f"g-{hid}")
        sb = []
        for ai, a in enumerate(items, 1):
            st = f"--h{ci}{ai}"
            scope.append(st)
            body += P.sub(st, f"{ci}.{ai}", SHORT[a["key"]].upper(), album(a))
            sb.append((st, f"{ci}.{ai}", SHORT[a["key"]]))
        nav.append((tl, f"g-{hid}", f"{ci:02d}", eb, sb))
        secs.append(f'<section class="esc" style="view-timeline-name:{tl}">{P.GO("g-" + hid)}{body}</section>')
    idx = '<nav class="eix" aria-label="On this page"><span class="ixh">ON THIS PAGE</span>'
    for k, (tl, hid, n, lab, sb) in enumerate(nav):
        on = " ion" if k == 0 else ""
        sl = "".join(f'<label for="go-{t[2:]}" style="animation-timeline:{t}" class="ixl{" ion" if (k == 0 and j == 0) else ""}"><b>{sn}</b>{s_}</label>'
                     for j, (t, sn, s_) in enumerate(sb))
        idx += (f'<div class="ixg{on}"><label for="go-{hid}" class="ixl{on}" style="animation-timeline:{tl}"><i>{n}</i>{lab}</label>'
                f'<div class="ixs" style="animation-timeline:{tl}"><div>{sl}</div></div></div>')
    idx += "</nav>"
    global SCOPE
    SCOPE = "\n.edw.zgw{timeline-scope:" + ",".join(scope) + "}"
    return f"""
    <div class="epz">
      <div class="eph"><div class="crumb"><a href="#">HOME</a> / GALLERY</div><h1 class="h1">Gallery</h1>
        <p>Photos from the lab bench, contest days, campus and work, each album with the short story behind it.</p></div>
      <div class="est"><div><b>{len(albums)}</b><span>albums</span></div><div><b>{n_photo}</b><span>photos</span></div>
        <div><b>{len(G.CHAPTERS)}</b><span>chapters</span></div><div><b>2023 to 2026</b><span>years covered</span></div></div>
      <div class="edw zgw">{idx}<div>{"".join(secs)}</div></div>
    </div>"""


SCOPE = ""


def body():
    pb = page_body()
    return f"""
  <main class="wrap" style="position:relative;z-index:1">
    <section class="ph">
      <div class="crumb">PROPOSAL / GALLERY PAGE · FOR REVIEW, NOT APPLIED</div>
      <h1 class="h1">Gallery page · in full</h1>
      <p class="lead">Same frame as Education, Research, Experience and Awards. Everything inside the box is the page itself.</p>
    </section>
    <div class="dnote">
      <div><b>SLIDESHOW IN EVERY ALBUM</b>Click any photo: it opens large with its caption and a 03 / 10 counter. Go through the album with the ← → arrows on screen, the keyboard arrow keys, or by clicking the photo; × or a click outside closes it.</div>
      <div><b>ROWS ALWAYS FULL</b>The grid follows the photo count (3, 4, 5, 8, 10 or 15), so no row has a gap. On phone two per row; with an odd count the first photo spans the row.</div>
      <div><b>EVERY PHOTO EDITED</b>Each photo was corrected on its own: contrast stretched, dark shots and night stages lifted, light clarity and colour, then sharpened. Roll number on the DSW crest glass-blurred.</div>
    </div>
    <div class="dopt">{pb}</div>
  </main>
"""


def with_viewers(html):
    """Slideshow viewers go right before </body>, outside <main>, so they sit above the sticky header."""
    i = html.rindex("</body>")
    return html[:i] + '<div class="ssv">' + "".join(LB) + "</div>" + html[i:]


def page(theme, title):
    b = body()
    html = P.H.page(theme, title)
    html = html.replace("<style>", "<style>" + P.EG.CSS + P.CSS + CSS + S.CSS + SCOPE, 1)
    a = html.index("  <!-- Hero: static page backdrop")
    e = html.index("  </main>") + len("  </main>")
    html = html[:a] + b + html[e:]
    html = with_viewers(html)
    return html.replace('<a href="#">Gallery</a>', '<a href="#" class="on" aria-current="page">Gallery</a>', 1)


if __name__ == "__main__":
    import os
    import type_scale as TS
    out = os.environ.get("PORTFOLIO_OUT", "/home/claude/zaid/project")
    for key, name in [("dark", "GalleryProp"), ("dark_blue", "GalleryPropBlue"), ("dark_green", "GalleryPropGreen"),
                      ("light", "GalleryPropLight"), ("light_blue", "GalleryPropLightBlue"), ("light_green", "GalleryPropLightGreen"),
                      ("dark", "GalleryPropMobile")]:
        open(f"{out}/{name}.dc.html", "w").write(TS.apply(page(key, f"Gallery page proposal · {name}")))
    print("gallery proposal written")
