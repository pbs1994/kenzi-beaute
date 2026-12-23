#!/usr/bin/env python3
"""Génère les pages HTML statiques dans www/. Aucune dépendance : python3 source/build.py"""
import json
import re
from datetime import date
from pathlib import Path

from contenu import *

ICI = Path(__file__).parent
WWW = ICI.parent / "www"
TEL = '<a href="tel:+33627281478">06 27 28 14 78</a>'
MAIL = '<a href="mailto:contactkenzibeaute@gmail.com">contactkenzibeaute@gmail.com</a>'
EXT = 'target="_blank" rel="noopener"'
PAGES = {
    "tarifs": "reservation-institut-de-beaute-hoenheim",
    "cadeau": "carte-cadeau-institut-de-beaute-hoenheim",
    "contact": "contact",
    "cgu": "conditions-generales-dutilisation",
    "cgv": "conditions-generales-de-vente",
    "confidentialite": "politique-de-confidentialite",
    **{s["cle"]: s["slug"] for s in SOINS},
}
sitemap = []


def img(base, nom, alt=""):
    """Photo au format arche (3 x 4,1)."""
    return f'<img src="{base}assets/img/{nom}.webp" width="1120" height="1531" alt="{alt}" loading="lazy">'


def large(base, nom, alt="", prioritaire=False):
    """Photo pleine largeur, avec un recadrage vertical dédié aux téléphones."""
    mode = 'fetchpriority="high"' if prioritaire else 'loading="lazy"'
    return (f'<picture><source media="(max-width:820px) and (orientation:portrait)" srcset="{base}assets/img/{nom}-mobile.webp">'
            f'<img src="{base}assets/img/{nom}.webp" width="2400" height="1488" alt="{alt}" {mode}></picture>')


def reserver(texte="Prendre rendez-vous", classe=""):
    return f'<a class="bouton {classe}" href="{RESERVER}" {EXT}>{texte}</a>'


def arche(contenu):
    return f'<div class="arche">{contenu}</div>'


def faq(titre, questions, classe=""):
    items = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div>{r}</div></details>' for i, (q, r) in enumerate(questions))
    return f'<section class="section {classe}"><div class="in faq"><h2>{titre}</h2><div>{items}</div></div></section>'


def tarifs(cle):
    html = ""
    for titre, lignes in TARIFS[cle]:
        html += f"<h3>{titre}</h3>" if titre else ""
        html += '<dl class="tarifs">'
        for nom, detail, prix in lignes:
            dd = f"<dd>{prix}</dd>" if prix else f'<dd class="a-voir"><a href="{RESERVER}" {EXT}>Voir le tarif</a></dd>'
            html += f"<div><dt>{nom}{f'<span>{detail}</span>' if detail else ''}</dt>{dd}</div>"
        html += "</dl>"
    return html


def horaires():
    return '<div class="horaires">' + "".join(f"<div><span>{h[0]}</span><span>{h[1]}</span></div>" for h in HORAIRES) + "</div>"


def grille(base, soins):
    cartes = ""
    for s in soins:
        nom, _ = s["image"]
        cartes += (f'<a class="soin" href="{base}{s["slug"]}/"><div class="vue">{img(base, nom)}</div>'
                   f'<h3>{s["nom"]}</h3><p>{s["court"]}</p><p class="prix">{s["des"]}</p></a>')
    return f'<div class="soins">{cartes}</div>'


def appel(base, titre="Accordez-vous une pause", texte="Choisissez votre soin et votre créneau en ligne, ou appelez l’institut."):
    return f"""<section class="section fonce"><div class="in tete milieu" style="margin-bottom:0">
<h2>{titre}</h2><p>{texte}</p>
<div class="boutons">{reserver(classe="clair")}<a class="bouton contour" href="tel:+33627281478">06 27 28 14 78</a></div></div></section>"""


