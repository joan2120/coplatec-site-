# -*- coding: utf-8 -*-
"""Generates COPLATEC static pages from shared nav/footer templates.
Run: python build.py (see gen.py for the actual page content).
"""
import pathlib

BASE = pathlib.Path(__file__).parent

NAV_LINKS = [
    ("Accueil", "{rel}index.html", None),
    ("À propos", "{rel}a-propos.html", None),
    ("Solutions", "{rel}solutions/index.html", "solutions"),
    ("Catalogue", "{rel}catalogue.html", None),
    ("Services", "{rel}services.html", None),
    ("Secteurs", "{rel}secteurs.html", None),
    ("Actualités", "{rel}actualites.html", None),
    ("Contact", "{rel}contact.html", None),
]

SOLUTIONS_SUB = [
    ("Équipements bancaires", "{rel}solutions/bancaires.html"),
    ("Matériel bancaire", "{rel}solutions/securite-bancaire.html"),
    ("Vidéosurveillance et contrôle d'accès", "{rel}solutions/videosurveillance.html"),
    ("Infrastructures informatiques", "{rel}solutions/informatique.html"),
    ("Réseaux et câblage", "{rel}solutions/reseaux.html"),
    ("Maintenance et SAV", "{rel}solutions/maintenance-sav.html"),
]

def brand_logo_html(rel):
    return ('<span class="brand-logo-chip"><img class="brand-logo" '
            'src="{rel}assets/img/logo-nav.jpg" alt="COPLATEC SARL"></span>').format(rel=rel)

WA_FLOAT = '''<a class="wa-float" href="https://wa.me/237699905266" target="_blank" rel="noopener" aria-label="Contacter COPLATEC sur WhatsApp">
  <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91C21.96 6.45 17.5 2 12.04 2Zm5.8 14.15c-.24.68-1.4 1.3-1.93 1.35-.5.06-1.03.28-3.42-.72-2.9-1.2-4.74-4.14-4.88-4.33-.14-.19-1.16-1.55-1.16-2.95 0-1.4.73-2.09.99-2.38.26-.28.57-.35.76-.35h.55c.18 0 .42-.03.65.5.24.55.8 1.94.87 2.08.07.14.11.3.02.49-.09.19-.14.3-.28.46-.14.16-.29.36-.42.48-.14.14-.28.29-.12.56.16.28.72 1.19 1.55 1.93 1.06.95 1.96 1.24 2.24 1.38.28.14.44.12.6-.07.16-.2.68-.79.87-1.06.19-.28.37-.23.63-.14.26.09 1.64.77 1.92.91.28.14.47.21.54.33.07.12.07.68-.17 1.36Z"/></svg>
</a>'''

def nav_html(rel, active):
    items = []
    for label, href_tpl, key in NAV_LINKS:
        href = href_tpl.format(rel=rel)
        cls = "nav-link"
        if label == active:
            cls += " active"
        if key == "solutions":
            sub = "".join('<a href="{}">{}</a>'.format(h.format(rel=rel), l) for l, h in SOLUTIONS_SUB)
            items.append(
                '<li><a href="{href}" class="{cls}">{label}</a>'
                '<div class="nav-dropdown"><div class="nav-dropdown-inner">{sub}</div></div></li>'
                .format(href=href, cls=cls, label=label, sub=sub)
            )
        else:
            items.append('<li><a href="{href}" class="{cls}">{label}</a></li>'.format(href=href, cls=cls, label=label))
    nav_items = "\n      ".join(items)

    mobile_items = []
    for label, href_tpl, key in NAV_LINKS:
        href = href_tpl.format(rel=rel)
        mobile_items.append('<a href="{href}" class="top-link">{label}</a>'.format(href=href, label=label))
        if key == "solutions":
            sub = "".join('<a href="{}">{}</a>'.format(h.format(rel=rel), l) for l, h in SOLUTIONS_SUB)
            mobile_items.append('<div class="mobile-submenu">{}</div>'.format(sub))
    mobile_items_html = "\n  ".join(mobile_items)

    return '''<nav class="nav" id="nav" data-over-hero="true">
  <div class="container">
    <a href="{rel}index.html" class="brand">{mark}</a>
    <ul class="nav-links">
      {nav_items}
    </ul>
    <div class="nav-right">
      <a href="{rel}contact.html#devis" class="btn btn-primary nav-cta">Demander un devis</a>
      <button class="burger" id="burgerBtn" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</nav>

<div class="mobile-menu" id="mobileMenu">
  {mobile_items}
  <a href="{rel}contact.html#devis" class="btn btn-primary">Demander un devis</a>
</div>'''.format(rel=rel, mark=brand_logo_html(rel), nav_items=nav_items, mobile_items=mobile_items_html)


