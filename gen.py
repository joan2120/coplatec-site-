# -*- coding: utf-8 -*-
import json
import pathlib
import build as b

ORDER = ["bancaires", "securite-bancaire", "videosurveillance", "informatique", "reseaux", "maintenance-sav"]
LABELS = {
    "bancaires": "Équipements bancaires",
    "securite-bancaire": "Matériel bancaire",
    "videosurveillance": "Vidéosurveillance et contrôle d'accès",
    "informatique": "Infrastructures informatiques",
    "reseaux": "Réseaux et câblage",
    "maintenance-sav": "Maintenance et SAV",
}

def adj(slug):
    i = ORDER.index(slug)
    prev_slug = ORDER[i - 1]
    next_slug = ORDER[(i + 1) % len(ORDER)]
    return (LABELS[prev_slug], "{}.html".format(prev_slug)), (LABELS[next_slug], "{}.html".format(next_slug))

SOLUTIONS = {
    "bancaires": dict(
        eyebrow="ÉQUIPEMENTS BANCAIRES",
        h1="Des équipements bancaires fiables, du premier jour à la maintenance.",
        lede="Distributeurs automatiques, compteuses de billets et de pièces, détecteurs de faux billets, traitement des chèques et consommables — nous couvrons tout le cycle de vie de vos équipements.",
        hero_img="products/bancaires-dab-2.jpg",
        thumb_img="products/bancaires-dab-2.jpg",
        avantages=[
            ("Disponibilité maximale", "Des équipements opérationnels en continu, grâce à un stock de pièces détachées disponible rapidement."),
            ("Marques reconnues", "NCR, Diebold Nixdorf, Wincor — des équipementiers de référence dans le secteur bancaire."),
            ("Formation incluse", "Vos équipes techniques internes montent en compétence sur chaque équipement déployé."),
        ],
        domaines=[
            ("Déploiement d'un nouveau DAB en agence", "De l'installation à la mise en service, un accompagnement complet sur site."),
            ("Comptage et tri de billets et de pièces", "Des équipements de caisse fiables pour vos opérations quotidiennes."),
            ("Détection de faux billets", "Un contrôle rapide en caisse comme en back-office."),
            ("Émission sécurisée de chèques", "Un traitement documentaire fiable, multi-comptes et multi-devises."),
        ],
        specs=[
            ("Marques distribuées", "NCR, Diebold Nixdorf, Wincor"),
            ("Traitement des chèques", "Logiciel AICS — multi-comptes, multi-utilisateurs, multi-devises"),
            ("Formation", "Sur site et à l'étranger"),
            ("Consommables", "Rubans, pièces détachées, supports magnétiques"),
        ],
        gallery=[
            ("products/bancaires-compteuse-glory-220.jpg", "Compteuse de billets Glory GFS-220"),
            ("products/bancaires-compteuse-kisan.jpg", "Compteuse de billets Kisan Newton III"),
            ("products/bancaires-dab-2.jpg", "Distributeur automatique de billets"),
            ("products/bancaires-compteuse-cassida.jpg", "Compteuse de billets Cassida"),
            ("products/bancaires-compteuse-glory-duo.jpg", "Compteuses de billets Glory GFS-200 / GFS-220F"),
            ("products/bancaires-compteuse-2.jpg", "Compteuse de billets multi-devises"),
            ("products/bancaires-compteuse-3.jpg", "Compteuse de billets — autre modèle"),
            ("products/bancaires-detecteur-uv.jpg", "Détecteur de faux billets UV"),
            ("products/bancaires-detecteur-2.jpg", "Détecteur de faux billets portable"),
            ("products/bancaires-scanner-cheques.jpg", "Scanner de traitement de chèques"),
            ("products/bancaires-horodateur-bio.jpg", "Terminal de traitement documentaire"),
            ("products/bancaires-gaufreuse-manuelle.jpg", "Gaufreuse manuelle pour documents sécurisés"),
            ("products/bancaires-consommables-rouleaux.jpg", "Rouleaux de papier pour DAB et imprimantes"),
        ],
    ),
    "securite-bancaire": dict(
        eyebrow="MATÉRIEL BANCAIRE",
        h1="Protégez vos valeurs avec des équipements certifiés.",
        lede="Coffres-forts, armoires ignifuges, portes fortes et solutions de protection dimensionnés selon les normes du secteur bancaire.",
        hero_img="products/securite-grand-coffre.jpg",
        thumb_img="products/securite-grand-coffre.jpg",
        avantages=[
            ("Résistance certifiée", "Des équipements conçus pour résister à l'effraction et au feu."),
            ("Dimensionnement sur mesure", "Une capacité adaptée à vos volumes réels de valeurs et de documents."),
            ("Conformité aux normes", "Une installation respectueuse des exigences du secteur bancaire."),
        ],
        domaines=[
            ("Sécurisation des espèces en agence", "Des coffres-forts adaptés au volume d'activité de votre point de vente."),
            ("Protection contre l'incendie", "Des armoires ignifuges pour vos documents et supports sensibles."),
            ("Salle des coffres et casiers de sécurité", "Un accès restreint et tracé aux espaces les plus sensibles."),
            ("Mise aux normes d'une agence existante", "Un audit et une mise à niveau de vos équipements de sécurité."),
        ],
        specs=[
            ("Équipements", "Coffres-forts, armoires ignifuges, portes fortes"),
            ("Secteurs d'application", "Agences bancaires, entreprises, administrations"),
            ("Installation", "Réalisée par nos équipes techniques"),
            ("Accompagnement", "Audit, dimensionnement, mise en service"),
        ],
        gallery=[
            ("products/securite-grand-coffre.jpg", "Coffre-fort certifié"),
            ("products/securite-coffre-chubbsafes.jpg", "Coffre-fort haute sécurité"),
            ("products/securite-coffre-double-porte.jpg", "Coffre-fort à double porte"),
            ("products/securite-coffre-ouvert.jpg", "Coffre-fort ouvert"),
            ("products/securite-armoire-ignifuge-ouverte.jpg", "Armoire ignifuge pour documents"),
            ("products/securite-armoire-cles.jpg", "Armoire à clés sécurisée"),
            ("products/securite-cles-coffre.jpg", "Casiers de sécurité et clés"),
            ("products/securite-armoire.jpg", "Armoire de sécurité"),
            ("products/securite-cabinet.jpg", "Coffre en agence"),
            ("products/securite-porte-grille.jpg", "Porte grillagée de sécurité"),
            ("products/securite-scelle-clip.jpg", "Scellé de sécurité pour transport de fonds"),
            ("products/securite-scelles-sacs.jpg", "Scellés de sacs de valeurs"),
            ("products/securite-digicode.jpg", "Digicode électronique de coffre"),
        ],
    ),
    "videosurveillance": dict(
        eyebrow="VIDÉOSURVEILLANCE ET CONTRÔLE D'ACCÈS",
        h1="Voyez ce qui se passe sur vos sites, en temps réel.",
        lede="Caméras IP, enregistreurs et contrôle d'accès intégrés pour superviser vos agences, sièges et sites industriels.",
        hero_img="products/acces-tourniquet-cage.jpg",
        thumb_img="products/acces-tourniquet-cage.jpg",
        avantages=[
            ("Supervision continue", "Une couverture multi-sites pilotable depuis un point central."),
            ("Enregistrement fiable", "Des images exploitables en cas d'incident, conservées selon vos besoins."),
            ("Contrôle d'accès intégré", "Vidéosurveillance et gestion des accès pensées comme un seul système."),
        ],
        domaines=[
            ("Surveillance d'agence bancaire", "Une supervision continue des zones d'accueil et des zones de valeurs."),
            ("Contrôle d'accès aux zones sensibles", "Tourniquets, portillons et sas pour un accès restreint et journalisé."),
            ("Supervision de sites industriels", "Une couverture adaptée aux contraintes des environnements de production."),
            ("Filtrage et inspection", "Scanners à rayons X et barrières pour sécuriser les points d'entrée sensibles."),
        ],
        specs=[
            ("Composants", "Caméras IP, enregistreurs, tourniquets, portillons, scanners"),
            ("Supervision", "Centralisée, multi-sites"),
            ("Installation", "Étude préalable et mise en service sur site"),
            ("Maintenance", "Contrat de suivi disponible"),
        ],
        gallery=[
            ("products/acces-tourniquet-cage.jpg", "Tourniquet à cage complète"),
            ("products/acces-tourniquet-trepied.jpg", "Tourniquet trépied"),
            ("products/acces-portillon-vitre.jpg", "Portillon vitré à reconnaissance faciale"),
            ("products/acces-barriere-levante.jpg", "Barrière levante"),
            ("products/acces-portail-coulissant.jpg", "Portail coulissant motorisé"),
            ("products/acces-scanner-rayons-x.jpg", "Scanner à rayons X pour bagages"),
            ("products/acces-tourniquet-chantier.jpg", "Tourniquet installé sur site"),
        ],
    ),
    "informatique": dict(
        eyebrow="INFRASTRUCTURES INFORMATIQUES",
        h1="Des postes de travail et des serveurs à la hauteur de vos ambitions.",
        lede="Ordinateurs, serveurs, imprimantes et solutions de stockage professionnelles dimensionnés pour la croissance réelle de votre organisation.",
        hero_img="products/informatique-ordinateur.jpg",
        thumb_img="products/informatique-ordinateur.jpg",
        avantages=[
            ("Infrastructure évolutive", "Un parc dimensionné pour absorber la croissance de vos équipes."),
            ("Matériel de marques reconnues", "IBM, HP, Dell, Canon, Lexmark, Samsung — des équipements durables."),
            ("Consommables disponibles", "Un approvisionnement continu pour éviter toute interruption d'activité."),
        ],
        domaines=[
            ("Renouvellement d'un parc informatique", "Un remplacement planifié, sans interruption de service."),
            ("Déploiement de serveurs", "Une architecture dimensionnée pour vos applications critiques."),
            ("Équipement d'un nouveau site", "Postes de travail, imprimantes et stockage installés clé en main."),
            ("Approvisionnement en consommables", "Un réassort régulier pour vos imprimantes et postes de travail."),
        ],
        specs=[
            ("Équipements", "Ordinateurs, serveurs, imprimantes, stockage"),
            ("Marques", "IBM, HP, Dell, Canon, Lexmark, Samsung"),
            ("Consommables", "Disponibles en continu"),
            ("Support", "Installation et maintenance incluses"),
        ],
        gallery=[
            ("products/informatique-ordinateur.jpg", "Poste de travail"),
            ("products/informatique-imprimante.jpg", "Imprimante multifonction"),
            ("products/informatique-traceur.jpg", "Traceur grand format"),
            ("products/informatique-peripheriques.jpg", "Périphériques informatiques"),
            ("products/informatique-consommables-encre.jpg", "Consommables et cartouches d'encre"),
            ("products/informatique-telephone-ip.jpg", "Téléphone IP de bureau"),
            ("products/informatique-visioconference.jpg", "Système de visioconférence"),
        ],
    ),
    "reseaux": dict(
        eyebrow="RÉSEAUX ET CÂBLAGE",
        h1="Des réseaux structurés pour absorber la croissance de vos équipes.",
        lede="Switches, câblage structuré, réseaux d'entreprise, Wi-Fi professionnel et baies réseau — une infrastructure pensée pour durer.",
        hero_img="stock/solution-reseaux.jpg",
        thumb_img="stock/solution-reseaux.jpg",
        avantages=[
            ("Infrastructure évolutive", "Un réseau dimensionné pour la croissance réelle de votre organisation."),
            ("Méthode éprouvée", "Étude préalable, câblage structuré, tests et recette avant mise en service."),
            ("Couverture complète", "Réseaux filaires et Wi-Fi professionnel pensés comme un seul système."),
        ],
        domaines=[
            ("Câblage réseau d'un nouveau site", "Une infrastructure réseau structurée dès l'installation."),
            ("Extension d'un réseau existant", "Une croissance maîtrisée, sans repartir de zéro."),
            ("Déploiement de Wi-Fi professionnel", "Une couverture fiable sur l'ensemble de vos locaux."),
            ("Mise en conformité d'une baie réseau", "Un rangement et un étiquetage conformes aux bonnes pratiques."),
        ],
        specs=[
            ("Composants", "Switches, câblage structuré, baies réseau"),
            ("Couverture", "Réseaux d'entreprise, Wi-Fi professionnel"),
            ("Méthode", "Étude, câblage, tests et recette"),
            ("Évolutivité", "Dimensionné pour la croissance de vos équipes"),
        ],
        gallery=[
            ("stock/solution-reseaux.jpg", "Baie de brassage réseau"),
        ],
    ),
    "maintenance-sav": dict(
        eyebrow="MAINTENANCE ET SERVICE APRÈS-VENTE",
        h1="Un seul partenaire, du conseil à la maintenance.",
        lede="Installation, maintenance préventive et corrective, support technique, formation et assistance — nous restons présents bien après la livraison.",
        hero_img="catalogue/atm-technician.jpg",
        thumb_img="catalogue/atm-technician.jpg",
        avantages=[
            ("Un interlocuteur unique", "Du conseil initial à la maintenance, un seul point de contact pour tout le projet."),
            ("Contrats adaptés", "Des formules de maintenance dimensionnées selon votre activité et vos risques."),
            ("Transfert de compétences", "Vos équipes gagnent en autonomie sur la durée grâce à nos formations."),
        ],
        domaines=[
            ("Intégration d'un nouvel équipement", "Une mise en cohérence avec vos systèmes existants."),
            ("Contrat de maintenance annuel", "Une couverture planifiée pour limiter les interruptions."),
            ("Formation des équipes techniques", "Une montée en compétence sur les équipements déployés."),
            ("Conseil en amont d'un projet", "Des recommandations indépendantes avant tout investissement."),
        ],
        specs=[
            ("Prestations", "Installation, intégration, maintenance, support"),
            ("Formules", "Contrats de maintenance préventive et corrective"),
            ("Formation", "Transfert de compétences à vos équipes"),
            ("Disponibilité", "Équipe technique locale"),
        ],
        gallery=[
            ("catalogue/atm-technician.jpg", "Intervention technique sur site"),
            ("products/maintenance-trousse-outils.jpg", "Trousse à outils technicien"),
            ("products/maintenance-chaussure-securite.jpg", "Chaussure de sécurité"),
            ("products/maintenance-gants-protection.jpg", "Gants de protection"),
            ("products/maintenance-lunettes-protection.jpg", "Lunettes de protection"),
        ],
    ),
}

