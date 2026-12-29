"""Das kleine Bärchen gähnt, klettert der großen Eisbärin auf den Rücken und schläft dort ein. Da kommt der Pinguin mit seiner Trompete und trötet, so laut er kann, und das Bärchen wacht auf und weint. Erschrocken legt er die Trompete weg, schleicht auf Zehenspitzen heran und kuschelt sich dazu, und der Schnee deckt alle drei zu wie eine dicke weiße Decke."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import wurf
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "eisbaer_kissen"
TITEL = "Das weiche Eisbärkissen"
MODELL = "Opus 5.6"

NACHT, BODEN, BODEN_D = (24, 34, 104), (150, 176, 240), (110, 136, 214)
DECKE, DECKE_H = (206, 222, 255), (255, 255, 255)
FELL, RUECKEN, SCHATTEN = (255, 250, 236), (232, 234, 244), (150, 160, 206)
TRAENE = (90, 190, 255)
GOLD, GOLD_D = (255, 204, 40), (210, 150, 20)
NOTEN = ((255, 240, 90), (255, 120, 180), (90, 240, 220))
KX, KY, LX, LY = 10, 13, 27, 6                           # Kopf der Bärin; hier oben schläft das Bärchen
GAEHNT, HOPST, OBEN, LIEGT, KOMMT, TROET, WEINT, STILL, LEGT, SCHLEICHT, DA, SCHNEIT, ENDE = 16, 32, 44, 52, 64, 80, 96, 114, 136, 146, 174, 188, 250

KOPF = [".ff.......ff.", "fppfffffffppf", "fppfffffffppf", ".fffffffffff.", "fffkfffffkfff", "fffkfffffkfff", "fffffnnnfffff", "fffffnnnfffff", ".fffffnfffff.", "..fffffffff.."]
BF = {"f": FELL, "p": (255, 170, 190), "k": DUNKEL, "n": (40, 24, 50), "z": (120, 104, 140), "m": (220, 70, 100), "b": (96, 70, 110)}
RUMPF = [".......ffffffffffff.......", "....ffffffffffffffffff....", "..ffffffffffffffffffffff..", ".ffffffffffffffffffffffff.", ".fffffffffffffffffffffffff", "ffffffffffffffffffffffffff", "ffffffffffffffffffffffffff"]

KLEIN = [".ff...ff.....", "fpfffffpf....", "fffffffff....", "ffkfffkffrrr.", "ffffnffffrrrr", ".fffnfffrrrrr", "..fffff.rr.rr"]
SCHLAF = [".ff...ff......", "fpfffffpfrrr..", "fzzfffzzfrrrr.", "ffffnffffrrrrr", ".fffffffsrrrrr"]
KBF = {**BF, "r": (255, 226, 182), "s": SCHATTEN}

PINGUIN = ["..kkkkk..", ".kkkkkkk.", ".kwkkwkk.", ".wewkewk.", "oowwwwkk.", ".rrrrrrr.", "kwwwwwkk.", "kwwwwwkkk", "kwwwwwkk.", ".oo..oo.."]
PF = {"k": (70, 110, 230), "w": WEISS, "e": DUNKEL, "o": (255, 150, 30), "r": (240, 50, 80), "z": (20, 24, 60)}


def baerinkopf(b, f, augen="auf", blick=0):
    """Großer Kopf der Eisbärin, 13 breit und 10 hoch, davor ihre beiden Pfoten; augen: auf, zu, weit, streng."""
    z = list(KOPF)
    if augen == "zu" or augen == "auf" and zu(f, 58, 20):
        z[4], z[5] = "fffffffffffff", "ffzzzfffzzzff"
    elif augen == "weit":
        z[3], z[4], z[5] = ".fwkfffffwkf.", "ffkkfffffkkff", "ffkkfffffkkff"
    elif blick:
        z[4] = z[5] = "ffffkfffffkff"
    if augen == "streng":                                # die Brauen schräg nach innen
        z[2], z[3] = "fpbfffffffbpf", ".ffbbfffbbff."
    mal(b, KX + 0.5, KY, z, {**BF, "w": WEISS})
    for x in (KX - 6, KX + 4):                           # Pfoten mit Zehen
        b.rechteck(x, KY - 1, 5, 2, FELL)
        b.rechteck(x, KY - 2, 5, 1, SCHATTEN)
        for q in (1, 3):
            b.setze(x + q, KY, SCHATTEN)


def pinguin(b, x, y, f, augen="auf", trompete=False, geht=False, laut=False, leise=False, rechts=False):
    """Kleiner dicker Pinguin mit rotem Schal, 9 breit und 10 hoch, schaut nach links."""
    z = list(PINGUIN)
    if augen == "zu" or augen == "auf" and zu(f, 50, 30):
        z[2], z[3] = ".wwwkwwk.", ".zzwkzzk."
    x, y = round(x), round(y)
    if leise and geht:                                   # auf Zehenspitzen: die Beine sind lang, die Zehen klein
        z = z[:9] + ([".oo..o...", ".o......."] if (f // 7) % 2 else [".o...oo..", ".....o..."])
    elif geht and (f // 4) % 2:
        z[9] = "...ooo..."
    mal(b, x + 0.5, y, z, PF, rechts)
    if trompete:                                         # der Trichter zeigt nach links
        trompete_malen(b, x - 5 - (laut and (f // 3) % 2), y - 5)


def trompete_malen(b, x, y):
    """Goldene Trompete, 6 breit; Mundstück rechts bei (x, y)."""
    b.rechteck(x - 3, y, 4, 1, GOLD)
    b.rechteck(x - 2, y + 1, 2, 1, GOLD_D)
    b.rechteck(x - 4, y - 1, 1, 3, GOLD)
    b.rechteck(x - 5, y - 2, 1, 5, GOLD)


def note(b, x, y, farbe):
    b.rechteck(x + 1, y, 1, 4, farbe)
    b.setze(x + 2, y, farbe)
    b.rechteck(x, y + 3, 2, 2, farbe)


def rand(x):
    """Oberste Zeile der Schneedecke in Spalte x: über Rücken, Bärchen und Pinguin."""
    if x < 16 or x > 53:
        return 14
    if 31 <= x <= 36:
        return 3 + max(0, x - 34)
    if x < 43:
        return max(6, round(6 + max(0, 21 - x) * 0.5 + max(0, x - 37) * 0.4))
    return round(10 + max(0, x - 50) * 1.0)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((3, 1), (19, 2), (46, 1), (60, 3)):
            e.setze(x, y, (200, 210, 255))
        e.rechteck(0, 14, 64, 1, BODEN)
        e.rechteck(0, 15, 64, 1, BODEN_D)
    b = bild
    laut = TROET <= f < STILL
    weint = WEINT <= f < LEGT + 4
    # die Bärin: Rücken mit Schenkel und Hinterpfote, darauf das Bärchen
    mal(b, 28, 13, RUMPF, {"f": RUECKEN})
    b.rechteck(40, 9, 2, 2, RUECKEN)
    for x, y in ((31, 13), (31, 12), (31, 11), (32, 10), (33, 9), (34, 9), (35, 9), (36, 10)):
        b.setze(x, y, SCHATTEN)
    b.rechteck(35, 12, 7, 2, FELL)                       # Hinterpfote
    b.rechteck(35, 11, 6, 1, SCHATTEN)
    for x in (39, 41):
        b.setze(x, 13, SCHATTEN)
    for dy in range(2, 6):                               # der Kopf wirft einen kleinen Schatten auf den Rücken
        b.setze(KX + 7, KY - dy, SCHATTEN)
    if f < HOPST:
        x = wegpunkt(f, ((0, 64), (GAEHNT, 51)))
        z = list(KLEIN)
        if f < GAEHNT and (f // 4) % 2:
            z[6] = "..fffff.r.rr."
        if GAEHNT + 2 <= f < HOPST - 3:                  # gähnt mit weit offenem Maul
            z[3], z[4], z[5] = "fzzfffzzfrrr.", "fffmmmfffrrrr", ".ffmmmffrrrrr"
        mal(b, x + 0.5, 13, z, KBF)
    elif f < LIEGT:
        x, y = wurf(min(1, (f - HOPST) / (OBEN - HOPST)), 51, 13, LX + 1, LY, 1.5)
        mal(b, x + 0.5, max(6, y), KLEIN, KBF)
    else:
        z = list(SCHLAF)
        if weint:                                        # es weint mit weit offenem Mäulchen
            z[3], z[4] = "fffmmmfffrrrrr", ".ffmmmffrrrrrr"
        elif TROET + 6 <= f < DA:                        # wach
            z[2] = "ffkfffkffrrrr."
        ruck = (f // 3) % 2 if TROET + 6 <= f < LEGT else 0
        mal(b, LX + 1 + ruck, LY, z, KBF)
        if weint:                                        # die Tränen spritzen nach beiden Seiten
            for k in range(4):
                q = (f + 4 * k) % 16 / 16
                x, y = (20 - 5 * q) if k % 2 else (31 + 6 * q), LY - 4 - 9 * q * (1 - q) + 5 * q * q
                b.rechteck(round(x), round(y), 1, 2, TRAENE)
    # der Pinguin mit der Trompete
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, 74), (TROET - 2, 55), (SCHLEICHT, 55), (DA, 47)))
        geht = f < TROET - 2 or SCHLEICHT <= f < DA
        if f >= LEGT + 4:                                # sie bleibt im Schnee stehen
            trompete_malen(b, 62, 11)
        pinguin(b, x, 13, f, "zu" if f >= DA + 6 else "auf", f < LEGT, geht, laut, SCHLEICHT <= f, LEGT <= f < SCHLEICHT)
    if laut:                                             # lauter laute Töne
        for k in range(3):
            v = (f - TROET - 11 * k)
            if v >= 0:
                q = v % 33
                note(b, 44 - round(q * 0.25), 4 - min(4, q // 5), NOTEN[k])
    # der Schnee deckt alle zu
    if f >= SCHNEIT:
        p = min(1, (f - SCHNEIT - 6) / 34)
        for x in range(16, 54):
            o = rand(x)
            n = round((14 - o) * p + 0.8 * math.sin(x * 0.8)) if p < 1 else 14 - o
            if p > 0 and n > 0:
                b.rechteck(x, o, 1, min(n, 14 - o), DECKE)
                b.setze(x, o, DECKE_H)
        for k in range(9):                               # dicke Flocken
            q = (f * 0.45 + k * 5.3) % 16
            if f - SCHNEIT > q:
                b.setze((k * 23 + 6 + round(math.sin(f * 0.1 + k))) % 64, round(q) - 1, WEISS)
        z = [s.replace("r", ".") for s in SCHLAF]
        mal(b, LX + 1, LY, z, KBF)
        b.rechteck(LX - 3, LY - 4, 4, 1, WEISS)
        pk = [".wwwkwwk." if i == 2 else ".zzwkzzk." if i == 3 else s for i, s in enumerate(PINGUIN[:6])]
        mal(b, 47.5, 9, pk, PF)
        b.rechteck(45, 3, 5, 1, WEISS)
    schlaeft = LIEGT + 4 <= f < TROET + 4 or f >= DA + 4
    baerinkopf(b, f, "zu" if schlaeft else "weit" if TROET + 4 <= f < WEINT + 6 else "streng" if WEINT + 6 <= f < LEGT + 4 else "auf", 1 if f >= TROET else 0)
    if f >= SCHNEIT + 12:
        b.rechteck(KX - 3, KY - 7, 7, 1, WEISS)
        b.rechteck(KX - 2, KY - 8, 5, 1, WEISS)
    zeichen(b, f, "ausruf", STILL + 2, 20, 48, 0, (255, 90, 90))
    if LIEGT + 6 <= f < TROET or f >= DA + 8:
        schlafz5(b, f, 38, 2)
    if f >= DA + 10:
        herzchen(b, 54, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 177)
