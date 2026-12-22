"""Die Aufziehmaus aus Blech tanzt immer langsamer und bleibt kurz vor Mitternacht stehen, da dreht die echte Maus an ihrem Schlüssel, und beide tanzen, bis die echte müde umsinkt. Nun dreht die Blechmaus ihr am Schwanz, und weiter geht es."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import schlaf
from _form import mal
from _stell import zimmer
from _strahlen import strahlen

NAME = "aufziehmaus"
TITEL = "Die Aufziehmaus"
MODELL = "Opus 5.6"

WAND, NACHT = (92, 40, 84), (10, 14, 60)
FELL, ROSA, AUGE = (196, 200, 222), (255, 130, 165), (18, 14, 34)
BLECH, BLECH_D, GOLD, GOLD_D = (70, 190, 240), (30, 120, 190), (255, 215, 70), (210, 140, 30)
# zwei Mäuse, 11 breit, Blick nach rechts; der Schlüssel und der Schwanz werden eigens gezeichnet
ECHT = ["......pp...", ".....pppp..", "..ffffppff.", ".ffffffffff", ".ffffffkffn", "fffffffffff", "fffffffff..", ".ff....ff.."]
BLECHM = ["......gg...", ".....gggg..", "..bbbbggbb.", ".bgbbbbbbbb", ".bgbbbbwbbn", "bbgbbbbkbbb", "bggggggggg.", ".oo....oo.."]
F = {"f": FELL, "p": ROSA, "k": AUGE, "n": ROSA, "b": BLECH, "g": GOLD, "w": (255, 255, 255), "o": (230, 60, 80), "d": BLECH_D}
BX, EX = 20, 46                                         # Blechmaus links, echte Maus rechts
MUEDE, STEHT, GEHT, DREHT, TANZ, SCHLAPP, LIEGT, ROLLT, KURBELT, WACH, ENDE = 26, 58, 66, 78, 104, 134, 146, 156, 170, 194, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(160, 96, 48), dunkel=(104, 58, 30))
    for b in (bild, leer):
        b.rechteck(25, 0, 14, 7, (160, 96, 48))         # Fenster in die Silvesternacht
        b.rechteck(26, 0, 12, 6, NACHT)
        b.setze(29, 1, (200, 205, 255))
        b.setze(36, 3, (200, 205, 255))
    if f >= WACH + 4 and (f - WACH) % 22 < 14:
        c = ((255, 90, 120), (110, 230, 255), (255, 220, 80))[((f - WACH) // 22) % 3]
        u = (f - WACH) % 22
        for k in range(8):
            w = k * math.pi / 4
            r = min(3.4, 0.6 + u * 0.4)
            x, y = 31.5 + r * math.cos(w), 2.6 + 0.8 * r * math.sin(w)
            if y < 6:
                bild.setze(x, y, c)


def schluessel(bild, x, y, phase):
    """Goldener Schlüssel auf dem Rücken, von der Seite: er dreht sich (phase 0 bis 3)."""
    x, y = round(x), round(y)
    bild.rechteck(x, y - 1, 1, 2, GOLD_D)
    if phase % 4 == 0:                                  # volle Breite
        bild.rechteck(x - 3, y - 4, 3, 3, GOLD)
        bild.rechteck(x + 1, y - 4, 3, 3, GOLD)
        bild.setze(x - 2, y - 3, WAND)
        bild.setze(x + 2, y - 3, WAND)
        bild.setze(x, y - 3, GOLD)
    elif phase % 4 == 2:                                # hochkant
        bild.rechteck(x, y - 4, 1, 3, GOLD)
    else:
        bild.rechteck(x - 1 - (1 if phase % 4 == 3 else 0), y - 4, 2, 3, GOLD)
        bild.rechteck(x + 1, y - 4, 1 + (1 if phase % 4 == 1 else 0), 3, GOLD_D)


def zugedrueckt(z, zeile, buchstabe, ersatz):
    z = list(z)
    z[zeile] = z[zeile].replace(buchstabe, ersatz)
    return z


def extra(bild, f, leer):
    # Schwung der Blechmaus: 1 = tanzt flott, 0 = steht still
    if f < STEHT:
        kraft = 1 - weich(f, MUEDE, STEHT)
    elif f < TANZ:
        kraft = 0
    else:
        kraft = 1
    # der Schlüssel dreht sich mit dem Schwung, beim Aufziehen ruckweise
    if f < STEHT:
        phase = int(sum(0.35 * (1 - weich(t, MUEDE, STEHT)) for t in range(f)))
    elif DREHT <= f < TANZ:
        phase = (f - DREHT) // 3
    else:
        phase = int(0.35 * f)
    bx, blinks = BX, False
    if f >= ROLLT:                                      # rollt zur schlafenden Maus und bleibt neben ihr
        bx = BX + 9 * weich(f, ROLLT, KURBELT - 2) - 9 * weich(f, WACH + 2, WACH + 14)
    takt = math.sin(f * 0.45)
    hoch = round(1.6 * abs(takt) * kraft) if not ROLLT <= f < WACH else (f // 3) % 2 if f < KURBELT - 2 else 0
    bx += 2 * math.sin(f * 0.225) * kraft if not ROLLT <= f < WACH else 0
    by = 13 - hoch
    z = list(BLECHM)
    if kraft < 0.12 and f < TANZ:
        z[4], z[5] = ".bgbbbbbbbn", "bbgbbbbkkbb"        # Augen fallen zu
        by = 13
    schluessel(bild, bx - 2, by - 6, phase)
    mal(bild, bx, by, z, F, blinks)
    # die echte Maus
    ex, links, z = EX, True, list(ECHT)
    if f < STEHT:                                       # klatscht und wippt mit
        ey = 13 - ((f // 7) % 2 if kraft > 0.3 else 0)
    elif f < GEHT:
        ey = 13
    elif f < DREHT:                                     # läuft zum Schlüssel
        ey = 13
    if GEHT <= f < TANZ:                                # klettert auf den Rücken und dreht
        p = min(1, (f - GEHT) / (DREHT - GEHT))
        zurueck = weich(f, TANZ - 8, TANZ)
        ex = EX - 12 * p * (1 - zurueck)
        ey = 13 - (f // 3) % 2 * (1 if p < 1 or 0 < zurueck < 1 else 0)
    elif TANZ <= f < SCHLAPP:
        ey = 13 - round(1.6 * abs(math.sin(f * 0.45)))
        ex = EX - 2 * math.sin(f * 0.225)
    elif SCHLAPP <= f < LIEGT:
        ey = 13
        ex = EX + (1 if (f // 4) % 2 else 0)
    elif f >= WACH:
        ey = 13 - round(2.2 * abs(math.sin(f * 0.5)))
        ex = EX - 2 * math.sin(f * 0.25)
    if LIEGT <= f < WACH:                               # liegt platt da und schläft
        ex, ey = EX, 13
        z = ["...........", ".......pp..", "..fffffpppf", "ffffffffkkn", "fffffffffff"]
        if f >= KURBELT + 10 and (f // 3) % 2:
            ey -= 1
            z[3] = "ffffffffkfn"
        mal(bild, ex, ey, z, F)
        schwanz = (ex - 6, ey - 1)
        if KURBELT <= f:                                # der Schwanz wird gedreht wie eine Kurbel
            w = f * 0.6
            for k in range(1, 5):
                bild.setze(schwanz[0] - k * 1.1, schwanz[1] - 2 + 2.2 * math.sin(w) * k / 4 - 0.4 * k, ROSA)
            bild.setze(schwanz[0] - 5, schwanz[1] - 3.5 + 2.2 * math.sin(w), GOLD)
        else:
            for k in range(4):
                bild.setze(schwanz[0] - k, schwanz[1] + 1, ROSA)
    else:
        if SCHLAPP <= f or f % 50 < 3 and f < SCHLAPP:
            z = zugedrueckt(z, 4, "k", "f") if f < WACH else z
            z = zugedrueckt(z, 5, "f", "f")
            if f < WACH:
                z[5] = "ffffffkkfff"
        mal(bild, ex, ey, z, F, links)
        for k in range(4):                              # der Schwanz hinten
            bild.setze(round(ex) + 5 + k, ey - 2 - round(1.2 * math.sin(k + f * 0.3)), ROSA)
        if DREHT <= f < TANZ - 8:                       # Pfote am Schlüssel
            px = round(ex) - 6
            bild.rechteck(px - 5 - (f // 3) % 2, ey - 8, 6, 1, FELL)
            bild.rechteck(px, ey - 8, 1, 4, FELL)
    if ROLLT > f >= LIEGT:
        schlaf(bild, f, 52, 5, (255, 255, 255))
    if WACH <= f < WACH + 12:
        strahlen(bild, f, WACH, 57, 5, (GOLD, (255, 255, 255)), 4, WAND, 14)


bilder = szene("kammer", [], [eff("note", 8, 22, 5, 2), eff("frage", STEHT + 2, 14, 30, 7), eff("note", TANZ + 4, 24, 5, 2), eff("herz", WACH + 20, 24, 44, 2), eff("note", WACH + 30, 22, 5, 2)], ende=ENDE, hinten=hinten, extra=extra)