def gen_solution_pages():
    for slug, data in SOLUTIONS.items():
        prev_link, next_link = adj(slug)
        body = b.solution_detail_body(
            rel="../", breadcrumb_label=LABELS[slug], eyebrow=data["eyebrow"], h1=data["h1"], lede=data["lede"],
            hero_img=data["hero_img"], avantages=data["avantages"], domaines=data["domaines"],
            specs=data["specs"], gallery=data["gallery"],
            prev_link=prev_link, next_link=next_link,
        )
        content = b.page(
            rel="../", nav_active="Solutions",
            title="{} — COPLATEC".format(LABELS[slug]),
            description=data["lede"],
            body=body,
        )
        b.write("solutions/{}.html".format(slug), content)


def gen_solutions_hub():
    cards = []
    for slug in ORDER:
        d = SOLUTIONS[slug]
        cards.append('''<article class="photo-card">
        <div class="thumb"><img src="../assets/img/{thumb}" alt="{label} — COPLATEC" loading="lazy"></div>
        <div class="body">
          <h3>{label}</h3>
          <p>{lede}</p>
          <a href="{slug}.html" class="card-link">Découvrir <span class="btn-arrow">→</span></a>
        </div>
      </article>'''.format(thumb=d["thumb_img"], label=LABELS[slug], lede=d["lede"], slug=slug))
    cards_html = "\n      ".join(cards)
    body = '''<header class="page-hero has-photo" style="background-image:url('../assets/img/stock/hero-controlroom.jpg');">
  <div class="page-hero-overlay"></div>
  <div class="container">
    <div class="breadcrumb"><a href="../index.html">Accueil</a><span>/</span><span>Solutions</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>NOS SOLUTIONS</div>
        <h1 data-reveal data-reveal-delay="1">Des solutions professionnelles, pensées pour durer.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Des équipements bancaires à la maintenance, en passant par la sécurité, l'informatique et les réseaux — nous couvrons l'ensemble de vos infrastructures.</p>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <div class="grid-3" data-reveal>
      {cards}
    </div>
  </div>
</section>
<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>PARLONS DE VOTRE PROJET</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Une question sur l'une de nos solutions ?</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="../contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="../contact.html" class="btn btn-on-navy">Nous contacter</a>
    </div>
  </div>
</section>'''.format(cards=cards_html)
    content = b.page(
        rel="../", nav_active="Solutions",
        title="Nos solutions — COPLATEC",
        description="Équipements bancaires, matériel bancaire, vidéosurveillance, infrastructures informatiques, réseaux et câblage, maintenance et SAV — l'offre complète de COPLATEC.",
        body=body,
    )
    b.write("solutions/index.html", content)


