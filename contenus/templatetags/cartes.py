"""Cartes d'annonce et de post du forum, pagination — {% load cartes %}."""
import zlib

from django import template
from django.utils.safestring import mark_safe

from contenus import markdown, services
from core.i18n import t

register = template.Library()

ICONES_LANGAGE = {
    "python": "fab fa-python", "javascript": "fab fa-js", "js": "fab fa-js",
    "php": "fab fa-php", "html": "fab fa-html5", "css": "fab fa-css3-alt",
}


@register.inclusion_tag("contenus/carte_info.html")
def carte_info(info: dict, span: int = 6):
    """Carte d'une annonce. span = largeur sur la grille de 6."""
    imp = services.importance(info)
    texte_ia = str(info.get("ai_summary") or info.get("ai_body") or "").strip()
    return {
        "info": info,
        "span": span,
        "featured": imp >= 5,
        "importance": imp,
        "titre": markdown.plain_title(info.get("ai_title") or info.get("title") or ""),
        "description": texte_ia if texte_ia else mark_safe(markdown.extrait(info.get("content"), 200)),
        "notice": t("i18n.machine_notice") if info.get("translated") else "",
    }


@register.inclusion_tag("contenus/carte_forum.html")
def carte_forum(post: dict, extrait: int = 0):
    """Carte d'un post du forum : texte réécrit par l'IA (jamais le message brut), forum, tags, lien Discord.
    extrait > 0 coupe le résumé (accueil)."""
    titre = str(post.get("title") or "")
    resume = str(post.get("summary") or "").strip()
    if extrait and len(resume) > extrait:
        resume = resume[:extrait].rsplit(" ", 1)[0].rstrip(" ,;:.") + "…"
    forum = services.libelle_forum(post["forum"]) if post.get("forum") else ""
    langage = str(post.get("language") or "").strip()
    return {
        "post": post,
        "titre": markdown.plain_title(titre),
        "resume": resume,
        "forum": forum,
        "langage": "" if langage.lower() == forum.lower() else langage,   # pas « Python · Python »
        "tags": services.tags_post(post.get("tags")),
        "lien": services.lien_discord(post),
        "icone": ICONES_LANGAGE.get(langage.lower(), "fas fa-comments"),
        "hue": zlib.crc32(titre.encode("utf-8")) % 360,
        "notice": t("i18n.machine_notice") if post.get("translated") else "",
    }


@register.inclusion_tag("contenus/pagination.html")
def pagination(url: str, page: int, par_page: int, total: int):
    """Liens « plus récent / plus ancien »."""
    pages = max(1, -(-total // max(1, par_page)))
    sep = "&" if "?" in url else "?"                     # l'adresse peut déjà porter un filtre (?forum=…)
    return {
        "url": url, "page": page, "pages": pages,
        "prev_url": url if page - 1 <= 1 else f"{url}{sep}page={page - 1}",
        "next_url": f"{url}{sep}page={page + 1}",
    }
