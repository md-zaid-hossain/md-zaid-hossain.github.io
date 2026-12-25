#!/usr/bin/env python3
"""Home 03 RESEARCH: calm citation list (approved by Zaid 2026-11-18, option A).
Year · type line · title · venue · full author list (only Zaid in bold) · journal metrics · quiet links.
Journal metrics: Impact Factor (JCR) and CiteScore (Scopus), June 2026 releases. Update once a year."""

import people as PL
ME = "Md. Zaid Hossain"
PUBS = [  # year, kind, tier, first author?, title, venue, publisher, authors, doi, impact factor, citescore
    ("2026", "JOURNAL", "Q1", True,
     "Leakage-controlled machine learning for work-related musculoskeletal disorder risk classification among garment sewing-machine operators",
     "Results in Engineering 32 (2026) 113789", "Elsevier", "Md. Zaid Hossain, M. G. Kibria, B. U. Arif, S. H. Ratul",
     "10.1016/j.rineng.2026.113789", "9.4", "8.8"),
    ("2026", "JOURNAL", "Q1", False,
     "A simulation-based context-aware multimodal ML framework for proactive worker safety monitoring in resource-constrained factories",
     "Array 31 (2026) 101198", "Elsevier", "N. Morshed, M. S. I. Seam, Md. Zaid Hossain, M. A. Amin",
     "10.1016/j.array.2026.101198", "5.3", "10.1"),
    ("2026", "CONFERENCE", "IEEE", True,
     "Higher Peak-Conditional Coverage Can Be Operationally Inert in Forecast-Driven Battery Dispatch",
     "14th ICECE 2026 · BUET, Dhaka", "IEEE Xplore, in press", "Md. Zaid Hossain, B. U. Arif",
     None, None, None),
    ("2025", "CONFERENCE", "IEEE", True,
     "AI-Driven Early Warning System for Industrial Shutdowns on High-Risk Pollution Days: A Case Study on Dhaka Air Quality",
     "IEEE QPAIN 2025 · BAUST, Saidpur", "IEEE", "Md. Zaid Hossain, N. Morshed, S. I. Seam",
     "10.1109/QPAIN66474.2025.11171883", None, None),
    ("2025", "CONFERENCE", "IEOM", False,
     "SOP-Driven Improvements in Efficiency, Quality and On-Time Delivery: Evidence from Bangladesh's RMG Sewing Industry",
     "8th IEOM Bangladesh International Conference · Dhaka", "IEOM Society",
     "M. T. H. Irfan, M. I. Hossain, Md. Zaid Hossain, N. Morshed, M. S. I. Seam",
     "10.46254/BA08.20250288", None, None),
]
PDF = {"10.46254/BA08.20250288": "https://ieomsociety.org/proceedings/bangladesh2025/288.pdf"}
# papers without a DOI yet (ICECE 2026: presented, IEEE Xplore record not out): their own links instead of DOI and PDF
NODOI = {"Higher Peak-Conditional Coverage Can Be Operationally Inert in Forecast-Driven Battery Dispatch":
         [("POSTER ↗", "/media/research/res-icece-poster.pdf"), ("DETAILS →", "/research/#icece")]}
# Zaid 21 Nov 2026 (option B): one NOW row with both studies; the FDM PLA study links to its study page
ONGOING = [("FDM print settings and the bending, surface roughness and hardness of PLA, with Tonoy Chowdhury.", "#"),
           ("Explainable ML for cardiovascular disease prediction: a systematic multi-paradigm benchmark.", None)]
METRIC_NOTE = "IF · Journal Impact Factor (JCR) &nbsp;·&nbsp; CITESCORE · Scopus &nbsp;·&nbsp; 2026 RELEASES"

