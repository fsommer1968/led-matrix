"""Der Sägefisch sägt von unten einen Kreis um den schlafenden Pinguin, und der Eisbär daneben lacht sich schon ins Fäustchen. Da kracht es, doch nicht der Pinguin fällt ins Wasser, sondern das ganze Eis ringsum mitsamt dem Eisbären, und der Pinguin schnarcht oben weiter."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _figurinen import PINGU, PINGUF
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "saegefisch"
TITEL = "Der Sägefisch"
MODELL = "Opus 5.6"

HIMMEL = (96, 168, 240)
WASSER, WASSER_H, EIS, EIS_D = (14, 66, 168), (120, 200, 255), (250, 252, 255), (170, 214, 250)
FISCH = ["......gg......", "..g..gggg.....", "..gggggggggg..", "..ggggggggkgg.", "..ggwwwwwwwgg.", "..g...gg......"]
KOPF = ["...g...", "..ggg..", ".gkgkg.", ".ggggg.", "ggwwwgg"]
FF = {"g": (110, 225, 205), "w": (225, 255, 245), "k": (14, 20, 40)}
SAEGE, ZAHN = (210, 214, 236), (255, 190, 70)
EY = 8                                                  # Oberkante des Eises
PX, L, R = 21, 14, 28                                   # Pinguin; linker und rechter Schnitt
BX = 48                                                 # Eisbär
KOMMT, SAEGT1, SAEGT2, FERTIG, KRACHT, ENDE = 10, 40, 84, 122, 138, 252
BAER = [".bb......bb.", ".bbbbbbbbbb.", ".bbkbbbbkbb.", ".bbbbnnbbbb.", "..bbbnnbbb..", "..bbbbbbbb..", ".bbbbbbbbbb.", ".bb.bbbb.bb."]
BF = {"b": (255, 248, 226), "k": (20, 16, 40), "n": (60, 50, 80), "r": (230, 70, 90)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 10, HIMMEL)
        b.rechteck(0, 10, 64, 6, WASSER)
    leer.rechteck(0, EY, 64, 1, EIS)
    leer.rechteck(0, EY + 1, 64, 1, EIS_D)


def scholle(bild, x0, x1, y):
    bild.rechteck(x0, round(y), x1 - x0 + 1, 1, EIS)
    bild.rechteck(x0, round(y) + 1, x1 - x0 + 1, 1, EIS_D)


def schwimmt(bild, x, y, f, links=False):
    """Sägefisch von der Seite, die Säge liegt waagerecht vor ihm."""
    z = list(FISCH)
    if zu(f, 40, 12):
        z[3] = z[3].replace("k", "g")
    if (f // 5) % 2:
        z[1], z[5] = ".....gggg.....", ".g....gg......"
    mal(bild, x, y, z, FF, links)
    r = -1 if links else 1
    for k in range(8):
        sx = round(x) + r * 6 + r * k - (1 if links else 0)
        bild.setze(sx, round(y) - 2, SAEGE)
        if k % 2:
            bild.setze(sx, round(y) - 1, ZAHN)
            bild.setze(sx, round(y) - 3, ZAHN)


def saegt_(bild, x, y):
    """Sägefisch senkrecht: der Kopf schaut herauf, die Säge steckt im Eis; y = Zeile unter dem Kinn."""
    y = round(y)
    mal(bild, x + 0.5, y, KOPF, FF)
    for k in range(8):
        bild.setze(x, y - 5 - k, SAEGE)
        if k % 2 == 0:
            bild.setze(x - 1, y - 5 - k, ZAHN)
            bild.setze(x + 1, y - 5 - k, ZAHN)


def fisch(bild, f):
    if f < SAEGT1 - 10:
        schwimmt(bild, -14 + (L + 10) * weich(f, KOMMT, SAEGT1 - 14), 15 + 7 * weich(f, SAEGT1 - 16, SAEGT1 - 10), f)
    for x, a, b in ((L, SAEGT1, SAEGT2 - 14), (R, SAEGT2, FERTIG)):
        if a - 10 <= f < b + 8:
            y = 24 - 8 * weich(f, a - 10, a) + 9 * weich(f, b, b + 8)
            if a <= f < b:
                y += 1.6 * math.sin((f - a) * 0.8)
            saegt_(bild, x, y)
    if f > KRACHT + 44:                                 # er schaut noch einmal verdutzt vorbei
        schwimmt(bild, -14 + 22 * weich(f, KRACHT + 44, KRACHT + 74), 15, f)


def extra(bild, f, leer):
    sinkt = max(0, f - KRACHT)
    tief = min(9, 0.05 * sinkt * sinkt)
    if tief > 2:                                        # Wasserlinie, wo kein Eis mehr ist
        for x in range(64):
            if not L < x < R:
                bild.setze(x, 10 + (1 if (x + f // 5) % 8 < 4 else 0), WASSER_H)
    fisch(bild, f)
    # das Eis: links, in der Mitte die Scholle des Pinguins, rechts; dazwischen die Schnitte
    if tief < 8:
        scholle(bild, 0, L - 1, EY + tief)
        scholle(bild, R + 1, 63, EY + tief)
    scholle(bild, L + 1, R - 1, EY)
    if f < SAEGT1:
        scholle(bild, L, L, EY)
    if f < SAEGT2:
        scholle(bild, R, R, EY)
    for x, a, b in ((L, SAEGT1, SAEGT2 - 14), (R, SAEGT2, FERTIG)):
        if a <= f < b:                                  # Säge vor dem Eis und Eisspäne
            y = round(16 + 1.6 * math.sin((f - a) * 0.8))
            for k in range(8):
                yy = y - 5 - k
                bild.setze(x, yy, SAEGE)
                if yy < EY and k % 2 == 0:
                    bild.setze(x - 1, yy, ZAHN)
                    bild.setze(x + 1, yy, ZAHN)
            for k in range(4):
                u = (f + 3 * k) % 12
                bild.setze(x + (k - 1.5) * (1 + u * 0.35), EY - 1 - 4 * u / 6 * (2 - u / 6), EIS)
    # der Eisbär
    lacht = SAEGT1 + 8 < f < KRACHT
    z, x = list(BAER), BX
    if f < KRACHT + 13:
        y = EY - 1 + tief * 0.9
        if lacht:
            x += (f // 3) % 2
            if (f // 8) % 2:
                z[2] = ".bbbbbbbbbb."
            z[4] = "..bbrrrrbb.."
        elif f >= KRACHT:
            z[4] = "..bbbkkbbb.."
        elif zu(f, 40, 20):
            z[2] = ".bbbbbbbbbb."
        mal(bild, x, y, z, BF)
    else:                                               # nur noch der Kopf schaut aus dem Wasser
        if zu(f, 30, 12):
            z[2] = ".bbbbbbbbbb."
        mal(bild, BX, 11 + (f // 8) % 2, z[:5], BF)
        for k in range(2):
            u = (f + 8 * k) % 16
            if u < 8:
                bild.setze(BX - 7 + 13 * k, 7 + u // 2, WASSER)
    if KRACHT + 8 <= f < KRACHT + 26:                   # es platscht
        u = f - KRACHT - 8
        for k in range(-4, 5):
            bild.setze(BX + k * (2 + u * 0.12), 10 - max(0, (8 - abs(k)) * math.sin(math.pi * min(1, u / 16))), EIS)
    # der Pinguin schläft einfach weiter
    z = list(PINGU)
    z[2] = ".kwwwoo"
    atmet = 1 if (f // 18) % 2 else 0
    if atmet:
        z[3], z[4] = "kkwwwwk", "kwwwwwk"
    mal(bild, PX, EY - 1, z, PINGUF)
    schnarchen(bild, f, PX + 6, 3, (24, 34, 116))


bilder = gerafft(szene("kammer", [], [eff("ausruf", KRACHT, 14, 38, 1), eff("frage", KRACHT + 80, 22, 8, 2)], ende=ENDE, hinten=hinten, extra=extra), 236)
