# -*- coding: utf-8 -*-
"""Génère le site portfolio de Léo Ackermann (accueil, compétences, expériences, 6 pages projet)."""
import html
import os

from content_data import PROJECTS, MATRIX, STEPS, REGARD_OK, REGARD_KO, REGARD_CHANGE
from content_plus import EXPERIENCES, COMPLEMENTAIRES, COMPETENCES

ROOT = os.path.dirname(os.path.abspath(__file__))

NAME = "Léo Ackermann"
MAIL = "ackleo68@gmail.com"
TEL = "07 68 26 91 50"
VILLE = "Wittenheim (68)"

# index rapide
PROJ_BY_SLUG = {p["slug"]: p for p in PROJECTS}
COMP_BY_SLUG = {c["slug"]: c for c in COMPETENCES}
EXP_BY_SLUG = {e["slug"]: e for e in EXPERIENCES}

LEVEL_TXT = {3: "Preuve forte", 2: "Mobilisée", 1: "Découverte"}


def esc(t):
    return html.escape(t, quote=False)


def dots(level):
    return (f'<span class="dots" role="img" aria-label="{LEVEL_TXT[level]}">' +
            "".join('<span class="dot on"></span>' if n <= level else '<span class="dot off"></span>'
                    for n in (1, 2, 3)) + "</span>")


# --------------------------------------------------------------------------
# Fragments communs
# --------------------------------------------------------------------------
def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.className+=" js"</script>
</head>
<body>
"""


def nav(current=""):
    links = [("index.html", "Accueil"),
             ("projets.html", "Projets"),
             ("competences.html", "Compétences"),
             ("experiences.html", "Expériences"),
             ("a-propos.html", "À propos"),
             ("index.html#contact", "Contact")]
    items = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if label == current else ""}>{label}</a>'
        for href, label in links)
    return f"""<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="index.html">
      <span class="dot"></span>
      <span>Léo Ackermann<small>Portfolio · BUT TC</small></span>
    </a>
    <nav class="nav-links" aria-label="Navigation principale">{items}</nav>
  </div>
</header>
<div id="top-sentinel"></div>
"""


def foot():
    return f"""<footer class="wrap footer">
  <span>© <span data-year>2026</span> Léo Ackermann · Portfolio BUT Techniques de Commercialisation</span>
  <span><a href="mailto:{MAIL}">{MAIL}</a> · <a href="index.html">Retour à l'accueil</a></span>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Accueil
# --------------------------------------------------------------------------
def card(p):
    if p["index_img"]:
        cls = "proj-shot fit" if p.get("index_fit") else ("proj-shot tall" if p.get("index_tall") else "proj-shot")
        pos = f' style="object-position:{p["index_pos"]}"' if p.get("index_pos") else ""
        media = f'<div class="{cls}" data-tilt><img src="{p["index_img"]}" alt="{esc(p["name"])}" loading="lazy"{pos}></div>'
    else:
        dark = " dark" if p.get("index_typo") == "dark" else ""
        media = f'<div class="proj-shot typo{dark}"><span class="typo-mark">{esc(p["name"])}</span></div>'
    tags = "".join(f"<li>{esc(t)}</li>" for t in p["index_tags"])
    tagmap = {"helipsea": "marketing", "teen-gains": "digital design",
              "emma-matelas": "digital marketing", "finger-lock": "digital terrain",
              "today": "design terrain", "bretzup": "marketing design"}
    return f"""    <a class="proj {p['index_span']}" href="{p['slug']}.html" data-reveal data-tags="{tagmap.get(p['slug'], '')}">
      {media}
      <div class="proj-top">
        <span class="proj-meta">{esc(p['index_meta'])}</span>
        <span class="proj-meta">{p['num']}</span>
      </div>
      <h3 class="proj-title">{esc(p['name'])} <span class="arrow" aria-hidden="true">→</span></h3>
      <p class="proj-line">{esc(p['index_line'])}</p>
      <ul class="tags">{tags}</ul>
    </a>"""


def comp_row(c):
    n = len(c["projets"]) + len(c["exps"])
    return f"""      <a class="comp-row" href="competences.html#{c['slug']}" data-reveal>
        <span class="comp-row-num">{c['num']}</span>
        <span class="comp-row-name">{esc(c['name'])}</span>
        <span class="comp-row-level">{dots(c['niveau'])}</span>
        <span class="comp-row-count">{n} preuve{"s" if n > 1 else ""} <span aria-hidden="true">→</span></span>
      </a>"""


def exp_card(e):
    en_cours = " en-cours" if e["type"] == "Emploi en cours" else ""
    return f"""      <a class="exp-card{en_cours}" href="experiences.html#{e['slug']}" data-reveal>
        <span class="exp-date">{esc(e['dates'])}</span>
        <h3 class="exp-org">{esc(e['org'])}</h3>
        <p class="exp-role">{esc(e['role'])}</p>
        <p class="exp-type">{esc(e['type'])}</p>
        <span class="exp-arrow" aria-hidden="true">→</span>
      </a>"""


