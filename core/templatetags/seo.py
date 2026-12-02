"""Données structurées JSON-LD (Organization, WebSite, FAQ, Event, TechArticle) — {% load seo %}."""
import json

from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

from core import i18n

register = template.Library()

SITE = settings.DEVHUB["SITE_URL"]
INVITE = settings.DEVHUB["DISCORD_INVITE"]


def _json(objet) -> str:
    return mark_safe(json.dumps(objet, ensure_ascii=False, indent=2).replace("</", "<\\/"))


def _lang_ld() -> str:
    return "en" if i18n.langue_courante() == "en" else "fr-FR"


@register.simple_tag
def ld_site(page_title="", canonical_url=""):
    """
    Graphe commun à toutes les pages : organisation, site, fil d'Ariane (Accueil > page courante).
    La FAQ et le cours du samedi ne sont décrits que sur l'accueil, pas répétés sur chaque page.
    """
    accueil = i18n.url_abs("/")
    est_accueil = not canonical_url or canonical_url == accueil
    ariane = [{"@type": "ListItem", "position": 1, "name": i18n.t("ld.breadcrumb_home"), "item": accueil}]
    if not est_accueil and page_title:
        ariane.append({"@type": "ListItem", "position": 2, "name": page_title, "item": canonical_url})
    graphe = [
        {
            "@type": "Organization",
            "@id": SITE + "/#organization",
            "name": "DevHub Community",
            "alternateName": ["DevHub", "Dev Hub", "DevHub Discord", "DevHub France"],
            "url": SITE + "/",
            "logo": {"@type": "ImageObject", "url": SITE + "/static/assets/logo.webp"},
            "description": i18n.t("ld.org_description"),
            "sameAs": [INVITE],
            "knowsAbout": i18n.t("ld.knows_about"),
        },
        {
            "@type": "WebSite", "@id": accueil + "#website", "url": accueil, "name": "DevHub Community",
            "publisher": {"@id": SITE + "/#organization"}, "inLanguage": _lang_ld(),
        },
        {
            "@type": "BreadcrumbList", "@id": (canonical_url or accueil) + "#breadcrumb",
            "itemListElement": ariane,
        },
    ]
    if not est_accueil:
        return _json({"@context": "https://schema.org", "@graph": graphe})
    graphe += [
        {
            "@type": "FAQPage", "@id": accueil + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}}
                for q, r in i18n.t("ld.faq")
            ],
        },
        {
            "@type": "Event", "@id": accueil + "#cours-samedi",
            "name": i18n.t("ld.event_name"), "description": i18n.t("ld.event_desc"),
            "startDate": "2026-08-15T21:00:00+02:00", "endDate": "2026-08-15T22:30:00+02:00",
            "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
            "location": {"@type": "VirtualLocation", "url": INVITE},
            "organizer": {"@id": SITE + "/#organization"},
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR",
                       "availability": "https://schema.org/InStock", "url": INVITE},
        },
    ]
    return _json({"@context": "https://schema.org", "@graph": graphe})


@register.simple_tag
def ld_article(article, url=""):
    """Article (dict de articles.services.page) : type choisi dans l'éditeur, dates, image et mots-clés."""
    objet = {
        "@context": "https://schema.org", "@type": article.get("type_schema") or "TechArticle",
        "headline": article.get("titre_page") or article.get("titre"), "description": article.get("description"),
        "publisher": {"@id": SITE + "/#organization", "@type": "Organization", "name": "DevHub Community", "url": SITE + "/",
                      "logo": {"@type": "ImageObject", "url": SITE + "/static/assets/logo.webp"}},
        "inLanguage": _lang_ld(),
    }
    if url:
        objet["mainEntityOfPage"] = url
    if article.get("date"):
        objet["datePublished"] = article["date"].isoformat()
        objet["dateModified"] = (article.get("maj") or article["date"]).isoformat()
    objet["image"] = article.get("image") or SITE + "/static/assets/logo.webp"
    if article.get("mots_cles"):
        objet["keywords"] = article["mots_cles"]
    return _json(objet)


@register.simple_tag
def ld_about():
    """Page « communauté Python » : AboutPage + EducationEvent hebdomadaire."""
    url = i18n.url_abs("/communaute-python/")
    return _json({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "AboutPage", "@id": url + "#webpage", "url": url,
             "name": i18n.t("about.ld_name"), "description": i18n.t("about.ld_desc"),
             "publisher": {"@id": SITE + "/#organization"}, "inLanguage": _lang_ld()},
            {"@type": "EducationEvent", "name": i18n.t("about.ld_event_name"), "description": i18n.t("about.ld_event_desc"),
             "eventSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "byDay": "https://schema.org/Saturday",
                               "startTime": "21:00:00+01:00"},
             "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
             "eventStatus": "https://schema.org/EventScheduled",
             "location": {"@type": "VirtualLocation", "url": INVITE},
             "isAccessibleForFree": True, "organizer": {"@id": SITE + "/#organization"}},
        ],
    })
