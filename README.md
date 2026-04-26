# AquaPro Plomberie

Site vitrine professionnel pour AquaPro — plombier 24/7 à Paris & Île-de-France.

## Stack

- HTML5 sémantique
- CSS3 (design tokens, fluid typography, OpenType features, glassmorphism)
- Vanilla JavaScript (zéro dépendance)
- Python `_partials/build.py` pour la génération des 12 pages

## Structure

```
.
├── index.html              # Accueil
├── *.html                  # 12 pages (services, pricing, about, contact, …)
├── assets/
│   ├── css/                # variables, base, components, layout, sections, premium
│   ├── js/main.js          # Theme toggle, mobile nav, reveal
│   ├── video/hero.mp4      # Hero cinematic
│   └── images/             # Icons, photos
├── _partials/              # Templates et build script
└── manifest.webmanifest    # PWA manifest
```

## Développement local

```bash
python -m http.server 8004
# http://localhost:8004
```

Pour régénérer les pages depuis les partials :

```bash
python _partials/build.py
```

## Déploiement

Site servi en pages statiques via GitHub Pages. Aucun build step côté client.

## Licence

© AquaPro Plomberie. Tous droits réservés.