def build_index():
    cards = "\n".join(card(p) for p in PROJECTS)
    comps = "\n".join(comp_row(c) for c in COMPETENCES)
    exps = "\n".join(exp_card(e) for e in EXPERIENCES)

    steps = []
    for n_, title, body in STEPS:
        cls = "step pivot" if n_ == "04" else "step"
        steps.append(f"""      <li class="{cls}">
        <span class="step-n">{n_}</span>
        <div><h3 class="h3">{esc(title)}</h3><p>{esc(body)}</p></div>
      </li>""")
    steps = "\n".join(steps)

    ok = "".join(f"<li>{esc(x)}</li>" for x in REGARD_OK)
    ko = "".join(f"<li>{esc(x)}</li>" for x in REGARD_KO)
    change = "".join(f"<li>{esc(x)}</li>" for x in REGARD_CHANGE)

    ticker_items = ["Marketing stratégique", "UX / UI", "SEO", "Social commerce", "Branding",
                    "Analyse de données", "Négociation", "Copywriting"]
    tick = "".join(f"<span>{esc(i)}</span>" for i in ticker_items)
    ticker = f'<div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}{tick}</div></div>'

    hero_strip = """    <div class="hero-strip" aria-hidden="true">
      <img src="assets/img/helip-site.jpg" alt="" loading="eager">
      <img src="assets/img/bretz-affiche.jpg" alt="" loading="eager">
      <img src="assets/img/teen-lion-crop.png" alt="" loading="eager">
      <img src="assets/img/helip-bmc.jpg" alt="" loading="eager">
      <img src="assets/img/bretz-rue.jpg" alt="" loading="eager">
      <img src="assets/img/emma-home.jpg" alt="" loading="eager">
    </div>
"""
    return f"""{head("Léo Ackermann — Portfolio BUT Techniques de Commercialisation",
                     "Portfolio de Léo Ackermann, étudiant en 3e année de BUT Techniques de Commercialisation à l'IUT de Colmar. Six projets, quatre expériences, neuf compétences démontrées par des preuves.")}
{nav("Accueil")}
<main>
  <section class="hero hero-about">
    <div class="wrap hero-about-wrap">
      <figure class="portrait">
        <div class="portrait-frame">
          <img src="assets/img/portrait.jpg" alt="Léo Ackermann">
        </div>
      </figure>

      <div class="hero-copy hero-copy-side">
        <p class="kicker">BUT Techniques de Commercialisation · 3e année · IUT de Colmar</p>
        <h1 class="h1 hero-title">
          <span class="line"><span>Léo Ackermann,</span></span>
          <span class="line"><span>étudiant en <em class="accent" style="font-style:normal">marketing</em>.</span></span>
          <!-- deux lignes seulement : le point final est retiré pour éviter un débordement -->
        </h1>
        <p class="lead hero-lead">21 ans, Wittenheim en Alsace. Je fais du marketing en le pratiquant : études de marché,
          boutiques en ligne, contenus, événements. Ce portfolio montre ce que j'ai fait, et les preuves qui vont avec.</p>
        <div class="hero-actions">
          <a class="btn" href="projets.html">Voir mes projets</a>
          <a class="btn btn-ghost" href="competences.html">Mes compétences</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="profil">
    <div class="wrap">
      <div class="sec-head" data-reveal>
        <span class="sec-num">00</span>
        <h2 class="h2">Moi, en bref</h2>
      </div>

      <div class="story" data-reveal>
        <p class="story-lead">J'ai 21 ans et je suis en troisième année de BUT Techniques de Commercialisation à l'IUT de
          Colmar, parcours marketing digital, e-business et entrepreneuriat. Ce qui me plaît dans ce métier, c'est qu'on
          ne travaille jamais uniquement sur du papier : une idée devient une marque, une boutique, un événement, une
          vidéo — et on voit tout de suite si ça fonctionne.</p>

        <p>Pendant ces trois ans, j'ai appris en faisant. J'ai créé une marque de crème solaire en libre-service sur les
          plages et défendu son business plan comme pour des investisseurs. J'ai monté un site de coaching sportif pour
          étudiants à moins de huit euros par mois, en dessinant chaque écran. J'ai audité le site d'Emma Matelas et
          comparé son référencement à ses concurrents. Et j'ai passé un TD à transformer le bretzel alsacien en concept
          de snacking premium, du packaging jusqu'au prix de vente.</p>

        <p>Aujourd'hui, je monte une boutique TikTok Shop avec un associé, et je travaille en parallèle en Suisse. Ce sont
          deux façons très différentes d'apprendre le commerce : la première me pousse à produire du contenu tous les
          jours et à lire les ventes dans des tableaux de bord ; la seconde m'a montré ce que c'est qu'une vraie chaîne
          logistique, avec ses délais et ses contraintes.</p>

        <p>Ce que je cherche maintenant : un stage ou une alternance en marketing digital, communication ou événementiel,
          dans une équipe qui me donnera de vrais dossiers à porter. Je sais gérer un projet de bout en bout, je suis à
          l'aise avec les outils web et je n'ai pas peur de proposer des idées. Ce portfolio a été construit avec cette
          idée : ne rien affirmer sans pouvoir montrer la preuve.</p>
      </div>

      <div class="gallery-story" data-stagger>
        <figure data-reveal>
          <img src="assets/img/football-jeunes.jpg" alt="Léo entraînant un groupe de jeunes joueurs de football">
          <figcaption><strong>Le football, depuis plus de dix ans</strong> Joué, puis encadré : j'entraîne aujourd'hui des
            jeunes sur le terrain. C'est là que j'ai appris à tenir un groupe, à expliquer simplement et à garder le rythme.</figcaption>
        </figure>
        <figure data-reveal>
          <img src="assets/img/paris-famille.jpg" alt="Léo avec sa famille devant la tour Eiffel">
          <figcaption><strong>Les miens, à Paris</strong> Ma famille et ma copine, mes appuis les plus solides. Le temps
            passé dehors à deux ou à plusieurs, c'est aussi ce qui m'a donné le goût des projets à plusieurs têtes.</figcaption>
        </figure>
        <figure data-reveal>
          <img src="assets/img/psg-finale.jpg" alt="Léo devant l'écran géant de la finale PSG – Arsenal">
          <figcaption><strong>Paris, rouge et bleu</strong> Fan du PSG depuis toujours, j'étais devant l'écran géant pour la
            finale PSG – Arsenal. Le sport m'a aussi appris à perdre, à revenir et à ne jamais lâcher un objectif.</figcaption>
        </figure>
        <figure data-reveal>
          <img src="assets/img/voyage-capvert.jpg" alt="Léo et ses amis tenant le drapeau du Cap-Vert">
          <figcaption><strong>Le Cap-Vert, et beaucoup d'autres ailleurs</strong> Mexique, Thaïlande, Égypte, Cap-Vert :
            j'ai voyagé dès que j'ai pu. Ça a forgé ma curiosité pour les cultures et ma capacité à m'adapter vite à un
            nouvel environnement, deux choses très utiles en commerce.</figcaption>
        </figure>
      </div>

      <div class="about-grid" data-stagger>
        <article class="about-card" data-reveal>
          <h3 class="h3">Mes passions</h3>
          <ul class="about-list">
            <li><strong>Football</strong> 10 ans de pratique, aujourd'hui encadrant de jeunes</li>
            <li><strong>Marketing &amp; IA</strong> veille sur les tendances, les outils, les nouveaux canaux</li>
            <li><strong>Musique</strong> très présent au quotidien</li>
            <li><strong>Cartes Pokémon</strong> collection et suivi du marché</li>
          </ul>
        </article>

        <article class="about-card" data-reveal>
          <h3 class="h3">Mon projet actuel</h3>
          <p>Une boutique <strong>TikTok Shop</strong> montée avec un associé : choix du produit, boutique, contenu vidéo
            quotidien, expédition et service client. Un test grandeur réelle du social commerce.</p>
          <p class="about-link"><a class="link-arrow" href="experiences.html#tiktok-shop">Voir l'expérience <span aria-hidden="true">→</span></a></p>
        </article>

        <article class="about-card" data-reveal>
          <h3 class="h3">Mon CV en bref</h3>
          <ul class="about-list">
            <li><strong>Formation</strong> BUT TC, 3e année · IUT de Colmar (Université de Haute-Alsace)</li>
            <li><strong>Parcours</strong> Marketing digital, e-business et entrepreneuriat</li>
            <li><strong>Expérience</strong> stage US Ittenheim (8 semaines), TikTok Shop, RMA.SA, BELL (Suisse)</li>
            <li><strong>Outils</strong> Canva, Excel, Google Ads, Meta Ads, Semrush, CapCut</li>
            <li><strong>Permis</strong> permis B, véhiculé</li>
          </ul>
        </article>

        <article class="about-card" data-reveal>
          <h3 class="h3">Langues</h3>
          <ul class="about-list">
            <li><strong>Français</strong> langue maternelle</li>
            <li><strong>Anglais</strong> niveau B1 / B2</li>
          </ul>
        </article>

        <article class="about-card" data-reveal>
          <h3 class="h3">Où me trouver</h3>
          <ul class="about-list">
            <li><strong>Ville</strong> Wittenheim (68270), Alsace</li>
            <li><strong>Rythme</strong> cours à l'IUT de Colmar, emploi en Suisse</li>
            <li><strong>Dispo</strong> stage ou alternance en marketing digital</li>
          </ul>
          <p class="about-link"><a class="link-arrow" href="a-propos.html">En savoir plus <span aria-hidden="true">→</span></a></p>
        </article>

        <article class="about-card" data-reveal>
          <h3 class="h3">Ce que j'aime faire</h3>
          <ul class="about-list">
            <li><strong>Étudier un marché</strong> avant de proposer quoi que ce soit</li>
            <li><strong>Construire</strong> une identité, un site, un support</li>
            <li><strong>Vendre</strong> et défendre une idée à l'oral</li>
            <li><strong>Apprendre</strong> un nouvel outil chaque mois</li>
          </ul>
        </article>
      </div>
    </div>
  </section>

  <section class="section" id="projets">
    <div class="wrap">
      <div class="sec-head" data-reveal>
        <span class="sec-num">01</span>
        <h2 class="h2">Deux terrains, un même métier</h2>
        <p class="note">D'un côté les projets menés en cours à l'IUT, de l'autre mes expériences professionnelles. Chaque bloc ouvre une page qui montre tout : les images, les preuves, ce que j'en ai tiré.</p>
      </div>
      <div class="doors" data-stagger>
        <a class="door" href="projets.html" data-reveal>
          <span class="door-kicker">4 projets · SAÉ et TD</span>
          <h3 class="door-title">Projets menés<br>en cours</h3>
          <p class="door-line">Les SAÉ de mon cursus : HELIP'SEA, TEEN GAINS, EMMA MATELAS, BRETZ'UP.</p>
          <span class="door-open">Voir les projets <span aria-hidden="true">→</span></span>
          <span class="door-strip" aria-hidden="true">
            <img src="assets/img/helip-site.jpg" alt="" loading="eager">
            <img src="assets/img/teen-lion-crop.png" alt="" loading="eager">
            <img src="assets/img/emma-home.jpg" alt="" loading="eager">
            <img src="assets/img/bretz-rue.jpg" alt="" loading="eager">
          </span>
        </a>
        <a class="door door-alt" href="experiences.html" data-reveal>
          <span class="door-kicker">4 expériences · stage, emploi, entrepreneuriat</span>
          <h3 class="door-title">Expériences<br>professionnelles</h3>
          <p class="door-line">US Ittenheim, TikTok Shop, RMA.SA, BELL (Suisse) : le travail réel, avec les chiffres.</p>
          <span class="door-open">Voir les expériences <span aria-hidden="true">→</span></span>
          <span class="door-strip" aria-hidden="true">
            <img src="assets/img/bretz-affiche.jpg" alt="" loading="eager">
            <img src="assets/img/helip-bmc.jpg" alt="" loading="eager">
            <img src="assets/img/bretz-borne.jpg" alt="" loading="eager">
            <img src="assets/img/bretz-phone.jpg" alt="" loading="eager">
          </span>
        </a>
      </div>
    </div>
  </section>

  <section class="section" id="competences">
    <div class="wrap">
      <div class="sec-head" data-reveal>
        <span class="sec-num">02</span>
        <h2 class="h2">Neuf compétences, chacune avec ses preuves</h2>
        <p class="note">Tu cherches une compétence précise ? Elle a sa page : ce que je sais faire, et les projets ou expériences qui le démontrent. Trois niveaux : preuve forte, mobilisée, découverte.</p>
      </div>
      <div class="comp-list" data-reveal>
{comps}
      </div>
      <p class="see-all" data-reveal><a class="link-arrow" href="competences.html">Ouvrir le détail des neuf compétences <span aria-hidden="true">→</span></a></p>
    </div>
  </section>

  <section class="section" id="demarche">
    <div class="wrap demarche-grid">
      <div class="demarche-intro" data-reveal>
        <span class="sec-num">03</span>
        <h2 class="h2">La méthode : six questions posées à chaque projet</h2>
        <p class="note" style="margin-top:1rem">C'est ce questionnaire qui transforme un dossier rendu en compétence démontrable. Je l'applique à l'identique depuis le début du S5, ce qui me permet de comparer mes projets entre eux.</p>
      </div>
      <ol class="steps" data-reveal>
{steps}
      </ol>
    </div>
  </section>

  <section class="section" id="regard">
    <div class="wrap">
      <div class="sec-head" data-reveal>
        <span class="sec-num">04</span>
        <h2 class="h2">Ce que cet outil ne fait pas encore</h2>
        <p class="note">Un portfolio est un objet en travail. Voilà ce qu'il fait bien, ce qu'il ne fait pas, et ce que je change ensuite.</p>
      </div>
      <div class="regard-grid">
        <div class="regard-col" data-reveal>
          <h3 class="h3">Ce qu'il fait bien</h3>
          <ul class="checklist">{ok}</ul>
        </div>
        <div class="regard-col" data-reveal>
          <h3 class="h3">Ses limites aujourd'hui</h3>
          <ul class="checklist cross">{ko}</ul>
        </div>
        <div class="change" data-reveal>
          <h3 class="h3">Ce que je change ensuite</h3>
          <ol>{change}</ol>
        </div>
      </div>
    </div>
  </section>

  <section class="section contact" id="contact">
    <div class="wrap" data-reveal>
      <p class="kicker">Contact</p>
      <h2 class="h2" style="margin-top:1.2rem">Un projet à confier,<br>une alternance à pourvoir ?</h2>
      <a class="contact-mail" href="mailto:{MAIL}">{MAIL}</a>
      <dl class="contact-meta">
        <div><dt>Téléphone</dt><dd>{TEL}</dd></div>
        <div><dt>Localisation</dt><dd>{VILLE}</dd></div>
        <div><dt>Formation</dt><dd>BUT TC, 3e année · IUT de Colmar</dd></div>
        <div><dt>Recherche</dt><dd>Stage ou alternance en marketing</dd></div>
      </dl>
    </div>
  </section>
</main>
{foot()}
"""


