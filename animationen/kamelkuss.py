"""Das Kind in der Krippe weint und weint, die drei Könige zeigen ihm Gold, einen Stern und ein Kästchen, doch es weint nur noch lauter, und sie halten sich die Ohren zu. Da schiebt das Kamel seinen langen Hals herein und schleckt dem Kind einmal quer übers Gesicht, und es lacht, dass die Herzen fliegen."""
from szene import szene
from _beiwerk import herz
from _buehne import huepft, weich
from _figurinen import zittern
from _form import mal, strich
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "kamelkuss"
TITEL = "Das Kamel weiß Rat"
MODELL = "Opus 5.6"

WAND = (44, 38, 104)
KOENIG = [".y.y.y.", ".yyyyy.", ".hhhhh.", ".hhkhk.", ".bbbbb.", ".cbbbc.", "ccccccc", "cwccccc", "cwccccc", "cwccccc", ".cccccc", ".d...d."]
FARBEN = ({"c": (235, 45, 65), "h": (248, 206, 170), "b": (240, 244, 255)}, {"c": (70, 140, 255), "h": (190, 124, 80), "b": (90, 60, 80)}, {"c": (60, 200, 110), "h": (232, 176, 130), "b": (240, 170, 70)})
KAMEL = (232, 168, 92)
KAMELKOPF = ["......o.", ".cccccc.", "ccckccc.", "cccccccc", "nccccccc", ".mmcc..."]
CX = 34                                                 # Mitte der Krippe
ZEIGT = (8, 48, 88)                                     # hier ist jeder der drei an der Reihe
OHREN, KAMEL_AB, KAMEL_DA, SCHLECKT, LACHT, ENDE = 122, 134, 164, 170, 190, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (196, 140, 70), (120, 80, 50), 14)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, (150, 92, 60))          # Balken unter dem Dach
        for x in (2, 47):
            b.rechteck(x, 13, 4, 1, (236, 190, 90))


