"""Der große Springbrunnen ist zugefroren, und um Mitternacht kommt kein einziger Tropfen. Da setzen sich fünf Frösche auf den Rand, holen tief Luft und spritzen bunte Bögen in die Nacht, einer schöner als der andere."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, kind
from _form import mal

NAME = "froschfontaene"
TITEL = "Die Froschfontäne"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 92)
STEIN, STEIN_D, EIS, EIS_H = (140, 146, 190), (94, 100, 150), (150, 215, 255), (235, 250, 255)
FROSCH = [".w...w.", "gkgggkg", "ggggggg", ".hhhhh.", "gg.g.gg"]
VOLL = [".w...w.", "gkgggkg", "ggggggg", "hhhhhhh", "ghhhhhg"]
FF = {"g": (60, 200, 80), "h": (190, 245, 130), "w": (255, 255, 255), "k": (20, 20, 40)}
# Platz auf dem Brunnen (x, Zeile der Füße), Farbe des Strahls
FROESCHE = ((19, 11, (255, 90, 120)), (27, 11, (255, 210, 70)), (36, 9, (110, 240, 140)), (45, 11, (90, 200, 255)), (53, 11, (225, 130, 255)))
KOMMT, LUFT, SPRITZT, ENDE = 32, 96, 110, 230


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 3), (13, 1), (60, 2)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(15, 12, 43, 1, (225, 230, 250))      # Rand des Beckens
        b.rechteck(16, 13, 41, 2, STEIN)
        b.rechteck(17, 14, 39, 1, STEIN_D)
        b.rechteck(33, 10, 7, 2, STEIN)                 # Säule in der Mitte
        b.rechteck(32, 10, 9, 1, (225, 230, 250))
        b.rechteck(18, 11, 14, 1, EIS)                  # alles gefroren
        b.rechteck(41, 11, 14, 1, EIS)
        for x in (21, 29, 44, 52):
            b.setze(x, 11, EIS_H)
    if f < KOMMT + 40:                                  # der gefrorene Strahl
        weg = weich(f, KOMMT + 18, KOMMT + 34)
        for k in range(round(7 * (1 - weg))):
            bild.rechteck(36 - (1 if k < 2 else 0), 9 - k, 3 if k < 2 else 1, 1, EIS_H if k % 2 else EIS)


def strahl(bild, f, t, dauer, x0, y0, x1, y1, hoch, farbe):
    """Ein geschlossener Wasserbogen von (x0, y0) nach (x1, y1); weiße Tropfen laufen darin mit."""
    u = f - t
    if not 0 <= u < dauer + 12:
        return
    m = round(1.6 * max(abs(x1 - x0), 2 * hoch))
    for k in range(m + 1):
        p = k / m
        if p * 12 > u or u - p * 12 > dauer:            # wächst am Anfang, reißt am Ende ab
            continue
        x, y = bogen(p, x0, y0, x1, y1, hoch)
        bild.setze(x, max(0, y), (255, 255, 255) if (k - f) % 9 == 0 else farbe)


def extra(bild, f, leer):
    s = SPRITZT
    o = [(x, y - 4) for x, y, _ in FROESCHE]
    c = [q[2] for q in FROESCHE]
    # erst von außen zur Mitte, dann springbrunnenartig nach außen, zuletzt der große Regenbogen
    strahl(bild, f, s, 24, *o[0], 33, 6, 4.5, c[0])
    strahl(bild, f, s, 24, *o[4], 39, 6, 4.5, c[4])
    strahl(bild, f, s + 38, 24, *o[1], 13, 13, 4.5, c[1])
    strahl(bild, f, s + 38, 24, *o[3], 59, 13, 4.5, c[3])
    strahl(bild, f, s + 40, 22, 35, 5, 30, 11, 4, c[2])
    strahl(bild, f, s + 40, 22, 37, 5, 42, 11, 4, c[2])
    for n, (a, b) in enumerate(((19, 53), (21, 51), (23, 49))):
        strahl(bild, f, s + 76 + 4 * n, 34, a, 7 + n, b, 7 + n, 6.5 - 0.2 * n, c[(0, 1, 3)[n]])
    for n, (x, y, _) in enumerate(FROESCHE):            # hüpfen von rechts am Rand entlang auf ihren Platz
        t = KOMMT + 9 * n
        if f < t:
            continue
        weite = 70 - x
        p = (f - t) / (10 + weite * 0.4)
        spruenge = max(1, round(weite / 13))
        if p < 1:
            q = p * spruenge
            k = int(q)
            von, zu_ = 70 - weite * k / spruenge, 70 - weite * (k + 1) / spruenge
            fx, fy = bogen(q - k, von, 13 if k == 0 else 11, zu_, y if k == spruenge - 1 else 11, 4)
        else:
            fx, fy = x, y
        z = list(FROSCH)
        if LUFT <= f < SPRITZT:                         # dicke Backen
            z = list(VOLL)
            fy -= (f // 3) % 2 if f > LUFT + 6 else 0
        elif f % 48 < 3:
            z[1] = z[1].replace("k", "g")
        mal(bild, fx, fy, z, FF, n > 2)
    # das Kind wartet vergeblich und jubelt dann
    froh = f > SPRITZT + 8
    y = 13 - (huepft(f, 2) if froh else (f // 14) % 2 if f < KOMMT else 0)
    kind(bild, 6, y, f, froh=froh)


bilder = szene("kammer", [], [eff("frage", 18, 26, 13, 4), eff("ausruf", KOMMT + 8, 14, 12, 3), eff("herz", SPRITZT + 20, 22, 9, 3)], ende=ENDE, hinten=hinten, extra=extra)
