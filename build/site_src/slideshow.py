"""Photo slideshow for any group of photos (Gallery albums, Experience galleries). CSS only, no JS (canvas rule).

How it works
- Each group gets one set of radio buttons (one per photo + a hidden "closed" radio that is checked at first).
  The radios sit fixed at the top-left corner, invisible, so focusing one never scrolls the page.
- A thumbnail is a <label for=radio i>. Clicking it checks radio i (that slide shows) and focuses it.
- Because the focused element is a radio of the group, the keyboard arrows (left/right/up/down) move to the
  previous/next photo natively. Moving past the last photo (or before the first) lands on the "closed" radio,
  which closes the viewer.
- Each slide has PREV / NEXT arrow labels (wrapping round), a CLOSE label, a click-outside backdrop to close,
  a "03 / 10" counter and the caption. Clicking the photo itself goes to the next one.
On the real site (coding stage) the same markup gets a few lines of JS for Esc and swipe.
Class prefix: ss."""

MAX = 30

CSS = """
/* ===== slideshow (prefix ss) ===== */
.ssr{position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none;margin:0}
.sss{display:none;position:fixed;inset:0;z-index:400;align-items:center;justify-content:center;padding:56px 84px 40px}
.sss>.ssb{position:absolute;inset:0;background:rgba(8,10,14,.9);cursor:zoom-out}
.sss figure{position:relative;margin:0;display:flex;flex-direction:column;align-items:center;gap:12px;max-width:min(1200px,100%);z-index:1}
.sss figure label{cursor:pointer;display:block}
.sss img{display:block;max-width:min(1200px,calc(100vw - 168px));max-height:calc(100vh - 170px);border-radius:4px;box-shadow:0 20px 60px rgba(0,0,0,.5);background:#111}
.sss figcaption{font-family:Inter,system-ui,sans-serif;max-width:min(900px,calc(100vw - 168px));text-align:center;font-size:15px;line-height:1.5;color:#E7E9EE}
.sss figcaption b{display:block;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:#A9B0BC;margin-bottom:3px}
.ssa{position:absolute;top:50%;transform:translateY(-50%);z-index:2;width:48px;height:48px;border-radius:50%;border:1px solid rgba(231,233,238,.35);
  display:flex;align-items:center;justify-content:center;color:#E7E9EE;font:500 20px 'IBM Plex Mono',monospace;cursor:pointer;background:rgba(20,23,30,.55);transition:background .25s ease,border-color .25s ease}
.ssa:hover{background:rgba(231,233,238,.14);border-color:#E7E9EE}
.ssp{left:20px}.ssn{right:20px}
.ssx{position:absolute;top:16px;right:22px;z-index:2;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#E7E9EE;cursor:pointer;padding:6px 8px}
.ssz{position:absolute;top:12px;right:108px;z-index:2;display:flex;gap:6px}
.ssq{min-width:34px;height:30px;padding:0 9px;border:1px solid rgba(231,233,238,.35);border-radius:999px;background:rgba(20,23,30,.6);color:#E7E9EE;
  font:600 14px/1 'IBM Plex Mono',monospace;cursor:pointer;transition:background .2s,border-color .2s}
.ssq:hover{background:rgba(231,233,238,.14);border-color:#E7E9EE}
.ssq.ssf{font-size:10px;letter-spacing:.12em}
.sss figure img{transition:transform .15s ease;transform-origin:center center}
.sss figure>label{overflow:hidden;border-radius:4px}   /* a zoomed photo stays inside its frame */
.sss figure img.zz{cursor:grab;touch-action:none}
.ssk{position:absolute;top:20px;left:24px;z-index:2;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#A9B0BC}
.ssi{display:block;max-width:720px;margin:12px auto 0;padding-top:12px;border-top:1px solid rgba(231,233,238,.18);text-align:left;font-size:14px;line-height:1.6;color:#C9CED8}
.sss figure:has(.ssi) img{max-height:calc(100vh - 340px)}
.ssi strong{display:block;font:600 16px/1.3 'Space Grotesk',sans-serif;color:#F4F5F7;margin-bottom:4px}
.ssl{display:inline-block;margin-top:8px;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:#F0A08F;border-bottom:1px dotted #F0A08F}
.ssi em{display:block;margin-top:6px;font:600 10px 'IBM Plex Mono',monospace;font-style:normal;letter-spacing:.1em;color:#A9B0BC}
@media (max-width:760px){
  .ssi{font-size:13px;max-height:26vh;overflow:auto}
  .sss figure:has(.ssi) img{max-height:38vh!important}
  .sss{padding:52px 10px 24px}
  .sss img{max-width:calc(100vw - 20px);max-height:calc(100vh - 210px)}
  .sss figcaption{max-width:calc(100vw - 24px);font-size:14px}
  .ssa{top:auto;bottom:22px;transform:none;width:44px;height:44px}
  .ssp{left:calc(50% - 56px)}.ssn{right:calc(50% - 56px)}
  .sss figure{margin-bottom:62px}
  .ssk{display:none}
  .ssz{top:14px;left:14px;right:auto}
}
/* album overview (mode grid or both): every photo at a glance before the one-by-one viewer (proposal 23 Dec) */
.ssgv{display:none;position:fixed;inset:0;z-index:400;overflow:auto;padding:64px 40px 48px;background:rgba(8,10,14,.97);font-family:Inter,system-ui,sans-serif}
.ssg>input.ssgr:checked~.ssgv{display:block}
.ssgv>.ssb{position:fixed;inset:0;cursor:zoom-out}
.ssgv .ssgh{position:relative;z-index:1;max-width:1180px;margin:0 auto 18px;display:flex;justify-content:space-between;gap:24px;align-items:flex-end;
  padding-bottom:14px;border-bottom:1px solid rgba(231,233,238,.18)}
.ssgv .ssgh .ssi{margin:0;padding:0;border:0;max-width:760px}
.ssgv .ssgh .ssi strong{font-size:22px}
.ssgv .ssi .ssl{display:table}.ssgv .ssi{max-height:none!important;overflow:visible!important}
.ssgv .ssgn{flex:none;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#A9B0BC;white-space:nowrap}
.ssgt{position:relative;z-index:1;max-width:1180px;margin:0 auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}
.ssgt label{position:relative;display:block;aspect-ratio:1/1;overflow:hidden;border-radius:4px;cursor:zoom-in;background:#14171e}
.ssgt img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .4s ease,filter .4s ease;filter:saturate(.95)}
.ssgt label:hover img{transform:scale(1.04);filter:none}
.ssgt i{position:absolute;left:6px;bottom:6px;font:600 9.5px 'IBM Plex Mono',monospace;font-style:normal;letter-spacing:.08em;color:#F4F5F7;
  background:rgba(10,12,16,.6);padding:2px 5px;border-radius:3px}
.ssall{position:absolute;top:14px;left:50%;transform:translateX(-50%);z-index:2;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;
  color:#E7E9EE;cursor:pointer;padding:6px 12px;border:1px solid rgba(231,233,238,.35);border-radius:999px;background:rgba(20,23,30,.6);white-space:nowrap}
.ssall:hover{background:rgba(231,233,238,.14);border-color:#E7E9EE}
/* filmstrip (mode strip or both): small photos under the viewer, the current one marked */
.ssfs{display:none;position:fixed;left:0;right:0;bottom:0;z-index:401;gap:6px;padding:10px 16px 12px;overflow-x:auto;justify-content:safe center;
  background:linear-gradient(rgba(8,10,14,0),rgba(8,10,14,.9) 30%);scrollbar-width:thin}
.ssg:has(>input.ssph:checked)>.ssfs{display:flex}
.ssfs label{position:relative;flex:none;width:64px;height:48px;border-radius:3px;overflow:hidden;cursor:pointer;opacity:.55;outline:2px solid transparent;
  outline-offset:-2px;transition:opacity .2s,outline-color .2s}
.ssfs label:hover{opacity:.9}
.ssfs img{width:100%;height:100%;object-fit:cover;display:block}
.ssg.ssfm .sss{padding-bottom:104px}
.ssg.ssfm .sss img{max-height:calc(100vh - 240px)}
.ssg.ssfm .sss figure:has(.ssi) img{max-height:calc(100vh - 410px)}
@media (max-width:420px){.ssa2{display:none}}
@media (max-width:1100px){.ssgt{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:760px){
  .ssgv{padding:56px 10px 32px}
  .ssgv .ssgh{flex-direction:column;align-items:flex-start;gap:6px}
  .ssgv .ssgh .ssi strong{font-size:18px}
  .ssgt{gap:3px;grid-template-columns:repeat(3,minmax(0,1fr))}
  /* phone top bar: smaller zoom buttons and labels so nothing overlaps (Zaid 23 Dec) */
  .ssz{gap:4px}.ssq{min-width:30px;height:28px;padding:0 7px;font-size:12px}.ssq.ssf{font-size:9px;letter-spacing:.08em}
  .ssall{top:14px;left:auto;right:102px;transform:none;padding:6px 9px;letter-spacing:.06em}
  .ssfs{padding:8px 10px 10px;justify-content:flex-start}
  .ssfs label{width:52px;height:40px}
  .ssg.ssfm .sss{padding-bottom:70px}
  .ssg.ssfm .ssa{bottom:76px!important}
  .ssg.ssfm .sss figure{margin-bottom:118px}
  .ssg.ssfm .sss img{max-height:calc(100vh - 290px)}
}
""" + "".join(f".ssg>input:nth-of-type({k}):checked~.sss:nth-of-type({k}){{display:flex}}"
              f".ssg>input:nth-of-type({k}):checked~.ssfs>label:nth-child({k}){{opacity:1;outline-color:#F4F5F7}}" for k in range(1, MAX + 1)) + "\n"