def footer_html(rel):
    return '''<footer>
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <div class="brand">{mark}</div>
        <p>Partenaire de confiance des banques, entreprises et institutions camerounaises depuis 2006.</p>
      </div>
      <div class="footer-col">
        <h5>Solutions</h5>
        <ul>
          <li><a href="{rel}solutions/bancaires.html">Équipements bancaires</a></li>
          <li><a href="{rel}solutions/securite-bancaire.html">Matériel bancaire</a></li>
          <li><a href="{rel}solutions/videosurveillance.html">Vidéosurveillance</a></li>
          <li><a href="{rel}solutions/informatique.html">Infrastructures informatiques</a></li>
          <li><a href="{rel}solutions/reseaux.html">Réseaux et câblage</a></li>
          <li><a href="{rel}solutions/maintenance-sav.html">Maintenance et SAV</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Entreprise</h5>
        <ul>
          <li><a href="{rel}a-propos.html">À propos</a></li>
          <li><a href="{rel}catalogue.html">Catalogue</a></li>
          <li><a href="{rel}services.html">Services</a></li>
          <li><a href="{rel}secteurs.html">Secteurs</a></li>
          <li><a href="{rel}actualites.html">Actualités</a></li>
          <li><a href="{rel}contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Contact</h5>
        <ul>
          <li><address>Rue Bébé Eyidi, Decage, Akwa — BP 574, Douala, Cameroun</address></li>
          <li><a href="tel:+237699905266">+237 699 90 52 66</a></li>
          <li><a href="tel:+237677779923">+237 677 77 99 23</a></li>
          <li><a href="tel:+237621277685">+237 621 27 76 85</a></li>
          <li><a href="mailto:coplatecsarl@yahoo.fr">coplatecsarl@yahoo.fr</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year></span> COPLATEC SARL — RC/DLA/06/B/324</span>
      <span><a href="{rel}credits.html">Crédits photos</a> · Prototype de conception — non contractuel</span>
    </div>
  </div>
</footer>'''.format(rel=rel, mark=brand_logo_html(rel))


def page(rel, nav_active, title, description, body):
    return '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="{rel}assets/css/styles.css">
</head>
<body>

{nav}

{body}

{footer}

{wa}