CSS = """
/* ===== 03 Research: calm citation list ===== */
.rcl{border:1px solid var(--line2);border-radius:12px;background:var(--surface);padding:6px 12px}
.rcl .rit{display:grid;grid-template-columns:70px 1fr auto;gap:0 24px;padding:18px 12px;border-bottom:1px solid var(--line);border-radius:8px;transition:background .25s ease}
.rcl .rit:last-of-type{border-bottom-color:transparent}
.rcl .ryr{font:600 13px 'IBM Plex Mono',monospace;color:var(--muted);padding-top:1px;transition:color .25s ease}
.rcl .rtg{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.rcl .rtg em{font-style:normal;color:var(--acc-t)}
.rcl h3{font-size:16px;line-height:1.4;margin:6px 0 0;max-width:780px;transition:transform .25s ease}
.rcl .rvn{font-size:13.5px;color:var(--body);margin-top:6px}
.rcl .rau{font-size:13.5px;color:var(--muted);line-height:1.45;margin-top:2px}
.rcl .rau b{color:var(--strong);font-weight:600}
.rcl .rrs{display:flex;flex-direction:column;align-items:flex-end;gap:12px;align-self:start}
.rcl .rmt{display:flex;gap:14px;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.rcl .rmt span{display:inline-flex;align-items:baseline;gap:6px}
.rcl .rmt b{font:500 12.5px 'IBM Plex Mono',monospace;letter-spacing:.02em;color:var(--body);transition:color .25s ease}
.rcl .rit:hover .rmt b{color:var(--strong)}
.rcl .rlk{display:flex;gap:14px;align-items:flex-start}
.rcl .rlk a{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted);border-bottom:1px dotted var(--line2);padding-bottom:1px;transition:color .25s ease,border-color .25s ease}
.rcl .rlk a:hover{color:var(--acc-t);border-bottom-color:var(--acc-t)}
.rcl .rit:hover{background:var(--surface2)}
.rcl .rit:hover h3{transform:translateX(3px)}
.rcl .rit:hover .ryr{color:var(--strong)}
.rcl .rit.rgo{border-top:1px dashed var(--line2);margin-top:2px}
.rcl .rit.rgo h3{font-size:15px;color:var(--body);font-weight:500}
.rcl .rit.rgo h3+h3{margin-top:8px}
.rcl .rsp{white-space:nowrap;margin-left:6px;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--acc-t);border-bottom:1px dotted var(--acc-t);padding-bottom:1px}
.rcl .rsp:hover{color:var(--strong);border-bottom-color:var(--strong)}
.rcl .rgn{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.rcl .rgn b{color:var(--strong);font-weight:600}
.rcl .rnt{padding:10px 12px 8px;border-top:1px solid var(--line);font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.1em;color:var(--muted)}
/* three panels: journal, conference, in progress (Zaid 22 Dec) */
.rcls{display:grid;gap:14px}
.rcl .rgh{display:flex;align-items:center;gap:10px;padding:12px 12px 4px;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:var(--muted)}
.rcl .rgh b{font-weight:600;color:var(--acc-t)}
.rcl .rgh i{flex:1;height:1px;background:var(--line)}
.rcl .rit.rgo{border-top:0;margin-top:0}
@media (max-width:760px){
  .rcls{gap:10px}
  .rcl .rgh{padding:10px 8px 2px}
  .rcl{padding:4px 6px}
  .rcl .rit{grid-template-columns:1fr;gap:2px;padding:14px 8px}
  .rcl h3{font-size:15px}
  .rcl .rrs{align-items:flex-start;margin-top:10px;gap:10px}
  .rcl .rnt{padding:10px 8px 6px;line-height:1.6}
}
"""
CSS += PL.CSS + "\n"


def _row(year, kind, tier, first, title, venue, pub, auth, doi, jif, cs):
    tag = " · ".join([f"<em>{tier}</em>"] + (["1ST AUTHOR"] if first else []))
    metrics = (f'<div class="rmt"><span>IF <b>{jif}</b></span><span>CITESCORE <b>{cs}</b></span></div>'
               if jif else "")
    return (f'<div class="rit"><div class="ryr">{year}</div><div><div class="rtg">{tag}</div><h3>{title}</h3>'
            f'<div class="rvn">{venue} · {pub}</div><div class="rau">{PL.names(auth, wrap=lambda x: f'<span style="white-space:nowrap">{x}</span>')}</div></div>'
            f'<div class="rrs">{metrics}<div class="rlk">{_links(year, title, venue, auth, doi)}</div></div></div>')


def _links(year, title, venue, auth, doi):
    if not doi:
        return "".join(f'<a href="{u}"' + (' target="_blank" rel="noopener"' if "↗" in t else "") + f'>{t}</a>' for t, u in NODOI[title])
    return (f'<a href="https://doi.org/{doi}" target="_blank" rel="noopener">DOI ↗</a>'
            f'<a href="{PDF.get(doi, "https://doi.org/" + doi)}" target="_blank" rel="noopener">PDF</a>'
            f'<a href="#" data-cite="{auth} ({year}). {title}. {venue}. https://doi.org/{doi}">CITE</a>')


def html():
    # Zaid 22 Dec: journal articles and conference papers in separate panels, work in progress in a third
    jr = [p for p in PUBS if p[1] == "JOURNAL"]
    cf = sorted([p for p in PUBS if p[1] == "CONFERENCE"], key=lambda p: (-int(p[0]), bool(p[8]) and p[8].startswith("10.1109")))   # newest first: ICECE 2026, IEOM Dec 2025, QPAIN Aug 2025
    head = lambda t, n: f'<div class="rgh"><span>{t}</span><b>{n:02d}</b><i></i></div>'
    j = (f'<div class="rcl">{head("JOURNAL ARTICLES", len(jr))}{"".join(_row(*p) for p in jr)}'
         f'<div class="rnt">{METRIC_NOTE}</div></div>')
    c = (f'<div class="rcl">{head("CONFERENCE PAPERS", len(cf))}{"".join(_row(*p) for p in cf)}</div>')
    now = "".join(f'<h3>{t}' + (f' <a class="rsp" href="{u}">STUDY PAGE →</a>' if u else "") + "</h3>" for t, u in ONGOING)
    g = (f'<div class="rcl">{head("IN PROGRESS", len(ONGOING))}<div class="rit rgo"><div class="ryr">NOW</div><div>{now}</div><div></div></div></div>')
    return f'<div class="rcls">{j}{c}{g}</div>'
