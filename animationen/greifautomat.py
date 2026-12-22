"""Das Kind steht am Greifautomaten, die Klaue packt den kleinen Teddy und lässt ihn zweimal wieder fallen. Beim dritten Mal hält sich der Teddy selbst daran fest, fährt mit hinauf und rutscht dem Kind in die Arme."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kind, paket
from _form import mal
from _raffen import gerafft
from _stell import platzer, zimmer, zu

NAME = "greifautomat"
TITEL = "Der Greifautomat"
MODELL = "Opus 5.6"

WAND, INNEN, RAHMEN, RAHMEN_D, LAMPE, LAMPE_A = (24, 20, 74), (74, 40, 140), (235, 40, 70), (160, 20, 60), (255, 220, 80), (190, 90, 40)
TEDDY = ["b...b", "bbbbb", "bkbkb", "bbnbb", "booob", "bb.bb"]
HOCH = ["b...b", "bbbbb", "bkbkb", "bbnbb", ".ooo.", "bb.bb"]
TF = {"b": (225, 145, 65), "k": (30, 16, 30), "n": (255, 215, 150), "o": (255, 200, 120)}
STAHL, STAHL_D = (225, 232, 250), (130, 140, 190)
LINKS, RECHTS, SCHACHT = 2, 44, 35                      # Glaskasten und Trennwand zum Ausgabeschacht
TX, ZU_X = 19, 40
V1, V2, V3, RAUS, ARM, ENDE = 14, 68, 122, 186, 204, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(110, 70, 150), dunkel=(64, 38, 96))


def klaue(f):
    """(x, y, offen?) der Klaue; y = Zeile der Greiferspitzen."""
    for n, t in enumerate((V1, V2, V3)):
        if t <= f < t + 54 or n == 2 and f >= t:
            u = f - t
            x = 10 + (TX - 10) * weich(u, 0, 10)
            y = 4 + 4 * weich(u, 12, 20)                # hinunter
            if u >= 24:                                 # hinauf
                y = 8 - (3 + n if n < 2 else 4) * weich(u, 24, 34 if n < 2 else 44)
            if n < 2:
                offen = u < 21 or u >= 34 + 4 * n
                if u > 42:
                    x, y = TX + (10 - TX) * weich(u, 42, 53), 4 + (y - 4) * (1 - weich(u, 42, 48))
            else:
                offen = u < 21 or f >= RAUS
                x += (ZU_X - TX) * weich(u, 46, 62)
            return x, y, offen
    return 10, 4, True


def zeichne_klaue(bild, x, y, offen):
    x, y = round(x), round(y)
    bild.rechteck(x, 2, 1, max(0, y - 4), STAHL_D)
    bild.rechteck(x - 1, y - 3, 3, 1, STAHL)
    w = 3 if offen else 2
    for s in (-1, 1):
        bild.setze(x + s * 2, y - 2, STAHL)
        bild.setze(x + s * w, y - 1, STAHL)
        bild.setze(x + s * (w if offen else w - 1), y, STAHL)


def extra(bild, f, leer):
    # der Automat
    bild.rechteck(LINKS - 1, 0, RECHTS - LINKS + 2, 14, RAHMEN)
    bild.rechteck(LINKS, 2, RECHTS - LINKS, 10, INNEN)
    for k in range(5):                                  # Lauflicht oben
        bild.rechteck(LINKS + 1 + 9 * k, 0, 4, 1, LAMPE if (f // 5 + k) % 3 else LAMPE_A)
    bild.rechteck(LINKS - 1, 13, RECHTS - LINKS + 2, 1, RAHMEN_D)
    bild.rechteck(SCHACHT, 9, 1, 3, RAHMEN)
    bild.rechteck(RECHTS, 5, 1, 7, WAND)                # Klappe nach draußen
    # bunte Päckchen und Bälle am Boden
    for x, c, d in ((6, (255, 90, 160), (255, 240, 120)), (11, (70, 200, 255), (255, 255, 255)), (30, (90, 220, 120), (255, 80, 90))):
        paket(bild, x, 11, 4, 3, c, d)
    x, y, offen = klaue(f)
    # der Teddy
    ty, tx, haelt = 11, TX, False
    if V1 + 22 <= f < V1 + 34:
        ty = min(11, y + 3)
        tx = x
    elif V1 + 34 <= f < V1 + 39:
        ty = min(11, 8 + (f - V1 - 34))
    elif V2 + 22 <= f < V2 + 38:
        ty = min(11, y + 3)
        tx = x
    elif V2 + 38 <= f < V2 + 43:
        ty = min(11, 7 + (f - V2 - 38))
    elif V3 + 18 <= f < RAUS:                           # jetzt hält er sich selbst fest
        haelt = True
        tx, ty = x + (0.8 * math.sin(f * 0.3) if f > V3 + 30 else 0), min(11, y + 4)
    elif RAUS <= f < ARM:                               # den Schacht hinunter und hinaus zum Kind
        p = weich(f, RAUS, RAUS + 8)
        q = weich(f, RAUS + 8, ARM)
        tx, ty = ZU_X + 10 * q, 11 * p + (1 - p) * (y + 4) - 2 * math.sin(math.pi * q) + 2 * q
    elif f >= ARM:
        tx, ty = 50, 13 - huepft(f, 1, 8)
    zeichne_klaue(bild, x, y, offen)
    z = list(HOCH if haelt else TEDDY)
    if f > ARM and (f // 12) % 2 or zu(f, 57, 30):      # strahlt oder zwinkert
        z[2] = z[2].replace("k", "b")
    mal(bild, tx, ty, z, TF)
    for t in (V1 + 38, V2 + 42):
        platzer(bild, f, t, TX, 8, (255, 240, 200), 4, 6)
    # das Kind drückt den Knopf und fiebert mit
    froh = f >= ARM
    hopp = huepft(f, 2, 7) if V3 + 30 < f < RAUS + 6 else huepft(f, 1, 8) if froh else 0
    kind(bild, 57, 13 - hopp, f, links=True, froh=froh)
    if f < RAUS:
        bild.rechteck(46, 9, 5, 1, RAHMEN)
        bild.rechteck(46, 10, 3, 4, RAHMEN_D)
        druckt = any(t + 10 <= f < t + 16 for t in (V1, V2, V3))
        bild.rechteck(48, 8 if not druckt else 9, 2, 1, LAMPE)
        if druckt:
            bild.rechteck(50, 9, 4, 1, (50, 130, 245))
    elif f < RAUS + 8:
        bild.rechteck(46, 9, 5, 1, RAHMEN)
        bild.rechteck(46, 10, 3, 4, RAHMEN_D)


bilder = gerafft(szene("kammer", [], [eff("ausruf", V1 + 26, 9, 57, 0), eff("ausruf", V2 + 26, 11, 57, 0), eff("ausruf", V3 + 24, 14, 57, 0), eff("herz", ARM + 6, 24, 53, 3)], ende=ENDE, hinten=hinten, extra=extra), 214)
