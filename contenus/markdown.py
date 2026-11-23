"""
Mini-Markdown sûr pour les annonces et projets venus de Discord (port de
l'ancien includes/markdown.php) : titres #, listes -, blocs ```, gras,
italique, code et liens http(s). Tout le reste est échappé.
"""
import html
import re

_LIEN = re.compile(r"\[(.*?)\]\((https?://[^\s)]+)\)")


def plain_title(titre) -> str:
    """Titre sans balisage Markdown (pour les <h3> et les <title>)."""
    texte = str(titre or "")
    texte = _LIEN.sub(r"\1", texte)
    texte = re.sub(r"(`+)(.*?)\1", r"\2", texte)
    texte = re.sub(r"(\*\*|__)(.*?)\1", r"\2", texte)
    texte = re.sub(r"(\*|_)(.*?)\1", r"\2", texte)
    return re.sub(r"\s+", " ", texte.strip())


def inline(texte) -> str:
    """Balisage en ligne -> HTML échappé (liens, code, gras, italique)."""
    s = html.escape(str(texte or ""), quote=True)

    def lien(m):
        url = html.unescape(m.group(2))
        if not re.match(r"^https?://[^\s<>\"']+$", url):
            return m.group(1)
        return f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>'

    s = _LIEN.sub(lien, s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(.+?)\*(?!\*)", r"<em>\1</em>", s)
    return s


def rendre(markdown) -> str:
    """Markdown -> HTML (paragraphes, titres h1-h3, listes, blocs de code)."""
    out = []
    in_code = in_list = False
    for ligne in re.split(r"\r\n|\r|\n", str(markdown or "")):
        if re.match(r"^\s*```", ligne):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append("</code></pre>" if in_code else "<pre><code>")
            in_code = not in_code
            continue
        if in_code:
            out.append(html.escape(ligne, quote=True))
            continue
        if ligne.strip() == "":
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        m = re.match(r"^\s*[-*]\s+(.+)$", ligne)
        if m:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + inline(m.group(1)) + "</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        m = re.match(r"^\s*(#{1,3})\s+(.+)$", ligne)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>" + inline(m.group(2)) + f"</h{n}>")
            continue
        out.append("<p>" + inline(ligne) + "</p>")
    if in_list:
        out.append("</ul>")
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def extrait(markdown, max_chars: int = 220) -> str:
    """Texte brut tronqué (HTML échappé, sauts de ligne en <br>), pour les cartes."""
    texte = html.unescape(re.sub(r"<[^>]+>", "", rendre(markdown)))
    texte = re.sub(r"\s+", " ", texte.strip())
    if max_chars > 0 and len(texte) > max_chars:
        texte = texte[:max_chars].rstrip() + "..."
    return html.escape(texte, quote=True).replace("\n", "<br>")
