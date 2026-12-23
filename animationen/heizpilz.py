"""Die Maus bibbert unter dem großen roten Pilz, da klopft sie an seinen Stiel, und der Hut fängt an zu glühen. Rundherum schmilzt der Schnee, Blumen gehen auf, und nach und nach kommen Hase und Bär dazu und wärmen sich an ihrem Heizpilz."""

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _gestalten import MAUS, MF, huepft
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen
from _stell import zu

NAME = "heizpilz"
TITEL = "Der Heizpilz"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (22, 34, 104), (225, 232, 250), (120, 136, 192)
WIESE, WIESE_D = (80, 200, 80), (40, 130, 60)
PX = 33
KLOPFT, GLUEHT, HASE, BAER, ENDE = 48, 74, 118, 146, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    r = 27 * weich(f, GLUEHT + 6, GLUEHT + 90)          # der Schnee schmilzt von innen nach außen
    if r > 0.5:
        for x in range(64):
            if abs(x - PX) <= r:
                bild.setze(x, 14, WIESE)
                bild.setze(x, 15, WIESE_D)


def blume(b, x, farbe, p):
    h = round(3 * p)
    if h > 0:
        b.rechteck(x, 14 - h, 1, h, WIESE)
    if h >= 2:
        b.setze(x, 13 - h, farbe)
        b.setze(x - 1, 14 - h, farbe)
        b.setze(x + 1, 14 - h, farbe)
        b.setze(x, 14 - h, (255, 240, 130))


def extra(bild, f, leer):
    glut = round(weich(f, GLUEHT, GLUEHT + 24) * 6) / 6
    puls = glut >= 1 and (f // 10) % 2                  # der Hut pulsiert leicht
    hut = (255, 134, 50) if puls else mischen((214, 34, 60), (255, 110, 40), glut)
    unten = mischen((250, 226, 214), (255, 226, 110), glut)
    # Flocken, nur wo es noch kalt ist
    for k in range(9):
        x = (7 * k + 3) % 64
        y = (f * 0.3 + 5.3 * k) % 14
        if glut < 0.5 or abs(x - PX) > 27 * weich(f, GLUEHT + 6, GLUEHT + 90) + 2:
            if not (PX - 10 <= x <= PX + 10 and y < 8) and not 15 <= x <= 29:
                bild.setze(x, y, (226, 234, 255))
    # ein warmer Schein rund um den Hut, der leise pulsiert
    if glut > 0.3:
        for rx, ry, p in ((23, 10.5, 0.13), (17 + puls, 8.6, 0.28)):
            for y in range(14):
                for x in range(64):
                    if ((x - PX) / rx) ** 2 + ((y - 4) / ry) ** 2 <= 1:
                        bild.setze(x, y, mischen(HIMMEL, (255, 130, 50), p * glut))
    # Pilz: Stiel mit Gesicht, Hut mit Punkten
    bild.rechteck(PX - 2, 7, 5, 7, (255, 244, 224))
    bild.setze(PX - 3, 13, (255, 244, 224))
    bild.setze(PX + 3, 13, (255, 244, 224))
    wach = f >= GLUEHT - 8
    if wach and not zu(f, 50, 20):
        bild.setze(PX - 1, 9, (50, 24, 60))
        bild.setze(PX + 1, 9, (50, 24, 60))
        bild.setze(PX, 11, (230, 70, 100))
    else:
        bild.setze(PX - 1, 10, (150, 110, 120))
        bild.setze(PX + 1, 10, (150, 110, 120))
    for y, halb in ((0, 4), (1, 6), (2, 8), (3, 9), (4, 10), (5, 10)):
        bild.rechteck(PX - halb, y, 2 * halb + 1, 1, hut)
    bild.rechteck(PX - 9, 6, 19, 1, unten)
    for dx, dy in ((-6, 3), (-1, 1), (4, 3), (0, 4), (8, 4)):
        bild.rechteck(PX + dx, dy, 2, 2 if dy < 4 else 1, (255, 255, 255))
    # Blumen
    for x, c, t in ((17, (255, 110, 150), 112), (4, (255, 214, 70), 130), (57, (190, 150, 255), 134), (41, (255, 214, 70), 106)):
        blume(bild, x, c, weich(f, t, t + 16))
    # die Maus: bibbert, klopft, freut sich
    kalt = f < GLUEHT + 10
    klopft = KLOPFT <= f < KLOPFT + 20
    mx = 21 + 6 * weich(f, KLOPFT - 14, KLOPFT - 2) - 3 * weich(f, GLUEHT, GLUEHT + 14)
    if klopft:
        mx += (f // 4) % 2
        if (f // 4) % 2:
            for dx, dy in ((0, -1), (1, -2), (0, 1)):
                bild.setze(PX - 3 + dx - 1, 9 + dy, (255, 236, 120))
    blau = 1 - weich(f, GLUEHT + 4, GLUEHT + 30)        # vor Kälte ist sie ganz blau
    z = list(MAUS)
    if zu(f, 44) or not kalt and (f // 14) % 3 == 0:
        z[2] = z[2].replace("k", "b")
    fell = tuple(round(v + (w - v) * round(blau * 4) / 4) for v, w in zip(MF["b"], (96, 150, 255)))
    mal(bild, mx + (zittern(f) if kalt and f < KLOPFT - 14 else 0), 13, z, {**MF, "b": fell})
    if f < KLOPFT and f % 26 < 18:                      # ihr Atem steht in der kalten Luft
        u = f % 26
        bild.rechteck(round(mx) + 4 + u // 6, 10 - u // 6, 2, 1, (206, 224, 255))
    # Hase und Bär kommen dazu
    if f >= HASE:
        x = -5 + 15 * weich(f, HASE, HASE + 30)
        laeuft = f < HASE + 30
        haeschen(bild, x, 13 - (huepft(f, 3, 8) if laeuft else 0), f, froh=not laeuft)
    if f >= BAER:
        x = 70 - 23 * weich(f, BAER, BAER + 32)
        baerchen(bild, x, 13, f, geht=f < BAER + 32, froh=f >= BAER + 40)
    if f >= 192:
        herz(bild, 17, 2 + (f // 10) % 2)
        herz(bild, 50, 2 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
