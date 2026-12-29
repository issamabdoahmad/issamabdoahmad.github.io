"""Builds every page of issamabdoahmad.com in English and French.

Edit the text below, then run:  python3 _src/build.py
The hiking pages are also written to ../mtlroadtrips, the site for mtlroadtrips.ca.
T("English", "Francais") holds both languages side by side, so they stay in step.
"""
import hashlib, html, json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
ME = "https://issamabdoahmad.com"
MTL = "https://mtlroadtrips.ca"   # second site: the hiking pages on their own, built from the same text
MTL_LIVE = True                   # set to True once mtlroadtrips.ca opens; search engines are then told it is the main copy
SITE = ME
LANG = "en"
def T(en, fr): return en if LANG == "en" else fr

EMAIL = "issamabdoahmad@gmail.com"
CALENDLY = "https://calendly.com/issamabdoahmad/30min"
SUPERPROF = "https://www.superprof.ca/certified-economics-tutor-specializing-personalized-one-one-and-group-tutoring-sessions-with-over-years-experience.html"
SCHOLAR = "https://scholar.google.com/citations?user=ngb0bvoAAAAJ&amp;hl=en"
ORCID = "https://orcid.org/0000-0002-9265-6749"
LINKEDIN = "https://www.linkedin.com/in/issamabdoahmad"
INSTAGRAM = "https://www.instagram.com/mtlroadtrips/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61595516983085"
WHATSAPP = "https://whatsapp.com/channel/0029Vb9XD5m7j6g2ZA2up30M"
EXT = 'target="_blank" rel="noopener"'

VER = lambda f: hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]  # new address whenever the file changes

# ---------- shell ----------
PAGES = ["index", "research", "teaching", "hiking", "hiking-guidelines", "cv"]
def url(page, lang=None, site=None):
    base = "/" if (lang or LANG) == "en" else "/fr/"
    if (site or SITE) == MTL: page = {"hiking": "index", "hiking-guidelines": "guidelines"}.get(page, page)
    return base if page == "index" else f"{base}{page}.html"

def shell(page, title, desc, body, extra="", image="og-home", ld=None):
    nav = [("index", T("Home", "Accueil")), ("research", T("Research", "Recherche")), ("teaching", T("Teaching", "Enseignement")),
           ("hiking", T("Hiking", "Randonnée")), ("cv", "CV")]
    mtl = SITE == MTL
    if mtl:
        nav = [("hiking", T("Hikes", "Randonnées")), ("hiking-guidelines", T("Guidelines", "Consignes"))]
        title = title.replace(" | Issam Abdo Ahmad", "")
    main = MTL if mtl or (MTL_LIVE and page.startswith("hiking")) else SITE
    here = page if mtl else "hiking" if page == "hiking-guidelines" else page
    items = "".join(f'<li><a href="{url(p)}"{" aria-current=" + chr(34) + "page" + chr(34) if p == here else ""}>{n}</a></li>' for p, n in nav)
    other = "fr" if LANG == "en" else "en"
    real = page != "404"
    at = lambda l: main + url(page, l, main)
    links = (f'<link rel="canonical" href="{at(LANG)}">\n  <link rel="alternate" hreflang="en" href="{at("en")}">\n'
             f'  <link rel="alternate" hreflang="fr" href="{at("fr")}">\n  <link rel="alternate" hreflang="x-default" href="{at("en")}">'
             if real else '<meta name="robots" content="noindex">')
    me = f"""<span>&copy; 2026 Issam Abdo Ahmad ({T('also known as','aussi connu sous le nom d’')}{T(' ','')}Issam Ahmad), Montréal</span>
      <ul>
        <li><a href="mailto:{EMAIL}">{T('Email','Courriel')}</a></li>
        <li><a href="{LINKEDIN}" {EXT}>LinkedIn</a></li>
        <li><a href="{SCHOLAR}" {EXT}>Google Scholar</a></li>
        <li><a href="{ORCID}" {EXT}>ORCID</a></li>
      </ul>"""
    foot = me if not mtl else f"""<span>&copy; 2026 MTLRoadTrips, {T('organized by Issam in Montréal','organisé par Issam à Montréal')}</span>
      <ul>
        <li><a href="mailto:{EMAIL}">{T('Email','Courriel')}</a></li>
        <li><a href="{INSTAGRAM}" {EXT}>Instagram</a></li>
        <li><a href="{FACEBOOK}" {EXT}>Facebook</a></li>
        <li><a href="{WHATSAPP}" {EXT}>WhatsApp</a></li>
      </ul>"""
    brand = '<img src="/assets/img/icon-180.png" width="34" height="34" alt="">MTLRoadTrips' if mtl else "Issam Abdo Ahmad"
    home_page = "hiking" if mtl else "index"
    icon = '<link rel="icon" href="/assets/img/icon-180.png" type="image/png">' if mtl else '<link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml">'
    ldtag = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    ti, de = html.escape(title), html.escape(desc)
    return f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{ti}</title>
  <meta name="description" content="{de}">
  {links}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{'MTLRoadTrips' if mtl else 'Issam Abdo Ahmad'}">
  <meta property="og:locale" content="{T('en_CA','fr_CA')}">
  <meta property="og:title" content="{ti}">
  <meta property="og:description" content="{de}">
  <meta property="og:url" content="{SITE}{url(page) if real else '/'}">
  <meta property="og:image" content="{SITE}/assets/img/{image}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#f4f8f7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0e1a16" media="(prefers-color-scheme: dark)">
  {icon}
  <link rel="apple-touch-icon" href="/assets/img/icon-180.png">
  <link rel="preload" href="/assets/fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/style.css?v={VER('assets/style.css')}">
  <script>(function(d){{d.classList.add("js");if("IntersectionObserver"in window&&!matchMedia("(prefers-reduced-motion: reduce)").matches){{d.classList.add("anim");setTimeout(function(){{if(!window.animReady)d.classList.remove("anim")}},3000)}}}})(document.documentElement)</script>
  <script src="/assets/site.js?v={VER('assets/site.js')}" defer></script>{ldtag}
</head>
<body>
  <a class="skip" href="#main">{T('Skip to content','Aller au contenu')}</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="{url(home_page)}">{brand}</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
      <nav aria-label="{T('Main','Principale')}"><ul class="nav" id="nav">{items}</ul></nav>
      <a class="lang" href="{url(page if real else home_page, other)}" lang="{other}" hreflang="{other}">{'Français' if other == 'fr' else 'English'}</a>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      {foot}
    </div>
  </footer>{extra}
</body>
</html>
"""

def head(h1, lead, actions=""):
    return f'<div class="wrap head"><h1>{h1}</h1><p class="lead">{lead}</p>{actions}</div>'
def sec(h2, inner, full=False, id=""):
    return f'<section class="sec"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><h2>{h2}</h2><div class="{"full" if full else "body"}">{inner}</div></section>'

PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Issam Abdo Ahmad", "alternateName": "Issam Ahmad", "url": SITE + "/",
          "image": SITE + "/assets/img/portrait.jpg", "jobTitle": "Acting Senior Director, Analytics and Strategic Integration",
          "worksFor": {"@type": "Organization", "name": "CEDEC"}, "address": {"@type": "PostalAddress", "addressLocality": "Montréal", "addressRegion": "QC", "addressCountry": "CA"},
          "alumniOf": [{"@type": "CollegeOrUniversity", "name": "HEC Montréal"}, {"@type": "CollegeOrUniversity", "name": "Lebanese American University"}],
          "knowsAbout": ["Labour economics", "Regional economic development", "Health economics", "Econometrics"], "knowsLanguage": ["ar", "en", "fr"],
          "sameAs": [LINKEDIN, ORCID, SCHOLAR.replace("&amp;", "&")]}

# ---------- home ----------
def home():
    body = f"""<section class="hero">
  <div class="wrap hero-top">
    <div class="hero-copy">
      <h1>Issam Abdo Ahmad</h1>
      <p class="lead">{T('I am an applied economist in Montréal. As Acting Senior Director, Analytics and Strategic Integration, at CEDEC, I lead research on Québec’s labour markets, regional economic disparities and community economic development. I also teach economics, and I spend my free time on the trail.',
        'Je suis économiste appliqué à Montréal. À titre de directeur principal par intérim, Analytique et intégration stratégique, à la CEDEC, je dirige des recherches sur les marchés du travail au Québec, les disparités économiques régionales et le développement économique communautaire. J’enseigne aussi l’économie, et je passe mon temps libre en sentier.')}</p>
      <div class="actions"><a class="btn" href="/assets/docs/cv.pdf">{T('Download CV (PDF)','Télécharger mon CV (PDF, en anglais)')}</a></div>
    </div>
    <div class="portrait"><img src="/assets/img/portrait.webp" width="600" height="600" alt="{T('Portrait of Issam Abdo Ahmad','Portrait d’Issam Abdo Ahmad')}" fetchpriority="high"></div>
  </div>
