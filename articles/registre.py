"""
Registre des articles du site (généré par convertir_php.py, puis maintenu à la main).

Un article = un gabarit templates/articles/fr/<slug>.html (+ en/<slug>.html si traduit)
et une entrée ici : titre, description (meta + carte de la liste), date de publication,
en = True si la version anglaise existe. La liste est triée par date décroissante.
Pour dépublier un article : le retirer d'ici (le gabarit peut rester).
"""

ARTICLES = [
    {
        'slug': 'collabot-bot-discord-collaboratif',
        'titre': 'CollaBot : apprendre à coder en construisant un bot Discord à plusieurs',
        'description': "Un bot Discord construit de zéro, à plusieurs, ouvert à tous : apprends à coder et à travailler en équipe avec Git, une contribution à la fois.",
        'date': '2026-11-21',
        'en': True,
        'titre_en': 'CollaBot: learn to code by building a Discord bot together',
        'description_en': 'A Discord bot built from scratch, together, open to everyone: learn to code and to work as a team with Git, one contribution at a time.',
    },
    {
        'slug': 'concours-fin-2026-reglement',
        'titre': 'Concours DevHub fin 2026 : règlement et critères de notation',
        'description': "Code le projet de ton choix avant le 1er janvier 2027 : calendrier, rendu attendu, grille sur 100 (qualité du code, algorithmique, UI, tests…), vote de la communauté et lots.",
        'date': '2026-11-09',
        'en': True,
        'titre_en': 'DevHub Contest end of 2026: Rules and Scoring Criteria',
        'description_en': 'Build the project of your choice before January 1, 2027: schedule, what to submit, a 100-point grid (code quality, algorithms, UI, tests…), community vote and prizes.',
    },
    {
        'slug': 'heberger-bot-algo-battle',
        'titre': 'Héberger son bot algo-battle sur DevHub',
        'description': "Créer son compte algo-battle, écrire un bot en Python et le faire tourner 24 h/24 sur l'hébergement DevHub : XP au niveau 1 et bonus de chance de loot.",
        'date': '2026-10-31',
        'en': False,
    },
    {
        'slug': 'battle-arena-spectator',
        'titre': "algo-battle (ex Battle Arena) : niveaux, API et stats en direct",
        'description': "Battle Arena devient algo-battle : des chars pilotés par ton code. Niveau 0 ouvert à tous, niveau 1 avec ton compte Discord et de l'XP, l'API des deux niveaux et les stats de l'arène en direct.",
        'date': '2026-10-31',
        'en': True,
        'titre_en': 'algo-battle (formerly Battle Arena): levels, API and live stats',
        'description_en': 'Battle Arena is now algo-battle: tanks driven by your code. Level 0 open to everyone, level 1 with your Discord account and XP, the API of both levels and live arena stats.',
    },
    {
        'slug': 'concours-goodie-300-membres',
        'titre': 'Concours DevHub terminé - le goodie du membre le plus actif',
        'description': 'Le concours du goodie personnalisé est terminé : les 300 membres humains ont été atteints le 6 septembre 2026. Résultat, règlement et barème du concours DevHub.',
        'date': '2026-09-06',
        'en': True,
        'titre_en': 'DevHub Contest Ended – Custom Goodie for the Most Active Member',
        'description_en': 'The custom goodie contest has concluded: the 300 human members milestone was reached on **September 6, 2026**. Results, rules, and scoring details for the **DevHub** contest.',
    },
    {
        'slug': 'bot-discord-icone-casque-vr',
        'titre': "Mettre son bot Discord en casque VR — l'icône que personne ne documente",
        'description': "Comment faire apparaître un bot Discord avec l'icône casque VR à côté de son nom : le champ properties du paquet IDENTIFY, le code discord.py qui marche, et les pièges à connaître.",
        'date': '2026-09-01',
        'en': True,
        'titre_en': 'How to Put Your Discord Bot in a VR Headset Icon — The Undocumented Feature',
        'description_en': 'How to make your Discord bot appear with the VR headset icon next to its name: the **properties** field in the **IDENTIFY** payload, working **discord.py** code, and pitfalls to avoid.',
    },
    {
        'slug': 'calendrier-vocaux-communautaires-2025-s2',
        'titre': 'Calendrier des vocaux communautaires — Semestre à venir',
        'description': 'Planning des vocaux communautaires DevHub pour le second semestre 2026 : une session chaque semaine le samedi à 21h, sujets choisis par la communauté.',
        'date': '2026-09-01',
        'en': True,
        'titre_en': 'Community Voice Calls Calendar — Upcoming Semester',
        'description_en': 'DevHub Community Voice Calls schedule for the second semester of 2026: one session every Saturday at 9 PM, with topics chosen by the community.',
    },
    {
        'slug': 'cours-debutant-programmation',
        'titre': 'Cours de programmation débutant à avancé — Chaque samedi à 21h',
        'description': 'Des cours gratuits de programmation chaque samedi à 21h sur Discord : de débutant absolu à niveau avancé, par des développeurs passionnés de la communauté DevHub.',
        'date': '2026-09-01',
        'en': True,
        'titre_en': 'Beginner to Advanced Programming Courses — Every Saturday at 9 PM',
        'description_en': 'Free programming courses every Saturday at 9 PM on Discord: from absolute beginner to advanced level, taught by passionate developers from the DevHub community.',
    },
    {
        'slug': 'syntax-rush-concours-devhub',
        'titre': 'Syntax Rush - Concours de développement DevHub',
        'description': "Syntax Rush est le concours DevHub où les membres présentent leurs projets, progressent ensemble et sont évalués sur la logique, l'architecture et la qualité du code.",
        'date': '2026-05-18',
        'en': True,
        'titre_en': 'Syntax Rush - DevHub Development Contest',
        'description_en': 'Syntax Rush is the DevHub contest where members showcase their projects, grow together, and are judged on logic, architecture, and code quality.',
    },
]