SECTORS = [
    ("Banques", "sector-banque.jpg", "Continuité de service et lutte contre la fraude sont au cœur de la relation client.", ["DAB", "Traitement des chèques", "Matériel bancaire"]),
    ("Microfinances", "sector-microfinance.jpg", "Des infrastructures fiables et abordables pour accompagner la croissance des établissements de microfinance.", ["Équipements de caisse", "Informatique", "Maintenance"]),
    ("Administrations publiques", "sector-administration.jpg", "Robustesse, traçabilité et continuité de service pour les usagers.", ["Réseaux", "Contrôle d'accès", "Support long terme"]),
    ("Industries", "sector-industrie.jpg", "Supervision des sites de production et équipements pensés pour la durée.", ["Vidéosurveillance", "Câblage", "Services managés"]),
    ("Hôpitaux", "sector-hopital.jpg", "Des systèmes qui doivent rester disponibles et sécurisés en toutes circonstances.", ["Réseaux critiques", "Sécurité", "Maintenance préventive"]),
    ("Universités", "sector-universite.jpg", "Accompagner la digitalisation des établissements avec des infrastructures adaptées aux usages.", ["Informatique", "Réseaux", "Formation"]),
    ("Télécommunications", "sector-telecom.jpg", "Des infrastructures capables d'absorber la croissance rapide des usages numériques.", ["Réseaux", "Supervision", "Cybersécurité"]),
    ("Commerce", "sector-commerce.jpg", "Protéger les transactions et les espaces commerciaux tout en restant opérationnel en continu.", ["Vidéosurveillance", "Sécurité", "Équipements bancaires"]),
    ("Énergie", "sector-energie.jpg", "Des infrastructures pensées pour la protection de sites stratégiques et critiques.", ["Contrôle d'accès", "Supervision", "Réseaux robustes"]),
]