</section>
<div class="wrap">
  <div class="doors">
    <a class="door" href="{url('research')}">
      <span class="pic"><svg viewBox="0 0 320 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{scatter()}</svg></span>
      <h2>{T('Research','Recherche')}</h2>
      <p>{T('Peer reviewed articles on child health and firm performance, and applied research on Québec’s labour markets.','Des articles évalués par les pairs sur la santé des enfants et la performance des entreprises, et de la recherche appliquée sur les marchés du travail au Québec.')}</p>
    </a>
    <a class="door" href="{url('teaching')}">
      <span class="pic"><svg viewBox="0 0 320 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke-width="4" stroke-linecap="round"><path d="M70 20C120 60 180 100 262 122" stroke="var(--accent)"/><path d="M70 126C140 108 200 66 250 18" stroke="var(--warn)"/></g><circle cx="172" cy="88" r="8" fill="var(--sun)" stroke="var(--ink)" stroke-width="3"/></svg></span>
      <h2>{T('Teaching','Enseignement')}</h2>
      <p>{T('One on one economics tutoring, from introductory micro and macro to development and labour economics. Try the interactive market.','Du tutorat individuel en économie, de l’introduction à la micro et à la macro jusqu’à l’économie du développement et du travail. Essayez le marché interactif.')}</p>
    </a>
    <a class="door" href="{url('hiking')}">
      <span class="pic"><img src="/assets/img/mtlroadtrips-cover.webp" width="1600" height="821" alt="" loading="lazy"></span>
      <h2>{T('Hiking','Randonnée')}</h2>
      <p>{T('MTLRoadTrips, the group hikes and road trips I organize around Québec.','MTLRoadTrips, les randonnées de groupe et les escapades que j’organise au Québec.')}</p>
    </a>
  </div>
  {sec(T('Get in touch','Me joindre'), f'''<div class="contact">
    <div><h3>{T('About research','Pour la recherche')}</h3><p>{T('Questions about a paper, a dataset or a collaboration.','Une question sur un article, des données ou une collaboration.')}</p><a href="mailto:{EMAIL}?subject={T('Research','Recherche')}">{T('Email me','M’écrire')}</a></div>
    <div><h3>{T('About a course','Pour un cours')}</h3><p>{T('Start with a free 15 minute consultation.','Commencez par une consultation gratuite de 15 minutes.')}</p><a href="{CALENDLY}" {EXT}>{T('Book a time','Choisir un moment')}</a></div>
    <div><h3>{T('About a hike','Pour une randonnée')}</h3><p>{T('Upcoming hikes are announced on Instagram, Facebook and WhatsApp.','Les prochaines sorties sont annoncées sur Instagram, Facebook et WhatsApp.')}</p><a href="{INSTAGRAM}" {EXT}>{T('Follow MTLRoadTrips','Suivre MTLRoadTrips')}</a></div>
  </div>''', full=True)}
