# Tout le contenu éditorial du site. Après modification : python3 source/build.py
SITE = "https://www.kenzibeaute.com"
RESERVER = "https://www.kalendes.com/site/kenzi-beaute/booking"
OFFRIR = "https://www.kalendes.com/site/kenzi-beaute/gift"
AVIS = "https://kenzi-beaute.kalendes.com/"
WHATSAPP = "https://wa.me/33627281478?text=Bonjour%2C%20je%20vous%20contacte%20depuis%20le%20site%20Kenzi%20Beaut%C3%A9.%20Je%20souhaiterais%20avoir%20un%20renseignement%20concernant%20vos%20prestations."
PLAN = "https://www.google.com/maps/search/?api=1&query=Kenzi+Beaut%C3%A9+34+rue+du+Lion+67800+Hoenheim"
FACEBOOK = "https://www.facebook.com/share/1BP7vbrCQB/"
INSTAGRAM = "https://www.instagram.com/kenzibeaute"

HORAIRES = [
    ("Lundi", "9h – 19h", "Mo", "09:00", "19:00"),
    ("Mardi", "8h – 17h", "Tu", "08:00", "17:00"),
    ("Mercredi", "Fermé", None, None, None),
    ("Jeudi", "9h – 18h30", "Th", "09:00", "18:30"),
    ("Vendredi", "9h – 18h", "Fr", "09:00", "18:00"),
    ("Samedi", "8h – 13h", "Sa", "08:00", "13:00"),
]

# Avis publiés sur la page Kalendes de l'institut
AVIS_CLIENTES = [
    ("Soin en profondeur et précision du geste, dans une ambiance sereine. Un moment rien que pour soi. Merci pour votre professionnalisme.", "Tanya, juillet 2026"),
    ("Cela fait plus de 10 ans que je vais chez elle. Elle est toujours au top, toujours à l’écoute de ses clientes. Une très belle personne.", "Cliente, décembre 2026"),
    ("Très bonnes prestations avec une personne très agréable et sympathique. Enfin super !", "Cliente, septembre 2026"),
]

CONTRE_INDICATIONS = (
    "Existe-t-il des contre-indications médicales ?",
    "<p>Votre santé est une priorité absolue. Pour toute pathologie diagnostiquée avant le soin, demandez un avis médical écrit à votre médecin. Je vous invite à en discuter ensemble par téléphone ou par écrit dès nos premiers échanges.</p>"
    "<p>Si vous ressentez des symptômes grippaux ou si vous avez une infection, il conviendra également de reporter le soin.</p>",
)

