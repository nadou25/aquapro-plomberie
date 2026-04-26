"""One-shot refactor: page-hero -> page-hero-editorial avec photos Pexels."""
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
build_py = ROOT / "_partials" / "build.py"
src = build_py.read_text(encoding="utf-8")

# (current_page_label, photo_url, h1_with_em)
REPLACEMENTS = {
    "À propos": ("https://images.pexels.com/photos/8486920/pexels-photo-8486920.jpeg?auto=compress&cs=tinysrgb&w=2000",
                 "L'artisanat plomberie<br>repensé pour la <em>ville moderne.</em>"),
    "Services": ("https://images.pexels.com/photos/8486970/pexels-photo-8486970.jpeg?auto=compress&cs=tinysrgb&w=2000",
                 "Toute la plomberie,<br>jamais d'<em>imprévus.</em>"),
    "Contact": ("https://images.pexels.com/photos/5025639/pexels-photo-5025639.jpeg?auto=compress&cs=tinysrgb&w=2000",
                "Parlons de votre projet —<br>ou de votre <em>fuite.</em>"),
    "Réserver": ("https://images.pexels.com/photos/3760529/pexels-photo-3760529.jpeg?auto=compress&cs=tinysrgb&w=2000",
                 "Choisissez votre créneau,<br>on s'occupe <em>du reste.</em>"),
    "FAQ": ("https://images.pexels.com/photos/5816299/pexels-photo-5816299.jpeg?auto=compress&cs=tinysrgb&w=2000",
            "Vos questions,<br><em>nos réponses</em> sans détour."),
    "Tarifs": ("https://images.pexels.com/photos/5089178/pexels-photo-5089178.jpeg?auto=compress&cs=tinysrgb&w=2000",
               "Des prix forfaitaires,<br>affichés <em>noir sur blanc.</em>"),
    "Réalisations": ("https://images.pexels.com/photos/6585758/pexels-photo-6585758.jpeg?auto=compress&cs=tinysrgb&w=2000",
                     "Quelques chantiers<br><em>récents.</em>"),
    "Équipe": ("https://images.pexels.com/photos/8961065/pexels-photo-8961065.jpeg?auto=compress&cs=tinysrgb&w=2000",
               "15 plombiers,<br>une seule <em>promesse.</em>"),
    "Avis clients": ("https://images.pexels.com/photos/3760067/pexels-photo-3760067.jpeg?auto=compress&cs=tinysrgb&w=2000",
                     "4.9 / 5 sur<br><em>612 avis</em> Google."),
    "Blog": ("https://images.pexels.com/photos/6996085/pexels-photo-6996085.jpeg?auto=compress&cs=tinysrgb&w=2000",
             "Comprendre votre plomberie<br>sans <em>jargon.</em>"),
}

# Regex for the existing block:
# <section class="page-hero">
#   <div class="container">
#     <nav class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>LABEL</span></nav>
#     <span class="eyebrow">EYEBROW</span>
#     <h1>OLD H1</h1>
#     [<p class="lead">LEAD</p>]?
#   </div>
# </section>

pattern = re.compile(
    r'<section class="page-hero">\s*'
    r'<div class="container">\s*'
    r'<nav class="breadcrumb"><a href="index\.html">Accueil</a><span>/</span><span>([^<]+)</span></nav>\s*'
    r'<span class="eyebrow">([^<]+)</span>\s*'
    r'<h1>([^<]+)</h1>\s*'
    r'(<p class="lead">([^<]+)</p>\s*)?'
    r'</div>\s*'
    r'</section>',
    re.DOTALL
)

def replacer(m):
    label = m.group(1).strip()
    eyebrow = m.group(2).strip()
    old_h1 = m.group(3).strip()
    lead = m.group(5).strip() if m.group(5) else ""

    if label not in REPLACEMENTS:
        # fallback : keep old h1, generic photo
        photo = "https://images.pexels.com/photos/8985454/pexels-photo-8985454.jpeg?auto=compress&cs=tinysrgb&w=2000"
        h1_html = old_h1
    else:
        photo, h1_html = REPLACEMENTS[label]

    lead_html = f'\n    <p class="lead">{lead}</p>' if lead else ''

    return f'''<section class="page-hero-editorial" style="--page-photo: url('{photo}');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">{label}</span></nav>
    <div class="eyebrow-line">{eyebrow}</div>
    <h1>{h1_html}</h1>{lead_html}
  </div>
</section>'''

new_src, count = pattern.subn(replacer, src)
print(f"Replaced {count} page-hero blocks")
build_py.write_text(new_src, encoding="utf-8")
print("Done.")