# --------------------------------------------------------------------------
# Page compétences
# --------------------------------------------------------------------------
def build_competences():
    chips = "".join(f'<a href="#{c["slug"]}">{c["num"]} · {esc(c["short"])}</a>' for c in COMPETENCES)

    blocks = []
    for c in COMPETENCES:
        bullets = "".join(f"<li>{esc(b)}</li>" for b in c["bullets"])
        pr = "".join(
            f'<li><a href="{slug}.html">{esc(PROJ_BY_SLUG[slug]["name"])}</a>'
            f'<span>{esc(why)}</span></li>'
            for slug, why in c["projets"])
        ex = "".join(
            f'<li><a href="experiences.html#{slug}">{esc(EXP_BY_SLUG[slug]["org"])}</a>'
            f'<span>{esc(why)}</span></li>'
            for slug, why in c["exps"])
        ex_block = f'<h3>Preuves · expériences</h3><ul class="proof-list">{ex}</ul>' if ex else ""
        blocks.append(f"""    <article class="comp" id="{c['slug']}" data-reveal>
      <header class="comp-head">
        <span class="comp-num">{c['num']}</span>
        <div class="comp-title">
          <h2>{esc(c['name'])}</h2>
          <p class="comp-def">{esc(c['defn'])}</p>
        </div>
        <p class="comp-level">{dots(c['niveau'])}<span>{LEVEL_TXT[c['niveau']]}</span></p>
      </header>
      <div class="comp-body">
        <div class="comp-know">
          <h3>Ce que je sais faire</h3>
          <ul class="comp-bullets">{bullets}</ul>
        </div>
        <div class="comp-proofs">
          <h3>Preuves · projets</h3>
          <ul class="proof-list">{pr}</ul>
          {ex_block}
        </div>
      </div>
    </article>""")

    return f"""{head("Compétences — Léo Ackermann",
                     "Les neuf compétences du portfolio de Léo Ackermann, chacune avec ses preuves : projets et expériences.")}
{nav("Compétences")}
<main>
  <section class="phead">
    <div class="wrap">
      <a class="pback" href="index.html">← Accueil</a>
      <h1 class="h1 ptitle"><span class="line"><span>Compétences</span></span></h1>
      <p class="lead plead">Neuf compétences, une page chacune : ce que je sais faire, et les projets ou expériences qui le démontrent. Chaque preuve est cliquable.</p>
    </div>
  </section>

  <nav class="chip-nav" aria-label="Aller à une compétence">
    <div class="wrap">{chips}</div>
  </nav>

  <section class="section comps-wrap">
    <div class="wrap">
{chr(10).join(blocks)}
      <div class="legend" data-reveal>
        <span>{dots(3)} Preuve forte, je peux la défendre en entretien</span>
        <span>{dots(2)} Mobilisée, avec un rôle partiel</span>
      </div>
    </div>
  </section>
</main>
{foot()}
"""