# Tarifs relevés sur l'espace de réservation Kalendes le 23/12/2026.
# (prestation, durée ou précision, prix). Prix None = à consulter en ligne.
TARIFS = {
    "visage": [("", [
        ("Kobido", "60 min", "80 €"),
        ("Drainage brésilien visage", "40 min", "70 €"),
        ("Hydra face", "60 min", "75 €"),
        ("Coup d’éclat", "35 min", "45 €"),
        ("Soin visage sur mesure", "60 min", None),
    ])],
    "drainage": [("", [
        ("Drainage lymphatique jambes légères", "45 min", "70 €"),
        ("Drainage lymphatique corps", "70 min", "120 €"),
        ("Cure de 5 séances de drainage", "", "550 €"),
    ])],
    "madero": [("Séances", [
        ("Madérothérapie", "25 min", "39 €"),
        ("Haut du corps", "55 min", "70 €"),
        ("Bas du corps", "55 min", "70 €"),
        ("Bas du corps et ventre", "85 min", "99 €"),
    ]), ("Cures de 6 séances", [
        ("Ventre", "", "290 €"),
        ("Bas du corps", "", None),
        ("Bas du corps et ventre", "Réservation par téléphone", "570 €"),
    ])],
    "regard": [("Cils", [
        ("Rehaussement de cils YUMI™ Lashes", "60 min", "70 €"),
        ("Rehaussement classique, teinture et Botoxlash", "60 min", "50 €"),
        ("Teinture des cils", "25 min", "15 €"),
    ]), ("Sourcils", [
        ("Restructuration de sourcils", "30 min", "15 €"),
        ("Teinture sourcils", "15 min", "12 €"),
        ("Épilation sourcils et teinture Urban Color", "25 min", "19 €"),
    ])],
    "epilation": [("Visage", [
        ("Sourcils", "15 min", "10 €"),
        ("Une zone : lèvre, menton, joues ou cou", "10 min", "10 €"),
        ("Forfait visage", "20 min", "25 €"),
    ]), ("Corps", [
        ("Aisselles", "15 min", "15 €"),
        ("Bras", "25 min", "25 €"),
        ("Demi-jambes", "20 min", "25 €"),
        ("Cuisses", "30 min", "25 €"),
        ("Jambes entières", "50 min", "35 €"),
        ("Maillot simple", "15 min", "17 €"),
        ("Maillot échancré", "25 min", "22 €"),
        ("Maillot brésilien", "25 min", "25 €"),
        ("Maillot intégral", "30 min", "29 €"),
    ]), ("Forfaits avec aisselles", [
        ("Demi-jambes et maillot simple", "45 min", "54 €"),
        ("Demi-jambes et maillot échancré", "55 min", "56 €"),
        ("Demi-jambes et maillot intégral ou semi-intégral", "75 min", "62 €"),
        ("Jambes complètes et maillot simple", "75 min", "65 €"),
        ("Jambes complètes et maillot échancré", "80 min", "67 €"),
        ("Jambes complètes et maillot intégral", "90 min", "69 €"),
    ])],
    "massage": [("", [
        ("Massage relaxant du dos", "30 min", "35 €"),
        ("Massage sur mesure", "60 min", "65 €"),
        ("Massage signature", "90 min", "90 €"),
        ("Massage crânien", "30 min", "45 €"),
        ("Réflexologie plantaire", "45 min", "60 €"),
    ])],
    "mains": [("", [
        ("Beauté des mains", "40 min", "35 €"),
        ("Beauté des pieds", "45 min", "37 €"),
        ("Pose de vernis semi-permanent pieds", "40 min", "35 €"),
        ("Dépose et pose de vernis semi-permanent", "70 min", "38 €"),
        ("Dépose de vernis semi-permanent et soin", "30 min", "25 €"),
        ("Soin Calluspeeling anti-callosités", "35 min", "35 €"),
        ("Jolis pieds : Calluspeeling et vernis semi-permanent", "60 min", "65 €"),
    ])],
}

