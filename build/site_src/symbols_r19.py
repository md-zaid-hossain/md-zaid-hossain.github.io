"""Common symbols on two kinds of labels (round 19, accepted 25 Dec).

  ON THIS PAGE   a list symbol (three lines with bullets) before the words, on the desktop side rail and the phone strip
  Filters        a filter (funnel) symbol before SECTION and YEAR (Gallery) and CATEGORY (Projects)
Both drawn as thin line icons in the label's own colour, so they follow every theme.
"""
import os, re

LIST = ('<svg class="sym" viewBox="0 0 14 14" aria-hidden="true"><circle cx="2" cy="3" r="1.1" fill="currentColor"/>'
        '<circle cx="2" cy="7" r="1.1" fill="currentColor"/><circle cx="2" cy="11" r="1.1" fill="currentColor"/>'
        '<path d="M5 3h8M5 7h8M5 11h6" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>')
FUNNEL = ('<svg class="sym" viewBox="0 0 14 14" aria-hidden="true"><path d="M1.5 2h11l-4.2 5.1v4.4l-2.6 1.3V7.1z" fill="none" '
          'stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>')

CSS = """
.zh .sym{width:12px;height:12px;flex:none;display:inline-block;vertical-align:-1px;margin-right:7px}
.zh .eix .ixh{display:flex;align-items:center}
.zh .zvj>span{gap:0}
.zh .pq .fl::before{content:none!important}
.zh .pq .flk{display:flex;align-items:center;padding:0 10px;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:var(--muted);
  background:var(--surface2);box-shadow:1px 0 0 var(--line2)}
@media (max-width:760px){.zh .sym{width:11px;height:11px;margin-right:6px}}
"""


def apply(html):
    if os.environ.get("ZH_R19", "1") != "1":      # accepted by Zaid 25 Dec; ZH_R19=0 for no symbols
        return html
    h = html.replace('<span class="ixh">ON THIS PAGE</span>', f'<span class="ixh">{LIST}ON THIS PAGE</span>')
    h = re.sub(r'(<div class="zvj"[^>]*><span>)([A-Z]+)(</span>)', lambda m: m.group(1) + FUNNEL + m.group(2) + m.group(3), h)
    if 'class="pq' in h:
        h = h.replace('<div class="fl">', f'<div class="fl"><span class="flk">{FUNNEL}CATEGORY</span>', 1)
    i = h.rfind("</style>")
    return h[:i] + CSS + h[i:] if i >= 0 else h
