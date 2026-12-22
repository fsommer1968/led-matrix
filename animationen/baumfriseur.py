"""Der Wichtel schneidet den struppigen Christbaum zurecht, erst links zu viel, dann rechts zu viel, dann wieder links. Zuletzt ist nur noch ein winziges Bäumchen übrig, da hängt er eine einzige große Kugel daran und ist hochzufrieden."""
import math

from szene import P, eff, fig, szene
from _buehne import scheibe, weich

NAME = "baumfriseur"
TITEL = "Der Baumfriseur"
MODELL = "Opus 5.6"

WAND, LEISTE, BODEN, BODEN_D = (92, 62, 150), (150, 110, 200), (235, 205, 170), (190, 150, 120)
GRUEN, HELL, STAMM, TOPF, TOPF_H = (16, 150, 60), (70, 205, 90), (120, 70, 30), (225, 60, 60), (255, 130, 110)
STIEL, STAHL, GRIFF, KUGEL, KUGEL_H, GOLD = (255, 200, 90), (225, 235, 250), (255, 60, 60), (240, 30, 60), (255, 190, 200), (255, 210, 60)
MX, OBEN, UNTEN = 32, 0, 11                             # Mitte des Baums, erste und letzte Zweigzeile
WILD_L = [1, 3, 2, 6, 4, 9, 6, 11, 8, 13, 10, 12]
WILD_R = [2, 1, 4, 3, 7, 5, 10, 7, 12, 9, 13, 11]
SCHNITT1 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]         # links zu viel
SCHNITT2 = [0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2]         # rechts noch mehr
KLEIN = [-1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 2, 2]     # und dann die Spitze
A, A2, B, B2, C, C2, KUGELT, HAENGT, ENDE = 28, 56, 92, 120, 152, 178, 190, 206, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, LEISTE)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def zeile(f, t0, t1):
    """Bis zu welcher Zeile die Schere schon gekommen ist."""
    return OBEN - 1 if f < t0 else OBEN + (UNTEN - OBEN + 1) * min(1, (f - t0) / (t1 - t0))


def breiten(f, y):
    k = y - OBEN
    l, r = WILD_L[k], WILD_R[k]
    if y < zeile(f, A, A2):
        l = SCHNITT1[k]
    if y < zeile(f, B, B2):
        r = SCHNITT2[k]
    if y < zeile(f, C, C2):
        l, r = KLEIN[k], KLEIN[k]
    return l, r


def baum(bild, f):
    steht = 0
    if f >= HAENGT:
        steht = 1                                       # die schwere Kugel zieht das Bäumchen schief
    for y in range(OBEN, UNTEN + 1):
        l, r = breiten(f, y)
        if l < 0:
            continue
        x = MX + (steht if y < 9 else 0)
        bild.rechteck(x - l, y, l + r + 1, 1, GRUEN)
        if f < C2 and l + r > 3 and y % 2:
            bild.setze(x - l, y, HELL)
            bild.setze(x + r, y, HELL)
        if y % 3 == 1 and l > 3:
            bild.setze(x - l // 2, y, HELL)
        if y % 3 == 2 and r > 3:
            bild.setze(x + r // 2, y, HELL)
    bild.rechteck(MX, UNTEN + 1, 1, 1, STAMM)
    bild.rechteck(MX - 2, 12, 5, 1, TOPF_H)
    bild.rechteck(MX - 1, 13, 3, 1, TOPF)


def schnipsel(bild, f):
    """Abgeschnittene Zweige fallen und bleiben liegen."""
    for t0, t1, seite in ((A, A2, -1), (B, B2, 1), (C, C2, -1)):
        for k in range(12):
            t = t0 + (t1 - t0) * k / 12
            if f < t:
                continue
            u = f - t
            weite = (3 + k) if t0 < C else 1 + k % 5
            s = seite if t0 < C else (-1 if k % 2 else 1)
            x = MX + s * (weite + (k * 5) % 6)
            y = min(13, k + u * 0.45)
            bild.rechteck(round(x), round(y), 2, 1, GRUEN if k % 2 else HELL)


def schere(bild, x, y, auf, links):
    """Schere, deren Spitze zum Baum zeigt."""
    s = -1 if links else 1
    for k in range(5):
        d = (k + 1) // 2 if auf else 0
        bild.setze(x + s * k, y - d, STAHL)
        bild.setze(x + s * k, y + 1 + d, STAHL)
    bild.rechteck(x - s * 2 - (1 if s < 0 else 0) + (0 if s > 0 else 1), y - 1, 2, 2, GRIFF)
    bild.rechteck(x - s * 2 - (1 if s < 0 else 0) + (0 if s > 0 else 1), y + 1, 2, 2, GRIFF)


def extra(bild, f, leer):
    baum(bild, f)
    schnipsel(bild, f)
    for t0, t1, s in ((A, A2, -1), (B, B2, 1), (C, C2, -1)):
        if t0 - 4 <= f < t1:
            y = min(UNTEN, max(1, round(zeile(f, t0, t1))))
            k = y - OBEN
            weit = (SCHNITT1 if t0 == A else SCHNITT2 if t0 == B else KLEIN)[k]
            x = MX + s * (max(0, weit) + 6)
            hand = 19 if s < 0 else 45                  # eine Schere am langen Stiel
            bild.linie(hand, 10, x + s * 4, y, STIEL)
            schere(bild, x, y, (f // 3) % 2, s > 0)
    if f >= KUGELT:                                     # die eine große Kugel
        if f < HAENGT:
            p = weich(f, KUGELT, HAENGT)
            x, y = 17 + (MX + 4 - 17) * p, 7 - 5 * p * (1 - p) * 2
        else:
            x, y = MX + 4 + (1 if f < HAENGT + 24 and (f // 5) % 2 else 0), 9
        scheibe(bild, round(x), round(y), 2.1, KUGEL)
        bild.setze(round(x) - 1, round(y) - 1, KUGEL_H)
        bild.setze(round(x), round(y) - 3, GOLD)


bilder = szene("kammer", [
    fig("wichtel", P(0, 4), P(20, 16), P(A - 4, 17, bewegung="huepfen"), P(A2, 17), P(A2 + 10, 9, blick="rechts"), P(A2 + 22, 9), P(B - 6, 49, blick="links"),
        P(B - 4, 47, bewegung="huepfen", blick="links"), P(B2, 47, blick="links"), P(B2 + 10, 54, blick="links"), P(B2 + 20, 54, blick="links"), P(C - 6, 17, blick="rechts"),
        P(C - 4, 19, bewegung="huepfen", blick="rechts"), P(C2, 19, blick="rechts"), P(KUGELT - 4, 14, blick="rechts"), P(HAENGT, 24, haltung="jubelt", blick="rechts"), P(HAENGT + 1, 22, haltung="jubelt", bewegung="huepfen", blick="rechts"), P(ENDE, 22))],
    [eff("frage", A2 + 9, 14, 9, 0), eff("frage", B2 + 9, 13, 55, 0), eff("stern", HAENGT + 4, 30, 45, 5), eff("herz", HAENGT + 10, 26, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)
