"""Der Weihnachtsschlitten saust viel zu schnell am Blitzer vorbei, es blitzt, und auf dem Foto streckt das erschrockene Rentier die Zunge heraus. Beim nächsten Mal schleichen sie so brav vorbei, dass sogar eine Schnecke sie überholt, da blitzt es wieder, und auf dem Foto strahlt stolz die Schnecke."""
from szene import szene
from _buehne import draussen, weich
from _form import mal
from _raffen import gerafft
from _schelme import fahrtwind, schnecke

NAME = "geblitzt"
TITEL = "Der Weihnachtsmann wird geblitzt"
MODELL = "Opus 5.6"

HIMMEL = (26, 52, 150)
# Rentier vor dem Schlitten, beides schaut nach rechts, 23 breit und 8 hoch
GESPANN = ["...ww.............g.g.g", "..rrr..............ggg.", ".rrrr...p..........bbb.", ".wwwww.ppp........bkbb.", ".hhkhh.ppp.y.....bbbbbn", ".wwwwwrrrr..lllbbbbb...", "yrrrrrrrrry....bbbbb...", ".yyyyyyyyy.....b.b.b..."]
GESPANN2 = GESPANN[:-1] + [".yyyyyyyyy......b.b.b.."]
GF = {"w": (255, 255, 255), "r": (235, 40, 56), "h": (245, 200, 165), "k": (24, 14, 34), "p": (90, 200, 255), "y": (255, 205, 60), "g": (244, 220, 160), "b": (210, 136, 72), "n": (255, 70, 70), "l": (255, 170, 190)}
RAHMEN, PAPIER = (255, 255, 255), (120, 190, 250)
# Rentierkopf von vorn auf dem Foto, 15 breit und 11 hoch: riesige Augen, Zunge heraus
KOPF = ["g.g.......g.g", "gggg.....gggg", "..gg.....gg..", ".bbbbbbbbbbb.", "bbwwwbbbwwwbb", ".bwkwbbbwkwb.", ".bwwwbnbwwwb.", "..bbbnnnbbb..", "...mmmmmmm...", "....mzzzm....", ".....zzz.....", ".....zz......"]
KF = {**GF, "m": (244, 208, 160), "z": (255, 90, 130), "n": (255, 60, 60)}
SKOPF = ["..k.....k..", "..f.....f..", "..f.....f..", ".fffffffff.", "ffkfffffkff", "ffffffffff.", "frfkkkkkfrf", ".ffkwwwkff.", "..fffffff.."]
SF = {"f": (250, 220, 160), "k": (40, 22, 60), "r": (255, 140, 120), "w": (255, 255, 255)}
BX = 56                                                 # der Blitzer
RAST, BLITZ1, FOTO1, FOTO1_WEG, LANGSAM, SCHN, BLITZ2, FOTO2, ENDE = 14, 32, 36, 90, 96, 126, 194, 198, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(BX + 1, 9, 2, 5, (120, 130, 160))    # Pfosten und Kasten, die Linse schaut nach links
        b.rechteck(BX - 1, 4, 7, 5, (190, 200, 220))
        b.rechteck(BX - 1, 5, 3, 3, (30, 30, 60))
        b.setze(BX, 6, (120, 220, 255))
        b.setze(BX + 4, 5, (255, 60, 60))


def gespann(b, x, y, f, schleicht=False):
    z = list(GESPANN2 if (f // (9 if schleicht else 3)) % 2 else GESPANN)
    if schleicht and (f // 26) % 2:                     # es schielt zum Blitzer
        z[3] = ".wwwww.ppp........bbkb."
    mal(b, x, y, z, GF)


def foto(b, u, weg, was):
    """Das Foto fällt von oben ins Bild, 23 breit und 16 hoch."""
    y = round(-17 + 17 * min(1, u / 7)) if weg > 6 else round(17 * (1 - weg / 6))
    x = 14
    b.rechteck(x, y, 25, 16, RAHMEN)
    b.rechteck(x + 1, y + 1, 23, 13, PAPIER)
    if was == "rentier":
        z = list(KOPF)
        mal(b, x + 12.5, y + 13, z, KF)
    else:
        b.kreis(x + 5, y + 7, 4, (255, 120, 60))        # Schneckenhaus hinter dem Kopf
        b.kreis(x + 5, y + 7, 2, (255, 210, 120))
        mal(b, x + 14.5, y + 13, SKOPF, SF)


def extra(bild, f, leer):
    if RAST <= f < RAST + 32:                           # viel zu schnell
        x = -12 + 4.0 * (f - RAST)
        gespann(bild, x, 11, f)
        fahrtwind(bild, f, x - 12, 5)
    if LANGSAM <= f:
        x = -12 + 34 * weich(f, LANGSAM, SCHN + 20) + 0.04 * max(0, f - SCHN)
        gespann(bild, x, 7, f, True)
        if f >= SCHN:                                   # und unten zieht die Schnecke vorbei
            p = (f - SCHN) / (BLITZ2 - SCHN)
            sx = -7 + 50 * p if p < 1 else 43
            schnecke(bild, sx, 13, f)
            if p < 1:
                for k in range(2):
                    bild.rechteck(round(sx) - 9 - (f + 4 * k) % 5, 10 + 2 * k, 2, 1, (220, 235, 255))
    for t in (BLITZ1, BLITZ2):                          # Blitz!
        if t <= f < t + 4:
            bild.rechteck(0, 0, 64, 16, (255, 255, 255) if f < t + 2 else (200, 220, 255))
        elif t + 4 <= f < t + 40 and (f // 4) % 2:
            bild.setze(BX, 6, (255, 255, 255))
    if FOTO1 <= f < FOTO1_WEG:
        foto(bild, f - FOTO1, FOTO1_WEG - f, "rentier")
    if f >= FOTO2:
        foto(bild, f - FOTO2, 99, "schnecke")


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