# --------------------------------------------------------------------------
# Page expériences
# --------------------------------------------------------------------------
def build_experiences():
    blocks = []
    for e in EXPERIENCES:
        missions = "".join(f"<li>{esc(m)}</li>" for m in e["missions"])
        chiffres = ""
        if e["chiffres"]:
            def _num(v):
                prefix = "+" if v.startswith("+") else ""
                return prefix, v.lstrip("+")
            chiffres = ('<div class="chiffres">' + "".join(
                '<div class="chiffre"><strong data-count="%s" data-prefix="%s">%s</strong><span>%s</span></div>'
                % (_num(v)[1], _num(v)[0], esc(v), esc(t))
                for v, t in e["chiffres"]) + "</div>")
        autrement = ""
        if e["autrement"]:
            autrement = (f'<div class="encadre encadre-sm"><div class="enc-mark">Ce que<br>je ferais<br>autrement</div>'
                         f'<div class="enc-body"><p>{esc(e["autrement"])}</p></div></div>')
        comps = "".join(
            f'<a class="comp-chip" href="competences.html#{s}">{esc(COMP_BY_SLUG[s]["short"])}</a>'
            for s in e["comps"])
        preuves = "".join(
            f'<li><a href="{href}">{esc(label)}</a> <span>({esc(fmt)})</span></li>'
            for label, href, fmt in e["preuves"])
        preuves_block = f'<ul class="proof-list">{preuves}</ul>' if preuves else ""
        projet = ""
        if e["projet"]:
            p = PROJ_BY_SLUG[e["projet"]]
            projet = (f'<p class="exp-link"><a class="link-arrow" href="{e["projet"]}.html">'
                      f'Voir le projet {esc(p["name"])} <span aria-hidden="true">→</span></a></p>')
        meta = [("Durée", e["duree"]), ("Lieu", e["lieu"]), ("Cadre", e["type"])]
        meta_html = "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in meta if v)
        en_cours = ' <span class="badge">En cours</span>' if e["type"] == "Emploi en cours" else ""
        blocks.append(f"""    <article class="exp" id="{e['slug']}" data-reveal>
      <header class="exp-head">
        <div>
          <p class="exp-date">{esc(e['dates'])}</p>
          <h2>{esc(e['org'])}{en_cours}</h2>
          <p class="exp-role">{esc(e['role'])}</p>
        </div>
        <dl class="exp-meta">{meta_html}</dl>
      </header>
      <p class="exp-lead">{esc(e['lead'])}</p>
      <div class="exp-body">
        <div>
          <h3>Ce que j'ai fait</h3>
          <ul>{missions}</ul>
        </div>
        <div>
          <h3>Compétences mobilisées</h3>
          <div class="comp-chips">{comps}</div>
          {preuves_block}
          {projet}
        </div>
      </div>
      {chiffres}
      {autrement}
    </article>""")

    comp = "".join(
        f'<li><strong>{esc(org)}</strong><span>{esc(role)}'
        f'{(" · " + esc(d)) if d else ""}</span></li>'
        for org, role, d in COMPLEMENTAIRES)

    return f"""{head("Expériences — Léo Ackermann",
                     "Expériences professionnelles de Léo Ackermann : stage US Ittenheim, TikTok Shop, RMA.SA, BELL.")}
{nav("Expériences")}
<main>
  <section class="phead">
    <div class="wrap">
      <a class="pback" href="index.html">← Accueil</a>
      <h1 class="h1 ptitle"><span class="line"><span>Expériences professionnelles</span></span></h1>
      <p class="lead plead">Un stage de huit semaines en communication, une activité de vente en ligne, deux emplois : ce que chaque expérience m'a appris, et ce qu'elle prouve.</p>
      <div class="exp-strip" data-reveal>
        <img src="assets/img/bretz-affiche.jpg" alt="">
        <img src="assets/img/helip-bmc.jpg" alt="">
        <img src="assets/img/bretz-borne.jpg" alt="">
        <img src="assets/img/bretz-phone.jpg" alt="">
        <img src="assets/img/emma-home.jpg" alt="">
        <img src="assets/img/helip-site.jpg" alt="">
      </div>
    </div>
  </section>

  <section class="section exps-wrap">
    <div class="wrap">
{chr(10).join(blocks)}
      <div class="comp" data-reveal>
        <header class="comp-head">
          <span class="comp-num">+</span>
          <div class="comp-title">
            <h2>Expériences complémentaires</h2>
            <p class="comp-def">Stages courts, avant le BUT.</p>
          </div>
        </header>
        <ul class="comp-extra">{comp}</ul>
      </div>
    </div>
  </section>
</main>
{foot()}
"""


