# -*- coding: utf-8 -*-
"""Expériences professionnelles et compétences (source : CV Léo + rapport de stage US Ittenheim)."""

DOCS = "https://docs.google.com/document/d/"

# --------------------------------------------------------------------------
# Expériences professionnelles
# --------------------------------------------------------------------------
EXPERIENCES = [
    dict(
        slug="us-ittenheim",
        org="US Ittenheim",
        role="Chargé de communication et événementiel",
        type="Stage · BUT TC 2e année",
        dates="Avril – juin 2026",
        duree="8 semaines",
        lieu="Ittenheim (67)",
        cadre="Tuteur entreprise : Xavier Michel, responsable communication · Tutrice pédagogique : Mme Ferchaki",
        lead="Huit semaines dans un club de football amateur fondé en 1947 pour professionnaliser sa communication : "
             "une stratégie de contenus « inside » (interviews, coulisses) et l'organisation complète du stage de vacances.",
        missions=[
            "Diagnostic de la communication existante : business model associatif, analyse PESTEL, SWOT, puis "
            "formulation de la problématique avec le tuteur.",
            "Conception et mise en œuvre d'une stratégie de contenus inside : interviews de joueurs et de bénévoles, "
            "coulisses, captations d'entraînement en immersion.",
            "Production et montage des contenus, rédaction des légendes, publication sur Instagram, Facebook, TikTok "
            "et YouTube.",
            "Communication événementielle : soirées Ligue des Champions, recrutements, résultats, stage de football "
            "des vacances scolaires.",
            "Suivi des indicateurs d'engagement et remise au club d'un calendrier éditorial, de templates de posts et "
            "de scripts d'interviews.",
        ],
        chiffres=[("+80", "abonnés Instagram en 8 semaines"), ("+60", "abonnés Facebook"), ("4", "plateformes animées")],
        autrement="La contrainte des droits à l'image des mineurs a bridé le contenu du stage de vacances, qui était "
                  "l'événement le plus prometteur. Un formulaire d'autorisation parentale collecté dès la première "
                  "semaine aurait débloqué ce contenu. Et deux mois ne suffisent pas à mesurer une fidélisation : "
                  "il faudrait un suivi sur six à douze mois.",
        comps=["marketing-strategique", "marketing-digital", "contenu-social", "evenementiel", "design-ux"],
        preuves=[("Rapport de stage US Ittenheim", DOCS + "1E-CYhrugQttJPVOitlaQerBmClTzW8XXvuRP_HULCI0/edit", "Google Doc")],
        projet=None,
    ),
    dict(
        slug="tiktok-shop",
        org="TikTok Shop",
        role="Créateur et gestionnaire d'une boutique en ligne",
        type="Entrepreneuriat · avec Léo Blondel",
        dates="4 mois",
        duree="",
        lieu="Wittenheim (68)",
        cadre="Projet ACKDEL / Finger Lock, cadenas à empreinte digitale",
        lead="Une boutique TikTok Shop montée de zéro : sourcing, catalogue, paiements, contenu vidéo quotidien et expédition.",
        missions=[
            "Création et paramétrage complet de la boutique en ligne : catalogue, paiements, vitrines.",
            "Promotion des produits : vidéos courtes, hooks, tendances, publication quotidienne.",
            "Gestion de la logistique et du service client, du fournisseur jusqu'à la livraison.",
            "Suivi des ventes et ajustement des offres : bundles, promotions flash.",
        ],
        chiffres=[],
        autrement="Tout le trafic reposait sur un seul canal, au rythme de l'algorithme : quand une vidéo ne prenait "
                  "pas, les ventes suivaient. Diversifier (influence structurée, fiche produit, recherche) aurait "
                  "stabilisé l'activité avant que la plateforme ne décide à notre place.",
        comps=["ecommerce", "contenu-social", "vente", "organisation"],
        preuves=[("Dossier du projet ACKDEL", DOCS + "1xCCEeQmc_g2nfDY3zuMVPL4jm0ppNZho5FRybAdXImc/edit", "Google Doc")],
        projet="finger-lock",
    ),
    dict(
        slug="rma",
        org="RMA.SA (McDonald's)",
        role="Mission organisation & gestion",
        type="Mission courte",
        dates="Juillet 2026",
        duree="",
        lieu="",
        cadre="",
        lead="Une mission courte sur l'organisation et la gestion des stocks dans un restaurant.",
        missions=[
            "Gestion des stocks et suivi des flux.",
            "Observation des méthodes de travail et propositions d'amélioration organisationnelle.",
        ],
        chiffres=[],
        autrement="",
        comps=["organisation", "vente"],
        preuves=[],
        projet=None,
    ),
    dict(
        slug="bell",
        org="BELL (Suisse)",
        role="Manutention & logistique",
        type="Job étudiant",
        dates="Septembre – novembre 2026",
        duree="",
        lieu="Suisse",
        cadre="",
        lead="Manutention et logistique en Suisse, en parallèle des cours.",
        missions=[
            "Participation aux opérations de manutention et aux activités logistiques.",
        ],
        chiffres=[],
        autrement="",
        comps=["organisation"],
        preuves=[],
        projet=None,
    ),
    dict(
        slug="achat-revente",
        org="Achat-revente de vêtements & maroquinerie",
        role="Créateur et gestionnaire de ma boîte",
        type="Entrepreneuriat · en cours",
        dates="Depuis fin 2026",
        duree="",
        lieu="Alsace & en ligne",
        cadre="Activité indépendante",
        lead="Ma propre activité d'achat-revente : je source des pièces de marque, je les remets en état et je les revends, en ligne et en direct.",
        missions=[
            "Sourcing des pièces : dépôts, brocantes, internet, vérification de l'authenticité.",
            "Mise en état et valorisation : nettoyage, photos, description, prix.",
            "Vente : mise en ligne, réponses aux acheteurs, livraison, suivi des marges.",
        ],
        chiffres=[],
        autrement="Je n'ai pas encore de tableau de bord pour suivre les marges par catégorie : confort contre sac, ça me dirait où mettre mon effort.",
        comps=["vente", "ecommerce", "organisation"],
        preuves=[],
        projet=None,
    ),
]

