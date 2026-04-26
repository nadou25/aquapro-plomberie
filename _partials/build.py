"""Generateur des pages AquaPro - assemble header + body + footer."""
import os
from pathlib import Path

ROOT = Path(__file__).parent.parent
HEADER = (ROOT / "_partials" / "header.html").read_text(encoding="utf-8")
FOOTER = (ROOT / "_partials" / "footer.html").read_text(encoding="utf-8")


def render(filename, title, description, nav_active, body):
    """Combine header + body + footer with substitutions."""
    head = HEADER.replace("{{TITLE}}", title).replace(
        "{{DESCRIPTION}}", description).replace("{{PATH}}", filename)
    # Mark body with the active nav identifier so JS can highlight the link
    head = head.replace("<body>", f'<body data-active-nav="{nav_active}">')
    html = head + "\n" + body.strip() + "\n" + FOOTER
    out = ROOT / filename
    out.write_text(html, encoding="utf-8")
    print(f"  -> {filename}")


# ============== PAGE BODIES ==============

PAGES = {}

# ---------- ABOUT ----------
PAGES["about.html"] = dict(
    title="À propos — AquaPro Plomberie | 12 ans d'expérience à Paris",
    description="Découvrez AquaPro : 15 plombiers salariés, certifiés RGE Qualibat, au service de Paris depuis 2013. Notre histoire, nos valeurs, nos engagements.",
    nav="about",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/8486920/pexels-photo-8486920.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">À propos</span></nav>
    <div class="eyebrow-line">Notre agence</div>
    <h1>L'artisanat plomberie<br>repensé pour la <em>ville moderne.</em></h1>
    <p class="lead">Depuis 2013, AquaPro réunit 15 plombiers salariés, formés en continu, au service exclusif des Parisiens et de la première couronne. Notre obsession : la transparence et la rapidité.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="why-grid">
      <div data-reveal>
        <span class="eyebrow">Notre histoire</span>
        <h2>Né d'une frustration : trop d'arnaques dans le métier.</h2>
        <p>En 2013, Marc Dervieux — plombier depuis 20 ans — décide de monter une agence avec une règle claire : <strong>tarifs publics, devis écrit avant intervention, plombiers salariés (jamais de sous-traitance)</strong>.</p>
        <p>Aujourd'hui, AquaPro c'est 15 artisans, 4 véhicules d'intervention, un atelier à Paris 11e et 612 avis clients vérifiés. Toujours la même règle : zéro mauvaise surprise.</p>
        <p>Nous travaillons avec les bailleurs sociaux (Paris Habitat, RIVP), les syndics (Foncia, Citya) et les particuliers exigeants qui veulent un service haut de gamme sans payer le prix fort.</p>
        <a href="team.html" class="btn btn-dark btn-lg" style="margin-top: var(--space-4);">Rencontrer l'équipe →</a>
      </div>
      <div class="why-visual" data-reveal>
        <div>
          <span class="eyebrow" style="color: var(--accent);">Chiffres clés</span>
          <h3 class="serif" style="font-size: 2.4rem; line-height: 1.1; margin-top: 12px;">12 ans à transformer le métier de plombier en service premium.</h3>
        </div>
        <div class="grid grid-2">
          <div><div class="stat-num">2013</div><div class="stat-label">Année de création</div></div>
          <div><div class="stat-num">15</div><div class="stat-label">Plombiers salariés</div></div>
          <div><div class="stat-num">28k</div><div class="stat-label">Interventions cumulées</div></div>
          <div><div class="stat-num">4.9/5</div><div class="stat-label">Note Google</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="background: var(--surface);">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Nos valeurs</span>
      <h2>Quatre engagements non négociables.</h2>
    </div>
    <div class="grid grid-4">
      <div class="card" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg></span>
        <h4 style="margin-top: var(--space-3);">Transparence</h4>
        <p style="font-size: var(--fs-sm);">Tous nos tarifs sont publics. Devis écrit signé avant intervention.</p>
      </div>
      <div class="card" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg></span>
        <h4 style="margin-top: var(--space-3);">Rapidité</h4>
        <p style="font-size: var(--fs-sm);">30 min en urgence à Paris. Au-delà, déplacement offert.</p>
      </div>
      <div class="card" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></span>
        <h4 style="margin-top: var(--space-3);">Qualité</h4>
        <p style="font-size: var(--fs-sm);">Garantie 2 ans pièces et main d'œuvre. Décennale Allianz.</p>
      </div>
      <div class="card" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="8.5" cy="7" r="4"/><polyline points="17 11 19 13 23 9"/></svg></span>
        <h4 style="margin-top: var(--space-3);">Humanité</h4>
        <p style="font-size: var(--fs-sm);">Plombiers salariés. Formation continue. Pas de sous-traitance.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Certifications &amp; partenaires</span>
      <h2>Reconnu par les institutions et les grandes marques.</h2>
    </div>
    <div class="grid grid-4">
      <div class="card text-center" data-reveal><strong>Qualibat 5311</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Plomberie sanitaire</p></div>
      <div class="card text-center" data-reveal><strong>RGE QualiPAC</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Pompes à chaleur</p></div>
      <div class="card text-center" data-reveal><strong>Allianz Décennale</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Police n° 53428902</p></div>
      <div class="card text-center" data-reveal><strong>Agréé Veolia</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Réseau eau Paris</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band" data-reveal>
      <h2>Confier sa plomberie à un partenaire de confiance.</h2>
      <p>Rejoignez les 612 clients qui ont déjà choisi AquaPro.</p>
      <div class="hero-actions">
        <a href="booking.html" class="btn btn-primary btn-lg">Demander un devis</a>
        <a href="team.html" class="btn btn-light btn-lg">Voir l'équipe</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------- SERVICES ----------
PAGES["services.html"] = dict(
    title="Nos services — Plomberie 24/7 | AquaPro Paris",
    description="Recherche de fuite, débouchage, chauffe-eau, robinetterie, urgence 24/7, rénovation salle de bain. Tarifs forfaitaires, garantie 2 ans.",
    nav="services",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/8486970/pexels-photo-8486970.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Services</span></nav>
    <div class="eyebrow-line">Catalogue de prestations</div>
    <h1>Toute la plomberie,<br>jamais d'<em>imprévus.</em></h1>
    <p class="lead">Six prestations forfaitaires, claires, garanties. Choisissez votre besoin, on s'occupe du reste.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="services-grid">
      <article class="service-card" id="fuite" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2.69l5.66 5.66a8 8 0 11-11.32 0z"/></svg></span>
        <h3>Recherche de fuite</h3>
        <p>Détection non destructive : caméra thermique, gaz traceur, électroacoustique. Localisation précise pour éviter de casser.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ Inspection sous évier, douche, WC</li><li>✓ Compte rendu écrit</li><li>✓ Devis de réparation immédiat</li></ul>
        <div class="price-row"><span class="price">À partir de 89 €</span><a href="booking.html" class="link-arrow">Réserver →</a></div>
      </article>

      <article class="service-card" id="debouchage" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3l3 3M3 21l3.5-1 11-11-2.5-2.5-11 11L3 21z"/></svg></span>
        <h3>Débouchage canalisation</h3>
        <p>Hydrocurage haute pression (200 bar), furet électrique, inspection caméra endoscopique.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ WC, douche, évier, baignoire</li><li>✓ Colonnes d'immeuble</li><li>✓ Inspection vidéo offerte</li></ul>
        <div class="price-row"><span class="price">À partir de 119 €</span><a href="booking.html" class="link-arrow">Réserver →</a></div>
      </article>

      <article class="service-card" id="chauffe-eau" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="6" y="3" width="12" height="18" rx="2"/><line x1="9" y1="7" x2="15" y2="7"/><circle cx="12" cy="17" r="1.5"/></svg></span>
        <h3>Chauffe-eau / Chaudière</h3>
        <p>Installation, remplacement, dépannage et entretien. Toutes marques et tous modèles.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ Atlantic, De Dietrich, Vaillant</li><li>✓ Contrat d'entretien annuel</li><li>✓ Aide MaPrimeRénov' incluse</li></ul>
        <div class="price-row"><span class="price">À partir de 149 €</span><a href="booking.html" class="link-arrow">Réserver →</a></div>
      </article>

      <article class="service-card" id="robinetterie" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12c0 5-9 9-9 9s-9-4-9-9c0-3.31 2.69-6 6-6 1.66 0 3.18.67 4.27 1.76l-1.27 1.27"/></svg></span>
        <h3>Robinetterie &amp; sanitaires</h3>
        <p>Pose, remplacement, réparation : robinets, mitigeurs thermostatiques, chasses d'eau, WC suspendus.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ Grohe, Hansgrohe, Geberit</li><li>✓ Pose en 1h chrono</li><li>✓ Garantie pièce 5 ans</li></ul>
        <div class="price-row"><span class="price">À partir de 79 €</span><a href="booking.html" class="link-arrow">Réserver →</a></div>
      </article>

      <article class="service-card" id="urgence" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h4l3-9 4 18 3-9h4"/></svg></span>
        <h3>Urgence 24/7</h3>
        <p>Coupure d'eau, dégât des eaux, fuite de gaz, panne chauffage hivernale : nous intervenons jour et nuit.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ Réponse en 5 min</li><li>✓ Sur place en 30 min</li><li>✓ Pas de majoration weekend</li></ul>
        <div class="price-row"><span class="price">Forfait 99 €</span><a href="tel:+33180831425" class="link-arrow">Appeler →</a></div>
      </article>

      <article class="service-card" id="renovation" data-reveal>
        <span class="icon-circle"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/></svg></span>
        <h3>Rénovation salle de bain</h3>
        <p>Conception 3D, dépose totale, plomberie, électricité, carrelage, finitions. Clé en main, chiffré au forfait.</p>
        <ul style="font-size: var(--fs-sm); margin-top: var(--space-3); display: flex; flex-direction: column; gap: 6px;"><li>✓ Visite conseil gratuite</li><li>✓ 3D photoréaliste</li><li>✓ Livraison 2 à 4 semaines</li></ul>
        <div class="price-row"><span class="price">Sur devis</span><a href="booking.html" class="link-arrow">Réserver →</a></div>
      </article>
    </div>
  </div>
</section>

<section class="section" style="background: var(--surface);">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Méthode AquaPro</span><h2>Toujours le même processus, quelle que soit l'urgence.</h2></div>
    <div class="process-grid">
      <article class="process-step" data-reveal><span class="step-num">01 — APPEL</span><h4>Diagnostic gratuit</h4><p>Conseiller dédié, ordre de prix sous 5 min.</p></article>
      <article class="process-step" data-reveal><span class="step-num">02 — RDV</span><h4>Plombier sur place</h4><p>Créneau garanti, plombier identifié.</p></article>
      <article class="process-step" data-reveal><span class="step-num">03 — DEVIS</span><h4>Tarif signé</h4><p>Aucun engagement avant signature.</p></article>
      <article class="process-step" data-reveal><span class="step-num">04 — SAV</span><h4>Garantie 2 ans</h4><p>Joignable 7j/7 après intervention.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <h2>Une question sur un service ?</h2>
      <p>Notre équipe vous répond gratuitement en moins de 5 minutes.</p>
      <div class="hero-actions">
        <a href="tel:+33180831425" class="btn btn-primary btn-lg">01 80 83 14 25</a>
        <a href="contact.html" class="btn btn-light btn-lg">Formulaire de contact</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------- CONTACT ----------
PAGES["contact.html"] = dict(
    title="Contact — AquaPro Plomberie | Devis gratuit en 5 min",
    description="Contactez AquaPro Plomberie 24h/24 : 01 80 83 14 25, contact@aquapro-plomberie.fr ou via notre formulaire. Réponse sous 5 minutes.",
    nav="contact",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/5025639/pexels-photo-5025639.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Contact</span></nav>
    <div class="eyebrow-line">Nous joindre</div>
    <h1>Parlons de votre projet —<br>ou de votre <em>fuite.</em></h1>
    <p class="lead">Disponible 24h/24, 7j/7. Réponse garantie en moins de 5 minutes pour les urgences, sous 2 heures pour les devis.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="contact-grid">
      <div data-reveal>
        <h2>Coordonnées directes</h2>
        <p class="lead">Choisissez le canal qui vous convient. Notre standard est ouvert toute l'année.</p>

        <div class="contact-info-list">
          <div class="contact-info-item">
            <span class="icon-circle"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07 19.5 19.5 0 01-6-6 19.79 19.79 0 01-3.07-8.67A2 2 0 014.11 2h3a2 2 0 012 1.72c.13.96.37 1.9.72 2.81a2 2 0 01-.45 2.11L8.09 9.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.91.35 1.85.59 2.81.72A2 2 0 0122 16.92z"/></svg></span>
            <div><h4>Téléphone — 24/7</h4><a href="tel:+33180831425">01 80 83 14 25</a></div>
          </div>
          <div class="contact-info-item">
            <span class="icon-circle"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22 6 12 13 2 6"/></svg></span>
            <div><h4>E-mail — Réponse sous 2h</h4><a href="mailto:contact@aquapro-plomberie.fr">contact@aquapro-plomberie.fr</a></div>
          </div>
          <div class="contact-info-item">
            <span class="icon-circle"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 1118 0z"/><circle cx="12" cy="10" r="3"/></svg></span>
            <div><h4>Atelier &amp; bureau</h4><p>12 rue de la République<br>75011 Paris</p></div>
          </div>
          <div class="contact-info-item">
            <span class="icon-circle"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg></span>
            <div><h4>Horaires</h4><p>Standard : Lun-Ven 8h–19h, Sam 9h–17h<br>Urgences : 24h/24, 7j/7</p></div>
          </div>
        </div>

        <div class="map-frame" style="margin-top: var(--space-5);">
          <iframe src="https://www.openstreetmap.org/export/embed.html?bbox=2.367%2C48.855%2C2.395%2C48.870&amp;layer=mapnik&amp;marker=48.8625%2C2.381" loading="lazy" title="Carte du bureau AquaPro Paris"></iframe>
        </div>
      </div>

      <div data-reveal>
        <div class="booking-form">
          <h2>Formulaire de devis</h2>
          <p style="font-size: var(--fs-sm); margin-bottom: var(--space-5);">Décrivez votre besoin, on vous rappelle gratuitement.</p>

          <form data-form>
            <div class="form-row">
              <div class="form-group"><label class="form-label" for="c-nom">Nom <span class="required">*</span></label><input class="form-control" id="c-nom" type="text" required></div>
              <div class="form-group"><label class="form-label" for="c-tel">Téléphone <span class="required">*</span></label><input class="form-control" id="c-tel" type="tel" required></div>
            </div>
            <div class="form-group"><label class="form-label" for="c-email">E-mail</label><input class="form-control" id="c-email" type="email"></div>
            <div class="form-row">
              <div class="form-group">
                <label class="form-label" for="c-type">Type d'intervention <span class="required">*</span></label>
                <select class="form-control" id="c-type" required>
                  <option value="">— Sélectionner —</option>
                  <option>Urgence 24/7</option>
                  <option>Recherche de fuite</option>
                  <option>Débouchage</option>
                  <option>Chauffe-eau / Chaudière</option>
                  <option>Robinetterie</option>
                  <option>Rénovation salle de bain</option>
                  <option>Autre</option>
                </select>
              </div>
              <div class="form-group">
                <label class="form-label" for="c-zone">Code postal <span class="required">*</span></label>
                <input class="form-control" id="c-zone" type="text" pattern="[0-9]{5}" required placeholder="75011">
              </div>
            </div>
            <div class="form-group"><label class="form-label" for="c-msg">Décrivez votre problème</label><textarea class="form-control" id="c-msg" rows="4" placeholder="Ex : fuite sous l'évier de la cuisine depuis ce matin"></textarea></div>
            <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;" aria-hidden="true">
            <div class="form-group" style="flex-direction: row; align-items: center; gap: 10px;">
              <input id="c-rgpd" type="checkbox" required>
              <label for="c-rgpd" style="font-size: var(--fs-sm); color: var(--ink-soft);">J'accepte que mes données soient utilisées pour me recontacter (RGPD).</label>
            </div>
            <button type="submit" class="btn btn-primary btn-lg" style="width: 100%;">Envoyer la demande</button>
            <p data-form-status role="status" style="margin-top: var(--space-3);"></p>
          </form>
        </div>
      </div>
    </div>
  </div>
</section>
""")

# ---------- BOOKING ----------
PAGES["booking.html"] = dict(
    title="Réserver une intervention — AquaPro Plomberie Paris",
    description="Réservez votre plombier AquaPro en ligne. Créneau garanti, devis avant intervention, paiement après. Disponible aujourd'hui.",
    nav="booking",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/3760529/pexels-photo-3760529.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Réserver</span></nav>
    <div class="eyebrow-line">Réservation en ligne</div>
    <h1>Choisissez votre créneau,<br>on s'occupe <em>du reste.</em></h1>
    <p class="lead">Réponse confirmée en moins de 30 minutes. Annulation gratuite jusqu'à 1h avant le rendez-vous.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="booking-grid">
      <div class="booking-form" data-reveal>
        <form data-form>
          <h2 style="margin-bottom: var(--space-5);">Détails de votre intervention</h2>

          <div class="form-row">
            <div class="form-group"><label class="form-label" for="b-nom">Prénom &amp; nom <span class="required">*</span></label><input class="form-control" id="b-nom" type="text" required></div>
            <div class="form-group"><label class="form-label" for="b-tel">Téléphone <span class="required">*</span></label><input class="form-control" id="b-tel" type="tel" required></div>
          </div>

          <div class="form-group"><label class="form-label" for="b-email">E-mail <span class="required">*</span></label><input class="form-control" id="b-email" type="email" required></div>

          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="b-service">Service souhaité <span class="required">*</span></label>
              <select class="form-control" id="b-service" required>
                <option value="">— Choisir —</option>
                <option>Urgence 24/7 (forfait 99 €)</option>
                <option>Recherche de fuite (89 €)</option>
                <option>Débouchage (119 €)</option>
                <option>Chauffe-eau / Chaudière (149 €)</option>
                <option>Robinetterie (79 €)</option>
                <option>Rénovation salle de bain (devis)</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="b-urgence">Urgence <span class="required">*</span></label>
              <select class="form-control" id="b-urgence" required>
                <option value="">— Choisir —</option>
                <option>Urgent (sous 30 min)</option>
                <option>Aujourd'hui</option>
                <option>Demain</option>
                <option>Cette semaine</option>
                <option>Date à convenir</option>
              </select>
            </div>
          </div>

          <div class="form-row">
            <div class="form-group"><label class="form-label" for="b-adresse">Adresse <span class="required">*</span></label><input class="form-control" id="b-adresse" type="text" required placeholder="Numéro et rue"></div>
            <div class="form-group"><label class="form-label" for="b-cp">Code postal <span class="required">*</span></label><input class="form-control" id="b-cp" type="text" pattern="[0-9]{5}" required placeholder="75011"></div>
          </div>

          <div class="form-group">
            <label class="form-label" for="b-type-bien">Type de logement</label>
            <select class="form-control" id="b-type-bien">
              <option>Appartement</option>
              <option>Maison individuelle</option>
              <option>Local commercial</option>
              <option>Bureaux</option>
              <option>Immeuble (parties communes)</option>
            </select>
          </div>

          <div class="form-group"><label class="form-label" for="b-msg">Description précise du problème</label><textarea class="form-control" id="b-msg" rows="5" placeholder="Plus de détails = devis plus précis"></textarea></div>

          <div class="form-group" style="flex-direction: row; align-items: center; gap: 10px;">
            <input id="b-rgpd" type="checkbox" required>
            <label for="b-rgpd" style="font-size: var(--fs-sm); color: var(--ink-soft);">J'accepte la <a href="privacy.html" style="color: var(--accent);">politique de confidentialité</a>.</label>
          </div>

          <button type="submit" class="btn btn-primary btn-lg" style="width: 100%;">Confirmer la réservation</button>
          <p data-form-status role="status" style="margin-top: var(--space-3);"></p>
        </form>
      </div>

      <aside class="booking-aside" data-reveal>
        <div>
          <span class="eyebrow">Ce qui se passe ensuite</span>
          <h3 style="margin-top: var(--space-3);">Trois étapes simples.</h3>
        </div>
        <ol style="display: flex; flex-direction: column; gap: var(--space-4); padding-left: 0;">
          <li><strong style="font-family: var(--font-mono); color: var(--accent);">01.</strong> Confirmation par SMS sous 30 min avec le nom de votre plombier.</li>
          <li><strong style="font-family: var(--font-mono); color: var(--accent);">02.</strong> Diagnostic + devis écrit signé avant le moindre coup de clé.</li>
          <li><strong style="font-family: var(--font-mono); color: var(--accent);">03.</strong> Intervention, facture acquittée et garantie 2 ans remise sur place.</li>
        </ol>
        <div class="alert">Urgence ? Préférez l'appel direct : <a href="tel:+33180831425" style="color: inherit; font-weight: 700;">01 80 83 14 25</a></div>
        <div>
          <h4 style="font-size: var(--fs-sm); margin-bottom: var(--space-2);">Modes de paiement acceptés</h4>
          <p style="font-size: var(--fs-sm);">CB sans contact, espèces, chèque, virement. Facture acquittée immédiate.</p>
        </div>
      </aside>
    </div>
  </div>
</section>
""")

# ---------- FAQ ----------
PAGES["faq.html"] = dict(
    title="FAQ — Questions fréquentes | AquaPro Plomberie",
    description="Tout ce que vous voulez savoir sur AquaPro : tarifs, délais, garanties, paiement, zone d'intervention, urgences. Toutes les réponses en un clic.",
    nav="faq",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/5816299/pexels-photo-5816299.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">FAQ</span></nav>
    <div class="eyebrow-line">Foire aux questions</div>
    <h1>Vos questions,<br><em>nos réponses</em> sans détour.</h1>
    <p class="lead">Vingt questions que les clients posent le plus souvent — avec des réponses précises, sans jargon.</p>
  </div>
</section>

<section class="section">
  <div class="container-narrow">
    <div class="faq-list">
""" + "\n".join(f"""      <div class="faq-item" data-faq-item>
        <button class="faq-question" data-faq-question aria-expanded="false">
          <span>{q}</span>
          <span class="faq-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg></span>
        </button>
        <div class="faq-answer"><p>{a}</p></div>
      </div>""" for q, a in [
        ("Quel est votre délai d'intervention en urgence ?", "À Paris intra-muros et première couronne, nous garantissons une intervention en moins de 30 minutes. Au-delà, votre déplacement est entièrement offert."),
        ("Y a-t-il une majoration la nuit ou le week-end ?", "Non, aucune majoration. Notre forfait urgence 24/7 est facturé 99 € quel que soit le moment de l'intervention — soir, nuit, dimanche ou jour férié."),
        ("Comment se passe le devis ?", "Un plombier se déplace gratuitement (en cas d'urgence) ou pour 49 € pour les travaux planifiés (déduits si vous signez). Vous recevez un devis écrit, signé, avant tout démarrage."),
        ("Quels sont vos modes de paiement ?", "Carte bancaire sans contact, espèces, chèque, virement. Vous payez après l'intervention, sur facture acquittée. Possibilité de paiement en 3× sans frais à partir de 500 €."),
        ("Quelle est la garantie sur vos travaux ?", "Garantie 2 ans pièces et main d'œuvre sur tous les travaux. Garantie décennale Allianz pour les rénovations de salle de bain (assainissement, étanchéité)."),
        ("Êtes-vous certifiés RGE ?", "Oui : Qualibat 5311 (plomberie sanitaire) et RGE QualiPAC (pompes à chaleur). Vous êtes éligibles aux aides MaPrimeRénov' et CEE pour le remplacement de chauffe-eau."),
        ("Travaillez-vous avec les assurances habitation ?", "Oui, nous fournissons un constat amiable et une facture détaillée acceptés par toutes les assurances (MAIF, MAAF, Macif, Axa, etc.). Nous gérons le tiers-payant pour les sinistres dégât des eaux."),
        ("Quelles zones desservez-vous ?", "Paris intra-muros (1er au 20e) et la première couronne : Boulogne, Issy, Levallois, Neuilly, Montrouge, Vincennes, Saint-Mandé, Charenton, Saint-Ouen, Clichy, Pantin et environs."),
        ("Quelle est la durée d'une rénovation de salle de bain ?", "De 2 à 4 semaines selon la complexité, des sanitaires au carrelage. Nous fournissons un planning détaillé jour par jour avant le démarrage du chantier."),
        ("Que faire en cas de fuite la nuit ?", "1. Coupez l'arrivée d'eau (vanne près du compteur). 2. Si possible, coupez l'électricité de la zone. 3. Appelez-nous au 01 80 83 14 25. Nous arrivons en moins de 30 min."),
        ("Vendez-vous les pièces ou les chauffe-eau ?", "Oui, nous fournissons les pièces (Grohe, Hansgrohe, Geberit, Atlantic, De Dietrich) avec marge transparente affichée sur le devis. Vous pouvez aussi fournir vos pièces."),
        ("Faites-vous l'entretien annuel ?", "Oui, nous proposons un contrat d'entretien chaudière à 119 €/an (visite, nettoyage, attestation légale). Idéal pour les locataires : valable comme preuve d'entretien."),
        ("Est-ce que vous démontez l'ancien chauffe-eau ?", "Oui, dépose et évacuation de l'ancien équipement incluses dans nos forfaits installation. Nous sommes agréés Eco-organismes pour le recyclage des déchets."),
        ("Mes voisins seront-ils dérangés ?", "Pour les colonnes ou parties communes, nous prévenons le syndic et affichons un avis 48h avant. Pour les interventions internes, aucun nuisance hors travaux lourds."),
        ("Acceptez-vous les chèques vacances ou tickets services ?", "Nous acceptons les CESU (chèques emploi service universel) pour les interventions à domicile éligibles aux services à la personne (entretien plomberie courante)."),
        ("Faut-il un acompte ?", "Pour les interventions inférieures à 1 000 €, aucun acompte. Au-delà, nous demandons 30 % à la signature du devis, le solde à la livraison du chantier."),
        ("Êtes-vous dans l'annuaire officiel ?", "Oui : RCS Paris 802 451 327, agréé par la Chambre des Métiers d'Île-de-France. Notre numéro Qualibat est public et vérifiable sur qualibat.com."),
        ("Que se passe-t-il si vous ne pouvez pas réparer ?", "Nous facturons uniquement le diagnostic (49 € en non-urgence, 0 € en urgence). Aucun travaux non autorisé. Si nous ne pouvons pas, nous orientons vers un confrère spécialisé."),
        ("Comment laissez-vous le chantier ?", "Nettoyage en fin d'intervention systématique : aspiration, surfaces essuyées, déchets emportés. Pour les rénovations, ménage de fin de chantier inclus."),
        ("Comment puis-je vous laisser un avis ?", "Sur Google (AquaPro Plomberie 75011), Trustpilot, ou directement sur notre page <a href='testimonials.html' style='color: var(--accent);'>témoignages</a>. Tous les avis sont vérifiés.")
    ]) + """
    </div>

    <div class="cta-band" style="margin-top: var(--space-12);">
      <h2>Une question qu'on n'a pas couverte ?</h2>
      <p>Notre équipe répond en moins de 5 minutes par téléphone.</p>
      <div class="hero-actions">
        <a href="tel:+33180831425" class="btn btn-primary btn-lg">01 80 83 14 25</a>
        <a href="contact.html" class="btn btn-light btn-lg">Nous écrire</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------- PRICING ----------
PAGES["pricing.html"] = dict(
    title="Tarifs plomberie 2026 — Forfaits clairs | AquaPro Paris",
    description="Tarifs plombier 2026 transparents : forfait dépannage 99 €, recherche de fuite 89 €, débouchage 119 €. Devis gratuit, pas de frais cachés.",
    nav="pricing",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/5089178/pexels-photo-5089178.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Tarifs</span></nav>
    <div class="eyebrow-line">Grille tarifaire 2026</div>
    <h1>Des prix forfaitaires,<br>affichés <em>noir sur blanc.</em></h1>
    <p class="lead">Trois formules pour couvrir 95 % des besoins. Tout est inclus : déplacement, diagnostic, main d'œuvre. Aucune surprise.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="pricing-pro">
      <article class="pricing-pro-card tier-express" data-reveal>
        <div class="pricing-pro-num">01</div>
        <div class="pricing-pro-name">
          <h3>Dépannage <em>Express</em></h3>
          <p class="pricing-pro-tagline">Petits soucis du quotidien.</p>
        </div>
        <div class="pricing-pro-price">79 €<span class="price-suffix">/ intervention</span></div>
        <div class="pricing-pro-tva">TTC, déplacement inclus</div>
        <ul class="pricing-pro-features">
          <li>Déplacement Paris &amp; banlieue</li>
          <li>Diagnostic complet</li>
          <li>30 min de main d'œuvre</li>
          <li>Garantie 6 mois</li>
          <li class="excluded">Pièces non incluses</li>
        </ul>
        <a href="booking.html" class="pricing-pro-cta">Choisir Express →</a>
      </article>

      <article class="pricing-pro-card tier-confort" data-reveal>
        <div class="pricing-pro-num">02</div>
        <div class="pricing-pro-name">
          <h3>Forfait <em>Urgence</em> 24/7</h3>
          <p class="pricing-pro-tagline">L'incontournable fuites &amp; pannes.</p>
        </div>
        <div class="pricing-pro-price">99 €<span class="price-suffix">/ intervention</span></div>
        <div class="pricing-pro-tva">TTC, sans majoration nuit/week-end</div>
        <ul class="pricing-pro-features">
          <li>Intervention 24h/24, 7j/7</li>
          <li>Délai 30 min garanti</li>
          <li>1h de main d'œuvre</li>
          <li>Aucune majoration nuit/week-end</li>
          <li>Garantie 2 ans pièces &amp; main d'œuvre</li>
          <li>Constat amiable assurance</li>
        </ul>
        <a href="booking.html" class="pricing-pro-cta">Choisir Urgence →</a>
      </article>

      <article class="pricing-pro-card tier-renovation" data-reveal>
        <div class="pricing-pro-num">03</div>
        <div class="pricing-pro-name">
          <h3>Travaux <em>planifiés</em></h3>
          <p class="pricing-pro-tagline">Rénovations, installations, gros chantier.</p>
        </div>
        <div class="pricing-pro-price">Sur devis</div>
        <div class="pricing-pro-tva">Étude personnalisée sous 48 h</div>
        <ul class="pricing-pro-features">
          <li>Visite conseil gratuite</li>
          <li>Devis détaillé sous 48 h</li>
          <li>Plomberie complète + finitions</li>
          <li>Décennale Allianz</li>
          <li>Aides MaPrimeRénov' incluses</li>
          <li>Paiement en 3× sans frais</li>
        </ul>
        <a href="booking.html" class="pricing-pro-cta">Demander un devis →</a>
      </article>
    </div>
  </div>
</section>

<section class="section tarifs-detail-section">
  <div class="container">
    <div class="tarifs-head">
      <span class="tarifs-eyebrow">Détail des prestations</span>
      <h2 class="tarifs-title">Tous nos <em>tarifs</em> unitaires.</h2>
      <p class="tarifs-lead">Grille transparente, sans surprise. Chaque ligne est un forfait fixe — vous savez exactement ce que vous payez avant l'intervention.</p>
    </div>

    <div class="tarifs-grid">
      <article class="tarifs-card" data-reveal>
        <header class="tarifs-card-head">
          <span class="tarifs-card-num">01</span>
          <div>
            <h3>Dépannage</h3>
            <p>Interventions courantes en moins de 30 min</p>
          </div>
        </header>
        <ul class="tarifs-list">
          <li><span class="tarifs-name">Recherche de fuite <em>caméra thermique</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">89 €</strong></li>
          <li><span class="tarifs-name">Débouchage <em>WC / évier</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">119 €</strong></li>
          <li><span class="tarifs-name">Hydrocurage <em>colonne d'immeuble</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">289 €</strong></li>
          <li><span class="tarifs-name">Remplacement <em>mécanisme WC</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">89 €</strong></li>
          <li><span class="tarifs-name">Pose <em>mitigeur</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">79 €</strong></li>
        </ul>
      </article>

      <article class="tarifs-card" data-reveal>
        <header class="tarifs-card-head">
          <span class="tarifs-card-num">02</span>
          <div>
            <h3>Installation &amp; rénovation</h3>
            <p>Travaux planifiés, garantis &amp; assurés</p>
          </div>
        </header>
        <ul class="tarifs-list">
          <li><span class="tarifs-name">Pose <em>chauffe-eau électrique 200 L</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">149 €</strong></li>
          <li><span class="tarifs-name">Pose <em>chaudière à condensation</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">489 €</strong></li>
          <li><span class="tarifs-name">Création <em>réseau évacuation</em></span><span class="tarifs-dot"></span><strong class="tarifs-price tarifs-price-quote">Sur devis</strong></li>
          <li><span class="tarifs-name">Rénovation <em>salle de bain 5 m²</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">3 990 € <small>HT</small></strong></li>
          <li><span class="tarifs-name">Contrat <em>entretien annuel</em></span><span class="tarifs-dot"></span><strong class="tarifs-price">119 € <small>/an</small></strong></li>
        </ul>
      </article>
    </div>

    <p class="tarifs-foot">Tarifs TTC particuliers · Pièces facturées en sus avec marge affichée · Devis gratuit avant chantier</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <h2>Pas trouvé votre prestation ?</h2>
      <p>Notre conseiller vous donne un ordre de prix par téléphone en 5 minutes.</p>
      <div class="hero-actions">
        <a href="tel:+33180831425" class="btn btn-primary btn-lg">01 80 83 14 25</a>
        <a href="contact.html" class="btn btn-light btn-lg">Demander un devis</a>
      </div>
    </div>
  </div>
</section>
""")


# ---------- PORTFOLIO ----------
PAGES["portfolio.html"] = dict(
    title="Réalisations — Salles de bain & rénovations | AquaPro",
    description="Galerie de nos réalisations : rénovations salle de bain, installations chauffe-eau, plomberie immeubles. Plus de 200 chantiers livrés à Paris.",
    nav="portfolio",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/6585758/pexels-photo-6585758.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Réalisations</span></nav>
    <div class="eyebrow-line">Portfolio</div>
    <h1>Quelques chantiers<br><em>récents.</em></h1>
    <p class="lead">Sélection de réalisations marquantes. Chaque projet est documenté avec accord client : photos avant/après, devis, durée, témoignage.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-3">
""" + "\n".join(f"""      <article class="blog-card" data-reveal>
        <div class="blog-thumb" style="background: linear-gradient(135deg, {bg1}, {bg2});">
          <svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.5"><path d="{icon}"/></svg>
        </div>
        <div class="blog-body">
          <div class="blog-meta"><span>{cat}</span><span>•</span><span>{place}</span></div>
          <h3>{title}</h3>
          <p>{desc}</p>
          <div style="margin-top: var(--space-4); display: flex; gap: 6px; flex-wrap: wrap;">
            <span class="tag">Durée : {duration}</span>
            <span class="tag">Budget : {budget}</span>
          </div>
        </div>
      </article>""" for cat, place, title, desc, duration, budget, bg1, bg2, icon in [
        ("Rénovation SDB", "Paris 11e", "Salle de bain Haussmannien — 6 m²",
         "Dépose totale, création évacuation, douche italienne carrelée, mitigeur thermostatique Hansgrohe.",
         "3 semaines", "5 800 € TTC", "#0E7490", "#0C5C73",
         "M3 12h3l3-9 4 18 3-9h4"),
        ("Chauffe-eau", "Boulogne", "Remplacement ballon 300 L collectif",
         "Dépose ancien ballon Atlantic 200 L, fourniture + pose ballon 300 L thermodynamique. Aide CEE.",
         "1 jour", "1 890 € TTC", "#1E6E8E", "#14323E",
         "M6 3h12v18H6zM9 7h6M9 11h6"),
        ("Recherche fuite", "Levallois", "Fuite encastrée infiltration plafond",
         "Détection caméra thermique + gaz traceur. Localisation au mm près. Aucun mur démoli.",
         "2 heures", "189 € TTC", "#2D7A4F", "#1F5036",
         "M12 2.69l5.66 5.66a8 8 0 11-11.32 0z"),
        ("Débouchage", "Issy", "Colonne PVC immeuble bouchée 4e étage",
         "Hydrocurage 200 bar + inspection caméra. Recommandation préventive transmise au syndic.",
         "3 heures", "389 € TTC", "#C68A1A", "#8E6212",
         "M14.7 6.3l3 3M3 21l3.5-1 11-11-2.5-2.5-11 11L3 21z"),
        ("Cuisine", "Vincennes", "Refonte plomberie cuisine ouverte",
         "Création arrivée + évacuation lave-vaisselle, pose mitigeur Grohe, robinet filtrant. Carrelage refait.",
         "5 jours", "2 290 € TTC", "#6A4C93", "#4A2D6E",
         "M3 9h18v12H3zM6 9V5h12v4"),
        ("Bureaux", "Neuilly", "Rénovation bloc sanitaire ERP",
         "Dépose 4 WC suspendus, pose Geberit Sigma + lavabos automatiques. Conformité PMR.",
         "10 jours", "12 800 € HT", "#14110D", "#2A2520",
         "M3 12h18M3 6h18M3 18h18"),
    ]) + """
    </div>
  </div>
</section>

<section class="section" style="background: var(--surface);">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Ils nous ont fait confiance</span><h2>Particuliers, syndics, bailleurs.</h2></div>
    <div class="grid grid-4">
      <div class="card text-center" data-reveal><strong>Paris Habitat</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Bailleur social</p></div>
      <div class="card text-center" data-reveal><strong>Foncia</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Syndic 75011</p></div>
      <div class="card text-center" data-reveal><strong>RIVP</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Régie immobilière</p></div>
      <div class="card text-center" data-reveal><strong>Citya</strong><p style="font-size: var(--fs-xs); margin-top: 8px;">Syndic IDF</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <h2>Et votre prochain chantier ?</h2>
      <p>Visite conseil gratuite. Devis détaillé sous 48 h.</p>
      <div class="hero-actions">
        <a href="booking.html" class="btn btn-primary btn-lg">Demander un devis</a>
        <a href="contact.html" class="btn btn-light btn-lg">Nous écrire</a>
      </div>
    </div>
  </div>
</section>
""")


# ---------- TEAM ----------
PAGES["team.html"] = dict(
    title="L'équipe AquaPro — 15 plombiers certifiés à Paris",
    description="Découvrez les visages d'AquaPro : Marc Dervieux (fondateur), Karim, Sophie, Léa et toute l'équipe. 12 ans d'expérience, plombiers salariés.",
    nav="team",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/8961065/pexels-photo-8961065.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Équipe</span></nav>
    <div class="eyebrow-line">Notre équipe</div>
    <h1>15 plombiers,<br>une seule <em>promesse.</em></h1>
    <p class="lead">Tous nos plombiers sont salariés en CDI, formés en continu, équipés et identifiés. Aucune sous-traitance, jamais.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="team-grid">
""" + "\n".join(f"""      <article class="team-card-pro" data-reveal>
        <div class="team-card-pro-photo"><img src="{photo}" alt="Portrait de {name}" loading="lazy"></div>
        <div class="team-card-pro-body">
          <h4>{name}</h4>
          <span class="role">{role}</span>
          <p>{bio}</p>
          <span class="team-card-pro-cert">{cert}</span>
        </div>
      </article>""" for name, role, bio, cert, photo in [
        ("Marc Dervieux", "Fondateur — Plombier chef", "20 ans d'expérience, ex-compagnon du devoir. Spécialiste recherche de fuite et rénovation lourde.", "Qualibat 5311 · RGE QualiPAC", "https://images.pexels.com/photos/8961065/pexels-photo-8961065.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Karim Belhaj", "Plombier sénior", "12 ans chez AquaPro. Référent chauffe-eau, chaudières et pompes à chaleur Daikin/Atlantic.", "RGE QualiPAC · Habilitation gaz", "https://images.pexels.com/photos/8961251/pexels-photo-8961251.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Sophie Robin", "Plombière sanitaire", "Spécialiste rénovation salle de bain et carrelage. Conception 3D et coordination de chantier.", "CAP Plomberie · CACES", "https://images.pexels.com/photos/3760263/pexels-photo-3760263.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Léa Pereira", "Plombière dépannage", "Intervient sur 90 % de nos urgences nuit et week-end. Détection rapide, calme à toute épreuve.", "BP Installation Sanitaire", "https://images.pexels.com/photos/3796217/pexels-photo-3796217.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Thomas Martin", "Apprenti BTS", "Deuxième année BTS Fluides Énergie Domotique. Suit les rénovations en accompagnement.", "BTS FED en cours", "https://images.pexels.com/photos/2379004/pexels-photo-2379004.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Aïcha El Mansour", "Responsable atelier", "Gère les commandes, le SAV et l'organisation des plannings. Premier visage au téléphone.", "BTS Gestion PME", "https://images.pexels.com/photos/4344860/pexels-photo-4344860.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Jérôme Rousseau", "Plombier urgence 24/7", "Disponible nuits et week-ends. Spécialiste dégâts des eaux et constat amiable assurance.", "Qualibat 5311", "https://images.pexels.com/photos/2182970/pexels-photo-2182970.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Nadia Fontaine", "Cheffe de chantier", "Coordonne les rénovations clé en main : carreleurs, électriciens, peintres, livraisons.", "Licence Pro Conduite Travaux", "https://images.pexels.com/photos/733872/pexels-photo-733872.jpeg?auto=compress&cs=tinysrgb&w=600"),
        ("Pierre Dumas", "Plombier sénior", "Expert canalisations en plomb et chantiers anciens (immeubles haussmanniens, lofts).", "Qualibat 5311 · Amiante SS3", "https://images.pexels.com/photos/2887596/pexels-photo-2887596.jpeg?auto=compress&cs=tinysrgb&w=600")
    ]) + """
    </div>
  </div>
</section>

<section class="section" style="background: var(--surface);">
  <div class="container">
    <div class="why-grid">
      <div data-reveal>
        <span class="eyebrow">Notre culture</span>
        <h2>Salariés, formés, respectés.</h2>
        <p>Chez AquaPro, aucun plombier auto-entrepreneur en sous-traitance. Tous en CDI, avec mutuelle, formation continue (24 h/an minimum), et un véhicule équipé.</p>
        <p>Cette stabilité fait notre qualité : un plombier formé chez nous reste 8 ans en moyenne. Vous retrouvez les mêmes visages, les mêmes méthodes, le même soin.</p>
        <a href="about.html" class="btn btn-dark btn-lg">En savoir plus</a>
      </div>
      <div class="why-visual" data-reveal>
        <div>
          <span class="eyebrow" style="color: var(--accent);">Engagement</span>
          <h3 class="serif" style="font-size: 2.2rem; margin-top: 12px;">« Nos plombiers ne sont pas notés au CA. Ils sont notés à la satisfaction client. »</h3>
        </div>
        <div class="grid grid-2">
          <div><div class="stat-num">15</div><div class="stat-label">Salariés CDI</div></div>
          <div><div class="stat-num">8 ans</div><div class="stat-label">Ancienneté moyenne</div></div>
          <div><div class="stat-num">24h</div><div class="stat-label">Formation/an mini</div></div>
          <div><div class="stat-num">0</div><div class="stat-label">Sous-traitant</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <h2>Rejoindre l'équipe AquaPro ?</h2>
      <p>Plombiers expérimentés, alternants, apprentis : on recrute toute l'année.</p>
      <a href="mailto:recrutement@aquapro-plomberie.fr" class="btn btn-primary btn-lg">Envoyer une candidature</a>
    </div>
  </div>
</section>
""")


# ---------- TESTIMONIALS ----------
PAGES["testimonials.html"] = dict(
    title="Avis clients — 612 témoignages vérifiés | AquaPro",
    description="612 avis clients vérifiés sur AquaPro Plomberie. Note moyenne 4.9/5 sur Google. Lisez les retours sur nos interventions.",
    nav="testimonials",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/3760067/pexels-photo-3760067.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Avis clients</span></nav>
    <div class="eyebrow-line">Témoignages vérifiés</div>
    <h1>4.9 / 5 sur<br><em>612 avis</em> Google.</h1>
    <p class="lead">Aucun avis filtré, aucun avis acheté. Tous nos retours sont vérifiés et publiés tels quels.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="stats-grid" style="margin-bottom: var(--space-8);">
      <div><div class="stat-num">4.9 / 5</div><div class="stat-label">Note Google</div></div>
      <div><div class="stat-num">612</div><div class="stat-label">Avis vérifiés</div></div>
      <div><div class="stat-num">98 %</div><div class="stat-label">Recommandent</div></div>
      <div><div class="stat-num">95 %</div><div class="stat-label">5 étoiles</div></div>
    </div>

    <div class="reviews-grid">
""" + "\n".join(f"""      <article class="review-card" data-reveal>
        <div class="review-stars" aria-label="5 sur 5">★★★★★</div>
        <blockquote>« {quote} »</blockquote>
        <div class="review-author">
          <span class="review-avatar">{init}</span>
          <div class="review-author-info"><strong>{name}</strong><span>{loc} — {service}</span></div>
        </div>
      </article>""" for init, name, loc, service, quote in [
        ("SM", "Sophie M.", "Paris 11e", "Recherche de fuite", "Fuite à 23h sous l'évier. Plombier arrivé en 25 min, devis respecté à l'euro près. Je recommande sans hésiter."),
        ("JP", "Jean-Paul L.", "Boulogne", "Chauffe-eau", "Chauffe-eau remplacé en une matinée. Équipe courtoise, espace de travail laissé impeccable. Tarif honnête."),
        ("AK", "Aïcha K.", "Issy", "Rénovation", "Rénovation salle de bain en 3 semaines, dans les délais. Conseils malins, finitions soignées. Bravo à toute l'équipe."),
        ("MR", "Marc R.", "Levallois", "Débouchage", "Colonnes bouchées un dimanche matin. Réponse en 5 min, intervention en 45 min. Problème réglé, prix raisonnable."),
        ("CL", "Camille L.", "Vincennes", "Robinetterie", "Mitigeur thermostatique cassé, pose neuve impeccable. Plombière super pédagogue. Reviendrai."),
        ("HB", "Hugo B.", "Paris 12e", "Urgence", "Dégât des eaux chez moi, AquaPro a géré aussi le constat amiable avec mon assurance. Pro et humain."),
        ("LF", "Laure F.", "Neuilly", "Rénovation", "On a fait toute la plomberie de notre extension. Devis respecté, planning tenu, équipe agréable. 6/5 si je pouvais."),
        ("OB", "Olivier B.", "Saint-Mandé", "Chauffe-eau", "Remplacement chauffe-eau avec aide CEE bien gérée par AquaPro. -300€ sur la facture, parfait."),
        ("DM", "Diane M.", "Paris 17e", "Recherche fuite", "Recherche de fuite encastrée. Localisation au cm sans casser un seul carrelage. Magique."),
        ("RT", "Romain T.", "Montrouge", "Débouchage", "Bouchage d'évier après une fête... Plombier arrivé tard, sympa, efficace, pas de frais cachés."),
        ("EV", "Élise V.", "Paris 9e", "Robinetterie", "Pose de robinet thermostatique sur baignoire ancienne. Travail soigné et conseils utiles."),
        ("PG", "Pierre G.", "Charenton", "Urgence", "Fuite gaz un samedi soir. Intervention en 20 min, sécurisation impeccable. Sauveurs.")
    ]) + """
    </div>

    <div class="text-center" style="margin-top: var(--space-8);">
      <a href="https://www.google.com/maps" target="_blank" rel="noopener" class="btn btn-dark btn-lg">Voir tous les avis sur Google</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <h2>Prêt à rejoindre nos clients satisfaits ?</h2>
      <p>Demande de devis sans engagement, réponse en 5 minutes.</p>
      <div class="hero-actions">
        <a href="booking.html" class="btn btn-primary btn-lg">Demander un devis</a>
        <a href="tel:+33180831425" class="btn btn-light btn-lg">01 80 83 14 25</a>
      </div>
    </div>
  </div>
</section>
""")


# ---------- BLOG (removed) ----------
_REMOVED_BLOG = dict(
    title="Blog conseils plomberie — AquaPro Paris",
    description="Conseils plomberie : prévenir les fuites, choisir son chauffe-eau, économiser l'eau, déboucher sans plombier. Le blog des experts AquaPro.",
    nav="blog",
    body="""
<section class="page-hero-editorial" style="--page-photo: url('https://images.pexels.com/photos/6996085/pexels-photo-6996085.jpeg?auto=compress&cs=tinysrgb&w=2000');">
  <div class="container">
    <nav class="breadcrumb-pro"><a href="index.html">Accueil</a><span class="sep">/</span><span class="current">Blog</span></nav>
    <div class="eyebrow-line">Blog &amp; conseils</div>
    <h1>Comprendre votre plomberie<br>sans <em>jargon.</em></h1>
    <p class="lead">Des guides pratiques rédigés par nos plombiers — pour mieux entretenir, anticiper et économiser.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="blog-grid">
""" + "\n".join(f"""      <article class="blog-card" data-reveal>
        <div class="blog-thumb" style="background: linear-gradient(135deg, {bg1}, {bg2});">
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="{icon}"/></svg>
        </div>
        <div class="blog-body">
          <div class="blog-meta"><span>{cat}</span><span>•</span><span>{date}</span><span>•</span><span>{minutes} min</span></div>
          <h3>{title}</h3>
          <p>{excerpt}</p>
          <a href="#" class="link-arrow" style="margin-top: var(--space-4);">Lire l'article →</a>
        </div>
      </article>""" for cat, date, minutes, title, excerpt, bg1, bg2, icon in [
        ("Urgence", "12 mars 2026", "5", "Que faire en cas de fuite la nuit ? Le guide en 4 étapes",
         "Une fuite à 3h du matin, ça arrive. Voici les bons réflexes avant l'arrivée du plombier : couper l'eau, sécuriser l'électricité, documenter pour l'assurance.",
         "#0E7490", "#0C5C73", "M3 12h4l3-9 4 18 3-9h4"),
        ("Économies", "28 février 2026", "7", "Aides 2026 pour remplacer son chauffe-eau",
         "MaPrimeRénov', CEE, TVA réduite : on fait le point sur les aides cumulables en 2026 pour passer à un chauffe-eau thermodynamique ou solaire.",
         "#2D7A4F", "#1F5036", "M12 2v20M2 12h20"),
        ("Entretien", "15 février 2026", "6", "5 gestes simples pour éviter les bouchons d'évier",
         "Marc de café, cheveux, graisses : voici les principales causes de bouchage et les habitudes à prendre pour ne plus jamais appeler de plombier pour ça.",
         "#1E6E8E", "#14323E", "M14.7 6.3l3 3M3 21l3.5-1 11-11-2.5-2.5-11 11L3 21z"),
        ("Rénovation", "30 janvier 2026", "10", "Salle de bain : 12 erreurs à éviter avant les travaux",
         "Choix de la douche, étanchéité, ventilation, électricité, pente d'écoulement : nos plombiers partagent les pièges les plus fréquents.",
         "#6A4C93", "#4A2D6E", "M3 9h18v12H3zM6 9V5h12v4"),
        ("Eau", "20 janvier 2026", "4", "Pression d'eau : trop forte, trop faible, comment réagir",
         "Robinets qui sifflent, douche qui crachote ? La pression de votre réseau influe sur tout. Voici comment la mesurer et la réguler.",
         "#C68A1A", "#8E6212", "M12 2.69l5.66 5.66a8 8 0 11-11.32 0z"),
        ("Hiver", "5 janvier 2026", "5", "Canalisations gelées : prévenir &amp; agir",
         "En cas de grand froid, les canalisations exposées peuvent geler et éclater. Trois étapes pour éviter le sinistre — et que faire si c'est déjà arrivé.",
         "#14110D", "#2A2520", "M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z")
    ]) + """
    </div>

    <div class="text-center" style="margin-top: var(--space-8);">
      <a href="#" class="btn btn-ghost btn-lg">Voir tous les articles →</a>
    </div>
  </div>
</section>

<section class="section" style="background: var(--surface);">
  <div class="container">
    <div class="cta-band">
      <h2>Une question pratique sur votre installation ?</h2>
      <p>Posez-la nous gratuitement par téléphone ou e-mail.</p>
      <div class="hero-actions">
        <a href="tel:+33180831425" class="btn btn-primary btn-lg">01 80 83 14 25</a>
        <a href="contact.html" class="btn btn-light btn-lg">Nous écrire</a>
      </div>
    </div>
  </div>
</section>
""")


# ---------- 404 ----------
PAGES["404.html"] = dict(
    title="Page introuvable (404) — AquaPro Plomberie",
    description="La page que vous cherchez n'existe pas. Retournez à l'accueil ou contactez-nous au 01 80 83 14 25.",
    nav="",
    body="""
<section class="error-page">
  <div>
    <div class="code">404</div>
    <h1 style="margin-top: var(--space-4);">Cette page a fui dans les canalisations.</h1>
    <p class="lead" style="margin: var(--space-4) auto var(--space-6); max-width: 50ch;">La page que vous cherchez n'existe pas (ou a été déplacée). Pas de panique : on vous remet en route.</p>
    <div class="hero-actions" style="justify-content: center;">
      <a href="index.html" class="btn btn-primary btn-lg">Retour à l'accueil</a>
      <a href="services.html" class="btn btn-ghost btn-lg">Voir les services</a>
    </div>
    <p style="margin-top: var(--space-8); font-size: var(--fs-sm); color: var(--muted);">Une urgence ? <a href="tel:+33180831425" style="color: var(--accent); font-weight: 600;">01 80 83 14 25</a></p>
  </div>
</section>
""")


# ---------- LEGAL ----------
PAGES["legal.html"] = dict(
    title="Mentions légales — AquaPro Plomberie",
    description="Mentions légales d'AquaPro Plomberie : raison sociale, SIRET, TVA, hébergeur, directeur de publication.",
    nav="legal",
    body="""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Mentions légales</span></nav>
    <h1>Mentions légales</h1>
  </div>
</section>

<section class="section">
  <div class="container-narrow">
    <article style="display: flex; flex-direction: column; gap: var(--space-5);">

      <div>
        <h3>Éditeur du site</h3>
        <p>AquaPro Plomberie SARL<br>12 rue de la République, 75011 Paris<br>SIRET 802 451 327 00018 — RCS Paris<br>TVA intracommunautaire : FR45 802 451 327<br>Capital social : 50 000 €<br>Téléphone : 01 80 83 14 25<br>E-mail : contact@aquapro-plomberie.fr</p>
      </div>

      <div>
        <h3>Directeur de publication</h3>
        <p>Marc Dervieux, gérant.</p>
      </div>

      <div>
        <h3>Hébergeur</h3>
        <p>OVHcloud SAS<br>2 rue Kellermann, 59100 Roubaix<br>Téléphone : 09 72 10 10 07</p>
      </div>

      <div>
        <h3>Certifications &amp; assurances</h3>
        <p>Qualibat 5311 — Plomberie sanitaire<br>RGE QualiPAC — Pompes à chaleur<br>Assurance Décennale Allianz, police n° 53428902<br>Responsabilité Civile Professionnelle MAAF</p>
      </div>

      <div>
        <h3>Propriété intellectuelle</h3>
        <p>L'ensemble des contenus (textes, images, logos, design) est la propriété exclusive d'AquaPro Plomberie. Toute reproduction, même partielle, est soumise à autorisation écrite.</p>
      </div>

      <div>
        <h3>Crédits</h3>
        <p>Design &amp; développement : AquaPro Studio. Typographies : Bricolage Grotesque, Inter, Instrument Serif (Google Fonts). Icônes : SVG sur mesure.</p>
      </div>

      <div>
        <h3>Médiation de la consommation</h3>
        <p>Conformément à l'article L.612-1 du Code de la consommation, AquaPro adhère au médiateur CMAP (Centre de Médiation et d'Arbitrage de Paris), 39 avenue Franklin Roosevelt, 75008 Paris — <a href="mailto:consommation@cmap.fr" style="color: var(--accent);">consommation@cmap.fr</a></p>
      </div>

    </article>
  </div>
</section>
""")


# ---------- PRIVACY ----------
PAGES["privacy.html"] = dict(
    title="Politique de confidentialité — AquaPro Plomberie",
    description="Politique de confidentialité d'AquaPro : données collectées, durée de conservation, droits RGPD, cookies.",
    nav="privacy",
    body="""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Confidentialité</span></nav>
    <h1>Politique de confidentialité</h1>
    <p class="lead">Dernière mise à jour : janvier 2026.</p>
  </div>
</section>

<section class="section">
  <div class="container-narrow">
    <article style="display: flex; flex-direction: column; gap: var(--space-5);">

      <div>
        <h3>Données collectées</h3>
        <p>Lors de l'utilisation de ce site, nous collectons les informations que vous nous communiquez via les formulaires (nom, prénom, téléphone, e-mail, adresse, description du besoin). Aucune donnée n'est collectée à votre insu.</p>
      </div>

      <div>
        <h3>Finalité du traitement</h3>
        <p>Vos données servent uniquement à : vous recontacter pour préparer l'intervention, établir un devis, émettre la facture, gérer le SAV. Elles ne sont jamais cédées à des tiers commerciaux.</p>
      </div>

      <div>
        <h3>Durée de conservation</h3>
        <p>Données client : 5 ans après la dernière intervention (obligation comptable). Demandes sans suite : 3 ans. Les données sont ensuite supprimées définitivement.</p>
      </div>

      <div>
        <h3>Vos droits RGPD</h3>
        <p>Conformément au Règlement Général sur la Protection des Données, vous disposez d'un droit d'accès, de rectification, d'effacement, de portabilité et d'opposition sur vos données.</p>
        <p>Pour exercer ces droits, contactez : <a href="mailto:rgpd@aquapro-plomberie.fr" style="color: var(--accent);">rgpd@aquapro-plomberie.fr</a></p>
      </div>

      <div>
        <h3>Cookies</h3>
        <p>Ce site utilise uniquement des cookies techniques nécessaires au fonctionnement (préférence de thème clair/sombre stockée en localStorage). Aucun cookie publicitaire ou de traçage tiers n'est déposé.</p>
      </div>

      <div>
        <h3>Sécurité</h3>
        <p>Vos données sont stockées sur des serveurs OVH localisés en France, chiffrés au repos et en transit (TLS 1.3). Accès limité aux salariés AquaPro habilités.</p>
      </div>

      <div>
        <h3>Réclamation auprès de la CNIL</h3>
        <p>En cas de désaccord sur le traitement de vos données, vous pouvez saisir la <a href="https://www.cnil.fr" target="_blank" rel="noopener" style="color: var(--accent);">CNIL</a> — 3 place de Fontenoy, 75007 Paris.</p>
      </div>

    </article>
  </div>
</section>
""")


# ============== BUILD ==============

if __name__ == "__main__":
    print("Generating AquaPro pages...")
    for filename, conf in PAGES.items():
        render(filename, conf["title"], conf["description"], conf["nav"], conf["body"])
    print(f"\nDone. {len(PAGES)} pages generated.")
