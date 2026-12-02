"""
DevHub Markdown : le format dans lequel les articles s'écrivent depuis le panel.

Du Markdown classique (titres, listes, tableaux, code, liens, images, citations),
quelques blocs propres au site (encadrés, étapes, cartes, boutons, chiffres clés,
sommaire, vidéo, lien vers un autre article…) et du HTML brut accepté tel quel :
les auteurs sont des administrateurs du panel, le texte n'est pas une saisie publique.

La syntaxe complète, avec un exemple par bloc, est dans AIDE (affichée dans l'éditeur).

    r = rendre(source, lang="fr", articles=resolveur)
    r.html      corps de l'article (sections <section class="art-section">)
    r.sommaire  [(id, titre)] des titres ## (pour le sommaire)
    r.mots      nombre de mots (temps de lecture)

Le rendu ne touche ni à la base ni aux réglages : `articles` (slug, lang) -> dict | None
et `variables` sont passés par l'appelant, ce qui garde le module testable seul.
"""
from __future__ import annotations

import html
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date

# ─── Petits outils ─────────────────────────────────────────────────────────────

_PH = "\x02{}\x03"
_PH_RE = re.compile("\x02(\\d+)\x03")


def _esc(texte: str) -> str:
    return html.escape(texte, quote=False)


def _attr(texte: str) -> str:
    return html.escape(texte, quote=True)


def slugifier(texte: str) -> str:
    """« L'idée du bot ! » -> « lidee-du-bot » (ids d'ancres, slugs d'articles)."""
    t = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode("ascii").lower()
    t = re.sub(r"[^a-z0-9\s-]", "", t)
    return re.sub(r"[\s-]+", "-", t).strip("-")


def _texte_brut(fragment_html: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment_html)).strip()


def url_sure(url: str) -> bool:
    """Liens Markdown : http(s), mailto, chemin du site ou ancre. Jamais javascript: ni data:."""
    u = url.strip()
    return bool(re.match(r"^(https?://|mailto:|/(?!/)|#|\./|\.\./)", u, re.I)) and not re.search(r"[\s<>\"]", u)


# Icônes Font Awesome : :fa-lightbulb: (solid), :fab-github: (marque) ; les marques courantes
# sont reconnues seules (:fa-discord:). Le site charge solid + brands (pas regular).
MARQUES = {
    "discord", "github", "gitlab", "python", "js", "js-square", "java", "php", "rust", "node", "node-js", "npm",
    "react", "vuejs", "angular", "html5", "css3", "css3-alt", "docker", "linux", "windows", "apple", "android",
    "youtube", "twitch", "twitter", "x-twitter", "linkedin", "google", "steam", "unity", "unreal", "figma",
    "markdown", "git", "git-alt", "golang", "swift", "ubuntu", "debian", "raspberry-pi", "aws", "microsoft",
    "chrome", "firefox", "wordpress", "bootstrap", "sass", "laravel", "symfony", "stack-overflow", "reddit",
    "instagram", "tiktok", "mastodon", "bluesky", "openai", "dev", "itch-io",
}
_ICONE = re.compile(r":(fa[sb]?)-([a-z0-9][a-z0-9-]*):")


def icone(prefixe: str, nom: str) -> str:
    famille = "fab" if prefixe == "fab" or (prefixe == "fa" and nom in MARQUES) else "fas"
    return f'<i class="{famille} fa-{nom}" aria-hidden="true"></i>'


def remplacer_icones(texte_echappe: str) -> str:
    return _ICONE.sub(lambda m: icone(m.group(1), m.group(2)), texte_echappe)


# ─── Coloration syntaxique (côté serveur, sans dépendance) ─────────────────────

_KW = {
    "python": "False None True and as assert async await break class continue def del elif else except finally for "
              "from global if import in is lambda nonlocal not or pass raise return try while with yield match case",
    "js": "const let var function return if else for while do break continue new class extends import from export "
          "default async await try catch finally throw typeof instanceof in of this null undefined true false switch "
          "case yield static get set delete void",
    "bash": "if then else elif fi for while do done case esac function in return export local sudo echo cd source",
    "sql": "select from where and or not insert into values update set delete create table alter add drop index on "
           "join left right inner outer group by order limit offset as null primary key default unique if exists "
           "count sum distinct having union",
    "c": "int char float double void return if else for while do break continue struct switch case default "
         "include define const static unsigned long short public private protected class new try catch throw "
         "using namespace bool true false null this final import package extends implements interface string var "
         "foreach async await virtual override",
    "lua": "local function end if then else elseif for in do while repeat until return nil true false and or not break",
    "css": "",
    "json": "true false null",
}
_BUILTINS = {"print", "len", "range", "open", "str", "int", "float", "dict", "list", "set", "tuple", "self",
             "super", "console", "require", "module", "document", "window", "isinstance", "enumerate", "zip"}
