"""Round 20 (accepted 25 Dec): the Projects CATEGORY filter and the search box work (until then they only looked like
controls). ZH_R20=0 turns it off.

  CATEGORY   each chip shows only its projects and carries its count, as the Gallery filter does; the featured
             EV station counts as Competition; "+17 more" shows with All only
  Search     a real text box: every word typed must appear in the card (title, part number, software, output,
             and the featured card's brief); it works together with the chosen category
  Nothing    a short line with a button to show all again
Without JavaScript every card stays on show, as before.
"""
import os, re
from collections import Counter

CSS = """
.zh .pq [data-g].zoff{display:none!important}
.zh .pq .srch{cursor:text}
.zh .pq .srch:focus-within{border-color:var(--acc)}
.zh .pq .srch input{flex:1;min-width:0;height:100%;padding:0;border:0;background:transparent;color:var(--fg);font:inherit;outline:0}
.zh .pq .srch input::placeholder{color:var(--muted);opacity:1}
.zh .pq .srch input::-webkit-search-cancel-button{filter:grayscale(1);opacity:.6;cursor:pointer}
.zh .pq .fb em{margin-left:6px}
.zh .pq .pnone{grid-column:1/-1;margin:8px 0 0;padding:28px 0;border-top:1px solid var(--line2);border-bottom:1px solid var(--line2);
  text-align:center;font:500 12px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:var(--muted)}
.zh .pq .pnone button{margin-left:10px;padding:0 0 2px;border:0;border-bottom:1px solid var(--acc);background:none;color:var(--acc-t);font:inherit;letter-spacing:inherit;cursor:pointer}
"""

JS = """<script>(function(){var r=document.querySelector('.pq');if(!r)return;
var chips=[].slice.call(r.querySelectorAll('.fb[data-f]')),cards=[].slice.call(r.querySelectorAll('[data-g]')),
inp=r.querySelector('.srch input'),none=r.querySelector('.pnone'),f='all';
cards.forEach(function(c){c._t=c.textContent.toLowerCase().replace(/\\s+/g,' ')});
function run(){var q=inp?inp.value.toLowerCase().trim():'',w=q?q.split(/\\s+/):[],n=0;
cards.forEach(function(c){var g=c.getAttribute('data-g'),ok=g==='more'?(f==='all'&&!q):((f==='all'||g===f)&&w.every(function(x){return c._t.indexOf(x)>=0}));
c.classList.toggle('zoff',!ok);if(ok&&g!=='more')n++});if(none)none.hidden=n>0}
chips.forEach(function(b){b.addEventListener('click',function(){f=b.getAttribute('data-f');
chips.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false')});run()})});
if(inp)inp.addEventListener('input',run);
if(none)none.querySelector('button').addEventListener('click',function(){if(inp)inp.value='';chips[0].click()});})();</script>"""


def apply(html):
    if os.environ.get("ZH_R20", "1") != "1":
        return html
    if '<div class="pgrid2">' not in html or 'class="fb' not in html or 'class="pq' not in html:
        return html
    import build_projects as BP
    groups = [p[2] for p in BP.PROJECTS]
    n = Counter(groups)
    n["competition"] += 1                      # the featured EV station
    h = html
    for k, lbl, cnt in BP.FILTERS:
        num = cnt if k == "all" else str(n.get(k, 0))
        h = re.sub(r'<button type="button" class="fb( on)?">' + re.escape(lbl) + r'(<em>[^<]*</em>)?</button>',
                   lambda m: f'<button type="button" class="fb{m.group(1) or ""}" data-f="{k}" aria-pressed="{"true" if m.group(1) else "false"}">'
                             f'{lbl}<em>{num}</em></button>', h, count=1)
    # cards in the grid, in the same order as PROJECTS
    i = h.index('<div class="pgrid2">')
    head, tail = h[:i], h[i:]
    it = iter(groups)
    tail = re.sub(r'<a class="card pc', lambda m: f'<a data-g="{next(it, "self")}" class="card pc', tail)
    tail = tail.replace('<a class="more-card"', '<a data-g="more" class="more-card"', 1)
    tail = tail.replace('<div class="pgrid2">', '<div class="pgrid2"><p class="pnone" hidden>NO PROJECT MATCHES.'
                        '<button type="button">SHOW ALL PROJECTS</button></p>', 1)
    head = head.replace('<article class="card feat">', '<article data-g="competition" class="card feat">', 1)
    head = re.sub(r'<div class="srch">(<svg.*?</svg>)<span>Search projects…</span></div>',
                  r'<label class="srch">\1<input type="search" placeholder="Search projects…" aria-label="Search projects" autocomplete="off" spellcheck="false"></label>',
                  head, count=1, flags=re.S)
    h = head + tail
    h = h.replace("</body>", JS + "</body>", 1)
    j = h.rfind("</style>")
    return h[:j] + CSS + h[j:] if j >= 0 else h
