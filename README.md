# Kenzi Beauté

Site statique (HTML, CSS, un petit fichier JS) de l'institut Kenzi Beauté à Hœnheim.

## Mise en ligne
Envoyer **le contenu** du dossier `www/` (fichier caché `.htaccess` compris) dans le dossier `www/` de l'hébergement OVH.

## Modifier le site
- Textes, tarifs, horaires, avis : `source/contenu.py`
- Structure des pages : `source/build.py`
- Styles : `www/assets/css/style.css`

Puis régénérer les pages (Python 3.8+, aucune dépendance) :

    python3 source/build.py

Les fichiers HTML de `www/` sont générés : une modification faite directement dedans est perdue à la régénération.

## Prévisualiser

    python3 -m http.server 8080 --directory www

Réservation, paiement et cartes cadeaux passent par Kalendes. Les tarifs ont été relevés sur Kalendes le 23/12/2026 et ne se mettent pas à jour tout seuls.
