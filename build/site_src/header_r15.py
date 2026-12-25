"""Round 15 (accepted 25 Dec as option 2): the logo, CV, gear and menu boxes as machined plates, and a gear that keeps turning.
The plates are filled with the solid page colour, so the outline stays crisp (Zaid 25 Dec: the logo looked foggy).

  both  the gear button shows two meshing gears turning slowly all the time (the small one faster, the other way,
        in the ratio of their teeth); the accent colour when hovered or open; still when the device asks for less motion
  1     drawing marks: no closed boxes; each of the three sits inside four corner marks, like the PORTFOLIO REV label
        and the bracket buttons
  2     machined plates: boxes with two 45 degree chamfered corners; the gear sits in a hex nut outline
"""
import os, re

# big gear: 10 teeth, small gear: 6 teeth (dashes on a thick ring); the small one turns 10/6 as fast, the other way
# Each gear is its own small svg, turned as a whole about the gear centre, so the browser turns it on the graphics
# card and never repaints the frosted header (before 25 Dec the gears were groups inside one svg: a repaint every frame).
# Both svgs keep the old 30 x 25 box and 26 x 22 view, stacked, so the picture is the same as before.
_G1 = ('<circle cx="9" cy="12.6" r="6.1" fill="none" stroke="currentColor" stroke-width="2.3" stroke-dasharray="1.75 2.08"/>'
       '<circle cx="9" cy="12.6" r="4.5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="9" cy="12.6" r="1.3" fill="currentColor"/>')
_G2 = ('<circle cx="19.5" cy="6.4" r="3.6" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="1.65 2.12"/>'
       '<circle cx="19.5" cy="6.4" r="2.3" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="19.5" cy="6.4" r=".8" fill="currentColor"/>')
GEARS = ('<span class="mg" aria-hidden="true">'
         f'<svg class="g1" width="30" height="25" viewBox="0 0 26 22">{_G1}</svg>'
         f'<svg class="g2" width="30" height="25" viewBox="0 0 26 22">{_G2}</svg></span>')

MOTION = """
.zh .mg{position:relative;display:inline-block;width:30px;height:25px;vertical-align:middle}
.zh .mg svg{position:absolute;left:0;top:0;display:block;will-change:transform}
.zh .hset .hsb .mg svg{transition:none;transform:none}
/* the gear centres in the 30 x 25 box (view scaled by 25/22, centred across) */
.zh .mg .g1{transform-origin:10.455px 14.318px;animation:mgA 12s linear infinite}
.zh .mg .g2{transform-origin:22.386px 7.273px;animation:mgB 7.2s linear infinite}
@keyframes mgA{to{transform:rotate(360deg)}}
@keyframes mgB{to{transform:rotate(-360deg)}}
@media (prefers-reduced-motion:reduce){.zh .mg .g1,.zh .mg .g2{animation:none}}
.zh .hsb{width:40px}
/* the plates have no border, so the old border flash on the logo box (zBox) shows nothing: stop it */
.zh .brand i{animation:none}
"""

# four L-shaped corner marks drawn with gradients (no extra markup)
def _corners(c, l=7, t=1.5):
    g = f"linear-gradient({c},{c})"
    return ",".join([f"{g} left top/{l}px {t}px", f"{g} left top/{t}px {l}px", f"{g} right top/{l}px {t}px", f"{g} right top/{t}px {l}px",
                     f"{g} left bottom/{l}px {t}px", f"{g} left bottom/{t}px {l}px", f"{g} right bottom/{l}px {t}px",
                     f"{g} right bottom/{t}px {l}px"]) + ";background-repeat:no-repeat"

OPT1 = """
.zh .brand i{border:0!important;border-radius:0;background:%(cs)s}
.zh .brand:hover i,.zh .brand:focus-visible i{background:%(ca)s!important}
.zh .hdr .cvbtn,.zh .hsb,.zh .hdr .menu{border:0!important;border-radius:0;background:%(cl)s}
.zh .hdr .cvbtn:hover,.zh .hset:hover .hsb,.zh .hset:focus-within .hsb,.zh .hdr .menu:hover{background:%(ca)s}
""" % {"cs": _corners("var(--strong)", 8, 1.5), "ca": _corners("var(--acc)", 8, 2), "cl": _corners("var(--line2)", 7, 1.5)}

CH = "polygon(7px 0,100% 0,100% calc(100% - 7px),calc(100% - 7px) 100%,0 100%,0 7px)"
HEX = "polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)"
OPT2 = """
.zh .brand i,.zh .hdr .cvbtn,.zh .hsb,.zh .hdr .menu{position:relative;isolation:isolate;border:0!important;border-radius:0;background:transparent}
.zh .brand i::before,.zh .hdr .cvbtn::before,.zh .hsb::before,.zh .hdr .menu::before{content:"";position:absolute;inset:0;z-index:-2;background:var(--line2);clip-path:%(ch)s;transition:background .2s}
.zh .brand i::after,.zh .hdr .cvbtn::after,.zh .hsb::after,.zh .hdr .menu::after{content:"";position:absolute;inset:1.5px;z-index:-1;background:var(--bg);clip-path:%(ch)s}
.zh .brand i::before{background:var(--strong)}
.zh .brand:hover i::before,.zh .hdr .cvbtn:hover::before,.zh .hset:hover .hsb::before,.zh .hset:focus-within .hsb::before,.zh .hdr .menu:hover::before{background:var(--acc)}
.zh .hsb{width:42px;height:34px}
.zh .hsb::before,.zh .hsb::after{clip-path:%(hex)s}
""" % {"ch": CH, "hex": HEX}


def apply(html):
    v = os.environ.get("ZH_R15", "2")      # accepted by Zaid 25 Dec: option 2 (machined plates); ZH_R15=off for the old boxes
    if v not in ("1", "2"):
        return html
    h = html
    # the gear button: meshing gears in place of the single gear
    h = re.sub(r'(<button class="hsb"[^>]*>)<svg width="18".*?</svg>', lambda m: m.group(1) + GEARS, h, count=1, flags=re.S)
    css = MOTION + (OPT1 if v == "1" else OPT2)
    i = h.rfind("</style>")
    return h[:i] + css + h[i:] if i >= 0 else h