</div>"""
    ld = {"@context": "https://schema.org", "@graph": [PERSON, {"@type": "WebSite", "url": SITE + "/", "name": "Issam Abdo Ahmad", "inLanguage": ["en", "fr"]}]}
    return shell("index", T("Issam Abdo Ahmad, applied economist in Montréal", "Issam Abdo Ahmad, économiste appliqué à Montréal"),
        T("Issam Abdo Ahmad (Issam Ahmad), applied economist in Montréal: research on labour markets and regional development, economics tutoring, and group hikes.",
          "Issam Abdo Ahmad (Issam Ahmad), économiste appliqué à Montréal : recherche sur les marchés du travail et le développement régional, tutorat en économie et randonnées de groupe."), body, ld=ld)

def scatter():
    """Decoration for the Research card."""
    return '''<circle cx="96" cy="81" r="5" fill="var(--accent)" opacity=".85"/><circle cx="125" cy="62" r="5" fill="var(--accent)" opacity=".85"/><circle cx="135" cy="56" r="5" fill="var(--accent)" opacity=".85"/><circle cx="114" cy="70" r="5" fill="var(--accent)" opacity=".85"/><circle cx="125" cy="67" r="5" fill="var(--accent)" opacity=".85"/><circle cx="114" cy="61" r="5" fill="var(--accent)" opacity=".85"/><circle cx="227" cy="23" r="5" fill="var(--accent)" opacity=".85"/><circle cx="248" cy="21" r="5" fill="var(--accent)" opacity=".85"/><circle cx="199" cy="33" r="5" fill="var(--accent)" opacity=".85"/><circle cx="160" cy="43" r="5" fill="var(--accent)" opacity=".85"/><circle cx="128" cy="56" r="5" fill="var(--accent)" opacity=".85"/><circle cx="96" cy="65" r="5" fill="var(--accent)" opacity=".85"/><circle cx="58" cy="72" r="5" fill="var(--accent)" opacity=".85"/><circle cx="58" cy="71" r="5" fill="var(--accent)" opacity=".85"/><circle cx="100" cy="62" r="5" fill="var(--accent)" opacity=".85"/><circle cx="216" cy="44" r="5" fill="var(--accent)" opacity=".85"/><circle cx="262" cy="37" r="5" fill="var(--accent)" opacity=".85"/><circle cx="266" cy="32" r="5" fill="var(--accent)" opacity=".85"/><circle cx="220" cy="42" r="5" fill="var(--accent)" opacity=".85"/><circle cx="188" cy="50" r="5" fill="var(--accent)" opacity=".85"/><circle cx="199" cy="47" r="5" fill="var(--accent)" opacity=".85"/><circle cx="178" cy="51" r="5" fill="var(--accent)" opacity=".85"/><circle cx="135" cy="63" r="5" fill="var(--accent)" opacity=".85"/><circle cx="104" cy="74" r="5" fill="var(--accent)" opacity=".85"/><circle cx="82" cy="83" r="5" fill="var(--accent)" opacity=".85"/><circle cx="104" cy="80" r="5" fill="var(--accent)" opacity=".85"/><circle cx="132" cy="81" r="5" fill="var(--accent)" opacity=".85"/><circle cx="125" cy="77" r="5" fill="var(--accent)" opacity=".85"/><circle cx="121" cy="83" r="5" fill="var(--accent)" opacity=".85"/><circle cx="114" cy="87" r="5" fill="var(--accent)" opacity=".85"/><circle cx="107" cy="85" r="5" fill="var(--accent)" opacity=".85"/><circle cx="107" cy="95" r="5" fill="var(--accent)" opacity=".85"/><circle cx="114" cy="95" r="5" fill="var(--accent)" opacity=".85"/><circle cx="206" cy="80" r="5" fill="var(--accent)" opacity=".85"/><circle cx="192" cy="87" r="5" fill="var(--accent)" opacity=".85"/><circle cx="164" cy="89" r="5" fill="var(--accent)" opacity=".85"/><circle cx="164" cy="90" r="5" fill="var(--accent)" opacity=".85"/><circle cx="149" cy="91" r="5" fill="var(--accent)" opacity=".85"/><circle cx="142" cy="90" r="5" fill="var(--accent)" opacity=".85"/><circle cx="121" cy="92" r="5" fill="var(--accent)" opacity=".85"/><circle cx="114" cy="97" r="5" fill="var(--accent)" opacity=".85"/><circle cx="96" cy="110" r="5" fill="var(--accent)" opacity=".85"/><circle cx="82" cy="116" r="5" fill="var(--sun)" opacity=".85"/><circle cx="75" cy="120" r="5" fill="var(--sun)" opacity=".85"/><circle cx="227" cy="79" r="5" fill="var(--sun)" opacity=".85"/><circle cx="167" cy="110" r="5" fill="var(--sun)" opacity=".85"/><circle cx="79" cy="129" r="5" fill="var(--sun)" opacity=".85"/><circle cx="79" cy="127" r="5" fill="var(--sun)" opacity=".85"/><circle cx="128" cy="118" r="5" fill="var(--sun)" opacity=".85"/><circle cx="153" cy="115" r="5" fill="var(--sun)" opacity=".85"/>'''

# ---------- research ----------
def pub(title, meta, rows, links, cite):
    dl = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
    return f'<article class="pub"><h3>{title}</h3><p class="meta">{meta}</p><dl>{dl}</dl><div class="links">{links}<button class="linkbtn no-js-hide" type="button" data-copy="{html.escape(cite, quote=True)}">{T("Copy citation","Copier la référence")}</button></div></article>'

def research():
    q_, f_, d_ = T("Question", "Question"), T("Finding", "Résultat"), T("Data and method", "Données et méthode")
    nb = T("", " ")
    pubs = pub("Parents’ Perceptions of Their Children’s Mental Health during COVID‑19: Evidence from Canada" if LANG == "en" else '<span lang="en">Parents’ Perceptions of Their Children’s Mental Health during COVID‑19: Evidence from Canada</span>',
        T("With Ali Fakih and Mohammad Hammoud. ", "Avec Ali Fakih et Mohammad Hammoud. ") + "<em>Social Science &amp; Medicine</em>, 337, 116298, 2023.",
        [(q_, T("Which Canadian parents worried most about their children’s mental health during the pandemic?", "Quels parents canadiens s’inquiétaient le plus de la santé mentale de leurs enfants pendant la pandémie ?")),
         (f_, T("Parents who lost a job or work hours, who had a child with a disability or a child aged 6 to 14, or who belonged to a minority group were more worried. Parents with a university degree and those working from home were less worried.",
                "Les parents ayant perdu un emploi ou des heures de travail, ayant un enfant handicapé ou âgé de 6 à 14 ans, ou appartenant à un groupe minoritaire étaient plus inquiets. Ceux qui détenaient un diplôme universitaire ou travaillaient à domicile l’étaient moins.")),
         (d_, T("Statistics Canada survey on parenting during the pandemic (2020), ordered logit model.", "Enquête de Statistique Canada sur le rôle parental pendant la pandémie (2020), modèle logit ordonné."))],
        f'<a href="https://doi.org/10.1016/j.socscimed.2023.116298" {EXT}>{T("Read the article","Lire l’article")}</a><a href="https://pubmed.ncbi.nlm.nih.gov/37857242/" {EXT}>PubMed</a>',
        "Abdo Ahmad, I., Fakih, A., & Hammoud, M. (2023). Parents' perceptions of their children's mental health during COVID-19: Evidence from Canada. Social Science & Medicine, 337, 116298. https://doi.org/10.1016/j.socscimed.2023.116298")
    pubs += pub("Does the Legal Form Matter for Firm Performance in the MENA Region?" if LANG == "en" else '<span lang="en">Does the Legal Form Matter for Firm Performance in the MENA Region?</span>',
        T("With Ali Fakih. ", "Avec Ali Fakih. ") + "<em>Annals of Public and Cooperative Economics</em>, 93(1), 205‑227, 2022.",
        [(q_, T("In the Middle East and North Africa, do firms perform differently depending on their legal form?", "Au Moyen-Orient et en Afrique du Nord, la performance des entreprises varie-t-elle selon leur forme juridique ?")),
         (f_, T("Shareholding companies and partnerships outperform sole proprietorships in annual sales and productivity growth. Exporting, foreign ownership and using the web with clients and suppliers are also linked to better performance.",
                "Les sociétés par actions et les sociétés de personnes surpassent les entreprises individuelles pour les ventes annuelles et la croissance de la productivité. L’exportation, la propriété étrangère et l’usage du Web avec les clients et les fournisseurs sont aussi associés à une meilleure performance.")),
         (d_, T("World Bank Enterprise Survey, firm level data.", "Enquête de la Banque mondiale auprès des entreprises, données au niveau de l’entreprise."))],
        f'<a href="https://doi.org/10.1111/apce.12324" {EXT}>{T("Read the article","Lire l’article")}</a><a href="https://repec.iza.org/dp14207.pdf" {EXT}>{T("Free working paper (PDF)","Document de travail gratuit (PDF)")}</a>',
        "Abdo Ahmad, I., & Fakih, A. (2022). Does the legal form matter for firm performance in the MENA region? Annals of Public and Cooperative Economics, 93(1), 205-227. https://doi.org/10.1111/apce.12324")
    interests = T(["Labour markets", "Regional economic disparities", "Community economic development", "Entrepreneurship and small business", "Policy and program evaluation", "Child health and health policy", "Applied econometrics", "Machine learning in applied economics", "Firm performance and MENA economics"],
                  ["Marchés du travail", "Disparités économiques régionales", "Développement économique communautaire", "Entrepreneuriat et petites entreprises", "Évaluation de politiques et de programmes", "Santé des enfants et politiques de santé", "Économétrie appliquée", "Apprentissage automatique en économie appliquée", "Performance des entreprises et économie de la région MENA"])
    body = head(T("Research", "Recherche"), T("I use econometrics and machine learning to study labour markets, health and firm performance, with large national and international datasets.",
        "J’utilise l’économétrie et l’apprentissage automatique pour étudier les marchés du travail, la santé et la performance des entreprises, à partir de grandes bases de données nationales et internationales."),
        f'<div class="actions"><a class="btn ghost" href="{SCHOLAR}" {EXT}>Google Scholar</a><a class="btn ghost" href="{ORCID}" {EXT}>ORCID</a></div>') + '<div class="wrap">' + \
        sec(T("Peer reviewed publications", "Publications évaluées par les pairs"), pubs) + \
        sec(T("Current work", "Travaux en cours"), f"""<ul class="rows">
      <li><h3>{T('Labour market analysis in Québec','Analyse du marché du travail au Québec')}</h3><p>{T('At CEDEC, I analyze regional labour markets and community outcomes using Statistics Canada, ISQ, OECD and Services Québec data, with a focus on English speaking communities.','À la CEDEC, j’analyse les marchés du travail régionaux et la situation des communautés à partir de données de Statistique Canada, de l’ISQ, de l’OCDE et de Services Québec, en particulier pour les communautés d’expression anglaise.')}</p></li>
      <li><h3>{T('Regional indicators','Indicateurs régionaux')}</h3><p>{T('I build and maintain regional indicator databases on demographics, labour markets and community outcomes that feed briefs and economic profiles.','Je crée et tiens à jour des bases d’indicateurs régionaux sur la démographie, le marché du travail et la situation des communautés, qui alimentent des notes et des profils économiques.')}</p></li></ul>""") + \
        sec(T("Book chapter and theses", "Chapitre de livre et mémoires"), f"""<ul class="rows">
      <li><h3 lang="en">Economy of Jordan</h3><p>{T('With Ali Fakih. In','Avec Ali Fakih. Dans')} <em>The Middle East and North Africa</em>, Routledge, 2021.</p></li>
      <li><h3 lang="en">Perception of Canadian Parents about Their Children’s Physical Health During COVID‑19: A Machine Learning Approach</h3><p>{T('M.Sc. thesis, HEC Montréal, 2024. Combines decision trees in Python with generalized ordered logit models in Stata on more than 24,000 Statistics Canada observations.','Mémoire de M. Sc., HEC Montréal, 2024. Combine des arbres de décision en Python et des modèles logit ordonnés généralisés dans Stata, sur plus de 24 000 observations de Statistique Canada.')}</p></li>
      <li><h3 lang="en">Parents’ Perceptions of Their Children’s Mental Health During COVID‑19: Evidence from Canada</h3><p>{T('M.A. thesis, Lebanese American University, 2021. Later published in','Mémoire de M.A., Lebanese American University, 2021. Publié ensuite dans')} <em>Social Science &amp; Medicine</em>.</p></li></ul>""") + \
        sec(T("Research interests", "Champs d’intérêt"), '<ul class="plain cols">' + "".join(f"<li>{i}</li>" for i in interests) + "</ul>") + \
        sec(T("Service to journals", "Évaluation pour des revues"), f"<p>{T('Reviewer for','Évaluateur pour')} <em>SAGE Open</em>, <em>Public Health in Practice</em> {T('and','et')} <em>Global Economics Science</em>.</p>") + "</div>"
    art = lambda name, j, y, doi, co: {"@type": "ScholarlyArticle", "headline": name, "datePublished": y, "isPartOf": {"@type": "Periodical", "name": j}, "sameAs": "https://doi.org/" + doi,
        "author": [{"@id": SITE + "/#person"}] + [{"@type": "Person", "name": c} for c in co]}
    ld = {"@context": "https://schema.org", "@graph": [PERSON,
        art("Parents' perceptions of their children's mental health during COVID-19: Evidence from Canada", "Social Science & Medicine", "2023", "10.1016/j.socscimed.2023.116298", ["Ali Fakih", "Mohammad Hammoud"]),
        art("Does the legal form matter for firm performance in the MENA region?", "Annals of Public and Cooperative Economics", "2022", "10.1111/apce.12324", ["Ali Fakih"])]}
    return shell("research", T("Research | Issam Abdo Ahmad", "Recherche | Issam Abdo Ahmad"), T("Publications and research by Issam Abdo Ahmad on labour markets, health and firm performance, with plain language summaries.", "Publications et recherches d’Issam Abdo Ahmad sur les marchés du travail, la santé et la performance des entreprises, avec des résumés en langage clair."), body, ld=ld)

# ---------- teaching ----------
# Exact words from Superprof reviews: (first name, context in English, context in French, quote).
# Never edit a quote. Take whole sentences only, and only with the student's consent.
REVIEWS = [
    ("Jad", "", "", "By far and hands down the best tutor I have ever had on this platform."),
    ("Arya", "first year university economics", "économie, première année d’université", "He explains everything clearly and gives great examples to help me understand."),
    ("Steevi", "first year economics", "économie, première année", "Issam is a phenomenal tutor that has not only helped me excel in first year economics, but has made the learning process actually enjoyable!"),
    ("Nnenna", "", "", "Thanks to his unwavering support, I began to believe in my own capabilities and saw a remarkable improvement in my grades."),
    ("Manmeet", "", "", "He teaches well and does not make you feel unintelligent when you ask questions."),
    ("Dominic", "", "", "He is great at simplifying concepts and he writes down notes in real time on his iPad."),
    ("Ibrahim", "non business student", "étudiant hors du domaine des affaires", "Issam was able to break down the lectures and effectively teach me all the main stuff while leaving out the fluff."),
    ("Amandi", "macroeconomics", "macroéconomie", "He breaks down the lessons and tailors them according to my upcoming exams."),
    ("Max", "", "", "Very, very reasonable prices for the incredible quality of explanations provided."),
    ("David", "parent of a student", "parent d’un élève", "His patience and exercise model is efficient and effortless. More importantly, it works."),
]
def reviews():
    quote = lambda q: f'<blockquote class="rev-t" lang="en">“{html.escape(q)}”</blockquote>'
    themes = T([("Clear explanations.", "This comes up more than anything else: difficult ideas, broken down into simple steps."), ("Patience.", "Students feel comfortable asking questions."), ("Availability.", "Quick replies, and extra time around exams."), ("Useful notes.", "Written live during the session and kept for later.")],
               [("Des explications claires.", "C’est ce qui revient le plus souvent : des idées difficiles, décomposées en étapes simples."), ("De la patience.", "Les étudiants se sentent à l’aise de poser des questions."), ("De la disponibilité.", "Des réponses rapides, et plus de temps à l’approche des examens."), ("Des notes utiles.", "Écrites en direct pendant la séance et conservées pour plus tard.")])
    points = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in themes)
    who = lambda n, e, f: n + (", " + T(e, f) if e else "")
    cards = "".join(f'<li class="rev">{quote(q)}<p class="rev-n">{who(n, e, f)}</p></li>' for n, e, f, q in REVIEWS)
    arrow = lambda d: f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
    return f"""<p>{T('I am rated 5 out of 5 on Superprof, with 48 reviews and recommendations. Here is what people mention most often.','Ma note sur Superprof est de 5 sur 5, avec 48 avis et recommandations. Voici ce qui revient le plus souvent.')}</p>