def group(gid, items, tag="", intro="", mode="viewer"):
    """items: [(src, caption)]. Returns (labels_for, html):
    labels_for(i) -> the radio id a thumbnail label must point at; html -> radios + slides (put it once per group).
    intro: optional html shown under the caption of the first photo only (Gallery: the album title and its story).
    mode: "viewer" (photos one by one), "grid" (an overview of every photo first; the intro sits there; labels_for("g") opens it),
    "strip" (a row of small photos under the viewer), "both" (overview and row)."""
    n = len(items)
    assert n <= MAX
    rid = lambda i: f"ss-{gid}-{i}"
    radios = "".join(f'<input type="radio" class="ssr" name="ss-{gid}" id="{rid(i)}" tabindex="-1">' for i in range(n))
    grid, strip = mode in ("grid", "both"), mode in ("strip", "both")
    radios = radios.replace('class="ssr"', 'class="ssr ssph"')
    if grid:   # after the photo radios: the arrow key past the last photo lands on the overview
        radios += f'<input type="radio" class="ssr ssgr" name="ss-{gid}" id="{rid("g")}" tabindex="-1">'
    radios += f'<input type="radio" class="ssr" name="ss-{gid}" id="{rid("x")}" checked tabindex="-1">'
    back = rid("g") if grid else rid("x")
    import re
    slides = ""
    for i, (src, cap) in enumerate(items):
        txt = re.sub(r"<[^>]+>", "", cap).replace('"', "&quot;")     # attributes take the caption without its links
        prev, nxt = rid((i - 1) % n), rid((i + 1) % n)
        count = f"{tag + ' · ' if tag else ''}{i + 1:02d} / {n:02d}"
        slides += (f'<div class="sss" role="dialog" aria-label="{txt}"><label class="ssb" for="{back}" aria-hidden="true"></label>'
                   f'<span class="ssk">{count}</span><label class="ssx" for="{rid("x")}">CLOSE ×</label>'
                   + (f'<label class="ssall" for="{rid("g")}">▦ ALL<span class="ssa2"> PHOTOS</span></label>' if grid else "")
                   + (f'<label class="ssa ssp" for="{prev}" aria-label="Previous photo">←</label><label class="ssa ssn" for="{nxt}" aria-label="Next photo">→</label>' if n > 1 else "")
                   + '<span class="ssz" role="group" aria-label="Zoom"><button type="button" class="ssq" data-z="1" aria-label="Zoom in">+</button>'
                   '<button type="button" class="ssq" data-z="-1" aria-label="Zoom out">−</button><button type="button" class="ssq ssf" data-z="0" aria-label="Fit the photo">FIT</button></span>'
                   + f'<figure><label for="{nxt if n > 1 else rid("x")}"><img src="{src}" alt="{txt}"></label>'
                   f'<figcaption><b>{count}</b>{cap}{intro if (intro and i == 0 and not grid) else ""}</figcaption></figure></div>')
    extra = ""
    if grid:
        tiles = "".join(f'<label for="{rid(i)}"><img src="{src}" alt="{re.sub(r"<[^>]+>", "", cap).replace(chr(34), "&quot;")}" loading="lazy"><i>{i + 1:02d}</i></label>'
                        for i, (src, cap) in enumerate(items))
        extra += (f'<div class="ssgv ssth" role="dialog" aria-label="All photos"><label class="ssb" for="{rid("x")}" aria-hidden="true"></label>'
                  f'<label class="ssx" for="{rid("x")}" style="position:fixed">CLOSE ×</label>'
                  f'<div class="ssgh">{intro}<span class="ssgn">{tag + " · " if tag else ""}{n} PHOTOS</span></div><div class="ssgt">{tiles}</div></div>')
    if strip:
        extra += ('<div class="ssfs ssth" aria-label="All photos">'
                  + "".join(f'<label for="{rid(i)}" title="{i + 1:02d}"><img src="{src}" alt="" loading="lazy"></label>' for i, (src, _) in enumerate(items))
                  + "</div>")
    return rid, f'<div class="ssg{" ssfm" if strip else ""}">{radios}{slides}{extra}</div>'