# --------------------------------------------------------------------------
# Pages projet
# --------------------------------------------------------------------------
def build_project(p, nxt):
    if p["hero"]:
        hero_media = f'<div class="phero-media"><img src="{p["hero"]}" alt="{esc(p["hero_caption"])}"></div>'
    else:
        hero_media = ('<div class="phero-media" style="aspect-ratio:21/9;display:flex;align-items:center;'
                      'justify-content:center;background:var(--ink)">'
                      f'<span style="font-family:var(--ff-display);font-weight:700;font-size:clamp(2rem,6vw,4.5rem);'
                      f'letter-spacing:-.04em;color:var(--stone)">{esc(p["name"])}</span></div>')

    contexte = "".join(f"<p>{esc(x)}</p>" for x in p["contexte"])
    ressources = "".join(f"<li>{esc(x)}</li>" for x in p["ressources"])
    skills = "".join(
        f"<h4>{esc(t)}</h4><ul>{''.join(f'<li>{esc(b)}</li>' for b in bl)}</ul>"
        for t, bl in p["skills"])
    preuves = "".join(
        f'<li><a href="{href}">{esc(label)}</a> <span style="color:var(--muted)">({esc(fmt)})</span></li>'
        for label, href, fmt in p["preuves"])

    if p["gallery"]:
        figs = "".join(
            f'<figure class="{cls}"><img src="{src}" alt="{esc(cap)}" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>'
            for src, cap, cls in p["gallery"])
        gallery = f'<section class="wrap"><div class="gallery" data-reveal>{figs}</div></section>'
    else:
        gallery = ""

    tags = "".join(f"<li>{esc(t)}</li>" for t in p["index_tags"])

    # compétences prouvées par ce projet, lien vers la page compétences
    comps = [c for c in COMPETENCES if any(s == p["slug"] for s, _ in c["projets"])]
    comp_chips = "".join(
        f'<a class="comp-chip" href="competences.html#{c["slug"]}">{c["num"]} · {esc(c["short"])}</a>'
        for c in comps)

    next_block = ""
    if nxt:
        next_block = f"""<section class="wrap">
  <a class="pnext" href="{nxt['slug']}.html">
    <span><small>Projet suivant</small><strong>{esc(nxt['name'])}</strong></span>
    <span aria-hidden="true" style="font-size:1.6rem">→</span>
  </a>
</section>"""

    return f"""{head(p['name'] + " — Léo Ackermann", p['lead'])}
{nav()}
<main>
  <section class="phead">
    <div class="wrap">
      <a class="pback" href="index.html#projets">← Tous les projets</a>
      <h1 class="h1 ptitle"><span class="line"><span>{esc(p['name'])}</span></span></h1>
      <p class="lead plead">{esc(p['sub'])}</p>
      <dl class="pmeta">
        <div><dt>Type</dt><dd>{esc(p['type'])}</dd></div>
        <div><dt>Mon rôle</dt><dd>{esc(p['role'])}</dd></div>
        <div><dt>Outils</dt><dd>{esc(p['tools'])}</dd></div>
        <div><dt>Mots-clés</dt><dd><ul class="tags" style="margin:0">{tags}</ul></dd></div>
      </dl>
      <div class="comp-chips" style="margin-top:1.2rem">{comp_chips}</div>
{hero_media}
    </div>
  </section>

  <section class="wrap">
    <div class="prose" data-reveal>
      <div class="prose-side"><h3>Contexte</h3></div>
      <div class="prose-body">{contexte}</div>
    </div>
    <div class="prose" data-reveal>
      <div class="prose-side"><h3>Ressources</h3></div>
      <div class="prose-body"><ul>{ressources}</ul></div>
    </div>
    <div class="prose" data-reveal>
      <div class="prose-side"><h3>Ce que j'ai fait</h3></div>
      <div class="prose-body">{skills}</div>
    </div>
  </section>

  <section class="wrap">
    <div class="encadre" data-reveal>
      <div class="enc-mark">Ce que<br>je ferais<br>autrement</div>
      <div class="enc-body"><p>{esc(p['autrement'])}</p></div>
    </div>
  </section>

  <section class="wrap">
    <div class="prose" data-reveal>
      <div class="prose-side"><h3>Transférabilité</h3></div>
      <div class="prose-body"><p>{esc(p['transfert'])}</p></div>
    </div>
    <div class="prose" data-reveal>
      <div class="prose-side"><h3>Preuves</h3></div>
      <div class="prose-body"><ul>{preuves}</ul></div>
    </div>
  </section>
{gallery}
{next_block}
</main>
{foot()}
"""