def gen_secteurs():
    cards = []
    for name, img, desc, tags in SECTORS:
        tags_html = "".join('<span>{}</span>'.format(t) for t in tags)
        cards.append('''<article class="sector-card">
        <div class="thumb"><img src="assets/img/stock/{img}" alt="{name} — COPLATEC" loading="lazy"></div>
        <div class="body">
          <h3>{name}</h3>
          <p>{desc}</p>
          <div class="sector-tags">{tags}</div>
        </div>
      </article>'''.format(img=img, name=name, desc=desc, tags=tags_html))
    cards_html = "\n      ".join(cards)
    body = '''<header class="page-hero has-photo" style="background-image:url('assets/img/stock/sector-industrie.jpg');">
  <div class="page-hero-overlay"></div>
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Secteurs</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>NOS SECTEURS</div>
        <h1 data-reveal data-reveal-delay="1">Des secteurs différents, une même exigence.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Chaque organisation a ses propres contraintes. Voici quelques-uns des secteurs que nous accompagnons au quotidien — notre expertise s'étend à bien d'autres environnements professionnels.</p>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <div class="grid-3" data-reveal>
      {cards}
    </div>
  </div>
</section>
<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>PARLONS DE VOTRE PROJET</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Votre secteur n'est pas listé ? Parlons-en quand même.</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="contact.html" class="btn btn-on-navy">Nous contacter</a>
    </div>
  </div>
</section>'''.format(cards=cards_html)
    content = b.page(
        rel="", nav_active="Secteurs",
        title="Secteurs accompagnés — COPLATEC",
        description="Banques, microfinances, administrations, industries, hôpitaux, universités, télécommunications, commerce, énergie : découvrez comment COPLATEC accompagne chaque secteur.",
        body=body,
    )
    b.write("secteurs.html", content)