_LBX = None


def from_lightboxes(html, groups):
    """Turn single-photo lightboxes (input.elbc + label.elb, used on Education, Awards and Research) into slideshows.
    groups: [(gid, tag, [lightbox ids in order])]. Groups with one photo stay as they are.
    The thumbnails keep their markup; only their for="..." moves to the slideshow radios."""
    import re
    global _LBX
    _LBX = _LBX or re.compile(r'<input type="checkbox" class="elbc" id="([^"]+)"><label class="elb" for="\1">'
                              r'<img src="([^"]+)" alt="([^"]*)"><span>CLOSE ×</span></label>')
    boxes = {m.group(1): (m.group(0), m.group(2), m.group(3)) for m in _LBX.finditer(html)}
    viewers = ""
    for gid, tag, lids in groups:
        lids = [l for l in lids if l in boxes]
        if len(lids) < 2:
            continue
        rid, viewer = group(gid, [(boxes[l][1], boxes[l][2]) for l in lids], tag)
        for i, l in enumerate(lids):
            html = html.replace(boxes[l][0], "", 1)
            html = html.replace(f'for="{l}"', f'for="{rid(i)}"')
        viewers += viewer
    if viewers:      # viewers go before </body>, outside <main>, so they sit above the sticky header
        if ".ssr{" not in html:
            html = html.replace("</style>", CSS + "</style>", 1)
        i = html.rindex("</body>")
        html = html[:i] + viewers + html[i:]
    return html
