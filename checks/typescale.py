"""Design token check on the built site with Playwright (Chromium).
Every page at 1440 and 390 px: small mono labels, card titles and card corners must use the token sizes
in build/site_src/tokens.py. Prints each size that is off, with an example, and the number of problems.
  python3 checks/typescale.py dist            (fails when something is off)
  python3 checks/typescale.py dist --report   (prints only)"""
import functools, glob, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

DIST = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "dist")
REPORT = "--report" in sys.argv

MONO = {11, 12, 13.5, 16.5}                 # small mono labels; bigger mono text (numbers) is free
TITLES = {"desktop": {15, 16, 18, 21}, "phone": {15, 16.5, 18}}
ROUND_OK = {12, 14}                         # card corners that should be 10 px now
SKIP = ".qg, .ssv, .ssgv, svg, .ftr, footer, header, .sheet, .csheet .em, .csheet .plk, .eth.rth2, nav.eix"
# Gantt chart, viewers, drawings, page chrome, phone rows sized to fit one line (contact sheet, Education rows),
# and the ON THIS PAGE index (10.5 px on phones, Zaid 25 Dec)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, BrokenPipeError):
            pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=DIST))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_address[1]}"
pages = sorted("/" + os.path.relpath(p, DIST).replace("index.html", "") for p in glob.glob(f"{DIST}/**/index.html", recursive=True))

JS = """([skip]) => {
  const out = {mono: [], title: [], round: []};
  const name = e => e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\\s+/)[0] : '');
  const shown = e => { const b = e.getBoundingClientRect(); const s = getComputedStyle(e); return b.width > 0 && b.height > 0 && s.visibility !== 'hidden' && +s.opacity > 0; };
  document.querySelectorAll('main *').forEach(e => {
    if (e.closest(skip) || !shown(e)) return;
    const s = getComputedStyle(e), px = Math.round(parseFloat(s.fontSize) * 2) / 2;
    if (!e.children.length && e.textContent.trim() && s.fontFamily.includes('Mono') && px < 15.5) out.mono.push([px, name(e) + ' < ' + name(e.parentElement)]);
    if (/^H[34]$/.test(e.tagName)) out.title.push([px, name(e) + ' < ' + name(e.parentElement)]);
    const b = e.getBoundingClientRect();
    if (s.borderTopStyle !== 'none' && s.borderTopWidth !== '0px' && b.width > 200 && b.height > 60) out.round.push([parseFloat(s.borderTopLeftRadius), name(e)]);
  });
  return out;
}"""

problems, seen = 0, {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for kind, w, h in (("desktop", 1440, 900), ("phone", 390, 844)):
        pg = br.new_page(viewport={"width": w, "height": h})
        for route in pages:
            pg.goto(base + route, wait_until="load")
            r = pg.evaluate(JS, [SKIP])
            bad = [("mono", px, ex) for px, ex in r["mono"] if px not in MONO]
            bad += [("title", px, ex) for px, ex in r["title"] if px not in TITLES[kind]]
            bad += [("corner", px, ex) for px, ex in r["round"] if px in ROUND_OK]
            for what, px, ex in bad:
                k = (kind, what, px, ex)
                if k not in seen:
                    seen[k] = route
                problems += 1
        pg.close()
    br.close()
srv.shutdown()
for (kind, what, px, ex), route in sorted(seen.items()):
    print(f"{kind:7} {what:6} {px:>5} px  {ex}  ({route})")
print(f"{problems} problems")
sys.exit(0 if REPORT or problems == 0 else 1)