<ul class="plain">{points}</ul>
{T('','<p>Les citations sont dans leur version originale anglaise.</p>')}<div class="deck" role="group" aria-label="{T('Student reviews','Avis des étudiants')}"><ul class="revs">{cards}</ul>
<div class="deck-nav no-js-hide"><button type="button" class="arrow" data-go="-1" aria-label="{T('Previous review','Avis précédent')}">{arrow('M15 5l-7 7 7 7')}</button><span class="count" aria-live="polite"></span><button type="button" class="arrow" data-go="1" aria-label="{T('Next review','Avis suivant')}">{arrow('M9 5l7 7-7 7')}</button></div></div>
<p><a href="{SUPERPROF}" {EXT}>{T('Read the full reviews on Superprof','Lire les avis complets sur Superprof')}</a></p>"""

def teaching():
    knob = lambda k, label, lo, hi: f'<div class="knob"><label for="k{k}">{label}<output id="o{k}" for="k{k}">0</output></label><input type="range" id="k{k}" min="{lo}" max="{hi}" value="0" step="1"></div>'
    area = lambda i, c, n: f'<div style="--c:{c}"><dt>{n}</dt><dd id="{i}"></dd></div>'
    choice = T(["Price up, quantity up", "Price up, quantity down", "Price down, quantity up", "Price down, quantity down"], ["Prix en hausse, quantité en hausse", "Prix en hausse, quantité en baisse", "Prix en baisse, quantité en hausse", "Prix en baisse, quantité en baisse"])
    quiz = [
        {"q": T("A late frost destroys part of the apple crop. What happens in the apple market?", "Un gel tardif détruit une partie de la récolte de pommes. Que se passe-t-il sur le marché des pommes ?"), "a": 1, "to": [0, -16, 0],
         "why": T("Frost cuts supply, not demand. The supply curve moves left along an unchanged demand curve, so fewer apples sell at a higher price.", "Le gel réduit l’offre, pas la demande. La courbe d’offre se déplace vers la gauche le long d’une demande inchangée : moins de pommes se vendent, à un prix plus élevé.")},
        {"q": T("Incomes rise, and coffee is a normal good. What happens in the coffee market?", "Les revenus augmentent, et le café est un bien normal. Que se passe-t-il sur le marché du café ?"), "a": 0, "to": [16, 0, 0],
         "why": T("For a normal good, higher income raises demand. The demand curve moves right along the supply curve, so both price and quantity rise.", "Pour un bien normal, un revenu plus élevé accroît la demande. La courbe de demande se déplace vers la droite le long de l’offre : le prix et la quantité augmentent.")},
        {"q": T("A new process makes solar panels cheaper to produce. What happens in the solar panel market?", "Un nouveau procédé réduit le coût de production des panneaux solaires. Que se passe-t-il sur ce marché ?"), "a": 2, "to": [0, 16, 0],
         "why": T("Lower costs raise supply. The supply curve moves right along the demand curve, so the price falls and more panels sell.", "Des coûts plus bas accroissent l’offre. La courbe d’offre se déplace vers la droite le long de la demande : le prix baisse et plus de panneaux se vendent.")}]
    lab = f"""<p class="body needs-js">{T('Economics is easier to learn when you can push on it. Move a curve, add a tax, and read what changes.','L’économie s’apprend mieux quand on peut la manipuler. Déplacez une courbe, ajoutez une taxe et lisez ce qui change.')}</p>
<div class="lab needs-js" id="lab">
  <div><svg viewBox="0 0 400 360" role="img" aria-label="{T('Supply and demand diagram. The text beside it describes the current state.','Diagramme de l’offre et de la demande. Le texte à côté décrit la situation.')}">
    <polygon id="cs" class="cs"/><polygon id="ps" class="ps"/><polygon id="tx" class="tax"/><polygon id="dw" class="dwl"/>
    <g id="ghosts"><line class="d ghost-line" x1="44" y1="91.2" x2="350" y2="326"/><line class="s ghost-line" x1="44" y1="299.9" x2="356.8" y2="59.9"/></g>
    <line id="gb" class="guide"/><line id="gs" class="guide"/><line id="gq" class="guide"/>
    <line id="ld" class="d" stroke-linecap="round"/><line id="ls" class="s" stroke-linecap="round"/><circle id="eq" class="eq" r="6"/>
    <line class="ax" x1="44" y1="14" x2="44" y2="326"/><line class="ax" x1="44" y1="326" x2="392" y2="326"/>
    <text x="6" y="24">{T('Price','Prix')}</text><text x="392" y="348" text-anchor="end">{T('Quantity','Quantité')}</text>
    <text id="td" class="ld">{T('Demand','Demande')}</text><text id="ts" class="ls" text-anchor="end">{T('Supply','Offre')}</text>
  </svg></div>
  <div>
    {knob('d', T('Demand','Demande'), -20, 20)}{knob('s', T('Supply','Offre'), -20, 20)}{knob('t', T('Tax per unit','Taxe par unité'), 0, 30)}
    <p class="say" id="say" aria-live="polite"></p>
    <dl class="areas">{area('vcs','color-mix(in srgb, var(--accent) 45%, var(--paper))',T('Consumer surplus','Surplus du consommateur'))}{area('vps','color-mix(in srgb, var(--warn) 45%, var(--paper))',T('Producer surplus','Surplus du producteur'))}{area('vtx','var(--sun)',T('Tax revenue','Recettes de la taxe'))}{area('vdw','var(--muted)',T('Lost surplus','Perte sèche'))}</dl>
    <div class="actions"><button class="btn ghost" id="reset" type="button">{T('Reset','Réinitialiser')}</button></div>
  </div>
  <div class="quiz">
    <h3>{T('Predict it before you see it','Prédisez avant de voir')}</h3><p id="ask"></p>
    <div class="opts">{''.join(f'<button type="button">{c}</button>' for c in choice)}</div>
    <p class="fb" id="fb" aria-live="polite"></p><button class="btn" id="next" type="button" hidden>{T('Next question','Question suivante')}</button>
  </div>
