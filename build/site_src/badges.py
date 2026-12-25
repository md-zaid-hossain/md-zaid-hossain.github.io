"""Section number badges (the "01" in front of each section label).
Proposal 22 Dec (Zaid: the plain filled numbers look generic, give them an engineering feel).
STYLE picks one look for the whole site:
  "bA" balloon: the item balloon of an engineering drawing, a ringed number with a short leader line
  "bB" hex nut: the number inside a hexagon outline
  "bC" routing sheet: operation numbers as on a process routing sheet, OP 10, OP 20 and so on
  ""   the old filled number
Added by type_scale.apply after the type scale, so sizes here are px."""
import os, re

STYLE = os.environ.get("ZH_BADGE", "")   # Zaid 22 Dec: keep the old filled numbers for now, look again later

CSS = {
    "bA": """
.zh .eb .ebn{position:relative;display:inline-grid;place-items:center;width:34px;height:34px;padding:0;border:1.5px solid var(--acc);border-radius:50%;
  background:var(--surface);color:var(--acc-t);font:600 13px/1 'IBM Plex Mono',monospace;letter-spacing:.02em;margin-right:12px;flex:none}
.zh .eb .ebn::after{content:"";position:absolute;left:calc(100% + 1.5px);top:50%;width:11px;height:1.5px;margin-top:-.75px;background:var(--acc)}
.zh .eb .ebn::before{content:"";position:absolute;left:calc(100% + 11px);top:50%;width:5px;height:5px;margin-top:-2.5px;border-radius:50%;background:var(--acc)}
@media (max-width:760px){.zh .eb .ebn{width:30px;height:30px;margin-right:10px}.zh .eb .ebn::after{width:9px}.zh .eb .ebn::before{left:calc(100% + 9px)}}
""",
    "bB": """
.zh .eb .ebn{position:relative;display:inline-grid;place-items:center;width:40px;height:35px;padding:0;background:none;border-radius:0;
  color:var(--acc-t);font:600 13px/1 'IBM Plex Mono',monospace;letter-spacing:.02em;isolation:isolate;flex:none}
.zh .eb .ebn::before,.zh .eb .ebn::after{content:"";position:absolute;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)}
.zh .eb .ebn::before{inset:0;background:var(--acc);z-index:-2}
.zh .eb .ebn::after{inset:1.5px 1.8px;background:var(--surface2);z-index:-1}
@media (max-width:760px){.zh .eb .ebn{width:36px;height:31px}}
""",
    "bC": """
.zh .eb .ebn{display:inline-flex;align-items:stretch;padding:0;border:1.5px solid var(--acc);border-radius:4px;background:var(--surface);
  color:var(--acc-t);font:600 13px/1 'IBM Plex Mono',monospace;overflow:hidden;flex:none}
.zh .eb .ebn i{font-style:normal;display:grid;place-items:center;padding:0 6px;background:var(--acc);color:var(--on-acc);font-size:10px;letter-spacing:.1em}
.zh .eb .ebn b{display:grid;place-items:center;padding:7px 8px;font-weight:600}
@media (max-width:760px){.zh .eb .ebn b{padding:6px 7px}.zh .eb .ebn i{padding:0 5px;font-size:9px}}
""",
}


def apply(html, style=None):
    s = STYLE if style is None else style
    if not s:
        return html
    if s == "bC":   # 01 -> OP 10, 02 -> OP 20 ...
        html = re.sub(r'<span class="ebn">(\d+)</span>', lambda m: f'<span class="ebn"><i>OP</i><b>{int(m.group(1)) * 10}</b></span>', html)
    return html.replace("</style>", CSS[s] + "</style>", 1)
