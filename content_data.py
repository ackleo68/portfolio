# -*- coding: utf-8 -*-
"""Données du portfolio (projets, matrice, démarche, regard critique)."""

DOCS = "https://docs.google.com/document/d/"

PROJECTS = [
    dict(
        slug="helipsea",
        num="01",
        name="HELIP'SEA",
        sub="Des bornes de crème solaire éco-responsables sur les plages",
        type="SAÉ · Création d'entreprise",
        role="Marketing stratégique & structure financière",
        tools="Canva, Excel, dossier de 40 pages",
        hero="assets/img/helip-site.jpg",
        hero_caption="Maquette du site de lancement HELIP'SEA",
        index_img="assets/img/helip-site.jpg",
        index_span="span7",
        index_meta="SAÉ · Création d'entreprise",
        index_line="Bornes de crème solaire haute protection sur les plages : étude de marché, prix, business plan.",
        index_tags=["Marketing stratégique", "Négociation", "Communication"],
        lead="Des bornes automatiques de crème solaire haute protection installées sur les plages : "
             "un service de prévention qui doit être rentable et irréprochable sur le plan environnemental.",
        contexte=[
            "Projet mené en groupe sur une SAÉ de fin d'année. L'objectif : valider la faisabilité économique "
            "d'une start-up qui vend de la crème solaire en libre-service sur les plages, avec un double enjeu, "
            "la santé publique (protection UV) et la préservation des océans (formules et packaging éco-conçus).",
            "J'ai porté le marketing stratégique et la structure financière. Mon enjeu personnel : démontrer "
            "qu'un service de prévention peut générer du profit sans trahir son positionnement responsable.",
        ],
        ressources=[
            "Ce que j'avais déjà : le mix-marketing et la lecture d'un compte de résultat.",
            "Ce que j'ai dû apprendre : la réglementation européenne des cosmétiques, le coût réel des matières "
            "premières éco-responsables et les contraintes techniques d'un automate en milieu marin (corrosion, sable).",
        ],
        skills=[
            ("Marketing stratégique", [
                "Étude de marché complète : analyse de la demande et de l'offre.",
                "Diagnostic SWOT et positionnement de marque éco-responsable.",
                "Ciblage B2B (mairies, campings, complexes hôteliers) et B2C (estivants).",
            ]),
            ("Vente & négociation", [
                "Coût de revient et prix de vente en stratégie d'écrémage.",
                "Canaux de distribution : vente directe et partenariats locaux.",
                "Argumentaire construit avec la méthode CAP / SONCAS.",
            ]),
            ("Communication commerciale", [
                "Nom de marque et identité visuelle complète.",
                "Dossier de présentation de 40 pages, structuré pour des investisseurs.",
                "Supports promotionnels pour le lancement.",
            ]),
        ],
        autrement=(
            "La maintenance préventive des bornes est le coût que nous avons le plus sous-estimé. Entre les pièces "
            "exposées au sel et les tournées techniques sur le littoral, la ligne logistique peut peser sur la "
            "trésorerie dès la deuxième année. Si c'était à refaire, je l'intégrerais au business plan comme un poste "
            "à part entière, avec un prestataire régional identifié, au lieu de la traiter comme une variable d'ajustement."
        ),
        transfert=(
            "Piloter une offre « phygital » de bout en bout : étude, prix, financement, discours de vente. "
            "C'est le périmètre d'un chef de produit ou d'un chargé d'expansion qui doit défendre un business plan "
            "devant des financeurs, et pas seulement une bonne idée."
        ),
        preuves=[
            ("Dossier de création d'entreprise", "assets/preuves/dossier-helipsea.pdf", "PDF, 237 pages"),
            ("Business model canvas", "assets/img/helip-bmc.jpg", "image"),
            ("Maquette du site de lancement", "assets/img/helip-site.jpg", "image"),
        ],
        gallery=[
            ("assets/img/helip-site.jpg", "Maquette du site de lancement : la borne et l'offre.", "full"),
            ("assets/img/helip-logo.png", "Identité de marque HELIP'SEA.", "third"),
            ("assets/img/helip-borne.jpg", "Fiche produit de la borne tactile retenue au sourcing.", "third"),
            ("assets/img/helip-bmc.jpg", "Business model canvas du projet.", "third"),
            ("assets/img/helip-finance.jpg", "Modélisation de la trésorerie sur trois ans.", "full"),
        ],
    ),
    dict(
        slug="teen-gains",
        num="02",
        name="TEEN GAINS",
        sub="Une plateforme de coaching sportif et nutrition pour étudiants",
        type="SAÉ · Création de site web",
        role="Identité de marque, offre et ergonomie",
        tools="Canva, module de paiement, bases SEO",
        hero="assets/img/teen-lion-crop.png",
        hero_caption="Logo TEEN GAINS",
        index_img="assets/img/teen-lion-crop.png",
        index_span="span5",
        index_fit=True,
        index_meta="SAÉ · Site web",
        index_tall=True,
        index_line="Coaching sportif et plans alimentaires pour étudiants, sous les 8 € par mois.",
        index_tags=["E-commerce", "UX/UI", "Copywriting"],
        lead="Une plateforme de coaching sportif et de nutrition pensée pour les étudiants, à moins de 8 euros "
             "par mois : vendre un style de vie, pas seulement des programmes.",
        contexte=[
            "Le point de départ est un problème de cible : les étudiants sont sédentaires, mangent mal et n'ont "
            "pas le budget pour un coach. L'objectif était de construire une offre attractive malgré cette contrainte "
            "de prix, en travaillant l'écosystème complet, de la proposition de valeur à l'interface de paiement.",
            "J'ai défini l'identité visuelle de la marque, structuré l'offre de service et assuré l'ergonomie de la "
            "plateforme. L'enjeu : prouver qu'un outil simple pouvait améliorer la santé physique et mentale d'une "
            "population qui n'a ni temps ni argent.",
        ],
        ressources=[
            "Ce que j'avais déjà : les codes visuels des réseaux sociaux et la compréhension des besoins de ma cible, "
            "qui est la mienne.",
            "Ce que j'ai appris en autonomie : l'intégration d'un module de paiement et les bases du référencement "
            "naturel pour exister face aux applications installées.",
        ],
        skills=[
            ("Vente digitale", [
                "Organisation du catalogue de services et des options de paiement.",
                "Abonnement freemium / premium et fidélisation par offres exclusives.",
                "Tunnel d'achat pensé pour un budget étudiant.",
            ]),
            ("Web design & UX", [
                "Sitemap et arborescence du site.",
                "Maquettes mobiles, format principal de la cible.",
                "Placement et hiérarchie des appels à l'action.",
            ]),
            ("Communication commerciale", [
                "Rédaction de l'intégralité du contenu éditorial.",
                "Accroches capables de retenir l'attention en trois secondes.",
                "Ton de marque : motivant, jeune, discipliné.",
            ]),
        ],
        autrement=(
            "Le produit s'arrête à l'abonnement : une fois payé, l'étudiant n'a aucun retour sur ses progrès. "
            "Un suivi des calories ou de la progression en temps réel aurait été l'argument qui justifie de rester "
            "abonné au-delà du premier mois. J'ai construit un Tunnel d'acquisition correct et oublié la rétention, "
            "qui est justement le modèle économique d'un abonnement."
        ),
        transfert=(
            "Maîtriser la chaîne complète d'un site de services, du positionnement au déploiement, avec une "
            "contrainte de prix qui oblige à trancher dans l'offre plutôt qu'à empiler des fonctionnalités."
        ),
        preuves=[
            ("Dossier de la SAÉ site web", "assets/preuves/dossier-teen-gains.pdf", "PDF, 83 pages"),
            ("Logo et identité de marque", "assets/img/teen-logo.png", "image"),
            ("Maquette mobile", "assets/img/teen-phone.jpg", "image"),
        ],
        gallery=[
            ("assets/img/teen-logo.png", "Logo principal, décliné en version compacte pour l'application.", "full"),
            ("assets/img/teen-lion-crop.png", "Version verticale du logo, pour les écrans d'accueil.", "third"),
            ("assets/img/teen-phone.jpg", "Maquette mobile du parcours d'inscription.", "third"),
        ],
    ),
    dict(
        slug="emma-matelas",
        num="03",
        name="EMMA MATELAS",
        sub="Audit de la présence numérique d'un leader de la literie",
        type="SAÉ · Analyse d'une activité digitale",
        role="Audit SEO, UX, e-réputation et benchmark",
        tools="Semrush, frameworks d'audit ergonomique",
        hero="assets/img/emma-home.jpg",
        hero_caption="Page d'accueil d'Emma Matelas, objet de l'audit",
        index_img="assets/img/emma-home.jpg",
        index_span="span7",
        index_meta="SAÉ · Analyse digitale",
        index_line="Audit du site, des réseaux sociaux et de l'e-réputation, comparé à Tediber et Hypnia.",
        index_tags=["SEO", "Data", "E-réputation"],
        lead="Passer au crible chaque point de contact entre Emma Matelas et ses clients : site, réseaux sociaux, "
             "e-réputation, comparés à Tediber et Hypnia.",
        contexte=[
            "L'objectif était de diagnostiquer la performance digitale de l'entreprise et d'en sortir un plan "
            "d'action, pour faire passer leur présence en ligne d'un site vitrine à un outil de conversion et de "
            "fidélisation.",
            "Ma responsabilité : l'audit complet, technique, éditorial et ergonomique, puis la comparaison avec deux "
            "concurrents directs. L'enjeu : apprendre à transformer des indicateurs (taux de rebond, engagement) en "
            "leviers de croissance utilisables par un décideur.",
        ],
        ressources=[
            "Ce que j'avais déjà : les grilles d'audit digital vues en cours et la lecture d'un parcours d'achat.",
            "Ce que j'ai mobilisé en plus : Semrush pour le référencement, et des frameworks d'audit ergonomique "
            "pour objectiver ce qui, sinon, reste un avis.",
        ],
        skills=[
            ("Marketing digital", [
                "Audit du référencement naturel : structure, balisage, mots-clés stratégiques.",
                "Analyse du tunnel d'achat et identification des freins à la conversion.",
                "Étude du catalogue produit et de la preuve sociale.",
            ]),
            ("Analyse de données", [
                "Mesure du taux d'engagement publication par publication (Facebook, Instagram, TikTok).",
                "Benchmarking chiffré face à Tediber et Hypnia.",
                "Construction de personas à partir des données récoltées, pas d'intuitions.",
            ]),
            ("Communication de marque", [
                "Analyse critique de la charte et de la cohérence visuelle.",
                "Audit de l'e-réputation : avis Google, retours clients.",
                "Nouvelle stratégie de contenu pour les réseaux sociaux.",
            ]),
        ],
        autrement=(
            "J'ai traité les campagnes d'influence et le trafic organique comme deux colonnes séparées, alors que "
            "la vraie question était leur corrélation : quels pics de recherche de marque suivent une campagne, et "
            "avec quel décalage. Sans cette lecture croisée, les recommandations restent génériques, du type "
            "« produire plus de contenu »."
        ),
        transfert=(
            "Produire un diagnostic chiffré et hiérarchisé, puis le traduire en plan d'action priorisé. En agence "
            "comme en interne, l'audit est le premier livrable qu'on confie à un junior : savoir le structurer, "
            "c'est déjà être opérationnel."
        ),
        preuves=[
            ("Dossier d'audit complet", "assets/preuves/dossier-emma-matelas.pdf", "PDF, 169 pages"),
            ("Page d'accueil analysée", "assets/img/emma-home.jpg", "capture"),
        ],
        gallery=[
            ("assets/img/emma-home.jpg", "Page d'accueil d'Emma Matelas au moment de l'audit : promesse, preuve sociale et parcours d'achat.", "full"),
        ],
    ),
    dict(
        slug="finger-lock",
        num="04",
        name="FINGER LOCK",
        sub="Une boutique TikTok Shop de cadenas biométriques",
        type="Projet entrepreneurial personnel",
        role="Sourcing, boutique, contenu, acquisition",
        tools="TikTok Shop, montage mobile",
        hero=None,
        hero_caption="",
        index_img=None,
        index_span="span5",
        index_typo="dark",
        index_meta="Projet personnel · 2026",
        index_line="Une boutique TikTok Shop lancée et gérée avec Léo Blondel, du sourcing à la livraison.",
        index_tags=["Social commerce", "UGC", "Opérations"],
        lead="Une boutique TikTok Shop de cadenas à empreinte digitale, lancée et gérée avec Léo Blondel : "
             "le social commerce testé en conditions réelles, avec de vrais clients et de vraies commandes.",
        contexte=[
            "Nous cherchions un produit qui règle un problème simple, les clés perdues, et qui se démontre en trois "
            "secondes de vidéo. Le cadenas biométrique cochait les deux cases.",
            "Avec Léo Blondel, j'ai assuré toute la chaîne : choix du fournisseur, configuration de la boutique, "
            "paiements, contenu vidéo quotidien, expédition et service après-vente. L'enjeu : transformer une "
            "audience sociale en flux de revenus, sans intermédiaire.",
        ],
        ressources=[
            "Ce que j'avais déjà : le montage vidéo et les codes du contenu court.",
            "Ce que nous avons appris sur le terrain : le fonctionnement de l'algorithme, le back-office TikTok Shop "
            "et la gestion des commandes, la lecture des tendances « as seen on TikTok ».",
        ],
        skills=[
            ("Social commerce", [
                "Configuration complète de la boutique TikTok Shop : catalogue, paiements, vitrines.",
                "Tunnel de vente orienté achat impulsif.",
                "Construction d'offres : bundles et promotions flash.",
            ]),
            ("Marketing d'influence & viralité", [
                "Analyse des tendances : hooks, sons, formats qui portent.",
                "Production et montage de vidéos courtes type UGC, en flux quotidien.",
                "Leviers psychologiques : preuve sociale et sentiment d'urgence.",
            ]),
            ("Gestion opérationnelle", [
                "Sourcing et sélection du fournisseur.",
                "Suivi des stocks et relation client après achat.",
                "Répartition des rôles avec mon associé : contenu contre technique.",
            ]),
        ],
        autrement=(
            "Nous avons construit notre trafic sur un seul canal, au rythme de l'algorithme. Quand une vidéo ne "
            "prenait pas, les ventes suivaient immédiatement. La leçon : diversifier les sources de trafic "
            "(influence structurée, fiche produit optimisée, recherche) avant que le canal principal ne décide "
            "à notre place. Un business qui dépend d'une plateforme ne nous appartient pas."
        ),
        transfert=(
            "C'est le seul projet mené hors cadre scolaire, avec un budget réel et des clients à satisfaire. "
            "Il prouve une capacité à vendre sur un canal récent, à produire du contenu qui convertit et à tenir "
            "une logistique, ce que peu de candidats peuvent montrer à ce stade."
        ),
        preuves=[
            ("Dossier du projet ACKDEL", DOCS + "1xCCEeQmc_g2nfDY3zuMVPL4jm0ppNZho5FRybAdXImc/edit", "Google Doc"),
        ],
        gallery=[],
    ),
    dict(
        slug="today",
        num="05",
        name="TODAY",
        sub="Une application qui tranche le « on fait quoi ce soir ? »",
        type="Projet personnel · Innovation de service",
        role="Identité visuelle, UX et prototype",
        tools="Canva, prototype interactif",
        hero="assets/img/today-swipe.jpg",
        hero_caption="Écran de swipe de TODAY : une activité à la fois, prix, distance et note.",
        index_img="assets/img/today-swipe.jpg",
        index_span="span6",
        index_fit=True,
        index_meta="Projet personnel · 2025",
        index_line="Un swipe pour choisir une sortie à plusieurs, en quelques secondes.",
        index_tags=["UX/UI", "MVP", "Product design"],
        lead="Une application qui règle la frustration de choisir une sortie en groupe : un swipe pour se mettre "
             "d'accord sur une activité, en quelques secondes.",
        contexte=[
            "TODAY est né d'un constat simple : perdre vingt minutes à choisir une activité à six, et finir devant "
            "un film. L'objectif était de transformer la recherche locale en expérience ludique et instantanée, "
            "un « Tinder des sorties ».",
            "J'ai créé toute l'identité visuelle de l'application et imaginé un fonctionnement rapide à prendre en "
            "main, du design des écrans jusqu'aux premières lignes du prototype.",
        ],
        ressources=[
            "Ce que j'avais déjà : mon usage des sorties et des applications sociales.",
            "Ce que j'ai observé ailleurs : les mécaniques des applications de rencontre et des réseaux sociaux, pour "
            "reprendre leurs codes de décision rapide plutôt que de réinventer un parcours.",
        ],
        skills=[
            ("Design UX/UI", [
                "Charte graphique complète : logo, typographies, univers coloré.",
                "Maquettes haute fidélité des écrans de swipe et de liste de souhaits.",
                "Parcours utilisateur conçu pour minimiser le nombre de clics.",
            ]),
            ("Stratégie produit", [
                "Définition du MVP pour tester vite sur le marché.",
                "Psychologie de l'utilisateur et gamification par le swipe.",
                "Proposition de valeur face à Google Maps et TripAdvisor.",
            ]),
            ("Prototypage", [
                "Structure technique de l'application.",
                "Logique de géolocalisation des activités proches.",
                "Interface de swipe interactive.",
            ]),
        ],
        autrement=(
            "La création de profil demandait trop d'étapes avant la première utilisation. Sur une application de "
            "décision à plusieurs, la valeur doit arriver avant l'inscription : on devrait pouvoir voter une "
            "première sortie en invité, et ne créer son compte qu'au moment de sauvegarder le résultat. C'est le "
            "genre d'arbitrage qu'on ne voit qu'en regardant quelqu'un utiliser le prototype sans explication."
        ),
        transfert=(
            "Comprendre qu'un produit se juge à sa première minute d'usage, et savoir réduire un parcours à "
            "l'essentiel. Utile pour tout lancement de service ou d'application, y compris quand on ne code pas soi-même."
        ),
        preuves=[
            ("Dossier du projet TODAY", DOCS + "1AYKzA610zqnmK6XsitLKC9TlGI8X3okux78GqlN7xu8/edit", "Google Doc"),
        ],
        gallery=[
            ("assets/img/today-swipe.jpg", "Le swipe : une seule activité à la fois, avec le prix, la distance et la note.", "third"),
            ("assets/img/today-carte.jpg", "La carte : les activités ouvertes autour de l'utilisateur, par catégorie.", "third"),
        ],
    ),
    dict(
        slug="bretzup",
        num="06",
        name="BRETZ'UP",
        sub="Le bretzel alsacien revisité en pâte à beignet",
        type="TD · Marketing opérationnel",
        role="Positionnement, marketing mix et identité de marque",
        tools="Canva, design thinking, benchmark de franchises",
        hero="assets/img/bretz-rue.jpg",
        hero_caption="Le concept Bretz'up sur un marché de Noël alsacien",
        index_img="assets/img/bretz-rue.jpg",
        index_span="span6",
        index_tall=True,
        index_pos="50% 42%",
        index_meta="TD · Marketing mix",
        index_line="Un produit régional transformé en concept de snacking premium, du packaging au prix.",
        index_tags=["Marketing mix", "Branding", "Prix"],
        lead="Le bretzel alsacien revisité en pâte à beignet, personnalisable, vendu sur les marchés de Noël : "
             "un marketing mix complet construit sur un produit régional.",
        contexte=[
            "Dans ce TD de marketing opérationnel, nous devions créer et commercialiser un produit typiquement "
            "alsacien en construisant une stratégie complète. Notre réponse : Bretz'up, un bretzel en pâte à beignet "
            "avec nappages et toppings au choix (Choco-Bueno, Spéculos, Dubaï).",
            "J'ai porté le positionnement de marque et la structure du marketing mix en 10P. L'enjeu : prouver qu'une "
            "tradition régionale peut devenir un concept de snacking exportable, lancé sur les marchés de Noël de "
            "Colmar, auprès des touristes comme des habitants.",
        ],
        ressources=[
            "Ce que j'avais déjà : la segmentation, le ciblage et la construction d'un mix.",
            "Ce que j'ai benchmarké : les franchises de snacking mondiales (Pretzelmaker, Auntie Anne's), les coûts "
            "de revient et les tendances de consommation nomade.",
        ],
        skills=[
            ("Marketing", [
                "Analyse de marché, segmentation, ciblage et positionnement.",
                "Marketing mix 10P : produit, prix, place, promotion, people, process, physical evidence, "
                "partenariats, permission, purple cow.",
                "Politique de prix « premium accessible » et cohérence de gamme.",
            ]),
            ("Communication commerciale", [
                "Identité de marque et packaging.",
                "Stratégie réseaux sociaux et influenceurs.",
                "Mise en avant du produit sur les lieux de vente.",
            ]),
            ("Stratégie de vente", [
                "Analyse concurrentielle et politique de distribution.",
                "Parcours client en boutique, de la borne tactile à la dégustation.",
                "Réflexion sur les aspects éthiques et environnementaux du concept.",
            ]),
        ],
        autrement=(
            "Le show-cooking, façonner le bretzel devant le client, aurait dû être le cœur du concept et pas une "
            "animation. C'est ce qui justifie le prix, occupe l'attente et crée la vidéo qui circule. Avec un "
            "click & collect mieux pensé pour les heures de pointe, on tenait un concept complet au lieu d'un bon "
            "produit avec un bon dossier."
        ),
        transfert=(
            "Orchestrer dix leviers marketing cohérents sur une même marque, du packaging jusqu'au prix. C'est le "
            "quotidien d'un chef de produit, et la démonstration que je sais tenir un positionnement sans le "
            "contredire d'un support à l'autre."
        ),
        preuves=[
            ("Dossier marketing complet", "assets/preuves/dossier-bretzup.pdf", "PDF, 126 pages"),
            ("Identité de marque", "assets/img/bretz-logo.jpg", "image"),
        ],
        gallery=[
            ("assets/img/bretz-affiche.jpg", "Affiche de lancement : le produit en situation, la promesse en une ligne.", "third"),
            ("assets/img/bretz-choco.jpg", "Déclinaison produit, chocolat.", "third"),
            ("assets/img/bretz-pistache.jpg", "Déclinaison produit, pistache.", "third"),
            ("assets/img/bretz-phone.jpg", "Parcours de commande mobile au sein du concept store.", "full"),
            ("assets/img/bretz-borne.jpg", "Borne de commande tactile en boutique.", "third"),
            ("assets/img/bretz-rue.jpg", "Implantation du stand sur un marché de Noël alsacien.", "third"),
            ("assets/img/bretz-equipe.jpg", "L'équipe projet pendant la phase de conception.", "third"),
        ],
    ),
]

