"""Im dunklen Schneegestöber leuchtet ein rotes Licht, Auto, Bus und Schneepflug halten brav davor an, doch es wird und wird nicht grün. Da kommt der Mond heraus, und die Ampel ist die rote Nase eines Rentiers, das verdutzt davonfliegt."""
from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "nasenampel"
TITEL = "Die Nasenampel"
MODELL = "Opus 5.6"

DUNKEL, HELL = (6, 9, 36), (34, 56, 140)
SCHNEE_D, SCHNEE_H, STR_D, STR_H = (70, 84, 140), (228, 236, 252), (26, 32, 70), (96, 110, 170)
ROT, MOND = (255, 30, 40), (255, 232, 150)
AUTO = ["...ggg....", "..gcgcg...", "gggggggggg", "ggggggggly", ".kk....kk."]
BUS = ["bbbbbbbbbbbbb", "bccbccbccbccb", "bccbccbccbccb", "bbbbbbbbbbbbb", "bbbbbbbbbbbly", ".kkk.....kkk."]
PFLUG = ["...oooo.....", "...occo....s", "ooooooo...ss", "ooooooooosss", "oooooooo.sss", ".kk..kk...ss"]
FAHRF = {"g": (255, 205, 50), "b": (50, 190, 110), "o": (255, 120, 30), "c": (170, 225, 255), "l": (255, 255, 255), "y": (255, 255, 190), "k": (90, 96, 130), "s": (200, 210, 235)}
RENTIER = ["g..g.g.g....", "gg.g.gg.....", ".ggg.g......", "...bbbb.....", "...wkbbb....", "...bbbbb....", "...bbbbb....", "...mmbbbbbbb", ".....bbbbbbw", ".....bbbbbb.", ".....b.b.b.b", ".....d.d.d.d"]
FLIEGT = RENTIER[:10] + ["....bb...bb.", "...d......dd"]
RF = {"g": (240, 214, 150), "b": (206, 132, 68), "w": (255, 255, 255), "k": (24, 14, 34), "m": (240, 200, 150), "d": (120, 72, 50)}
RX = 57                                                 # Mitte des Rentiers
NY = 7                                                  # Zeile der roten Nase
# (Muster, Breite, Einfahrt von … bis …, Mitte beim Warten, Abfahrt)
KOLONNE = ((AUTO, 5, 6, 34, 42, 0), (BUS, 6, 34, 62, 28, 6), (PFLUG, 6, 60, 88, 13, 12))
WARTET, MOND_T, HELL_T, SIEHT, FLIEGT_T, LOS, ENDE = 92, 122, 146, 148, 176, 192, 250


def hinten(bild, f, leer):
    p = weich(f, MOND_T, HELL_T)
    himmel = mischen(DUNKEL, HELL, p)
    for b, h, s, d in ((bild, himmel, mischen(SCHNEE_D, SCHNEE_H, p), mischen(STR_D, STR_H, p)), (leer, DUNKEL, SCHNEE_D, STR_D)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 1, s)
        b.rechteck(0, 15, 64, 1, d)
    if f >= MOND_T:                                     # der Mond schiebt sich hinter der Wolke hervor
        scheibe(bild, 22, 3, 3.3, mischen(himmel, MOND, p))
        wx = 22 - round(15 * p)
        for dx, dy, b in ((-6, 2, 13), (-4, 1, 9), (-5, 3, 12), (-3, 4, 8)):
            bild.rechteck(wx + dx, dy, b, 1, mischen(himmel, (120, 136, 190), 0.8))
    if f < HELL_T + 10:                                 # Schneegestöber
        for k in range(6):
            x = (k * 23 + 60 - f // 2) % 64
            y = (k * 5 + f // 3) % 14
            bild.setze(x, y, (90, 104, 160))


def rentier_ort(f):
    if f < FLIEGT_T:
        return RX, 13
    p = min(1, (f - FLIEGT_T) / 26)
    return RX + 16 * p, 13 - 17 * p ** 1.3


def extra(bild, f, leer):
    p = weich(f, MOND_T, HELL_T)
    himmel = mischen(DUNKEL, HELL, p)
    # Auto, Bus und Schneepflug
    for n, (muster, halb, t0, t1, platz, spaeter) in enumerate(KOLONNE):
        x = -8 + (platz + 8) * weich(f, t0, t1)
        if f >= LOS + spaeter:
            u = f - LOS - spaeter
            x = platz + min(80, 0.035 * u * u)
        faehrt = t0 <= f < t1 or f >= LOS + spaeter
        y = 13 - (1 if faehrt and (f // 3) % 4 == 0 else 0)
        dunkel = 0.62 * (1 - p)                         # im Finstern gedämpft
        farben = {c: mischen(w, DUNKEL, 0 if c in "ly" else dunkel) for c, w in FAHRF.items()}
        mal(bild, x, y, muster, farben)
        if f > WARTET and not faehrt:                   # langes Warten: Schnee auf dem Dach
            dach = min(3, (f - WARTET) // 8)
            links, breit = ((-2, 3), (-6, 13), (-3, 4))[n]
            if dach:
                bild.rechteck(round(x) + links + (0 if n else 0), 13 - len(muster), breit, 1, mischen((250, 252, 255), DUNKEL, 0.45 * (1 - p)))
    # das Rentier steht die ganze Zeit da, im Dunkeln sieht man nur die Nase
    x, y = rentier_ort(f)
    if p > 0:
        flug = f >= FLIEGT_T
        z = list(FLIEGT if flug and (f // 5) % 2 else RENTIER)
        if zu(f, 34, 22):
            z[4] = z[4].replace("wk", "bb")
        mal(bild, x, y, z, {c: mischen(himmel, w, p) for c, w in RF.items()}, links=f >= FLIEGT_T - 6)
    # beim Umdrehen und Abheben wandert die Nase mit
    nx, ny = round(x - 6) + (1 if f < FLIEGT_T - 6 else 10), round(y) - 13 + NY
    if p < 0.9:                                         # Schein im Schneegestöber
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (1, -2), (-1, 2), (1, 2)):
            bild.setze(nx + dx, ny + dy, mischen(himmel, ROT, 0.38 * (1 - p)))
    bild.rechteck(nx - 1, ny - 1, 3, 3, ROT)
    bild.setze(nx - 1, ny - 1, (255, 190, 190))


bilder = gerafft(szene("kammer", [], [eff("frage", WARTET + 6, 20, 38, 1), eff("ausruf", SIEHT, 16, 47, 1)], ende=ENDE, hinten=hinten, extra=extra), 226)
