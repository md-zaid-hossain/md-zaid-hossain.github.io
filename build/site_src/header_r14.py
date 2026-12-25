"""Desktop header, round 14 (accepted 25 Dec as B and C together): 1180 px and wider; the phone header stays.
The gear panel is frosted glass (Zaid 25 Dec).

  all   header 64 px tall (was 72); CV, accent and theme in one slim group after a thin divider:
        CV in mono 12 px, 30 px tall; the accent and theme switches drawn at 80 % of their size
  A     menu links as they are (Inter), only the controls slimmer
  B     menu links in mono capitals like the drawing labels, and a ruler line of ticks under the header
  C     accent and theme fold into one gear button that opens a small panel; the right side is just CV and the gear
  BC    B and C together (Zaid's pick, 25 Dec)
"""
import os, re

GEAR = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="7.2" fill="none" '
        'stroke="currentColor" stroke-width="3.2" stroke-dasharray="2.7 2.35"/><circle cx="12" cy="12" r="2.6" fill="none" '
        'stroke="currentColor" stroke-width="1.6"/></svg>')

SLIM = """
@media (min-width:761px){.zh .hdr .wrap{height:64px}}
@media (min-width:1180px){
  .zh .hact{gap:8px}
  .zh .hact::before{content:"";width:1px;height:22px;background:var(--line2);margin-right:8px}
  .zh .hdr .cvbtn{height:30px;padding:0 11px;gap:6px;border-radius:6px;font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.08em}
  .zh .hdr .cvbtn svg{width:13px;height:13px}
  .zh .hact>.sw,.zh .hact>.tog{zoom:.8}
}
"""
B_CSS = """
.zh .hdr{background-image:repeating-linear-gradient(90deg,var(--line2) 0 1px,transparent 1px 24px);background-size:100% 5px;
  background-repeat:no-repeat;background-position:left bottom}
@media (min-width:1180px){
  .zh .nav{gap:24px}
  .zh .nav a{font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--body)}
  .zh .nav a.on,.zh .nav a:hover{color:var(--strong)}
}
"""
C_CSS = """
/* the gear and its panel at every width (Zaid 25 Dec: the same header on phone, tablet and desktop) */
.hset{position:relative;display:flex;align-items:center}
.hsb{display:inline-flex;align-items:center;justify-content:center;width:34px;height:32px;border:1px solid var(--line2);border-radius:6px;
  background:transparent;color:var(--body);cursor:pointer;transition:color .2s,border-color .2s}
.hsb svg{transition:transform .6s ease}
.hset:hover .hsb,.hset:focus-within .hsb{color:var(--acc-t);border-color:var(--acc)}
.hset:hover .hsb svg,.hset:focus-within .hsb svg{transform:rotate(60deg)}
.hsp{display:grid;grid-template-columns:auto auto;align-items:center;gap:12px 16px;position:absolute;right:0;top:calc(100% + 10px);z-index:30;padding:14px 16px;
  border:1px solid var(--line2);border-radius:10px;background:linear-gradient(var(--surface2),var(--surface2)),color-mix(in srgb,var(--bg) 84%,transparent);
  -webkit-backdrop-filter:blur(18px) saturate(150%);backdrop-filter:blur(18px) saturate(150%);
  box-shadow:0 16px 34px rgba(0,0,0,.30),inset 0 1px 0 rgba(255,255,255,.07);
  opacity:0;visibility:hidden;transform:translateY(-4px);transition:opacity .2s,transform .2s,visibility .2s}
.hset:hover .hsp,.hset:focus-within .hsp{opacity:1;visibility:visible;transform:none}
.hsk{display:block;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:var(--muted)}
.zh .hsp .sw,.zh .hsp .tog{display:flex!important;zoom:.85;justify-self:end}
.zh .hdr .menu{width:34px!important;height:32px!important;border-radius:6px}
@media (min-width:1180px){
  .zh .nav{gap:24px}
  .zh .nav a{font-size:14.5px}
}
@media (max-width:1179px){
  .zh .hact{gap:8px}
}
"""


def apply(html):
    v = os.environ.get("ZH_R14", "BC").upper()      # accepted by Zaid 25 Dec: B and C together; ZH_R14=off shows the old header
    if v not in ("A", "B", "C", "BC"):
        return html
    h = html
    css = SLIM + (C_CSS if "C" in v else "") + (B_CSS if "B" in v else "")
    if "C" in v:
        a = h.find('<div class="hact">')
        e = h.find("</header>", a)
        part = h[a:e]
        sw = re.search(r'<div class="sw .*?</span></div>', part, flags=re.S)
        tg = re.search(r'<div class="tog .*?</span></div>', part, flags=re.S)
        if sw and tg and sw.end() <= tg.start():
            new = (part[:sw.start()] + '<div class="hset"><button class="hsb" type="button" aria-label="Accent colour and theme">' + GEAR +
                   '</button><div class="hsp"><span class="hsk">ACCENT</span>' + sw.group(0) + '<span class="hsk">THEME</span>' +
                   tg.group(0) + '</div></div>' + part[tg.end():])
            h = h[:a] + new + h[e:]
    i = h.rfind("</style>")
    return h[:i] + css + h[i:] if i >= 0 else h
