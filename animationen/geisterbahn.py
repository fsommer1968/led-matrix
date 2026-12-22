"""Maus und Kater fahren mutig in die dunkle Geisterbahn, drinnen leuchten lauter Augen, und als der Wagen auf der anderen Seite herauskommt, stehen beiden alle Haare zu Berge. Hinter ihnen sitzt das kleine Gespenst und will gleich noch einmal fahren."""

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zu

NAME = "geisterbahn"
TITEL = "Die Geisterbahn"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (22, 30, 100), (228, 236, 255), (140, 160, 220)
HAUS, HAUS_H, DUNKEL, SCHEIBE = (110, 50, 150), (170, 90, 214), (10, 6, 30), (30, 16, 70)
WAGEN, WAGEN_H, RAD = (230, 40, 60), (255, 205, 60), (190, 200, 236)
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb."]
MAUS_BERGE = ["b.b.b.", ".bbbb.", ".bwwba", ".bwkba", ".bbbb."]
MF = {"a": (255, 120, 160), "b": (205, 208, 230), "k": (10, 10, 20), "w": (255, 255, 255)}
GEIST = ["..www..", ".wwwww.", ".wkwkw.", "rwwwwwr", "wwwkwww", "wwwwwww", "wwwwwww"]
GF = {"w": (240, 246, 255), "k": (40, 30, 80), "r": (255, 170, 200)}
L, R = 15, 41                                           # Haus
REIN, DRIN, RAUS, STEHT, SIEHT, FREUND, ZURUECK, ENDE = 22, 48, 132, 156, 178, 196, 224, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        b.rechteck(0, 13, 64, 1, (120, 130, 180))       # die Schiene
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCH_D)
        for x, y in ((4, 2), (9, 6), (48, 3), (60, 1)):
            b.setze(x, y, (190, 200, 245))
    haus(leer, 0)


def haus(b, f):
    """Schiefes Haus mit zwei dunklen Toren und drei Fenstern."""
    b.rechteck(L, 2, R - L + 1, 11, HAUS)
    for x in range(L, R + 1):                           # gezacktes Dach
        b.rechteck(x, 2 - (1 if (x - L) % 6 in (2, 3) else 0), 1, 1, HAUS_H)
    b.rechteck(L, 3, R - L + 1, 1, HAUS_H)
    drin = DRIN - 8 <= f < RAUS + 4
    for n, x in enumerate((L + 5, L + 11, L + 17)):     # Fenster mit leuchtenden Augen
        b.rechteck(x, 5, 5, 4, DUNKEL if drin else SCHEIBE)
        t = DRIN + 4 + 20 * n
        if drin and f >= t:
            u = f - t
            c = ((255, 230, 60), (110, 255, 120), (255, 80, 90))[n]
            if u % 26 < 21:
                h = 2 if u > 3 else 1
                b.rechteck(x, 7 - h, 2, h, c)
                b.rechteck(x + 3, 7 - h, 2, h, c)
                b.setze(x + (1 if (u // 8) % 2 else 0), 6, DUNKEL)
                b.setze(x + 3 + (1 if (u // 8) % 2 else 0), 6, DUNKEL)
                if n == 1:                              # dieses hat Zähne
                    for k in range(5):
                        b.setze(x + k, 8, (255, 255, 255) if k % 2 == 0 else DUNKEL)
    for x in (L - 1, R - 1):                            # die beiden Tore
        b.rechteck(x, 4, 3, 9, DUNKEL)


def wagen(bild, x, f, angst=False, geist=None):
    """Der rote Wagen, 16 breit, Mitte bei x; vorn die Maus, dahinter der Kater, geist = Zeilen über dem Rand."""
    x = round(x)
    zittert = (f // 2) % 2 if angst and f < SIEHT + 4 else 0
    if geist is not None:
        h = max(0, 7 - round(max(0, geist)))            # nur was über den Wagenrand schaut
        if h:
            mal(bild, x - 6, 8 + round(min(0, geist)), GEIST[:h], GF)
    # Kater
    if angst:
        for k in range(5):                              # alle Haare zu Berge
            bild.rechteck(x - 2 + 2 * k - 1, k % 2, 1, 3, (255, 140, 40))
    katerkopf(bild, x + 0.5 + zittert, 9, 1, zu_=not angst and zu(f, 40, 8) or f >= FREUND and (f // 9) % 2)
    if angst and f < FREUND:                            # weit aufgerissene Augen
        for s in (-2, 1):
            bild.rechteck(x + s + zittert, 5, 2, 2, (255, 255, 255))
            bild.setze(x + s + (1 if f < SIEHT else 0) + zittert, 6, (20, 12, 36))
    z = list(MAUS_BERGE if angst and f < FREUND else MAUS)
    if angst and f >= FREUND:
        z = ["b.b.b."] + z[1:]
        if (f // 9) % 2:
            z[2] = ".bbbba"
    mal(bild, x + 7 - zittert, 9, z, MF, links=angst and SIEHT <= f)
    bild.rechteck(x - 10, 9, 20, 3, WAGEN)
    bild.rechteck(x - 10, 9, 20, 1, WAGEN_H)
    bild.setze(x + 10, 10, WAGEN)
    for rx in (x - 7, x + 5):
        bild.rechteck(rx, 11, 3, 2, RAD)
        bild.setze(rx + 1, 12 if (f // 3) % 2 else 11, (70, 70, 110))


def extra(bild, f, leer):
    haus(bild, f)
    if f < DRIN:                                        # mutig hinein
        x = -12 + 14 * weich(f, 0, REIN - 6) + 30 * weich(f, REIN, DRIN)
        davor = [z[L + 2:] for z in bild.px]
        wagen(bild, x, f)
        for y in range(16):
            bild.px[y][L + 2:] = davor[y]
    elif f < RAUS:                                      # von drinnen hört man sie schreien
        if any(t <= f < t + 12 for t in (DRIN + 10, DRIN + 32, DRIN + 54)):
            w = (f // 2) % 2
            ausruf(bild, L - 5 + w, 3)
            ausruf(bild, R + 5 - w, 3)
    else:
        if f < ZURUECK:
            x = 28 + 25 * weich(f, RAUS, STEHT)
        else:                                           # und gleich noch einmal!
            x = 53 - 30 * weich(f, ZURUECK, ENDE - 4)
        geist = None
        if f >= STEHT + 6:                              # das Gespenst steigt hinten auf
            geist = 7 * (1 - weich(f, STEHT + 6, STEHT + 16)) - (huepft(f, 1, 8) if f >= SIEHT else 0)
        davor = [z[:R] for z in bild.px]
        wagen(bild, x, f, angst=True, geist=geist)
        if x < 52 and f < STEHT or f >= ZURUECK:
            for y in range(16):
                bild.px[y][:R] = davor[y]
        if SIEHT + 2 <= f < FREUND:
            ausruf(bild, 62, 1)
        if FREUND + 4 <= f < ZURUECK:
            herz(bild, 45, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
