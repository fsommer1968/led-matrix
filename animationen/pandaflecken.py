"""Im weißen Schnee liegen lauter schwarze Flecken, und die Maus hüpft vergnügt von einem zum anderen. Da gehen in zweien davon Augen auf, aus dem Schnee steht ein dicker Panda auf, und die Maus sitzt auf seinem Kopf."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _gestalten import maus
from _raffen import gerafft

NAME = "pandaflecken"
TITEL = "Schwarze Flecken im Schnee"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D, FLECK, FELL = (56, 120, 214), (222, 232, 252), (168, 186, 232), (26, 22, 48), (255, 255, 255)
PX = 32                                                 # Mitte des Pandas
# Jeder Fleck: (Mitte x, y im Schnee, Breite, Höhe) → (Mitte x, y am Panda, Breite, Höhe)
FLECKEN = (((7, 11, 5, 3), (-6, 6, 4, 3)),              # linkes Ohr
           ((15, 8, 6, 4), (-7, 12, 4, 4)),             # linker Arm
           ((23, 11, 5, 3), (-3, 9, 4, 3)),             # linker Augenfleck
           ((32, 8, 5, 3), (3, 9, 4, 3)),               # rechter Augenfleck
           ((40, 11, 6, 3), (-4, 14, 5, 2)),            # linker Fuß
           ((48, 8, 6, 4), (7, 12, 4, 4)),              # rechter Arm
           ((57, 11, 5, 3), (6, 6, 4, 3)),              # rechtes Ohr
           ((44, 6, 4, 2), (4, 14, 5, 2)))              # rechter Fuß
HOPSER = (0, 1, 2, 3, 4, 5, 6)
BEGINN, TAKT, AUGEN, STEHT, SITZT, ENDE = 12, 14, 112, 138, 162, 254


def hinten(bild, f, leer):
    schneefeld(leer, 3)
    p = weich(f, STEHT, SITZT)
    schneefeld(bild, 3 + round(10 * p))


def schneefeld(b, h):
    b.rechteck(0, 0, 64, h, HIMMEL)
    b.rechteck(0, h, 64, 16 - h, SCHNEE)
    for x, y in ((3, 14), (28, 14), (52, 13)):
        if y > h:
            b.rechteck(x, y, 4, 1, SCH_D)


def fleck(bild, x, y, b, h, farbe=FLECK):
    """Schwarzer Fleck mit abgerundeten Ecken; (x, y) = Mitte."""
    x0, y0 = round(x - b / 2), round(y - h / 2)
    for k in range(h):
        rund = 1 if h > 2 and k in (0, h - 1) and b > 3 else 0
        bild.rechteck(x0 + rund, y0 + k, b - 2 * rund, 1, farbe)


def koerper(bild, y, hopp):
    """Weißer Kopf und Bauch, taucht aus dem Schnee auf; y = wie viele Zeilen noch fehlen."""
    for k, halb in enumerate((4, 6, 7, 7, 7, 7, 6, 6, 7, 7, 6)):
        z = 5 + k + y - hopp
        if z < 16:
            bild.rechteck(PX - halb, z, 2 * halb, 1, FELL)


def extra(bild, f, leer):
    p = weich(f, STEHT, SITZT)
    froh = f > SITZT + 24
    hopp = huepft(f, 1, 9) if froh else 0
    if p > 0:
        koerper(bild, round(11 * (1 - p)), hopp)
        bild.rechteck(0, 14 if p == 1 else 16, 64, 2, SCHNEE)
    for n, ((x0, y0, b0, h0), (dx, y1, b1, h1)) in enumerate(FLECKEN):
        zuck = 0
        if n in (2, 3) and AUGEN - 8 <= f < AUGEN:      # es rührt sich etwas
            zuck = (f // 2) % 2
        x = x0 + (PX + dx - x0) * p + zuck
        y = y0 + (y1 - y0) * p - (hopp if p == 1 else 0)
        fleck(bild, x, y, round(b0 + (b1 - b0) * p), round(h0 + (h1 - h0) * p))
        if n in (2, 3) and f >= AUGEN:                  # die Augen gehen auf und schauen der Maus nach
            ax, ay = round(x), round(y)
            offen = not (AUGEN + 4 <= f < AUGEN + 8 or f % 46 < 3 and f > SITZT)
            if offen and p < 1:
                bild.rechteck(ax - 1, ay - 1, 2, 2, FELL)
                bild.setze(ax, ay, (20, 14, 40))
            elif offen:                                 # am Panda: ein heller Punkt in jedem Augenfleck
                bild.setze(PX - 3 if n == 2 else PX + 2, ay - 1, FELL)
    if p == 1:                                          # Nase und Maul
        bild.rechteck(PX - 1, 10 - hopp, 2, 1, FLECK)
        if froh:
            bild.rechteck(PX - 1, 12 - hopp, 2, 1, (240, 70, 100))
        bild.rechteck(PX - 6, 10 - hopp, 1, 1, (255, 170, 190))
        bild.rechteck(PX + 5, 10 - hopp, 1, 1, (255, 170, 190))
    # die Maus hüpft von Fleck zu Fleck
    if f < BEGINN:
        x, y = -5 + 5 * f / BEGINN, 12
    elif f < STEHT:
        n = min(len(HOPSER) - 1, (f - BEGINN) // TAKT)
        u = (f - BEGINN - n * TAKT) / TAKT
        von = FLECKEN[HOPSER[n - 1]][0] if n else (0, 13)
        nach = FLECKEN[HOPSER[n]][0]
        q = min(1, u / 0.7)
        x = von[0] + (nach[0] - von[0]) * q
        y = von[1] - 1 + (nach[1] - von[1]) * q - 3 * math.sin(math.pi * q)
    else:                                               # und sitzt auf einmal hoch oben
        q = weich(f, STEHT, SITZT)
        x = 57 + (PX - 57) * q
        y = 10 + (4 - 10) * q - 4 * math.sin(math.pi * q) - hopp
    maus(bild, x, max(4, round(y)), f, links=AUGEN + 8 <= f < STEHT + 6, schal=(255, 60, 90), zu_=froh and (f // 9) % 2 == 1)
    if AUGEN + 10 <= f < STEHT:
        ausruf(bild, 52, 5, (230, 40, 70))
    if froh:
        herz(bild, 46, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
