"""Der Kater schaut mit seiner riesigen Brille in den Himmel, in beiden Gläsern spiegelt sich das Feuerwerk, eine Rakete saust vom linken Glas hinüber ins rechte und platzt dort. Und als er die Brille abnimmt, hat er selbst zwei Sterne in den Augen."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "brillenfeuerwerk"
TITEL = "Feuerwerk in der Brille"
MODELL = "Opus 5.6"

NACHT, FELL, FELL_D, ROSA, WEISS = (14, 18, 74), (255, 146, 46), (214, 100, 24), (255, 130, 160), (255, 248, 236)
GESTELL, GLANZ = (240, 40, 90), (120, 140, 220)
GL, GR, GB, GH = 11, 35, 18, 8                          # linkes und rechtes Glas: linke Spalte, Breite, Höhe
GY = 3                                                  # oberste Zeile der Gläser
FARBEN = (((255, 240, 120), (255, 80, 110)), ((190, 245, 255), (90, 170, 255)), ((230, 255, 160), (90, 230, 130)), ((255, 220, 255), (255, 120, 220)))
# (Bild, Glas 0/1, Spalte im Glas, Zeile, Größe, Farbe)
BLUMEN = ((38, 0, 6, 4, 4, 0), (62, 1, 11, 3, 4, 1), (80, 0, 12, 4, 4, 2), (134, 1, 9, 4, 6, 3), (146, 0, 8, 4, 5, 0))
SAUST, DRUEBEN, RUNTER, STERNE, ENDE = 104, 134, 176, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        gesicht(b, 0 if b is leer else f)


def gesicht(b, f):
    """Katergesicht so groß wie das ganze Bild."""
    for k in range(16):
        halb = (0, 0, 24, 25, 26, 27, 27, 27, 27, 27, 27, 26, 26, 25, 24, 22)[k]
        if halb:
            b.rechteck(32 - halb, k, 2 * halb, 1, FELL)
    ohr = 1 if f % 60 in (30, 31, 32, 36, 37, 38) else 0
    for s in (-1, 1):                                   # Ohren
        for k in range(6):
            x = 32 + s * (24 - k // 2) - (6 if s > 0 else 0)
            b.rechteck(x, k - ohr * (k < 1), 6 if k > 1 else 3, 1, FELL)
        b.rechteck(32 + s * 22 - (2 if s > 0 else 0), 2, 3, 2, ROSA)
    for x in (30, 33):                                  # Streifen auf der Stirn
        b.rechteck(x, 2, 1, 2, FELL_D)
    b.rechteck(27, 12, 10, 4, WEISS)                    # Schnauze
    b.rechteck(30, 12, 4, 1, ROSA)
    b.rechteck(31, 13, 2, 1, ROSA)
    for s in (-1, 1):
        for k in range(8):
            b.setze(31.5 + s * (8.5 + k), 14 - (k > 4), WEISS)


def extra(bild, f, leer):
    runter = round(5 * weich(f, RUNTER, RUNTER + 16) + 9 * weich(f, RUNTER + 16, RUNTER + 26))
    # darunter die Augen: groß, mit Sternen darin
    if f >= RUNTER:
        blinzelt = f < RUNTER + 4 or zu(f, 44, 30)
        for cx in (GL + 9, GR + 8):
            if blinzelt:
                bild.rechteck(cx - 5, 7, 11, 1, FELL_D)
                continue
            for k, h in enumerate((3, 5, 5, 5, 5, 4)):
                bild.rechteck(cx - h, 4 + k, 2 * h + 1, 1, (24, 40, 120))
            if f >= STERNE - 8:                         # die Sterne funkeln und drehen sich ein wenig
                gross = (f // 7) % 2
                c = (255, 230, 80)
                bild.rechteck(cx - 1, 5, 3, 4, c)
                bild.rechteck(cx - 2 - gross, 6, 5 + 2 * gross, 1, c)
                bild.rechteck(cx, 4, 1, 6, c)
                bild.setze(cx - 2, 9, c)
                bild.setze(cx + 2, 9, c)
                bild.setze(cx, 7, (255, 255, 230))
            else:
                bild.rechteck(cx - 2, 5, 2, 2, WEISS)
    # die Brille
    y0 = GY + runter
    if y0 < 16:
        for x0 in (GL, GR):
            bild.rechteck(x0 - 1, y0 - 1, GB + 2, GH + 2, GESTELL)
            if f < RUNTER:
                bild.rechteck(x0, y0, GB, GH, NACHT)
            else:                                       # abgenommen sieht man durch die Gläser hindurch
                bild.rechteck(x0, y0, GB, GH, (150, 120, 130))
        bild.rechteck(GL + GB, y0 + 2, GR - GL - GB, 1, GESTELL)
        for s, x in ((-1, GL - 2), (1, GR + GB + 1)):   # Bügel
            bild.rechteck(min(x, x + 3 * s), y0 + 2, 4, 1, GESTELL)
    if f < RUNTER:
        for x0 in (GL, GR):                             # ein paar Sterne spiegeln sich
            bild.setze(x0 + 3, y0 + 1, (160, 170, 230))
            bild.setze(x0 + 14, y0 + 5, (160, 170, 230))
        alt = [z[:] for z in bild.px]
        for t, g, x, y, r, c in BLUMEN:
            x0 = (GL, GR)[g]
            u = f - t + 14
            if 0 <= u < 14 and t != DRUEBEN:            # steigt im Glas auf
                h = y0 + GH - 1 - (GH - 1 - y) * u / 14
                bild.rechteck(x0 + x, round(h), 1, 2, (255, 230, 150))
            strahlen(bild, f, t, x0 + x, y0 + y, FARBEN[c], r, NACHT, 30)
        if SAUST <= f < DRUEBEN:                        # quer vom linken Glas hinüber ins rechte
            p = (f - SAUST) / (DRUEBEN - SAUST)
            x = GL + 2 + (GR + 9 - GL - 2) * p
            y = y0 + GH - 1 - (GH - 1.5) * math.sin(math.pi * min(1, p * 0.9 + 0.05))
            for k in range(7):
                q = max(0, p - 0.018 * k)
                xx = GL + 2 + (GR + 9 - GL - 2) * q
                yy = y0 + GH - 1 - (GH - 1.5) * math.sin(math.pi * min(1, q * 0.9 + 0.05))
                bild.rechteck(round(xx), round(yy), 2 if k < 2 else 1, 2 if k < 2 else 1, ((255, 255, 255), (255, 240, 150), (255, 210, 80), (255, 170, 60), (240, 120, 50), (190, 80, 60), (130, 60, 80))[k])
        for y in range(16):                             # nur in den Gläsern ist es zu sehen
            for x in range(64):
                if not (y0 <= y < y0 + GH and (GL <= x < GL + GB or GR <= x < GR + GB)):
                    bild.px[y][x] = alt[y][x]
        if SAUST <= f < DRUEBEN:                        # auf dem Steg blitzt es kurz auf
            p = (f - SAUST) / (DRUEBEN - SAUST)
            x = GL + 2 + (GR + 9 - GL - 2) * p
            if GL + GB <= x < GR:
                bild.rechteck(GL + GB, y0 + 2, GR - GL - GB, 1, (255, 240, 150))
        for x0 in (GL, GR):                             # Glanz in der Ecke
            bild.setze(x0, y0, GLANZ)
            bild.setze(x0 + 1, y0, GLANZ)
            bild.setze(x0, y0 + 1, GLANZ)
    staunt = 40 <= f < RUNTER
    bild.rechteck(31, 14, 2, 2 if staunt and (f // 12) % 2 or staunt and f > DRUEBEN else 1, (190, 40, 70))
    if f >= STERNE + 6:
        herz(bild, 32, 7 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
