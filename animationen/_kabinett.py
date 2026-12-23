"""Figuren und Kniffe der vierundvierzigsten Welle in hellen Farben: Bär von der Seite, Nussknacker, Esel am Seil, Dämmerlicht und feste Bahnen."""
from _form import mal
from _stell import mischen, zu

BAERSEIT = ["....bb..bb", "...bbbbbbb", "...bbbkbbk", "..bbbbbbnn", "..bbbbbbnk", ".bbbbbbbbb", "bbbbbbbbbb", "bbbbbbbbbb", "bbbboobbbb", ".bbboobbb.", ".bbb..bbb."]
BSF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "r": (220, 50, 80)}
NUSSKNACKER = ["..bbbb..", "..bbbb..", ".yyyyyy.", ".hhhhhh.", ".hkhhkh.", ".hhhhhh.", ".hhhhhh.", ".wwwwww.", ".rrrrrr.", "rryrryrr", "rrryyrrr", ".rrrrrr.", ".dd..dd."]
NKF = {"b": (40, 70, 200), "y": (255, 205, 50), "h": (250, 200, 160), "k": (24, 16, 50), "w": (255, 255, 255), "r": (235, 45, 60), "d": (60, 40, 110)}


def baerseit(b, x, y, f, links=False, geht=False, zu_=False, froh=False, isst=False, farben=None):
    """Bär von der Seite, 10 breit und 11 hoch, schaut nach rechts."""
    z = list(BAERSEIT)
    if zu_ or zu(f, 50, 24) or froh and (f // 10) % 2:
        z[2] = "...bbbnbbn"
    if isst and (f // 4) % 2:
        z[4] = "..bbbbbbkk"
    if geht and (f // 4) % 2:
        z[-1] = "..bbbbbb.."
    mal(b, x, y, z, {**BSF, **(farben or {})}, links)


def nussknacker(b, x, y, f, offen=False, zu_=False):
    """Nussknacker von vorn ohne Schnurrbart, 8 breit und 13 hoch; der Bart gehört in Zeile y-6."""
    z = list(NUSSKNACKER)
    if zu_ or zu(f, 54, 12):
        z[4] = ".hhhhhh."
    if offen:
        z[7] = ".wkkkkw."
        z[8] = ".wwwwww."
    mal(b, x, y, z, NKF)


def _grob(c, s):
    return tuple(min(255, round(v / s) * s) for v in c)


def wenig_farben(bilder, schritt=20, rand=8):
    """Rundet die Farben beim Ein- und Ausblenden (je rand Bilder), damit die Palette unter 256 Farben bleibt."""
    def weniger():
        alle = bilder()
        for b in alle[1:rand] + alle[-rand:-1]:
            b.px = [[_grob(c, schritt) for c in z] for z in b.px]
        return alle
    return weniger


def daemmer(b, p, farbe=(4, 6, 34)):
    """Das ganze Bild abdunkeln: p = 0 (hell) bis 1 (ganz in der dunklen Farbe)."""
    if p <= 0:
        return
    p = round(p * 8) / 8
    b.px = [[_grob(mischen(c, farbe, p), 12) for c in z] for z in b.px]


def stufen(p, n=5):
    """Auf n Stufen gerundet, damit wenige Farben entstehen."""
    return round(p * n) / n


def wisch(bild, neu, p):
    """Szenenwechsel: von links her deckt das Bild neu das alte zu, p = 0 bis 1."""
    k = round(64 * p)
    for alt, z in zip(bild.px, neu.px):
        alt[:k] = z[:k]
    if 0 < k < 64:
        for z in bild.px:
            z[k - 1] = (255, 255, 255)


def geneigt(ziel, quelle, neigung, mitte=32):
    """Zeichnet das Bild quelle spaltenweise verschoben auf ziel: positive Neigung = rechts tiefer."""
    for x in range(64):
        d = round((x - mitte) * neigung)
        for y in range(16):
            q = min(15, max(0, y - d))
            ziel.px[y][x] = quelle.px[q][x]
