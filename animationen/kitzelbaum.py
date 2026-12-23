"""Der Christbaum ist furchtbar kitzlig, sooft ihm das Kind eine Kugel anhängt, kichert er und schüttelt sie wieder ab. Da streichelt ihn die Maus, bis er einschläft, leise hängen sie alle Kugeln auf, und als er aufwacht und sich so schön sieht, strahlt er mit allen Lichtern."""
from szene import szene
from _beiwerk import frage
from _buehne import huepft
from _figurinen import bogen, kind
from _form import tannenbaum
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _stell import zimmer, zu
from _zutaten import zett

NAME = "kitzelbaum"
TITEL = "Der kitzlige Christbaum"
MODELL = "Opus 5.6"

WAND = (92, 40, 104)
KUGELN = ((255, 60, 80), (255, 215, 60), (90, 180, 255), (255, 130, 220), (255, 150, 50), (130, 240, 150))
AM_BAUM = ((-3, 5), (3, 5), (-5, 8), (5, 8), (-7, 11), (7, 11))   # Plätze zur Mitte des Baums
AM_BODEN = (3, 7, 18, 53, 62, 21)                       # hier liegen die Kugeln nach dem Schütteln
BX, KX = 32, 12
WUERFE = ((16, 0), (56, 2), (92, 1))                    # Beginn, Kugel
STREICHELT, SCHLAEFT, HAENGT, WACHT, STRAHLT, ENDE = 126, 146, 152, 206, 214, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 100, 60), (110, 60, 40))
    for b in (bild, leer):
        b.rechteck(BX - 1, 13, 3, 1, (150, 92, 54))


def kugel(b, x, y, farbe):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 2, 2, farbe)
    b.setze(x - 1, y - 1, (255, 255, 255))


def lachen(f):
    """Lacht der Baum gerade? Liefert das Bild seit Beginn des Kicherns oder None."""
    for t, _ in WUERFE:
        if t + 10 <= f < t + 34:
            return f - t - 10
    return None


def extra(bild, f, leer):
    u = lachen(f)
    dx = (1 if (f // 2) % 2 else -1) if u is not None else 0
    tannenbaum(bild, BX + dx, 1, 12, stamm=False)
    x = BX + dx
    k, w = (10, 30, 26), (255, 255, 255)
    # das Gesicht
    if u is not None:
        for s in (-4, 2):
            bild.setze(x + s, 7, k)
            bild.setze(x + s + 1, 6, k)
            bild.setze(x + s + 2, 7, k)
        bild.rechteck(x - 2, 9, 5, 2, (120, 14, 44))
        bild.rechteck(x - 1, 10, 3, 1, (255, 110, 130))
    elif SCHLAEFT <= f < WACHT:
        bild.rechteck(x - 4, 7, 3, 1, k)
        bild.rechteck(x + 2, 7, 3, 1, k)
        bild.rechteck(x - 1, 10, 3, 1, k)
    else:
        froh = f >= STRAHLT
        muede = STREICHELT <= f < SCHLAEFT
        for s in (-3, 2):
            if zu(f, 50, 8) and not muede:
                bild.rechteck(x + s, 7, 2, 1, k)
            else:
                bild.rechteck(x + s, 6 + (1 if muede else 0), 2, 2 - (1 if muede else 0), w)
                bild.setze(x + s + (0 if f < STREICHELT else 1), 7, k)
        bild.rechteck(x - 1, 10, 3, 1, k)
        bild.setze(x - 2, 9, k)
        bild.setze(x + 2, 9, k)
        if froh:
            bild.rechteck(x - 1, 10, 3, 1, (255, 90, 120))
    # die Kugeln
    for n, farbe in enumerate(KUGELN):
        ax, ay = BX + AM_BAUM[n][0], AM_BAUM[n][1] + 1
        bx, by = AM_BODEN[n], 13
        t = next((t for t, m in WUERFE if m == n), None)
        th = HAENGT + 8 * n
        if t is not None and f < t:
            px, py = (KX + 5, 11) if t - 12 <= f else (None, None)
        elif t is not None and f < t + 8:
            px, py = bogen((f - t) / 8, KX + 5, 10, ax, ay, 0.5)
        elif t is not None and f < t + 14:
            px, py = ax + dx, ay
        elif t is not None and f < t + 28:              # abgeschüttelt
            px, py = bogen((f - t - 14) / 14, ax, ay, bx, by, 1.5)
        elif t is None and f < WUERFE[0][0]:
            px, py = bx, by
        elif f < th:
            px, py = bx, by
        elif f < th + 10:                               # leise zurück an den Baum
            px, py = bogen((f - th) / 10, bx, by, ax, ay, 0.8)
        else:
            px, py = ax, ay
        if px is not None:
            if f >= STRAHLT and (f // 9 + n) % 3 == 0:
                farbe = tuple(min(255, c + 90) for c in farbe)
            kugel(bild, px, py, farbe)
    if f >= STRAHLT:                                    # Stern und Lichter
        for q, (sx, sy) in enumerate(((0, 0), (1, 1), (-1, 1), (0, 1), (0, 2))):
            bild.setze(BX + sx, sy, (255, 235, 110))
        for q, (sx, sy) in enumerate(((-1, 3), (1, 4), (-7, 10), (7, 10), (0, 12), (-4, 12), (4, 12))):
            if (f // 7 + q) % 2:
                bild.setze(BX + sx, sy, (255, 255, 190))
        funkeln(bild, f, BX, 1, (255, 240, 150), 6)
        herzen(bild, f, STRAHLT + 8, ((18, 5), (46, 5)))
    # das Kind
    leise = HAENGT <= f < WACHT
    sprung = huepft(f, 2, 9) if f >= STRAHLT else 0
    kind(bild, KX, 13 - sprung, f, froh=f >= STRAHLT)
    if any(t + 28 <= f < t + 40 for t, _ in WUERFE[1:]):
        frage(bild, KX + 4, 0)
    # die Maus streichelt den Baum
    if STREICHELT - 14 <= f:
        ziel = 44
        if f < STREICHELT:
            mx = 58 - (58 - ziel) * (f - STREICHELT + 14) / 14
        else:
            mx = ziel
        if STREICHELT <= f < SCHLAEFT:
            mx -= (f // 5) % 2
        maus(bild, mx + (4 if f >= HAENGT + 24 else 0), 13 - (huepft(f + 4, 2, 9) if f >= STRAHLT else 0), f, links=True)
    else:
        maus(bild, 58, 13, f, links=True)
    if SCHLAEFT <= f < WACHT:
        zett(bild, f, 45, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
