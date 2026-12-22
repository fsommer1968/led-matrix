"""Am Neujahrsmorgen fegt der Wichtel das Konfetti zu einem ordentlichen Haufen zusammen, und zweimal springt ihm der Welpe mitten hinein. Beim dritten Mal schaut er sich verstohlen um und springt selbst."""
import math

from szene import eff, gestalt, szene
from _buehne import huepft, weich

NAME = "konfettihaufen"
TITEL = "Der Konfettihaufen"
MODELL = "Opus 5.6"

HIMMEL, SONNE, SCHNEE = (120, 175, 235), (255, 225, 130), (240, 244, 255)
BUNT = ((255, 40, 80), (255, 200, 0), (40, 130, 255), (40, 190, 80), (200, 60, 255))
WF = {"w": (250, 250, 255), "r": (228, 20, 40), "h": (236, 190, 156), "k": (20, 12, 10), "g": (0, 130, 60), "b": (110, 56, 20)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
SCHRITT = WICHTEL[:-1] + ["..bb.."]
HUND = {h: [gestalt("husky_dunkel", h, k)[0] for k in range(len(gestalt.__globals__["bk"].FIGUREN["husky_dunkel"]["haltungen"][h]))] for h in ("sitzt", "geht")}
DF = {**gestalt("husky_dunkel")[1]}
STIEL, BORSTEN = (190, 120, 50), (255, 190, 60)
HX = 26                                                 # Mitte des Haufens
FEGT1, SPRUNG1, FEGT2, SPRUNG2, FEGT3, SCHAUT, SPRUNG3, FREUT, ENDE = 10, 54, 88, 126, 160, 192, 210, 222, 252
LANG, HOLT = 32, 14                                     # so lange fegt er, so lange läuft er vorher nach rechts
# die Schnipsel: Platz am Boden, wenn alles verstreut liegt
STREU = tuple(((k * 7) % 32 + 30, 14 + k % 2, k % 5) for k in range(14))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        b.rechteck(57, 0, 7, 3, SONNE)                  # die Morgensonne
        b.rechteck(59, 3, 5, 1, SONNE)


def runde(f):
    """Beginn des Fegens im laufenden Durchgang."""
    return FEGT1 if f < SPRUNG1 + 8 else FEGT2 if f < SPRUNG2 + 8 else FEGT3


def besen_x(f):
    """Linke Kante des Wichtels: Er läuft nach rechts und fegt dann alles nach links zusammen."""
    t = runde(f)
    if f < t:
        return 57 - (22 * (1 - weich(f, t - HOLT, t)) if t != FEGT1 else 0)
    return 57 - 22 * weich(f, t, t + LANG)


def haufen(bild, f):
    x = besen_x(f) - 3
    fegt = f >= runde(f)
    rest = f >= SPRUNG3 + 10
    voll = 0
    for sx, sy, farbe in STREU:
        da = min(sx, x - 1) if fegt and not rest else sx    # der Besen schiebt die Schnipsel vor sich her
        if fegt and not rest and (f >= runde(f) + LANG - 3 or da < HX + 6):
            voll += 1
            continue
        bild.rechteck(round(da), sy, 2, 1, BUNT[farbe])
    if voll:                                            # der Haufen wächst
        h = min(5, 1 + voll * 5 // 13)
        for y in range(h):
            b = 2 * (h - y) + 1
            for i in range(-(b // 2), b // 2 + 1):
                bild.setze(HX + i, 14 - y, BUNT[(i // 2 + 2 * y + 40) % 5])


def wirbel(bild, f):
    """Platsch! Alles fliegt hoch und rieselt wieder herunter."""
    for n, t in enumerate((SPRUNG1 + 8, SPRUNG2 + 8, SPRUNG3 + 10)):
        u = f - t
        if 0 <= u < 34:
            for k in range(14):
                sx = STREU[k][0]
                x = HX + (sx - HX) * min(1, u / 16) + math.sin(u * 0.3 + k)
                y = 12 - (0.85 + 0.07 * (k * 5 % 11)) * u + 0.05 * u * u
                if 0 <= y < 14:
                    bild.rechteck(round(x), round(y), 2, 1, BUNT[(k + n) % 5])


def arme_hoch(bild, x, hopp):
    for d in (-1, 6):
        bild.linie(x + (0 if d < 0 else 5), 11 - hopp, x + d, 9 - hopp, WF["g"])
        bild.setze(x + d, 8 - hopp, WF["h"])


def wichtel(bild, f):
    if f >= SPRUNG3:
        if f < SPRUNG3 + 10:                            # jetzt springt er selbst
            p = (f - SPRUNG3) / 10
            bild.figur(round(35 - 12 * p), max(0, round(5 - 18 * p * (1 - p))), WICHTEL, WF, spiegeln=True)
        else:
            hopp = huepft(f, 3, 10) if f >= FREUT else 0
            bild.figur(23, 5 - hopp, WICHTEL, WF)
            arme_hoch(bild, 23, hopp)
        return
    for s, weiter in ((SPRUNG1, FEGT2), (SPRUNG2, FEGT3)):          # nein! alles umsonst
        if s + 2 <= f < weiter - HOLT:
            hopp = 1 if f < s + 12 else 0
            bild.figur(35, 5 - hopp, WICHTEL, WF, spiegeln=True)
            if f < s + 20:
                arme_hoch(bild, 35, hopp)
            return
    x, t = round(besen_x(f)), runde(f)
    fegt = t <= f < t + LANG
    holt = t != FEGT1 and t - HOLT <= f < t
    schwung = (f // 4) % 2 if fegt or holt else 0
    links = not holt
    if SCHAUT <= f < SPRUNG3 - 4:                       # guckt auch keiner?
        links = (f - SCHAUT) // 5 % 2 == 0
    bild.figur(x, 5, SCHRITT if schwung else WICHTEL, WF, spiegeln=links)
    if f < SCHAUT:                                      # der Besen
        w = schwung if fegt else 0
        bild.linie(x, 7, x - 2 - w, 12, STIEL)
        bild.rechteck(x - 4 - w, 12, 3, 2, BORSTEN)
        bild.setze(x - 1, 10, WF["h"])


def hund(bild, f):
    """Er wartet links, nimmt Anlauf und springt mitten hinein."""
    x, y, z, links = 3, 13, HUND["sitzt"][(f // 9) % len(HUND["sitzt"])], False
    lauf = HUND["geht"][(f // 3) % len(HUND["geht"])]
    for s in (SPRUNG1, SPRUNG2):
        if s - 8 <= f < s:
            x, z = 3 + 7 * (f - s + 8) / 8, lauf
        elif s <= f < s + 8:
            p = (f - s) / 8
            x, y, z = 10 + 12 * p, 13 - 22 * p * (1 - p), HUND["geht"][0]
        elif s + 8 <= f < s + 22:
            x, y = 22, 13 - huepft(f, 2, 8)
        elif s + 22 <= f < s + 36:
            x, z, links = 22 - 19 * (f - s - 22) / 14, lauf, True
    if f >= FREUT - 4:                                  # und er freut sich mit
        x, y = 3 + 9 * weich(f, FREUT - 4, FREUT + 8), 13 - huepft(f + 4, 3, 10)
    bild.figur(round(x), round(y) - len(z) + 1, z, DF, spiegeln=links)


def extra(bild, f, leer):
    haufen(bild, f)
    hund(bild, f)
    wichtel(bild, f)
    wirbel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SPRUNG1 + 9, 12, 46, 1), eff("ausruf", SPRUNG2 + 9, 12, 46, 1), eff("herz", FREUT + 2, 22, 38, 4)], ende=ENDE, hinten=hinten, extra=extra)
