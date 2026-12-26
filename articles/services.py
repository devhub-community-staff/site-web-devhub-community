"""
Articles : lecture publique, rendu d'une page, enregistrement depuis le panel.

Le site public ne voit que les articles publiés dont la date est passée (une date future
= article programmé). Le panel écrit par enregistrer() : contrôle du formulaire, verrou de
version (deux staffs sur le même article ne s'écrasent pas), révision complète, ancien slug
gardé en redirection.
"""
from __future__ import annotations

import re
from datetime import date

from django.conf import settings
from django.db import IntegrityError, transaction
from django.urls import reverse
from django.utils import translation

from . import rendu
from .models import Article, ArticleAncienSlug, ArticleRevision

# Champs éditables (ceux qu'une révision mémorise et qu'une restauration remet).
CHAMPS_TEXTE = ("slug", "statut", "icone", "titre", "description", "surtitre", "chapeau", "pastilles", "corps",
                "titre_en", "description_en", "surtitre_en", "chapeau_en", "pastilles_en", "corps_en",
                "seo_titre", "seo_titre_en", "image", "mots_cles", "type_schema", "head_html")
CHAMPS_BOOL = ("en_publie", "noindex")
CHAMPS = CHAMPS_TEXTE + CHAMPS_BOOL + ("date_publication",)

LIMITES = {f.name: f.max_length for f in Article._meta.get_fields() if getattr(f, "max_length", None)}


def variables() -> dict:
    return {"discord": settings.DEVHUB["DISCORD_INVITE"], "site": settings.DEVHUB["SITE_URL"]}


def url_article(slug: str, lang: str = "fr") -> str:
    with translation.override(lang):
        return reverse("articles:article", kwargs={"slug": slug})


# ─── Lecture publique ─────────────────────────────────────────────────────────


def publies(lang: str = "fr"):
    """Articles visibles dans la liste (et le sitemap) pour cette langue, du plus récent au plus ancien."""
    qs = Article.objects.filter(statut=Article.PUBLIE, date_publication__lte=date.today())
    if lang == "en":
        qs = qs.filter(en_publie=True).exclude(titre_en="").exclude(corps_en="")
    return qs.order_by("-date_publication", "-id")


def carte(a: Article, lang: str) -> dict:
    en = lang == "en" and a.a_anglais()
    return {
        "slug": a.slug,
        "titre": a.titre_en if en else a.titre,
        "description": (a.description_en or a.description) if en else a.description,
        "surtitre": rendu.rendre_ligne(a.surtitre_en if en else a.surtitre, lang),
        "icone": a.icone,
        "date": a.date_publication,
        "url": url_article(a.slug, lang),
    }


def resolveur(slug: str, lang: str) -> dict | None:
    """Pour [[slug]] et @[article](slug) : l'article lié s'il est en ligne dans cette langue."""
    a = Article.objects.filter(slug=slug).first()
    if a is None or not a.en_ligne() or (lang == "en" and not a.a_anglais()):
        return None
    return carte(a, lang)


def page(a: Article, lang: str) -> dict:
    """Tout ce qu'il faut au gabarit public (et à l'aperçu de l'éditeur) pour afficher l'article."""
    en = lang == "en"
    v = variables()
    corps = rendu.rendre(a.corps_en if en else a.corps, lang, resolveur, v)
    pastilles = [rendu.rendre_ligne(p.strip(), lang, v)
                 for p in (a.pastilles_en if en else a.pastilles).splitlines() if p.strip()]
    titre = a.titre_en if en else a.titre
    image = a.image.strip()
    if image.startswith("/"):
        image = settings.DEVHUB["SITE_URL"] + image
    return {
        "slug": a.slug,
        "titre": titre,
        "titre_page": (a.seo_titre_en if en else a.seo_titre) or titre,
        "description": (a.description_en or a.description) if en else a.description,
        "surtitre": rendu.rendre_ligne(a.surtitre_en if en else a.surtitre, lang, v),
        "chapeau": rendu.rendre_ligne(a.chapeau_en if en else a.chapeau, lang, v),
        "pastilles": pastilles,
        "corps": corps.html,
        "sommaire": corps.sommaire,
        "minutes": corps.minutes,
        "date": a.date_publication,
        "maj": a.maj_le.date() if a.maj_le and a.maj_le.date() > a.date_publication else None,
        "image": image,
        "mots_cles": a.mots_cles,
        "type_schema": a.type_schema,
        "noindex": a.noindex,
        "head_html": a.head_html,
        "has_en": a.a_anglais(),
    }


def trouver(slug: str) -> tuple[Article | None, str | None]:
    """(article, None) ; (None, nouveau_slug) si c'est une ancienne adresse ; (None, None) sinon."""
    a = Article.objects.filter(slug=slug).first()
    if a is not None:
        return a, None
    ancien = ArticleAncienSlug.objects.select_related("article").filter(slug=slug).first()
    return (None, ancien.article.slug) if ancien else (None, None)


# ─── Écriture (panel) ─────────────────────────────────────────────────────────


def instantane(a: Article) -> dict:
    """Valeurs éditables de l'article (révision, export, formulaire)."""
    d = {c: getattr(a, c) for c in CHAMPS_TEXTE + CHAMPS_BOOL}
    d["date_publication"] = a.date_publication.isoformat() if a.date_publication else ""
    return d


