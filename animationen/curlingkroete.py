"""Der Pinguin schiebt den runden Stein über das Eis, und zwei Mäuse wischen davor wie verrückt, doch er wird langsamer und langsamer und bleibt kurz vor dem bunten Ziel stehen, und alle lassen die Köpfe hängen. Da bekommt der Stein vier Beine und einen Kopf, denn es ist eine Schildkröte, sie geht gemütlich die letzten Schritte bis genau in die Mitte und zwinkert."""
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import pinguin
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft

NAME = "curlingkroete"
TITEL = "Der Stein mit den Beinen"
MODELL = "Opus 5.6"

WAND, BANDE = (92, 128, 226), (190, 212, 255)
EIS, EIS_D = (214, 240, 255), (150, 200, 244)
RINGE = ((9, (240, 50, 70)), (6, (255, 255, 255)), (3, (40, 100, 240)))
STEIN = ["...rrrr...", "..rr..rr..", "..ssssss..", ".sSssSssS.", "ssssssssss", ".dddddddd."]
SF = {"r": (240, 50, 70), "s": (150, 166, 206), "S": (110, 124, 176), "d": (80, 88, 140)}
HAUT, HAUT_D = (110, 220, 110), (60, 160, 80)
HOLT, SCHIEBT, LOS, STOPP, RUCK, BEINE, KOPF, GEHT, DA, ZWINKERT, REIN, ENDE = 6, 16, 28, 108, 132, 140, 150, 164, 202, 212, 232, 254
ZX = 40                                                 # Mitte des Ziels


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 9, 64, 1, BANDE)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)
        for r, c in RINGE:
            b.rechteck(ZX - r, 14, 2 * r + 1, 1, c)
            b.rechteck(ZX - r + 1, 15, 2 * r - 1, 1, tuple(v * 3 // 4 for v in c))


def extra(bild, f, leer):
    # Weg des Steins
    if f < HOLT:
        x = 13
    elif f < SCHIEBT:
        x = 13 - 2 * weich(f, HOLT, SCHIEBT)
    elif f < STOPP:
        p = (f - SCHIEBT) / (STOPP - SCHIEBT)
        x = 11 + 15 * (1 - (1 - p) ** 1.8)
    else:
        x = 26 + (ZX - 26) * (f - GEHT) / (DA - GEHT) if GEHT <= f < DA else 26 if f < GEHT else ZX
    bebt = (f // 2) % 2 if RUCK <= f < BEINE else 0
    steht = weich(f, BEINE, BEINE + 8) - weich(f, DA + 2, DA + 8)
    y = 13 - round(1.4 * steht)
    # Beine und Kopf der Schildkröte
    if steht > 0.3:
        s = (f // 6) % 2 if GEHT <= f < DA else 0
        for dx in (-3, 3):
            bild.rechteck(round(x) + dx - 1 + (s if dx > 0 else -s), 13, 2, 1, HAUT)
        bild.setze(round(x) - 6, 12, HAUT)
    k = weich(f, KOPF, KOPF + 8) - weich(f, REIN, REIN + 8)
    if k > 0.05:
        kx, ky = round(x + 3 + 3 * k), y - 4
        links = KOPF + 8 <= f < GEHT - 2 and (f // 10) % 2 == 0
        bild.rechteck(kx - 2, ky + 2, 4, 2, HAUT_D)
        bild.rechteck(kx, ky - 1, 4, 4, HAUT)
        blinzelt = f % 40 < 3 or ZWINKERT <= f < REIN - 2 and (f // 7) % 2
        if blinzelt:
            bild.rechteck(kx + 1, ky, 2, 1, (20, 60, 50))
        else:
            bild.rechteck(kx + 1, ky - 1, 2, 2, (255, 255, 255))
            bild.setze(kx + (1 if links else 2), ky, (16, 20, 50))
        bild.setze(kx + 3, ky + 2, (230, 70, 110))
    mal(bild, x + bebt, y, STEIN, SF)
    if RUCK + 2 <= f < GEHT - 8:
        ausruf(bild, 33, 1) if f < KOPF else None
    # der Pinguin
    froh, traurig = f >= DA + 2, STOPP + 6 <= f < RUCK
    if f < LOS:
        px = x - 9
    else:
        px = 9 - 1.5 * weich(f, LOS, LOS + 12)
    pinguin(bild, max(4, px), 13 - (huepft(f, 3, 9) if froh else 0), f, geht=SCHIEBT <= f < LOS, froh=froh)
    if traurig:
        tropfen(bild, f, round(px) + 5, 5, (230, 245, 255))
    if f < LOS:
        bild.rechteck(round(x) - 6, 10, 2, 1, (52, 62, 122))
    # die beiden Mäuse mit ihren Besen
    for n in range(2):
        wischt = LOS - 4 <= f < STOPP
        aus = weich(f, GEHT - 10, GEHT + 6)
        mx = x + 13 + 9 * n if f < STOPP else 39 + 9 * n + (15 - 2.5 * n) * aus
        mx = max(mx, 28 + 9 * n)
        hoch = huepft(f + 4 * n, 2, 8) if froh else 0
        maus(bild, mx, 13 - hoch, f, links=True, versatz=8 * n, zu_=traurig)
        if froh or aus > 0:
            continue
        s = ((f // 2 + n) % 3) - 1 if wischt else 0
        bild.linie(round(mx) - 2, 9, round(mx) - 5 + s, 12, (255, 200, 110))
        bild.rechteck(round(mx) - 6 + s, 13, 3, 1, (255, 90, 160))
        if wischt and (f + n) % 3 == 0:
            bild.setze(mx - 7 + s, 12, (255, 255, 255))
            bild.setze(mx - 5 - s, 11, (255, 255, 255))
        if wischt and f > 60:
            tropfen(bild, f + 3 * n, round(mx) + 3, 7, (230, 245, 255))
    if froh:
        herzen(bild, f, DA + 6, ((20, 5), (28, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
