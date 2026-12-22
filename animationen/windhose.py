"""Ein kleiner Wirbelwind weht an der Wäscheleine vorbei, schnappt sich die lange rote Hose und den Hut und zieht beides an. So tanzt er durch den Schnee, dass der Hund nur staunt, dann verbeugt er sich und hängt alles ordentlich zurück."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal
from _stell import zu

NAME = "windhose"
TITEL = "Die Windhose"
MODELL = "Opus 5.6"

HIMMEL = (20, 34, 112)
WIND, WIND_H, WIND_D = (150, 205, 245), (232, 248, 255), (90, 140, 210)
ROT, ROT_D = (240, 45, 65), (170, 24, 50)
HUND = ["........b.b.", ".......wwww.", "b......wkwwn", "bwwwwwwwwwww", ".wwbbwwww...", ".wwwwwwww...", ".ww.w.ww...."]
HC = {"w": (252, 240, 220), "b": (200, 120, 60), "k": (20, 15, 30), "n": (40, 25, 40)}
LEINE = 2
HOSE_X, HUT_X = 47, 58                                  # Platz an der Leine und am Pfosten
KOMMT, SCHNAPPT, AN, TANZT, VERBEUGT, ZURUECK, HAENGT, ENDE = 14, 62, 82, 90, 176, 192, 212, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(36, 1, 1, 13, (170, 120, 80))
        b.rechteck(HUT_X, 3, 1, 11, (170, 120, 80))
        b.rechteck(36, LEINE, HUT_X - 36, 1, (200, 205, 230))
        for x in (6, 24):
            b.setze(x, 2 + x % 5, (170, 180, 230))
    weht = 1 if (f // 7) % 2 and f < AN else 0          # ein Ringelhemdchen bleibt hängen
    for k in range(4):
        bild.rechteck(39 + (weht if k > 1 else 0), 3 + k, 4, 1, (255, 255, 255) if k % 2 else (70, 150, 250))
    bild.setze(38, 3, (70, 150, 250))
    bild.setze(43, 3, (70, 150, 250))


def hose(bild, x, y, lauf=0.0, hoch=6):
    """Lange rote Hose: Bund bei (x, y), 7 breit; lauf bewegt die Beine."""
    x, y = round(x), round(y)
    bild.rechteck(x - 3, y, 7, 1, (255, 210, 70))
    bild.rechteck(x - 3, y + 1, 7, 2, ROT)
    for s in (-1, 1):
        for k in range(hoch - 2):
            dx = round(s * lauf * k * 0.55)
            bild.rechteck(x - 3 + (4 if s > 0 else 0) + dx, y + 3 + k, 3, 1, ROT if k < hoch - 3 else ROT_D)


def hut(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 3, y, 7, 1, (60, 200, 110))
    bild.rechteck(x - 2, y - 2, 5, 2, (60, 200, 110))
    bild.rechteck(x - 2, y - 1, 5, 1, (255, 220, 80))


def wirbel(bild, x, oben, unten, f, breit, schmal, neigt=0.0, froh=False):
    """Trichter aus waagerechten Streifen, oben breit und unten schmal, mit Gesicht."""
    n = unten - oben + 1
    for k in range(n):
        p = k / max(1, n - 1)
        halb = breit + (schmal - breit) * p ** 0.8
        sw = 0.9 * math.sin(f * 0.45 - k * 0.9)
        cx = x + sw + neigt * (1 - p) * 4
        a, b = round(cx - halb), round(cx + halb)
        c = (WIND, WIND_H, WIND, WIND_D)[(k + f // 3) % 4]
        bild.rechteck(a, oben + k, max(1, b - a + 1), 1, c)
    ex = x + neigt * 3.4
    ey = oben + 1
    for s in (-1, 1):
        bild.rechteck(round(ex) + s * 2 - (s > 0), ey, 2, 2, (255, 255, 255))
        if zu(f, 44, 16) or froh and (f // 9) % 2:
            bild.rechteck(round(ex) + s * 2 - (s > 0), ey, 2, 1, WIND)
        bild.setze(round(ex) + s * 2 - (s > 0) + (1 if s < 0 else 0), ey + 1, (20, 30, 80))
    if froh:
        bild.rechteck(round(ex) - 1, ey + 3, 3, 1, (230, 60, 90))


def extra(bild, f, leer):
    # die Hose und der Hut an ihrem Platz
    if f < SCHNAPPT:
        hose(bild, HOSE_X, 3, 0.35 * math.sin(f * 0.25) * weich(f, KOMMT + 20, SCHNAPPT))
        hut(bild, HUT_X, 2)
    # der Wirbel
    if KOMMT <= f:
        if f < SCHNAPPT:
            x = -8 + 34 * weich(f, KOMMT, SCHNAPPT)
        elif f < TANZT:
            x = 26
        elif f < VERBEUGT:                              # Tanz: hin und her, mit Hüpfern
            x = 26 + 3.5 * (1 - math.cos((f - TANZT) * 4 * math.pi / (VERBEUGT - TANZT)))
        else:
            x = 26
        angezogen = AN <= f < ZURUECK
        if not angezogen:
            wirbel(bild, x, 2, 13, f, 5, 0.6, froh=f > HAENGT)
        else:
            tanzt = TANZT <= f < VERBEUGT
            hoch = huepft(f, 2, 9) if tanzt else 0
            lauf = 1.1 * math.sin(f * 0.35) if tanzt else 0.0
            neigt = 0.0
            if f >= VERBEUGT:
                neigt = 1.0 * weich(f, VERBEUGT, VERBEUGT + 7) * (1 - weich(f, ZURUECK - 6, ZURUECK))
            y = 13 - hoch
            tief = round(2 * neigt)
            hose(bild, x, y - 5, abs(lauf) + 0.15)
            wirbel(bild, x, max(1, y - 11 + tief), y - 6, f, 5, 2.6, neigt, True)
            hut(bild, x + neigt * 4.5, max(2, y - 11 + tief) - 1)
    # die Kleider im Flug
    if SCHNAPPT <= f < AN:
        p = weich(f, SCHNAPPT, AN - 2)
        hose(bild, HOSE_X + (26 - HOSE_X) * p, 3 + 5 * p + 2 * math.sin(p * 9), 0.6 * math.sin(f * 0.9))
        hut(bild, HUT_X + (26 - HUT_X) * p, 2 - 0.4 * math.sin(p * 9))
    elif ZURUECK <= f < HAENGT:
        p = weich(f, ZURUECK, HAENGT - 2)
        hose(bild, 26 + (HOSE_X - 26) * p, 8 - 5 * p - 1.5 * math.sin(p * math.pi), 0.6 * math.sin(f * 0.9))
        hut(bild, 26 + (HUT_X - 26) * p, 2)
    elif f >= HAENGT:
        hose(bild, HOSE_X, 3, 0.15)
        hut(bild, HUT_X, 2)
    # der Hund staunt
    z = list(HUND)
    if zu(f, 50, 30):
        z[2] = z[2].replace("k", "w")
    if f > TANZT and (f // 5) % 2:
        z[2], z[3] = "......." + "wkwwn", "bwwwwwwwwwww"
        z[1] = "b......wwww."
    hoch = huepft(f, 2, 10) if TANZT + 24 < f < VERBEUGT or f > HAENGT + 6 else 0
    mal(bild, 7, 13 - hoch, z, HC)


bilder = szene("kammer", [], [eff("frage", AN - 14, 16, 12, 0), eff("note", TANZT + 10, 22, 50, 7), eff("note", TANZT + 44, 22, 52, 7), eff("herz", HAENGT + 6, 24, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)
