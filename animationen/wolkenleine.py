"""Das Kind führt eine kleine Schneewolke an der Leine spazieren, und sie bleibt wie ein Hund an jedem Pfosten stehen und lässt es dort schneien. Da kommt ein echter Hund und schnuppert, und sie macht ihn vor Freude ganz weiß."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kind
from _form import mal, oval, strich
from _pfad import pfad
from _stell import zu

NAME = "wolkenleine"
TITEL = "Die Wolke an der Leine"
MODELL = "Opus 5.6"

HIMMEL, WEG, WEG_D = (40, 62, 160), (150, 130, 170), (106, 90, 130)
WOLKE, WOLKE_D, AUGE, LEINE = (250, 252, 255), (176, 194, 240), (24, 20, 50), (255, 70, 90)
HYDRANT, KASTEN = 17, 35                                # rote Säule und gelber Briefkasten
# (Bild, Mitte der Wolke); an drei Stellen bleibt sie stehen
GANG = [(0, 2, 0), (22, HYDRANT, 0), (64, HYDRANT, 0), (80, KASTEN, 0), (122, KASTEN, 0), (138, 54, 0), (999, 54, 0)]
SCHNEIT = ((28, 60), (86, 118), (172, 206))
HUND_KOMMT, SCHNUPPERT, SCHUETTELT, ENDE = 128, 150, 216, 252
HUND = ["dd..........", "ddbb........", "dbbkb......b", "nbbbb.....bb", ".bbbbbbbbbb.", "..bbbbbbbbb.", "..bbbbbbbbb.", "..b.b...b.b.", "..b.b...b.b."]
HF = {"b": (214, 132, 62), "d": (140, 74, 36), "k": (20, 14, 30), "n": (40, 24, 40)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WEG)
        b.rechteck(0, 15, 64, 1, WEG_D)
        b.rechteck(HYDRANT - 1, 9, 3, 5, (230, 45, 60)) # Hydrant
        b.rechteck(HYDRANT - 2, 10, 5, 1, (230, 45, 60))
        b.rechteck(HYDRANT - 1, 13, 3, 1, (150, 24, 44))
        b.rechteck(KASTEN, 11, 1, 3, (150, 156, 190))   # Briefkasten
        b.rechteck(KASTEN - 2, 8, 5, 3, (255, 205, 50))
        b.rechteck(KASTEN - 1, 9, 3, 1, (120, 80, 20))


def menge(f, n):
    t0, t1 = SCHNEIT[n]
    return min(1, max(0, (f - t0 - 6) / (t1 - t0 - 4)))


def wolke(bild, f, x):
    """Kleine Wolke mit Knopfaugen und einem Puschel, der wie ein Schwanz wedelt."""
    y = 2.6 + 0.4 * math.sin(f * 0.2)
    froh = any(t0 <= f < t1 + 6 for t0, t1 in SCHNEIT) or SCHNUPPERT <= f
    w = round(1.4 * math.sin(f * 0.9)) if froh else 0
    oval(bild, x - 7, y - 0.6 + w * 0.7, 1.3, 1, WOLKE)
    oval(bild, x, y, 5.4, 1.8, WOLKE)
    oval(bild, x - 1.5, y - 1, 2.4, 1.6, WOLKE)
    oval(bild, x + 3.6, y - 0.4, 2.6, 2, WOLKE)
    bild.rechteck(round(x) - 4, round(y) + 2, 8, 1, WOLKE_D)
    for e in (3, 5):
        if zu(f, 48) or SCHNEIT[2][0] <= f:
            bild.setze(x + e, y, WOLKE_D)
        else:
            bild.setze(x + e, y - 0.4, AUGE)
    bild.setze(x + 4, y + 1, (255, 130, 160))
    return y


def extra(bild, f, leer):
    x = pfad(f, GANG)[0]
    geht = any(a <= f < b for a, b in ((0, 22), (64, 80), (122, 138)))
    # was schon verschneit ist
    for n, (px, breit, oben) in enumerate(((HYDRANT, 5, 9), (KASTEN, 7, 8))):
        m = menge(f, n)
        if m > 0:
            hoch = round((14 - oben + 1) * m)
            for k in range(hoch):                       # von oben zugedeckt
                b = breit - (2 if k == 0 else 0)
                bild.rechteck(px - b // 2, oben - 1 + k, b, 1, (250, 252, 255))
            if m >= 1:
                bild.rechteck(px - breit // 2 - 1, 13, breit + 2, 1, (250, 252, 255))
                bild.setze(px + breit // 2, oben + 2, WOLKE_D)
                bild.setze(px + breit // 2 - 1, 12, WOLKE_D)
    # der Hund
    if f >= HUND_KOMMT:
        hx = 72 - 14 * weich(f, HUND_KOMMT, SCHNUPPERT)
        laeuft = f < SCHNUPPERT
        weiss = menge(f, 2) - (1 if f >= SCHUETTELT + 12 else 0)
        z = list(HUND)
        if SCHNUPPERT + 4 <= f < SCHNEIT[2][0] and (f // 5) % 2:  # schnuppert nach oben
            z = z[1:2] + z[0:1] + z[2:]
            z[0], z[1] = "ddbb........", "nbbkb......."
            z[2], z[3] = "dbbbb......b", ".bbbb.....bb"
        if (f // 4) % 2:                                # wedelt und läuft
            z[2] = z[2][:10] + "b."
            z[3] = z[3][:10] + "b."
            if laeuft:
                z[-1] = ".b...b.b...b"
        hx += (1 if (f // 2) % 2 else -1) if SCHUETTELT <= f < SCHUETTELT + 12 else 0
        y = 13 - (huepft(f, 2, 7) if f > SCHUETTELT + 14 else 0)
        farben = dict(HF)
        mal(bild, hx, y, z, farben)
        if weiss > 0:                                   # der Schnee deckt ihn von oben zu
            bis = round(9 * weiss)
            zz = [r.replace("d", "b") if k < bis else "." * 12 for k, r in enumerate(z)]
            mal(bild, hx, y, zz, {**HF, "b": (250, 252, 255), "n": (40, 24, 40)})
            if weiss >= 1:
                bild.rechteck(round(hx) - 6, 13, 13, 1, (250, 252, 255))
        if SCHUETTELT <= f < SCHUETTELT + 14:
            u = f - SCHUETTELT
            for k in range(9):
                w = math.pi * k / 8
                bild.setze(hx + (5 + u * 0.6) * math.cos(w), 9 - (3 + u * 0.4) * math.sin(w), WOLKE)
    # das Kind mit der Leine
    kx = x - 11
    wartet = not geht and (f // 9) % 2 and f < SCHNUPPERT
    kind(bild, kx, 13 - (huepft(f, 2, 7) if f > SCHUETTELT else 0), f, geht=geht, froh=f > SCHNEIT[2][0] + 10)
    if wartet:
        bild.setze(kx + 3, 13, (90, 70, 130))
    y = wolke(bild, f, x)
    strich(bild, [(kx + 3, 11), ((kx + x - 5) / 2 + 1.6, 8.6), (x - 5, y + 2)], LEINE)
    for n, (t0, t1) in enumerate(SCHNEIT):              # es schneit
        if t0 <= f < t1:
            ziel = (8, 7, 5)[n]
            for k in range(6):
                p = ((f * 1.1 + 3.7 * k) % 11) / 11
                yy = 5 + p * 8
                if yy < ziel + 1 or n == 2 and yy < 7 or menge(f, n) < 0.5:
                    bild.setze(x - 4 + (k * 5) % 10 + round(math.sin(p * 5 + k)), yy, WOLKE)


bilder = szene("kammer", [], [eff("ausruf", HUND_KOMMT + 14, 12, 44, 2), eff("herz", SCHUETTELT + 12, 20, 38, 4)], ende=ENDE, hinten=hinten, extra=extra)