_ALIAS_LANG = {"py": "python", "python3": "python", "javascript": "js", "ts": "js", "typescript": "js", "jsx": "js",
               "tsx": "js", "node": "js", "sh": "bash", "shell": "bash", "zsh": "bash", "console": "bash",
               "cpp": "c", "c++": "c", "csharp": "c", "cs": "c", "java": "c", "go": "c", "rust": "c", "php": "c",
               "kotlin": "c", "luau": "lua", "mysql": "sql", "mariadb": "sql", "sqlite": "sql", "scss": "css"}
_COMMENTAIRES = {"python": [r"#[^\n]*"], "bash": [r"#[^\n]*"], "sql": [r"--[^\n]*", r"/\*[\s\S]*?\*/"],
                 "lua": [r"--\[\[[\s\S]*?\]\]", r"--[^\n]*"], "css": [r"/\*[\s\S]*?\*/"], "json": []}
_CHAINES = [r'"""[\s\S]*?"""', r"'''[\s\S]*?'''", r'[rbfRBF]{0,2}"(?:\\.|[^"\\\n])*"',
            r"[rbfRBF]{0,2}'(?:\\.|[^'\\\n])*'", r"`(?:\\.|[^`\\])*`"]


def langage(lang: str) -> str:
    lang = (lang or "").lower()
    return _ALIAS_LANG.get(lang, lang)


def colorer(code: str, lang: str) -> str:
    """Code -> HTML échappé avec des <span class="tk-k|s|c|n|f|b"> (mot-clé, chaîne, commentaire, nombre, appel, natif)."""
    lang = langage(lang)
    if lang not in _KW:
        return _esc(code)
    commentaires = _COMMENTAIRES.get(lang, [r"//[^\n]*", r"/\*[\s\S]*?\*/"])
    chaines = _CHAINES if lang != "bash" else _CHAINES[2:4]
    motif = re.compile(
        "(?P<c>" + "|".join(commentaires or [r"(?!x)x"]) + ")|(?P<s>" + "|".join(chaines) + ")"
        r"|(?P<n>\b\d[\d_]*(?:\.\d+)?\b)|(?P<w>[A-Za-z_$][\w$]*)"
    )
    mots_cles = set(_KW[lang].split())
    insensible = lang == "sql"
    sortie, pos = [], 0
    for m in motif.finditer(code):
        sortie.append(_esc(code[pos:m.start()]))
        pos = m.end()
        texte = m.group(0)
        if m.lastgroup == "w":
            cle = texte.lower() if insensible else texte
            if cle in mots_cles:
                classe = "k"
            elif texte in _BUILTINS:
                classe = "b"
            elif code[m.end():m.end() + 1] == "(":
                classe = "f"
            else:
                sortie.append(_esc(texte))
                continue
        else:
            classe = m.lastgroup
        sortie.append(f'<span class="tk-{classe}">{_esc(texte)}</span>')
    sortie.append(_esc(code[pos:]))
    return "".join(sortie)


NOMS_LANGAGES = {"python": "Python", "js": "JavaScript", "bash": "Terminal", "sql": "SQL", "c": "Code",
                 "lua": "Lua", "css": "CSS", "json": "JSON", "html": "HTML"}


# ─── Rendu ─────────────────────────────────────────────────────────────────────

ENCADRES = {
    "note": ("note", "fa-circle-info", {"fr": "À noter", "en": "Note"}),
    "info": ("info", "fa-circle-info", {"fr": "Info", "en": "Info"}),
    "astuce": ("astuce", "fa-lightbulb", {"fr": "Astuce", "en": "Tip"}),
    "tip": ("astuce", "fa-lightbulb", {"fr": "Astuce", "en": "Tip"}),
    "attention": ("attention", "fa-triangle-exclamation", {"fr": "Attention", "en": "Warning"}),
    "warning": ("attention", "fa-triangle-exclamation", {"fr": "Attention", "en": "Warning"}),
    "danger": ("danger", "fa-circle-exclamation", {"fr": "Danger", "en": "Danger"}),
    "succes": ("succes", "fa-circle-check", {"fr": "C'est bon", "en": "Done"}),
}

