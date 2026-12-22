"""Aus dem Eiswasser schauen drei Paar orange Pinguinfüße heraus und tanzen genau im Takt Wasserballett, die Robbe klatscht, da taucht daneben ein viertes Paar auf, riesengroß und in Ringelsocken. Es strampelt ganz durcheinander, und als alle auftauchen, ist es der Bär mit einer Badekappe."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, weich
from _form import mal
from _manege import herzen, note
from _raffen import gerafft
from _stell import zu

NAME = "beinballett"
TITEL = "Wasserballett mit Ringelsocken"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WELLE, TIEF, EIS, EIS_D = (110, 176, 240), (24, 92, 206), (120, 190, 250), (14, 66, 170), (246, 250, 255), (186, 210, 246)
WZ = 11                                                 # Wasserlinie
FUSS, BEIN = (255, 150, 30), (52, 62, 122)
PAARE = (21, 31, 41)
BX = 54
ROBBE = ["...ggg....", "..ggggg...", "..gkggkn..", "..gmmmgn..", ".gggmgg...", ".ggggggg..", "gggggggg..", "gggggggggg"]
RF = {"g": (150, 160, 200), "k": (20, 16, 40), "m": (225, 230, 248), "n": (40, 30, 60)}
PKOPF = [".kkkk.", "kkkkkk", "kwkkwk", "kwoowk", "kwwwwk"]
# kopfüber: Bauch an der Wasserlinie, darüber die orangen Beine in sechs Haltungen
LEIB = ["..wwww..", ".kwwwwk."]
HALTUNGEN = (["ooo..ooo", "..o..o..", "..o..o..", "..o..o.."], ["oo....oo", ".o....o.", ".o....o.", "..o..o.."], ["ooo..ooo", "..o..o..", "..o..o..", "..o..o.."],
             ["oo.oo...", ".o..o...", ".o..o...", "..o..o.."], ["...oo.oo", "...o..o.", "...o..o.", "..o..o.."], [".....ooo", ".....o..", "ooo..o..", "..o..o.."])
STRUMPF = ["rrrr.", "wwwww", "..rrr", "..www", "..rrr", "..www", "..rrr", "..bbb"]
KAPPE = [".cccc.", "cccccc"]
FARBEN = ((255, 90, 150), (255, 215, 70), (120, 235, 140))
KOMMT, TANZT, STOPP, AUF, ENDE = 92, 108, 164, 180, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, WZ, HIMMEL)
        b.rechteck(0, WZ, 64, 1, WELLE)
        b.rechteck(0, WZ + 1, 64, 3, WASSER)
        b.rechteck(0, 14, 64, 2, TIEF)
        b.rechteck(0, WZ - 1, 15, 3, EIS)               # die Scholle der Robbe
        b.rechteck(1, WZ + 2, 13, 1, EIS_D)
        b.rechteck(34, 1, 8, 1, (220, 238, 255))


def baerenbein(b, x, s, neigung, lang):
    """Ein dickes Bärenbein in der Ringelsocke, kopfüber; s = -1 links, 1 rechts; oben geneigt."""
    farben = {"r": (240, 60, 80), "w": (255, 250, 240), "b": BAERF["b"]}
    for k, z in enumerate(STRUMPF[:lang]):
        y = WZ - lang + k
        d = round(neigung * (len(STRUMPF) - 1 - k) / 7)
        for q, c in enumerate(z):
            if c != ".":
                b.setze(x + s * (5 - q) + d, y, farben[c])


def extra(bild, f, leer):
    # die Robbe
    klatscht = f < KOMMT or f > AUF + 6
    z = list(ROBBE)
    if zu(f, 46, 10) or klatscht and (f // 11) % 2:
        z[2] = "..gggggn.."
    mal(bild, 6, WZ - 2, z, RF)
    if klatscht:
        s = (f // 4) % 2
        bild.rechteck(8, 6 - s, 3 - s, 1, RF["g"])
        bild.rechteck(8, 7, 3 - s, 1, RF["g"])
        if s:
            bild.setze(13, 4, (255, 240, 120))
            bild.setze(13, 7, (255, 240, 120))
    elif f < KOMMT + 18:
        ausruf(bild, 12, 1, (230, 30, 80))
    # die drei Paar Pinguinfüße
    runter = weich(f, STOPP, STOPP + 8)
    rauf = weich(f, 8, 16)
    if 7 < f < STOPP + 8:
        lang = round(6 * rauf * (1 - runter))
        hoch = 1 if lang == 6 and (f // 7) % 2 else 0   # alle drei wippen genau im Takt
        z = HALTUNGEN[(f // 14) % 6 if lang == 6 else 0] + LEIB
        if lang > 0:
            for x in PAARE:
                mal(bild, x, WZ - 1 - hoch, z[:lang], {"k": BEIN, "w": (255, 255, 255), "o": FUSS})
                if hoch:
                    bild.rechteck(x - 3, WZ - 1, 6, 1, (255, 255, 255))
    # das vierte Paar: riesengroß und ganz aus dem Takt
    if KOMMT <= f < STOPP + 8:
        lang = round(8 * weich(f, KOMMT, KOMMT + 10) * (1 - runter))
        if lang > 1:
            a = round(2.4 * math.sin(f * 0.5)) if f > TANZT else 0
            c = round(2.4 * math.sin(f * 0.37 + 2)) if f > TANZT else 0
            baerenbein(bild, BX - 1, -1, a if lang > 6 else 0, lang)
            baerenbein(bild, BX, 1, c if lang > 6 else 0, lang)
            for k in range(4):                          # es spritzt
                if (f // 2 + k) % 3 == 0:
                    bild.setze(BX - 7 + 5 * k, WZ - 2 - (f // 2 + k) % 3, (255, 255, 255))
    # alle tauchen auf
    if f >= AUF - 4:
        p = weich(f, AUF - 4, AUF + 6)
        froh = f > AUF + 14
        for k, x in enumerate(PAARE):
            h = huepft(f + 6 * k, 1, 8) if froh else 0
            y = WZ + 4 - round(5 * p) - h
            zz = list(PKOPF)
            if zu(f, 44, 8 + 6 * k) or froh and (f // 9 + k) % 2:
                zz[2] = "kkkkkk"
            mal(bild, x, y, zz, {"k": BEIN, "w": (255, 255, 255), "o": FUSS})
            mal(bild, x, y - 3, KAPPE, {"c": FARBEN[k]})
        zz = list(BAER[:7])
        if froh:
            zz[5] = ".bbbkkbbb."
        if zu(f, 50, 16) or froh and (f // 9) % 2:
            zz[2] = "bbnbbbbnbb"
        y = WZ + 8 - round(8 * p) - (huepft(f + 3, 1, 8) if froh else 0)
        mal(bild, BX, y, zz, BAERF)
        bild.rechteck(BX - 4, y - 7, 8, 3, (240, 60, 80))  # die Badekappe
        bild.rechteck(BX - 3, y - 8, 6, 1, (240, 60, 80))
        for dx in (-3, 0, 3):
            bild.setze(BX + dx - (dx > 0), y - 6, (255, 255, 255))
        bild.rechteck(15, WZ, 49, 1, WELLE)
        bild.rechteck(15, WZ + 1, 49, 3, WASSER)
        bild.rechteck(15, 14, 49, 2, TIEF)
        if AUF <= f < AUF + 12:
            ausruf(bild, 12, 1, (230, 30, 80))
        if froh:
            herzen(bild, f, AUF + 16, ((14, 3), (45, 3)), farbe=(230, 30, 90))
    elif f < STOPP:                                     # Musik
        for k in range(2):
            u = (f + 20 * k) % 40
            if u < 30:
                if k == 0 or f < KOMMT - 6:
                    note(bild, 13 + 34 * k + (u // 8) % 2, 3 - u // 10, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
