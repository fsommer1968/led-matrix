"""Die Maus gießt an Silvester Wachs ins Wasser, und heraus kommt erst ein Fisch und dann ein Herz. Beim dritten Mal ist es ein Kater mit spitzen Ohren, sie lacht, da macht er die Augen auf, denn es ist der echte Kater, der in der Schüssel sitzt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import katzengesicht
from _requisiten import KATERF
from _stell import zimmer
from _truhe import Ausschnitt
from _wunderkiste import spritzer

NAME = "wachskater"
TITEL = "Der Kater aus Wachs"
MODELL = "Opus 5.6"

WAND = (52, 34, 110)
WACHS, WACHS_H, WACHS_D = (255, 214, 110), (255, 246, 200), (200, 130, 50)
GLAS, WASSER, WASSER_H, METALL = (200, 226, 255), (40, 110, 200), (110, 180, 246), (190, 198, 232)
FISCH = ["w...www..", "ww.wwwww.", "wwwwwwdww", "ww.wwwww.", "w...www.."]
HERZ = [".ww...ww.", "wwww.wwww", "wwwwwwwww", ".wwwwwww.", "..wwwww..", "...www...", "....w...."]
GIESST = (16, 66, 116)                                  # dreimal wird gegossen
FORM, HEBT, WEG_ = 18, 28, 42                           # Bilder nach dem Gießen: Form fertig, steigt hoch, verschwunden
LACHT, AUGEN, HOPP, FREUND, ENDE = 150, 172, 178, 204, 254
SX, SPIEGEL = 43, 9                                     # Mitte der Schüssel, Zeile des Wasserspiegels
HOCKER = 14


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))
    for x, y in ((4, 2), (30, 1), (59, 2), (61, 6)):
        bild.setze(x, y, (150, 130, 220))


def schuessel(b, vorn):
    """Flache Glasschüssel, 31 breit; vorn = nur der Rand, damit man hineinsehen kann."""
    halb = {8: 15, 9: 15, 10: 15, 11: 14, 12: 13, 13: 10}
    for y, h in halb.items():
        if not vorn:
            if SPIEGEL <= y < 13:
                b.rechteck(SX - h + 1, y, 2 * h - 1, 1, WASSER_H if y == SPIEGEL else WASSER)
        elif y < 13:
            b.setze(SX - h, y, GLAS)
            b.setze(SX + h, y, GLAS)
        else:
            b.rechteck(SX - h - 2, y, 2 * h + 5, 1, GLAS)


def extra(bild, f, leer):
    schuessel(bild, False)
    # die gegossenen Formen: erst ein Klumpen, dann Fisch und Herz
    for n, t in enumerate(GIESST[:2]):
        u = f - t
        if 8 <= u < WEG_:
            z = (FISCH, HERZ)[n]
            if u < FORM:                                # der Klumpen läuft auseinander
                r = 1 + 2 * (u - 8) / (FORM - 8)
                for y in range(16):
                    for x in range(SX - 6, SX + 7):
                        if math.hypot((x - SX) * 0.6, y - 10.5) <= r * 0.8:
                            bild.setze(x, y, WACHS)
            else:
                y = 12 - 6 * weich(u, HEBT - 8, HEBT)
                zeigt = 1 if u < WEG_ - 4 else 0
                if zeigt or f % 2:
                    mal(bild, SX + 0.5, y, z, {"w": WACHS, "d": (90, 50, 60)})
                    bild.setze(SX - 2, round(y) - len(z) + 3, WACHS_H)
                if u >= HEBT - 4 and (f // 4) % 2:
                    for dx, dy in ((-7, -4), (7, -5), (0, -9)):
                        bild.setze(SX + dx, y + dy, (255, 255, 230))
    # beim dritten Mal: ein Kater, erst ganz aus Wachs, dann echt
    u = f - GIESST[2]
    if u >= 8:
        y = 15 - 7 * weich(u, 8, 28)                    # das ganze Gesicht kommt über das Wasser
        q = round(weich(f, AUGEN, AUGEN + 6) * 4) / 4
        def misch(a, b):
            return tuple(round(v + (w - v) * q) for v, w in zip(a, b))
        fenster = Ausschnitt(bild, SX - 13, 0, SX + 13, 12)
        fell = misch(WACHS, KATERF["o"])
        mal(fenster, SX + 0.5, y + 4, [".ooooo.", "ooooooo", "ooooooo", "ooooooo"], {"o": fell})
        echt = f >= AUGEN
        augen = "zu" if not echt or f >= FREUND and (f // 9) % 2 else "weit" if f < FREUND else "auf"
        farben = {"o": fell, "w": misch(WACHS_H, KATERF["w"]), "n": misch(WACHS_D, KATERF["n"])}
        if not echt:
            farben["k"] = WACHS_D
        katzengesicht(fenster, SX + 0.5, y, augen, "auf" if HOPP <= f < FREUND else "zu", farben)
    schuessel(bild, True)
    # die Maus auf ihrem Hocker mit der Kelle
    bild.rechteck(HOCKER - 5, 9, 10, 1, (230, 120, 90))
    for x in (HOCKER - 4, HOCKER + 3):
        bild.rechteck(x, 10, 1, 4, (170, 80, 80))
    lacht = LACHT <= f < AUGEN or any(t + HEBT - 6 <= f < t + WEG_ + 2 for t in GIESST[:2])
    froh = f >= FREUND
    my = 8
    if AUGEN <= f < AUGEN + 12:                         # vor Schreck ein Luftsprung
        my = 8 - round(3 * math.sin(math.pi * (f - AUGEN) / 12))
    maus(bild, HOCKER, my - (huepft(f, 1, 8) if lacht or froh else 0), f, zu_=(lacht or froh) and (f // 7) % 2 == 0)
    if f < AUGEN:                                       # Pfote, Stiel und Kelle in Bauchhöhe
        giesst = [t for t in GIESST if t <= f < t + 12]
        neig = 1 if giesst else 0
        bild.rechteck(HOCKER + 2, 7, 2, 1, (185, 188, 210))
        bild.rechteck(HOCKER + 4, 7, 8, 1, METALL)
        bild.rechteck(HOCKER + 12, 6 + neig, 4, 1, WACHS if not giesst else METALL)
        bild.rechteck(HOCKER + 12, 7 + neig, 4, 1, METALL)
        if giesst:                                      # ein dicker goldener Strahl
            v = f - giesst[0]
            for k in range(12):
                q = v / 7 - k * 0.07
                if 0 <= q <= 1:
                    x, y = bogen(q, HOCKER + 16, 7, SX - 2, SPIEGEL, 0.6)
                    bild.rechteck(round(x), round(y), 1, 2, WACHS)
    else:                                               # die Kelle ist ihr heruntergefallen
        y = min(13, 7 + 0.12 * (f - AUGEN) ** 2)
        bild.rechteck(HOCKER + 5, round(y), 6, 1, METALL)
        bild.rechteck(HOCKER + 11, round(y) - 1, 2, 2, METALL)
    for t in GIESST:
        spritzer(bild, SX - 2, SPIEGEL - 1, f - t - 8, WASSER_H, 5, 1.3, 9)
    if AUGEN <= f < AUGEN + 26:
        ausruf(bild, 23, 0)
    if froh:
        herz(bild, 27, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
