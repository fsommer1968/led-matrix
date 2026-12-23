"""Es regnet und regnet, und die Maus bringt ihre Schäfchen ins Trockene, eines nach dem anderen kommt klatschnass und dünn unter das Dach. Dort schütteln sie sich, und puff, sind sie wieder dick und flauschig, und mit jedem wird es enger, bis die Maus selbst in den Regen hinausgeschoben wird, da zieht sie das letzte mitten in seine Wolle."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _fundgrube import SCHAF
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "schaefchen_trocken"
TITEL = "Die Schäfchen im Trockenen"
MODELL = "Opus 5.6"

HIMMEL, INNEN = (62, 84, 140), (110, 66, 96)
NASS = [".d...gg.", "kk.ggggg", "kegggggg", "kkggggg.", ".g.g.g..", "..k..k.."]
NASSF = {"g": (150, 172, 216), "k": (70, 60, 120), "e": (255, 255, 255), "d": (150, 172, 216)}
DICK = ["....wwwww....", "..wwwwwwwww..", ".wwwwwwwwwww.", "kkkwwwwwwwwww", "kekwwwwwwwwww", "kkkwwwwwwwwww", ".kwwwwwwwwwww", ".wwwwwwwwwww.", "..wwwwwwwww..", "...k.k.k.k..."]
DICKF = {"w": (255, 255, 255), "k": (96, 84, 150), "e": (255, 255, 255)}
PLATZ = (56, 43, 30)                                    # wo die drei am Ende stehen
START = (4, 64, 124)
LAEUFT, SCHUETTELT = 32, 12
ZIEHT, DRIN, ENDE = 206, 218, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, (96, 130, 110))
        b.rechteck(0, 15, 64, 1, (60, 90, 84))
        b.rechteck(22, 2, 42, 12, INNEN)
        b.rechteck(19, 1, 45, 2, (240, 190, 90))         # das Strohdach
        b.rechteck(21, 0, 43, 1, (255, 220, 130))
        b.rechteck(22, 3, 1, 11, (214, 140, 90))
    for k, x in enumerate((1, 5, 8, 12, 16)):           # der Regen
        if x == 12 and f >= START[2] + LAEUFT:
            continue                                    # hier steht die Maus
        y = (f // 2 * 2 + 5 * k) % 18 - 2
        bild.rechteck(x, y, 1, 2, (150, 200, 255))


def schaf(b, n, f):
    t = f - START[n]
    if t < 0:
        return
    ziel = PLATZ[n]
    if t < LAEUFT + SCHUETTELT:
        x = -5 + (ziel + 5) * weich(t, 0, LAEUFT)
        z = list(NASS)
        if t < LAEUFT and (f // 3) % 2:
            z[-1] = "...kk..."
        if t >= LAEUFT:                                 # es schüttelt sich
            x += 1 if (f // 2) % 2 else -1
            for k in range(6):
                w = k * math.pi / 3 + 0.3
                q = 4 + ((t - LAEUFT) % 6) * 0.7
                b.setze(ziel + q * math.cos(w), 10 + 0.8 * q * math.sin(w), (190, 225, 255))
        mal(b, x, 13, z, NASSF, True)
        return
    p = weich(t, LAEUFT + SCHUETTELT, LAEUFT + SCHUETTELT + 5)
    z = list(DICK)
    if p < 1:                                           # puff, wird es dick
        z = list(SCHAF)
    elif zu(f, 46, 9 + 11 * n) or f >= DRIN and (f // 12 + n) % 2:
        z[4] = z[4].replace("e", "k")
    mal(b, ziel, 13, z, DICKF)


def extra(bild, f, leer):
    if ZIEHT <= f < DRIN:                               # das letzte Schaf zieht sie zu sich, sie schlüpft hinter ihm hinein
        maus(bild, *bogen((f - ZIEHT) / (DRIN - ZIEHT), PLATZ[2] - 17, 13, PLATZ[2] + 1, 11, 1.2), f)
    for n in range(3):
        schaf(bild, n, f)
    # die Maus schiebt von hinten und holt das nächste
    letzter = START[2] + LAEUFT
    if f < letzter:
        n = max(k for k in range(3) if f >= START[k]) if f >= START[0] else 0
        t = f - START[n]
        ziel = PLATZ[n] - 8
        if t < LAEUFT:
            x, links = -13 + (ziel + 13) * weich(t, 0, LAEUFT), False
        else:
            x, links = ziel - (ziel + 6) * weich(t, LAEUFT + 4, LAEUFT + 26), True
        maus(bild, x, 13 - (f // 3) % 2, f, links=links)
        return
    puff = letzter + SCHUETTELT
    x = PLATZ[2] - 8 - 9 * weich(f, puff, puff + 5)
    if f < ZIEHT:
        nass = f >= puff + 14
        zittert = f % 2 if nass and (f // 12) % 2 else 0
        maus(bild, x + zittert, 13, f, links=False)
        if nass:
            for k in range(3):                          # der Regen platscht ihr auf den Kopf
                u = (f + 4 * k) % 12
                if u < 6:
                    bild.setze(x + (k - 1) * (1 + u // 2), 7 - u // 3 + u * u // 12, (190, 225, 255))
        if puff <= f < puff + 16:
            ausruf(bild, 13, 3)
    elif f >= DRIN:                                               # nur Ohren, Augen und Nase schauen aus der Wolle
        gx = PLATZ[2] + 2
        bild.rechteck(gx - 2, 8, 5, 3, (185, 188, 210))
        for dx in (-2, 2):
            bild.setze(gx + dx, 7, (255, 120, 160))
            bild.setze(gx + dx // 2, 9, (10, 10, 20) if f % 44 > 4 else (185, 188, 210))
        bild.setze(gx, 10, (255, 120, 160))
        herz(bild, 14, 5 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