</div><noscript><p>{T('The interactive market needs JavaScript.','Le marché interactif nécessite JavaScript.')}</p></noscript>
<script type="application/json" id="quiz-data">{json.dumps(quiz, ensure_ascii=False)}</script>"""
    topics = [(T("Introductory microeconomics","Introduction à la microéconomie"), T("Supply and demand, consumer and firm choices, market structures and welfare.","Offre et demande, choix du consommateur et de l’entreprise, structures de marché et bien-être.")),
              (T("Introductory macroeconomics","Introduction à la macroéconomie"), T("GDP, inflation, unemployment, fiscal and monetary policy, and growth.","PIB, inflation, chômage, politiques budgétaire et monétaire, et croissance.")),
              (T("Economic development","Économie du développement"), T("Growth, poverty, institutions and policy in developing economies.","Croissance, pauvreté, institutions et politiques dans les économies en développement.")),
              (T("Labour economics","Économie du travail"), T("Labour supply and demand, wages, human capital and labour market policy, with Canadian examples.","Offre et demande de travail, salaires, capital humain et politiques du marché du travail, avec des exemples canadiens.")),
              (T("Finance and econometrics","Finance et économétrie"), T("Financial models, regression and statistical inference in Stata, Python and Excel.","Modèles financiers, régression et inférence statistique avec Stata, Python et Excel."))]
    body = head(T("Economics, one on one", "L’économie, en tête-à-tête"),
        T("I tutor university and college students, mostly in introductory microeconomics and macroeconomics. I have more than seven years of private tutoring experience, and since 2022 I have ranked first among more than 500 Canadian economics tutors on Superprof, based on consistent five star reviews.",
          "J’accompagne des étudiants universitaires et collégiaux, surtout en introduction à la microéconomie et à la macroéconomie. J’ai plus de sept ans d’expérience en tutorat privé et, depuis 2022, je suis classé premier parmi plus de 500 tuteurs canadiens en économie sur Superprof, grâce à des avis cinq étoiles constants."),
        f'<div class="actions"><a class="btn" href="{CALENDLY}" {EXT}>{T("Book a free 15 minute consultation","Réserver une consultation gratuite de 15 minutes")}</a><a class="btn ghost" href="{SUPERPROF}" {EXT}>{T("Read my reviews on Superprof","Lire mes avis sur Superprof")}</a></div>') + '<div class="wrap">' + \
        sec(T("Try a market", "Essayez un marché"), lab, full=True, id="market") + \
        sec(T("What students say", "Ce qu’en disent les étudiants"), reviews(), id="reviews") + \
        sec(T("What I teach", "Ce que j’enseigne"), '<ul class="rows">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in topics) + "</ul>") + \
        sec(T("Rates", "Tarifs"), f"""<p class="price">{T('$50','50 $')} <span>{T('CAD per hour, online','CA l’heure, en ligne')}</span></p><p>{T('In person sessions in Montréal cost extra and depend on availability, so please ask when you book.','Les séances en personne à Montréal coûtent un supplément et dépendent des disponibilités. Demandez-moi au moment de réserver.')}</p>""") + \
        sec(T("How it works", "Comment ça marche"), f"""<ol class="steps">
      <li><h3>{T('We talk for 15 minutes, free','On se parle 15 minutes, gratuitement')}</h3><p>{T('You tell me about your course, your goals and your deadlines.','Vous me parlez de votre cours, de vos objectifs et de vos échéances.')}</p></li>
      <li><h3>{T('We arrange your sessions','On planifie vos séances')}</h3><p>{T('We agree on the topics and on times that work for you.','On s’entend sur les sujets et sur des moments qui vous conviennent.')}</p></li>
      <li><h3>{T('We work through it together','On travaille ensemble')}</h3><p>{T('Sessions are by video call, with an interactive iPad whiteboard.','Les séances se font par appel vidéo, avec un tableau blanc interactif sur iPad.')}</p></li>
      <li><h3>{T('You keep the notes','Vous gardez les notes')}</h3><p>{T('You receive complete notes after every session.','Vous recevez des notes complètes après chaque séance.')}</p></li></ol>""") + \
        sec(T("Where my students study", "Où étudient mes étudiants"), f"<p>{T('My students have come from universities and colleges across Canada and the United States, including Concordia, McGill, the University of Toronto, Queen’s, Dalhousie, Boston University and UCLA.','Mes étudiants viennent d’universités et de collèges du Canada et des États-Unis, dont Concordia, McGill, l’Université de Toronto, Queen’s, Dalhousie, Boston University et UCLA.')}</p><div class=\"actions\"><a class=\"btn\" href=\"{CALENDLY}\" {EXT}>{T('Book a free consultation','Réserver une consultation gratuite')}</a><a class=\"btn ghost\" href=\"mailto:{EMAIL}?subject={T('Teaching%20question','Question%20sur%20le%20tutorat')}\">{T('Ask a question','Poser une question')}</a></div>") + "</div>"
    ld = {"@context": "https://schema.org", "@graph": [PERSON, {"@type": "Service", "name": T("Economics tutoring", "Tutorat en économie"), "serviceType": "Tutoring", "provider": {"@id": SITE + "/#person"}, "areaServed": ["CA", "US"], "url": SITE + url("teaching"),
          "offers": {"@type": "Offer", "price": "50", "priceCurrency": "CAD", "description": T("Per hour, online", "L’heure, en ligne")}}]}
    return shell("teaching", T("Economics tutor in Montréal and online | Issam Abdo Ahmad", "Tuteur en économie à Montréal et en ligne | Issam Abdo Ahmad"),
        T("One on one university economics tutoring, online or in Montréal: micro, macro, development, labour and econometrics. $50 per hour, free first consultation.", "Tutorat universitaire individuel en économie, en ligne ou à Montréal : micro, macro, développement, travail et économétrie. 50 $ l’heure, première consultation gratuite."), body, image="og-teaching", ld=ld)

# ---------- hiking ----------
ICON = {
 "ig": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>',
 "wa": (ROOT / "_src/whatsapp.svg").read_text().strip()}

# One entry per hike. Leave empty when nothing is planned and the section disappears.
# {"title": ("English", "Français"), "date": ("...", "..."), "text": ("...", "..."), "link": "https://..."}
NEXT_HIKES = []

# Packing list. "all" shows in both seasons.
PACK = [
  (("Required", "Obligatoire"), [
    ("summer", "Hiking shoes with good grip", "Chaussures de randonnée avec une bonne adhérence"),
    ("summer", "Layers for changing weather", "Plusieurs couches de vêtements"),
    ("winter", "Winter boots", "Bottes d’hiver"),
    ("winter", "Warm layers", "Couches chaudes"),
    ("winter", "Thick gloves", "Gants épais"),
    ("winter", "Warm tuque", "Tuque chaude"),
    ("all", "Small backpack for the trail", "Petit sac à dos pour le sentier"),
    ("all", "Water, about 2 litres", "Eau, environ 2 litres"),
    ("all", "Electrolytes", "Électrolytes"),
    ("all", "Lunch to eat midway, with a fork if you need one", "Lunch à manger à mi-chemin, avec une fourchette au besoin"),
    ("all", "Snacks, such as fruit and protein bars", "Collations, comme des fruits et des barres protéinées"),
    ("all", "Charged phone", "Téléphone chargé"),
    ("all", "Power bank and charging cable", "Batterie externe et câble")]),
  (("Recommended, and needed on some hikes", "Recommandé, et nécessaire pour certaines sorties"), [
    ("winter", "Good quality crampons (microspikes) with steel spikes, not cheap rubber ones", "Crampons de bonne qualité (microspikes) à pointes d’acier, pas des modèles bon marché en caoutchouc"),
    ("all", "Waterproof jacket", "Manteau imperméable"),
    ("all", "Headlamp for longer hikes", "Lampe frontale pour les longues sorties"),
    ("all", "Sunglasses", "Lunettes de soleil"),
    ("all", "Spare socks", "Chaussettes de rechange"),
    ("winter", "Light gloves and a light tuque for the climb", "Gants légers et tuque légère pour la montée"),
    ("winter", "Scarf or neck warmer", "Foulard ou cache-cou"),
    ("summer", "Cap", "Casquette"),
    ("summer", "Sunscreen", "Crème solaire"),
    ("summer", "Mosquito repellent", "Chasse-moustiques"),
    ("summer", "Swimsuit and towel, if we plan to swim", "Maillot et serviette, si une baignade est prévue")]),
  (("Personal items", "Effets personnels"), [
    ("all", "Keys, wallet, ID and health card", "Clés, portefeuille, pièce d’identité et carte d’assurance maladie"),
    ("all", "Any medication you may need", "Vos médicaments, au besoin"),
    ("all", "Bandages for blisters and small cuts", "Pansements pour les ampoules et les petites coupures"),
    ("all", "Tissues and hand sanitizer", "Mouchoirs et désinfectant pour les mains"),
    ("all", "Spare eyeglasses and a cleaning cloth, if you wear them", "Lunettes de rechange et chiffon, si vous en portez"),
    ("all", "Small bag to carry out your garbage", "Petit sac pour rapporter vos déchets")]),
  (("To leave in the car", "À laisser dans la voiture"), [
    ("all", "Second bag for these items", "Deuxième sac pour ces articles"),
    ("all", "Spare shoes", "Chaussures de rechange"),
    ("all", "Dry change of clothes", "Vêtements de rechange secs"),
    ("all", "Plastic bag for wet or muddy things", "Sac de plastique pour ce qui est mouillé ou boueux")]),
]

def organizer():
    """Only on mtlroadtrips.ca: the personal site already introduces Issam."""
    return sec(T("Meet your organizer", "Votre organisateur"), f"""<div class="meet"><img src="/assets/img/issam-hiking.webp" width="1000" height="929" loading="lazy" alt="{T('Issam smiling on a snowy trail, with snow covered trees and a lake behind him','Issam, souriant sur un sentier enneigé, avec des arbres couverts de neige et un lac derrière lui')}">
  <div><p class="hello">{T('Hi, I’m Issam.','Bonjour, je m’appelle Issam.')}</p>
  <p>{T('I live in Montréal, and I love exploring new places in Québec, enjoying the drive, and ending a climb with a good view.','J’habite à Montréal, et j’aime découvrir de nouveaux endroits au Québec, profiter de la route et terminer une montée devant une belle vue.')}</p>
  <p>{T('I organize the outings myself and hike with the group. If you have a question before you join, write to me and I will answer you personally.','J’organise les sorties moi-même et je marche avec le groupe. Si vous avez une question avant de participer, écrivez-moi et je vous répondrai personnellement.')}</p>
  <p>{T('I am an organizer, not a certified guide, so please','Je suis organisateur, et non guide certifié. Avant de réserver, veuillez')} <a href="{url('hiking-guidelines')}">{T('read the guidelines','lire les consignes')}</a>{T(' before you book.','.')}</p>
  <p><a href="{ME}{T('/','/fr/')}" {EXT}>{T('More about me on my personal site','En savoir plus sur moi sur mon site personnel')}</a></p></div></div>""", full=True, id="organizer")

def hiking():
    k = 0 if LANG == "en" else 1
    i, groups = 0, ""
    for name, rows in PACK:
        inner = ""
        for cls, *text in rows:
            i += 1; inner += f'<label class="{cls}"><input type="checkbox" id="k{i}"><span>{text[k]}</span></label>'
        groups += f'<div role="group" aria-labelledby="g{i}"><h3 id="g{i}">{name[k]}</h3>{inner}</div>'
    pack = f"""<p class="body">{T('Choose the season, then check things off as you pack. Your list is saved on this device only. The details of each hike have the final word.','Choisissez la saison, puis cochez au fur et à mesure. Votre liste est enregistrée sur cet appareil seulement. Les détails de chaque sortie ont toujours priorité.')}</p>
