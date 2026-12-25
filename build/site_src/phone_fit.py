"""Phone fit (approved by Zaid, 24 Nov 2026): on phones the page content is one step smaller (zoom .87), short label rows
stay on one line, chips sit side by side, cards are tighter, viewers and lightboxes open as full-screen popups, and the
lightbox CLOSE button always sits above the header. Added by type_scale.apply after the type scale, so sizes here are px."""

CSS = """
/* an open single-photo viewer sits inside <main>: lift <main> above the sticky header while it is open, so CLOSE is never hidden */
.zh main:has(.elbc:checked){z-index:500!important}
/* lightbox checkboxes stay fixed at the top, so opening or closing a photo never scrolls the page to where the box sits (Zaid, 24 Nov) */
.elbc{position:fixed!important;top:0;left:0;width:1px;height:1px;margin:0}
/* photo viewers on phones open as a popup with space around, not edge to edge (option A) */
@media (max-width:760px){
  .sss{padding:56px 18px 96px!important}
  .sss>.ssb{background:rgba(6,8,12,.96)!important}
  .sss figure{margin-bottom:0!important;gap:10px!important}
  .sss img{max-width:86vw!important;max-height:58vh!important;border-radius:6px!important}
  .sss figcaption{max-width:86vw!important;font-size:13px!important}
  .sss .ssx,.elb span{top:14px!important;right:14px!important;padding:7px 12px!important;border:1px solid rgba(231,233,238,.4);border-radius:999px;background:rgba(20,23,30,.7);font-size:10.5px!important}
  .ssa{bottom:26px!important}
  .elb{padding:56px 18px 40px!important;background:rgba(6,8,12,.96)!important;z-index:450!important}
  .elb img{max-width:86vw!important;max-height:66vh!important;border-radius:6px!important}
}
/* phone fit */
.focus li{font-weight:400!important;color:var(--body)!important}
@media (max-width:760px){
  .zh main{zoom:.87}
  .zh .qg{zoom:1.1494}
  .zh main .sss,.zh main .elb,.zh main .rtv,.zh main .vpv{zoom:1.1494}   /* full-screen viewers are not shrunk with the page */   /* education chart keeps its tuned sizes (Zaid 23 Nov: its text was right before) */
  .zh .deg3{grid-template-columns:100px 1fr}
  /* hero: the line under the name, the three focus lines and the facts table values = one size (Zaid 23 Nov) */
  .zh .hc .lead,.zh .hc .focus li,.zh .deg3>span:not(.k){font-size:clamp(9px,calc(5.4vw - 7.3px),15.5px)!important}
  .zh .deg3>span:not(.k){white-space:nowrap}
  .zh .deg3>span.k{font-size:10px!important;letter-spacing:.05em!important;gap:5px!important;white-space:nowrap}
  .zh .deg3>span.k svg{width:11px;height:11px}
  .zh .g3dspec,.zh .g3dlab,.zh .hcy .hcl{white-space:nowrap;font-size:clamp(9.5px,2.8vw,11px)!important;letter-spacing:.02em}
  .zh .pcx .ph2{flex-direction:row!important;justify-content:space-between;align-items:baseline;gap:10px;padding:10px 14px}
  .zh .pcx .ph2 span{font-size:clamp(10px,3.1vw,12.5px)}
  .zh .ctx .focus2{flex-direction:row;flex-wrap:wrap;gap:6px!important}
  .zh .ctx .focus2 .fc{white-space:nowrap!important;font-size:12.5px!important;padding:4px 10px!important}
  .zh .ctx .csheet>span:has(.em),.zh .ctx .csheet>span:has(.plk){flex-wrap:nowrap;gap:8px}
  .zh .hcy .hcn{font-size:12px!important}
  .zh .cr .v{white-space:nowrap;font-size:clamp(9.5px,2.6vw,12px)!important;letter-spacing:.04em}
  .zh .ctx .csheet .em{font-size:clamp(12px,3.7vw,15px)!important;white-space:nowrap}
  .zh .ctx .csheet a.plk{margin-right:0!important;font-size:clamp(10.5px,3.2vw,12.5px)!important}
  .zh .ctx{padding:20px 16px!important;gap:20px!important}
  .zh .plc{padding:12px 4px 10px!important;gap:6px!important}
  .zh .pl{--ls:.62!important}
  .zh .pll{font-size:10.5px!important}
  .zh .card.cr{padding:14px!important}
  .zh .st{padding-top:14px!important;padding-bottom:14px!important}
  .zh .sec{padding-top:44px!important}
  /* 23 Nov, second look: small labels one more step down */
  .zh .hcy .pg span{font-size:10.5px!important}
  /* figure labels inside the drawings: no bigger than the caption under them (Zaid 23 Nov) */
  .zh .hcy .hsv .lsv text{font-size:22px!important}
  .zh .hcy .hsv .qcs text{font-size:21px!important}
  .zh .hcy .hsv .qcc text{font-size:21px!important}
  .zh .hcy .pgs.mini .pgauto{font-size:10px!important}
  .zh .bkb{font-size:11px!important;height:36px;padding:0 12px}
  .zh .csheet .cp2{font-size:10px!important;padding:3px 7px!important}
  .zh .scert{font-size:10px!important;padding:0 4px!important}
  .zh .pcx .spec>span{white-space:nowrap;font-size:clamp(9.5px,3.05vw,14px)!important;min-width:0}
  .zh .pcx .spec>span.k{font-size:clamp(9px,2.6vw,11.5px)!important}
  .zh .scard .c2{white-space:nowrap;font-size:clamp(9.5px,3.25vw,13.5px)!important;min-width:0}
  .zh .scard{padding:14px 12px!important}
  .zh .scard .chips{gap:0 10px!important}
  .zh .scard .c2:before{margin-right:.5em!important;font-size:.78em!important}
  .zh .scard .c2 .scert{margin-left:.4em!important;font-size:.7em!important}
  .zh .rzm,.zh .rzm *,.zh .zgc,.zh .zgc *,.zh .qlinks a{white-space:nowrap;flex-wrap:nowrap}
  .zh .qh{white-space:nowrap;font-size:clamp(9.5px,2.9vw,12px)!important}
  /* page index chips (01 WORK, 02 TRAINING ...): smaller so a short index fits one row */
  .zh .eix{gap:5px!important}
  .zh .eix .ixg>.ixl{font-size:11px!important;padding:5px 8px!important;letter-spacing:.04em!important}
  /* project page process steps: smaller, not bold, tighter (Zaid, 24 Nov) */
  .zh .ppst>div{padding:9px 11px 10px!important;gap:2px!important}
  .zh .ppst b{font-size:13px!important}
  .zh .ppst span{font-size:12.5px!important;line-height:1.35!important}
  /* routine and teachers viewer: one step smaller on phone (Zaid, 24 Nov) */
  .rtp{padding:14px 12px 12px!important}
  .rth b{font-size:9.5px!important;letter-spacing:.1em!important}
  .rth h3{font-size:15px!important}
  .rth p{font-size:11.5px!important}
  .rtx{font-size:10px!important;padding:5px 7px!important}
  .rtg>.rtt{padding:7px 9px!important;font-size:9px!important}
  .rtg>.rtt b{font-size:10.5px!important}
  .rtg>.rtd{font-size:9.5px!important;padding-left:8px!important}
  .rtcl{min-height:68px!important;padding:8px 8px 7px!important;gap:2px!important}
  .rtcl code{font-size:9px!important}
  .rtcl span{font-size:11.5px!important}
  .rtcl small{font-size:9.5px!important}
  .rte{min-height:68px!important}
  .rtf{font-size:10.5px!important}
  .rtsw{font-size:9px!important;letter-spacing:.08em!important}
  .zh .qlinks{flex-wrap:wrap!important;row-gap:8px!important}
  .rtlr span,.rtm span{font-size:12px!important}
  .rtlr small,.rtm small{font-size:10.5px!important}
  .rtlr code,.rtm code{font-size:9.5px!important}
  /* Home: research list footnote and the REV. badge one step smaller (Zaid, 24 Nov) */
  .zh .rcl .rnt{font-size:10.5px!important;font-weight:500!important;letter-spacing:.05em!important}
  .zh .ecm .efn{font-size:12px!important}
  .zh .rev{font-size:11px!important;letter-spacing:.04em!important;padding:6px 12px!important}
}
/* Home stats on phones: three short rows, number on the left (Zaid 22 Dec) */
@media (max-width:760px){
  .zh .stats{margin-top:12px!important}
  .zh .st{padding:10px 36px 10px 14px!important;column-gap:12px}
  .zh .st .n{font-size:22px!important}
  .zh .st .l{font-size:11.5px!important;letter-spacing:.05em}
  .zh .st .s{font-size:12.5px!important;margin-top:2px;line-height:1.4}
  .zh .st .ar{right:12px;font-size:15px}
}
/* project cards on wide phones and small tablets (521 to 760 px): picture left, text right (proposal 22 Dec) */
@media (min-width:521px) and (max-width:760px){
  .zh .pcx{display:grid;grid-template-columns:minmax(0,44%) minmax(0,1fr);grid-template-rows:auto auto 1fr auto;overflow:hidden}
  .zh .pcx .th{grid-column:1;grid-row:1/-1;height:auto!important;min-height:200px;border-bottom:0;border-right:1px solid var(--line)}
  .zh .pcx>:not(.th){grid-column:2;min-width:0}
  .zh .pcx .spec>span{font-size:13px!important}
  .zh .pcx .spec>span.k{font-size:10.5px!important}
}
/* breadcrumb links look clickable on every page: dotted line, theme colour on hover (Zaid 22 Dec) */
.crumb a{color:var(--body);border-bottom:1px dotted var(--line2);padding-bottom:1px;transition:color .2s,border-color .2s}
.crumb a:hover,.crumb a:focus-visible{color:var(--acc-t);border-bottom-color:var(--acc-t)}
/* credential cards: smaller note line (Zaid 22 Dec) */
.zh .cr .s{font-size:12.5px!important;line-height:1.45}
@media (max-width:760px){.zh .cr .s{font-size:12px!important}}
/* phone hero: about 28 px from DOWNLOAD CV to the figure, about 20 px from the figure to FIG. A B C; each figure centred in its stage (Zaid 22 Dec) */
@media (max-width:760px){
  .zh .hin{gap:14px!important;padding-top:22px!important}   /* a little more space under the menu before PORTFOLIO REV (Zaid 23 Dec) */
  .zh .hcy .hcl{padding-top:0!important}
  .zh .hcy .sl0 .lsv{width:112%!important;max-width:none!important;margin-left:-6%}   /* FIG. A drawing has wide empty edges: a little larger, so all three figures fill the stage alike */
}
"""