NEWS = [
    ("Réalisation", "Modernisation d'un parc de distributeurs automatiques à Douala", "Déploiement et supervision d'un réseau de DAB pour un établissement bancaire de premier plan, en coordination avec les équipes techniques internes du client."),
    ("Nouveau produit", "Extension de notre gamme de détecteurs de faux billets", "De nouveaux modèles plus rapides, intégrés à notre offre d'équipements bancaires pour les agences à fort trafic."),
    ("Conseil", "Sécuriser l'émission de chèques en entreprise : les bonnes pratiques", "Nos recommandations pour réduire les risques de fraude documentaire au sein des organisations."),
    ("Innovation", "Vers une supervision plus intelligente des infrastructures critiques", "Comment la maintenance prédictive change la manière dont nous protégeons les systèmes de nos clients."),
    ("Événement", "COPLATEC aux côtés des institutions financières camerounaises", "Retour sur nos échanges avec plusieurs établissements bancaires autour des enjeux de sécurité et de continuité de service."),
    ("Conseil", "Bien dimensionner son contrat de maintenance", "Les questions à se poser avant de choisir une formule de maintenance adaptée à son activité."),
]

def gen_actualites():
    cards = []
    for tag, title, desc in NEWS:
        cards.append('''<article class="news-card">
        <div class="news-meta"><span class="news-tag">{tag}</span><span>2026</span></div>
        <h3>{title}</h3>
        <p>{desc}</p>
      </article>'''.format(tag=tag, title=title, desc=desc))
    cards_html = "\n      ".join(cards)
    body = '''<header class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Actualités</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>ACTUALITÉS</div>
        <h1 data-reveal data-reveal-delay="1">Ce qui se passe chez COPLATEC.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Nouveaux produits, innovations, réalisations, événements et conseils — suivez l'actualité de COPLATEC.</p>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <div class="grid-3" data-reveal>
      {cards}
    </div>
  </div>
</section>
<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>PARLONS DE VOTRE PROJET</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Construisons ensemble les solutions qui feront avancer votre organisation.</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="contact.html" class="btn btn-on-navy">Nous contacter</a>
    </div>
  </div>
</section>'''.format(cards=cards_html)
    content = b.page(
        rel="", nav_active="Actualités",
        title="Actualités — COPLATEC",
        description="Nouveaux produits, innovations, réalisations, événements et conseils de COPLATEC.",
        body=body,
    )
    b.write("actualites.html", content)


