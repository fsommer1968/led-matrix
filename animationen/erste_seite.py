"""Der Bär blättert im dicken Buch des alten Jahres, eine Blume, eine Sonne, ein buntes Blatt, ein Schneemann, dann klappt er es zu. Die Maus bringt ein neues Buch, und alle Seiten darin sind noch leer, da tappt sie mit bunten Pfoten quer über die erste Seite, und die Tapser leuchten auf wie ein kleines Feuerwerk."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import weich
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import mischen, zimmer
from _strahlen import strahlen

NAME = "erste_seite"
TITEL = "Die erste Seite"
MODELL = "Opus 5.6"

WAND = (52, 40, 100)
FALZ, BREIT, OBEN, HOCH = 41, 18, 1, 12                 # Falz, Breite einer Seite, oberste Zeile, Höhe
PAPIER, RAND = (252, 248, 230), (206, 200, 190)
ALT, NEU, NACHT = (200, 50, 60), (40, 110, 230), (18, 24, 96)
BLUME = [".rr.rr.", "rrryrrr", ".ryyyr.", "rrryrrr", ".rrgrr.", "...g...", ".g.g.g.", "..ggg..", "...g..."]
SONNE = ["y..y..y", ".y.y.y.", "..yyy..", "yyyyyyy", "..yyy..", ".y.y.y.", "y..y..y"]
LAUB = ["...o...", ".o.o.o.", ".ooooo.", "ooorooo", ".oororr", "..ror..", "...r...", "...r..."]
MANN = ["..kkk..", ".kkkkk.", "..wkw..", "..woo..", ".rrrrr.", ".wwwww.", "wwwkwww", "wwwkwww", ".wwwww."]
BILDER = ((BLUME, {"r": (255, 90, 150), "y": (255, 190, 0), "g": (0, 160, 70)}), (SONNE, {"y": (255, 170, 0)}),
          (LAUB, {"o": (255, 120, 20), "r": (200, 40, 20)}), (MANN, {"k": (60, 40, 120), "w": (150, 190, 250), "o": (255, 120, 0), "r": (230, 40, 60)}))
START, TAKT = 24, 20
SCHLUSS, LEGT, STEHT, KOMMT, DA, AUF, OFFEN, TAPPT, DRUEBEN, GLUEHT, ENDE = 92, 108, 120, 118, 144, 150, 166, 172, 212, 216, 254
BUNT = ((255, 50, 80), (255, 170, 0), (0, 170, 90), (50, 130, 255), (200, 60, 230))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def seite(b, breit, seitenbild=None, farbe=PAPIER, links=False):
    """Eine Buchseite, auf breit Spalten verkürzt, rechts oder links vom Falz."""
    w = round(breit)
    if w <= 0:
        return
    x0 = FALZ - w if links else FALZ + 1
    b.rechteck(x0, OBEN, w, HOCH, farbe)
    b.rechteck(x0 if links else x0 + w - 1, OBEN, 1, HOCH, RAND if farbe == PAPIER else farbe)
    if seitenbild and w > 8:
        z, fb = seitenbild
        n = max(map(len, z))
        for dy, r in enumerate(z):
            for q in range(round(n * w / BREIT)):
                c = r[min(n - 1, int(q * BREIT / w))]
                if c != ".":
                    b.setze(x0 + round((w - n * w / BREIT) / 2) + q, OBEN + (HOCH - len(z)) // 2 + dy, fb[c])


def einband(b, x0, x1, farbe):
    b.rechteck(x0, OBEN, x1 - x0 + 1, HOCH + 1, farbe)


def extra(bild, f, leer):
    froh = f >= GLUEHT
    # das alte Buch: vier Bilder, eins nach dem anderen
    if f < LEGT:
        if f < SCHLUSS:
            einband(bild, FALZ - BREIT - 1, FALZ + BREIT + 1, ALT)
            n, v = divmod(max(0, f - START), TAKT) if f >= START else (0, 0)
            n = min(3, n)
            dreht = f >= START and n < 3 and v < 12
            jetzt = min(3, n + (1 if f >= START and n < 3 else 0))
            seite(bild, BREIT, None, links=True)
            seite(bild, BREIT, BILDER[jetzt])
            if dreht:
                c = math.cos(math.pi * v / 12)
                if c > 0:
                    seite(bild, BREIT * c, BILDER[n])
                else:
                    seite(bild, -BREIT * c, links=True, farbe=(236, 230, 214))
        else:                                           # zugeklappt
            c = math.cos(math.pi * weich(f, SCHLUSS, LEGT - 3))
            einband(bild, FALZ - BREIT - 1, FALZ, ALT)
            seite(bild, BREIT, None, links=True)
            if c > 0:
                w = round((BREIT + 1) * c)
                einband(bild, FALZ, FALZ + w, ALT)
                seite(bild, BREIT * c, BILDER[3])
            else:
                w = round((BREIT + 1) * -c)
                einband(bild, FALZ - w, FALZ, ALT)
        bild.rechteck(FALZ, OBEN, 1, HOCH, RAND if f < SCHLUSS + 8 else ALT)
    # dann rutscht es hinüber und wird zum Podest für den Bären
    liegt = f >= LEGT
    q = weich(f, LEGT, STEHT)
    if liegt:
        h = round(13 - 11 * q)
        x = round((FALZ - BREIT - 1) * (1 - q))
        breit = round(20 - 5 * q)
        bild.rechteck(x, 14 - h, breit, h, ALT)
        bild.rechteck(x + 1, 14 - max(1, h - 1), breit - 1, 1, PAPIER)
    # das neue Buch schiebt die Maus herein
    if f >= KOMMT:
        x1 = FALZ + 40 * (1 - weich(f, KOMMT, DA))
        if f < AUF:
            b0 = round(x1) - BREIT - 1
            bild.rechteck(b0, OBEN, BREIT + 2, HOCH + 1, NEU)
            bild.rechteck(b0 + 2, OBEN + 2, BREIT - 2, 1, (150, 200, 255))
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(b0 + 10 + dx, OBEN + 7 + dy, (255, 220, 80))
        else:
            c = -math.cos(math.pi * weich(f, AUF, OFFEN))
            p = round(6 * weich(f, GLUEHT, GLUEHT + 10)) / 6
            farbe = mischen(PAPIER, NACHT, p)
            einband(bild, FALZ - BREIT - 1, FALZ, NEU)
            seite(bild, BREIT, farbe=farbe, links=True)
            if c < 0:
                einband(bild, FALZ - round((BREIT + 1) * -c), FALZ, NEU)
            else:
                einband(bild, FALZ, FALZ + round((BREIT + 1) * c), NEU)
                seite(bild, BREIT * c, farbe=farbe)
            bild.rechteck(FALZ, OBEN, 1, HOCH, mischen(RAND, NACHT, p))
            # die Tapser quer über die Seiten
            for k in range(10):
                t = TAPPT + 4 * k
                x, y = 57 - 3.7 * k, 10 - 0.7 * k - (k % 2)
                if f >= t + 3 and p < 1:
                    c = BUNT[k % 5]
                    x, y = round(x) - 1, round(y)           # zwei Zehen, Ballen
                    for dx, dy in ((0, -1), (2, -1), (0, 0), (1, 0), (2, 0), (1, 1)):
                        bild.setze(x + dx, y + dy, c)
            if f >= GLUEHT + 11:
                for k, (x, y, cc) in enumerate(((54, 8, 0), (46, 5, 1), (36, 7, 2), (28, 5, 3))):
                    strahlen(bild, f, GLUEHT + 11 + 3 * k, x, y, ((255, 250, 220), BUNT[cc]), r=3.4, grund=NACHT, dauer=60)
    # der Bär blättert
    auf = 2 if f >= STEHT else round(2 * weich(f, STEHT - 8, STEHT))
    baer(bild, 7, 13 - auf - (huepft(f, 1, 9) if froh else 0), f, froh=froh, schreck=TAPPT + 8 <= f < TAPPT + 24)
    if START - 6 <= f < LEGT - 4 and (f - START) % TAKT < 12:
        v = (f - START) % TAKT                          # die Tatze streicht die Seite hinüber
        lang = 11 * math.sin(math.pi * (v + 6) / 18 if v < 12 else 0)
        strich(bild, [(11, 9), (11 + lang * 0.5, 8), (11 + lang, 6)], (222, 142, 74), 2)
    # die Maus
    if f >= KOMMT:
        if f < TAPPT:
            mx, my, links = FALZ + 4 + 40 * (1 - weich(f, KOMMT, DA)), 13, True
            if f >= AUF:
                mx = max(mx, FALZ + 4 + 16.5 * weich(f, AUF, OFFEN))
        elif f < DRUEBEN:
            p = (f - TAPPT) / (DRUEBEN - TAPPT)
            mx, my, links = 61 - 37 * p, 13 - 8 * p, True
        else:
            p = weich(f, DRUEBEN, DRUEBEN + 6)
            mx, my, links = 24 - 5 * p, 5 + 8 * p - 0 * p, True
        if froh:
            my -= huepft(f, 1, 8)
        maus(bild, mx, my, f, links=links if f < GLUEHT + 4 else False, zu_=froh and (f // 9) % 3 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