_FENCE = re.compile(r"^(\s{0,3})(`{3,}|~{3,})\s*([^\s`{]*)\s*(.*?)\s*$")
_CONTENEUR = re.compile(r"^\s{0,3}(:{3,})\s*([A-Za-zÀ-ÿ][\w-]*)\s*(.*?)\s*$")
_FIN_CONTENEUR = re.compile(r"^\s{0,3}:{3,}\s*$")
_TITRE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)(?:\s+#+)?\s*$")
_ID_TITRE = re.compile(r"\s*\{#([A-Za-z][\w-]*)\}\s*$")
_REGLE = re.compile(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$")
_LISTE = re.compile(r"^(\s*)([-*+]|\d{1,9}[.)])(\s+|$)(.*)$")
_CITATION = re.compile(r"^\s{0,3}>\s?(.*)$")
_MACRO = re.compile(r"^\s{0,3}@\[([a-z]+)\](?:\(([^)]*)\))?\s*$")
_HTML_DEBUT = re.compile(r"^\s{0,3}<(/?[A-Za-z][\w-]*[\s/>]|/?[A-Za-z][\w-]*$|!--)")
_HTML_LONG = re.compile(r"^\s{0,3}<(script|style|pre|textarea|!--)", re.I)
_SEPARATEUR = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def _indent(ligne: str) -> int:
    return len(ligne) - len(ligne.lstrip(" "))


@dataclass
class Rendu:
    html: str
    sommaire: list = field(default_factory=list)
    mots: int = 0

    @property
    def minutes(self) -> int:
        return max(1, round(self.mots / 220))


class _Moteur:
    def __init__(self, lang: str, articles=None, variables: dict | None = None):
        self.lang = lang if lang in ("fr", "en") else "fr"
        self.articles = articles or (lambda slug, lang: None)
        self.variables = {"annee": str(date.today().year), **(variables or {})}
        self.ids: dict[str, int] = {}
        self.sommaire: list[tuple[str, str]] = []

    # ── En ligne ──────────────────────────────────────────────────────────────

    def inline(self, texte: str) -> str:
        reserve: list[str] = []

        def garder(fragment: str) -> str:
            reserve.append(fragment)
            return _PH.format(len(reserve) - 1)

        s = texte
        # 1. Code en ligne : rien n'y est interprété.
        s = re.sub(r"(`+)(.+?)\1", lambda m: garder("<code>" + _esc(m.group(2).strip()) + "</code>"), s)
        # 2. Variables du site : {{discord}}, {{site}}, {{annee}}.
        s = re.sub(r"\{\{\s*([a-z_]+)\s*\}\}",
                   lambda m: self.variables.get(m.group(1), m.group(0)), s)
        # 3. Liens automatiques <https://…> et HTML en ligne (gardé tel quel).
        s = re.sub(r"<(https?://[^\s<>]+)>",
                   lambda m: garder(f'<a href="{_attr(m.group(1))}" rel="noopener">{_esc(m.group(1))}</a>'), s)
        s = re.sub(r"<!--.*?-->|</?[A-Za-z][\w-]*(?:\s+[^<>]*?)?\s*/?>|&(?:[A-Za-z]{2,8}|#\d{1,6}|#x[\da-fA-F]{1,6});",
                   lambda m: garder(m.group(0)), s)
        # 4. Le reste est du texte : échappé.
        s = _esc(s)
        # 5. Images, puis liens (le texte d'un lien est décoré : gras, icônes…).
        s = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)',
                   lambda m: garder(self._image(m.group(1), html.unescape(m.group(2)), m.group(3))), s)
        s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)',
                   lambda m: garder(self._lien(m.group(1), html.unescape(m.group(2)), m.group(3), garder)), s)
        # 6. Lien vers un autre article : [[slug]] ou [[slug|texte]].
        s = re.sub(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]", lambda m: garder(self._lien_article(m.group(1), m.group(2), garder)), s)
        s = self._decorer(s, garder)
        # Restaurer les fragments réservés (ils peuvent s'imbriquer).
        for _ in range(5):
            if "\x02" not in s:
                break
            s = _PH_RE.sub(lambda m: reserve[int(m.group(1))], s)
        return s

    def _decorer(self, s: str, garder) -> str:
        """Texte déjà échappé : icônes, gras, italique, barré, surligné, retours à la ligne, typographie."""
        s = _ICONE.sub(lambda m: garder(icone(m.group(1), m.group(2))), s)
        s = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w])__(?=\S)(.+?)(?<=\S)__(?![\w])", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])", r"<em>\1</em>", s)
        s = re.sub(r"(?<![\w])_(?=[^\s_])(.+?)(?<=[^\s_])_(?![\w])", r"<em>\1</em>", s)
        s = re.sub(r"~~(?=\S)(.+?)(?<=\S)~~", r"<del>\1</del>", s)
        s = re.sub(r"==(?=\S)(.+?)(?<=\S)==", r"<mark>\1</mark>", s)
        s = re.sub(r"(?: {2,}|\\)\n", "<br>\n", s)
        if self.lang == "fr":
            # Typographie française : espace fine insécable avant ; ! ? et insécable avant : et dans « ».
            s = re.sub(r" ([;!?])(?=\s|$|<)", " \\1", s)
            s = re.sub(r" :(?=\s|$|<)", " :", s)
            s = s.replace("« ", "« ").replace(" »", " »")
        return s

    def _image(self, alt: str, url: str, titre: str | None) -> str:
        if not url_sure(url):
            return _esc(alt)
        t = f' title="{_attr(titre)}"' if titre else ""
        return f'<img src="{_attr(url)}" alt="{_attr(html.unescape(alt))}" loading="lazy" decoding="async"{t}>'

    def _lien(self, texte: str, url: str, titre: str | None, garder) -> str:
        contenu = self._decorer(texte, garder)
        if not url_sure(url):
            return contenu
        externe = url.lower().startswith(("http://", "https://")) and not url.startswith(self.variables.get("site", "\x00"))
        attrs = f' href="{_attr(url)}"' + (f' title="{_attr(titre)}"' if titre else "") + (' rel="noopener"' if externe else "")
        return f"<a{attrs}>{contenu}</a>"

    def _lien_article(self, slug: str, texte: str | None, garder) -> str:
        a = self.articles(slug, self.lang)
        if not a:
            return _esc(texte or slug)
        return f'<a href="{_attr(a["url"])}">{self._decorer(texte, garder) if texte else _esc(a["titre"])}</a>'

    # ── Blocs ─────────────────────────────────────────────────────────────────

    def blocs(self, lignes: list[str], niveau: int = 0) -> list[tuple[str, str]]:
        """Lignes -> [(genre, html)] ; genre = 'h2' pour un titre de section (regroupement en <section>)."""
        sortie: list[tuple[str, str]] = []
        para: list[str] = []
        i, n = 0, len(lignes)

        def vider():
            if para:
                sortie.append(("p", self._paragraphe(para)))
                para.clear()

        while i < n:
            ligne = lignes[i]
            brut = ligne.strip()
            if not brut:
                vider()
                i += 1
                continue

            m = _FENCE.match(ligne)
            if m:
                vider()
                i = self._code(lignes, i, m, sortie)
                continue

            m = _CONTENEUR.match(ligne)
            if m:
                vider()
                i = self._conteneur(lignes, i, m, sortie)
                continue

            m = _MACRO.match(ligne)
            if m:
                vider()
                sortie.append(("macro", self._macro(m.group(1), (m.group(2) or "").strip())))
                i += 1
                continue

            if _HTML_DEBUT.match(ligne) and not para:
                i = self._html_brut(lignes, i, sortie)
                continue

            m = _TITRE.match(ligne)
            if m:
                vider()
                sortie.append(self._titre(len(m.group(1)), m.group(2), niveau))
                i += 1
                continue

            if _REGLE.match(ligne):
                vider()
                sortie.append(("hr", "<hr>"))
                i += 1
                continue

            if _CITATION.match(ligne):
                vider()
                contenu = []
                while i < n and lignes[i].strip() and (_CITATION.match(lignes[i]) or contenu):
                    mc = _CITATION.match(lignes[i])
                    contenu.append(mc.group(1) if mc else lignes[i])
                    i += 1
                interieur = "\n".join(h for _, h in self.blocs(contenu, niveau + 1))
                sortie.append(("bq", f"<blockquote>\n{interieur}\n</blockquote>"))
                continue

            m = _LISTE.match(ligne)
            if m and (m.group(4) or not para) and _indent(ligne) <= 3:
                vider()
                i = self._liste(lignes, i, sortie, niveau)
                continue

            if "|" in ligne and i + 1 < n and _SEPARATEUR.match(lignes[i + 1]) and "-" in lignes[i + 1]:
                vider()
                i = self._tableau(lignes, i, sortie)
                continue

            para.append(ligne.strip() if not ligne.endswith("  ") else ligne.lstrip())
            i += 1
        vider()
        return sortie

    def _paragraphe(self, lignes: list[str]) -> str:
        texte = "\n".join(lignes)
        seule = re.fullmatch(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)', texte.strip())
        if seule:
            alt, url, legende = seule.groups()
            img = self._image(_esc(alt), url, None)
            cap = f"<figcaption>{self.inline(legende)}</figcaption>" if legende else ""
            return f'<figure class="art-figure">{img}{cap}</figure>'
        return f"<p>{self.inline(texte)}</p>"

    def _titre(self, n: int, texte: str, niveau: int) -> tuple[str, str]:
        n = max(2, min(n, 4))                      # le h1 est le titre de l'article (en-tête)
        ident = None
        mi = _ID_TITRE.search(texte)
        if mi:
            ident, texte = mi.group(1), texte[:mi.start()]
        icone_html = ""
        mic = re.match(r"^:(fa[sb]?)-([a-z0-9][a-z0-9-]*):\s*", texte)
        if mic:
            icone_html = f'<span class="art-h-icone">{icone(mic.group(1), mic.group(2))}</span>'
            texte = texte[mic.end():]
        contenu = self.inline(texte)
        brut = _texte_brut(contenu)
        ident = ident or slugifier(brut) or "section"
        if ident in self.ids:
            self.ids[ident] += 1
            ident = f"{ident}-{self.ids[ident]}"
        else:
            self.ids[ident] = 1
        if n == 2 and niveau == 0:
            self.sommaire.append((ident, brut))
        ancre = f'<a class="art-ancre" href="#{ident}" aria-hidden="true" tabindex="-1">#</a>' if niveau == 0 else ""
        genre = "h2" if n == 2 and niveau == 0 else "h"
        return genre, f'<h{n} id="{ident}">{icone_html}{contenu}{ancre}</h{n}>'

    def _code(self, lignes, i, m, sortie) -> int:
        indent, clotures, lang, titre = len(m.group(1)), m.group(2), m.group(3), m.group(4)
        corps = []
        i += 1
        while i < len(lignes):
            fin = lignes[i].strip()
            if fin.startswith(clotures[0] * len(clotures)) and set(fin) == {clotures[0]}:
                i += 1
                break
            ligne = lignes[i]
            corps.append(ligne[indent:] if ligne[:indent].strip() == "" else ligne)
            i += 1
        code = "\n".join(corps)
        lang_norm = langage(lang)
        etiquette = titre or NOMS_LANGAGES.get(lang_norm, lang or "")
        tete = (f'<div class="art-code-tete"><span>{_esc(etiquette)}</span>'
                f'<button type="button" class="art-copier" data-copier>{"Copier" if self.lang == "fr" else "Copy"}</button></div>')
        classe = f' class="language-{_attr(lang_norm)}"' if lang_norm else ""
        sortie.append(("code", f'<div class="art-code">{tete}<pre><code{classe}>{colorer(code, lang)}</code></pre></div>'))
        return i

    def _conteneur(self, lignes, i, m, sortie) -> int:
        genre, argument = m.group(2).lower(), m.group(3)
        interieur, profondeur, en_code = [], 1, None
        i += 1
        while i < len(lignes):
            ligne = lignes[i]
            f = _FENCE.match(ligne)
            if en_code:
                if ligne.strip().startswith(en_code) and set(ligne.strip()) == {en_code[0]}:
                    en_code = None
            elif f:
                en_code = f.group(2)
            elif _CONTENEUR.match(ligne):
                profondeur += 1
            elif _FIN_CONTENEUR.match(ligne):
                profondeur -= 1
                if profondeur == 0:
                    i += 1
                    break
            interieur.append(ligne)
            i += 1
        sortie.append(("bloc", self._bloc(genre, argument, interieur)))
        return i

    def _rendu_interne(self, lignes: list[str]) -> str:
        return "\n".join(h for _, h in self.blocs(lignes, niveau=1))

    def _bloc(self, genre: str, argument: str, lignes: list[str]) -> str:
        if genre == "html":
            return "\n".join(lignes)
        if genre in ENCADRES:
            classe, ico, titres = ENCADRES[genre]
            titre = self.inline(argument) if argument else titres[self.lang]
            return (f'<aside class="art-note art-note-{classe}" role="note">'
                    f'<p class="art-note-titre">{icone("fas", ico[3:])} {titre}</p>\n{self._rendu_interne(lignes)}</aside>')
        if genre == "etapes":
            rendu = self._rendu_interne(lignes)
            rendu = re.sub(r"^<(ol|ul)(\s|>)", r'<ol class="art-etapes"\2', rendu, count=1)
            rendu = re.sub(r"</ul>\s*$", "</ol>", rendu)
            return rendu
        if genre == "cartes":
            cartes, courante = [], None
            for ligne in lignes:
                if re.match(r"^\s{0,3}###\s", ligne):
                    courante = [ligne]
                    cartes.append(courante)
                elif courante is not None:
                    courante.append(ligne)
                elif ligne.strip():
                    courante = [ligne]
                    cartes.append(courante)
            colonnes = argument if argument in ("2", "3", "4") else "auto"
            corps = "".join(f'<div class="art-carte">{self._rendu_interne(c)}</div>' for c in cartes)
            return f'<div class="art-cartes art-cartes-{colonnes}">{corps}</div>'
        if genre == "boutons":
            return self._boutons(lignes)
        if genre == "details":
            titre = self.inline(argument) if argument else ("Détails" if self.lang == "fr" else "Details")
            return f'<details class="art-details"><summary>{titre}</summary>\n{self._rendu_interne(lignes)}</details>'
        if genre == "chiffres":
            cases = []
            for ligne in lignes:
                if "|" in ligne:
                    valeur, libelle = ligne.split("|", 1)
                    cases.append(f'<div><strong>{self.inline(valeur.strip())}</strong><span>{self.inline(libelle.strip())}</span></div>')
            return f'<div class="art-chiffres">{"".join(cases)}</div>'
        if genre == "colonnes":
            parts, courante = [], []
            for ligne in lignes:
                if ligne.strip() == "+++":
                    parts.append(courante)
                    courante = []
                else:
                    courante.append(ligne)
            parts.append(courante)
            return '<div class="art-colonnes">' + "".join(f"<div>{self._rendu_interne(p)}</div>" for p in parts) + "</div>"
        if genre == "centre":
            return f'<div class="art-centre">{self._rendu_interne(lignes)}</div>'
        # Bloc inconnu : une <div> à son nom, stylable depuis un bloc :::html (<style>).
        return f'<div class="art-bloc art-bloc-{_attr(slugifier(genre))}">{self._rendu_interne(lignes)}</div>'

    def _boutons(self, lignes: list[str]) -> str:
        trouves = []
        for ligne in lignes:
            for m in re.finditer(r"\[([^\]]+)\]\(([^)\s]+)\)(\{\.?([a-z]+)\})?", ligne):
                url = re.sub(r"\{\{\s*([a-z_]+)\s*\}\}", lambda v: self.variables.get(v.group(1), v.group(0)), m.group(2))
                if url_sure(url):
                    trouves.append((m.group(1), url, m.group(4) if m.group(4) in ("primaire", "secondaire") else None))
        # Sans {.primaire} explicite, le premier bouton est le principal ; sinon les autres restent secondaires.
        primaire_pris = any(style == "primaire" for _, _, style in trouves)
        liens = []
        for texte, url, style in trouves:
            if style is None:
                style = "secondaire" if primaire_pris else "primaire"
                primaire_pris = True
            externe = url.startswith(("http://", "https://")) and not url.startswith(self.variables.get("site", "\x00"))
            rel = ' rel="noopener"' if externe else ""
            liens.append(f'<a class="art-bouton art-bouton-{style}" href="{_attr(url)}"{rel}>{self.inline(texte)}</a>')
        return f'<p class="art-boutons">{"".join(liens)}</p>'

    def _macro(self, nom: str, arg: str) -> str:
        if nom == "sommaire":
            return "\x00SOMMAIRE\x00"
        if nom == "youtube" and re.fullmatch(r"[\w-]{6,20}", arg):
            return (f'<div class="art-video"><iframe src="https://www.youtube-nocookie.com/embed/{arg}" title="YouTube" '
                    'loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>')
        if nom == "article":
            a = self.articles(arg, self.lang)
            if a:
                return (f'<a class="art-lien-article" href="{_attr(a["url"])}"><span class="art-lien-article-sur">'
                        f'{"À lire aussi" if self.lang == "fr" else "Read also"}</span><strong>{_esc(a["titre"])}</strong>'
                        f'<span>{_esc(a.get("description") or "")}</span></a>')
            return ""
        if nom == "discord":
            invite = self.variables.get("discord", "")
            texte = arg or ("Rejoindre le Discord DevHub" if self.lang == "fr" else "Join the DevHub Discord")
            return (f'<p class="art-boutons"><a class="art-bouton art-bouton-primaire" href="{_attr(invite)}" rel="noopener">'
                    f'{icone("fab", "discord")} {_esc(texte)}</a></p>')
        return f"<!-- macro inconnue : {_esc(nom)} -->"

    def _html_brut(self, lignes, i, sortie) -> int:
        bloc = []
        long = _HTML_LONG.match(lignes[i])
        if long:
            fin = "-->" if long.group(1) == "!--" else f"</{long.group(1).lower()}>"
            while i < len(lignes):
                bloc.append(lignes[i])
                i += 1
                if fin in bloc[-1].lower():
                    break
        else:
            while i < len(lignes) and lignes[i].strip():
                bloc.append(lignes[i])
                i += 1
        sortie.append(("html", "\n".join(bloc)))
        return i

    def _liste(self, lignes, i, sortie, niveau) -> int:
        premier = _LISTE.match(lignes[i])
        base = _indent(lignes[i])
        ordonnee = premier.group(2)[0].isdigit()
        items: list[list[str]] = []
        lache = False
        n = len(lignes)
        decalage = 0
        while i < n:
            ligne = lignes[i]
            m = _LISTE.match(ligne)
            if m and abs(_indent(ligne) - base) <= 1 and m.group(2)[0].isdigit() == ordonnee:
                espaces = len(m.group(3)) if m.group(3) else 1
                decalage = _indent(ligne) + len(m.group(2)) + (espaces if espaces <= 4 else 1)
                items.append([m.group(4)])
                i += 1
                continue
            if not ligne.strip():
                # Une ligne vide continue la liste si la suite est un item ou du contenu indenté.
                j = i + 1
                while j < n and not lignes[j].strip():
                    j += 1
                if j < n and (_indent(lignes[j]) >= decalage or
                              ((mm := _LISTE.match(lignes[j])) and abs(_indent(lignes[j]) - base) <= 1
                               and mm.group(2)[0].isdigit() == ordonnee)):
                    lache = True
                    items[-1].append("")
                    i += 1
                    continue
                break
            if _indent(ligne) >= decalage:
                items[-1].append(ligne[decalage:])
                i += 1
                continue
            precedente = items[-1][-1] if items[-1] else ""
            if precedente.strip() and not (m or _TITRE.match(ligne) or _FENCE.match(ligne) or _CONTENEUR.match(ligne)
                                           or _FIN_CONTENEUR.match(ligne) or _CITATION.match(ligne)):
                items[-1].append(ligne.strip())       # continuation paresseuse d'un paragraphe
                i += 1
                continue
            break

        html_items = []
        for item in items:
            coche = ""
            mt = re.match(r"^\[([ xX])\]\s+", item[0]) if item else None
            if mt:
                item[0] = item[0][mt.end():]
                coche = f'<input type="checkbox" disabled{" checked" if mt.group(1).lower() == "x" else ""}> '
            rendu = self.blocs(item, niveau + 1)
            if not lache and rendu and rendu[0][0] == "p":
                premier_html = rendu[0][1][3:-4]
                rendu = [("p", premier_html)] + rendu[1:]
            html_items.append("<li>" + coche + "\n".join(h for _, h in rendu) + "</li>")
        balise = "ol" if ordonnee else "ul"
        debut = ""
        if ordonnee:
            num = int(re.match(r"\d+", premier.group(2)).group(0))
            debut = f' start="{num}"' if num != 1 else ""
        sortie.append(("liste", f"<{balise}{debut}>\n" + "\n".join(html_items) + f"\n</{balise}>"))
        return i

    def _tableau(self, lignes, i, sortie) -> int:
        def cellules(ligne: str) -> list[str]:
            l = ligne.strip()
            if l.startswith("|"):
                l = l[1:]
            if l.endswith("|") and not l.endswith("\\|"):
                l = l[:-1]
            return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l)]

        entete = cellules(lignes[i])
        aligns = []
        for c in cellules(lignes[i + 1]):
            gauche, droite = c.startswith(":"), c.endswith(":")
            aligns.append("center" if gauche and droite else "right" if droite else "left" if gauche else "")
        i += 2
        corps = []
        while i < len(lignes) and lignes[i].strip() and "|" in lignes[i]:
            corps.append(cellules(lignes[i]))
            i += 1

        def cel(balise, texte, k):
            a = aligns[k] if k < len(aligns) else ""
            style = f' style="text-align:{a}"' if a else ""
            return f"<{balise}{style}>{self.inline(texte)}</{balise}>"

        thead = "<tr>" + "".join(cel("th", c, k) for k, c in enumerate(entete)) + "</tr>"
        lignes_html = []
        for ligne in corps:
            ligne = (ligne + [""] * len(entete))[:len(entete)]
            lignes_html.append("<tr>" + "".join(cel("td", c, k) for k, c in enumerate(ligne)) + "</tr>")
        sortie.append(("table", f'<div class="art-table"><table><thead>{thead}</thead><tbody>{"".join(lignes_html)}</tbody></table></div>'))
        return i


