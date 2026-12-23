"""Auf dem verschneiten Hügel stehen fünf kleine Tannen in einer Reihe, und die Maus schmückt jede mit einem bunten Licht. Da bewegt sich der Hügel, der Schnee rieselt herunter, und es ist ein schlafender Drache, dem die Tannen als Zacken auf dem Rücken stehen, er schaut sich um und tanzt vor Freude über seinen leuchtenden Rücken."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHNEE, draussen, weich
from _flohmarkt import tanne
from _form import mal, strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import weg

NAME = "tannenruecken"
TITEL = "Tannen auf dem Rücken"
MODELL = "Opus 5.6"

HAUT, BAUCH, DUNKEL = (64, 206, 160), (206, 244, 150), (34, 140, 124)
SCHATTEN = (150, 166, 214)
KOPF = ["..h..h.....", "..hdhdd....", ".ddddddd...", ".ddwkdddd..", ".dddddddnd.", ".dddddddddd", "..dmmmmmmm.", "..dddd....."]
KF = {"h": (255, 220, 120), "d": HAUT, "w": (255, 255, 255), "k": (20, 20, 50), "n": DUNKEL, "m": BAUCH}
BAEUME = (40, 34, 28, 22, 16)
LICHT = ((255, 70, 80), (255, 215, 60), (90, 170, 255), (255, 110, 220), (255, 150, 40))
ERSTER, TAKT, WEG, ATEM, WACH, FREI, SCHAUT, TANZT, ENDE = 14, 19, 109, 122, 136, 160, 172, 190, 254


def ruecken(x):
    """Zeile des Rückens in Spalte x, oder None neben dem Körper."""
    if not 10 <= x <= 47:
        return None
    return 13 - round(4.4 * math.sin(math.pi * (x - 9) / 39) ** 0.55)


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((10, 2), (47, 2)):
            b.setze(x, y, (130, 140, 190))


def extra(bild, f, leer):
    p = weich(f, WACH, FREI)                            # der Schnee rutscht herunter
    hebt = round(2 * weich(f, WACH + 8, FREI))
    tanz = huepft(f, 1, 8) if f >= TANZT else 0
    ruckt = (f // 2) % 2 if WACH <= f < FREI - 4 else 0
    auf = hebt + tanz
    # Beine und Schwanz
    if hebt:
        for k, x in enumerate((15, 21, 34, 40)):
            b = 1 if f >= TANZT and (f // 8 + k) % 2 else 0
            bild.rechteck(x, 13 - auf, 4, auf + 1 - b, DUNKEL if k % 2 else HAUT)
    if p > 0.3:
        w = math.sin(f * 0.35) * 1.5 if f >= SCHAUT else 0
        strich(bild, [(11, 11 - auf), (8, 10 - auf), (6, 8 - auf + w)], HAUT, 2)
    # der Körper, darüber der Schnee
    for x in range(10, 48):
        y0 = ruecken(x)
        xx = x + ruckt
        if hebt or p > 0:
            bild.rechteck(xx, y0 - auf, 1, 14 - y0, HAUT)
            if 14 < x < 43:
                bild.rechteck(xx, 12 - auf, 1, 2, BAUCH)
        y1 = y0 + round((14 - y0) * p)
        if y1 < 14:
            bild.rechteck(x, y1, 1, 14 - y1, SCHNEE if p < 1 else HAUT)
            if y1 < 13:
                bild.setze(x, 13, SCHATTEN)
    # der Kopf: erst ein Schneehaufen, der leise atmet
    if f < WACH + 6:
        atmet = ATEM - 60 < f and (f // 12) % 2
        for dy, (a, e) in enumerate(((52, 59), (50, 61), (49, 62), (49, 62))):
            bild.rechteck(a + ruckt, 10 + dy, e - a, 1, SCHNEE if dy < 3 else SCHATTEN)
        if atmet:
            bild.rechteck(53, 9, 5, 1, SCHNEE)
        if f >= ATEM + 6:                               # ein Auge geht auf
            bild.rechteck(54 + ruckt, 11, 2, 1, KF["k"])
    else:
        q = weich(f, WACH + 6, FREI)
        links = f >= SCHAUT
        ky = 13 - 4 * q - tanz
        if links:
            strich(bild, [(45, 10 - auf), (52, 11 - tanz), (57, 9 - tanz)], HAUT, 3)
        else:
            strich(bild, [(45, 10 - auf), (51, 10 + 1 * (1 - q)), (53, ky - 1)], HAUT, 3)
        z = list(KOPF)
        if f % 46 in (3, 4, 5) or f >= TANZT and (f // 10) % 2:
            z[3] = ".dddkkddd.."
        mal(bild, 56.5, ky, z, KF, links)
        if q < 1:                                       # Schnee auf dem Kopf rutscht ab
            bild.rechteck(53, round(ky) - 7 + round(3 * q), round(6 * (1 - q)), 1, SCHNEE)
    # Schneeklumpen fallen
    if WACH <= f < FREI + 8:
        for k in range(9):
            u = (f * 0.8 + 5 * k) % 9
            bild.setze(9 + 5 * k, 6 + u, SCHNEE)
    # die Tannen
    for k, x in enumerate(BAEUME):
        t = ERSTER + TAKT * k + 10
        y = ruecken(x) - 1 - auf
        tanne(bild, x + ruckt, y, (30, 160, 80), (150, 96, 60))
        if f >= t:
            c = LICHT[k]
            hell = f < TANZT or (f // 6 + k) % 2 == 0
            bild.setze(x + ruckt, y - 5, c)
            if hell:
                for dx, dy in ((-1, 0), (1, 0), (0, -1)):
                    bild.setze(x + ruckt + dx, y - 5 + dy, c)
            bild.setze(x + ruckt - 1, y - 2, LICHT[(k + 2) % 5])
            bild.setze(x + ruckt + 1, y - 1, LICHT[(k + 3) % 5])
    # die Maus schmückt von rechts nach links
    bahn = [(0, 47)]
    for k, x in enumerate(BAEUME):
        bahn += [(ERSTER + TAKT * k, x + 4), (ERSTER + TAKT * k + 11, x + 4)]
    mx, geht, _ = weg(f, bahn + [(WEG + 12, 3)])
    u = f - ERSTER
    n, v = divmod(u, TAKT) if u >= 0 else (-1, 0)
    hops = huepft(f, 2, 8) if ATEM + 8 <= f < WACH + 4 or f >= TANZT else 0
    maus(bild, mx, 13 - hops - (1 if geht and (f // 3) % 2 else 0), f, links=f < WEG + 12, schal=(235, 40, 60), zu_=f >= TANZT and (f // 10) % 2)
    if 0 <= n < 5 and 3 <= v < 10:                      # das Licht fliegt hinauf
        q = (v - 3) / 7
        x = BAEUME[n]
        bild.setze(mx - 3 + (x - mx + 3) * q, 9 + (ruecken(x) - 6 - 9) * q, LICHT[n])
    if ATEM + 8 <= f < FREI - 6:
        ausruf(bild, 3, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
