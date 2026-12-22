"""Der Weihnachtsmann steckt ein Päckchen nach dem anderen in die große Socke, doch sie wird einfach nicht voll. Vorn an der Zehe ist nämlich ein Loch, und dort steht die Maus mit ihrem Wägelchen und lädt alles auf."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "lochsocke"
TITEL = "Die Socke mit dem Loch"
MODELL = "Opus 5.6"

WAND = (30, 44, 116)
ROT, ROT_D, WEISS_, LOCH = (232, 36, 56), (160, 20, 44), (250, 250, 255), (30, 8, 30)
HOLZ, HOLZ_D, SACK = (196, 124, 60), (120, 70, 36), (176, 112, 60)
PAKETE = (((255, 210, 60), (230, 40, 70)), ((70, 210, 110), (255, 255, 255)), ((90, 180, 255), (255, 220, 70)), ((230, 110, 240), (255, 255, 255)))
WURF, TAKT = 14, 34                                     # erstes Päckchen, Abstand
PLATZ = ((51, 10), (47, 10), (51, 7), (47, 7))          # Mitten auf dem Wägelchen
FORT, STAUNT, ENDE = 156, 176, 246


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(140, 80, 40), dunkel=(90, 48, 24))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, HOLZ_D)                 # der Balken, an dem die Socke hängt


def paeckchen(bild, x, y, n):
    farbe, band = PAKETE[n]
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, farbe)
    bild.rechteck(x, y - 1, 1, 3, band)


def socke(bild, f, beule):
    x = 25
    bild.rechteck(x + 3, 1, 1, 2, (220, 200, 160))
    bild.rechteck(x, 5, 8, 6, ROT)
    bild.rechteck(x + 1, 11, 12, 1, ROT_D)
    bild.rechteck(x + 7, 8, 7, 3, ROT)
    bild.rechteck(x + 8, 7, 4, 1, ROT)
    bild.rechteck(x - 1, 3, 10, 2, WEISS_)
    bild.rechteck(x, 7, 8, 1, (255, 150, 160))          # Streifen
    loch(bild, x)
    if beule is not None:                               # das Päckchen beult die Socke aus
        if beule < 0.5:
            y = round(4 + 9 * beule)
            bild.rechteck(x - 1, y, 10, 3, ROT)
            bild.rechteck(x + 2, y, 4, 2, (255, 120, 130))
        else:
            xx = round(x + 2 + 14 * (beule - 0.5))
            bild.rechteck(xx, 7, 5, 5, ROT)
            bild.rechteck(xx + 1, 8, 3, 2, (255, 120, 130))
            loch(bild, x)


def loch(bild, x):
    """Das ausgefranste Loch an der Zehe."""
    bild.rechteck(x + 11, 7, 3, 5, (255, 150, 160))
    bild.rechteck(x + 12, 8, 3, 3, LOCH)


def wagen(bild, x, f, faehrt):
    x = round(x)
    bild.rechteck(x - 6, 12, 12, 1, HOLZ)
    for w in (-4, 3):
        bild.rechteck(x + w - 1, 13, 2, 1, HOLZ_D if not faehrt or (f // 3) % 2 else HOLZ)
    bild.rechteck(x + 6, 11, 1, 1, HOLZ)
    bild.setze(x + 7, 10, HOLZ)


def extra(bild, f, leer):
    beule = None
    fahrt = 26 * max(0, (f - FORT) / 40) ** 1.2 if f >= FORT else 0
    # was schon auf dem Wagen liegt oder gerade fliegt
    fliegt = []
    fertig = 0
    for n in range(4):
        u = f - WURF - n * TAKT
        if u < 0:
            break
        if u < 14:
            fliegt.append((bogen(u / 13, 15, 7, 29, 4, 4.5), n))
        elif u < 24:
            beule = (u - 14) / 10
        elif u < 32:
            fliegt.append((bogen((u - 24) / 7, 38, 9, *PLATZ[n], 1.5), n))
        else:
            fertig = n + 1
    for (x, y), n in fliegt:
        if y > 4 or x < 24:
            paeckchen(bild, x, max(1, y), n)
    socke(bild, f, beule)
    for (x, y), n in fliegt:
        if y > 4 and x > 36:
            paeckchen(bild, x, y, n)
    # Sack und Weihnachtsmann
    bild.rechteck(0, 9, 5, 5, SACK)
    bild.rechteck(1, 7, 2, 2, SACK)
    u = (f - WURF) % TAKT
    wirft = f >= WURF - 6 and f < WURF + 4 * TAKT - 12 and (u < 5 or u > TAKT - 7)
    y = 13
    if f >= STAUNT + 20:
        y -= huepft(f, 1, 7)
    sx = 11 + round(3 * weich(f, FORT, FORT + 10))
    stell(bild, "weihnachtsmann", sx, y, "jubelt" if wirft or f >= STAUNT + 20 else "steht", f // 5)
    # Wagen und Maus
    wagen(bild, 49 + fahrt, f, f >= FORT)
    for n in range(fertig):
        px, py = PLATZ[n]
        paeckchen(bild, px + fahrt, py, n)
    mx = 60 + fahrt
    my = 13
    if f < FORT:
        letzte = (f - WURF - 24) % TAKT
        if f > WURF + 24 and letzte < 10:
            my -= huepft(letzte, 2, 10)
        maus(bild, mx, my, f, True)
    elif mx < 68:
        maus(bild, mx, my - (f // 3) % 2, f)
    if f >= STAUNT + 6:                                 # die Maus kommt winkend noch einmal zurück
        zx = 70 - 14 * weich(f, STAUNT + 6, STAUNT + 20)
        hoch = huepft(f, 2, 7) if f > STAUNT + 20 else (f // 3) % 2
        maus(bild, zx, 13 - hoch, f, True)


bilder = gerafft(szene("kammer", [], [eff("frage", WURF + 2 * TAKT + 18, 14, 17, 1), eff("frage", WURF + 3 * TAKT + 16, 14, 17, 1), eff("ausruf", STAUNT, 16, 20, 1), eff("herz", STAUNT + 30, 26, 46, 4)], ende=ENDE, hinten=hinten, extra=extra), 222)
