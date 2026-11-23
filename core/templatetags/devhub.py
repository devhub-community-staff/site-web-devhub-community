"""
Balises et filtres chargés dans tous les gabarits (TEMPLATES.builtins).

  {% t 'nav.home' %}                 chaîne traduite, échappée
  {% t 'dash.kpi_actifs' n=14 %}     avec variables {n}
  {% t 'legal.sections' as secs %}   récupérer une liste
  {% th 'shop.regle_1' %}            chaîne qui contient du HTML voulu (non échappée)
  {{ valeur|xp_fmt }}                57 plutôt que 57.00, 36,25 plutôt que 36.25
  {{ valeur|xp_int }}                1 234
  {{ date_sql|xp_date }}             12/09/2026 (FR) / Sep 12, 2026 (EN)
  {{ date_sql|xp_date:"heure" }}     12/09/2026 à 14h05
  {{ secondes|duree }}               1h 12m
  {% include_static 'css/style.css' %}   contenu d'un fichier statique en ligne
  {% ld_json objet %}                JSON-LD
"""
import json
import os
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
from functools import lru_cache

from django import template
from django.contrib.staticfiles import finders
from django.utils.safestring import mark_safe

from core import i18n

register = template.Library()
PARIS = ZoneInfo("Europe/Paris")


@register.simple_tag
def t(cle, **variables):
    return i18n.t(cle, **variables)


@register.simple_tag
def th(cle, **variables):
    return mark_safe(i18n.t(cle, **variables))


@register.simple_tag
def lang_url(chemin, lang=None):
    return i18n.lang_url(chemin, lang)


@register.simple_tag
def url_abs(chemin, lang=None):
    return i18n.url_abs(chemin, lang)


@register.filter
def xp_fmt(valeur) -> str:
    """Formate des points : 57 plutôt que 57.00, 36,25 plutôt que 36.25 (séparateur de milliers = espace)."""
    try:
        v = float(valeur or 0)
    except (TypeError, ValueError):
        return "0"
    s = f"{v:,.2f}".replace(",", " ").replace(".", ",")
    return s.rstrip("0").rstrip(",")


@register.filter
def xp_int(valeur) -> str:
    try:
        return f"{int(float(valeur or 0)):,}".replace(",", " ")
    except (TypeError, ValueError):
        return "0"


def _vers_datetime(valeur):
    if isinstance(valeur, datetime):
        return valeur
    if isinstance(valeur, date):
        return datetime(valeur.year, valeur.month, valeur.day)
    if isinstance(valeur, str) and valeur:
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                return datetime.strptime(valeur[:19], fmt)
            except ValueError:
                continue
    return None


@register.filter
def xp_date(valeur, mode: str = "") -> str:
    """Date seule inchangée ; mode heure : UTC SQL -> Europe/Paris (été/hiver)."""
    d = _vers_datetime(valeur)
    if d is None:
        return "—"
    heure = mode == "heure"
    if heure:
        # Les horodatages SQL sans fuseau sont en UTC ; on convertit seulement à l'affichage.
        utc = d if d.tzinfo is not None else d.replace(tzinfo=timezone.utc)
        d = utc.astimezone(PARIS)
    if i18n.langue_courante() == "en":
        mois = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")[d.month - 1]
        texte = f"{mois} {d.day}, {d.year}"
        return texte + d.strftime(" at %H:%M") if heure else texte
    return d.strftime("%d/%m/%Y à %Hh%M" if heure else "%d/%m/%Y")


@register.filter
def date_courte(valeur) -> str:
    """Date SQL -> jj/mm/aaaa (FR) ou Mon j, Y (EN), vide si absente."""
    d = _vers_datetime(valeur)
    if d is None:
        return ""
    return xp_date(d)


@register.filter
def date_jm(valeur) -> str:
    """jj/mm HH:MM (tableau des stats)."""
    d = _vers_datetime(valeur)
    return d.strftime("%d/%m %H:%M") if d else "—"


@register.filter
def duree(secondes) -> str:
    """1h 12m / 5m 3s / 42s."""
    s = int(secondes or 0)
    if s < 60:
        return f"{s}s"
    m, r = divmod(s, 60)
    if m < 60:
        return f"{m}m" + (f" {r}s" if r else "")
    h, rm = divmod(m, 60)
    return f"{h}h" + (f" {rm}m" if rm else "")


@register.filter
def pct(valeur, maximum) -> int:
    """Pourcentage entier de valeur/maximum, borné à 0..100."""
    try:
        maxi = float(maximum) or 1.0
        return max(0, min(100, round(float(valeur or 0) / maxi * 100)))
    except (TypeError, ValueError):
        return 0


@register.filter
def pct_min(valeur, maximum) -> int:
    """Comme pct mais jamais sous 2 % quand la valeur est > 0 (barres visibles)."""
    p = pct(valeur, maximum)
    try:
        return max(2, p) if float(valeur or 0) > 0 else 0
    except (TypeError, ValueError):
        return 0


@register.filter
def get(dico, cle):
    """{{ dico|get:cle }} — lecture d'une clé variable."""
    try:
        return dico.get(cle)
    except AttributeError:
        return None


@register.filter
def tronque(texte, n: int = 14) -> str:
    texte = str(texte or "")
    return texte if len(texte) <= n else texte[: n - 1] + "…"


@lru_cache(maxsize=16)
def _lire_static(chemin: str, mtime: float) -> str:
    """Contenu du fichier, mis en cache **par date de modification**.

    `mtime` ne sert que de clé de cache : une édition du fichier change la clé,
    donc le contenu est relu. Sans cela le cache était figé pour toute la vie
    du process — `runserver` ne surveille que les .py, une édition de CSS
    restait donc invisible jusqu'à un redémarrage manuel.
    """
    fichier = finders.find(chemin)
    if not fichier:
        return ""
    with open(fichier, encoding="utf-8") as f:
        return f.read()


@register.simple_tag
def include_static(chemin):
    """Inline le contenu d'un fichier statique (CSS critique) : une requête réseau bloquante de moins."""
    fichier = finders.find(chemin)
    if not fichier:
        return ""
    return mark_safe(_lire_static(chemin, os.path.getmtime(fichier)))


class _Encodeur(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, Decimal):
            return float(o)
        if isinstance(o, (datetime, date)):
            return o.isoformat(sep=" ")
        return super().default(o)


@register.simple_tag
def ld_json(objet):
    return mark_safe(json.dumps(objet, ensure_ascii=False, indent=2, cls=_Encodeur).replace("</", "<\\/"))


@register.filter
def json_js(objet):
    """Sérialise pour un <script> : </ échappé pour ne pas fermer la balise."""
    return mark_safe(json.dumps(objet, ensure_ascii=False, cls=_Encodeur).replace("</", "<\\/"))
