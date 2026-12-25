"""Der Weihnachtsmann wirft auf dem Dach ein rotes Päckchen in den Schornstein und noch eines. Da rumpelt es, und heraus fliegt ein großes blaues Päckchen zu ihm zurück. Verdutzt macht er es auf, und darin ist ein bunter Schal für ihn, denn aus dem Schornstein winkt die Maus."""
import math

from szene import szene
from _form import anteil
from _gestalten import huepft, maus
from _krabbelkiste import kleinsanta
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _zettelkasten import paeckchen

NAME = "schornstein_schenkt_zurueck"
TITEL = "Der Schornstein schenkt zurück"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (18, 28, 100), (240, 244, 255), (170, 188, 240)
ZIEGEL, FUGE = (214, 100, 88), (150, 60, 72)
SX, KX = 14, 47                                         # Weihnachtsmann, Mitte vom Schornstein
ROT, GELB, BLAU = (240, 40, 60), (255, 214, 60), (60, 130, 255)
WURF1, WURF2, RUMPELT, FLIEGT, LIEGT, AUF, SCHAL, MAUS, ENDE = 26, 66, 104, 124, 148, 172, 184, 214, 290
STREIFEN = ((90, 220, 120), (255, 214, 60), (90, 190, 255), (255, 130, 220))


def schornstein(b, dx=0):
    x = KX + dx
    b.rechteck(x - 4, 6, 9, 6, ZIEGEL)
    for y in (7, 9, 11):
        b.rechteck(x - 4, y, 9, 1, FUGE)
    for y, xs in ((6, (-2, 2)), (8, (-4, 0, 4)), (10, (-2, 2))):
        for d in xs:
            b.setze(x + d, y, FUGE)
    b.rechteck(x - 5, 5, 11, 1, SCHNEE)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((3, 2), (24, 1), (36, 3), (60, 2)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 11, 64, 5, SCHNEE)
        for y in (13, 15):
            b.rechteck(0, y, 64, 1, SCHNEE_D)
    wackelt = ((f // 2) % 2) * 2 - 1 if RUMPELT <= f < FLIEGT and f % 12 < 8 else 0
    # was aus dem Schornstein herausschaut, steht hinter dem Rand
    if f >= MAUS:
        steigt = round(5 * anteil(f, MAUS, MAUS + 12))
        zeilen = [list(z) for z in bild.px]
        maus(bild, KX, 9 - steigt + (huepft(f, 1, 7) if f > MAUS + 16 else 0), f, links=True, schal=(255, 130, 220))
        for y in range(5, 16):
            bild.px[y] = zeilen[y]
    for t in (WURF1, WURF2):                            # das Päckchen fliegt hinein
        u = f - t
        if 0 <= u < 26:
            p = min(1, u / 18)                          # erst hinüber bis über das Loch, dann senkrecht hinein
            y = 3 if u < 18 else 3 + (u - 17) * 0.9
            paeckchen(bild, SX + (KX - SX) * p - 2, y, 4, 4 if u else 3, ROT, GELB, schleife=False)
    if FLIEGT <= f < LIEGT:
        u = f - FLIEGT                                  # erst senkrecht heraus, dann im Bogen zu ihm hin
        p = max(0, (u - 8) / (LIEGT - FLIEGT - 8))
        paeckchen(bild, KX + (26 - KX) * p - 3, 9 - 5 * u / 8 if u < 8 else 4 + 6 * p * p, 7, 5, BLAU, GELB, schleife=p > 0.5)
    schornstein(bild, wackelt)
    if RUMPELT <= f < FLIEGT:                           # es stiebt
        for k in range(7):
            h = 3.4 * abs(math.sin((f - RUMPELT) * 0.5 + k * 1.3))
            bild.setze(KX - 5 + k * 1.7, 4 - h, (226, 234, 255))
    # das blaue Päckchen liegt vor ihm, der Deckel springt ab
    if SCHAL <= f < SCHAL + 26:                         # er zieht einen langen bunten Schal heraus
        oben = max(1, 6 - (f - SCHAL) // 3)
        for y in range(oben, 7):
            bild.rechteck(25 + round(0.8 * math.sin(y * 0.9 + f * 0.3)), y, 3, 1, STREIFEN[(y - oben) // 2 % 4])
    if LIEGT <= f:
        ruck = (f // 2) % 2 if AUF <= f < SCHAL else 0
        paeckchen(bild, 23 + ruck, 10, 7, 5 if f < SCHAL else 4, BLAU, GELB, schleife=f < SCHAL)
    u = f - SCHAL
    if 0 <= u < 14:                                     # der Deckel mit der Schleife fliegt weg
        x, y = round(27 + u * 0.8), round(6 - 3 * math.sin(math.pi * u / 14) + 5 * (u / 14) ** 2)
        bild.rechteck(x, y, 7, 1, (120, 180, 255))
        bild.rechteck(x + 3, y - 1, 1, 2, GELB)
    # der Weihnachtsmann
    froh = f >= MAUS + 10
    hop = huepft(f, 1, 9) if froh else 0
    if any(t - 4 <= f < t + 6 for t in (WURF1, WURF2)):
        arme = 1
    else:
        arme = 0
    if LIEGT + 4 <= f < LIEGT + 20:
        hop = round(1.4 * math.sin(math.pi * (f - LIEGT - 4) / 16))
    x = wegpunkt(f, ((AUF - 12, SX), (AUF, SX + 3)))
    if f >= SCHAL:
        x = SX + 3
    for t, von in ((WURF1, 8), (WURF2, 50)):            # er hält es über dem Kopf
        if von <= f < t:
            paeckchen(bild, x - 2, 2, 4, 3, ROT, GELB, schleife=False)
            arme = 1
    kleinsanta(bild, x, 10 - hop, f, arme=arme or (1 if SCHAL <= f < SCHAL + 26 else 0))
    if f >= SCHAL + 26:                               # nun hat er ihn um, und das lange Ende weht
        y = 10 - hop
        for k in range(8):
            bild.setze(x - 4 + k, y - 2, STREIFEN[k // 2 % 4])
        for k in range(6):
            bild.rechteck(x - 5 - k, y - 2 + round(0.8 * math.sin(k * 0.8 + f * 0.3)) * (k > 1), 1, 2, STREIFEN[(k // 2 + 1) % 4])
    if f >= MAUS + 22:
        herzchen(bild, 31, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
