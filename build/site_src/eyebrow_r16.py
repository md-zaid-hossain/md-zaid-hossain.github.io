"""Section numbers and the About mark (round 16, accepted 25 Dec as option 1 with Zaid's additions). About becomes section 00, so every section head has the same mark.

  1  PLATE    the number on a small machined plate (chamfered corners, like the header) with a white pinion on its corner;
             the line after it is a thin roller-chain path; a gear keeps rolling along it: forward until it fades out,
             a rest, slowly back to the start, a rest, and again; the pinion turns with it (Zaid 25 Dec)
  2  GEAR     the number inside a gear ring that turns slowly, the line a plain fade
  3  DATUM    a centre mark (circle and cross, as on a drawing) before the number, the line a dimension line with end ticks
"""
import os, re

GEAR = ('<svg class="ebg" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="17" fill="none" stroke="currentColor" '
        'stroke-width="3" stroke-dasharray="3.2 3.47"/><circle cx="20" cy="20" r="14.6" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>')
DATUM = ('<svg class="ebx" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.4"/>'
         '<path d="M11 1.5v6M11 14.5v6M1.5 11h6M14.5 11h6" stroke="currentColor" stroke-width="1.4"/><circle cx="11" cy="11" r="1.4" fill="currentColor"/></svg>')

PINION = ('<svg class="ebp" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.4" fill="none" stroke="currentColor" '
          'stroke-width="2" stroke-dasharray="1.6 1.86"/><circle cx="6" cy="6" r="2.6" fill="none" stroke="currentColor" stroke-width="1.1"/></svg>')
RUNNER = ('<i class="ebw" aria-hidden="true"><i class="ebc"><svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="5.6" fill="none" stroke="currentColor" '
          'stroke-width="2.2" stroke-dasharray="1.8 2.2"/><circle cx="8" cy="8" r="3.7" fill="none" stroke="currentColor" stroke-width="1.3"/>'
          '<circle cx="8" cy="8" r="1.1" fill="currentColor"/></svg></i></i>')
ROLL_JS = ("<script>(function(){function set(){document.querySelectorAll('.eb').forEach(function(e){var l=e.querySelector('.ebl');"
           "if(!l)return;var d=Math.max(0,l.clientWidth-16);e.style.setProperty('--gr',(d/63*360).toFixed(0)+'deg');"
           "e.style.setProperty('--pr',(-d/42*360).toFixed(0)+'deg')})}set();addEventListener('resize',set)})();</script>")
RUN_JS = ("<script>(function(){if(!('IntersectionObserver' in window))return;var io=new IntersectionObserver(function(es){es.forEach(function(e){"
          "if(e.isIntersecting){e.target.classList.add('run');io.unobserve(e.target)}})},{threshold:.6});"
          "document.querySelectorAll('.eb').forEach(function(x){io.observe(x)})})();</script>")
CHAIN = ("background:radial-gradient(circle,var(--line2) 0 1.2px,transparent 1.6px) 0 50%/7px 9px repeat-x,"
         "linear-gradient(var(--line2),var(--line2)) 0 calc(50% - 2.5px)/100% 1px no-repeat,"
         "linear-gradient(var(--line2),var(--line2)) 0 calc(50% + 2.5px)/100% 1px no-repeat;height:14px;align-self:center;position:relative;"
         "-webkit-mask-image:linear-gradient(90deg,#000 30%,transparent 96%);mask-image:linear-gradient(90deg,#000 30%,transparent 96%)")
CH = "polygon(6px 0,100% 0,100% calc(100% - 6px),calc(100% - 6px) 100%,0 100%,0 6px)"
RULER = ("background:repeating-linear-gradient(90deg,var(--line2) 0 1px,transparent 1px 8px) left bottom/100% 6px no-repeat,"
         "linear-gradient(var(--line2),var(--line2)) left bottom/100% 1px no-repeat;height:7px;align-self:center;"
         "-webkit-mask-image:linear-gradient(90deg,#000 40%,transparent);mask-image:linear-gradient(90deg,#000 40%,transparent)")
DIM = ("background:linear-gradient(var(--line2),var(--line2)) left center/100% 1px no-repeat,"
       "linear-gradient(var(--line2),var(--line2)) left center/1px 9px no-repeat,linear-gradient(var(--line2),var(--line2)) right center/1px 9px no-repeat;"
       "height:9px;align-self:center")


