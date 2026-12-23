"""Der Kater schlägt mit der Pfote die rote Kugel vom Christbaum, und der kleine Engel hängt sie geduldig wieder auf, einmal, zweimal, dreimal. Da lächelt er und bindet sie dem Kater an den eigenen Schwanz, und der dreht sich und dreht sich, um sie zu fangen, und der Baum hat seine Ruhe."""
from szene import szene
from _baum_klein import KUGELN
from _buehne import weich
from _figurinen import kugel, stern
from _form import mal, strich, tannenbaum
from _raffen import gerafft
from _stell import zimmer
from _truhe import kater

NAME = "engelsgeduld"
TITEL = "Engelsgeduld"
MODELL = "Opus 5.6"

WAND = (30, 52, 104)
TX = 54
ENGEL = ["..ggg..", "..hhh..", "..khk..", "f.hmh.f", "ffwwwff", "ffwwwff", ".wwwww."]
EF = {"g": (255, 220, 80), "h": (246, 204, 170), "k": (30, 20, 50), "w": (255, 255, 255), "f": (150, 205, 255), "m": (230, 90, 110)}
HAKEN = (48, 10)                                        # hier hängt die Kugel
EX, EY = 44, 6                                          # hier schwebt der Engel
ROT = (255, 50, 64)
SCHLAEGE = (22, 66, 104)                                # der Kater schlägt zu
DAUER = (38, 32, 28)
WENDE, HOLT, BINDET, MERKT, DREHT, ENDE = 134, 138, 164, 172, 184, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def engel(b, x, y, f, froh=False):
    """Kleiner Engel, 7 breit und 7 hoch, unterste Zeile y; die Flügel schlagen."""
    z = list(ENGEL)
    if f % 50 in (20, 21) or froh and f % 24 in (4, 5):
        z[2] = "..hhh.."
    if (f // 5) % 2:
        z[3], z[4], z[5] = "..hmh..", "ffwwwff", "f.www.f"
    mal(b, x + 0.5, y, z, EF)


def extra(bild, f, leer):
    tannenbaum(bild, TX, 1, 12)
    for x, y, c in ((54, 5, 1), (57, 8, 2), (52, 8, 1), (55, 11, 0), (61, 11, 1), (50, 12, 2)):
        kugel(bild, x, y, KUGELN[c], kappe=False)
    stern(bild, TX, 1, gross=False)
    # welcher Schlag läuft gerade?
    n = sum(f >= t for t in SCHLAEGE) - 1
    u = f - SCHLAEGE[n] if n >= 0 else -99
    d = DAUER[n] if n >= 0 else 1
    # der Kater
    ex, ey = EX, EY + (f // 12) % 2
    mitkugel = False
    kx, ky = HAKEN
    if f < WENDE:
        v = 0
        if n < 2 and f >= SCHLAEGE[n + 1] - 8:
            v = weich(f, SCHLAEGE[n + 1] - 8, SCHLAEGE[n + 1] - 1)
        elif n >= 0 and u < 14:
            v = 1 - weich(u, 5, 13)
        x = 18 + 16 * v
        schlaegt = 0 <= u < 5
        kater(bild, x, 13, f, geht=0.05 < v < 0.95, augen="zu" if n >= 0 and 14 <= u < d - 10 and (u // 7) % 2 else "auf")
        if schlaegt:                                    # die Pfote
            strich(bild, [(x + 3, 10), (x + 8, 9)], (255, 140, 40), 2)
            bild.rechteck(round(x) + 9, 9, 1, 2, (255, 245, 230))
        # die Kugel fällt, rollt, wird geholt
        if n >= 0 and u >= 2:
            if u < 9:
                p = (u - 2) / 7
                kx, ky = HAKEN[0] - 5 * p, HAKEN[1] + 2 * p * p
            elif u < d - 14:
                kx, ky = 43, 12
            if u >= 12 and u < d:
                a = d - 14
                if u < a:                               # der Engel kommt herunter
                    q = weich(u, 12, a)
                    ex, ey = EX - q, EY + 3 * q
                else:                                   # und hängt sie wieder auf
                    q = weich(u, a, d - 4)
                    kx, ky = 43 + (HAKEN[0] - 43) * q, 12 + (HAKEN[1] - 12) * q
                    q2 = weich(u, d - 5, d)
                    ex, ey = 43 + (EX - 43) * q2, 9 - 2 * q + (EY - 7) * q2
    else:                                               # jetzt bekommt er sie selbst
        x = 22
        if f < DREHT:
            links = True
        else:
            links = ((f - DREHT) // 5) % 2 == 1
            x = 22 + (0 if links else -1)
        gross = MERKT <= f < DREHT
        kater(bild, x, 13, f, links=links, geht=f >= DREHT, augen="weit" if gross else "auf", maul="auf" if f >= DREHT and (f // 5) % 4 == 0 else "zu")
        sx = x + 9 if links else x - 9
        if f < HOLT + 12:                               # er nimmt sie vom Haken
            q = weich(f, HOLT, HOLT + 12)
            ex, ey = EX + 1 * q, EY + 1 * q
        elif f < BINDET:
            q = weich(f, HOLT + 12, BINDET - 2)
            ex, ey = EX + 1 - 12 * q, EY + 1 - q
            mitkugel = True
            kx, ky = HAKEN[0] + (sx + 1 - HAKEN[0]) * q, HAKEN[1] + (8 - HAKEN[1]) * q
        else:
            q = weich(f, BINDET, BINDET + 14)
            ex, ey = EX - 11 + 11 * q, EY + (f // 12) % 2 * q
            kx, ky = sx + (1 if links else -1), 8 if f < DREHT else 7
        if f >= DREHT:                                  # Wirbel um ihn herum
            for k in range(2):
                a = (f // 5 + k) % 2
                bild.rechteck(9 + 24 * k, 12 + a - (f // 3) % 2, 3, 1, (150, 180, 236))
    kugel(bild, kx, ky, ROT, kappe=f < WENDE or mitkugel)
    engel(bild, ex, ey, f, froh=f >= BINDET)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
