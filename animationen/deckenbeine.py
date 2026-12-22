"""Es poltert auf dem Dach, und plötzlich ragen vier strampelnde Rentierbeine durch die Stubendecke. Das Kind zieht jedem Huf eine bunte Socke an, da verschwinden die Beine wieder, und durch die Löcher fallen vier Päckchen."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kind, paket
from _form import tannenbaum
from _stell import platzer

NAME = "deckenbeine"
TITEL = "Vier Beine in der Decke"
MODELL = "Opus 5.6"

WAND, DECKE, DECKE_D = (88, 46, 84), (196, 130, 70), (130, 78, 40)
FELL, FELL_D, HUF = (206, 138, 80), (160, 98, 52), (250, 230, 190)
BEINE = (8, 16, 27, 35)
SOCKEN = ((240, 50, 70), (60, 205, 100), (70, 150, 255), (255, 205, 50))
POLTERT, BRICHT, ERSTE, FERTIG, WEG, FALLEN, ENDE = 12, 32, 62, 146, 160, 186, 242
JE = 21                                                 # so lange dauert eine Socke


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (190, 110, 50))
        b.rechteck(0, 15, 64, 1, (110, 60, 26))
        b.rechteck(0, 0, 64, 1, DECKE)
        b.rechteck(0, 1, 64, 1, DECKE_D)
    tannenbaum(bild, 57, 4, 12)
    for n, (dx, y) in enumerate(((0, 7), (-3, 10), (3, 10), (-1, 12))):
        bild.rechteck(57 + dx, y, 2, 2 if n < 3 else 1, ((255, 90, 90), (255, 210, 70), (90, 190, 255), (255, 120, 200))[n])


def bein(bild, f, n):
    """Ein Rentierbein aus der Decke, erst strampelnd, dann mit Socke."""
    x = BEINE[n]
    runter = weich(f, BRICHT + 2 * n, BRICHT + 6 + 2 * n) * (1 - weich(f, WEG + 2 * n, WEG + 14 + 2 * n))
    lang = round(7 * runter)
    fertig = ERSTE + JE * n + 14
    dran = fertig - 12 <= f < fertig
    dx = 0 if dran else round(1.2 * math.sin(f * (0.5 if f < fertig or f > FERTIG else 0.12) + n * 2.2))
    if lang <= 0:
        return
    knie = max(0, lang - 5)
    bild.rechteck(x, 1, 3, 1 + knie, FELL)              # oben dick, unten schmal
    for k in range(5):
        y = lang + 1 - k
        if y > 1 + knie:
            bild.rechteck(x + (dx if k < 3 else dx // 2 if dx > 0 else -(-dx // 2)), y, 2, 1, FELL_D if k > 3 else FELL)
    if f < fertig:
        bild.rechteck(x + dx, lang, 2, 2, HUF)
    else:                                               # die Socke mit weißem Rand
        bild.rechteck(x + dx, lang - 2, 2, 1, (255, 255, 255))
        bild.rechteck(x + dx, lang - 1, 2, 3, SOCKEN[n])
        bild.rechteck(x + dx + 2, lang, 1, 2, SOCKEN[n])


def kindort(f):
    """Es steht rechts, geht von Huf zu Huf und wartet dann in der Mitte."""
    x = 46
    if f >= ERSTE - 12:
        ziele = [46] + [b + 5 for b in BEINE]
        for n in range(4):
            t = ERSTE + JE * n
            p = weich(f, t - (12 if n == 0 else 8), t)
            if p > 0:
                von = ziele[n] if n else 46
                x = von + (ziele[n + 1] - von) * p
        if f > FERTIG:
            x = ziele[4] + (47 - ziele[4]) * weich(f, FERTIG, FERTIG + 14)
    return x


def extra(bild, f, leer):
    if POLTERT <= f < BRICHT + 6 and (f // 3) % 2:      # die Decke bebt, Staub rieselt
        bild.rechteck(4, 1, 38, 1, DECKE)
        bild.rechteck(4, 2, 38, 1, DECKE_D)
    if f >= BRICHT:                                     # vier Löcher
        for x in BEINE:
            bild.rechteck(x - 1, 0, 5, 2, (18, 24, 80))
    for n in range(4):
        bein(bild, f, n)
        platzer(bild, f, BRICHT + 2 * n, BEINE[n] + 1, 3, DECKE, 5, 12)
        t = FALLEN + 6 * n                              # und nun die Päckchen
        if f >= t:
            u = f - t
            y = min(13, u * u * 0.09)
            if u > 12:
                y = 13 - max(0, round(2 * math.sin((u - 12) * math.pi / 8))) if u < 20 else 13
            paket(bild, BEINE[n] + 2, y, 5, 5, SOCKEN[n], (255, 255, 255) if n != 3 else (240, 50, 70))
    if POLTERT <= f < BRICHT or f > WEG + 16:           # Staub und Schnee
        for k in range(5):
            y = (f * 0.4 + 3 * k) % 12
            if f < BRICHT or k < 4:
                bild.setze((6 + 8 * k + round(y / 3)) if f < BRICHT else BEINE[k % 4] + 1 + round(math.sin(y)), 2 + y, (230, 200, 160) if f < BRICHT else (225, 235, 255))
    x = kindort(f)
    vorher = kindort(f - 1)
    laeuft = abs(x - vorher) > 0.05
    links = f < ERSTE + 1 or x < vorher - 0.05 or not laeuft
    if FERTIG < f < FERTIG + 14:
        links = False
    hoch = 0
    for n in range(4):                                  # ein Hüpfer je Socke
        t = ERSTE + JE * n
        if t + 2 <= f < t + 12:
            hoch = round(2 * math.sin(math.pi * (f - t - 2) / 10))
            bild.rechteck(BEINE[n] + 3, 9 - hoch, 2, 2, SOCKEN[n])
    if f > FALLEN + 16:
        hoch = huepft(f, 2)
    if BRICHT <= f < BRICHT + 8:
        hoch = 2
    kind(bild, x, 13 - hoch, f, links, laeuft, f > FALLEN + 24)


bilder = szene("kammer", [], [eff("ausruf", POLTERT + 4, 14, 46, 2), eff("frage", BRICHT + 10, 14, 46, 1), eff("herz", FALLEN + 34, 24, 41, 4)], ende=ENDE, hinten=hinten, extra=extra)
