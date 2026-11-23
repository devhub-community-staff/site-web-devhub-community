"""
Internationalisation du site : français (défaut) et anglais.

Principe (SEO, repris tel quel de l'ancien site) : chaque langue a ses propres
URLs. FR = /dashboard/, EN = /en/dashboard/. La langue ne dépend JAMAIS d'un
cookie ni de l'en-tête Accept-Language : Google voit la même page que tout le
monde à une URL donnée. Le navigateur du visiteur sert seulement à lui
PROPOSER l'autre langue (bandeau), jamais à l'imposer.

La langue active est posée par core.middleware.LangueMiddleware (d'après le
préfixe /en/) via django.utils.translation.activate() ; les URLs sont
déclarées avec i18n_patterns(prefix_default_language=False), ce qui fait que
{% url %} et reverse() ajoutent /en tout seuls quand l'anglais est actif.
"""
import re

from django.conf import settings
from django.urls import reverse
from django.utils import translation

from .lang import en, fr

LANGUES = ("fr", "en")
COOKIE_LANGUE = "devhub_lang"          # mémorise seulement le choix (bandeau), jamais la langue servie

_DICOS = {"fr": fr.STRINGS, "en": en.STRINGS}


def langue_courante() -> str:
    lang = translation.get_language() or "fr"
    return "en" if lang.startswith("en") else "fr"


def autre_langue(lang: str | None = None) -> str:
    return "fr" if (lang or langue_courante()) == "en" else "en"


def t(cle: str, lang: str | None = None, **variables):
    """
    Chaîne traduite. {var} est remplacé par variables['var'].
    Retombe sur le français si la clé manque dans la langue courante.
    Peut renvoyer une liste (ld.faq, legal.sections…) : dans ce cas rien n'est substitué.
    """
    lang = lang or langue_courante()
    valeur = _DICOS.get(lang, fr.STRINGS).get(cle, fr.STRINGS.get(cle, cle))
    if not isinstance(valeur, str):
        return valeur
    for k, v in variables.items():
        valeur = valeur.replace("{" + k + "}", str(v))
    return valeur


def lang_url(chemin: str, lang: str | None = None) -> str:
    """Chemin d'une page dans une langue donnée : lang_url('/contact/', 'en') -> /en/contact/."""
    lang = lang or langue_courante()
    if not chemin.startswith("/"):
        chemin = "/" + chemin
    if chemin == "/en" or chemin.startswith("/en/"):
        chemin = chemin[3:] or "/"
    return "/en" + chemin if lang == "en" else chemin


def url_abs(chemin: str, lang: str | None = None) -> str:
    """URL absolue (canonical, hreflang, sitemap) : toujours le domaine apex."""
    return settings.DEVHUB["SITE_URL"] + lang_url(chemin, lang)


def url_dans_langue(request, lang: str) -> str | None:
    """
    URL de la page courante dans une autre langue, ou None si la route ne se
    résout pas. On repart du nom de la route (resolver_match) pour que les
    articles et les pages paginées gardent leurs paramètres.
    """
    rm = getattr(request, "resolver_match", None)
    if rm is None or not rm.url_name:
        return None
    nom = ":".join(list(rm.namespaces) + [rm.url_name])
    try:
        with translation.override(lang):
            return reverse(nom, args=rm.args, kwargs=rm.kwargs)
    except Exception:
        return None


def chemin_sans_langue(request) -> str:
    """Chemin de la page courante sans le préfixe /en ni la query string."""
    chemin = request.path
    if chemin == "/en" or chemin.startswith("/en/"):
        chemin = chemin[3:] or "/"
    return chemin


_BOT_RE = re.compile(r"bot|crawl|spider|slurp|facebookexternalhit|preview|lighthouse|headless", re.I)


def est_robot(request) -> bool:
    """Détection grossière des robots : on ne leur montre pas le bandeau de langue."""
    ua = request.META.get("HTTP_USER_AGENT", "")
    return ua == "" or bool(_BOT_RE.search(ua))


def langue_navigateur(request) -> str:
    al = request.META.get("HTTP_ACCEPT_LANGUAGE", "")
    m = re.match(r"\s*([a-zA-Z]{2})", al)
    return m.group(1).lower() if m else ""


def proposer_autre_langue(request, page_existe: bool) -> bool:
    """Bandeau « cette page existe aussi en … » : pas un robot, pas encore de choix mémorisé, navigateur dans l'autre langue."""
    if est_robot(request) or COOKIE_LANGUE in request.COOKIES:
        return False
    return page_existe and langue_navigateur(request) == autre_langue()
