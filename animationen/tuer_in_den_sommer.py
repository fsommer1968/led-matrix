"""Mitten im Schnee steht ganz allein eine blaue Tür, und als die frierende Maus sie aufmacht, scheint die Sonne heraus, und dahinter ist eine grüne Wiese. Schnell holt sie den kleinen Bären, der schon ganz blau vor Kälte ist. Nun sitzen beide vor der offenen Tür im Warmen, der Schnee um sie herum schmilzt, und Blumen gehen auf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _stell import mischen
from _wunderkammer import schaubaer

NAME = "tuer_in_den_sommer"
TITEL = "Hinter der Tür ist Sommer"
MODELL = "Opus 5.6"

STERNE = ((7, 3), (19, 1), (61, 2))
BLAU, RAHMEN, KNAUF = (40, 110, 240), (120, 190, 255), (255, 214, 60)
X0, X1 = 39, 57                                         # der Türrahmen
KLOPFT, AUF, OFFEN, HOLT, WEG, KOMMT, DA, TAUT, WARM, ENDE = 34, 44, 60, 78, 98, 104, 136, 140, 176, 262
BLUMEN = ((17, 1), (61, 0), (11, 0), (5, 2))
BFARBE = ((255, 90, 120), (255, 214, 60), (190, 130, 255))
KALT = {"b": (96, 130, 200), "o": (170, 200, 245), "n": (190, 214, 250)}


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    # um die Tür herum taut der Schnee, von der Schwelle aus nach außen
    weit = 60 * max(0, (f - TAUT) / 60) if f >= TAUT else 0
    if weit:
        for x in range(64):
            if min(abs(x - X0), abs(x - X1)) < weit or X0 <= x <= X1:
                bild.rechteck(x, 14, 1, 1, (70, 200, 80))
                bild.rechteck(x, 15, 1, 1, (30, 130, 60))
    # die Tür: Rahmen, dahinter der Sommer, davor das blaue Türblatt
    bild.rechteck(X0, 0, X1 - X0 + 1, 14, RAHMEN)
    p = weich(f, AUF, OFFEN)
    bild.rechteck(X0 + 1, 1, X1 - X0 - 1, 13, (110, 200, 255))
    if p > 0:
        m = (X0 + X1) // 2 - 3
        scheibe(bild, m, 5, 2.3, (255, 226, 70))        # die Sommersonne
        for k, (dx, dy) in enumerate(((4, 0), (-4, 0), (0, 4), (0, -4), (3, 3), (-3, 3), (3, -3), (-3, -3))):
            if (f // 8 + k) % 2:
                bild.setze(m + dx, 5 + dy, (255, 190, 50))
        for x in range(X0 + 1, X1):
            h = 10 + (1 if (x - X0) % 9 in (0, 1, 8) else 0)
            bild.rechteck(x, h, 1, 14 - h, (80, 214, 80))
        for k, x in enumerate((X0 + 3, X0 + 9, X0 + 14)):
            bild.setze(x, 12, BFARBE[k])
    blatt = round((X1 - X0 - 1) * (1 - p))
    if blatt > 1:                                       # die Angeln sind rechts
        bild.rechteck(X1 - blatt, 1, blatt, 13, BLAU)
        if blatt > 9:
            bild.rechteck(X1 - blatt + 4, 3, blatt - 8, 4, (24, 78, 190))
            bild.rechteck(X1 - blatt + 4, 9, blatt - 8, 3, (24, 78, 190))
        bild.rechteck(X1 - blatt + 1, 7, 2 if blatt > 6 else 1, 2, KNAUF)
    elif p >= 1:                                        # das offene Blatt von der Kante
        bild.rechteck(X1 + 1, 0, 2, 14, BLAU)
        bild.setze(X1 + 2, 7, KNAUF)
    # Schneeflocken, bis es warm ist
    if f < WARM:
        for k in range(5):
            x, y = (5 + 13 * k + f // 9) % 38, (f // 3 + 7 * k) % 18
            if y < 13 and x < 30:
                bild.setze(x, y, (220, 230, 255))
    # die Maus friert, klopft, staunt und holt den Bären
    froh = f >= WARM
    if f < HOLT:
        x, links = wegpunkt(f, ((6, 18), (KLOPFT, 34))), False
    elif f < WEG:
        x, links = wegpunkt(f, ((HOLT, 34), (WEG, -5))), True
    else:
        x, links = wegpunkt(f, ((KOMMT, -5), (DA, 34))), False
    kalt = f < KLOPFT - 4
    hop = 2 if AUF - 6 <= f < AUF or OFFEN + 4 <= f < OFFEN + 10 else huepft(f, 2, 9) if froh else 0
    maus(bild, x + (zittern(f) if kalt else 0), 13 - hop, f, links=links, schal=(255, 90, 150))
    if OFFEN <= f < HOLT - 2:
        ausruf(bild, 33, 1)
    # der kleine Bär, erst blau vor Kälte, dann wieder braun
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT + 4, -17), (DA, 24)))
        w = round(weich(f, DA + 6, WARM) * 6) / 6
        warm = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155)}
        fb = {k: mischen(KALT[k], warm[k], w) for k in warm}
        schaubaer(bild, x + (zittern(f) if f < DA + 24 else 0), 13 - (huepft(f + 4, 2, 9) if froh else 0), f, blick=1, froh=froh, farben=fb)
    # Blumen gehen auf
    for k, (x, c) in enumerate(BLUMEN):
        u = f - WARM - 7 * k
        if u >= 0:
            h = min(3, 1 + u // 5)
            bild.rechteck(x, 14 - h, 1, h, (40, 190, 70))
            if h == 3:
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, 10 + dy, BFARBE[c] if dx or dy else (255, 246, 190))
    if froh:
        herzchen(bild, 29, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