<div class="pack">
  <fieldset class="season no-js-hide"><legend class="sr">{T('Season','Saison')}</legend><label><input type="radio" name="season" value="summer"><span>{T('Warm season','Saison chaude')}</span></label> <label><input type="radio" name="season" value="winter"><span>{T('Winter','Hiver')}</span></label></fieldset>
  <div class="packs">{groups}</div>
  <p class="packed no-js-hide" aria-live="polite"></p> <button class="linkbtn no-js-hide" id="unpack" type="button">{T('Start over','Recommencer')}</button>
</div>"""
    nxt = sec(T("Next hike", "Prochaine sortie"), '<ul class="rows">' + "".join(f'<li><h3>{h["title"][k]}</h3><p>{h["date"][k]}. {h["text"][k]}</p><div class="actions"><a class="btn" href="{h["link"]}" {EXT}>{T("Details and reservation","Détails et réservation")}</a></div></li>' for h in NEXT_HIKES) + "</ul>") if NEXT_HIKES else ""
    body = f"""<section class="trip"><div class="wrap"><div class="trip-copy"><h1>MTLRoadTrips</h1>
  <p class="lead">{T('I hike for the views, for a climb worth the effort, and for a good day out with other people. I organized more than eight group hikes around Québec this past summer and fall, and you are welcome on the next one.','Je marche pour les points de vue, pour une montée qui en vaut la peine et pour une belle journée en bonne compagnie. J’ai organisé plus de huit randonnées de groupe au Québec l’été et l’automne derniers, et vous êtes les bienvenus à la prochaine.')}</p>
  <div class="actions"><a class="btn" href="{INSTAGRAM}" {EXT}>{ICON['ig']}Instagram</a><a class="btn ghost" href="{FACEBOOK}" {EXT}>{ICON['fb']}Facebook</a><a class="btn ghost" href="{WHATSAPP}" {EXT}>{ICON['wa']}WhatsApp</a></div></div>
  <div class="trip-pic" role="img" aria-label="{T('Illustration of a road winding through an autumn forest beside a lake','Illustration d’une route sinueuse dans une forêt d’automne, au bord d’un lac')}"></div></div></section>