<script src="{rel}assets/js/main.js"></script>
</body>
</html>
'''.format(title=title, description=description, rel=rel, nav=nav_html(rel, nav_active), body=body, footer=footer_html(rel), wa=WA_FLOAT)


def solution_detail_body(rel, breadcrumb_label, eyebrow, h1, lede, hero_img, avantages, domaines, specs, gallery, prev_link, next_link):
    """avantages: list[(title, desc)]; domaines: list[str] (cas d'usage / domaines d'application);
    specs: list[(key, value)] real facts only; gallery: list[(path relative to assets/img/, alt text)].
    hero_img is also relative to assets/img/ (e.g. "catalogue/vault-room.jpg" or "stock/solution-reseaux.jpg")."""
    avantages_html = "\n      ".join(
        '<article class="value-card"><h3>{t}</h3><p>{d}</p></article>'.format(t=t, d=d) for t, d in avantages
    )
    domaines_html = "\n      ".join(
        '<div class="why-item"><svg viewBox="0 0 24 24" fill="none"><path d="M4 12l6 6L20 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><div><h4>{t}</h4><p>{d}</p></div></div>'.format(t=t, d=d)
        for t, d in domaines
    )
    specs_html = "\n      ".join(
        '<div class="spec-item"><span class="k">{k}</span><span class="v">{v}</span></div>'.format(k=k, v=v)
        for k, v in specs
    )
    gallery_html = "\n      ".join(
        '<a href="{rel}assets/img/{img}" target="_blank" rel="noopener"><img src="{rel}assets/img/{img}" alt="{alt}" loading="lazy"></a>'.format(rel=rel, img=img, alt=alt)
        for img, alt in gallery
    )
    return '''<header class="page-hero has-photo" style="background-image:url('{rel}assets/img/{hero_img}');">
  <div class="page-hero-overlay"></div>
  <div class="container">
    <div class="breadcrumb"><a href="{rel}index.html">Accueil</a><span>/</span><a href="{rel}solutions/index.html">Solutions</a><span>/</span><span>{breadcrumb_label}</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>{eyebrow}</div>
        <h1 data-reveal data-reveal-delay="1">{h1}</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">{lede}</p>
        <div class="hero-actions" data-reveal data-reveal-delay="3" style="margin-top:32px;">
          <a href="{rel}contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
          <a href="{rel}assets/CATALOGUE-COPLATEC.pdf" class="btn btn-on-navy" target="_blank" rel="noopener">Télécharger la brochure</a>
        </div>
      </div>
    </div>
  </div>
</header>

<section class="section hairline">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow" data-reveal>AVANTAGES</div>
      <h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Pourquoi cette solution fait la différence.</h2>
    </div>
    <div class="grid-3" data-reveal>
      {avantages}
    </div>
  </div>
</section>

<section class="section hairline bg-gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow" data-reveal>DOMAINES D'APPLICATION</div>
      <h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Des situations concrètes, sur le terrain.</h2>
    </div>
    <div class="why-list" data-reveal>
      {domaines}
    </div>
  </div>
</section>

<section class="section hairline">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow" data-reveal>CARACTÉRISTIQUES</div>
      <h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Ce que comprend cette offre.</h2>
      <p class="section-lede" data-reveal data-reveal-delay="2" style="margin-top:14px;">Caractéristiques techniques détaillées communiquées sur devis, selon les marques et modèles disponibles au moment de votre projet.</p>
    </div>
    <div class="spec-list" data-reveal>
      {specs}
    </div>
  </div>
</section>

<section class="section hairline bg-gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow" data-reveal>GALERIE</div>
      <h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Aperçu des équipements.</h2>
    </div>
    <div class="gallery-grid" data-reveal>
      {gallery}
    </div>
  </div>
</section>

<section class="section hairline">
  <div class="container" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:20px;">
    <a href="{prev_href}" class="btn btn-ghost" data-reveal>← {prev_label}</a>
    <a href="{next_href}" class="btn btn-ghost" data-reveal>{next_label} →</a>
  </div>
</section>

<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>PARLONS DE VOTRE PROJET</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Construisons ensemble les solutions qui feront avancer votre organisation.</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="{rel}contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="{rel}assets/CATALOGUE-COPLATEC.pdf" class="btn btn-on-navy" target="_blank" rel="noopener">Télécharger la brochure</a>
    </div>
  </div>
</section>'''.format(
        rel=rel, breadcrumb_label=breadcrumb_label, eyebrow=eyebrow, h1=h1, lede=lede, hero_img=hero_img,
        avantages=avantages_html, domaines=domaines_html, specs=specs_html, gallery=gallery_html,
        prev_href=prev_link[1], prev_label=prev_link[0], next_href=next_link[1], next_label=next_link[0],
    )


def write(path, content):
    full = BASE / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding="utf-8")
    print("wrote", path, len(content), "chars")
