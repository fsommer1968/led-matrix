"""Der Bär steckt den Kopf so tief in den Honigtopf, dass nur noch die Beine herausschauen, und dann sitzt der Topf fest wie ein Hut. Die Maus klopft mit der Zuckerstange dagegen, da klingt er wie eine Glocke, und alle Mäuse tanzen dazu, bis der Topf in zwei Hälften springt und der Honig für alle da ist."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, frage
from _buehne import huepft, weich
from _flohmarkt import schallwelle, zuckerstab
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _werkbank import gedreht

NAME = "honigglocke"
TITEL = "Der Honigtopf als Glocke"
MODELL = "Opus 5.6"

WAND = (52, 46, 128)
TOPF = ["...tttttt...", "..thhttttt..", ".thhtttttdt.", ".thttttttdt.", ".tttttttttt.", ".ttttttttdt.", "rrrrrrrrrrrr", ".y.yy..y.yy."]
UNTEN = [".bbbbbbbbbb.", "bbbboooobbbb", "bbboooooobbb", ".bbboooobbb.", ".bbb....bbb."]
TF = {**BAERF, "t": (70, 160, 255), "h": (190, 226, 255), "d": (40, 110, 210), "r": (240, 246, 255), "y": (255, 200, 40)}
SCHALE = ["ryyyyyyr", ".thttdt.", "..tttt.."]
CX = 32
TAUCHT, BEINE, DREHT, STEHT, KOMMT = 26, 34, 62, 76, 92
SCHLAEGE = (116, 130, 144, 156, 164, 172, 180)
SPRINGT, LECKT, ENDE = 188, 204, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (176, 104, 60), (104, 60, 50))


def extra(bild, f, leer):
    if f < DREHT:
        # der Bär hinter dem Topf: erst schleckt er, dann taucht er hinein
        if f < BEINE:
            tief = round(8 * weich(f, TAUCHT, BEINE)) + ((f // 5) % 2 if 8 < f < TAUCHT else 0)
            z = list(BAER[:7])
            z[5] = ".bbbzzbbb." if (f // 5) % 2 else ".bbbnnbbb."
            if zu(f, 40, 6):
                z[2] = "bbbbbbbbbb"
            mal(bild, CX, 7 + tief, z, {**BAERF, "z": (255, 100, 130)})
        else:
            hoch = weich(f, BEINE, BEINE + 6)
            z = list(reversed(UNTEN))
            if (f // 3) % 2:
                z[0], z[1] = "bbb.....bbb.", ".bbb...bbb.."
            mal(bild, CX, 5 + round(5 * (1 - hoch)), z, TF)
        bild.rechteck(CX - 6, 6, 12, 8, WAND)
        mal(bild, CX, 13, list(reversed(TOPF)), TF)
    elif f < STEHT:                                     # der Topf kippt herum, jetzt steht der Bär
        q = weich(f, DREHT, STEHT)
        gedreht(bild, CX - 0.5, 7.5 - 1.5 * math.sin(math.pi * q), TOPF + UNTEN, TF, math.pi * (1 - q))
    elif f < SPRINGT:
        dx = round(3 * math.sin((f - STEHT) * 0.35)) if f < KOMMT + 8 else 0
        for t in SCHLAEGE:
            if t <= f < t + 6:
                dx = (1, 1, -1, -1, 1, 0)[f - t]
        mal(bild, CX, 13, UNTEN, TF)
        mal(bild, CX + dx, 8, TOPF, TF)
        if STEHT + 4 <= f < KOMMT + 10:
            frage(bild, 44, 2, (255, 230, 100))
        r = (f - SCHLAEGE[3]) // 4                      # der Sprung im Topf wird länger
        for k in range(max(0, min(7, r))):
            bild.setze(CX + dx + (0, -1, 0, 1, 0, -1, 0)[k], 1 + k, (20, 24, 80))
        for t in SCHLAEGE:
            schallwelle(bild, f - t, 35, 4, r0=5, n=1)
    else:
        u = f - SPRINGT
        z = list(BAER)
        if f >= LECKT:
            z[5] = ".bbbzzbbb." if (f // 5) % 2 else ".bbbkkbbb."
            if (f // 12) % 2:
                z[2] = "bbnbbbbnbb"
        else:
            z[2], z[5] = "bbkbbbbkbb", ".bbbkkbbb."
        z[0], z[1] = ".by....yb.", "bbyyybyybb"         # Honig im Fell
        mal(bild, CX, 13, z, {**BAERF, "z": (255, 100, 130), "y": (255, 200, 40)})
        for s in (-1, 1):
            if u < 9:                                   # die beiden Hälften fallen zur Seite
                teil = [r[:6] if s < 0 else r[6:] for r in TOPF[:7]]
                mal(bild, CX + s * (3 + 1.3 * u), min(13, 8 + 0.08 * u * u), teil, TF)
            else:
                mal(bild, CX + s * 13, 13, SCHALE, TF)
    # die Maus klopft
    if f >= KOMMT:
        mx = 20 - 26 * (1 - weich(f, KOMMT, KOMMT + 16)) - 9 * weich(f, SPRINGT, SPRINGT + 10)
        if f < SPRINGT:
            schlag = any(-1 <= f - t < 3 for t in SCHLAEGE)
            zuckerstab(bild, mx + 3, 11, mx + (5 if schlag else 3), 5 if schlag else 4)
        leckt = f >= LECKT + 6
        maus(bild, mx, 13 - ((f // 4) % 2 if KOMMT <= f < KOMMT + 16 else (f // 5) % 2 if leckt else 0), f, zu_=leckt and (f // 10) % 2 == 0)
    # die anderen tanzen dazu
    for k, x in enumerate((52, 60)):
        if f >= SCHLAEGE[0] + 2:
            q = weich(f, SCHLAEGE[0] + 2 + 5 * k, SCHLAEGE[0] + 18 + 5 * k)
            tanzt = f < SPRINGT
            maus(bild, x + 18 * (1 - q), 13 - huepft(f + 5 * k, 2 if tanzt else 1, 7), f, links=True, versatz=7 * k + 5, zu_=not tanzt and (f // 9 + k) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