def gen_contact():
    solution_options = "\n            ".join('<option value="{l}">{l}</option>'.format(l=l) for l in LABELS.values())
    body = '''<header class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Contact</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>CONTACT</div>
        <h1 data-reveal data-reveal-delay="1">Parlons de votre projet.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Une question, un devis, une intervention à planifier&nbsp;? Notre équipe vous répond rapidement.</p>
      </div>
    </div>
  </div>
</header>

<section class="section hairline">
  <div class="container">
    <div class="contact-tiles" data-reveal>
      <div class="contact-tile"><svg viewBox="0 0 24 24" fill="none"><path d="M12 21s7-6.5 7-11.5A7 7 0 0 0 5 9.5C5 14.5 12 21 12 21Z" stroke="currentColor" stroke-width="1.3"/><circle cx="12" cy="9.5" r="2.2" stroke="currentColor" stroke-width="1.3"/></svg><div><h4>Adresse</h4><address>Rue Bébé Eyidi, Decage, Akwa — BP 574, Douala, Cameroun</address></div></div>
      <div class="contact-tile"><svg viewBox="0 0 24 24" fill="none"><path d="M4 5h4l2 5-2.5 1.5a11 11 0 0 0 5 5L14 14l5 2v4a2 2 0 0 1-2 2C9.6 22 2 14.4 2 7a2 2 0 0 1 2-2Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg><div><h4>Téléphone</h4><a href="tel:+237699905266">+237 699 90 52 66</a><br><a href="tel:+237677779923">+237 677 77 99 23</a><br><a href="tel:+237621277685">+237 621 27 76 85</a></div></div>
      <div class="contact-tile"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="5" width="18" height="14" rx="1.5" stroke="currentColor" stroke-width="1.3"/><path d="M4 6.5l8 6 8-6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg><div><h4>E-mail</h4><a href="mailto:coplatecsarl@yahoo.fr">coplatecsarl@yahoo.fr</a></div></div>
      <div class="contact-tile"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91C21.96 6.45 17.5 2 12.04 2Z" opacity=".12"/><path d="M17.84 16.15c-.24.68-1.4 1.3-1.93 1.35-.5.06-1.03.28-3.42-.72-2.9-1.2-4.74-4.14-4.88-4.33-.14-.19-1.16-1.55-1.16-2.95 0-1.4.73-2.09.99-2.38.26-.28.57-.35.76-.35h.55c.18 0 .42-.03.65.5.24.55.8 1.94.87 2.08.07.14.11.3.02.49-.09.19-.14.3-.28.46-.14.16-.29.36-.42.48-.14.14-.28.29-.12.56.16.28.72 1.19 1.55 1.93 1.06.95 1.96 1.24 2.24 1.38.28.14.44.12.6-.07.16-.2.68-.79.87-1.06.19-.28.37-.23.63-.14.26.09 1.64.77 1.92.91.28.14.47.21.54.33.07.12.07.68-.17 1.36Z"/></svg><div><h4>WhatsApp</h4><a href="https://wa.me/237699905266" target="_blank" rel="noopener">+237 699 90 52 66</a><br><a href="https://wa.me/237677779923" target="_blank" rel="noopener">+237 677 77 99 23</a></div></div>
    </div>
  </div>
</section>

<section class="section hairline bg-gray">
  <div class="container">
    <div class="section-head"><div class="eyebrow" data-reveal>NOUS TROUVER</div><h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Akwa, Douala.</h2></div>
    <div class="map-frame" data-reveal>
      <iframe src="https://www.google.com/maps?q=Rue+Bebe+Eyidi+Akwa+Douala+Cameroun&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Localisation de COPLATEC à Douala"></iframe>
    </div>
  </div>
</section>

<section class="section hairline" id="devis">
  <div class="container">
    <div class="section-head"><div class="eyebrow" data-reveal>DEMANDE DE DEVIS</div><h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Décrivez votre besoin, nous revenons vers vous.</h2></div>
    <div class="form-card" data-reveal>
      <form data-mailto-form="coplatecsarl@yahoo.fr" data-subject="Demande de devis - Site COPLATEC">
        <div class="form-row cols-2">
          <div class="field"><label>Nom complet <span class="req">*</span></label><input type="text" name="nom" required></div>
          <div class="field"><label>Entreprise / Institution</label><input type="text" name="entreprise"></div>
        </div>
        <div class="form-row cols-2" style="margin-top:20px;">
          <div class="field"><label>E-mail <span class="req">*</span></label><input type="email" name="email" required></div>
          <div class="field"><label>Téléphone <span class="req">*</span></label><input type="tel" name="telephone" required></div>
        </div>
        <div class="form-row cols-2" style="margin-top:20px;">
          <div class="field">
            <label>Solution concernée</label>
            <select name="solution">
              {solution_options}
              <option value="Autre">Autre</option>
            </select>
          </div>
          <div class="field"><label>Ville</label><input type="text" name="ville" placeholder="Douala, Yaoundé..."></div>
        </div>
        <div class="field" style="margin-top:20px;"><label>Décrivez votre besoin <span class="req">*</span></label><textarea name="message" required placeholder="Nombre d'équipements, contexte, délai souhaité..."></textarea></div>
        <div class="form-actions">
          <button type="submit" class="btn btn-primary">Envoyer la demande <span class="btn-arrow">→</span></button>
          <span class="form-note">Ouvre votre messagerie avec les informations pré-remplies.</span>
        </div>
      </form>
      <div class="form-success"><strong>Merci.</strong> Votre client de messagerie s'est ouvert avec votre demande pré-remplie — il ne vous reste qu'à l'envoyer.</div>
    </div>
  </div>
</section>

<section class="section hairline bg-gray">
  <div class="container">
    <div class="section-head"><div class="eyebrow" data-reveal>MESSAGE GÉNÉRAL</div><h2 class="section-title" data-reveal data-reveal-delay="1" style="margin-top:18px;">Une autre question ? Écrivez-nous.</h2></div>
    <div class="form-card" data-reveal style="max-width:640px;">
      <form data-mailto-form="coplatecsarl@yahoo.fr" data-subject="Message - Site COPLATEC">
        <div class="field"><label>Nom complet <span class="req">*</span></label><input type="text" name="nom" required></div>
        <div class="field" style="margin-top:20px;"><label>E-mail <span class="req">*</span></label><input type="email" name="email" required></div>
        <div class="field" style="margin-top:20px;"><label>Sujet</label><input type="text" name="sujet"></div>
        <div class="field" style="margin-top:20px;"><label>Message <span class="req">*</span></label><textarea name="message" required></textarea></div>
        <div class="form-actions">
          <button type="submit" class="btn btn-primary">Envoyer <span class="btn-arrow">→</span></button>
          <span class="form-note">Ouvre votre messagerie avec le message pré-rempli.</span>
        </div>
      </form>
      <div class="form-success"><strong>Merci.</strong> Votre client de messagerie s'est ouvert avec votre message pré-rempli.</div>
    </div>
  </div>
</section>'''.format(solution_options=solution_options)
    content = b.page(
        rel="", nav_active="Contact",
        title="Contact — COPLATEC",
        description="Contactez COPLATEC pour une demande de devis ou une question : téléphone, e-mail, WhatsApp, adresse à Douala.",
        body=body,
    )
    b.write("contact.html", content)