def donnees():
    return json.dumps({
        "@context": "https://schema.org", "@type": "BeautySalon", "name": "Kenzi Beauté", "url": SITE + "/",
        "image": SITE + "/assets/img/partage.jpg", "telephone": "+33627281478", "email": "contactkenzibeaute@gmail.com",
        "address": {"@type": "PostalAddress", "streetAddress": "34 rue du Lion", "postalCode": "67800",
                    "addressLocality": "Hœnheim", "addressCountry": "FR"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "https://schema.org/" + j, "opens": h[3], "closes": h[4]}
            for h, j in zip([h for h in HORAIRES if h[2]], ["Monday", "Tuesday", "Thursday", "Friday", "Saturday"])],
        "sameAs": [FACEBOOK, INSTAGRAM],
    }, ensure_ascii=False)


def typo(html):
    """Espaces insécables françaises, hors balises et données structurées."""
    morceaux = re.split(r"(<script.*?</script>|<[^>]+>)", html, flags=re.S)
    for i in range(0, len(morceaux), 2):
        t = re.sub(r" ([?!:;»€%])", "\u00a0\\1", morceaux[i])
        t = t.replace("« ", "«\u00a0").replace("™ ", "™\u00a0")
        morceaux[i] = re.sub(r"(\d) (min|mm|h|séances|semaines|mois|heures|ans)\b", "\\1\u00a0\\2", t)
    return "".join(morceaux)


