"""Cartes d'annonce et de projet, pagination — {% load cartes %}."""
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


@register.inclusion_tag("contenus/carte_projet.html")
def carte_projet(projet: dict, extrait: int = 150):
    """Carte d'un projet : pastille ronde avec l'icône du langage, couleur dérivée du titre."""
    titre = projet.get("title") or ""
    return {
        "projet": projet,
        "titre": markdown.plain_title(titre),
        "icone": ICONES_LANGAGE.get(str(projet.get("language") or "").lower(), "fas fa-code"),
        "hue": zlib.crc32(titre.encode("utf-8")) % 360,
        "description": mark_safe(markdown.extrait(projet.get("description"), extrait)),
    }


@register.inclusion_tag("contenus/pagination.html")
def pagination(url: str, page: int, par_page: int, total: int):
    """Liens « plus récent / plus ancien »."""
    pages = max(1, -(-total // max(1, par_page)))
    return {
        "url": url, "page": page, "pages": pages,
        "prev_url": url if page - 1 <= 1 else f"{url}?page={page - 1}",
        "next_url": f"{url}?page={page + 1}",
    }