MATRIX = [
    ("Étude de marché & ciblage", [3, 3, 3, 2, 1, 3]),
    ("Positionnement & marketing mix", [3, 3, 2, 2, 2, 3]),
    ("Vente & négociation", [3, 2, 1, 3, 2, 3]),
    ("Marketing digital & SEO", [1, 3, 3, 3, 2, 2]),
    ("E-commerce & social commerce", [1, 3, 1, 3, 2, 2]),
    ("Direction artistique & UX", [2, 3, 2, 3, 3, 3]),
    ("Analyse de données & pilotage", [3, 2, 3, 2, 1, 2]),
    ("Gestion de projet & travail en groupe", [3, 2, 2, 3, 2, 3]),
]
MATRIX_HEAD = ["HELIP'SEA", "TEEN GAINS", "EMMA", "FINGER LOCK", "TODAY", "BRETZ'UP"]

STEPS = [
    ("01", "Contexte & objectifs",
     "Où, quand, avec qui, pour quoi faire. Le projet est replacé dans son cadre avant d'être jugé."),
    ("02", "Ressources",
     "Ce que je savais déjà faire (interne) et ce que j'ai dû apprendre (externe). C'est là qu'on voit si le projet m'a fait grandir."),
    ("03", "Réalisation",
     "Les activités, les outils, les objectifs atteints. La partie factuelle, vérifiable."),
    ("04", "Ce que je ferais autrement",
     "L'étape pivot : l'erreur nommée, expliquée, et corrigée par une décision concrète plutôt qu'un regret."),
    ("05", "Transférabilité",
     "À quoi cette compétence sert en stage ou en poste, et pour quel type de métier."),
    ("06", "Preuves",
     "Le document, la capture, le chiffre qui reste quand la soutenance est finie."),
]

