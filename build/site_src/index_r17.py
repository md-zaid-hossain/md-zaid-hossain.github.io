"""The ON THIS PAGE index on phones and tablets (960 px and narrower), round 17, accepted 25 Dec as A. The desktop side rail stays as it is.

  A  RULED STRIP  like the accepted Gallery filter: a ruled strip with an ON THIS PAGE label row and equal cells
                  (one row on tablets, two columns on phones); no fixed highlight, a line draws in on hover or tap
  B  INDEX TABLE  like a drawing list: a small ruled table, one row per section (number, title), the current row
                  marked by an accent bar at its left edge
"""
import os

A = """
@media (max-width:960px){
  .zh .eix{display:flex!important;flex-direction:row!important;flex-wrap:wrap!important;gap:0!important;padding:0!important;border:1px solid var(--line2)!important;
    border-radius:6px;background:var(--surface);overflow:hidden;margin-bottom:28px}
  .zh .eix .ixh{display:flex!important;align-items:center;width:100%;padding:7px 12px!important;font:600 11px 'IBM Plex Mono',monospace!important;letter-spacing:.14em;
    color:var(--muted);background:var(--surface2);box-shadow:0 1px 0 var(--line2);opacity:1}
  /* equal cells: one row on tablets, two columns on phones (Zaid 25 Dec) */
  .zh .eix .ixg>.ixl{position:relative;flex:1 1 0;min-width:0;display:flex!important;align-items:flex-start;gap:8px;border:0!important;border-radius:0!important;margin:0!important;
    padding:10px 12px 11px!important;box-shadow:-1px 0 0 var(--line),0 -1px 0 var(--line);background:transparent!important;
    font:600 11.5px/1.45 'IBM Plex Mono',monospace!important;letter-spacing:.06em!important;color:var(--body)!important;transition:color .2s,background-color .2s}
  .zh .eix .ixg>.ixl i{color:var(--muted);opacity:1;flex:none}
  /* no fixed highlight; on hover or tap a line draws in from the left, like the Gallery filter */
  .zh .eix .ixg>.ixl::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform .3s ease}
  .zh .eix .ixg>.ixl:hover,.zh .eix .ixg>.ixl:active{color:var(--strong)!important;background:var(--surface2)!important}
  .zh .eix .ixg>.ixl:hover::after,.zh .eix .ixg>.ixl:active::after,.zh .eix .ixg>.ixl:focus-visible::after{transform:scaleX(1)}
}
@media (max-width:760px){
  .zh .eix .ixg>.ixl{flex:1 1 50%;padding:9px 10px 10px!important;font-size:11px!important}
}
"""

B = """
@media (max-width:960px){
  .zh .eix{display:grid!important;grid-template-columns:1fr;gap:0!important;padding:0!important;border:1px solid var(--line2)!important;border-radius:6px;
    background:var(--surface);overflow:hidden;margin-bottom:28px;max-width:560px}
  .zh .eix .ixh{display:flex!important;justify-content:space-between;padding:8px 14px!important;font:600 11px 'IBM Plex Mono',monospace!important;letter-spacing:.14em;
    color:var(--muted);background:var(--surface2);border-bottom:1px solid var(--line2);opacity:1}
  .zh .eix .ixh::after{content:"SECTION";letter-spacing:.14em}
  .zh .eix .ixg{display:block!important}
  .zh .eix .ixg>.ixl{display:grid!important;grid-template-columns:34px minmax(0,1fr) auto;align-items:center;margin:0!important;padding:10px 14px 10px 12px!important;
    border:0!important;border-left:2px solid transparent!important;border-radius:0!important;border-top:1px solid var(--line)!important;
    font:600 11.5px 'IBM Plex Mono',monospace!important;letter-spacing:.06em!important}
  .zh .eix .ixg:first-of-type>.ixl{border-top:0!important}
  .zh .eix .ixg>.ixl i{color:var(--muted);opacity:1}
  .zh .eix .ixg>.ixl::after{content:"→";font-family:'Inter',sans-serif;color:var(--muted)}
  .zh .eix .ixg>.ixl.ion{border-left-color:var(--acc)!important}
}
@media (max-width:760px){
  .zh .eix .ixg>.ixl{padding:9px 12px 9px 10px!important;font-size:11px!important}
}
"""


# Gallery album cards: a clearer hover (Zaid 25 Dec: the card is not highlighted enough)
GH = """
.zh .zvc{transition:border-color .3s ease,box-shadow .3s ease,transform .3s ease}
.zh .zvc:hover{border-color:var(--acc);transform:translateY(-3px);box-shadow:0 18px 36px rgba(0,0,0,.30),0 0 0 1px var(--acc)}
.zh .zvc:hover .zvm img{transform:scale(1.045);filter:none}
.zh .zvh{position:relative}
.zh .zvh::after{content:"";position:absolute;left:0;right:0;top:-1px;height:2px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform .45s ease}
.zh .zvc:hover .zvh::after{transform:scaleX(1)}
.zh .zvc:hover .zvb h3{color:var(--acc-t)}
@media (prefers-reduced-motion:reduce){.zh .zvc:hover{transform:none}}
"""


# round 18 (accepted 25 Dec): smaller index text on phones
R18 = """
@media (max-width:760px){
  .zh .eix .ixg>.ixl{font-size:10.5px!important;letter-spacing:.03em!important;line-height:1.4!important;padding:8px 9px 9px!important;gap:6px}
  .zh .eix .ixh{font-size:10.5px!important;padding:6px 9px!important}
}
"""


def apply(html):
    v = os.environ.get("ZH_R17", "A").upper()      # accepted by Zaid 25 Dec: A, plus the Gallery album hover; ZH_R17=off for the old look
    if v not in ("A", "B"):
        return html
    css = (A if v == "A" else B) + GH + (R18 if os.environ.get("ZH_R18", "1") == "1" else "")      # R18 accepted 25 Dec
    i = html.rfind("</style>")
    return html[:i] + css + html[i:] if i >= 0 else html
