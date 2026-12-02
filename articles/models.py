"""
Articles du site, écrits et publiés depuis le panel (/paneladmin/articles/) : plus de gabarit
ni de remise en production pour un article.

Un article porte ses deux langues (l'anglais est facultatif), ses balises de référencement et
son corps en DevHub Markdown (voir rendu.py). Chaque enregistrement garde une révision
complète (ArticleRevision) : on peut revenir à n'importe quelle version depuis l'historique.
Un slug changé après publication reste servi par une redirection 301 (ArticleAncienSlug).
"""
from datetime import date

from django.db import models


class Article(models.Model):
    BROUILLON, PUBLIE, ARCHIVE = "brouillon", "publie", "archive"
    STATUTS = [(BROUILLON, "Brouillon"), (PUBLIE, "Publié"), (ARCHIVE, "Archivé")]
    SCHEMAS = [("TechArticle", "Article technique"), ("BlogPosting", "Billet"),
               ("NewsArticle", "Actualité"), ("Article", "Article")]

    slug = models.SlugField(max_length=120, unique=True)
    statut = models.CharField(max_length=12, choices=STATUTS, default=BROUILLON, db_index=True)
    # Date affichée et triée ; une date future = article programmé (invisible jusqu'à ce jour-là).
    date_publication = models.DateField(default=date.today, db_index=True)
    icone = models.CharField(max_length=60, blank=True, default="", help_text="Icône de la carte dans la liste (fa-…)")

    # Français (langue d'origine)
    titre = models.CharField(max_length=200)
    description = models.CharField(max_length=320, help_text="Balise meta description et texte de la carte")
    surtitre = models.CharField(max_length=120, blank=True, default="")
    chapeau = models.TextField(blank=True, default="")
    pastilles = models.TextField(blank=True, default="", help_text="Une par ligne, ex. :fa-clock: 30 minutes")
    corps = models.TextField(blank=True, default="")

    # Anglais (facultatif : sans traduction publiée, pas de page /en/ ni de hreflang)
    en_publie = models.BooleanField(default=False)
    titre_en = models.CharField(max_length=200, blank=True, default="")
    description_en = models.CharField(max_length=320, blank=True, default="")
    surtitre_en = models.CharField(max_length=120, blank=True, default="")
    chapeau_en = models.TextField(blank=True, default="")
    pastilles_en = models.TextField(blank=True, default="")
    corps_en = models.TextField(blank=True, default="")

    # Référencement
    seo_titre = models.CharField(max_length=200, blank=True, default="", help_text="<title> s'il doit différer du titre")
    seo_titre_en = models.CharField(max_length=200, blank=True, default="")
    image = models.CharField(max_length=500, blank=True, default="", help_text="Image de partage (og:image)")
    mots_cles = models.CharField(max_length=250, blank=True, default="")
    type_schema = models.CharField(max_length=20, choices=SCHEMAS, default="TechArticle")
    noindex = models.BooleanField(default=False, help_text="Exclu des moteurs et du sitemap")
    head_html = models.TextField(blank=True, default="", help_text="HTML ajouté dans <head> (JSON-LD, balises…)")

    # Suivi
    version = models.PositiveIntegerField(default=1)            # verrou optimiste : +1 à chaque enregistrement
    cree_le = models.DateTimeField(auto_now_add=True)           # UTC naïf, comme le reste du site
    maj_le = models.DateTimeField(auto_now=True)
    auteur_id = models.CharField(max_length=30, blank=True, default="")
    auteur_nom = models.CharField(max_length=100, blank=True, default="")
    maj_par_id = models.CharField(max_length=30, blank=True, default="")
    maj_par_nom = models.CharField(max_length=100, blank=True, default="")

    class Meta:
        db_table = "articles"
        ordering = ["-date_publication", "-id"]

    def __str__(self):
        return self.titre

    def en_ligne(self, aujourd_hui: date | None = None) -> bool:
        return self.statut == self.PUBLIE and self.date_publication <= (aujourd_hui or date.today())

    def a_anglais(self) -> bool:
        return bool(self.en_publie and self.titre_en and self.corps_en)


class ArticleRevision(models.Model):
    """Copie complète des champs de l'article à chaque enregistrement (historique, retour arrière)."""
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="revisions")
    version = models.PositiveIntegerField()
    donnees = models.JSONField()
    resume = models.CharField(max_length=200, blank=True, default="")
    auteur_id = models.CharField(max_length=30, blank=True, default="")
    auteur_nom = models.CharField(max_length=100, blank=True, default="")
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "articles_revisions"
        ordering = ["-version"]
        constraints = [models.UniqueConstraint(fields=["article", "version"], name="articles_revision_unique")]


class ArticleAncienSlug(models.Model):
    """Ancienne adresse d'un article renommé : /articles/<ancien>/ redirige (301) vers la nouvelle."""
    slug = models.SlugField(max_length=120, unique=True)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="anciens_slugs")

    class Meta:
        db_table = "articles_anciens_slugs"
