"""Dem Igel ist kalt, doch jede Mütze zerreißt an seinen Stacheln. Da steckt ihm das Kind auf jeden Stachel einen bunten Wollbommel, und er kugelt sich vergnügt durch den Schnee."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, scheibe, weich

NAME = "igelbommel"
TITEL = "Der Bommeligel"
MODELL = "Opus 5.6"

HIMMEL = (16, 44, 118)
LEIB, STACHEL, SPITZE, GESICHT, NASE, FUSS = (120, 70, 36), (176, 124, 76), (240, 214, 170), (240, 200, 150), (12, 8, 14), (214, 160, 110)
WEISS, BLAU = (255, 255, 255), (120, 200, 255)
BUNT = ((255, 40, 70), (255, 210, 0), (60, 180, 255), (90, 235, 110), (255, 90, 200), (255, 130, 20), (180, 90, 255))
KIND = [gestalt("kind_rot", "geht", k)[0] for k in range(2)]
STEHT, JUBELT, KF = gestalt("kind_rot", "steht")[0], gestalt("kind_rot", "jubelt")[0], gestalt("kind_rot")[1]
IX = 40                                                 # Mitte des Igels
SPITZEN = tuple((round(10.4 * math.cos(math.radians(w))), round(-10.2 * math.sin(math.radians(w)))) for w in range(8, 141, 22))
M1, RISS1, M2, RISS2, DENKT, BOMMEL, TAKT, FROH, ROLLT, ZURUECK, ENDE = 18, 32, 50, 66, 82, 98, 9, 164, 176, 224, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def igel(bild, f):
    zittert = (f // 2) % 2 if f < BOMMEL and f % 24 < 12 else 0
    x = IX + zittert
    n = min(7, max(0, (f - BOMMEL) // TAKT + 1)) if f >= BOMMEL else 0
    # Stacheln wie eine Sonne, davor der runde Leib
    for y in range(3, 14):
        for px in range(x - 11, x + 12):
            r = math.hypot(px - x, (y - 13) * 1.05)
            w = math.degrees(math.atan2(13 - y, px - x))
            d = (w - 8) % 22
            zacke = 1 - min(d, 22 - d) / 11 if w < 152 else 0      # 1 = Spitze des Stachels
            if r <= 7:
                bild.setze(px, y, LEIB)
            elif r <= 7.4 + 3.4 * zacke:
                bild.setze(px, y, STACHEL)
    for k, (dx, dy) in enumerate(SPITZEN):
        bild.setze(x + dx, 13 + dy, SPITZE)
    # das Gesicht links
    bild.rechteck(x - 10, 9, 6, 5, GESICHT)
    bild.rechteck(x - 12, 11, 3, 2, GESICHT)
    bild.rechteck(x - 13, 10, 2, 2, NASE)
    if f >= FROH:
        for d, h in ((0, 10), (1, 9), (2, 10)):
            bild.setze(x - 9 + d, h, NASE)
        bild.rechteck(x - 10, 13, 3, 1, (200, 40, 50))
    elif f % 57 < 3 or zittert and f < M1:
        bild.rechteck(x - 9, 10, 2, 1, NASE)
    else:
        bild.rechteck(x - 9, 9, 2, 2, WEISS)
        bild.setze(x - 9, 10, NASE)
    for fx in (-4, 3):
        bild.rechteck(x + fx, 13, 3, 1, FUSS)
    for k in range(n):
        dx, dy = SPITZEN[6 - k]
        bommel(bild, x + dx, max(1, 13 + dy), BUNT[k])


def bommel(bild, x, y, farbe):
    bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, farbe)
    bild.setze(round(x) - 1, round(y) - 1, tuple(min(255, c + 90) for c in farbe))


def muetze(bild, x, y, farbe, gross):
    b = 13 if gross else 9
    bild.rechteck(x - b // 2, y, b, 1, WEISS)
    bild.rechteck(x - b // 2 + 1, y - 1, b - 2, 1, farbe)
    bild.rechteck(x - b // 2 + 2, y - 2, b - 4, 1, farbe)
    bild.setze(x, y - 3, WEISS)


def fetzen(bild, u, farbe):
    if 0 <= u < 22:                                     # ratsch!
        for k in range(8):
            s = -1 if k % 2 else 1
            px = IX + s * (2 + k + u * (0.5 + 0.08 * k))
            y = 3 - (1.1 - 0.12 * k) * u + 0.09 * u * u
            if 0 <= y < 14:
                bild.rechteck(round(px), round(y), 2, 1, farbe if k % 3 else WEISS)


def kind(bild, f):
    x = 9
    froh = f >= FROH
    hopp = round(2 * abs(math.sin((f - FROH) * 0.27))) if froh else 0
    for t in (M1, M2):                                  # es wirft die Mütze hoch
        if t - 2 <= f < t + 6:
            hopp = 1
    z = JUBELT if froh and (f // 6) % 2 or any(t - 2 <= f < t + 8 for t in (M1, M2)) or BOMMEL <= f < FROH and (f - BOMMEL) % TAKT < 4 else STEHT
    bild.figur(x, 14 - len(z) - hopp, z, KF)
    if f < M1:
        muetze(bild, x + 9, 9, BUNT[0], False)
    elif RISS1 + 8 <= f < M2:
        muetze(bild, x + 11, 9, BUNT[2], True)


def rollend(bild, f):
    """Zusammengekugelt rollt er nach rechts hinaus und wieder zurück."""
    p = weich(f, ROLLT, ROLLT + 24)
    q = weich(f, ROLLT + 24, ZURUECK)
    x = IX + 13 * p - 27 * q + 14 * weich(f, ZURUECK, ZURUECK + 14)
    w0 = (x - IX) / 6.5
    y = 7.6
    scheibe(bild, x, y, 5, LEIB)
    for k in range(7):
        w = w0 + k * 2 * math.pi / 7
        bommel(bild, x + 5.6 * math.cos(w), min(12, y + 5.6 * math.sin(w)), BUNT[k])
    # vergnügt schaut das Gesicht aus der Kugel
    gx, gy = x - 1.5 * math.cos(w0), y - 1.5 * math.sin(w0)
    bild.rechteck(round(gx) - 1, round(gy) - 1, 4, 3, GESICHT)
    bild.setze(round(gx), round(gy), NASE)
    bild.setze(round(gx) + 2, round(gy), NASE)


def extra(bild, f, leer):
    if f < ROLLT:
        igel(bild, f)
    else:
        rollend(bild, f)
    for t, riss, farbe, gross in ((M1, RISS1, BUNT[0], False), (M2, RISS2, BUNT[2], True)):
        if t <= f < riss:                               # die Mütze fliegt auf die Stacheln
            p = min(1, (f - t) / 8)
            wackelt = (f // 2) % 2 if p >= 1 else 0
            muetze(bild, round(18 + (IX - 18) * p) + wackelt, round(9 - 6 * p - 5 * p * (1 - p)), farbe, gross)
        fetzen(bild, f - riss, farbe)
    kind(bild, f)
    if BOMMEL - TAKT <= f < FROH - 3:                   # Bommel um Bommel
        u = (f - BOMMEL) % TAKT
        k = (f - BOMMEL) // TAKT + 1
        if 0 <= k < 7:
            dx, dy = SPITZEN[6 - k]
            p = u / TAKT
            bommel(bild, 17 + (IX + dx - 17) * p, 7 + (max(1, 13 + dy) - 7) * p - 8 * p * (1 - p), BUNT[k])


bilder = szene("kammer", [], [eff("frage", DENKT, 14, 11, 0), eff("herz", FROH, 20, 18, 4)], ende=ENDE, hinten=hinten, extra=extra)
