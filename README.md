# Site web DevHub Community

Code source public du site [devhub-community.fr](https://devhub-community.fr), le site de la communauté Discord **DevHub Community**.

Le site est développé en **Python / Django 5** et il est bilingue français / anglais.

## Ce que contient ce dépôt

Ce dépôt est une **vitrine** : il regroupe une sélection de fichiers du site, ceux qui gèrent le rendu des pages publiques. Il ne contient ni la configuration, ni l'authentification, ni le panel d'administration, ni l'accès aux données. Il n'est donc pas prévu pour être lancé tel quel.

```
articles/            modèle des articles, rendu DevHub Markdown (rendu.py), vues de la liste / d'un article
core/i18n.py         gestion des langues : /en/... pour l'anglais, le français sinon
core/lang/           tous les textes du site, en français (fr.py) et en anglais (en.py)
core/templatetags/   balises de gabarit maison : {% t %} pour traduire, formats de dates
                     et de nombres, données structurées SEO (JSON-LD)
contenus/            rendu Markdown des annonces et posts du forum venus du Discord, cartes
recrutement/         liste des langages et outils proposés sur les fiches « For Hire »
templates/           gabarits HTML des pages publiques et des articles
static/              feuille de style, JavaScript et images
public/              fichiers servis tels quels (humans.txt, llms.txt, ai.txt, security.txt…)
```

## Quelques points intéressants

- **Traduction** : chaque texte a une clé (`nav.accueil`, `articles.description`…) définie dans `core/lang/fr.py` et `core/lang/en.py`, et affichée dans les gabarits avec `{% t 'cle' %}`. Chaque langue a ses propres URL, pour le référencement.
- **SEO** : `core/templatetags/seo.py` génère les données structurées (organisation, événements, articles) et `templates/base.html` gère les balises `hreflang`, Open Graph et le chargement non bloquant des polices.
- **Articles** : ils sont en base et s'écrivent dans le panel d'administration (non publié ici), en « DevHub Markdown » : du Markdown enrichi d'encadrés, d'étapes, de cartes, de boutons et d'icônes, rendu par `articles/rendu.py` sans dépendance externe, coloration syntaxique comprise.

## Contribuer

Une faute, une traduction à améliorer, une idée ? Ouvre une issue ou viens en parler sur le serveur Discord de la communauté.

Pour signaler un problème de sécurité, merci de ne pas ouvrir d'issue publique : suis les indications de [`public/.well-known/security.txt`](public/.well-known/security.txt).

## Contact

[contact@devhub-community.fr](mailto:contact@devhub-community.fr)
