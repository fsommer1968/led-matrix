"""Der Weihnachtsmann lüpft zum Gruß die Mütze, und darunter sitzt eine kleinere, und darunter noch eine. Unter der allerkleinsten kommt ein Mäuschen zum Vorschein, das selbst höflich sein Mützchen zieht."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _gesichter import arm, muetze, santa
from _gestalten import maus

NAME = "muetzenzwiebel"
TITEL = "Mütze unter Mütze"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 92)
CX, STAPEL = 25, 50                                     # Kopf und Mützenstapel
# (Breite, Höhe, Farbe, dunkler Rand, Zeile im Stapel)
HUETE = ((15, 8, (230, 35, 50), (170, 15, 40), 13), (11, 7, (40, 175, 85), (20, 120, 65), 9), (9, 6, (60, 130, 250), (35, 80, 190), 5))
ZIEHT = (24, 64, 104)                                   # so geht jede Mütze ab
MAUS, ENDE = 130, 208


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (61, 3)):
            b.setze(x, y, (180, 190, 235))


def extra(bild, f, leer):
    # das Kind grüßt jedes Mal
    winkt = f < ZIEHT[2] + 20 or f > MAUS + 20
    kind(bild, 6, 13 - (huepft(f, 2, 9) if winkt and (f // 23) % 2 == 0 else 0), f, froh=f > MAUS + 20)
    for n, (b, h, c, d, y) in enumerate(HUETE):         # was schon auf dem Stapel liegt
        if f >= ZIEHT[n] + 28:
            muetze(bild, STAPEL, y, b, h, c, dunkel=d)
    in_hand = next((n for n in range(3) if ZIEHT[n] <= f < ZIEHT[n] + 28), None)
    augen = "auf"
    if in_hand is not None:
        augen = "froh"
    elif f >= MAUS - 6:
        augen = "weit" if f < MAUS + 26 else "froh"
    nickt = 1 if any(t + 6 <= f < t + 16 for t in ZIEHT) else 0
    santa(bild, CX, 7 + nickt, f, augen)
    auf = [n for n in range(3) if f < ZIEHT[n]]
    if in_hand is None and auf:
        b, h, c, d, _ = HUETE[auf[0]]
        muetze(bild, CX, 7, b, h, c, dunkel=d)
    if in_hand is not None:
        u = (f - ZIEHT[in_hand]) / 28
        if in_hand < 2:                                 # darunter sitzt schon die nächste
            b, h, c, d, _ = HUETE[in_hand + 1]
            muetze(bild, CX, 7 + nickt, b, h, c, dunkel=d)
        b, h, c, d, ziel = HUETE[in_hand]
        p = weich(u, 0.25, 0.95)
        hx = CX + (STAPEL - CX) * p
        hy = 7 + (ziel - 7) * p - 4.5 * weich(u, 0, 0.25) * (1 - p) - 7 * p * (1 - p)
        arm(bild, CX + 9, 15, hx + b // 2 - 1, max(1, hy - 1))
        muetze(bild, hx, hy, b, h, c, dunkel=d)
        arm_hand = (round(hx + b // 2 - 1), round(max(1, hy - 1)))
        bild.rechteck(arm_hand[0], arm_hand[1], 3, 3, (60, 170, 90))
    if f >= ZIEHT[2] + 5:                               # das Mäuschen auf der Glatze
        y = 6 + nickt
        if f > MAUS + 24:
            y -= (f // 6) % 2
        maus(bild, CX, y, f, f % 60 > 40)
        lupf = 0
        for t in (MAUS, MAUS + 40):
            if t <= f < t + 22:
                lupf = 1
        hx = CX + (3 if lupf else 0)
        hy = y - 5 if not lupf else y - 3
        if lupf:                                        # Mützchen in der Pfote
            hx, hy = CX + 5, y - 2 - (f // 4) % 2
        bild.rechteck(hx - 1, hy, 3, 1, (255, 255, 255))
        bild.setze(hx, hy - 1, (255, 200, 40))


bilder = szene("kammer", [], [eff("ausruf", ZIEHT[2] + 12, 16, 11, 1), eff("herz", MAUS + 26, 24, 12, 4)], ende=ENDE, hinten=hinten, extra=extra)
