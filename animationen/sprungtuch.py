"""Ein kleiner Stern verliert vor lauter Staunen über das Feuerwerk den Halt und fällt, da rennen Bär und Hase mit dem Sprungtuch herbei. Er federt hoch, sie rennen hinterher, einmal links, einmal rechts, und beim dritten Mal springt er so hoch, dass er genau wieder an seinem Platz sitzt und dankbar funkelt."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import hase
from _form import mal
from _kabinett import baerseit
from _manege import funkeln, herzen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "sprungtuch"
TITEL = "Der Stern im Sprungtuch"
MODELL = "Opus 5.6"

NACHT = (22, 30, 116)
STERN = ["...y...", "..yyy..", "yykykyy", ".yyyyy.", ".yy.yy."]
SF = {"y": (255, 220, 70), "k": (40, 24, 60), "r": (230, 60, 80)}
TUCH, TUCH_H = (240, 60, 80), (255, 255, 255)
PLATZ = (44, 4)                                         # unterste Zeile des Sterns an seinem Platz
KIPPT, FAELLT, H1, H2, H3, OBEN, ENDE = 34, 50, 64, 104, 142, 168, 254
ORT = (30, 46, 22)                                      # Mitte des Tuchs bei den drei Aufprallen


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((5, 3), (59, 2), (28, 1)):
            b.setze(x, y, (190, 200, 250))
    orte = ((4, 19, 4), (22, 31, 4), (OBEN + 10, 57, 7), (OBEN + 26, 54, 10), (OBEN + 40, 58, 5), (OBEN + 54, 55, 9))
    for n, (t, x, y) in enumerate(orte):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 130), (110, 230, 160), (130, 200, 255), (255, 140, 230))[n % 4]), 4, NACHT, 30)


def tuchmitte(f):
    x = 17 + (ORT[0] - 17) * weich(f, KIPPT + 2, H1 - 4)
    x += (ORT[1] - ORT[0]) * weich(f, H1 + 8, H2 - 8)
    x += (ORT[2] - ORT[1]) * weich(f, H2 + 8, H3 - 8)
    return x


def stern(b, x, y, f, schreck=False, froh=False):
    z = list(STERN)
    if froh and (f // 9) % 2 or f % 44 in (7, 8, 9) and not schreck:
        z[2] = "yyyyyyy"
    if schreck:
        z[3] = ".yykyy."
    mal(b, x + 0.5, y, z, SF)


def extra(bild, f, leer):
    # der leere Platz am Himmel
    if FAELLT <= f < OBEN:
        for dx, dy in ((0, -4), (-3, -2), (3, -2), (-2, 0), (2, 0)):
            if (f // 8) % 2:
                bild.setze(PLATZ[0] + dx, PLATZ[1] + dy, (110, 110, 170))
    # Bär und Hase mit dem Tuch
    m = tuchmitte(f)
    d = tuchmitte(f + 1) - m
    laeuft = abs(d) > 0.05
    dell = max((3 * (1 - abs(f - t) / 7) for t in (H1, H2, H3)), default=0)
    dell = max(0, dell)
    jubel = f >= OBEN + 4
    baerseit(bild, m - 12, 13 - (huepft(f, 1, 8) if jubel else 0), f, geht=laeuft, froh=jubel, zu_=False)
    hase(bild, m + 9.5, 13 - (huepft(f + 4, 2, 8) if jubel else 0), f, links=True, geht=laeuft, froh=jubel)
    for k in range(-7, 7):
        x = round(m) + k
        y = 8 + round(dell * (1 - (k / 7) ** 2) + 0.6 * (1 - (k / 7) ** 2))
        bild.rechteck(x, y, 1, 1, TUCH_H if (k + 7) // 3 % 2 else TUCH)
        bild.rechteck(x, y + 1, 1, 1, TUCH if (k + 7) // 3 % 2 else (170, 30, 60))
    # der Stern
    def flug(t0, t1, x0, x1, hoch, y0=7, y1=7):
        p = (f - t0) / (t1 - t0)
        return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - 4 * hoch * p * (1 - p)
    if f < KIPPT:
        stern(bild, *PLATZ, f)
        funkeln(bild, f, PLATZ[0], 2, (255, 250, 200), 6) if f % 30 < 12 else None
    elif f < FAELLT:                                    # er rutscht
        stern(bild, PLATZ[0] + (f // 3) % 2, PLATZ[1] + (f - KIPPT) // 8, f, schreck=True)
        ausruf(bild, 52, 0)
    elif f < H1:
        x, y = flug(FAELLT, H1, PLATZ[0], ORT[0], 1.5, PLATZ[1] + 2, 9)
        stern(bild, x, y, f, schreck=True)
    elif f < H2:
        stern(bild, *flug(H1, H2, ORT[0], ORT[1], 5.5, 9, 9), f)
    elif f < H3:
        stern(bild, *flug(H2, H3, ORT[1], ORT[2], 6, 9, 9), f)
    elif f < OBEN:
        p = (f - H3) / (OBEN - H3)
        x = ORT[2] + (PLATZ[0] - ORT[2]) * p
        y = 9 + (PLATZ[1] - 9) * p - 4 * 1.8 * p * (1 - p)
        stern(bild, x, y, f)
        for k in range(1, 5):                           # Funkenschweif
            q = max(0, p - 0.07 * k)
            bild.setze(ORT[2] + (PLATZ[0] - ORT[2]) * q - 2, 9 + (PLATZ[1] - 9) * q - 7.2 * q * (1 - q), (255, 240, 160))
    else:
        stern(bild, *PLATZ, f, froh=True)
        if f % 24 < 14:
            funkeln(bild, f, PLATZ[0], 2, (255, 250, 200), 6)
        herzen(bild, f, OBEN + 8, ((22, 4),), farbe=(255, 80, 140))
    for t in (H1, H2, H3):                              # boing
        if t <= f < t + 6:
            c = ORT[(H1, H2, H3).index(t)]
            for s in (-1, 1):
                bild.linie(c + 5 * s, 5, c + 7 * s, 3, (255, 250, 200))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
