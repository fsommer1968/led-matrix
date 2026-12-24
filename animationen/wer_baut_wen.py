"""Der kleine Bär baut einen Schneemann und geht müde nach Hause. In der Nacht wacht der Schneemann auf, rollt selbst eine Kugel und noch eine und baut den kleinen Bären aus Schnee, mit zwei runden Ohren. Am Morgen steht der Bär verdutzt vor sich selbst, und der Schneemann zwinkert uns zu."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import mal
from _gestalten import huepft
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _sammelsurium import BAERCHEN, baerchen
from _setzkasten import herzchen
from _wunderkammer import schaubaer

NAME = "wer_baut_wen"
TITEL = "Wer baut hier wen?"
MODELL = "Opus 5.6"

TAG, ABEND, NACHT = (92, 160, 232), (120, 84, 160), (14, 22, 84)
SCHNEE, SCHATTEN = (238, 242, 255), (150, 168, 226)
MANN = ["...hhhhh...", "...hhhhh...", "..hhhhhhh..", "..wwwwwww..", "..wkwwwkw..", "..wwwoooo..", "..wmwwwmw..", "..wwmmmww..", "..rrrrrrr..", ".wwwwwwwww.", "wwwwwkwwwww", "wwwwwwwwwww", "wwwwwkwwwww", ".wwwwwwwww."]
MANNF = {"h": (90, 60, 170), "w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 130, 30), "m": (110, 70, 130), "r": (235, 45, 65)}
SCHNEEBAER = {"b": (255, 255, 255), "o": (214, 224, 250), "n": (226, 232, 252), "k": (24, 18, 50)}
MX, BX = 47, 24                                         # Schneemann und Platz des Schneebären
HUT, GEHT, WEG, NACHTS, WACH, ROLLT, EINS, ZWEI, KOPF, OHREN, STEHT, MORGEN, KOMMT, STAUNT, ZWINKERT, ENDE = 14, 34, 62, 72, 80, 92, 116, 122, 142, 150, 160, 176, 186, 206, 226, 272


def hinten(bild, f, leer):
    nachts = weich(f, WEG - 14, NACHTS) * (1 - weich(f, STEHT + 4, MORGEN + 8))
    c = himmelsfarbe((TAG, ABEND, NACHT), nachts)
    for b, h in ((bild, c), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if nachts > 0.8:
        for x, y in ((4, 3), (14, 1), (33, 2), (59, 4)):
            bild.setze(x, y, (200, 210, 255))
        scheibe(bild, 57, 3, 2.3, (255, 238, 176))


def extra(bild, f, leer):
    # der Schneemann: tagsüber steif, nachts lebendig
    wach = WACH <= f < STEHT + 6
    z = list(MANN)
    zwinkert = ZWINKERT <= f < ZWINKERT + 14 or ZWINKERT + 28 <= f < ZWINKERT + 38
    if zwinkert:
        z[4] = "..wwwwwkw.."
    elif not wach and f >= WEG or wach and f % 40 < 3 or WEG - 20 <= f < WACH:
        z[4] = "..wkwwwkw.." if not (NACHTS - 8 <= f < WACH) else "..wwwwwww.."
    x = wegpunkt(f, ((WACH + 4, MX), (ROLLT, MX - 2), (EINS, 38), (EINS + 6, 44), (KOPF, 38), (OHREN + 6, 37), (STEHT, MX)))
    if wach and abs(x - wegpunkt(f - 1, ((WACH + 4, MX), (ROLLT, MX - 2), (EINS, 38), (EINS + 6, 44), (KOPF, 38), (OHREN + 6, 37), (STEHT, MX)))) > 0.05:
        x += (f // 4) % 2                               # er schaukelt beim Gehen
    if f < HUT + 8:                                     # der Bär setzt ihm noch den Hut auf
        unten = z[3:]
        mal(bild, x, 13, unten, MANNF, True)
        q = min(1, max(0, (f - HUT) / 8))
        mal(bild, x - 9 * (1 - q), 2 + 3 * (1 - q) - 2 * math.sin(math.pi * q), z[:3], MANNF)
    else:
        mal(bild, x, 13, z, MANNF, True)
    # nachts rollt er zwei Kugeln
    if ROLLT <= f < OHREN:
        q = min(1, (f - ROLLT) / (EINS - ROLLT))
        r = (1.3, 2.3, 3.3)[min(2, int(q * 3))]
        kx = round(36 + (BX - 36) * q)
        scheibe(bild, kx, 13 - round(r), r, (255, 255, 255))
        if f < EINS:                                    # ein Schatten läuft mit, so sieht man sie rollen
            bild.setze(kx + (r - 0.8) * math.cos(-f * 0.4), 13 - round(r) + (r - 0.8) * math.sin(-f * 0.4), (170, 186, 236))
    if ZWEI <= f < OHREN:                               # die zweite kommt obendrauf
        q = min(1, (f - ZWEI) / (KOPF - ZWEI))
        r = 1.3 if q < 0.3 else 2.3
        if q < 0.55:
            kx, ky = 35 - 6 * q / 0.55, 13 - round(r)
        else:
            v = (q - 0.55) / 0.45
            kx, ky = 29 - 5 * v * v, 11 - 6 * min(1, v * 1.5)
        scheibe(bild, round(kx), round(ky), r, (255, 255, 255))
    if f >= OHREN:                                      # und fertig ist der Bär aus Schnee
        if f < OHREN + 8 and (f // 2) % 2:
            for dx, dy in ((-6, 6), (6, 6), (-6, 11), (6, 11), (0, 4)):
                bild.setze(BX + dx, dy, (200, 220, 255))
        mal(bild, BX + 0.5, 13, BAERCHEN, SCHNEEBAER)
    # der kleine Bär
    if f < WEG + 4:
        bx = wegpunkt(f, ((HUT + 8, 36), (GEHT, 36), (WEG, -8)))
        hop = 2 if HUT <= f < HUT + 6 else (f // 4) % 2 if f > GEHT else 0
        baerchen(bild, bx, 13 - hop, f, zu_=GEHT - 8 <= f < GEHT + 6)
    elif f >= KOMMT:
        bx = wegpunkt(f, ((KOMMT, -6), (STAUNT, 10)))
        geht = f < STAUNT
        schaubaer(bild, bx, 13 - ((f // 4) % 2 if geht else huepft(f, 2, 10) if f >= ZWINKERT + 14 else 0), f, blick=1, staunt=STAUNT <= f < ZWINKERT)
    if STAUNT <= f < STAUNT + 18:
        ausruf(bild, 10, 0)
    if f >= ZWINKERT + 16:
        herzchen(bild, 17, 1 + (f // 10) % 2, farbe=(230, 30, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
