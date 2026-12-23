"""Die Henne brütet in der Silvesternacht auf einem seltsamen Ei, das glitzert wie eine Discokugel und bunte Lichtflecken auf die Wand wirft. Um Mitternacht knackt es, und heraus springt ein Küken mit Sonnenbrille, das so lässig tanzt, dass die Henne mittanzen muss."""

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe, weich
from _form import mal
from _manege import note
from _raffen import gerafft
from _stell import platzer, zu

NAME = "discoei"
TITEL = "Das Disco-Ei"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (40, 26, 96), (150, 86, 60), (96, 50, 50)
STROH, STROH_H = (220, 160, 60), (255, 214, 110)
C = {"w": (255, 255, 255), "g": (208, 218, 246), "r": (240, 40, 60), "o": (255, 170, 30), "k": (16, 12, 34)}
HENNE = ["......rr..", "......www.", "......wkwo", "w.....wwwr", "ww...wwww.", "wwwwwwwww.", ".wwgggwww.", "..wwwwww.."]
KUEKEN = ["..yyy..", ".yyyyy.", "kkkkkkk", ".kwykw.", ".yyoyy.", "yyyyyyy", ".yyyyy.", "..o.o.."]
KF = {"y": (255, 220, 50), "w": (120, 130, 220), "k": (16, 12, 34), "o": (255, 120, 30)}
FARBEN = ((255, 80, 120), (90, 210, 255), (255, 220, 70), (130, 240, 130), (220, 130, 255))
NX = 32
STEHT, STAUNT, KNACK, AUF, HENNE_TANZT, ENDE = 66, 84, 116, 140, 176, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    # Lichtflecken wandern über die Wand
    if f < 6:
        return
    stark = f >= STEHT
    for k in range(10 if stark else 5):
        c = FARBEN[k % 5]
        c = tuple(round(w + (v - w) * (0.75 if stark else 0.45)) for v, w in zip(c, WAND))
        x = round((k * 13 + f * (0.35 if k % 2 else -0.25)) % 66) - 1
        y = (1, 6, 3, 9, 11)[k % 5]
        bild.rechteck(x, y, 2, 2, c)
    if f >= AUF:                                        # die Tanzfläche leuchtet
        for k in range(8):
            bild.rechteck(8 * k, 14, 8, 2, FARBEN[(k + f // 12) % 5])


def ei(b, x, y, f, risse=0, oben=True):
    """Disco-Ei, 9 breit und 9 hoch, aus kleinen Spiegeln; oben=False: nur die untere Schale."""
    for r in range(9):
        h = (2, 3, 4, 4, 4, 4, 4, 3, 2)[r]
        if not oben and r < 5:
            continue
        for q in range(-h, h + 1):
            n = (q + 20) // 2 + (r // 2) * 2 + f // 7
            c = FARBEN[n % 5] if n % 3 == 0 else (236, 240, 255) if n % 3 == 1 else (150, 164, 220)
            if not oben and r == 5 and (q + 20) % 2:
                continue
            b.setze(x + q, y - 8 + r, c)
    if oben:
        zick = ((-4, 4), (-3, 3), (-2, 4), (-1, 5), (0, 4), (1, 3), (2, 4), (3, 5), (4, 4))
        for q, r in zick[:risse]:
            b.setze(x + q, y - 8 + r, (20, 14, 50))


def nest(b):
    b.rechteck(NX - 7, 12, 15, 2, STROH)
    for k in range(-7, 8, 2):
        b.setze(NX + k, 12, STROH_H)
    b.setze(NX - 8, 11, STROH_H)
    b.setze(NX + 8, 11, STROH_H)


def henne(b, x, y, f, links=False, froh=False, fluegel=False):
    z = list(HENNE)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "w")
    if fluegel:
        z[4], z[5] = "ww...wwwww", ".wwwwwwwww"
    mal(b, x, y - 1, z, C, links)
    for s in (-1, 1):
        b.setze(round(x) + s, y, C["o"])


def extra(bild, f, leer):
    if f < STEHT:                                       # sie sitzt und wundert sich
        nest(bild)
        wackelt = (f // 3) % 2 if 40 < f else 0
        z = list(HENNE)
        if zu(f, 46, 12):
            z[2] = z[2].replace("k", "w")
        scheibe(bild, NX, 10, 3, (236, 240, 255))
        for k in range(4):                              # es glitzert unter ihren Federn hervor
            bild.setze(NX - 4 + 3 * k, 10 + (k + f // 6) % 2, FARBEN[(k + f // 6) % 5])
        mal(bild, NX, 9 - wackelt, z, C)
        nest(bild)
        if 44 <= f:
            ausruf(bild, 42, 1)
        return
    # daneben steht sie und staunt
    p = weich(f, STEHT, STAUNT)
    hx, hy = NX - 19 * p, 9 + 4 * p - 8 * p * (1 - p)
    if f < AUF:
        ei(bild, NX, 11, f, risse=0 if f < KNACK else min(9, (f - KNACK) // 2))
        if f >= KNACK and (f // 2) % 2:
            platzer(bild, f, KNACK, NX, 6, (255, 255, 255), 8, 12)
    else:
        u = f - AUF
        if u < 16:                                      # die obere Schale fliegt davon
            for r in range(4):
                h = (2, 3, 4, 4)[r]
                for q in range(-h, h + 1):
                    bild.setze(NX + q + u * 1.6, 3 + r - u * 0.8, (236, 240, 255) if (q + r) % 2 else FARBEN[r])
        ei(bild, NX, 11, f, oben=False)
        # das Küken tanzt erst im Ei, dann auf dem Nest
        dx = (0, 1, 0, -1)[(f // 6) % 4]
        ky = 8 - huepft(f, 1, 8) if u > 8 else 11 - u // 3
        z = list(KUEKEN)
        if (f // 8) % 2:
            z[4], z[5] = "yyyoyyy", ".yyyyy."
            z[7] = ".o...o."
        mal(bild, NX + 0.5 + dx, ky, z[:7] if u < 8 else z, KF)
        ei(bild, NX, 11, f, oben=False)
    nest(bild)
    tanzt = f >= HENNE_TANZT
    if tanzt:
        henne(bild, 13 + (0, 1, 0, -1)[(f // 6) % 4], 13 - huepft(f + 4, 3, 8), f, links=(f // 16) % 2 == 1, froh=True, fluegel=(f // 8) % 2 == 1)
    else:
        henne(bild, hx, round(hy), f, links=f < STAUNT)
        if KNACK <= f < KNACK + 20 or AUF <= f < AUF + 20:
            ausruf(bild, 21, 1)
    if f >= AUF + 12:
        k = f // 14
        note(bild, (46, 54, 49, 58)[k % 4], 2 + (f // 5) % 2 + k % 3, FARBEN[k % 5])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
