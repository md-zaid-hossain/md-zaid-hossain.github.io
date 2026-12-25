"""About page (proposal 24 Dec, Zaid chose option C: a short About block on Home and this page; About first in the menu).
Same page frame as Education and Research (page head, stats strip, sticky index). Words from Zaid's own answers (24 Dec);
no intake date on the PhD line. A portrait comes later (Zaid will send it). Class prefix ab."""
import build_edu_detail_prop as P
import people as PL

CSS = """
/* ===== About page (prefix ab) ===== */
.edw.abw{timeline-scope:--a1,--a2,--a3,--a4,--a5}
.abt p{margin:14px 0 0;max-width:780px;font-size:16.5px;line-height:1.72;color:var(--body)}
.abt p:first-child{margin-top:4px}
.abt p b{color:var(--strong);font-weight:600}
.abt h3{margin:26px 0 0;font:600 18px/1.35 'Space Grotesk',sans-serif;color:var(--strong)}
.abt h3 small{display:block;margin-bottom:4px;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:var(--acc-t)}
.abq{margin:22px 0 0;max-width:780px;padding:16px 20px;border:1px solid var(--line2);border-left:3px solid var(--acc);border-radius:0 10px 10px 0;background:var(--surface)}
.abq b{display:block;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:var(--muted);margin-bottom:6px}
.abq span{font:600 19px/1.4 'Space Grotesk',sans-serif;color:var(--strong)}
.abg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:18px}   /* wide card, then two: rows stay full */
.abg>div{border:1px solid var(--line);border-radius:10px;background:var(--surface);padding:16px 18px}
.abg>div b{display:block;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:var(--acc-t)}
.abg>div h4{margin:6px 0 0;font:600 16px/1.35 'Space Grotesk',sans-serif;color:var(--strong)}
.abg>div p{margin:8px 0 0;font-size:14px;line-height:1.6;color:var(--body)}
.abg>div.w{grid-column:1/-1}
.abk{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:30px;padding-top:18px;border-top:1px solid var(--line)}
.abk a{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted);border-bottom:1px dotted var(--line2);padding-bottom:1px;transition:color .25s,border-color .25s}
.abk a:hover{color:var(--acc-t);border-bottom-color:var(--acc-t)}
@media (max-width:760px){.abt p{font-size:15px;line-height:1.68}.abg{grid-template-columns:1fr}.abq span{font-size:17px}}
"""

KIBRIA = PL.names("Md. Golam Kibria", wrap=lambda x: f'<span style="white-space:nowrap">{x}</span>')
BORHAN = PL.names("Borhan Ul Arif", wrap=lambda x: f'<span style="white-space:nowrap">{x}</span>')
TONOY = PL.names("Tonoy Chowdhury", wrap=lambda x: f'<span style="white-space:nowrap">{x}</span>')

S1 = """<div class="abt">
<p>Two things always pulled at me. One was how a company actually runs: how work flows through it, how its supply chain holds together,
where the cost hides, and how its operations could run in the best possible way. The other was mechanical design and the making of things.</p>
<p>Industrial and Production Engineering at KUET gave me both: <b>manufacturing and machines</b> on one side, <b>management, supply chain and
operations research</b> on the other. I chose it because together they let me understand an industry first, and then improve it. My M.Sc. in
Industrial Engineering and Management, in the same department, goes further down the second path.</p>
</div>"""

S2 = f"""<div class="abt">
<h3><small>FABLAB KUET · STUDENT OPERATOR · 2024 TO 2025</small>Scheduling the machines</h3>
<p>Alongside my classes I gave my time to FabLab KUET, to build my own skills. In project season many students needed 3D prints, laser-cut
parts and CNC parts at once, and the lab was open only from 8 am to 5 pm. Every job had its own deadline: one student needed a part
urgently, another had a week or two, another a month. I estimated each print's time in the slicer, set the quality and strength each part
really needed, and planned the order of jobs so the open hours were used well and the deadlines held. When a machine broke down, I came
between classes to troubleshoot it and put the plan back on track.</p>
<p>Looking back, it was <b>a scheduling problem with due dates, limited machine hours and breakdowns</b>: the kind of operations research
problem I now want to study properly.</p>
<h3>Designs that could not be made</h3>
<p>Many designs could not be made as drawn. Some had no allowances; some expected strength the material could not give. I sat with each
student, found out what the part really had to do, fixed the design for fabrication and had it ready for them.</p>
<h3>A store anyone can use</h3>
<p>I also put the lab's stock in order. Tools, filament and many kinds of electrical and electronic components were listed, every shelf and
drawer was numbered, and each item got a fixed place by that number, so that someone who had never been in the lab could find it from the
list alone. All of it taught me that <b>a plan only works if it survives the machine and the person who uses it.</b></p>
<h3><small>IAT, BUET · FAB LAB PROGRAM ENGINEER · SINCE JUL 2026</small>Keeping a whole lab ready</h3>
<p>Now I look after the fab lab at IAT, BUET, under the HEAT project. I install, calibrate, maintain and troubleshoot its 3D printers, CNC
machines, laser cutters, PCB tools, oscilloscopes and AI and IoT kits, with routine calibration and preventive maintenance. I help students,
researchers and entrepreneurs design, build and test their prototypes, run hands-on training sessions and workshops, and keep the lab on its
safety standards and SOPs: a makerspace where people want to come and make things.</p>
</div>"""