SOINS = [
    dict(
        cle="visage", slug="soins-visage", nom="Le Kobido", menu="Le Kobido",
        titre="Kobido à Hœnheim, massage facial japonais | Kenzi Beauté",
        desc="Massage Kobido à Hœnheim, près de Strasbourg : un massage facial japonais aux gestes liftants pour l’éclat du teint, la détente des traits et l’ovale du visage.",
        court="Le massage facial japonais aux gestes liftants.", des="80 € les 60 min",
        hero=("soin-visage", "40% 60%"), image=("kobido", "62% 50%", "Massage du visage et du décolleté"),
        chapo="Un massage facial japonais d’exception, aux gestes liftants et personnalisés.",
        h2="Une gestuelle rythmée et précise",
        texte=[
            "La méthode LB Facialiste stimule la circulation, favorise la production de collagène, repulpe la peau, redessine l’ovale du visage et procure une profonde détente.",
            "Plus rythmé et plus précis qu’un massage relaxant classique, le Kobido s’inscrit dans l’univers du massage du visage avec sa propre gestuelle, son rythme et son intention. Il s’adapte à votre peau, à votre sensibilité, à vos tensions et à l’objectif de la séance.",
        ],
        accroche="Un effet anti-âge naturel, sans geste invasif.",
        bienfaits_titre="Ce que le Kobido apporte au visage",
        bienfaits=[
            ("Réveiller l’éclat du teint", "La gestuelle rythmée aide à redonner fraîcheur et lumière au visage. La détente des tempes, du front et du contour des yeux donne un regard plus reposé."),
            ("Tonifier naturellement", "Les manœuvres accompagnent la tonicité naturelle du visage, notamment lorsque les traits semblent relâchés ou fatigués."),
            ("Détendre les traits", "Le Kobido aide à relâcher les tensions qui donnent au visage une expression fermée, marquée ou crispée."),
            ("Travailler l’ovale", "Selon les gestes utilisés, le bas du visage, la mâchoire et les contours sont travaillés avec précision."),
        ],
        tarifs_titre="Les soins du visage", faq=[CONTRE_INDICATIONS],
    ),
    dict(
        cle="drainage", slug="drainage-lymphatique-hoenheim", nom="Drainage lymphatique", menu="Drainage lymphatique",
        titre="Drainage lymphatique brésilien à Hœnheim | Kenzi Beauté",
        desc="Drainage lymphatique brésilien à Hœnheim chez Kenzi Beauté : un massage doux, lent et rythmé pour retrouver une agréable sensation de légèreté.",
        court="La méthode brésilienne, douce, lente et rythmée.", des="Dès 70 €",
        hero=("drainage-lymphatique", "50% 62%"), image=("drainage-lymphatique", "46% 50%", "Drainage lymphatique des jambes"),
        chapo="Un moment de légèreté et de bien-être.",
        h2="Des mouvements précis, lents et rythmés",
        texte=[
            "Le drainage lymphatique brésilien est un massage doux, réalisé sur différentes zones du corps.",
            "Chez Kenzi Beauté, la séance est menée avec une attention particulière portée au confort et aux sensations de chaque personne.",
        ],
        accroche="Prendre soin de son corps, ralentir et retrouver une agréable sensation de légèreté.",
        liste_titre="Une séance appréciée lorsque l’on ressent",
        liste=["une sensation de jambes lourdes", "des gonflements ou une sensation de rétention", "le besoin de légèreté", "des tensions liées au quotidien"],
        bienfaits_titre="Les bienfaits du drainage",
        bienfaits=["Favorise la circulation lymphatique", "Aide à réduire les œdèmes", "Soulage la sensation de jambes lourdes", "Stimule la circulation sanguine"],
        tarifs_titre="Séances et cure", faq=[CONTRE_INDICATIONS],
    ),
    dict(
        cle="madero", slug="maderotherapie-hoenheim", nom="Madérothérapie", menu="Madérothérapie",
        titre="Madérothérapie à Hœnheim | Kenzi Beauté",
        desc="Madérothérapie à Hœnheim chez Kenzi Beauté : un massage aux outils en bois, inspiré du savoir-faire colombien, pour prendre soin de la silhouette.",
        court="Le massage colombien aux outils en bois.", des="Dès 39 €",
        hero=("maderotherapie", "50% 62%"), image=("maderotherapie-jambes", "50% 50%", "Rouleau en bois de madérothérapie sur les jambes"),
        chapo="Un soin tonique et enveloppant, aux outils en bois.",
        h2="Un savoir-faire venu de Colombie",
        texte=[
            "La madérothérapie est une technique de massage réalisée à l’aide d’outils en bois, spécialement conçus pour stimuler les tissus en profondeur et favoriser la circulation.",
            "Elle est pensée pour prendre soin de la silhouette et retrouver une agréable sensation de légèreté.",
        ],
        accroche="Idéale en complément ou en alternance avec une cure de drainage lymphatique.",
        liste_titre="À qui s’adresse ce soin ?",
        liste=["Aux personnes qui souhaitent sculpter leur corps de manière naturelle", "À celles qui souffrent de rétention d’eau et de jambes lourdes", "Pour atténuer la cellulite incrustée : cuisses, fesses, ventre ou bras", "Pour accompagner une démarche de bien-être ou de tonification globale"],
        bienfaits_titre="Ses bienfaits",
        bienfaits=["Réduit la cellulite et lisse l’aspect peau d’orange", "Remodèle la silhouette et aide à affiner les zones ciblées", "Stimule le drainage lymphatique et l’élimination", "Raffermit les tissus en stimulant la production de collagène", "Soulage les tensions musculaires et procure une profonde détente"],
        tarifs_titre="Séances et cures", faq=[CONTRE_INDICATIONS],
    ),
    dict(
        cle="regard", slug="rehaussement-cils-hoenheim", nom="Beauté du regard", menu="Beauté du regard",
        titre="Rehaussement de cils à Hœnheim | Kenzi Beauté",
        desc="Rehaussement de cils classique et YUMI™ Lashes à Hœnheim chez Kenzi Beauté. Un effet lifté naturel, sans extensions, pendant 6 à 8 semaines.",
        court="Rehaussement de cils, teinture et sourcils.", des="Dès 12 €",
        hero=("beaute-du-regard", "50% 55%"), image=("rehaussement-cils", "42% 50%", "Cils rehaussés et sourcils structurés"),
        chapo="Sublimez votre regard, naturellement et sans extensions.",
        h2="Le rehaussement de cils",
        texte=[
            "Le rehaussement redresse et recourbe vos cils naturels depuis la racine. Son effet lifté agrandit et illumine le regard, sans extensions.",
            "Associé à une teinture pour un rendu plus intense, il donne l’illusion de cils plus longs et plus épais.",
        ],
        accroche="Un regard impeccable, même sans mascara.",
        bienfaits_titre="Classique ou YUMI™ Lashes ?",
        bienfaits=[
            ("Le rehaussement classique", "Une jolie courbure naturelle, pour mettre simplement les cils en valeur."),
            ("YUMI™ Lashes", "Une marque française, aux produits créés et fabriqués en France. Son protocole plus complet associe rehaussement, soin et teinture. Il convient particulièrement aux cils fins ou abîmés."),
        ],
        tarifs_titre="Cils et sourcils", faq_titre="Vos questions sur le rehaussement",
        faq=[
            ("Combien de temps dure un rehaussement de cils ?", "<p>Le résultat dure généralement 6 à 8 semaines, selon le cycle naturel de renouvellement de vos cils. La durée peut donc légèrement varier d’une personne à l’autre.</p>"),
            ("Puis-je mettre du mascara après un rehaussement ?", "<p>Oui. Attendez simplement 24 heures après la prestation avant d’appliquer du mascara. Passé ce délai, vous pouvez reprendre votre routine maquillage habituelle.</p>"),
            ("Le rehaussement convient-il aux cils courts ?", "<p>Oui. La technique est adaptée à la longueur, à l’épaisseur et à la forme naturelle de vos cils, afin d’obtenir une courbure harmonieuse.</p>"),
            ("Que faire pendant les premières 24 heures ?", "<ul><li><strong>Pas d’eau ni d’humidité.</strong> Évitez la douche chaude, la vapeur, le sauna, la transpiration intense et, si possible, les larmes.</li><li><strong>Pas de maquillage.</strong> Ni mascara, ni fard sur les yeux.</li><li><strong>Pas de contact.</strong> Ne touchez pas et ne frottez pas vos yeux.</li><li><strong>Pas de corps gras.</strong> Évitez les crèmes, huiles et démaquillants autour des yeux.</li></ul>"),
            ("Comment entretenir mes cils ensuite ?", "<ul><li><strong>Brossage.</strong> Brossez délicatement vos cils tous les jours avec un goupillon propre.</li><li><strong>Démaquillage.</strong> Choisissez des produits doux et sans huile : les corps gras risquent de détendre la courbure.</li><li><strong>Mascara.</strong> Évitez les formules waterproof, qui demandent un démaquillage trop agressif.</li><li><strong>Soin.</strong> Vous pouvez appliquer un sérum nourrissant adapté.</li><li><strong>Renouvellement.</strong> Attendez au moins 2 mois et demi entre deux séances pour respecter le cycle naturel des cils.</li></ul>"),
        ],
    ),
    dict(
        cle="epilation", slug="epilation-orientale-a-hoenheim-kenzi-beaute", nom="Épilation orientale", menu="Épilation orientale",
        titre="Épilation orientale au sucre à Hœnheim | Kenzi Beauté",
        desc="Épilation orientale au sucre à Hœnheim, près de Strasbourg : une cire 100 % naturelle à base de sucre, d’eau et de citron. Prenez rendez-vous.",
        court="Le sugaring : sucre, eau et citron.", des="Dès 10 €",
        hero=("epilation-orientale", "50% 45%"), image=("epilation-orientale", "36% 50%", "Épilation à la cire orientale au sucre"),
        chapo="L’épilation au sucre, ou sugaring : un geste traditionnel, un savoir-faire maîtrisé.",
        h2="La spécialité de l’institut",
        texte=[
            "Inspirée des techniques ancestrales, la cire orientale est 100 % naturelle : du sucre, de l’eau et du citron. L’institut est devenu une référence de cette technique à Strasbourg.",
            "Pour une efficacité optimale, vos poils doivent idéalement mesurer entre 3 et 5 mm.",
        ],
        accroche="Une peau douce, lisse et soyeuse pendant plusieurs semaines.",
        bienfaits_titre="Les bienfaits de l’épilation orientale",
        bienfaits=["Retire les poils courts, le duvet et les poils sous peau", "Convient à toutes les zones du corps et du visage", "Efficace jusqu’à 4 semaines", "Ralentit la repousse", "Naturelle et écologique"],
        tarifs_titre="Zones et forfaits",
        faq=[
            ("Quelle longueur de poils faut-il prévoir ?", "<p>Idéalement entre 3 et 5 mm, pour une efficacité optimale.</p>"),
            ("Combien de temps la peau reste-t-elle lisse ?", "<p>Jusqu’à 4 semaines. La durée varie selon votre pilosité.</p>"),
            CONTRE_INDICATIONS,
        ],
    ),
    dict(
        cle="massage", slug="massage-detente-hoenheim", nom="Massages", menu="Massages relaxants",
        titre="Massage détente à Hœnheim | Kenzi Beauté",
        desc="Massage détente sur mesure à Hœnheim chez Kenzi Beauté : 30, 60 ou 90 minutes de gestes enveloppants sur table chauffante, près de Strasbourg.",
        court="Un modelage sur mesure, sur table chauffante.", des="Dès 35 €",
        hero=("massage-detente", "50% 42%"), image=("massage-detente", "38% 50%", "Massage du dos dans une lumière tamisée"),
        chapo="Un modelage de la pointe des pieds au sommet du crâne, sur table chauffante.",
        h2="Suédois, californien, sportif",
        texte=[
            "Kenzi s’inspire de différentes techniques. Le massage alterne mouvements fluides et harmonieux, pressions glissées ou appuyées, effleurages, pétrissages et étirements.",
            "Régénérant, il permet de dénouer les tensions en profondeur et de stimuler la circulation sanguine.",
        ],
        accroche="Un véritable moment de lâcher-prise.",
        bienfaits_titre="Quelle durée choisir ?",
        bienfaits=[
            ("30 minutes", "Une pause ciblée pour relâcher les tensions et retrouver rapidement une sensation de détente."),
            ("60 minutes", "Le temps de détendre le corps en profondeur et de retrouver une sensation de bien-être global."),
        ],
        tarifs_titre="Les massages", faq=[CONTRE_INDICATIONS],
    ),
]

FAQ_ACCUEIL = [
    ("Comment prendre rendez-vous ?", '<p>Réservez en ligne à tout moment en choisissant votre soin et votre créneau, ou appelez le <a href="tel:+33627281478">06 27 28 14 78</a>. L’institut reçoit uniquement sur rendez-vous.</p>'),
    ("Quel soin choisir pour des jambes lourdes ?", '<p>Le <a href="{drainage}">drainage lymphatique</a>, doux et lent, est apprécié pour la sensation de jambes lourdes. La <a href="{madero}">madérothérapie</a>, plus tonique, peut le compléter ou alterner avec lui.</p>'),
    ("Quelle longueur de poils pour l’épilation orientale ?", '<p>Idéalement entre 3 et 5 mm. Tous les détails sont sur la page <a href="{epilation}">épilation orientale</a>.</p>'),
    CONTRE_INDICATIONS,
    ("Combien de temps une carte cadeau est-elle valable ?", "<p>Six mois à compter de la date d’achat. La personne qui la reçoit choisit son rendez-vous et peut échanger le soin offert contre un autre.</p>"),
]
