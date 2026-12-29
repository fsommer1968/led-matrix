"""Die Maus hat Plätzchen im Ofen und schläft ein, denn der Wecker passt ja auf, doch der nickt auch ein, und als er endlich klingelt, qualmt es, und alle Plätzchen sind kohlschwarz. Beim zweiten Blech starren beide mit weit offenen Augen auf den Ofen, es klingelt genau zur rechten Zeit, und die Plätzchen sind goldgelb."""
import math

from szene import szene
from _form import mal, zeichen
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "plaetzchen_verbrannt"
TITEL = "Der Wecker schläft ein"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (104, 190, 214), (240, 214, 170), (190, 150, 120)
OFEN, SILBER, GLUT = (214, 44, 70), (226, 232, 246), (150, 34, 16)
ROH, GOLD, BRAUN, KOHLE = (255, 236, 196), (255, 186, 40), (200, 110, 40), (22, 16, 28)
RAUCH, RAUCH_H, ROT = (104, 106, 130), (150, 152, 176), (226, 30, 60)
MX, OX, WX = 36, 28, 57                                         # Maus (rechts und am Ofen) und Wecker
NICKT, MUEDE, NICKT2, QUALMT, WACH, HOLT, OBEN, DUCKT, NEU, ZURUECK, DRIN, LID, WEIT, GOLDEN, HOLT2, OBEN2, ENDE = 14, 22, 32, 58, 88, 102, 114, 132, 144, 158, 170, 178, 186, 196, 206, 218, 250
MAUS = [".bb...bb.", "baab.baab", ".bbbbbbb.", ".bkbbbkb.", ".bbbabbb.", "..bbbbb..", ".bsssssb.", ".aas.saa."]
MF = {"a": (255, 120, 160), "b": (212, 214, 236), "k": DUNKEL, "d": (120, 110, 150), "m": (200, 30, 70), "s": (50, 170, 90)}
WECKER = [".ggg.....ggg.", "ggggg.r.ggggg", "gg.bbbbbbb.gg", "..bbwwtwwbb..", "..bwwwwwwwb..", ".bwwkwrwkwwb.", ".bwwkwrwkwwb.", ".btwwwrwwwtb.", ".bwwwwwwwwwb.", "..bwwwmwwwb..", "..bbwwwwwbb..", "....bbbbb....", "..gg.....gg.."]
WF = {"g": (255, 196, 30), "b": (30, 80, 220), "w": WEISS, "k": DUNKEL, "r": (230, 30, 60), "m": (200, 30, 70), "t": (90, 90, 140), "d": (110, 100, 160), "p": (255, 150, 170)}
STERN = ["..c..", "ccccc", ".ccc.", ".ccc.", "c...c"]
HERZ = ["cc.cc", "ccccc", "ccccc", ".ccc.", "..c.."]


def ofen(b):
    """Roter Herd mit Silberplatte, Griff und zwei Knöpfen; im Fenster (Spalte 4 bis 24, Zeile 6 bis 12) leuchtet die Glut."""
    b.rechteck(1, 3, 27, 1, SILBER)
    b.rechteck(2, 4, 25, 10, OFEN)
    b.rechteck(9, 5, 11, 1, SILBER)
    for x in (4, 23):
        b.rechteck(x, 4, 2, 1, (255, 206, 60))
    b.rechteck(4, 6, 21, 7, GLUT)


