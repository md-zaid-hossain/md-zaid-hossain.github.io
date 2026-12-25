"""Profile links for co-authors, teammates and supervisors (given by Zaid, 24 Nov 2026).
Every spelling used on the site maps to one link; names without a link stay plain text."""

LI = "https://www.linkedin.com/in/"
KU = "https://www.kuet.ac.bd/iem/"
MIST_TONOY = "https://mist.ac.bd/department/industrial_and_production_engineering/faculty-members/talat-mahmud-chowdhury"

LINKS = {
    "Md. Zaid Hossain": LI + "md-zaid-hossain/",
    "Md. Golam Kibria": KU + "kibria", "M. G. Kibria": KU + "kibria",
    "Borhan Ul Arif": LI + "borhan-ul-arif-355261170/", "B. U. Arif": LI + "borhan-ul-arif-355261170/",
    "Shahriar Hasan Ratul": KU + "ratul", "S. H. Ratul": KU + "ratul",
    "Md. Shahriar Islam": LI + "md-shahriar-islam-9b7782258/",
    "Nasif Morshed": LI + "nasif-morshed-889766206/", "N. Morshed": LI + "nasif-morshed-889766206/",
    "Md. Saiful Islam Seam": KU + "seam", "M. S. I. Seam": KU + "seam", "S. I. Seam": KU + "seam",
    "Md Al Amin": KU + "m.alamin", "M. A. Amin": KU + "m.alamin",
    "Tonoy Chowdhury": MIST_TONOY,
    "Mahabur Rahman Fahim": LI + "mahabur-rahman-fahim-aa0230119/",
    "Prof. Dr. Tahsina Farah Sanam": LI + "tfsanam/",   # Professor, IAT, BUET; Sub Project Manager, BUET FabLab (Zaid, 23 Dec)
}

CSS = (".pln{color:inherit;border-bottom:1px dotted var(--line2);transition:color .25s ease,border-color .25s ease}"
       ".pln:hover{color:var(--acc-t);border-bottom-color:var(--acc-t)}")


def a(name, text=None, url=None):
    """The name as a profile link when one is known, else the plain name."""
    u = url or LINKS.get(name)
    t = text or name
    return f'<a class="pln" href="{u}" target="_blank" rel="noopener">{t}</a>' if u else t


def names(s, me="Md. Zaid Hossain", wrap=None):
    """A comma list of names: each linked, Zaid in bold, each optionally wrapped (e.g. kept on one line)."""
    out = []
    for n in s.split(", "):
        x = a(n, f"<b>{n}</b>" if n == me else n)
        out.append(wrap(x) if wrap else x)
    return ", ".join(out)
