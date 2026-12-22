"""Der Marienkäfer hat keinen einzigen Punkt auf dem Rücken und lässt die Fühler hängen. Um Mitternacht rieseln die Funken der Raketen auf ihn herab, und wo einer landet, bleibt ein Punkt, bis er stolz seine Flügel ausbreitet und abhebt."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, weich

NAME = "punktekaefer"
TITEL = "Der Punktekäfer"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 92)
ROT, ROT_H, SCHWARZ, WEISS, FLUEGEL = (235, 30, 45), (255, 110, 110), (18, 16, 32), (255, 255, 255), (190, 220, 255)
KX, KY = 30, 13                                         # Mitte und Fußzeile
KUPPEL = [4, 7, 9, 10, 11, 11, 11]                      # halbe Breite je Zeile von oben
# (Bild der Landung, x im Panzer, y im Panzer, Farbe des Funkens)
PUNKTE = [(92, -6, 4, (255, 90, 90)), (106, 1, 1, (255, 220, 70)), (120, 6, 4, (90, 220, 255)), (132, -2, 4, (255, 130, 220)), (142, 5, 1, (130, 240, 120)), (150, -5, 1, (255, 170, 60))]
KLEIN_WEG, TRAURIG, FROH, KLAPPT, HEBT, ENDE = 58, 42, 154, 168, 178, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((66, 12, 4, PUNKTE[0][3]), (80, 50, 4, PUNKTE[1][3]), (94, 40, 3, PUNKTE[2][3]), (106, 16, 4, PUNKTE[3][3]), (116, 52, 4, PUNKTE[4][3]), (190, 8, 4, PUNKTE[2][3]), (206, 56, 4, PUNKTE[1][3])):
        rakete(bild, f, t, x, y, c, 4)


def funken(bild, f):
    for n, (t, dx, dy, c) in enumerate(PUNKTE):
        u = f - (t - 22)
        if 0 <= u < 22:                                 # der Funke schaukelt herab
            zx, zy = KX + dx, KY - 9 + dy
            x = zx + (1 - u / 22) * (-9 if dx < 0 else 9) + round(math.sin(u * 0.5))
            y = 1 + (zy - 1) * u / 22
            bild.rechteck(round(x), round(y), 2, 1, c)
            bild.setze(round(x), max(0, round(y) - 1), WEISS)


def kaefer(bild, f):
    schwebt = 0
    if f >= HEBT:
        schwebt = 2 * weich(f, HEBT, HEBT + 12) + (1 if (f // 9) % 2 else 0)
    y0 = round(KY - 9 - schwebt)                        # oberste Zeile des Panzers
    offen = weich(f, KLAPPT, KLAPPT + 8)
    traurig = TRAURIG <= f < PUNKTE[1][0]
    # Beine
    for bx in (-7, -1, 6):
        zappel = (f // 3 + bx) % 2 if f >= HEBT else 0
        bild.rechteck(KX + bx + zappel, y0 + 8, 2, 1, SCHWARZ)
        bild.setze(KX + bx + (0 if zappel else 1), y0 + 9, SCHWARZ)
    if offen > 0:                                       # die zarten Flügel schwirren hinten heraus
        oben = (f // 2) % 2
        lang = round(11 * offen)
        for k, (kurz, vorn) in enumerate(((3, 1), (1, 0), (0, 0), (2, 0))):
            y = y0 - 1 + k + (0 if oben else 3)
            bild.rechteck(KX - 7 - lang + kurz, y, max(0, lang - kurz + 2 - vorn), 1, FLUEGEL if k in (1, 2) else (130, 165, 230))
    bild.rechteck(KX - 10, y0 + 7, 21, 1, SCHWARZ)
    for k, h in enumerate(KUPPEL):
        bild.rechteck(KX - h, y0 + k, 2 * h + 1, 1, ROT)
        bild.setze(KX, y0 + k, (150, 14, 34))
    bild.rechteck(KX - 6, y0 + 1, 2, 1, ROT_H)
    for n, (t, dx, dy, c) in enumerate(PUNKTE):         # wo ein Funke gelandet ist, bleibt ein Punkt
        if f >= t:
            bild.rechteck(KX + dx, y0 + dy, 2, 2, WEISS if f < t + 4 else c if f < t + 8 else SCHWARZ)
    # Kopf rechts
    hx, hy = KX + 11, y0 + 3
    bild.rechteck(hx, hy, 5, 5, SCHWARZ)
    bild.rechteck(hx + 5, hy + 1, 1, 3, SCHWARZ)
    if f % 60 in (12, 13, 14) or f >= FROH and (f // 16) % 3 == 0:
        bild.rechteck(hx + 2, hy + 2, 3, 1, WEISS)
    else:
        bild.rechteck(hx + 2, hy + 1, 3, 3, WEISS)
        px = 0 if 22 < f < PUNKTE[0][0] or any(t <= f < t + 8 for t, *_ in PUNKTE) else 1
        bild.rechteck(hx + 2 + px, hy + (2 if traurig else 1), 2, 2, SCHWARZ)
    for q in (1, 4):                                    # Fühler
        if traurig:
            bild.setze(hx + q, hy - 1, (150, 150, 190))
            bild.setze(hx + q + 1, hy - 1, (150, 150, 190))
            bild.setze(hx + q + 2, hy, (150, 150, 190))
        else:
            bild.rechteck(hx + q, hy - 2, 1, 2, (150, 150, 190))
            bild.setze(hx + q + (1 if (f // 8) % 2 else 0), hy - 3, (255, 220, 70))


def kleiner(bild, f):
    """Ein kleiner Käfer mit lauter Punkten spaziert vorbei, am Ende kommt er staunend zurück."""
    if f < KLEIN_WEG:
        x = -8 + 20 * weich(f, 4, 26) - 22 * weich(f, 36, KLEIN_WEG)
        links = f >= 36
    elif f >= FROH:
        x, links = -8 + 11 * weich(f, FROH, FROH + 20), False
    else:
        return
    hop = 1 if f >= HEBT and (f // 6) % 2 else 0
    z = [".rrrr..", "rkrrkk.", "rrrkrkw", "rkrrrkk", ".k..k.."]
    bild.figur(round(x), 9 - hop, z, {"r": ROT, "k": SCHWARZ, "w": WEISS}, spiegeln=links)


def extra(bild, f, leer):
    kaefer(bild, f)
    kleiner(bild, f)
    funken(bild, f)


bilder = szene("kammer", [], [eff("herz", HEBT + 10, 26, 52, 5), eff("herz", HEBT + 38, 22, 52, 5)], ende=ENDE, hinten=hinten, extra=extra)