REGARD_OK = [
    "Chaque projet passe par les six mêmes questions, donc je compare des choses comparables au lieu de raconter au feeling.",
    "La rubrique « ce que je ferais autrement » m'a obligé à écrire mes erreurs avant qu'un tuteur me les fasse remarquer.",
    "Le format site se met à jour en dix minutes et garde les visuels et les dossiers au même endroit.",
]
REGARD_KO = [
    "Deux projets n'ont pas encore de trace visuelle : FINGER LOCK et TODAY reposent sur le texte seul, et un recruteur regarde les images d'abord.",
    "Les projets scolaires dominent. L'expérience terrain (TikTok Shop) mériterait plus de place, chiffres de vente à l'appui.",
    "Le site dit ce que je fais, pas encore qui je suis en dehors des projets.",
    "Trois dossiers PDF font plus de cent pages : la preuve existe, mais elle n'est pas encore résumée en une page lisible.",
]
REGARD_CHANGE = [
    "Ajouter les captures manquantes : back-office TikTok Shop, écrans de l'application TODAY.",
    "Chiffrer ce qui peut l'être, chiffre d'affaires, nombre de commandes, taux d'engagement : un chiffre vaut mieux qu'un adjectif.",
    "Ouvrir une page « veille », alimentée au fil de l'eau, pour montrer que je lis le marché et pas seulement les cours.",
    "Préparer une version anglaise courte, pour les candidatures hors Alsace.",
]