# --------------------------------------------------------------------------
# Page à propos
# --------------------------------------------------------------------------
def build_apropos():
    timeline = [
        ("2024", "Entrée en BUT Techniques de Commercialisation", "IUT de Colmar, Université de Haute-Alsace"),
        ("2025", "Projet Bretz'up · TD de marketing opérationnel", "Marketing mix 10P, packaging, prix de lancement"),
        ("2026", "Stage US Ittenheim · 8 semaines", "Stratégie de contenus inside, +80 abonnés Instagram"),
        ("2026", "Boutique TikTok Shop · avec Léo Blondel", "Social commerce, contenu vidéo, logistique"),
        ("2026", "Projet TODAY · application", "UX/UI, prototype, MVP"),
        ("2027", "Recherche d'une alternance en marketing digital", "Aujourd'hui"),
    ]
    tl = "".join(
        f'<li><span class="tl-dot"></span><span class="tl-body"><strong>{esc(t)}</strong>'
        f'<span>{esc(d)}</span></span><span class="tl-date">{esc(y)}</span></li>'
        for y, t, d in timeline)

    return f"""{head("À propos — Léo Ackermann",
                     "Léo Ackermann, étudiant en BUT Techniques de Commercialisation à l'IUT de Colmar : parcours, méthode, façon de travailler.")}
{nav("À propos")}
<main>
  <section class="phead">
    <div class="wrap">
      <a class="pback" href="index.html">← Accueil</a>
      <h1 class="h1 ptitle">Je ne vends pas des idées, je vends des <span class="accent">preuves</span>.</h1>
      <p class="lead plead">Étudiant en 3e année de BUT Techniques de Commercialisation à l'IUT de Colmar, spécialisé en marketing digital, e-business et entrepreneuriat.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap apropos-grid">
      <div class="apropos-main" data-reveal>
        <p class="apos-lead">J'ai appris le marketing en faisant : une étude de marché, un business plan, une boutique en ligne, une stratégie de contenus pour un club de foot.</p>
        <p>Ce portfolio ne raconte pas ces projets. Il les ouvre : chaque affirmation renvoie à sa preuve, chaque erreur est nommée, chaque compétence a sa page.</p>
        <blockquote class="quote">« Ce que j'essaie de faire, c'est prouver plutôt que citer : transformer une ligne de CV en réalisation concrète, montrer comment je réfléchis du problème à la solution. »</blockquote>
        <p>Je cherche une alternance en marketing digital, communication ou événementiel. Ce que j'apporte : une méthode d'analyse en six questions que j'applique à tous mes projets, et une capacité à produire des supports visuels qui tiennent debout.</p>
        <ul class="timeline">{tl}</ul>
      </div>
      <aside class="apropos-side" data-reveal>
        <h3>En bref</h3>
        <ul class="fact-list">
          <li><strong>Formation</strong><span>BUT TC, 3e année · IUT de Colmar (UHA)</span></li>
          <li><strong>Parcours</strong><span>Marketing digital, e-business &amp; entrepreneuriat</span></li>
          <li><strong>Recherche</strong><span>Alternance en marketing digital</span></li>
          <li><strong>Outils</strong><span>Canva, Excel, Google Ads, Meta Ads, Semrush, CapCut</span></li>
          <li><strong>Langues</strong><span>Français (natif) · Anglais (B1/B2)</span></li>
          <li><strong>Sport</strong><span>10 ans de football</span></li>
        </ul>
        <a class="btn" href="mailto:{MAIL}">Me contacter</a>
      </aside>
    </div>
  </section>
</main>
{foot()}
"""