def gen_services():
    services = [
        ("Installation", "Mise en service de vos équipements sur site, par nos techniciens."),
        ("Intégration", "Mise en cohérence de vos nouveaux équipements avec vos systèmes existants."),
        ("Conseil", "Des recommandations indépendantes avant tout investissement."),
        ("Maintenance", "Des interventions préventives et correctives pour limiter les interruptions."),
        ("Formation", "Un transfert de compétences pour gagner en autonomie sur la durée."),
        ("Support technique", "Une équipe disponible pour répondre à vos incidents rapidement."),
        ("Audit technique", "Un état des lieux de vos installations avant mise à niveau."),
    ]
    cards = "\n      ".join(
        '<article class="value-card"><h3>{t}</h3><p>{d}</p></article>'.format(t=t, d=d) for t, d in services
    )
    body = '''<header class="page-hero has-photo" style="background-image:url('assets/img/catalogue/atm-technician.jpg');">
  <div class="page-hero-overlay"></div>
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Services</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>NOS SERVICES</div>
        <h1 data-reveal data-reveal-delay="1">Un accompagnement complet, au-delà de l'équipement.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Installation, intégration, conseil, maintenance, formation, support et audit technique — nous restons présents à chaque étape.</p>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <div class="grid-3" data-reveal>
      {cards}
    </div>
  </div>
</section>
<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>PARLONS DE VOTRE PROJET</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Besoin d'un accompagnement sur mesure ?</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="contact.html" class="btn btn-on-navy">Nous contacter</a>
    </div>
  </div>
</section>'''.format(cards=cards)
    content = b.page(
        rel="", nav_active="Services",
        title="Nos services — COPLATEC",
        description="Installation, intégration, conseil, maintenance, formation, support et audit technique — les services COPLATEC.",
        body=body,
    )
    b.write("services.html", content)


