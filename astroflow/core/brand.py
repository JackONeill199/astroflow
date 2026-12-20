"""AstroFlow-Zeichen als Rasterbild für Stellen ohne SVG-Renderer (Infobereich, Teilen-Karte, Windows-/Linux-Symbol).

Vorlage sind `static/icon.svg` (detailliert) und `static/icon-small.svg` (vereinfacht für kleine Größen); daraus gerendert liegen
`static/icon-512.png` und `static/icon-64.png` bei. Bei einer Änderung am Logo beide PNGs neu erzeugen.
"""
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "static"
SMALL_MAX = 48          # bis zu dieser Größe die vereinfachte Fassung (feine Arme und Sterne verschwimmen sonst)


def icon(px: int):
    """Logo als RGBA-Bild der Kantenlänge `px`."""
    from PIL import Image
    src = STATIC / ("icon-64.png" if px <= SMALL_MAX else "icon-512.png")
    img = Image.open(src).convert("RGBA")
    return img if img.size == (px, px) else img.resize((px, px), Image.LANCZOS)