COMPLEMENTAIRES = [
    ("Foot Locker, Mulhouse", "Stage en vente", "Février – mars 2025"),
    ("FON AIPHONE", "Stage technico-commercial", ""),
    ("CPAM du Haut-Rhin", "Stage", ""),
]

# --------------------------------------------------------------------------
# Compétences
# --------------------------------------------------------------------------
COMPETENCES = [
    dict(
        slug="marketing-strategique", num="01",
        name="Marketing stratégique & étude de marché",
        short="Marketing stratégique",
        defn="Comprendre un marché avant de décider : demande, offre, concurrents, cibles.",
        bullets=["Étude de marché : analyse de la demande et de l'offre",
                 "SWOT et analyse concurrentielle (PESTEL en stage)",
                 "Segmentation, ciblage, personas"],
        projets=[("helipsea", "Étude de marché, SWOT, ciblage B2B et B2C"),
                 ("emma-matelas", "Benchmark Tediber / Hypnia, personas"),
                 ("bretzup", "Analyse de marché, segmentation, ciblage"),
                 ("teen-gains", "Positionnement et cible étudiante")],
        exps=[("us-ittenheim", "Diagnostic PESTEL et SWOT du club avant le plan d'action")],
        niveau=3,
    ),
    dict(
        slug="marketing-mix", num="02",
        name="Marque, positionnement & marketing mix",
        short="Marketing mix",
        defn="Décider d'un positionnement et le tenir sur tous les leviers : produit, prix, place, promotion.",
        bullets=["Positionnement de marque et identité",
                 "Politique de prix : écrémage, premium accessible",
                 "Marketing mix 10P et plan de lancement"],
        projets=[("bretzup", "Marketing mix 10P, prix, communication, distribution"),
                 ("helipsea", "Positionnement éco-responsable, prix, canaux"),
                 ("today", "Proposition de valeur face à Google Maps et TripAdvisor"),
                 ("teen-gains", "Offre d'abonnement freemium / premium")],
        exps=[],
        niveau=3,
    ),
    dict(
        slug="marketing-digital", num="03",
        name="Marketing digital, SEO & analyse de données",
        short="Marketing digital",
        defn="Auditer, mesurer et piloter une présence en ligne avec des indicateurs.",
        bullets=["Audit SEO : structure, mots-clés, balisage",
                 "Audit UX et parcours de conversion",
                 "KPI d'engagement et reporting"],
        projets=[("emma-matelas", "Audit SEO, UX et e-réputation, benchmark chiffré"),
                 ("teen-gains", "Bases SEO, tunnel d'achat"),
                 ("today", "Géolocalisation et parcours utilisateur"),
                 ("finger-lock", "Pilotage des ventes TikTok Shop")],
        exps=[("us-ittenheim", "Suivi des KPI d'engagement, +80 abonnés Instagram en 8 semaines")],
        niveau=3,
    ),
    dict(
        slug="contenu-social", num="04",
        name="Réseaux sociaux, contenu & community management",
        short="Contenu & réseaux",
        defn="Produire des contenus qui circulent et animent une communauté.",
        bullets=["Stratégie de contenu et calendrier éditorial",
                 "Vidéo courte : hooks, montage, UGC",
                 "Community management et e-réputation"],
        projets=[("finger-lock", "Vidéos courtes quotidiennes, tendances TikTok"),
                 ("emma-matelas", "Audit des réseaux et stratégie de contenu"),
                 ("teen-gains", "Copywriting et ton de marque")],
        exps=[("us-ittenheim", "Stratégie de contenus « inside » : interviews, coulisses, formats longs")],
        niveau=3,
    ),
    dict(
        slug="ecommerce", num="05",
        name="E-commerce & social commerce",
        short="E-commerce",
        defn="Vendre en ligne : catalogue, paiement, tunnel, logistique.",
        bullets=["Configuration d'une boutique : catalogue, paiements",
                 "Tunnel de vente et conversion",
                 "Logistique, expédition, service client"],
        projets=[("finger-lock", "Boutique TikTok Shop de A à Z"),
                 ("teen-gains", "Catalogue de services, abonnements, paiement")],
        exps=[("tiktok-shop", "Création et gestion complète de la boutique")],
        niveau=3,
    ),
    dict(
        slug="evenementiel", num="06",
        name="Événementiel & gestion de projet",
        short="Événementiel",
        defn="Concevoir et tenir un projet, du rétroplanning à la livraison.",
        bullets=["Conception et organisation d'un événement",
                 "Travail en équipe et coordination",
                 "Rétroplanning, budget, suivi"],
        projets=[("bretzup", "Concept et parcours client en boutique"),
                 ("helipsea", "Business plan et pilotage financier")],
        exps=[("us-ittenheim", "Organisation complète du stage de football des vacances scolaires")],
        niveau=3,
    ),
    dict(
        slug="design-ux", num="07",
        name="Direction artistique, design & UX",
        short="Design & UX",
        defn="Rendre une idée lisible : identité, maquettes, parcours.",
        bullets=["Identité de marque : logo, charte, ton",
                 "Maquettes et prototypes (Canva)",
                 "Parcours utilisateur et hiérarchie des CTA"],
        projets=[("today", "Identité complète et maquettes haute fidélité"),
                 ("teen-gains", "Logo, maquettes mobiles"),
                 ("bretzup", "Packaging, affiche, stand"),
                 ("helipsea", "Identité et maquettes du site")],
        exps=[("us-ittenheim", "Templates de posts et charte éditoriale laissés au club")],
        niveau=3,
    ),
    dict(
        slug="vente", num="08",
        name="Vente, négociation & relation client",
        short="Vente & négociation",
        defn="Convaincre et fidéliser : argumentaire, prix, relation.",
        bullets=["Argumentaire de vente (CAP / SONCAS)",
                 "Coût de revient et politique de prix",
                 "Relation client et service après-vente"],
        projets=[("helipsea", "Argumentaire, coût de revient, canaux"),
                 ("bretzup", "Stratégie de prix et distribution"),
                 ("finger-lock", "Relation client et offres commerciales")],
        exps=[("rma", "Gestion des stocks et recommandations d'organisation")],
        niveau=3,
    ),
    dict(
        slug="organisation", num="09",
        name="Organisation, logistique & gestion des stocks",
        short="Organisation",
        defn="Faire tourner une opération : stocks, flux, priorités.",
        bullets=["Gestion des stocks et des flux",
                 "Manutention et logistique",
                 "Amélioration de l'organisation du travail"],
        projets=[("finger-lock", "Sourcing, stocks, expéditions")],
        exps=[("rma", "Gestion des stocks et recommandations d'organisation"),
              ("bell", "Manutention et logistique, en cours")],
        niveau=2,
    ),
]