def gen_catalogue():
    products = []
    for slug in ORDER:
        d = SOLUTIONS[slug]
        for img, alt in d["gallery"]:
            products.append((LABELS[slug], slug, img, alt))
    cards = []
    for cat_label, slug, img, alt in products:
        search = (alt + " " + cat_label).lower()
        cards.append('''<article class="product-card" data-cat="{slug}" data-search="{search}">
        <div class="thumb"><img src="assets/img/{img}" alt="{alt}" loading="lazy"></div>
        <div class="body">
          <span class="cat">{cat}</span>
          <h4>{alt}</h4>
          <p><a href="solutions/{slug}.html" style="color:var(--navy);font-weight:600;">Voir la solution →</a></p>
        </div>
      </article>'''.format(slug=slug, search=search, img=img, alt=alt, cat=cat_label))
    cards_html = "\n      ".join(cards)
    chips = ['<button class="filter-chip active" data-filter="all">Tout</button>']
    for slug in ORDER:
        chips.append('<button class="filter-chip" data-filter="{slug}">{label}</button>'.format(slug=slug, label=LABELS[slug]))
    chips_html = "\n      ".join(chips)
    body = '''<header class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Catalogue</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>CATALOGUE</div>
        <h1 data-reveal data-reveal-delay="1">Notre catalogue d'équipements.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Recherchez et filtrez nos équipements par famille de solutions. Le catalogue complet reste disponible au format PDF.</p>
        <div class="hero-actions" data-reveal data-reveal-delay="3" style="margin-top:32px;">
          <a href="assets/CATALOGUE-COPLATEC.pdf" class="btn btn-white" target="_blank" rel="noopener">Télécharger le catalogue PDF <span class="btn-arrow">→</span></a>
        </div>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <div class="catalogue-toolbar" data-reveal>
      <div class="catalogue-search">
        <svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="1.6"/><path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
        <input type="text" id="catalogueSearch" placeholder="Rechercher un équipement...">
      </div>
      <div class="catalogue-filters">
        {chips}
      </div>
    </div>
    <div class="grid-4" id="catalogueGrid" data-reveal>
      {cards}
    </div>
    <div class="catalogue-empty" id="catalogueEmpty">Aucun équipement ne correspond à votre recherche.</div>
  </div>
</section>
<section class="final-cta" id="devis">
  <div class="container final-cta-inner">
    <div class="eyebrow on-dark" data-reveal>UN ÉQUIPEMENT VOUS INTÉRESSE ?</div>
    <h2 data-reveal data-reveal-delay="1" style="margin-top:18px;">Demandez un devis personnalisé.</h2>
    <div class="final-cta-actions" data-reveal data-reveal-delay="2">
      <a href="contact.html#devis" class="btn btn-white">Demander un devis <span class="btn-arrow">→</span></a>
      <a href="assets/CATALOGUE-COPLATEC.pdf" class="btn btn-on-navy" target="_blank" rel="noopener">Télécharger le catalogue PDF</a>
    </div>
  </div>
</section>'''.format(chips=chips_html, cards=cards_html)
    content = b.page(
        rel="", nav_active="Catalogue",
        title="Catalogue — COPLATEC",
        description="Recherchez et filtrez les équipements bancaires, de sécurité, informatiques et réseau du catalogue COPLATEC.",
        body=body,
    )
    b.write("catalogue.html", content)


def gen_credits():
    credits_path = pathlib.Path("assets/img/stock/CREDITS.json")
    credits = json.loads(credits_path.read_text(encoding="utf-8")) if credits_path.exists() else []
    rows = "\n      ".join(
        '<div class="credit-row"><strong>{title}</strong><span>{artist}</span><span>{license}</span><a href="{source}" target="_blank" rel="noopener">Source</a></div>'.format(**c)
        for c in credits
    )
    body = '''<header class="page-hero">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a><span>/</span><span>Crédits photos</span></div>
    <div class="page-hero-grid">
      <div>
        <div class="eyebrow on-dark" data-reveal>TRANSPARENCE</div>
        <h1 data-reveal data-reveal-delay="1">Crédits photos.</h1>
        <p class="section-lede" data-reveal data-reveal-delay="2">Ce prototype associe des photographies de nos équipements et des images libres de droit utilisées à titre temporaire, en attendant les visuels définitifs de COPLATEC.</p>
      </div>
    </div>
  </div>
</header>
<section class="section hairline">
  <div class="container">
    <p style="color:var(--ink-dim);max-width:70ch;margin-bottom:24px;">Les photographies suivantes proviennent de Wikimedia Commons, sous licence Creative Commons, et illustrent à titre temporaire les secteurs et solutions pour lesquels COPLATEC ne nous a pas encore fourni de visuel dédié.</p>
    <div class="credit-list" data-reveal>
      {rows}
    </div>
  </div>
</section>'''.format(rows=rows)
    content = b.page(
        rel="", nav_active="",
        title="Crédits photos — COPLATEC",
        description="Crédits des photographies utilisées dans ce prototype.",
        body=body,
    )
    b.write("credits.html", content)


if __name__ == "__main__":
    gen_solution_pages()
    gen_solutions_hub()
    gen_secteurs()
    gen_actualites()
    gen_contact()
    gen_services()
    gen_catalogue()
    gen_credits()
    print("done")
