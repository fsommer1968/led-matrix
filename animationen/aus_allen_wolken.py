"""Der kleine Bär döst auf einer dicken weißen Wolke, da schneit sie sich leer, und er fällt hindurch auf die graue, und die regnet sich leer, und er fällt weiter auf die rosarote. Auch die löst sich auf, und endlich landet er ganz weich auf der allerletzten, da streckt sie den Kopf heraus, denn es ist ein Schaf, und es trägt ihn einfach davon."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import SCHATTEN, SCHNEE, weich
from _form import mal
from _fundgrube import SCHAF
from _raffen import gerafft
from _sammelsurium import baerchen
from _schwenk import Blick
from _truhe import gross
from _zutaten import zett

NAME = "aus_allen_wolken"
TITEL = "Aus allen Wolken gefallen"
MODELL = "Opus 5.6"

HIMMEL = (72, 132, 224)
KX, TIEF = 32, 21                                       # Abstand der Wolken in Zeilen
FARBEN = (((255, 255, 255), (206, 220, 250)), ((92, 96, 150), (62, 66, 116)), ((255, 170, 205), (240, 120, 175)))
# je Wolke: löst sich auf ab …, weg bei …, gelandet bei …
ZEITEN = ((26, 50, 68), (80, 104, 122), (132, 152, 172))
KOPF, GEHT, ENDE = 184, 206, 254


def fuss(f):
    """Bühnenzeile, auf der der Bär sitzt."""
    y = 9.0
    for k, (_, weg, da) in enumerate(ZEITEN):
        y += (TIEF if k < 2 else TIEF - 3) * weich(f, weg, da)
    return y


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


WOLKE = ["......wwwww.............", "....wwwwwwwww..wwww.....", "..wwwwwwwwwwwwwwwwwwww..", "wwwwwwwwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwwwwwwww", ".dddddddddddddddddddddd."]


def wolke(b, x, y, p, farben):
    """Wolke, die mit p schrumpft; ihre Oberseite liegt auf Zeile y."""
    if p > 0.05:
        gross(b, x, y + max(1, round(6 * p)) - 1, WOLKE, {"w": farben[0], "d": farben[1]}, p)


def schaf(b, x, y, f, kopf, geht):
    """Erst nur ein weißes Wölkchen, dann streckt es Kopf und Beine heraus; schaut nach rechts."""
    z = list(SCHAF)
    if geht and (f // 4) % 2:
        z[-1] = "...kk..kk."
    if not kopf:                                        # liegt noch als Wölkchen im Schnee
        z = ["..wwwwww..", ".wwwwwwww.", "wwwwwwwwww", "wwwwwwwwww", "wwwwwwwwww", ".wwwwwwww."]
    elif f % 40 < 3:
        z[3] = z[3].replace("e", "k")
    mal(b, x, y, z, {"w": (255, 255, 255), "k": (96, 84, 150), "e": (255, 255, 255)}, True)


def extra(bild, f, leer):
    fy = fuss(f)
    unten = 9 + 3 * TIEF - 3                            # hier landet er auf dem Schaf
    dy = fy - 9 + 3 * weich(f, ZEITEN[2][1], ZEITEN[2][2])     # unten ist er drei Zeilen höher im Bild
    b = Blick(bild, 0, dy)
    boden = unten + 8                                   # die Wiese liegt acht Zeilen tiefer
    b.rechteck(0, boden, 64, 1, SCHNEE)
    b.rechteck(0, boden + 1, 64, 6, SCHATTEN)
    for k, (x, y) in enumerate(((8, 6), (54, 18), (12, 33), (50, 47), (10, 52))):       # kleine Wölkchen zum Vorbeifallen
        b.rechteck(x, y, 6, 1, (150, 190, 245))
        b.rechteck(x + 1, y - 1, 3, 1, (150, 190, 245))
    for k, (ab, weg, _) in enumerate(ZEITEN):
        p = 1 - 0.7 * weich(f, ab, weg) if f < weg else 0
        wy = 9 + TIEF * k
        if ab <= f < weg + 10:                          # Schnee, Regen und rosa Glitzer
            for j in range(9):
                u = (f - ab + 5 * j) % 14
                x = KX - 8 + 2 * j
                if f - u >= ab and f - u < weg - 2:
                    y = wy + 6 + u * (0.45 if k != 1 else 0.7)
                    if k == 1:
                        b.rechteck(x, round(y), 1, 2, (170, 220, 255))
                    else:
                        b.setze(x + (round(math.sin(u * 0.6 + j)) if k == 0 else 0), y, (255, 255, 255) if k == 0 else (255, 200, 225))
        if p:
            wolke(b, KX, wy, p, FARBEN[k])
    # das Schaf
    sx = KX + 46 * weich(f, GEHT, ENDE + 20) if f >= GEHT else KX
    federt = 1 if ZEITEN[2][2] <= f < ZEITEN[2][2] + 5 else 0
    kopf = f >= KOPF
    schaf(b, sx, boden - 1, f, kopf, f >= GEHT)
    # der Bär
    faellt = any(weg <= f < da for _, weg, da in ZEITEN)
    bx = sx - 1 if f >= KOPF - 4 else KX
    sitzt = 1 if ZEITEN[2][1] + 14 <= f < KOPF else 0   # bis das Schaf aufsteht, liegt es eine Zeile tiefer
    baerchen(b, bx, fy + max(federt, sitzt), f, zu_=f < 34 or f > GEHT + 6, staunt=faellt or 40 <= f < 50)
    if f < 30:
        zett(bild, f, KX + 7, 4)
    for k, (ab, weg, da) in enumerate(ZEITEN):
        if ab + 12 <= f < weg + 4:
            ausruf(bild, KX - 8, 1)
    if faellt:                                          # Fahrtwind
        for k, x in enumerate((KX - 7, KX + 7, KX - 10, KX + 10)):
            y = (3 * k - f * 2) % 16
            bild.rechteck(x, y, 1, 3, (190, 215, 255))
    if KOPF + 4 <= f < GEHT + 14:
        herz(bild, KX + 13, 2 - (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