def krippe(b, f, laut, lacht):
    x = CX
    b.rechteck(x - 6, 9, 13, 1, (255, 215, 100))        # Stroh
    for k in range(3):
        b.rechteck(x - 6 + k, 10 + k, 13 - 2 * k, 1, (176, 104, 66) if k % 2 else (206, 130, 80))
    b.setze(x - 5, 13, (176, 104, 66))
    b.setze(x + 5, 13, (176, 104, 66))
    b.rechteck(x - 2, 8, 5, 2, (250, 250, 255))
    w = zittern(f) if laut == 2 and not lacht else 0
    if not lacht:                                       # zugekniffene Augen, weit offener Mund
        z = [".hhh.", "khhhk", "hkhkh", "hmmmh", "hmmmh"] if (f // 5) % 2 or laut > 1 else [".hhh.", "khhhk", "hkhkh", "hhhhh", "hmmmh"]
    elif lacht == 1:                                    # verdutzt
        z = [".hhh.", "hkhkh", "hkhkh", "hhhhh", "hhmhh"]
    else:
        z = [".hhh.", "hkhkh" if (f // 8) % 3 else "hhhhh", "phhhp", "mhhhm", "hmmmh"]
    mal(b, x + 0.5 + w, 8, z, {"h": (255, 214, 184), "k": (30, 20, 50), "m": (225, 40, 80), "p": (255, 160, 150)})
    if not lacht:                                       # die Tränen spritzen
        for k in range(2 + 2 * laut):
            u = (f + 4 * k) % 10
            s = -1 if k % 2 else 1
            b.setze(x + s * (3 + u * (0.35 + 0.12 * laut)), 5 - 0.6 * u + 0.09 * u * u + k * 0.3, (120, 205, 255))


def gabe(b, n, x, y, f):
    x, y = round(x), round(y)
    if n == 0:                                          # Goldstück
        b.rechteck(x - 1, y - 2, 3, 3, (255, 205, 40))
        b.setze(x - 1, y - 2, (255, 250, 190))
    elif n == 1:                                        # Stern am Stiel
        for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
            b.setze(x + dx, y - 1 + dy, (255, 235, 110))
        b.setze(x, y - 1, (255, 255, 235))
    else:                                               # Kästchen
        b.rechteck(x - 1, y - 2, 4, 3, (190, 100, 255))
        b.rechteck(x - 1, y - 1, 4, 1, (255, 225, 90))
    if (f // 5) % 3 == 0:
        b.setze(x + 2, y - 4, (255, 255, 230))


def extra(bild, f, leer):
    n = 0 if f < ZEIGT[1] else 1 if f < ZEIGT[2] else 2
    lacht = 0 if f < SCHLECKT + 4 else 1 if f < LACHT else 2
    laut = 0 if f < ZEIGT[0] + 26 else 1 if f < ZEIGT[1] + 26 else 2
    krippe(bild, f, laut, lacht)
    # die drei Könige: wer nicht helfen konnte, stellt sich hinten wieder an
    for k in sorted(range(3), key=lambda k: -((k - n) % 3)):
        platz = (k - n) % 3
        x = 22 - 9 * platz
        t = ZEIGT[n]
        if n and f < t + 14:
            alt = (k - n + 1) % 3
            x = 22 - 9 * alt + (9 * alt - 9 * platz) * weich(f, t, t + 14)
            geht = True
        else:
            geht = False
        z = list(KOENIG)
        zu_ohr = f >= OHREN and lacht == 0 or platz != 0 and laut == 2 and lacht == 0
        froh = lacht == 2
        if zu(f, 50, 8 + 9 * k) or froh and (f // 9 + k) % 2 or zu_ohr:
            z[3] = ".hhhhh."
        if zu_ohr:
            z[3] = "chhhhhc"
            z[4] = "c" + z[4][1:-1] + "c"
        if geht and (f // 4) % 2:
            z[-1] = "..d.d.."
        y = 13 - (huepft(f + 5 * k, 1, 9) if froh else 0)
        mal(bild, x, y, z, {**FARBEN[k], "y": (255, 205, 50), "w": (255, 250, 235), "k": (15, 10, 25), "d": (120, 90, 120)})
        if platz == 0 and t + 14 * (n > 0) <= f < min(t + 40, OHREN):
            p = weich(f, t + 14 * (n > 0), t + 14 * (n > 0) + 8)
            gabe(bild, k, x + 4 + p, 8 - 2 * p - (f // 6) % 2, f)
            bild.rechteck(round(x) + 2, 7, 2, 1, FARBEN[k]["h"])
    # das Kamel schiebt den Hals herein
    if f >= KAMEL_AB:
        dx = round(30 * (1 - weich(f, KAMEL_AB, KAMEL_DA)))
        kaut = (f // 7) % 2 and f < SCHLECKT
        # Leib mit Höcker am rechten Rand
        bild.rechteck(57 + dx, 7, 9, 4, KAMEL)
        bild.rechteck(60 + dx, 4, 4, 3, KAMEL)
        bild.rechteck(59 + dx, 5, 6, 2, KAMEL)
        for bx in (57, 62):
            bild.rechteck(bx + dx, 11, 2, 3, (196, 132, 70))
        strich(bild, [(57 + dx, 8), (54 + dx, 8), (51 + dx, 5), (49 + dx, 4)], KAMEL, 2)
        hy = 6
        if SCHLECKT <= f < LACHT:
            hy = 8 - round(3 * weich(f, SCHLECKT + 2, LACHT - 4))
        elif f >= LACHT:
            hy = 6 - (huepft(f, 1, 9))
        z = list(KAMELKOPF)
        if zu(f, 48, 30) or lacht and (f // 8) % 2:
            z[2] = "ccccccc."
        if kaut:
            z[5] = "..mmc..."
        mal(bild, 47 + dx, hy, z, {"c": KAMEL, "o": (196, 132, 70), "k": (24, 14, 34), "n": (150, 90, 60), "m": (250, 205, 150)})
        if SCHLECKT <= f < LACHT:                       # die lange Zunge fährt quer übers Gesicht
            lang = round(9 * weich(f, SCHLECKT, SCHLECKT + 5) * (1 - weich(f, LACHT - 5, LACHT)))
            for q in range(lang):
                bild.rechteck(43 - q, hy - (1 if q > 5 else 0), 1, 2, (255, 90, 140))
    if f >= LACHT:                                      # die Herzen fliegen
        for k in (0, 2):
            u = (f - LACHT + 13 * k) % 39
            if u < 30 and f - LACHT >= u:
                herz(bild, CX - 6 + 6 * k, 3 - (u // 12), ((255, 60, 110), (255, 150, 60), (255, 110, 200))[k])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