def blech(b, x, y, farbe, funkelt=None):
    """Blech, 19 breit, auf Zeile y darauf drei Plätzchen (Stern, Herz, Stern)."""
    x, y = round(x), round(y)
    b.rechteck(x - 9, y, 19, 1, SILBER)
    for k in range(3):
        mal(b, x - 6 + 6 * k + 0.5, y - 1, (STERN, HERZ, STERN)[k], {"c": farbe})
        if funkelt is not None and (funkelt // 5 + k) % 3 == 0:
            b.setze(x - 7 + 6 * k, y - 4, WEISS)


def wecker(b, x, f, augen="auf", klingelt=False, links=False, rot=False):
    """Blauer Wecker mit Glocken, Zeiger und Gesicht, 13 breit und 13 hoch; klingelt = er zittert und schlägt Krach."""
    z = list(WECKER)
    if augen == "zu" or augen == "auf" and zu(f, 50, 22) or augen == "froh" and (f // 9) % 2:
        z[5], z[6] = ".bwwwwrwwwwb.", ".bwddwrwddwb."
    elif augen == "halb":
        z[5] = ".bwddwrwddwb."
    elif links:                                         # er starrt zum Ofen
        z[5] = z[6] = ".bwkwwrwkwwb."
    if klingelt:
        z[7], z[8], z[9] = ".btwwwwwwwtb.", ".bwwwmmmwwwb.", "..bwwmmmwwb.."
    elif augen == "froh":
        z[8], z[9] = ".bwwmwwwmwwb.", "..bwwmmmwwb.."
    if rot:
        z[7] = ".bppwwrwwppb."
    dx = -(f % 2) if klingelt else 0
    mal(b, x + 0.5 + dx, 13, z, WF)
    if klingelt and (f // 2) % 2:
        for y in (0, 3, 6):
            b.rechteck(x - 9 - (y == 3), y, 2, 1, ROT)


def maus(b, x, f, augen="auf", mund="", hoch=False, y=13):
    """Maus von vorn, 9 breit und 8 hoch; hoch = beide Pfoten halten etwas über dem Kopf."""
    z = list(MAUS)
    if augen == "zu" or augen == "auf" and zu(f, 46, 12) or augen == "froh" and (f // 9) % 2:
        z[3] = ".bddbddb."
    if mund == "o":
        z[4], z[5] = ".bbbabbb.", "..bbmbb.."
    elif mund == "froh":
        z[5] = "..bmmmb.."
    x = round(x)
    mal(b, x + 0.5, y, z, MF)
    if hoch:
        for d in (-1, 1):
            b.rechteck(x + 5 * d, y - 7, 1, 6, MF["b"])
            b.setze(x + 4 * d, y - 2, MF["b"])


def rauch(b, u):
    """Qualm: drei Schwaden schlängeln sich aus der Ofentür nach oben und breiten sich unter der Decke zu einer Wolke aus."""
    links, rechts = max(0, 14 - u // 2), min(47, 15 + u)
    for x in range(links, rechts + 1):
        rand = min(x - links + (links == 0) * 9, rechts - x)
        t = round(1.6 + 0.9 * math.sin(x * 0.75 + u * 0.1) + 0.5 * math.sin(x * 0.31 - u * 0.07))
        t = max(1, min(3, t, 1 + rand))
        b.rechteck(x, 0, 1, t, RAUCH_H)
        b.setze(x, t - 1, RAUCH)
    for k, x in enumerate((8, 14, 20)):
        for y in range(max(0, 6 - (u - 3 * k) // 2), 6):
            b.rechteck(x + round(1.2 * math.sin(y * 1.2 + u * 0.3 + 2 * k)), y, 2, 1, RAUCH)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        e.rechteck(0, 14, 64, 1, BODEN)
        e.rechteck(0, 15, 64, 1, BODEN_D)
        ofen(e)
    b = bild
    if QUALMT <= f < HOLT + 1:
        rauch(b, f - QUALMT)
    # der Wecker: nickt ein, klingelt zu spät, bleibt beim zweiten Mal wach
    klingelt = WACH <= f < HOLT + 4 or GOLDEN <= f < HOLT2 + 4
    augen = "auf"
    if MUEDE <= f < NICKT2 or LID <= f < WEIT:
        augen = "halb"
    elif NICKT2 <= f < WACH:
        augen = "zu"
    elif klingelt or DRIN <= f < GOLDEN:
        augen = "weit"
    elif f >= OBEN2:
        augen = "froh"
    wecker(b, WX, f, augen, klingelt, links=DRIN <= f < GOLDEN, rot=HOLT + 4 <= f < NEU)
    # Farbe der Plätzchen
    if f < NEU:
        farbe = ROH if f < 34 else GOLD if f < 48 else BRAUN if f < 62 else KOHLE
    else:
        farbe = ROH if f < GOLDEN - 6 else GOLD
    # Weg der Maus und des Blechs: p = 0 im Ofen, 1 über dem Kopf
    p = wegpunkt(f, ((HOLT, 0), (OBEN, 1), (ZURUECK, 1), (DRIN, 0), (HOLT2, 0), (OBEN2, 1)))
    tief = round(wegpunkt(f, ((DUCKT, 0), (NEU - 2, 18), (NEU + 2, 18), (NEU + 14, 0))))   # sie duckt sich hinter den Tisch und kommt mit frischem Teig wieder hoch
    if p == 0:
        blech(b, 14, 12, farbe)
        if f < DRIN:
            mx = wegpunkt(f, ((WACH + 4, MX), (HOLT, OX)))
        else:
            mx = wegpunkt(f, ((DRIN, OX), (DRIN + 8, MX), (HOLT2 - 8, MX), (HOLT2, OX)))
    else:
        mx = OX + (MX - OX) * p
        blech(b, 14 + (mx - 14) * min(1, 1.6 * p), 12 - 7 * min(1, 1.6 * p) + tief, farbe, f if f >= OBEN2 else None)
    gesicht, mund = "auf", ""
    if NICKT <= f < WACH + 2:
        gesicht = "zu"
    elif WACH + 2 <= f < DUCKT + 6 or DRIN <= f < HOLT2:
        gesicht, mund = "weit", "o" if f < DRIN else ""
    elif f >= OBEN2:
        gesicht, mund = "froh", "froh"
    maus(b, mx, f, gesicht, mund, hoch=p > 0.2, y=13 + tief)
    if tief:
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    if NICKT + 4 <= f < QUALMT + 10:
        schlafz5(b, f, 42, 2, WEISS)
    zeichen(b, f, "ausruf", WACH + 3, 10, 44, 3, ROT)
    if f >= OBEN2 + 4:
        herzchen(b, 46, 7 + (f // 10) % 2, ROT)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 196)