# --------------------------------------------------------------------------
# Preuves par section (pages des dossiers PDF)
# projet -> [(competence, libellé, page début, page fin), ...]
# --------------------------------------------------------------------------
DOSSIERS = {
    "helipsea": "assets/preuves/dossier-helipsea.pdf",
    "teen-gains": "assets/preuves/dossier-teen-gains.pdf",
    "emma-matelas": "assets/preuves/dossier-emma-matelas.pdf",
    "bretzup": "assets/preuves/dossier-bretzup.pdf",
}

PREUVES = {
    "helipsea": [
        ("marketing-strategique", "Étude de marché, analyse externe et SWOT", 84, 86),
        ("marketing-strategique", "Segmentation et ciblage", 143, 146),
        ("marketing-mix", "Prix psychologique et politique tarifaire", 129, 131),
        ("marketing-mix", "Axes de communication (4P)", 119, 122),
        ("vente", "Argumentaire et qualification des prospects", 178, 184),
        ("marketing-digital", "Stratégie de promotion et approche inbound", 170, 173),
        ("contenu-social", "Actions outbound : cold calling, LinkedIn", 178, 180),
        ("evenementiel", "Stratégie de communication et lancement", 203, 206),
        ("organisation", "Dossier financier et conclusion", 226, 232),
    ],
    "teen-gains": [
        ("marketing-strategique", "Étude de marché et tendances Gen Z", 9, 11),
        ("marketing-strategique", "Concurrents et modèles économiques", 11, 14),
        ("marketing-mix", "SWOT du projet", 14, 15),
        ("marketing-mix", "Modèle d'abonnement et tarifs", 49, 54),
        ("ecommerce", "Présentation du projet et offre en ligne", 31, 33),
        ("marketing-digital", "Objectifs de trafic et SEO", 18, 19),
        ("contenu-social", "Positionnement éditorial et réseaux", 31, 34),
        ("design-ux", "Identité visuelle et logo", 43, 45),
    ],
    "emma-matelas": [
        ("marketing-strategique", "Diagnostic SWOT d'Emma Matelas", 162, 164),
        ("marketing-strategique", "Benchmark Tediber", 126, 135),
        ("marketing-strategique", "Benchmark Hypnia", 143, 151),
        ("marketing-digital", "Audit technique et performance du site", 110, 113),
        ("marketing-digital", "Audit éditorial et SEO", 113, 116),
        ("contenu-social", "Audit des réseaux sociaux", 4, 6),
        ("contenu-social", "Stratégie de contenu et Community Boost", 93, 100),
        ("design-ux", "Audit ergonomique et parcours utilisateur", 110, 116),
        ("vente", "Audit marketing et commercial", 117, 120),
    ],
    "bretzup": [
        ("marketing-strategique", "Segmentation et ciblage", 8, 10),
        ("marketing-strategique", "Positionnement", 11, 11),
        ("marketing-mix", "Politique de prix", 12, 14),
        ("marketing-mix", "Marketing mix 10P", 22, 27),
        ("vente", "Politique de prix et coût de revient", 12, 14),
        ("contenu-social", "Communication et réseaux sociaux", 15, 17),
        ("marketing-digital", "Digital et présence en ligne", 20, 21),
        ("evenementiel", "Actions événementielles et marchés de Noël", 66, 68),
        ("design-ux", "Identité de marque et packaging", 15, 17),
    ],
}


def preuves_pour(comp_slug, projet_slug):
    """Preuves d'un projet qui concernent une compétence précise."""
    return [(lib, a, b) for (c, lib, a, b) in PREUVES.get(projet_slug, []) if c == comp_slug]