<div class="wrap">{nxt}""" + \
        sec(T("How to join", "Comment participer"), f"""<ol class="steps">
      <li><h3>{T('Watch for the next hike','Surveillez la prochaine sortie')}</h3><p>{T('I announce hikes on Instagram, Facebook and WhatsApp, with the distance, elevation and difficulty.','J’annonce les sorties sur Instagram, Facebook et WhatsApp, avec la distance, le dénivelé et la difficulté.')}</p></li>
      <li><h3>{T('Read the guidelines','Lisez les consignes')}</h3><p>{T('They cover the risks, your fitness and the cancellation terms.','Elles portent sur les risques, votre condition physique et les modalités d’annulation.')} <a href="{url('hiking-guidelines')}">{T('Group hike guidelines','Consignes des randonnées de groupe')}</a></p></li>
      <li><h3>{T('Reserve your spot','Réservez votre place')}</h3><p>{T('Your spot is reserved once your Interac e-Transfer is received.','Votre place est réservée dès la réception de votre Virement Interac.')}</p></li>
      <li><h3>{T('Pack your bag and come','Préparez votre sac et venez')}</h3><p>{T('Be on time at the meeting point, and bring your own lunch.','Soyez à l’heure au point de rencontre et apportez votre lunch.')}</p></li></ol>""") + \
        (organizer() if SITE == MTL else "") + \
        sec(T("The price", "Le prix"), f"<p>{T('Each hike has two prices, both shown before you reserve. The first is for people who ride with us from Montréal, and it covers organization, transportation and trail access. The second is for people who come in their own car, and it covers organization and trail access. Bring your own lunch.','Chaque sortie a deux prix, affichés avant la réservation. Le premier s’adresse aux personnes qui font la route avec nous depuis Montréal et couvre l’organisation, le transport et l’accès aux sentiers. Le second s’adresse aux personnes qui viennent avec leur propre voiture et couvre l’organisation et l’accès aux sentiers. Apportez votre lunch.')}</p>") + \
        sec(T("Pack your bag", "Préparez votre sac"), pack, full=True, id="pack") + \
        sec(T("Questions", "Des questions ?"), f"<p>{T('Not sure a hike is right for you? Ask me before you book.','Vous ne savez pas si une sortie vous convient ? Écrivez-moi avant de réserver.')}</p><div class=\"actions\"><a class=\"btn\" href=\"mailto:{EMAIL}?subject={T('Next%20group%20hike','Prochaine%20randonn%C3%A9e')}\">{T('Ask about the next hike','M’écrire au sujet de la prochaine sortie')}</a></div>") + "</div>"
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "MTLRoadTrips", "url": SITE + url("hiking"), "logo": SITE + "/assets/img/mtlroadtrips-logo.png", "sameAs": [INSTAGRAM, FACEBOOK]}
    return shell("hiking", T("MTLRoadTrips: group hikes from Montréal | Issam Abdo Ahmad", "MTLRoadTrips : randonnées de groupe depuis Montréal | Issam Abdo Ahmad"), T("Join MTLRoadTrips for group hikes and road trips around Québec from Montréal. How to join, what the price covers, and an interactive packing list.", "Joignez-vous à MTLRoadTrips pour des randonnées de groupe et des escapades au Québec depuis Montréal. Comment participer, ce que couvre le prix et une liste de bagages interactive."), body, image="og-hiking", ld=ld)

def guidelines():
    P = lambda *x: "".join(f"<p>{i}</p>" for i in x)
    body = head(T("Group hike guidelines", "Consignes des randonnées de groupe"), T("Please read this before you reserve a spot on a MTLRoadTrips group hike. By reserving, you confirm that you have read it and accept it.", "Veuillez lire cette page avant de réserver une place à une randonnée de groupe MTLRoadTrips. En réservant, vous confirmez l’avoir lue et l’accepter.")) + '<div class="wrap">' + \
      sec(T("Reservation and payment","Réservation et paiement"), P(T("A spot is reserved once your Interac e-Transfer is received. Payment is required to reserve. The price is shown before you reserve.","Une place est réservée dès la réception de votre Virement Interac. Le paiement est requis pour réserver. Le prix est affiché avant la réservation."))) + \
      sec(T("What the price covers","Ce que couvre le prix"), P(T("Each hike has two prices, both shown before you reserve. The first is for people who ride with us from Montréal, and it covers organization, transportation and trail access. The second is for people who come in their own car, and it covers organization and trail access. If you come in your own car, you are responsible for your own trip, your passengers and arriving on time.","Chaque sortie a deux prix, affichés avant la réservation. Le premier s’adresse aux personnes qui font la route avec nous depuis Montréal et couvre l’organisation, le transport et l’accès aux sentiers. Le second s’adresse aux personnes qui viennent avec leur propre voiture et couvre l’organisation et l’accès aux sentiers. Si vous venez avec votre propre voiture, vous êtes responsable de votre trajet, de vos passagers et de votre ponctualité."))) + \
      sec(T("Cancellation","Annulation"), P(T("Please note that your ticket is nonrefundable, nonexchangeable and nontransferable, because the car and trail access are arranged in advance for the group. The one exception is when I cancel a hike because of weather or safety. In that case I will tell you as soon as possible and refund you in full.","Veuillez noter que votre billet n’est ni remboursable, ni échangeable, ni transférable, car la voiture et l’accès aux sentiers sont organisés à l’avance pour le groupe. La seule exception est lorsque j’annule une sortie en raison de la météo ou de la sécurité. Dans ce cas, je vous préviens dès que possible et je vous rembourse intégralement."))) + \
      sec(T("Participation at your own risk","Participation à vos propres risques"), P(T("Hiking involves real risks, including uneven terrain, changing weather, wildlife and injury. By joining, you confirm that you understand these risks and that you take part at your own risk. I organize the outing and share the driving, but I am not a certified guide.","La randonnée comporte de vrais risques, dont un terrain accidenté, une météo changeante, la faune et les blessures. En participant, vous confirmez que vous comprenez ces risques et que vous participez à vos propres risques. J’organise la sortie et je partage la conduite, mais je ne suis pas un guide certifié."))) + \
      sec(T("Health and fitness","Santé et condition physique"), P(T("Please join only if you are in good health and fit enough for the distance, elevation and difficulty listed for each hike. If you are unsure, ask me before you book. I am happy to assist.","Participez seulement si vous êtes en bonne santé et assez en forme pour la distance, le dénivelé et la difficulté indiqués pour chaque sortie. En cas de doute, écrivez-moi avant de réserver. Je vous aiderai avec plaisir."))) + \
      sec(T("What to bring","Quoi apporter"), P(T("<strong>Required on every hike:</strong> water and electrolytes, lunch and snacks, proper hiking footwear, layers for changing weather, a small backpack, a charged phone, a power bank, and a charging cable. <strong>In winter, also:</strong> winter boots, warm layers, thick gloves and a warm tuque.","<strong>Obligatoire à chaque sortie :</strong> eau et électrolytes, lunch et collations, bonnes chaussures de randonnée, plusieurs couches de vêtements, petit sac à dos, téléphone chargé, batterie externe et câble. <strong>En hiver, aussi :</strong> bottes d’hiver, couches chaudes, gants épais et tuque chaude."),
        T("<strong>Recommended, and needed on some hikes:</strong> a waterproof jacket, a cap, sunglasses, sunscreen, mosquito repellent, a headlamp for longer hikes, good quality crampons (microspikes) in winter, and a swimsuit with a towel and dry clothes when we expect a swimming spot. The details of each hike will say what applies.","<strong>Recommandé, et nécessaire pour certaines sorties :</strong> manteau imperméable, casquette, lunettes de soleil, crème solaire, chasse-moustiques, lampe frontale pour les longues sorties, crampons de bonne qualité (microspikes) en hiver, ainsi que maillot, serviette et vêtements secs lorsqu’une baignade est prévue. Les détails de chaque sortie préciseront ce qui s’applique."),
        f'<a href="{url("hiking")}#pack">{T("Use the interactive packing list","Utiliser la liste de bagages interactive")}</a>')) + \
      sec(T("On the day","Le jour même"), P(T("Please arrive on time at the meeting point and stay with the group. Delays of more than 5 to 10 minutes are not tolerated, and the group may leave without you. I may change the route or turn back if conditions become unsafe.","Arrivez à l’heure au point de rencontre et restez avec le groupe. Les retards de plus de 5 à 10 minutes ne sont pas tolérés, et le groupe pourrait partir sans vous. Je peux modifier l’itinéraire ou faire demi-tour si les conditions deviennent dangereuses."))) + \
      sec("Photos", P(T("I take photos and videos during the hikes. By reserving a spot, you agree that photos and videos in which you appear may be shared on the MTLRoadTrips pages (Instagram, Facebook, TikTok and WhatsApp), on Eventbrite and on this website. If you prefer not to appear, tell me before the hike and I will leave you out. You can also ask me at any time to remove a photo or video of you.","Je prends des photos et des vidéos pendant les randonnées. En réservant une place, vous acceptez que les photos et vidéos où vous apparaissez soient publiées sur les pages MTLRoadTrips (Instagram, Facebook, TikTok et WhatsApp), sur Eventbrite et sur ce site. Si vous préférez ne pas y figurer, dites-le-moi avant la randonnée et je vous en exclurai. Vous pouvez aussi me demander en tout temps de retirer une photo ou une vidéo de vous.")) + \
        f'<div class="actions"><a class="btn" href="{url("hiking")}">{T("Back to Hiking","Retour à Randonnée")}</a><a class="btn ghost" href="mailto:{EMAIL}?subject={T("Group%20hike%20question","Question%20sur%20une%20randonn%C3%A9e")}">{T("Ask a question","Poser une question")}</a></div>') + "</div>"
    return shell("hiking-guidelines", T("Group hike guidelines | MTLRoadTrips", "Consignes des randonnées de groupe | MTLRoadTrips"), T("Reservation, payment, cancellation and safety guidelines for MTLRoadTrips group hikes.", "Réservation, paiement, annulation et sécurité : les consignes des randonnées de groupe MTLRoadTrips."), body, image="og-hiking")

# ---------- CV ----------
def cv():
    row = lambda w, t, d="": f'<li><span class="t">{w}</span><div><h3>{t}</h3>{f"<p>{d}</p>" if d else ""}</div></li>'
    ul = lambda *r: '<ul class="rows when">' + "".join(r) + "</ul>"
    body = head("CV" if LANG == "en" else "CV", T("My experience, education and skills at a glance.", "Mon expérience, ma formation et mes compétences en un coup d’œil."),
        f'<div class="actions"><a class="btn" href="/assets/docs/cv.pdf">{T("Download full CV (PDF)","Télécharger le CV complet (PDF, en anglais)")}</a></div>') + '<div class="wrap">' + \
      sec(T("Experience","Expérience"), ul(
        row(T("May 2026 to present","Depuis mai 2026"), T("Acting Senior Director, Analytics and Strategic Integration","Directeur principal par intérim, Analytique et intégration stratégique"), T("CEDEC, Montréal. Leads applied economic research on labour markets, regional disparities and community economic development, and oversees research quality across staff and external partners.","CEDEC, Montréal. Dirige la recherche économique appliquée sur les marchés du travail, les disparités régionales et le développement économique communautaire, et veille à la qualité de la recherche du personnel et des partenaires externes.")),
        row(T("Nov 2025 to Apr 2026","Nov. 2025 à avr. 2026"), T("Economic Research Analyst","Analyste en recherche économique"), T("CEDEC, Montréal. Socioeconomic and labour market analysis, regional indicator databases, survey design and impact evaluation.","CEDEC, Montréal. Analyse socioéconomique et du marché du travail, bases d’indicateurs régionaux, conception d’enquêtes et évaluation d’impact.")),
        row(T("Nov 2022 to present","Depuis nov. 2022"), T("Freelance Economics and Finance Tutor","Tuteur indépendant en économie et en finance"), T("Superprof, Canada. Ranked first among more than 500 Canadian economics tutors.","Superprof, Canada. Classé premier parmi plus de 500 tuteurs canadiens en économie.")),
        row(T("Aug 2023 to May 2025","Août 2023 à mai 2025"), T("Business Strategy Intern","Stagiaire en stratégie d’entreprise"), T("Canadian General Food Inc. Cost benefit analysis, forecasting models and automated reporting in Python and Stata.","Canadian General Food Inc. Analyse coûts-avantages, modèles de prévision et rapports automatisés avec Python et Stata.")),
        row(T("Sep 2019 to Jun 2021","Sept. 2019 à juin 2021"), T("Research Assistant","Assistant de recherche"), T("Lebanese American University. Coauthored two peer reviewed publications and presented at international conferences.","Lebanese American University. Coauteur de deux publications évaluées par les pairs, avec présentations lors de conférences internationales.")),
        row(T("Jun 2017 to Jul 2017","Juin à juill. 2017"), T("Summer Intern","Stagiaire d’été"), T("BLOM Bank, Beirut.","BLOM Bank, Beyrouth.")))) + \
      sec(T("Education","Formation"), ul(
        row(T("2021 to 2024","2021 à 2024"), T("M.Sc. Applied Financial Economics","M. Sc., économie financière appliquée"), "HEC Montréal"),
        row(T("2019 to 2021","2019 à 2021"), T("M.A. Applied Economics","M.A., économie appliquée"), "Lebanese American University"),
        row(T("2015 to 2018","2015 à 2018"), T("B.Sc. Economics, with Distinction","B. Sc., économie, avec distinction"), "Lebanese American University"))) + \
      sec("Publications", f"<p>{T('Two peer reviewed articles, one book chapter and two theses, with plain language summaries.','Deux articles évalués par les pairs, un chapitre de livre et deux mémoires, avec des résumés en langage clair.')} <a href=\"{url('research')}\">{T('See my research','Voir mes recherches')}</a></p>") + \
      sec(T("Selected awards","Prix et bourses"), ul(
        row("2023", T("Business Strategy Internship Award","Bourse de stage en stratégie d’entreprise"), "Mitacs"),
        row("2021", T("Doctoral Fellowship","Bourse de doctorat"), "HEC Montréal"),
        row("2021", T("Young Researcher Award","Prix du jeune chercheur"), "Lebanese American University"),
        row("2019", T("Graduate Research Scholarship","Bourse de recherche aux cycles supérieurs"), "Lebanese American University"))) + \
      sec("Certifications", ul(
        row(T("Jan 2024","Janv. 2024"), '<span lang="en">Financial Analysis of Organizations</span>', "University of Illinois at Urbana-Champaign"),
        row(T("Jul 2023","Juill. 2023"), '<span lang="en">Python and Statistics for Financial Analysis</span>', "Hong Kong University of Science and Technology"),
        row(T("Apr 2021","Avr. 2021"), '<span lang="en">Applied Micro-Econometrics and Public Policy Evaluation</span>', "Economic Research Forum"))) + \
      sec(T("Skills","Compétences"), '<ul class="plain cols">' + "".join(f"<li>{s}</li>" for s in T(["Python", "Stata", "Excel", "Power BI", "Econometrics", "Machine learning", "Time series and forecasting", "Policy and program evaluation", "Cost benefit analysis"], ["Python", "Stata", "Excel", "Power BI", "Économétrie", "Apprentissage automatique", "Séries chronologiques et prévision", "Évaluation de politiques et de programmes", "Analyse coûts-avantages"])) + "</ul>") + \
      sec(T("Languages","Langues"), f"<p>{T('Arabic (native), English (fluent), French (B2, working towards C1).','Arabe (langue maternelle), anglais (courant), français (B2, en route vers C1).')}</p>") + "</div>"
    return shell("cv", "CV | Issam Abdo Ahmad", T("Experience, education, awards and skills of Issam Abdo Ahmad, applied economist in Montréal.", "Expérience, formation, prix et compétences d’Issam Abdo Ahmad, économiste appliqué à Montréal."), body, ld={"@context": "https://schema.org", **PERSON})

def notfound():
    return shell("404", "Page not found | Issam Abdo Ahmad", "Page not found.", head("You are off the trail", "That page does not exist, or it has moved. <span lang=\"fr\">Cette page n’existe pas ou a été déplacée.</span>", '<div class="actions"><a class="btn" href="/">Back to the homepage</a><a class="btn ghost" href="/fr/" lang="fr">Retour à l’accueil</a></div>'))

# ---------- write ----------
def nbsp(s):  # French spacing: no line break before : ; ? % $
    import re
    return re.sub(r"(?<=[\w)»>]) (?=[:;?!%$](?:[\s<\"]|$))", "\u00a0", s) if LANG == "fr" else s

def sitemap(out, pages):
    alt = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{url(p, l)}"/>' for l in ("en", "fr"))
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "".join(f"  <url><loc>{SITE}{url(p, l)}</loc>{alt(p)}</url>\n" for p in pages for l in ("en", "fr")) + "</urlset>\n")

def write(out, make):
    global LANG
    for LANG in ("en", "fr"):
        for p, f in make.items():
            u = url(p); dest = out / (u[1:] + ("index.html" if u.endswith("/") else ""))
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(nbsp(f()), encoding="utf-8")
    LANG = "en"
    (out / "404.html").write_text(notfound(), encoding="utf-8")

(ROOT / "assets/img/icon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#123c2e"/><circle cx="44" cy="20" r="9" fill="#f2b544"/><path d="M0 52L14 34L22 41L34 22L50 42L56 36L64 46V50a14 14 0 0 1-14 14H14A14 14 0 0 1 0 50Z" fill="#eaf4f0"/></svg>')
write(ROOT, dict(zip(PAGES, [home, research, teaching, hiking, guidelines, cv])))
sitemap(ROOT, [p for p in PAGES if not (MTL_LIVE and p.startswith("hiking"))])

# ---------- mtlroadtrips.ca ----------
SITE, OUT = MTL, ROOT.parent / "mtlroadtrips"
write(OUT, {"hiking": hiking, "hiking-guidelines": guidelines})
sitemap(OUT, ["hiking", "hiking-guidelines"])
for f in ["assets/style.css", "assets/site.js", "assets/img/mtlroadtrips-cover.webp", "assets/img/mtlroadtrips-logo.png", "assets/img/issam-hiking.webp", "assets/img/og-hiking.jpg", *(str(x.relative_to(ROOT)) for x in (ROOT / "assets/fonts").iterdir())]:
    (OUT / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(ROOT / f, OUT / f)
shutil.copy(ROOT / "_src/mtl-icon-180.png", OUT / "assets/img/icon-180.png")
(OUT / "CNAME").write_text("mtlroadtrips.ca\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {MTL}/sitemap.xml\n")
(OUT / "README.md").write_text("# mtlroadtrips.ca\n\nThese files are generated. Edit the text in the `issamabdoahmad.github.io` repository (`_src/build.py`), run it, then push both repositories.\n")
print("built both sites")