def rendre(source: str, lang: str = "fr", articles=None, variables: dict | None = None) -> Rendu:
    """Source DevHub Markdown -> Rendu (HTML regroupé en sections, sommaire, nombre de mots)."""
    moteur = _Moteur(lang, articles, variables)
    texte = (source or "").replace("\r\n", "\n").replace("\r", "\n").replace("\t", "    ")
    blocs = moteur.blocs(texte.split("\n"))

    sections, courante = [], []
    for genre, fragment in blocs:
        if genre == "h2" and courante:
            sections.append(courante)
            courante = []
        courante.append((genre, fragment))
    if courante:
        sections.append(courante)
    morceaux = []
    for s in sections:
        classe = "art-section" if s[0][0] == "h2" else "art-section art-intro"
        morceaux.append(f'<section class="{classe}">\n' + "\n".join(f for _, f in s) + "\n</section>")
    corps = "\n".join(morceaux)

    if "\x00SOMMAIRE\x00" in corps:
        titre = "Sommaire" if moteur.lang == "fr" else "Contents"
        items = "".join(f'<li><a href="#{_attr(i)}">{_esc(t)}</a></li>' for i, t in moteur.sommaire)
        corps = corps.replace("\x00SOMMAIRE\x00", f'<nav class="art-sommaire" aria-label="{titre}"><p>{titre}</p><ol>{items}</ol></nav>')
    mots = len(re.findall(r"\w+", _texte_brut(re.sub(r"<(script|style)[\s\S]*?</\1>", "", corps))))
    return Rendu(html=corps, sommaire=moteur.sommaire, mots=mots)