S3 = f"""<div class="abt">
<h3><small>ERGONOMICS · B.SC. THESIS</small>The people on the line</h3>
<p>Bangladesh's garment factories employ hundreds of thousands of workers who repeat the same motions all day. My supervisor, {KIBRIA},
showed me how that turns into musculoskeletal disorders. My thesis asked how to sort sewing operators by risk, so they can be kept in a
safe zone. It was published in Results in Engineering in 2026.</p>
<h3><small>ADDITIVE MANUFACTURING</small>How settings decide strength</h3>
<p>Manufacturing Process I and II made me curious about how process settings decide a part's quality. In 3D printing that question is very
direct: the infill pattern and density decide how strong a part is. With {TONOY} I am testing how four print settings change the bending
strength, surface roughness and hardness of PLA.</p>
<h3><small>DECISIONS UNDER UNCERTAINTY</small>A model is judged by the decision it changes</h3>
<p>With {BORHAN} I tested whether a better calibrated load forecast changes a factory battery's plan. It mostly did not. That taught me to
judge a model by the decision it changes, not by its accuracy alone.</p>
</div>"""

S4 = """<div class="abt">
<p>In my M.Sc. I took <b>Stochastic Decision Models</b>, <b>Numerical Methods for Optimization</b> and <b>Computer Integrated Manufacturing
Systems</b>, and the courses I take next will be in optimization too.</p>
<p>I want a strong command of optimization and machine learning, and to use operations research to make manufacturing processes, and whole
industrial operations, more efficient. That is why I want to do a PhD in optimization: to become an expert in it, and to make that
expertise useful to industry and to the people who work in it.</p>
<div class="abq"><b>LOOKING FOR</b><span>A funded PhD in Industrial Engineering or Operations Research</span></div>
</div>"""

S5 = """<div class="abg">
<div class="w"><b>DINING MANAGER · AMAR EKUSHEY HALL, KUET · OCT 2024</b><h4>My first real optimization problem</h4>
<p>Every day I planned meals for 180 to 280 students: a menu that would not bore them, a monthly feast that was a treat but easy on the
stomach, and a fixed budget in taka split across rice, oil, onions and vegetables, so that nothing ran short and nothing went to waste.</p></div>
<div><b>CAD CONTESTS</b><h4>Leading the team</h4>
<p>I led my team: when the problem arrived I split the work by each teammate's strengths and decided what I would take on myself.
We came back with three national championships.</p></div>
<div><b>HALL AND MOSQUE COMMITTEES · 2024</b><h4>Decisions for a community</h4>
<p>How the hall is run, and how its community programmes are planned and carried out.</p></div>
</div>"""

SECS = [("--a1", "why", "01", "WHY INDUSTRIAL ENGINEERING", "Understand an industry, then improve it", S1),
        ("--a2", "lab", "02", "WHAT THE LAB TAUGHT ME", "A plan has to survive the machine", S2),
        ("--a3", "res", "03", "WHERE MY RESEARCH COMES FROM", "Three questions behind my work", S3),
        ("--a4", "next", "04", "WHAT I WANT TO WORK ON", "Optimization, for industry and its people", S4),
        ("--a5", "more", "05", "BEYOND THE DESK", "Where I first used it", S5)]


def page_body():
    idx = '<nav class="eix" aria-label="On this page"><span class="ixh">ON THIS PAGE</span>'
    for k, (tl, hid, n, lab, _, _) in enumerate(SECS):
        on = " ion" if k == 0 else ""
        idx += f'<div class="ixg{on}"><label for="go-{hid}" class="ixl{on}" style="animation-timeline:{tl}"><i>{n}</i>{lab}</label></div>'
    idx += "</nav>"
    secs = "".join(f'<section class="esc" style="view-timeline-name:{tl}">{P.GO(hid)}{P.head(n, lab, h2, hid)}{body}</section>'
                   for tl, hid, n, lab, h2, body in SECS)
    links = ('<div class="abk"><a href="#">DOWNLOAD CV</a><a href="https://scholar.google.com/citations?user=Fu6JmxIAAAAJ" target="_blank" rel="noopener">GOOGLE SCHOLAR ↗</a>'
             '<a href="https://orcid.org/0009-0003-3301-3609" target="_blank" rel="noopener">ORCID ↗</a>'
             '<a href="https://www.linkedin.com/in/md-zaid-hossain" target="_blank" rel="noopener">LINKEDIN ↗</a><a href="#">CONTACT →</a></div>')
    return f"""
    <div class="epz">
      <div class="eph"><div class="crumb"><a href="#">HOME</a> / ABOUT</div><h1 class="h1">About</h1>
        <p>Industrial engineer from Bangladesh. I want factories, and the decisions that run them, to work better: with optimization, data, and a feel for how things are actually made.</p></div>
      <div class="est"><div><b>B.Sc.</b><span>IPE, KUET</span></div><div><b>M.Sc.</b><span>IEM, KUET · ongoing</span></div>
        <div><b>5</b><span>papers</span></div><div><b>Dhaka</b><span>Bangladesh</span></div></div>
      <div class="edw abw">{idx}<div>{secs}{links}</div></div>
    </div>"""


def body():
    return f"""
  <main class="wrap" style="position:relative;z-index:1">
    <div class="epg">{page_body()}</div>
  </main>
"""


def about_page(theme, title):
    html = P.H.page(theme, title)
    html = html.replace("<style>", "<style>" + P.EG.CSS + P.CSS + CSS, 1)
    a = html.index("  <!-- Hero: static page backdrop")
    e = html.index("  </main>") + len("  </main>")
    html = html[:a] + body() + html[e:]
    return html.replace('<a href="#">About</a>', '<a href="#" class="on" aria-current="page">About</a>', 1)