def lire_formulaire(post) -> dict:
    """POST -> dict de champs (non validés). Les retours chariot Windows sont normalisés."""
    d = {c: (post.get(c) or "").replace("\r\n", "\n") for c in CHAMPS_TEXTE}
    d["slug"] = d["slug"].strip().lower()
    for c in ("titre", "description", "surtitre", "titre_en", "description_en", "surtitre_en", "seo_titre",
              "seo_titre_en", "image", "mots_cles", "icone"):
        d[c] = d[c].strip()
    for c in CHAMPS_BOOL:
        d[c] = post.get(c) in ("1", "on", "true")
    d["date_publication"] = (post.get("date_publication") or "").strip()
    return d


def valider(d: dict, article: Article | None) -> dict:
    """Erreurs par champ ({} = tout va bien). Complète d : slug déduit du titre, date convertie."""
    erreurs = {}
    if not d["titre"]:
        erreurs["titre"] = "Le titre est obligatoire."
    if not d["description"]:
        erreurs["description"] = "La description est obligatoire (balise meta et carte de la liste)."
    if not d["slug"] and d["titre"]:
        d["slug"] = rendu.slugifier(d["titre"])[:80].strip("-")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", d["slug"] or ""):
        erreurs["slug"] = "Adresse invalide : lettres minuscules, chiffres et tirets."
    else:
        autre = Article.objects.filter(slug=d["slug"]).exclude(pk=getattr(article, "pk", None)).exists()
        ancien = ArticleAncienSlug.objects.filter(slug=d["slug"]).exclude(article_id=getattr(article, "pk", None)).exists()
        if autre or ancien:
            erreurs["slug"] = "Cette adresse est déjà prise par un autre article."
    if d["statut"] not in dict(Article.STATUTS):
        erreurs["statut"] = "Statut inconnu."
    if d["type_schema"] not in dict(Article.SCHEMAS):
        d["type_schema"] = "TechArticle"
    try:
        d["date_publication"] = date.fromisoformat(d["date_publication"])
    except (TypeError, ValueError):
        erreurs["date_publication"] = "Date invalide."
    if d["en_publie"] and not (d["titre_en"] and d["description_en"] and d["corps_en"]):
        erreurs["en_publie"] = "Pour publier en anglais : titre, description et texte anglais sont obligatoires."
    if d["image"] and not rendu.url_sure(d["image"]):
        erreurs["image"] = "Adresse d'image invalide (https://… ou /media/…)."
    if d["icone"] and not re.fullmatch(r"fa[bs]?-[a-z0-9-]+", d["icone"]):
        erreurs["icone"] = "Icône : un nom Font Awesome, ex. fa-code ou fab-discord."
    for champ, maxi in LIMITES.items():
        if champ in d and isinstance(d[champ], str) and len(d[champ]) > maxi:
            erreurs[champ] = f"{maxi} caractères au maximum."
    return erreurs


class PublicationNonAutorisee(Exception):
    """Une opération requiert la capacité Publication."""


def exige_publication(statut_actuel: str | None, statut_vise: str) -> bool:
    """Protège les publications et les transitions vers l'archive."""
    return (
        statut_actuel == Article.PUBLIE
        or statut_vise == Article.PUBLIE
        or (statut_vise == Article.ARCHIVE and statut_actuel != Article.ARCHIVE)
    )


class ConflitVersion(Exception):
    """Quelqu'un a enregistré l'article entre l'ouverture du formulaire et l'envoi."""

    def __init__(self, article: Article):
        super().__init__(article.version)
        self.article = article


def enregistrer(article: Article | None, d: dict, version_lue: int | None, membre: dict, resume: str = "", *, publication_autorisee: bool = False) -> Article:
    """
    Crée ou met à jour l'article (d validé) et écrit sa révision, dans une transaction.
    Lève ConflitVersion si la version en base n'est plus celle que le formulaire a lue.
    Vérifie les droits de publication et la version à partir de l'état verrouillé.
    """
    with transaction.atomic():
        if article is not None:
            article = Article.objects.select_for_update().get(pk=article.pk)
        statut_actuel = article.statut if article is not None else None
        if not publication_autorisee and exige_publication(statut_actuel, d["statut"]):
            raise PublicationNonAutorisee
        if article is not None:
            if article.version != version_lue:
                raise ConflitVersion(article)
            ancien_slug = article.slug if article.slug != d["slug"] else None
            article.version += 1
        else:
            article = Article(auteur_id=str(membre.get("id", "")), auteur_nom=str(membre.get("username", ""))[:100])
            ancien_slug = None
        for c in CHAMPS:
            setattr(article, c, d[c])
        article.maj_par_id = str(membre.get("id", ""))
        article.maj_par_nom = str(membre.get("username", ""))[:100]
        article.save()
        if ancien_slug:
            ArticleAncienSlug.objects.update_or_create(slug=ancien_slug, defaults={"article": article})
        ArticleAncienSlug.objects.filter(slug=article.slug).delete()
        ArticleRevision.objects.create(
            article=article, version=article.version, donnees=instantane(article), resume=resume[:200],
            auteur_id=article.maj_par_id, auteur_nom=article.maj_par_nom,
        )
    return article


def creer_depuis(donnees: dict, membre: dict) -> Article:
    """Création directe (import) : mêmes contrôles qu'un enregistrement du panel."""
    d = {c: donnees.get(c, "") for c in CHAMPS_TEXTE}
    for c in CHAMPS_BOOL:
        d[c] = bool(donnees.get(c))
    d["date_publication"] = str(donnees.get("date_publication") or date.today().isoformat())
    erreurs = valider(d, None)
    if erreurs:
        raise ValueError(erreurs)
    try:
        return enregistrer(None, d, None, membre, resume="Import", publication_autorisee=True)
    except IntegrityError as e:
        raise ValueError({"slug": str(e)}) from e