def rendre_ligne(texte: str, lang: str = "fr", variables: dict | None = None) -> str:
    """Une ligne (chapeau, pastille, surtitre) : en ligne seulement, pas de paragraphe."""
    return _Moteur(lang, None, variables).inline(texte or "")


# ─── Aide affichée dans l'éditeur ──────────────────────────────────────────────

AIDE = [
    ("Titres", "## :fa-lightbulb: Titre de section\n### Sous-titre", "Chaque ## ouvre une section. L'icône est facultative."),
    ("Texte", "**gras**, *italique*, ~~barré~~, ==surligné==, `code`", ""),
    ("Liens", "[texte](https://exemple.fr)\n[[slug-d-un-article]] ou [[slug|texte]]", "[[…]] : lien vers un autre article, dans la bonne langue."),
    ("Images", '![texte alternatif](/media/articles/image.webp "Légende")', "Seule sur sa ligne : image avec légende. Bouton « Image » pour téléverser."),
    ("Listes", "- point\n- point\n  - sous-point\n\n1. premier\n2. second\n\n- [x] fait\n- [ ] à faire", ""),
    ("Citation", "> Une phrase citée.", ""),
    ("Tableau", "| Colonne | Valeur |\n|---|---:|\n| A | 10 |", ":--- à gauche, :---: centré, ---: à droite."),
    ("Code", "```python bot.py\nprint(\"Bonjour\")\n```", "Langage puis nom de fichier (facultatif). Coloré automatiquement."),
    ("Encadrés", ":::astuce\nTexte.\n:::\n\n:::attention Titre perso\nTexte.\n:::", "note, info, astuce, attention, danger, succes."),
    ("Étapes", ":::etapes\n1. **Crée un compte.** Explication.\n2. **Clone le dépôt.**\n:::", "Liste numérotée en grandes étapes."),
    ("Cartes", ":::cartes 3\n### :fa-code: Titre\nTexte.\n### Autre carte\nTexte.\n:::", "Chaque ### ouvre une carte ; 2, 3 ou 4 colonnes."),
    ("Boutons", ":::boutons\n[:fab-discord: Rejoindre]({{discord}})\n[Le dépôt](https://github.com/…)\n:::", "Le premier est plein ; {.primaire} ou {.secondaire} après le lien pour choisir."),
    ("Chiffres clés", ":::chiffres\n500 | XP au niveau 10\n21 j | de fenêtre glissante\n:::", ""),
    ("Repli", ":::details Une question ?\nLa réponse.\n:::", "Bloc qui s'ouvre au clic (FAQ)."),
    ("Colonnes", ":::colonnes\nGauche.\n+++\nDroite.\n:::", ""),
    ("Centré", ":::centre\n## Prêt ?\n:::", ""),
    ("Spéciaux", "@[sommaire]\n@[youtube](ID_VIDEO)\n@[article](slug)\n@[discord]", "Sommaire des ##, vidéo, carte vers un article, bouton Discord."),
    ("Variables", "{{discord}} {{site}} {{annee}}", "Invitation Discord, adresse du site, année en cours."),
    ("Icônes", ":fa-rocket: :fab-github: :fa-discord:", "Noms Font Awesome 6 (solid et marques)."),
    ("HTML", "<div class=\"perso\">…</div>\n\n:::html\n<style>.perso{color:red}</style>\n:::", "Une ligne qui commence par une balise est gardée telle quelle ; :::html pour un bloc entier."),
]
