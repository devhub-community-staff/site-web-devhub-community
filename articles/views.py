"""
Articles rédigés : liste + page d'un article.

Un article = une entrée dans articles/registre.py + un gabarit HTML
(templates/articles/fr/<slug>.html, et en/<slug>.html s'il est traduit).
La version anglaise est générée par botpython/translate_articles.py puis
relue ; un article sans version EN n'apparaît pas dans la liste EN et son
hreflang n'est pas émis.
"""
from django.http import Http404
from django.shortcuts import render

from core.i18n import langue_courante, t

from .registre import ARTICLES


def _dans_langue(a: dict, lang: str) -> dict:
    if lang == "en" and a.get("en"):
        return {**a, "titre": a.get("titre_en") or a["titre"], "description": a.get("description_en") or a["description"]}
    return a


def liste(request):
    lang = langue_courante()
    visibles = [_dans_langue(a, lang) for a in ARTICLES if lang == "fr" or a.get("en")]
    return render(request, "articles/liste.html", {
        "page_title": t("articles.title"),
        "page_description": t("articles.description"),
        "articles": visibles,
    })


def article(request, slug: str):
    lang = langue_courante()
    a = next((x for x in ARTICLES if x["slug"] == slug), None)
    if a is None:
        raise Http404
    if lang == "en" and not a.get("en"):
        raise Http404                       # pas encore traduit : pas de page anglaise
    a = _dans_langue(a, lang)
    return render(request, f"articles/{lang}/{slug}.html", {
        "page_title": a["titre"],
        "page_description": a["description"],
        "article": a,
        "has_en": bool(a.get("en")),
    })