def page(cle, titre, desc, contenu, hero=True, index=True, extra=""):
    slug = PAGES.get(cle, "")
    base = "/" if cle == "404" else ("../" if slug else "./")
    canon = f"{SITE}/{slug + '/' if slug else ''}"

    def lien(c, texte, classe=""):
        actif = ' aria-current="page"' if c == cle else ""
        cl = f' class="{classe}"' if classe else ""
        return f'<a href="{base}{PAGES.get(c, "") + "/" if c in PAGES else ""}"{cl}{actif}>{texte}</a>'

    sous = "".join(f"<li>{lien(s['cle'], s['menu'])}</li>" for s in SOINS)
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
{f'<link rel="canonical" href="{canon}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Kenzi Beauté">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/partage.jpg">
<meta name="theme-color" content="#3e2723">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/cormorant-garamond.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/style.css">
{extra}
</head>
<body{'' if hero else ' class="sans-hero"'}>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="entete"><div class="entete-in">
<a class="logo" href="{base}"><img src="{base}assets/img/logo.svg" width="128" height="94" alt="Kenzi Beauté, accueil"></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Menu principal"><ul>
<li>{lien("accueil", "Accueil")}</li>
<li class="deroule"><a href="{base}#soins">Les soins</a><ul class="sous-menu">{sous}</ul></li>
<li>{lien("cadeau", "Carte cadeau")}</li>
<li>{lien("contact", "Contact")}</li>
<li>{lien("tarifs", "Tarifs", "bouton contour")}</li>
<li>{reserver("Réserver", "or")}</li>
</ul></nav>
</div></header>
<main id="contenu">
{contenu(base)}
</main>
<footer class="pied">
<div class="in pied-in">
<div><img src="{base}assets/img/logo.svg" width="190" height="140" alt="" loading="lazy"></div>
<ul><li>34 rue du Lion</li><li>67800 Hœnheim</li><li>{TEL}</li><li>{MAIL}</li>
<li style="margin-top:1rem"><a href="{INSTAGRAM}" {EXT}>Instagram</a></li><li><a href="{FACEBOOK}" {EXT}>Facebook</a></li></ul>
<ul>{sous}</ul>
<div class="boutons">{reserver("Réserver", "clair")}{lien("tarifs", "Voir les tarifs", "bouton contour")}{lien("cadeau", "Carte cadeau", "bouton contour")}</div>
</div>
<div class="in pied-bas"><p>© {date.today().year} Kenzi Beauté</p>{lien("cgu", "Mentions légales et CGU")}{lien("cgv", "CGV")}{lien("confidentialite", "Confidentialité")}</div>
</footer>
<a class="whatsapp" href="{WHATSAPP}" {EXT}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.300-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.200 8.200 0 1 1 12 20.200Zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.200-.3.200-.5.100a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.200-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.100-.7.300-.8.900-1 2.100-.3 3.500a9.600 9.600 0 0 0 4 4c1.900.9 2.600.8 3.300.7.6-.1 1.500-.6 1.700-1.200.2-.6.2-1.100.1-1.200 0-.1-.2-.2-.5-.300Z"/></svg><span>Écrire sur WhatsApp</span></a>
<script src="{base}assets/js/site.js" defer></script>
</body>
</html>
"""
    cible = WWW / "404.html" if cle == "404" else WWW / slug / "index.html"
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text(typo(html), encoding="utf-8")
    if index:
        sitemap.append(canon)


def hero(base, image, etiquette, h1, texte, boutons, classe="page"):
    et = f'<span class="etiquette">{etiquette}</span>' if etiquette else ""
    return f"""<section class="hero {classe}">{large(base, image, prioritaire=True)}
<div class="hero-in">{et}<h1>{h1}</h1><p>{texte}</p><div class="boutons">{boutons}</div></div></section>"""


# ---------------------------------------------------------------- Accueil
def accueil(b):
    phrase = "Offrez une carte cadeau Kenzi Beauté : montant libre, envoyée par e-mail, valable 6 mois"
    avis = "".join(f'<figure class="carte"><blockquote>{t}</blockquote><figcaption><small>{a}</small></figcaption></figure>' for t, a in AVIS_CLIENTES)
    liens = {s["cle"]: f"{b}{s['slug']}/" for s in SOINS}
    questions = [(q, re.sub(r"\{(\w+)\}", lambda m: liens[m[1]], r)) for q, r in FAQ_ACCUEIL]
    return f"""
{hero(b, "hero-accueil", "Institut de beauté à Hœnheim, près de Strasbourg", "Un univers dédié<br>à votre bien-être",
      "Un écrin doux et intime pour s’accorder une pause et prendre soin de soi.",
      reserver(classe="clair") + '<a class="bouton contour" href="#soins">Découvrir les soins</a>', "")}
<a class="bandeau" href="{b}{PAGES['cadeau']}/"><span>{phrase}</span><span aria-hidden="true">{phrase}</span><span aria-hidden="true">{phrase}</span></a>

<section class="section" id="soins"><div class="in">
<div class="tete milieu"><h2>Les soins</h2><p>Visage, corps et regard : six savoir-faire, toujours adaptés à vos besoins et à votre rythme.</p></div>
{grille(b, SOINS)}
</div></section>

<section class="section fonce"><div class="in duo">
<div class="texte"><h2>Bienvenue chez Kenzi Beauté</h2>
<p class="accroche">Un institut cocooning dédié à la beauté et au bien-être, à Hœnheim.</p>
<p>Dans un univers doux, intime et chaleureux, chaque soin est pensé comme une véritable parenthèse pour prendre soin de soi et se reconnecter à son bien-être.</p>
<p>Entre les mains expertes de Kenzi, découvrez une approche holistique et sur mesure. Chaque prestation est réalisée avec attention, dans le respect de vos besoins et de votre rythme.</p>
<figure class="portrait"><img src="{b}assets/img/kenzi.webp" width="400" height="547" alt="Portrait de Kenzi" loading="lazy"><figcaption>Kenzi<span>Plus de 10 ans de savoir-faire</span></figcaption></figure>
{reserver(classe="clair")}</div>
{arche(img(b, "institut", "La cabine de soin de l’institut Kenzi Beauté"))}
</div></section>

<figure class="panorama">{large(b, "nenuphar", "Fleur de nénuphar au coucher du soleil")}</figure>

<section class="section"><div class="in">
<div class="tete"><h2>Offrez-vous un moment de glow et de détente</h2></div>
<ul class="atouts">
<li><h3>Plus de 10 ans de savoir-faire</h3><p>Et autant de passion pour le geste juste.</p></li>
<li><h3>Techniques expertes</h3><p>Kobido, drainage brésilien, madérothérapie, sugaring.</p></li>
<li><h3>Soins personnalisés</h3><p>Chaque séance s’adapte à votre corps et à votre envie du jour.</p></li>
</ul></div></section>

<section class="section fonce"><div class="in">
<div class="tete milieu"><h2>Ce que disent les clientes</h2><p>Note de 5,0 sur 5 pour 38 avis publiés sur <a href="{AVIS}" {EXT}>Kalendes</a>.</p></div>
<div class="cartes">{avis}</div></div></section>

<section class="section"><div class="in duo inverse">
<div class="texte"><h2>Offrir une parenthèse</h2>
<p>Bien plus qu’un massage : un véritable voyage sensoriel, un moment de bien-être et de reconnexion avec soi-même.</p>
<p>La carte cadeau est envoyée par e-mail. Elle s’imprime ou s’offre directement.</p>
<a class="bouton" href="{b}{PAGES['cadeau']}/">Découvrir la carte cadeau</a></div>
<div class="carte-kdo"><img src="{b}assets/img/logo.svg" width="320" height="236" alt="Carte cadeau Kenzi Beauté" loading="lazy"></div>
</div></section>

<section class="section fonce"><div class="in duo">
<div class="texte"><h2>Venir à l’institut</h2>
<p class="accroche">34 rue du Lion<br>67800 Hœnheim</p>
<p>L’institut reçoit uniquement sur rendez-vous. Pour toute question : {TEL} ou {MAIL}.</p>
<div class="boutons"><a class="bouton clair" href="{PLAN}" {EXT}>Voir l’itinéraire</a><a class="bouton contour" href="{b}contact/">Nous contacter</a></div></div>
<div>{horaires()}</div>
</div></section>
{faq("Les questions fréquentes", questions)}"""


page("accueil", "Institut de beauté à Hœnheim | Kenzi Beauté",
     "Kenzi Beauté, institut de beauté à Hœnheim près de Strasbourg : Kobido, drainage lymphatique, madérothérapie, massages, épilation orientale et beauté du regard.",
     accueil, extra=f'<script type="application/ld+json">{donnees()}</script>')


# ---------------------------------------------------------------- Pages de soins
def soin(s):
    def rendu(b):
        classe = "atouts paires" if len(s["bienfaits"]) % 2 == 0 else "atouts"
        if isinstance(s["bienfaits"][0], tuple):
            bienfaits = f'<ul class="{classe}">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in s["bienfaits"]) + "</ul>"
        else:
            bienfaits = f'<ul class="{classe}">' + "".join(f"<li><h3>{t}</h3></li>" for t in s["bienfaits"]) + "</ul>"
        liste = ""
        if "liste" in s:
            lignes = "".join(f"<li>{x}</li>" for x in s["liste"])
            liste = f'<section class="section" style="padding-top:0"><div class="in faq"><h2>{s["liste_titre"]}</h2><ul class="liste">{lignes}</ul></div></section>'
        i = SOINS.index(s)
        autres = [SOINS[(i + k) % len(SOINS)] for k in (1, 2, 3)]
        nom, alt = s["image"]
        return f"""
{hero(b, s["hero"], "", s["nom"], s["chapo"], reserver(classe="clair") + '<a class="bouton contour" href="#tarifs">Voir les tarifs</a>')}
<section class="section"><div class="in duo">
<div class="texte"><h2>{s["h2"]}</h2>{"".join(f"<p>{p}</p>" for p in s["texte"])}<p class="accroche">{s["accroche"]}</p></div>
{arche(img(b, nom, alt))}
</div></section>
{liste}
<section class="section fonce"><div class="in"><div class="tete"><h2>{s["bienfaits_titre"]}</h2></div>{bienfaits}</div></section>
<section class="section" id="tarifs"><div class="in groupe">
<div class="texte"><h2>{s["tarifs_titre"]}</h2><p>Les créneaux disponibles s’affichent en ligne, soin par soin.</p>{reserver()}</div>
<div>{tarifs(s["cle"])}</div></div></section>
{faq(s.get("faq_titre", "Avant votre séance"), s["faq"], "fonce")}
<section class="section"><div class="in"><div class="tete milieu"><h2>À découvrir aussi</h2></div>{grille(b, autres)}</div></section>
{appel(b)}"""
    return rendu


for s in SOINS:
    page(s["cle"], s["titre"], s["desc"], soin(s))


# ---------------------------------------------------------------- Tarifs et réservation
def page_tarifs(b):
    noms = [(s["cle"], s["nom"] if s["cle"] != "visage" else "Soins du visage", s["slug"], s["court"]) for s in SOINS]
    noms.append(("mains", "Mains et pieds", None, "Manucure, beauté des pieds et vernis semi-permanent."))
    sommaire = "".join(f'<a class="etiquette" href="#{c}">{n}</a>' for c, n, _, _ in noms)
    groupes = ""
    for c, n, slug, court in noms:
        lien = f'<a href="{b}{slug}/">En savoir plus sur ce soin</a>' if slug else ""
        groupes += f'<div class="groupe" id="{c}"><div class="texte"><h2>{n}</h2><p>{court}</p>{lien}</div><div>{tarifs(c)}</div></div>'
    return f"""
{hero(b, "hero-tarifs", "", "Tarifs et réservation", "Vivez l’expérience du sur-mesure. Choisissez votre soin, puis votre créneau en ligne.",
      reserver("Réserver en ligne", "clair") + '<a class="bouton contour" href="tel:+33627281478">06 27 28 14 78</a>')}
<section class="section"><div class="in"><nav class="sommaire" aria-label="Catégories de soins">{sommaire}</nav>{groupes}</div></section>
{appel(b, "Un soin vous fait envie ?")}"""


page("tarifs", "Tarifs et réservation, institut de beauté Hœnheim | Kenzi Beauté",
     "Tous les tarifs de l’institut Kenzi Beauté à Hœnheim : visage, massages, drainage, madérothérapie, épilation orientale, cils. Réservez votre créneau en ligne.", page_tarifs)


# ---------------------------------------------------------------- Carte cadeau
def cadeau(b):
    acheter = f'<a class="bouton %s" href="{OFFRIR}" {EXT}>Personnaliser ma carte cadeau</a>'
    return f"""
{hero(b, "hero-cadeau", "", "La carte cadeau", "Une attention délicate pour offrir une parenthèse de bien-être, en toute occasion.", acheter % "clair")}
<section class="section"><div class="in duo">
<div class="texte"><h2>Bien plus qu’un massage</h2><p>C’est un véritable voyage sensoriel, un moment de bien-être et de reconnexion avec soi-même.</p>
<p>Choisissez le montant ou le soin, puis réglez en ligne en toute sécurité. La carte est envoyée par e-mail : elle s’imprime ou s’offre directement.</p>
<p class="accroche">Kobido, massage relaxant, rituels visage et corps, drainage lymphatique ou beauté du regard : à offrir selon ses envies.</p>
{acheter % ""}</div>
<div class="carte-kdo"><img src="{b}assets/img/logo.svg" width="320" height="236" alt="Carte cadeau Kenzi Beauté" loading="lazy"></div></div></section>
<section class="section fonce"><div class="in"><ul class="atouts">
<li><h3>Flexible</h3><p>La personne qui la reçoit prend rendez-vous à sa convenance.</p></li>
<li><h3>Échangeable</h3><p>Le soin offert peut être échangé contre un autre, au gré de ses envies.</p></li>
<li><h3>Valable 6 mois</h3><p>À compter de la date d’achat.</p></li></ul></div></section>
<section class="section"><div class="in"><div class="tete milieu"><h2>Les soins à offrir</h2></div>{grille(b, [SOINS[0], SOINS[5], SOINS[1]])}</div></section>"""


page("cadeau", "Carte cadeau institut de beauté à Hœnheim | Kenzi Beauté",
     "Offrez une carte cadeau Kenzi Beauté : massages, soins du visage et prestations beauté à Hœnheim, près de Strasbourg. Envoi par e-mail, valable 6 mois.", cadeau)


# ---------------------------------------------------------------- Contact
def contact(b):
    options = "".join(f"<option>{s['nom']}</option>" for s in SOINS)
    return f"""
{hero(b, "hero-contact", "", "Contact", "Pour réserver un soin, prenez rendez-vous en ligne ou par téléphone.",
      reserver(classe="clair") + '<a class="bouton contour" href="tel:+33627281478">06 27 28 14 78</a>')}
<section class="section"><div class="in duo" style="align-items:start">
<div class="texte"><h2>Écrire à l’institut</h2><p>Précisez la prestation souhaitée. Votre message s’ouvre dans WhatsApp ou dans votre messagerie, prêt à être envoyé.</p>
<p>{TEL}<br>{MAIL}</p></div>
<div class="carte"><form class="formulaire">
<label>Votre nom<input name="nom" autocomplete="name" required></label>
<label>Prestation<select name="soin"><option>Renseignement général</option>{options}<option>Mains et pieds</option><option>Carte cadeau</option></select></label>
<label>Votre message<textarea name="message" required></textarea></label>
<div class="boutons"><button class="bouton" name="canal" value="whatsapp">Continuer sur WhatsApp</button><button class="bouton contour" name="canal" value="email">Continuer par e-mail</button></div>
</form><noscript><p>Écrivez-nous directement à {MAIL}.</p></noscript></div></div></section>
<section class="section fonce"><div class="in duo">
<div class="texte"><h2>Venir à l’institut</h2><p class="accroche">34 rue du Lion<br>67800 Hœnheim</p><p>L’institut reçoit uniquement sur rendez-vous.</p>
<a class="bouton clair" href="{PLAN}" {EXT}>Voir l’itinéraire</a></div><div>{horaires()}</div></div></section>"""


page("contact", "Contact et horaires, institut de beauté à Hœnheim | Kenzi Beauté",
     "Contactez Kenzi Beauté, votre institut de beauté au 34 rue du Lion à Hœnheim : téléphone, WhatsApp, e-mail, horaires et itinéraire.", contact)


# ---------------------------------------------------------------- Pages légales, 404
def legal(fichier, h1, suite=""):
    texte = (ICI / fichier).read_text(encoding="utf-8")
    return lambda b: f'<article class="section legal"><h1>{h1}</h1>{texte}{suite.replace("%b", b)}</article>'


page("cgu", "Mentions légales et conditions générales d’utilisation | Kenzi Beauté", "Mentions légales et conditions générales d’utilisation du site Kenzi Beauté.",
     legal("cgu.html", "Conditions générales d’utilisation"), hero=False)
page("cgv", "Conditions générales de vente | Kenzi Beauté", "Conditions générales de vente de l’institut Kenzi Beauté à Hœnheim.",
     legal("cgv.html", "Conditions générales de vente", '<p style="margin-top:3rem"><a class="bouton" href="%bassets/cgv-kenzi-beaute.pdf">Télécharger les CGV en PDF</a></p>'), hero=False)
page("confidentialite", "Politique de confidentialité | Kenzi Beauté", "Comment Kenzi Beauté collecte, utilise et protège vos données personnelles.",
     legal("confidentialite.html", "Politique de confidentialité"), hero=False)
page("404", "Page introuvable | Kenzi Beauté", "Cette page n’existe pas ou plus.",
     lambda b: f'<section class="section legal"><h1>Cette page n’existe plus</h1><p>Elle a peut-être changé d’adresse. Retrouvez tous les soins depuis l’accueil.</p><div class="boutons" style="margin-top:2.5rem"><a class="bouton" href="{b}">Revenir à l’accueil</a></div></section>',
     hero=False, index=False)

(WWW / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{u}</loc></url>\n" for u in sitemap) + "</urlset>\n")
(WWW / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"{len(sitemap) + 1} pages générées dans {WWW}")
