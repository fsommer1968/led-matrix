"""Der Nikolaus findet vor der Tür einen großen roten Stiefel und wirft eine Nuss hinein, da geht im Stiefel ein Licht an, ein Fensterchen springt auf, und die Maus in der Schlafmütze wirft ihm die Nuss zurück, denn sie wohnt darin. Er entschuldigt sich und stellt ihr leise ein winziges Päckchen vor die kleine Stiefeltür."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _requisiten import SANTA, santa

NAME = "stiefelhaus"
TITEL = "Im Stiefel wohnt schon jemand"
MODELL = "Opus 5.6"

HIMMEL = (24, 34, 104)
ROT, ROT_D, PELZ, SOHLE = (226, 40, 54), (160, 20, 50), (245, 246, 255), (120, 84, 130)
SX = 38                                                 # linke Spalte des Schafts
KOMMT, WIRFT, DRIN, LICHT, AUF, ZURUECK, GETROFFEN, STELLT, ZU, SCHLEICHT, FINDET, ENDE = 34, 44, 58, 64, 74, 92, 106, 128, 134, 158, 190, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((6, 2), (24, 4), (57, 2), (62, 6)):
            b.setze(x, y, (190, 205, 250))
        stiefel(b)


def stiefel(b):
    """Großer Nikolausstiefel: Schaft mit Pelzrand, runde Spitze nach rechts, Absatz und Sohle."""
    b.rechteck(SX, 4, 11, 9, ROT)
    b.rechteck(SX + 11, 9, 2, 4, ROT)
    b.rechteck(SX + 13, 8, 7, 5, ROT)
    b.rechteck(SX + 20, 9, 2, 4, ROT)
    b.rechteck(SX + 22, 10, 1, 3, ROT)
    b.rechteck(SX + 10, 4, 1, 5, ROT_D)
    b.rechteck(SX + 15, 8, 4, 1, (255, 110, 110))
    b.rechteck(SX - 1, 1, 13, 3, PELZ)
    b.rechteck(SX, 13, 6, 1, SOHLE)                     # Absatz und Sohle
    b.rechteck(SX + 9, 13, 14, 1, SOHLE)
    b.rechteck(SX + 6, 13, 3, 1, HIMMEL)


def fenster(b, f):
    """Kleines Fenster im Schaft; man sieht es erst, wenn darin Licht brennt."""
    an = LICHT <= f < SCHLEICHT - 4 or f >= FINDET - 8
    if not an:
        return
    b.rechteck(SX + 3, 4, 6, 5, (255, 225, 120))
    if AUF <= f < ZU:                                   # die Maus mit der Schlafmütze
        b.rechteck(SX + 2, 4, 1, 5, PELZ)
        b.rechteck(SX + 9, 4, 1, 5, PELZ)
        zornig = f < GETROFFEN + 10
        mund = (f // 5) % 2 and zornig
        z = [".tttt.", "wbbbb.", "bkbbkb", ".bkkb." if mund else ".bnnb.", ".bbbb."]
        mal(b, SX + 6, 8, z, {"t": (70, 130, 255), "w": (255, 255, 255), "b": (176, 180, 214), "k": (18, 12, 34), "n": (255, 90, 140)})
    else:
        b.rechteck(SX + 5, 4, 1, 5, (200, 120, 60))
        b.rechteck(SX + 3, 6, 6, 1, (200, 120, 60))


def tuer(b, f):
    """Kleine Tür unten im Schaft, ebenfalls erst zu sehen, wenn Licht brennt."""
    if f >= FINDET:
        b.rechteck(SX + 1, 9, 5, 4, (255, 225, 120))
    elif f >= LICHT:
        b.rechteck(SX + 1, 9, 5, 4, (110, 190, 90))
        b.setze(SX + 2, 11, (255, 230, 120))


def nuss(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 1, (150, 90, 50))       # Hütchen, Kern und Spitze
    b.rechteck(x - 1, y - 1, 3, 2, (236, 166, 84))
    b.setze(x, y + 1, (236, 166, 84))
    b.setze(x - 1, y - 1, (255, 225, 160))


def paeckchen(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 4, 3, (70, 150, 255))
    b.rechteck(x, y - 2, 1, 3, (255, 220, 80))
    b.setze(x - 1, y - 3, (255, 220, 80))
    b.setze(x + 1, y - 3, (255, 220, 80))


def extra(bild, f, leer):
    # die Nuss fliegt hinein
    if WIRFT <= f < DRIN:
        x, y = bogen((f - WIRFT) / (DRIN - WIRFT), 24, 8, SX + 6, 2, 3)
        if y > 1:
            nuss(bild, x, max(2, y))
    if DRIN - 2 <= f < DRIN + 10:                       # sie rumpelt im Stiefel
        for dx in (-3, 13):
            bild.setze(SX + dx, 4 + (f // 2) % 3, (255, 235, 130))
            bild.setze(SX + dx, 8 + (f // 2) % 3, (255, 235, 130))
    bild.rechteck(SX - 1, 1, 13, 3, PELZ)
    fenster(bild, f)
    tuer(bild, f)
    # der Nikolaus
    if f < SCHLEICHT + 28:
        z, links = list(SANTA), False
        y, geht = 13, False
        if f < KOMMT:
            x, geht = -8 + 27 * weich(f, 2, KOMMT), True
        elif f < STELLT - 12:
            x = 19
            if GETROFFEN <= f < GETROFFEN + 10:
                x = 18
        elif f < STELLT:                                # verlegen schleicht er näher
            x, geht = 19 + 6 * weich(f, STELLT - 12, STELLT), True
        elif f < SCHLEICHT:
            x = 25
        else:
            x, geht, links = 25 - 36 * weich(f, SCHLEICHT, SCHLEICHT + 26), True, True
        if WIRFT - 6 <= f < WIRFT + 4 or GETROFFEN + 6 <= f < STELLT - 6:
            z[7], z[8] = "rrwwwwrh", "rrrwwrr."
        if STELLT <= f < SCHLEICHT:
            z[7], z[8] = "rrwwwwrr", "rrrwwrrrh"
        santa(bild, x, y, f, links=links, geht=geht, zeilen=z)
        if f < WIRFT and f > KOMMT - 4:
            nuss(bild, x + 5, 8)
        if LICHT + 2 <= f < AUF + 12:
            ausruf(bild, 27, 1)
    # die Nuss kommt zurück und trifft die Mütze
    if ZURUECK <= f < GETROFFEN:
        x, y = bogen((f - ZURUECK) / (GETROFFEN - ZURUECK), SX, 7, 22, 4, 3)
        nuss(bild, x, max(2, y))
    elif GETROFFEN <= f < GETROFFEN + 14:
        x, y = bogen((f - GETROFFEN) / 13, 22, 4, 7, 12, 3)
        nuss(bild, x, max(2, y))
        if f < GETROFFEN + 6:
            for dx, dy in ((0, 0), (2, -1), (2, 1), (-1, -2)):
                bild.setze(24 + dx, 3 + dy, (255, 235, 130))
    elif GETROFFEN + 14 <= f:
        nuss(bild, 7, 12)
    # das winzige Päckchen vor der Stiefeltür
    if STELLT + 6 <= f < FINDET + 12:
        paeckchen(bild, 32, 9 + 4 * weich(f, STELLT + 6, STELLT + 14))
    # die Maus holt es sich
    if f >= FINDET:
        x = SX + 3 - 11 * weich(f, FINDET, FINDET + 14)
        froh = f > FINDET + 14
        z = ["tt....", ".tttt.", ".bbkba", ".bbbb.", "abbb.."]
        if froh and (f // 9) % 2:
            z[2] = ".bbbba"
        h = huepft(f, 2, 8) if froh else 0
        mal(bild, x, 13 - h, z, {"t": (70, 130, 255), "b": (196, 200, 226), "k": (18, 12, 34), "a": (255, 120, 160)}, links=True)
        if f >= FINDET + 12:
            paeckchen(bild, 20, 13 - h)
        if froh:
            herz(bild, 26, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
