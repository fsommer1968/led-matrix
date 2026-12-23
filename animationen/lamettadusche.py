"""Am Heiligabend steht der Bär unter der Dusche, und die Maus kippt heimlich eine Schachtel Lametta in das Rohr. Eine dicke Beule wandert hindurch, und statt Wasser rieselt es silbern und golden auf ihn herab, verdutzt schaut er an sich hinunter, da setzt ihm die Maus noch einen Stern auf den Kopf, und fertig ist der Christbär."""
from szene import szene
from _beiwerk import baer, frage
from _buehne import scheibe, weich
from _figurinen import bogen, stern
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "lamettadusche"
TITEL = "Der Christbär unter der Dusche"
MODELL = "Opus 5.6"

WAND, FUGE = (26, 74, 112), (38, 94, 138)
BODEN, BODEN_D = (206, 226, 240), (130, 158, 196)
ROHR, ROHR_H = (150, 160, 190), (222, 230, 250)
SILBER, GOLD = (226, 236, 255), (255, 210, 70)
WASSER = (110, 200, 255)
BX, DRAUSSEN = 12, 30
WEG = ((50, 9), (50, 11), (44, 11), (44, 0), (12, 0))   # so läuft das Rohr
KOMMT, OBEN, KIPPT, BEULE, LEER, REGNET, VOLL, GEHT, DA, STERN, FEST, ENDE = 26, 50, 56, 68, 84, 102, 138, 150, 168, 176, 192, 254
# Lamettagirlanden: Spalte neben der Mitte, von Zeile, bis Zeile (über den Füßen gezählt), Farbe; zwei Bögen und ein Kranz am Kopf
FAEDEN = tuple((dx, h + (abs(dx + 0.5) > 2), h + (abs(dx + 0.5) > 2), c if dx % 2 else SILBER) for h, c in ((4, GOLD), (0, GOLD)) for dx in range(-5, 5)) \
    + tuple((dx, 9, 9, GOLD if dx % 2 else SILBER) for dx in range(-4, 4))
KUGELN = ((-4, 3, (255, 50, 70)), (0, 2, (80, 160, 255)), (3, 3, (255, 90, 200)), (-2, 3, (110, 240, 120)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        for x in range(4, 64, 8):
            b.rechteck(x, 0, 1, 14, FUGE)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def ort(p):
    """Ort auf dem Rohr, p von 0 (Trichter) bis 1 (Brause)."""
    laengen = [abs(x1 - x0) + abs(y1 - y0) for (x0, y0), (x1, y1) in zip(WEG, WEG[1:])]
    s = p * sum(laengen)
    for (a, b), n in zip(zip(WEG, WEG[1:]), laengen):
        if s <= n:
            return a[0] + (b[0] - a[0]) * s / n, a[1] + (b[1] - a[1]) * s / n
        s -= n
    return WEG[-1]


def extra(bild, f, leer):
    # Rohr, Trichter und Brause
    strich(bild, WEG, ROHR)
    bild.rechteck(46, 7, 9, 1, ROHR_H)
    bild.rechteck(47, 8, 7, 1, ROHR)
    bild.rechteck(48, 9, 5, 1, ROHR)
    if BEULE <= f < REGNET:                             # die Beule wandert
        x, y = ort((f - BEULE) / (REGNET - BEULE))
        scheibe(bild, round(x), round(y), 1.6, ROHR_H)
        bild.setze(round(x), round(y), GOLD if (f // 2) % 2 else SILBER)
    bild.rechteck(BX - 4, 1, 9, 1, ROHR_H)
    # der Bär
    q = weich(f, GEHT, DA)
    bx = BX + (DRAUSSEN - BX) * q
    geht = GEHT <= f < DA
    froh = f >= FEST
    if froh:
        bx += (0, 1, 0, -1)[(f // 6) % 4]
    bx = round(bx)
    by = 13 - ((f // 4) % 2 if geht else 0)
    baer(bild, bx, by, f, froh=froh, zu_=f < LEER and (f // 20) % 3 != 2, schreck=REGNET + 6 <= f < GEHT)
    if f < LEER:                                        # Schaum auf dem Kopf
        for dx, dy in ((-3, -10), (-1, -10), (0, -10), (2, -10), (-2, -9), (1, -9), (-5, -4), (4, -3)):
            if (dx + f // 9) % 4:
                bild.setze(bx + dx, by + dy, (255, 255, 255))
        for k in range(9):                              # Wasser
            y = 2 + (f * 1.1 + 5 * k) % 12
            x = BX - 6 + (k * 5) % 13
            bild.rechteck(x, round(y), 1, 2 if y < 12 else 1, WASSER)
    elif f < REGNET:                                    # nur noch ein Tropfen
        u = (f - LEER) % 12
        if u < 8:
            bild.setze(BX + 6, 2 + u * 1.4, WASSER)
        if f >= LEER + 4:
            frage(bild, BX - 9, 3)
    # Lametta rieselt herab
    if REGNET <= f < VOLL:
        for k in range(8):
            u = (f - REGNET) * 0.8 - 1.5 * (k % 5)
            if u >= 0:
                y = 2 + (u + 3 * k) % 12
                x = BX - 6 + (k * 5) % 13
                bild.rechteck(x, round(y), 1, 3 if y < 11 else 2, GOLD if k % 2 else SILBER)
    n = round(len(FAEDEN) * weich(f, REGNET + 6, VOLL))
    for dx, a, e, c in FAEDEN[:n]:
        glitzert = (f // 5 + dx) % 5 == 0
        bild.rechteck(bx + dx, by - a, 1, a - e + 1, (255, 255, 255) if glitzert else c)
    m = round(len(KUGELN) * weich(f, REGNET + 20, VOLL + 4))
    for k, (dx, dy, c) in enumerate(KUGELN[:m]):
        bild.setze(bx + dx, by - dy, c if not froh or (f // 7 + k) % 3 else (255, 255, 255))
    # die Maus auf dem Hocker
    hoch = 4
    bild.rechteck(56, 10, 7, 1, (240, 170, 100))
    bild.rechteck(57, 11, 1, 3, (190, 116, 70))
    bild.rechteck(61, 11, 1, 3, (190, 116, 70))
    mx = 68 - 9 * weich(f, KOMMT, OBEN)
    if f >= KOMMT:
        hops = huepft(f, 2, 8) if froh else (f // 4) % 2 if f < OBEN else 0
        maus(bild, mx, 13 - hoch - hops, f, links=True, zu_=froh and (f // 9) % 2)
        if f < BEULE + 4:                               # die Schachtel mit Lametta, dann kippt sie
            kippt = f >= KIPPT
            x = round(mx) - 6
            if not kippt:
                bild.rechteck(x - 1, 6, 4, 3, (255, 80, 150))
                for k in range(4):                      # die Fäden hängen heraus
                    bild.rechteck(x - 1 + k, 4 + (k + f // 4) % 2, 1, 3, GOLD if k % 2 else SILBER)
            else:
                bild.rechteck(x - 1, 3, 4, 3, (255, 80, 150))
                for k in range(4):                      # ein ganzer Schwall Lametta
                    for d in range(3):
                        if (f + k + 2 * d) % 4:
                            bild.setze(x - 2 - d, 3 + k, GOLD if (k + d + f // 2) % 2 else SILBER)
    # der Stern fliegt auf den Kopf
    if DA <= f:
        x, y = bogen((f - STERN) / (FEST - STERN - 2), 53, 6, DRAUSSEN, 1, 0.6)
        if f >= FEST:
            x, y = bx, 1
        stern(bild, x, y, gross=False, farbe=(255, 236, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
