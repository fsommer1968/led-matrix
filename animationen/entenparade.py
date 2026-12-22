"""Die Entenmutter führt ihre fünf Küken über den gefrorenen Teich, sie rutscht aus und landet auf dem Po, sofort plumpst ein Küken nach dem anderen genauso hin. Sie dreht sich mit einem Hüpfer weiter, und alle fünf machen es ihr der Reihe nach nach."""
import math

from szene import eff, szene

NAME = "entenparade"
TITEL = "Die Entenparade"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H = (20, 84, 120), (130, 200, 245), (236, 248, 255)
C = {"w": (255, 255, 255), "g": (210, 222, 245), "o": (255, 140, 0), "k": (10, 10, 20), "r": (230, 40, 60), "y": (255, 215, 50), "d": (240, 170, 20)}
MUTTER = ["......www..", ".....wwwww.", ".....wwkww.", ".....wwwwoo", "......rrr..", "w....wwww..", "wwwwwwwwww.", "wwgggwwwww.", ".wwwwwwww.."]
SITZT = ["......www..", ".....wwwww.", ".....wwkww.", ".....wwwwoo", "......rrr..", "....wwwww..", "..wwwgwww..", ".wwwggwwwoo", "wwwwwwwwwoo"]
KUEKEN = ["..yy.", ".ykyo", "y.yy.", "yyyy.", ".yyy."]
KSITZT = ["..yy.", ".ykyo", "..yy.", ".yyyo", "yyyyo"]
MX, KX = 49, (36, 28, 21, 14, 7)                        # Plätze der Mutter und der Küken
DA, FAELLT, TAKT, AUF, DREHT, NOCH, PLUMPS, HOLT, WEG, ENDE = 44, 50, 7, 100, 116, 160, 176, 186, 212, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS_H)
        b.rechteck(0, 15, 64, 1, EIS)


def ente(bild, x, f, sprite, sitz, versatz, links, laeuft, hoch, sitzt, dreh):
    """dreh: 0 bis 1 für eine ganze Drehung im Sprung."""
    x = round(x)
    z = sitz if sitzt else sprite
    b = len(z[0])
    if dreh is not None:
        schmal = abs(math.cos(2 * math.pi * dreh))
        links = math.cos(2 * math.pi * dreh) < 0
        if schmal < 0.5:                                # von vorn gesehen: schmaler
            a = b // 4
            z = [r[a:b - a] for r in z]
        b = len(z[0])
        hoch += round(3 * math.sin(math.pi * dreh))
    y = 13 - len(z) - hoch + (1 if sitzt else 0)
    bild.figur(x - b // 2, y, z, C, spiegeln=links)
    if not sitzt:                                       # orange Füße
        s = (f // 4 + versatz) % 2 if laeuft else 0
        br = 3 if sprite is MUTTER else 1
        r = -1 if links else 1
        bild.rechteck(x - br // 2 - (1 if sprite is MUTTER else 0) + s, 13 - hoch, br if sprite is MUTTER else 1, 1, C["o"])
        bild.rechteck(x + 2 + (1 if sprite is MUTTER else 0) - s, 13 - hoch, 1 if sprite is not MUTTER else 2, 1, C["o"])


def zustand(f, t_fall, t_auf, t_dreh):
    """(rutscht hoch, sitzt, dreh) nach den drei Zeitpunkten."""
    sitzt = t_fall + 5 <= f < t_auf
    hoch = round(4 * math.sin(math.pi * (f - t_fall) / 5)) if t_fall <= f < t_fall + 5 else 0
    dreh = (f - t_dreh) / 14 if t_dreh <= f < t_dreh + 14 else None
    return hoch, sitzt, dreh


def extra(bild, f, leer):
    p = min(1, f / DA)
    gleit = -56 * (1 - p)
    weg = 1.5 * max(0, f - WEG)
    # die Küken, das letzte zuerst
    for n in range(4, -1, -1):
        x = KX[n] + gleit + weg
        hoch, sitzt, dreh = zustand(f, FAELLT + TAKT * (n + 1), AUF + 3 + 2 * n, DREHT + TAKT * (n + 1))
        links = False
        if n == 4:                                      # das kleinste dreht sich gleich noch einmal und noch einmal
            if NOCH <= f < PLUMPS:
                dreh = ((f - NOCH) / 8) % 1
            elif PLUMPS <= f < HOLT:
                hoch, sitzt, dreh = 0, True, None
            elif f >= HOLT:
                continue                                # es reitet nun auf der Mutter
        ente(bild, x, f, KUEKEN, KSITZT, n, links, f < DA or f >= WEG, hoch, sitzt, dreh)
    hoch, sitzt, dreh = zustand(f, FAELLT, AUF, DREHT)
    x, links, laeuft = MX + gleit + weg, False, f < DA or f >= WEG
    if HOLT - 6 <= f < HOLT + 14:                       # sie schaut sich nach dem Kleinen um
        links = True
    ente(bild, x, f, MUTTER, SITZT, 0, links, laeuft, hoch, sitzt, dreh)
    if f >= HOLT:                                       # das kleinste darf auf ihren Rücken
        q = min(1, (f - HOLT) / 12)
        if q < 1:
            kx, ky = KX[4] + (MX - 3 - KX[4]) * q, 13 - 3 * q - 22 * q * (1 - q)
        else:
            kx, ky = x - 3, 9 - (1 if (f // 6) % 2 else 0)
        bild.figur(round(kx) - 2, round(ky) - 4, KUEKEN, C)
    if PLUMPS + 2 <= f < HOLT:                          # schwindelig
        for k in range(3):
            w = f * 0.5 + k * 2.09
            bild.setze(KX[4] + 3.4 * math.cos(w), 6 + 1.2 * math.sin(w), C["y"])


bilder = szene("kammer", [], [eff("ausruf", FAELLT + 4, 14, 59, 0), eff("note", DREHT + 4, 20, 60, 5), eff("herz", HOLT + 8, 24, 32, 3)], ende=ENDE, hinten=hinten, extra=extra)
