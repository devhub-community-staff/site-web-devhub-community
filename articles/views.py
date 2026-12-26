"""
Articles : liste + page d'un article, lus en base (écrits depuis le panel, /paneladmin/articles/).

Un article sans version anglaise publiée n'apparaît pas dans la liste EN, n'a pas de page
/en/ et pas de hreflang. Un brouillon, un article archivé ou programmé (date future) répond 404.
Une ancienne adresse (slug renommé) redirige en 301 vers la nouvelle.
"""
from django.http import Http404, HttpResponsePermanentRedirect
from django.shortcuts import render

from core.i18n import langue_courante, t

from . import services


def liste(request):
    lang = langue_courante()
    return render(request, "articles/liste.html", {
        "page_title": t("articles.title"),
        "page_description": t("articles.description"),
        "articles": [services.carte(a, lang) for a in services.publies(lang)],
    })


def article(request, slug: str):
    lang = langue_courante()
    a, nouveau = services.trouver(slug)
    if a is None:
        if nouveau:
            return HttpResponsePermanentRedirect(services.url_article(nouveau, lang))
        raise Http404
    if not a.en_ligne() or (lang == "en" and not a.a_anglais()):
        raise Http404
    return rendre_page(request, services.page(a, lang))


def rendre_page(request, p: dict, *, jeton_apercu="", theme_apercu="", deplacement_apercu="0"):
    """Page d'un article (aussi utilisée par l'aperçu de l'éditeur du panel)."""
    return render(request, "articles/article.html", {
        "page_title": p["titre_page"],
        "page_description": p["description"],
        "page_image": p["image"],
        "page_robots": "noindex, nofollow" if (p["noindex"] or jeton_apercu) else "",
        "has_en": p["has_en"],
        "article": p,
        "apercu": bool(jeton_apercu),
        "jeton_apercu": jeton_apercu,
        "theme_apercu": theme_apercu,
        "deplacement_apercu": deplacement_apercu,
    })
