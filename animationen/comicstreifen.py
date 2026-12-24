"""Ein Bilderstreifen mit vier Feldern, in jedem wohnt ein Tier. Die Maus wirft im ersten einen Schneeball, der saust durch die Wand ins zweite, da duckt sich der Kater, und durch das dritte, da duckt sich der Hase, und im vierten trifft er den Bären. Der wirft einen riesigen zurück, alle Wände fallen um, und sie sitzen zusammen im Schnee und lachen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import mal
from _fundgrube import katerliegt
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import katzengesicht
from _sammelsurium import baerchen
from _schwenk import flaeche
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _spielkiste import haeschen
from _stell import platzer

NAME = "comicstreifen"
TITEL = "Der Schneeball fliegt durch alle Bilder"
MODELL = "Opus 5.6"

FELDER = ((0, (36, 60, 170)), (16, (130, 40, 130)), (32, (20, 110, 110)), (48, (160, 60, 40)))
NACHT = (14, 22, 84)
WURF, TREFF, BOESE, ROLLT, GROSS, PUFF, FREI, ENDE = 44, 80, 92, 116, 138, 176, 186, 254
ORTE = (8, 24, 40, 55)


def hinten(bild, f, leer):
    flaeche(leer, NACHT)


def ballort(f):
    """Der kleine Ball fliegt nach rechts, der große kommt zurück."""
    if WURF <= f < TREFF:
        p = (f - WURF) / (TREFF - WURF)
        return 12 + 39 * p, 5 - 1.5 * math.sin(math.pi * p) + 1.5 * p
    return None


def grossort(f):
    p = (f - GROSS) / (PUFF - GROSS)
    return 50 - 48 * p, 6 + 2 * p


def extra(bild, f, leer):
    # die vier Felder, jedes in seiner Farbe; wo der große Ball schon war, ist es eine einzige Nacht
    gx = 70 if f < GROSS else grossort(f)[0] if f < PUFF else -9
    for x0, farbe in FELDER:
        bild.rechteck(x0, 0, 16, 14, farbe)
    if gx < 64:
        bild.rechteck(max(0, round(gx)), 0, 64, 14, NACHT)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # die Tiere
    lacht = f >= FREI + 8
    b = ballort(f)
    k_duck = 3 if WURF + 6 <= f < WURF + 22 else 0
    h_duck = 3 if WURF + 18 <= f < WURF + 34 else 0
    hops = [13 - (huepft(f, 2, 10, 3 * n) if lacht else 0) for n in range(4)]
    m_wirft = WURF - 8 <= f < WURF + 4
    maus(bild, ORTE[0] - 2, hops[0] - (1 if m_wirft else 0), f, schal=(255, 220, 70), zu_=lacht and (f // 9) % 2 == 0)
    if k_duck:                                          # der Kater wirft sich platt auf den Bauch
        katerliegt(bild, ORTE[1], 13, 5, wach=True)
    else:
        katzengesicht(bild, ORTE[1], hops[1], augen="zu" if lacht and (f // 9) % 2 or f > GROSS and gx < 40 and f < FREI else "weit" if f > GROSS and f < PUFF else "auf")
    if h_duck:                                          # der Hase legt die Ohren an
        mal(bild, ORTE[2], 13, [".wwww.", "wkwwkw", "wwppww", "wwwwww", ".w..w."], {"w": (246, 246, 255), "k": (20, 15, 40), "p": (255, 150, 180)})
    else:
        haeschen(bild, ORTE[2], hops[2], f, froh=lacht, versatz=6)
    baerchen(bild, ORTE[3], hops[3], f, staunt=TREFF <= f < BOESE + 6, froh=lacht, zu_=False)
    # Schnee auf den Köpfen: erst hat ihn nur der Bär, zuletzt haben ihn alle
    if TREFF <= f < BOESE + 8:
        bild.rechteck(ORTE[3] - 2, 7, 6, 2, (255, 255, 255))
        bild.rechteck(ORTE[3] - 1, 9, 3, 1, (255, 255, 255))
    platzer(bild, f, TREFF, ORTE[3], 8, (255, 255, 255), 6)
    if f >= GROSS:
        if gx < ORTE[1] - 2:                            # dem Kater liegt Schnee zwischen den Ohren
            bild.rechteck(ORTE[1] - 2, hops[1] - 5, 3, 1, (255, 255, 255))
            bild.rechteck(ORTE[1] - 1, hops[1] - 6, 1, 1, (255, 255, 255))
        if f >= PUFF:
            bild.rechteck(ORTE[0] - 2, hops[0] - 4, 2, 1, (255, 255, 255))
    # die Rahmen: kleine Löcher vom kleinen Ball, der große wirft sie um
    for x in (15, 31, 47):
        if f < GROSS or gx > x + 3:
            durch = b is not None and b[0] > x - 2 or f >= TREFF
            for y in range(14):
                if not (durch and 3 <= y <= 6):
                    bild.rechteck(x, y, 2, 1, (255, 255, 255))
        else:
            t = GROSS + (50 - x - 3) / 48 * (PUFF - GROSS)
            p = min(1, (f - t) / 14)
            if p < 1:                                   # die Wand sackt hinter ihm in den Schnee
                bild.rechteck(x, round(14 * p), 2, 14 - round(14 * p), (255, 255, 255))
    if f < GROSS or gx > 4:
        for x in (0, 63):
            bild.rechteck(x, 0, 1, 14, (255, 255, 255))
        bild.rechteck(0, 0, 64 if gx > 64 else max(0, round(gx)), 1, (255, 255, 255))
    if b:
        bild.rechteck(round(b[0]) - 1, round(b[1]) - 1, 3, 3, (255, 255, 255))
    if 20 <= f < WURF:                                  # die Maus rollt den Ball im Schnee und hebt ihn hoch
        hoch = 7 * weich(f, WURF - 8, WURF - 1)
        bild.rechteck(11, round(12 - hoch) - (f > 28), 2 + (f > 28), 2 + (f > 28), (255, 255, 255))
    if ROLLT <= f < GROSS:                              # der Bär macht einen viel größeren
        r = 1 + 3.3 * weich(f, ROLLT, GROSS - 4)
        scheibe(bild, 51 - 0.3 * r, 5, r, (255, 255, 255))
        scheibe(bild, 50 - 0.3 * r, 6, r * 0.4, (206, 218, 250))
    if GROSS <= f < PUFF:
        x, y = grossort(f)
        scheibe(bild, x, y, 5.3, (120, 150, 230))       # ein blauer Rand hebt ihn vom weißen Hasen ab
        scheibe(bild, x, y, 4.3, (255, 255, 255))
        w = -f / 4
        scheibe(bild, x + 2 * math.cos(w), y + 2 * math.sin(w), 1, (206, 218, 250))
    if PUFF <= f < PUFF + 14:
        u = f - PUFF
        for k in range(9):
            w = math.pi * k / 8
            r = 2 + u * 0.9
            bild.rechteck(round(4 + r * math.cos(w)), round(10 - r * math.sin(w)), 2 if u < 8 else 1, 2 if u < 8 else 1, (255, 255, 255))
    if BOESE <= f < ROLLT - 4:
        ausruf(bild, 60, 2)
    if lacht:
        for n, x in enumerate((16, 32, 47)):
            herzchen(bild, x, 1 + ((f + 7 * n) // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