def css(n, s=".zh"):
    if n == "1":
        return f"""
{s} .eb .ebn{{position:relative;isolation:isolate;display:inline-grid;place-items:center;min-width:40px;height:30px;padding:0 9px;border-radius:0;background:transparent;
  font:700 14px/1 'IBM Plex Mono',monospace;letter-spacing:.04em;color:var(--on-acc)}}
{s} .eb .ebn::before{{content:"";position:absolute;inset:0;z-index:-1;background:var(--acc);clip-path:{CH}}}
{s} .eb .ebn .ebp{{position:absolute;right:-5px;top:-5px;width:12px;height:12px;color:var(--strong)}}
{s} .eb .ebl{{{CHAIN}}}
/* the runner rides on a carrier as long as the line less one gear; the carrier slides by transform only (no layout,
   no repaint), from one gear width short of the start (translate -100%) to the end (0) */
{s} .eb .ebw{{position:absolute;left:0;right:16px;top:50%;height:16px;margin-top:-8px;will-change:transform}}
{s} .eb .ebc{{position:absolute;left:100%;top:0;width:16px;height:16px;color:var(--acc-t);will-change:transform}}
{s} .eb .ebc svg{{display:block;width:100%;height:100%}}
{s} .eb .ebw{{animation:ebRun 18s infinite}}
{s} .eb .ebc{{animation:ebRoll 18s infinite}}
{s} .eb .ebn .ebp{{animation:ebTurn 18s infinite}}
/* forward along the chain until it fades out, a rest, then slowly back, a rest, again (Zaid 25 Dec).
   The gear rolls without slipping: it turns once for every 63 px it travels (9 teeth on the 7 px chain pitch);
   site script sets --gr (gear turn) and --pr (pinion turn, 6 teeth) from the real line length. Left and turn share
   the same keyframes and easing, so speed and turning stay in step at every moment. */
{s} .eb{{--gr:5500deg;--pr:-8250deg}}
@media (max-width:760px){{{s} .eb{{--gr:1300deg;--pr:-1950deg}}}}
@keyframes ebRun{{0%,5.5%{{transform:translateX(-100%);animation-timing-function:ease-in-out}}
  44.5%,55.5%{{transform:translateX(0);animation-timing-function:ease-in-out}}94.5%,100%{{transform:translateX(-100%)}}}}
@keyframes ebRoll{{0%,5.5%{{transform:rotate(0);animation-timing-function:ease-in-out}}
  44.5%,55.5%{{transform:rotate(var(--gr));animation-timing-function:ease-in-out}}94.5%,100%{{transform:rotate(0)}}}}
@keyframes ebTurn{{0%,5.5%{{transform:rotate(0);animation-timing-function:ease-in-out}}
  44.5%,55.5%{{transform:rotate(var(--pr));animation-timing-function:ease-in-out}}94.5%,100%{{transform:rotate(0)}}}}
@media (prefers-reduced-motion:reduce){{{s} .eb .ebw{{animation:none!important;transform:translateX(-100%)}}{s} .eb .ebc,{s} .eb .ebn .ebp{{animation:none!important}}}}
@media (max-width:760px){{{s} .eb .ebn{{min-width:34px;height:26px;padding:0 7px;font-size:12px}}{s} .eb .ebn .ebp{{width:10px;height:10px;right:-4px;top:-4px}}}}
"""
    if n == "2":
        return f"""
{s} .eb .ebn{{position:relative;display:inline-grid;place-items:center;width:40px;height:40px;padding:0;border-radius:0;background:transparent;
  font:700 13px/1 'IBM Plex Mono',monospace;color:var(--acc-t)}}
{s} .eb .ebn .ebg{{position:absolute;inset:0;width:100%;height:100%;color:var(--acc);animation:ebSpin 30s linear infinite}}
{s} .eb:hover .ebn .ebg{{animation-duration:8s}}
@keyframes ebSpin{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion:reduce){{{s} .eb .ebn .ebg{{animation:none}}}}
{s} .eb .ebl{{height:1px}}
@media (max-width:760px){{{s} .eb .ebn{{width:34px;height:34px;font-size:11.5px}}}}
"""
    return f"""
{s} .eb .ebn{{display:inline-flex;align-items:center;gap:8px;padding:0;border-radius:0;background:transparent;
  font:700 15px/1 'IBM Plex Mono',monospace;letter-spacing:.04em;color:var(--acc-t)}}
{s} .eb .ebn .ebx{{width:22px;height:22px;color:var(--acc)}}
{s} .eb .ebt{{padding-left:12px;border-left:1px solid var(--line2)}}
{s} .eb .ebl{{{DIM}}}
@media (max-width:760px){{{s} .eb .ebn{{font-size:13px;gap:6px}}{s} .eb .ebn .ebx{{width:18px;height:18px}}{s} .eb .ebt{{padding-left:9px}}}}
"""


def markup(h, n):
    # About's diamond becomes section 00
    h = h.replace('<span class="ebd"></span>', '<span class="ebn">00</span>')
    if n == "1":
        h = re.sub(r'<span class="ebn">(\d\d)</span>', lambda m: f'<span class="ebn">{PINION}{m.group(1)}</span>', h)
        h = h.replace('<span class="ebl"></span>', f'<span class="ebl">{RUNNER}</span>')
    if n == "2":
        h = re.sub(r'<span class="ebn">(\d\d)</span>', lambda m: f'<span class="ebn">{GEAR}{m.group(1)}</span>', h)
    elif n == "3":
        h = re.sub(r'<span class="ebn">(\d\d)</span>', lambda m: f'<span class="ebn">{DATUM}{m.group(1)}</span>', h)
    return h


def apply(html):
    n = os.environ.get("ZH_R16", "1")      # accepted by Zaid 25 Dec: option 1 with pinion, chain and rolling gear; ZH_R16=off for the old marks
    if n not in ("1", "2", "3"):
        return html
    h = markup(html, n)
    if n == "1" and "</body>" in h:
        h = h.replace("</body>", ROLL_JS + "</body>", 1)
    i = h.rfind("</style>")
    return h[:i] + css(n) + h[i:] if i >= 0 else h