# --------------------------------------------------------------------------
# Page Projets (grille d'images cliquable)
# --------------------------------------------------------------------------
IUT_SLUGS = ["helipsea", "teen-gains", "emma-matelas", "bretzup"]


def build_projets():
    cards = []
    for slug in IUT_SLUGS:
        p = PROJ_BY_SLUG[slug]
        if p.get("index_img"):
            cls = "proj-shot fit" if p.get("index_fit") else ("proj-shot tall" if p.get("index_tall") else "proj-shot")
            pos = f' style="object-position:{p["index_pos"]}"' if p.get("index_pos") else ""
            media = f'<div class="{cls}" data-tilt><img src="{p["index_img"]}" alt="{esc(p["name"])}" loading="lazy"{pos}></div>'
        else:
            media = f'<div class="proj-shot typo"><span class="typo-mark">{esc(p["name"])}</span></div>'
        tags = "".join(f"<li>{esc(t)}</li>" for t in p["index_tags"])
        cards.append(f"""      <a class="proj span6" href="{slug}.html" data-reveal>
        {media}
        <div class="proj-top">
          <span class="proj-meta">{esc(p['index_meta'])}</span>
          <span class="proj-meta">{p['num']}</span>
        </div>
        <h3 class="proj-title">{esc(p['name'])} <span class="arrow" aria-hidden="true">→</span></h3>
        <p class="proj-line">{esc(p['index_line'])}</p>
        <ul class="tags">{tags}</ul>
      </a>""")

    return f"""{head("Projets menés en cours — Léo Ackermann",
                     "Les SAÉ et TD de Léo Ackermann à l'IUT de Colmar : HELIP'SEA, TEEN GAINS, EMMA MATELAS, BRETZ'UP.")}
{nav("Projets")}
<main>
  <section class="phead">
    <div class="wrap">
      <a class="pback" href="index.html">← Accueil</a>
      <h1 class="h1 ptitle"><span class="line"><span>Projets en cours</span></span></h1>
      <p class="lead plead">Quatre projets menés à l'IUT : SAÉ de création d'entreprise, création de site, analyse digitale, TD de marketing. Chaque image ouvre la fiche complète.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="projects" data-stagger>
{chr(10).join(cards)}
      </div>
    </div>
  </section>
</main>
{foot()}
"""


def main():
    pages = {
        "index.html": build_index(),
        "competences.html": build_competences(),
        "experiences.html": build_experiences(),
        "a-propos.html": build_apropos(),
        "projets.html": build_projets(),
    }
    for i, p in enumerate(PROJECTS):
        pages[p["slug"] + ".html"] = build_project(p, PROJECTS[(i + 1) % len(PROJECTS)])
    for name, doc in pages.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(doc)
    print(len(pages), "pages générées :", ", ".join(sorted(pages)))


if __name__ == "__main__":
    main()
