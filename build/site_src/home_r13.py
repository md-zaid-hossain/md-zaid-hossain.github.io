"""Home ordered for a PhD supervisor, and easier to read on the phone (round 13, accepted 25 Dec).

  Hero       SEEKING as the first row of the facts table (funded PhD, IE or OR); a PUBLICATIONS button next to DOWNLOAD CV
  Profiles   the six profile tiles become one slim row (icon beside the name)
  Stats      05 publications · 02 Q1 journal articles · 03 first-author papers
  About      the NOW row (already in the hero facts) becomes RESEARCH FOCUS; LOOKING FOR stays
  Order      About (above the profile row and stats), 01 Research, 02 Experience, 03 Education, 04 Projects, 05 Skills, 06 Credentials, 07 Contact
  Research   two lines under the title that tie the papers together
  Phone      small labels 12 px, author lines in the body colour
"""
import os, re

ON = os.environ.get("ZH_R13", "1") == "1"      # accepted by Zaid 25 Dec; ZH_R13=0 shows the old Home order

SEEK_ROW = '<span class="k ks">SEEKING</span><span>Funded PhD · <em>IE or OR</em></span>'
BTN_PUB = '<a class="bkb" href="/research/"><s></s><s></s><s></s><s></s><span>PUBLICATIONS</span><i>→</i></a>'

STATS = '''<section class="stats" aria-label="Highlights">
      <a class="st" href="/research/"><span class="ar" aria-hidden="true">→</span><div class="n">05</div><div class="l">PUBLICATIONS</div><div class="s">2 journal · 3 conference</div></a>
      <a class="st" href="/research/"><span class="ar" aria-hidden="true">→</span><div class="n">02</div><div class="l">Q1 JOURNAL ARTICLES</div><div class="s">Results in Engineering · Array</div></a>
      <a class="st" href="/research/"><span class="ar" aria-hidden="true">→</span><div class="n">03</div><div class="l">FIRST-AUTHOR PAPERS</div><div class="s">1 journal · 2 IEEE conference</div></a>
    </section>'''

FOCUS_ROW = ('<div><span class="k">RESEARCH FOCUS</span><span class="v">Optimization for manufacturing</span>'
             '<span class="s">with data, machine learning and ergonomics</span></div>')

RES_NOTE = ('<p class="rnote">Data and models that support decisions in industrial operations: '
            'worker safety on garment sewing lines, factory safety monitoring, shutdowns on polluted days and energy dispatch.</p>')

CSS = """
/* round 13 proposal */
.deg3 .ks{color:var(--acc-t)!important}
.hin .ctas{display:flex;flex-wrap:wrap;gap:12px}
.rnote{margin:-6px 0 22px;max-width:820px;font-size:16.5px;line-height:1.65;color:var(--body)}
@media (min-width:761px){
  .zh .hab{margin-top:8px}
  .zh .pl{--ls:.5;margin-top:44px}
  .zh .stats{margin-top:14px}
  .zh .stats .st{padding:12px 44px 12px 20px;column-gap:14px}
  .zh .stats .st .n{font-size:28px;min-width:1.6em}
  .zh .stats .st .l{font-size:12px}
  .zh .stats .st .s{font-size:13.5px;margin-top:2px;line-height:1.4}
  .zh .pl .plc{flex-direction:row;gap:10px;padding:12px 10px}
  .zh .pl .plg{height:22px}
  .zh .pl .pll{font-size:11px}
}
@media (max-width:760px){
  .zh .pl{--ls:.6}
  .zh .pl .plc{padding:12px 6px 10px;gap:8px}
  .zh .pl .plg{height:24px}
  .zh .pll,.zh .qloc,.zh .pc .spec .k,.zh .cgrid .cr .v,.zh .rcl .rmt,.zh .rcl .rlk a,.zh .ph2,.zh .ph2 b,.zh .ph2 .cat,
  .zh .scard .k,.zh .xl .dt,.zh .hrw .k{font-size:12px!important}
  .zh .rcl .rau{color:var(--body)!important}
}
.zh .rcl .rau{color:var(--body)}
"""


