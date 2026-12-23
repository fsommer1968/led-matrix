"""Der riesige Bär schläft im Schnee, da klettern winzige Mäuse mit rotem Band über ihn hinweg und binden ihn fest. Er wacht auf und steht einfach auf, schaut verdutzt an sich hinunter und sieht aus wie ein Geschenk mit Schleife, da stellt er sich stolz unter den Christbaum."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _form import oval
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _zutaten import lichterbaum, zett

NAME = "riesenschleife"
TITEL = "Der Bär mit der Schleife"
MODELL = "Opus 5.6"

HIMMEL = (44, 84, 190)
FELL, FELL_H, NASE, BAND, BAND_H = (190, 114, 54), (240, 190, 130), (24, 14, 34), (240, 36, 64), (255, 130, 150)
BX, BAUM = 24, 54
BAENDER = ((18, 24), (26, 44), (34, 64))                # Spalte und Beginn jedes Bandes
LAENGS, SCHLEIFE, WACHT, AUF, STEHT, SCHAUT, GEHT, DA, ENDE = 84, 112, 130, 138, 146, 156, 178, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        lichterbaum(b, BAUM, 2, 12, 0, an=b is bild and f >= DA)


def ruecken(x):
    """Oberkante des liegenden Bären in Spalte x."""
    q = 1 - ((x - 26) / 14.5) ** 2
    return 13 - round(8 * max(0, q) ** 0.5)


def liegt(b, f):
    atem = (f // 16) % 2
    for x in range(12, 41):
        o = ruecken(x) - (atem if 18 < x < 34 else 0)
        if o < 13:
            b.rechteck(x, o, 1, 14 - o, FELL)
    oval(b, 11, 10, 5.5, 3.6, FELL)                     # der Kopf, schaut nach links
    b.rechteck(12, 5, 3, 2, FELL)
    b.rechteck(13, 6, 1, 1, FELL_H)
    b.rechteck(5, 10, 4, 3, FELL_H)
    b.rechteck(5, 10, 2, 1, NASE)
    b.rechteck(9, 9, 3, 1, (90, 44, 24))
    b.rechteck(14, 13, 5, 1, FELL_H)


def schleife(b, x, y):
    x, y = round(x), round(y)
    for s in (-1, 1):
        b.rechteck(x + (1 if s > 0 else -3), y - 1, 3, 3, BAND)
        b.setze(x + 2 * s, y, BAND_H)
    b.rechteck(x, y - 1, 1, 3, BAND_H)


def steht(b, x, y, f, froh=False, unten=False):
    """Der große Bär von vorn als Paket: 17 breit und 14 hoch."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        b.rechteck(x + 4 * s - 2 + (s < 0), y - 1, 4, 2, FELL)
        b.rechteck(x + s * 8 - (s > 0), y - 7, 2, 4, FELL)
    oval(b, x, y - 4.5, 7, 4, FELL)
    oval(b, x, y - 4, 4, 2.6, FELL_H)
    b.rechteck(x, y - 6, 1, 6, BAND)
    b.rechteck(x - 8, y - 4, 17, 1, BAND)
    oval(b, x, y - 9.5, 5, 3.2, FELL)
    for s in (-1, 1):
        b.rechteck(x + 4 * s - 1, y - 13, 3, 2, FELL)
        b.setze(x + 4 * s, y - 12, FELL_H)
    b.rechteck(x - 2, y - 9, 5, 2, FELL_H)
    b.rechteck(x - 1, y - 9, 3, 1, NASE)
    if zu(f, 48, 14) or froh and (f // 9) % 2:
        for s in (-3, 2):
            b.rechteck(x + s, y - 10, 2, 1, NASE)
    elif unten:
        for s in (-3, 3):
            b.rechteck(x + s, y - 10, 1, 2, NASE)
            b.setze(x + s, y - 11, (255, 255, 255))
    else:
        for s in (-3, 3):
            b.rechteck(x + s, y - 11, 1, 2, NASE)
    if froh:
        b.rechteck(x - 1, y - 7, 3, 1, (200, 60, 80))
    schleife(b, x, y - 4)


def extra(bild, f, leer):
    if f < WACHT:
        liegt(bild, f)
        if f < 100:
            zett(bild, f, 2, 3)
    elif f < STEHT:                                     # er richtet sich auf, der Schnee stiebt
        if f < AUF:
            liegt(bild, 0)
        else:
            steht(bild, BX + 4, 13, f)
        for k in range(6):
            u = f - WACHT - k % 3
            if 0 <= u < 14:
                bild.setze(BX + 4 + (1 if k % 2 else -1) * (9 + u * 0.4), 13 - (k % 3) * 2 - u * 0.4 + 0.05 * u * u, (240, 246, 255))
    if f < AUF:                                   # die Bänder über dem Bauch
        for x, t in BAENDER:
            if f >= t:
                n = round((14 - ruecken(x)) * min(1, (f - t) / 16))
                bild.rechteck(x, 14 - n, 2, n, BAND)
        if f >= LAENGS:
            n = round(24 * min(1, (f - LAENGS) / 24))
            bild.rechteck(38 - n + 1, 10, n, 1, BAND)
        if f >= SCHLEIFE:
            schleife(bild, 27, 3)
    # die Mäuse klettern und laufen
    for k, (x, t) in enumerate(BAENDER):
        zeile = ruecken(x)
        if t - 10 <= f < t:                             # sie kommen von rechts mit dem Band
            maus(bild, 44 + (x + 1 - 44) * (f - t + 10) / 10, 13, f, links=True, versatz=6 * k)
        elif t <= f < t + 16:
            maus(bild, x + 1, 13 - (14 - zeile) * (f - t) / 16, f, links=True, versatz=6 * k)
        elif t <= f < WACHT:
            oben = zeile - 1 - (1 if (f // 16) % 2 and 18 < x < 34 else 0) + (k != 1)
            hops = huepft(f + 5 * k, 1, 8) if f > SCHLEIFE else 0
            if k == 1:                                  # die mittlere macht der Schleife Platz
                if f >= SCHLEIFE - 8:
                    continue
            maus(bild, x + 1 + (0, 0, 3)[k] * weich(f, LAENGS, SCHLEIFE), oben - hops, f, versatz=6 * k)
        elif f >= WACHT:                                # sie purzeln herunter und jubeln
            p = min(1, (f - WACHT) / 14)
            zx, y0 = (4, 10, 16)[k] - (1, 1, 1)[k], zeile - 1
            y = y0 + (13 - y0) * p - 8 * p * (1 - p)
            froh = huepft(f + 5 * k, 2, 8) if f > DA else 0
            maus(bild, x + 1 + (zx - x - 1) * p, y - froh, f, versatz=6 * k)
    # der Bär steht da wie ein Geschenk
    if f >= STEHT:
        x = BX + 4 + 6 * weich(f, GEHT, DA)
        y = 13 - ((f // 5) % 2 if GEHT < f < DA else 0)
        steht(bild, x, y, f, froh=f > DA, unten=SCHAUT <= f < GEHT)
        if SCHAUT <= f < GEHT:
            ausruf(bild, 16, 1)
        if f > DA + 6:
            herzen(bild, f, DA + 6, ((41, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
