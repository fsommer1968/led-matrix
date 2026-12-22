"""An der Mütze des Weihnachtsmanns hängt ein Faden, der Kater zieht daran, und Reihe um Reihe ribbelt sich die Mütze auf. Als der Weihnachtsmann sich verdutzt an den kalten Kopf fasst, springt der Kater hinauf und legt sich als neue Mütze darauf."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "muetzenfaden"
TITEL = "Der Mützenfaden"
MODELL = "Opus 5.6"

WAND, KANTE, TISCH = (0, 44, 60), (140, 72, 18), (76, 36, 8)
ROT, ROT_D, PELZ, HAUT, NASE, MUND, AUGE = (228, 0, 22), (150, 0, 16), (246, 248, 255), (225, 178, 146), (245, 110, 95), (150, 0, 25), (18, 10, 16)
BART, STRAEHNE = (226, 231, 250), (150, 165, 212)
KF = dict(gestalt("tiger")[1], a=(130, 34, 0))
SITZT = [gestalt("tiger", "sitzt", k)[0] for k in range(2)]
SPRINGT = ["............b...b", "a..........bbbbbb", ".abbabbabbbbbcbcb", "..bbabbabbbbbbbdb", ".bbbbbbbbbbb.bbb.", "bb.......bb......", "dd........dd....."]
# der Kater als Mütze: rund eingerollt, das Gesicht vorn, der Schwanz hängt an der Seite herunter
MUETZE = ["....b...b........", "...bbbbbbbabbab..", "..bbebbbebabbabb.", "..bbbbdbbbabbabbb", ".bbbbbbbbbbbbbbbb"]
MX = 44                                                 # Mitte des Weihnachtsmanns
SPITZE = 1                                              # oberste Zeile der Mütze, 6 Reihen bis zum Pelzrand
HALB = (1, 2, 4, 5, 6)                                  # halbe Breite der Mützenreihen, von oben
REIHEN = (50, 68, 84, 98, 110)                          # Beginn, dann ist diese Reihe aufgeribbelt
KX = 14                                                 # linke Kante des Katers
SIEHT, ZIEHT, FRIERT, TASTET, SPRUNG, DA, ENDE = 14, 34, 118, 130, 164, 178, 248
KOPF_Y = 7                                              # Zeile des Pelzrands


def weg(f):
    """Wie viele Reihen schon fehlen."""
    return sum(f >= t + 12 for t in REIHEN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, TISCH)


def weihnachtsmann(bild, f):
    fehlt = weg(f)
    zittert = (f // 2) % 2 if FRIERT <= f < SPRUNG else 0
    x = MX + zittert
    # Reihe für Reihe die Mütze
    for k, halb in enumerate(HALB):
        if k >= fehlt:
            bild.rechteck(x - halb, SPITZE + 1 + k, 2 * halb + 1, 1, ROT)
            bild.rechteck(x + halb - (1 if halb > 2 else 0), SPITZE + 1 + k, 2 if halb > 2 else 1, 1, ROT_D)
    if fehlt == 0:                                      # der Bommel
        bild.rechteck(x - 1, SPITZE - 1, 3, 2, PELZ)
    kahl = fehlt >= len(HALB)
    if not kahl or f < FRIERT:
        bild.rechteck(x - 7, KOPF_Y, 15, 1, PELZ)
    else:                                               # die Glatze mit einem weißen Haarkranz
        bild.rechteck(x - 4, KOPF_Y - 1, 9, 1, HAUT)
        bild.rechteck(x - 6, KOPF_Y, 13, 1, HAUT)
        bild.rechteck(x - 7, KOPF_Y + 1, 2, 2, BART)
        bild.rechteck(x + 6, KOPF_Y + 1, 2, 2, BART)
    bild.rechteck(x - 5, KOPF_Y + 1, 11, 3, HAUT)
    # Bart
    bild.rechteck(x - 7, KOPF_Y + 4, 15, 2, BART)
    bild.rechteck(x - 6, KOPF_Y + 6, 13, 1, BART)
    for dx in (-5, -2, 2, 5):
        bild.setze(x + dx, KOPF_Y + 5, STRAEHNE)
    bild.rechteck(x - 10, KOPF_Y + 6, 4, 1, ROT)        # die Schultern
    bild.rechteck(x + 7, KOPF_Y + 6, 4, 1, ROT)
    # Augen, Nase, Mund
    blick, zu = 0, f % 64 < 3
    if TASTET + 6 <= f < SPRUNG:
        blick = -1 if (f // 9) % 2 else 1
    froh = f >= DA + 10
    for ax in (x - 3, x + 3):
        if froh:
            bild.rechteck(ax - 1, KOPF_Y + 2, 3, 1, AUGE)
        elif zu:
            bild.rechteck(ax - 1, KOPF_Y + 2, 2, 1, AUGE)
        else:
            bild.rechteck(ax - 1 if FRIERT <= f < DA + 10 else ax, KOPF_Y + 1, 2 if FRIERT <= f < DA + 10 else 1, 2, PELZ if FRIERT <= f < DA + 10 else AUGE)
            if FRIERT <= f < DA + 10:
                bild.rechteck(ax + (0 if blick >= 0 else -1), KOPF_Y + (1 if FRIERT <= f < TASTET + 6 or f >= SPRUNG else 2), 1, 1, AUGE)
    bild.rechteck(x - 1, KOPF_Y + 3, 3, 1, NASE)
    if froh:
        bild.rechteck(x - 2, KOPF_Y + 5, 5, 1, MUND)
    elif FRIERT <= f < DA:                              # die Zähne klappern
        bild.rechteck(x - 1, KOPF_Y + 5, 3, 1, MUND)
    # die Hände tasten nach der Mütze
    if TASTET <= f < SPRUNG - 4:
        auf = pfad(f, [(TASTET, 0, 0), (TASTET + 8, 7, 0)])[0]
        tupft = (f // 5) % 2 if f > TASTET + 8 else 0
        for s in (-1, 1):
            hx = x + s * 9
            bild.linie(hx, 13, hx, round(13 - auf), ROT)
            if auf >= 6:
                bild.rechteck(x + s * (7 - tupft) - (0 if s > 0 else 1), 5 - tupft, 2, 2, HAUT)


def knaeuel(bild, f):
    """Das rote Garn: ein Haufen beim Kater, der mit jeder Reihe wächst."""
    n = sum(min(1, max(0, (f - t) / 12)) for t in REIHEN)
    r = min(4, round(n * 0.8 + 0.3)) if n else 0
    for k in range(r):
        halb = (4, 4, 3, 1)[k] if r == 4 else r + 1 - k
        bild.rechteck(6 - halb, 13 - k, 2 * halb + 1, 1, ROT if k % 2 else ROT_D)
        if halb > 1:
            bild.setze(6 - halb + 2 + k, 13 - k, (255, 90, 90))


def faden(bild, f, ax, ay, zx, zy, durch):
    """Faden von (ax, ay) nach (zx, zy), in der Mitte um durch Zeilen durchhängend."""
    n = 26
    for i in range(n + 1):
        p = i / n
        bild.setze(ax + (zx - ax) * p, min(13, ay + (zy - ay) * p + durch * 4 * p * (1 - p)), (255, 50, 60))


def kater(bild, f):
    if f < SPRUNG:
        zeilen = list(SITZT[(f // 10) % 2])
        zieht = 0
        for t in REIHEN:
            if t <= f < t + 12:                         # bei jedem Zug lehnt er sich zurück
                zieht = round(2 * math.sin(math.pi * (f - t) / 12))
        if f % 70 < 3:
            zeilen[2] = zeilen[2].replace("c", "e")
        bild.figur(KX - zieht, 4, zeilen, KF)
        if f < SIEHT or f >= REIHEN[-1] + 12:
            return
        # der Faden vom Mützenrand zur Pfote
        k = min(weg(f), len(HALB) - 1)
        fx, fy = MX - HALB[k] - 1, SPITZE + 1 + k
        if f < ZIEHT:                                   # er baumelt lose, der Kater schaut ihm nach
            d = math.sin(f * 0.2)
            for i in range(7):
                bild.setze(fx - 1 - round(i * (1.35 + 0.15 * d)), fy + round(i * (0.9 - 0.1 * d)), (255, 50, 60))
            return
        p = min(1, (f - ZIEHT) / 8)
        px = round(KX + 9 - zieht * 2)
        bild.linie(KX + 6 - zieht, 10, px, 8, KF["b"])
        bild.linie(KX + 6 - zieht, 11, px, 9, KF["b"])
        bild.rechteck(px, 7, 2, 2, KF["d"])
        if p == 1:
            faden(bild, f, px + 2, 8, fx, fy, 1.5 - zieht * 0.7)
        else:
            ex, ey = fx - 9, fy + 6                     # er fängt das Ende und zieht es zu sich heran
            faden(bild, f, round(ex + (px + 2 - ex) * p), round(ey + (8 - ey) * p), fx, fy, 1.5 * p)
    elif f < DA:                                        # hopp!
        p = (f - SPRUNG) / (DA - SPRUNG)
        x, y = KX + (MX - 8 - KX) * p, 7 + (2 - 7) * p - 20 * p * (1 - p)
        bild.figur(round(x), max(0, round(y)), SPRINGT, KF)
    else:
        u = f - DA
        drueck = 1 if u < 4 else 0
        zeilen = list(MUETZE)
        if u < 12 or (f // 11) % 5 == 0:
            zeilen[2] = zeilen[2].replace("e", "c")
        bild.figur(MX - 8, 3 + drueck, zeilen, KF)
        wedel = (f // 10) % 2                           # der Schwanz hängt herunter wie der Mützenzipfel
        for i in range(5):
            bild.rechteck(MX + 9 + (wedel if i > 2 else 0), 7 + i, 1, 1, KF["a"] if i % 2 else KF["b"])


def extra(bild, f, leer):
    knaeuel(bild, f)
    weihnachtsmann(bild, f)
    kater(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SIEHT + 2, 14, 26, 1), eff("frage", TASTET + 6, 22, 60, 1), eff("herz", DA + 16, 36, 27, 5)], ende=ENDE, hinten=hinten, extra=extra)