def _cut(h, start_marker, end="</section>"):
    a = h.find(start_marker)
    if a < 0:
        return h, ""
    e = h.find(end, a) + len(end)
    return h[:a] + h[e:], h[a:e]


def apply(html):
    if not ON:
        return html
    h = html
    # hero: the PhD line under the intro, and a second button
    # the PhD goal as the first row of the hero facts table, quiet like CURRENTLY (Zaid 25 Dec: the separate line was too loud)
    h = h.replace('<div class="deg deg3">', '<div class="deg deg3">' + SEEK_ROW, 1)
    h = re.sub(r'(<div class="ctas">\s*)(<a class="bkb" href="[^"]*"><s></s><s></s><s></s><s></s><span>DOWNLOAD CV</span><i>↓</i></a>)',
               lambda m: m.group(1) + m.group(2) + "\n          " + BTN_PUB, h, count=1)
    # stats
    h = re.sub(r'<section class="stats" aria-label="Highlights">.*?</section>', lambda m: STATS, h, count=1, flags=re.S)
    # About: NOW becomes RESEARCH FOCUS
    h = re.sub(r'(<div class="hrw">)<div><span class="k">NOW</span>.*?</div>', lambda m: m.group(1) + FOCUS_ROW, h, count=1, flags=re.S)
    # cut the sections out, then put them back in the new order
    h, creds = _cut(h, '<section class="creds"')
    h, edu = _cut(h, '<section class="sec" aria-labelledby="s-edu">')
    h, exp = _cut(h, '<section class="sec" aria-labelledby="s-exp">')
    h, res = _cut(h, '<section class="sec" aria-labelledby="s-research">')
    h, prj = _cut(h, '<section class="sec" aria-labelledby="s-projects">')
    h, skl = _cut(h, '<section class="sec" aria-labelledby="s-skills">')
    if not all((creds, edu, exp, res, prj, skl)):
        return html
    num = lambda s, n: re.sub(r'<span class="ebn">\d\d</span>', f'<span class="ebn">{n}</span>', s, count=1)
    res = num(res, "01")
    res = re.sub(r'(<h2 class="h2" id="s-research">.*?</div></div>)', lambda m: m.group(1) + "\n      " + RES_NOTE, res, count=1, flags=re.S)
    exp, edu, prj, skl = num(exp, "02"), num(edu, "03"), num(prj, "04"), num(skl, "05")
    # credentials become a numbered section like the others
    cg = creds[creds.find('<div class="cgrid">'):creds.rfind("</section>")]
    creds = ('<section class="sec" aria-labelledby="s-creds">\n      <div class="sh">\n'
             '        <div class="eb"><span class="ebn">06</span><span class="ebt">CREDENTIALS</span><span class="ebl"></span></div>\n'
             '        <div class="shr"><h2 class="h2" id="s-creds">Credentials and honors</h2>\n'
             '        <a class="more" href="/awards/">All awards →</a>\n      </div></div>\n      ' + cg + '</section>')
    block = "\n\n    ".join((res, exp, edu, prj, skl, creds))
    a = h.find('<section class="hab"')
    e = h.find("</section>", a) + len("</section>")
    hab = h[a:e]
    h = h[:a] + block + h[e:]
    # About right after the hero, above the profile row and the stats (Zaid 25 Dec)
    s0 = h.find('<section class="stats"')
    s1 = h.find("</section>", s0) + len("</section>")
    h = h[:s1] + "\n\n    " + h[s1:]
    p0 = h.find('<nav class="pl"')
    h = h[:p0] + hab + "\n\n    " + h[p0:]
    h = h.replace('<span class="ebn">06</span><span class="ebt">CONTACT</span>', '<span class="ebn">07</span><span class="ebt">CONTACT</span>', 1)
    i = h.find("</style>")
    return h[:i] + CSS + h[i:]
