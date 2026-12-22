"""Die Maus spielt auf der Flöte, und jeder Ton bleibt als bunte Stufe in der Luft stehen, sie steigt Ton für Ton hinauf bis zum Mond. Dort spielt sie den höchsten, das Feuerwerk geht los, und dann rutscht sie auf der Tonleiter wieder hinunter, dass alle Stufen klingen."""
from szene import szene
from _buehne import draussen, huepft, scheibe
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "tonleiter"
TITEL = "Die Tonleiter"
MODELL = "Opus 5.6"

NACHT = (18, 24, 92)
FARBEN = ((255, 70, 80), (255, 145, 50), (255, 225, 70), (95, 225, 110), (70, 210, 240), (90, 130, 255), (185, 110, 255), (255, 120, 210))
MOND, MOND_H, AUGE = (255, 226, 110), (255, 246, 190), (70, 40, 70)
N, MX = 8, 59                                           # Stufen; Mitte des Monds
X0, DX = 10, 5                                          # erste Stufe, Abstand
T0, TAKT = 24, 15                                       # erster Ton, Bilder je Ton
OBEN = T0 + N * TAKT                                    # hier steht sie auf der höchsten Stufe
HOCH, RUTSCHT, UNTEN, ENDE = OBEN + 6, OBEN + 52, OBEN + 74, 254
FEUER = ((8, 10, 5, 0, 4), (14, 26, 4, 1, 4), (22, 38, 2, 2, 3), (30, 17, 4, 3, 3), (38, 6, 4, 2, 4), (44, 28, 3, 0, 4))
PAARE = (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)), ((255, 130, 220), (255, 240, 200)))


def stufe(k):
    """Mitte und Zeile der k-ten Stufe."""
    return X0 + DX * k, 12 - k


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def note(bild, x, y, c):
    x, y = round(x), round(y)
    bild.rechteck(x, y + 2, 2, 2, c)
    bild.rechteck(x + 1, y, 1, 3, c)
    bild.setze(x + 2, y, c)


def extra(bild, f, leer):
    # der Mond wartet oben und lächelt
    froh = f >= HOCH
    scheibe(bild, MX, 5, 4.2, MOND)
    bild.setze(MX - 2, 2, MOND_H)
    bild.setze(MX - 1, 2, MOND_H)
    for s in (-2, 1):
        if froh and (f // 12) % 2 or zu(f, 50, 20):
            bild.rechteck(MX + s, 5, 2, 1, AUGE)
        else:
            bild.rechteck(MX + s, 4, 1, 2, AUGE)
    bild.rechteck(MX - 1, 7, 3, 1 if not froh else 2, (220, 80, 80))
    for t, x, y, c, r in FEUER:
        strahlen(bild, f, HOCH + t, x, y, PAARE[c], r, NACHT, 30)
    # die Maus: Weg über die Stufen, oben, wieder hinunter
    kl = 0
    if f < 18:
        x, y, links = -5 + 9 * f / 18, 13 - (f // 4) % 2, False
    elif f < OBEN:
        n = (f - T0) // TAKT if f >= T0 else -1         # so viele Stufen gibt es schon
        u = (f - T0) % TAKT if f >= T0 else 0
        vx, vy = (4, 13) if n <= 0 else (stufe(n - 1)[0], stufe(n - 1)[1] - 1)
        x, y, links = vx, vy, False
        if n >= 0 and u >= 8:                           # hüpft auf die neue Stufe
            x, y = bogen((u - 8) / (TAKT - 8), vx, vy, stufe(n)[0], stufe(n)[1] - 1, 1.2)
        kl = n + 1
    elif f < RUTSCHT:
        x, y, links = stufe(N - 1)[0], stufe(N - 1)[1] - 1, False
        kl = N
    elif f < UNTEN:
        p = (f - RUTSCHT) / (UNTEN - RUTSCHT)
        q = (N - 1) * (1 - p)
        x, y, links = X0 + DX * q - 2 * p, 12 - q - 1 + 2 * p, True
        kl = N
    else:
        x, y, links = 6, 13 - huepft(f, 2, 8), False
        kl = N
    # die Stufen; sie leuchten auf, wenn der Ton klingt, und beim Rutschen noch einmal
    for k in range(min(N, kl)):
        sx, sy = stufe(k)
        t = T0 + k * TAKT
        klingt = 0 <= f - t < 8
        dy = 0
        if RUTSCHT <= f < UNTEN + 10:
            tk = RUTSCHT + (N - 1 - k) / (N - 1) * (UNTEN - RUTSCHT)
            klingt = 0 <= f - tk < 8
            dy = 1 if klingt and f - tk < 5 else 0
        c = FARBEN[k]
        bild.rechteck(sx - 2, sy + dy, 5, 1, (255, 255, 255) if klingt and f % 4 < 2 else c)
        bild.rechteck(sx - 2, sy + 1 + dy, 5, 1, tuple(v // 2 for v in c))
        if klingt and RUTSCHT <= f:                     # jede Stufe klingt noch einmal
            note(bild, sx + 1, sy - 6 - (f - round(tk)) // 3, c)
    # Flöte und Noten beim Spielen
    if 18 <= f < RUTSCHT:
        spielt = T0 - 4 <= f < OBEN and (f - T0) % TAKT < 8 or HOCH - 4 <= f < HOCH + 40
        if spielt or f < OBEN:
            bild.rechteck(round(x) + 2, round(y) - 2, 5, 1, (255, 235, 170))
            bild.setze(round(x) + 4, round(y) - 2, (200, 120, 60))
        for k in range(N):                              # der Ton fliegt voraus und wird zur Stufe
            t = T0 + k * TAKT
            if t - 7 <= f < t:
                p = (f - t + 7) / 7
                sx, sy = stufe(k)
                fx, fy = (4, 13) if k == 0 else (stufe(k - 1)[0], stufe(k - 1)[1] - 1)
                note(bild, fx + 5 + (sx - fx - 4) * p, max(0, fy - 7 + (sy - 2 - fy + 5) * p * 0.6), FARBEN[k])
    if HOCH <= f < HOCH + 12:                           # der höchste Ton steigt zum Himmel
        note(bild, 44 - 1.2 * (f - HOCH), max(0, 3 - (f - HOCH) * 0.3), (255, 255, 255))
    maus(bild, x, y, f, links=links, zu_=HOCH <= f < HOCH + 8)
    if f >= UNTEN + 6:                                  # ein Herz für den Mond
        u = min(4, (f - UNTEN - 6) // 6)
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            bild.setze(14 + dx, 6 - u + dy, (255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
