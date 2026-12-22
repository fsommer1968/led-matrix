"""Die Maus klatscht in die Pfoten, und auf dem kleinen Tisch steht auf einmal ein Teller mit Keksen, dann eine Torte, da klatscht der gierige Kater und will immer noch mehr. Dem Tisch platzt der Kragen, und er läuft auf seinen vier Beinen davon, und oben zwischen den Leckereien sitzt die Maus und schmaust."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _requisiten import KAESE, KAESEF
from _stell import zimmer
from _truhe import kater, katersitzt

NAME = "tischlein"
TITEL = "Tischlein, renn davon!"
MODELL = "Opus 5.6"

WAND = (96, 40, 92)
HOLZ, HOLZ_D, TUCH, TUCH_D = (226, 150, 84), (150, 92, 60), (240, 246, 255), (240, 70, 90)
TX = 30
KLATSCH = (22, 52, 80, 94, 106)                         # Kekse, Torte, Käse, Pudding, noch eine Torte
ZITTERT, SPRUNG, LOS, RUNDE, ENDE = 118, 128, 138, 170, 254
TORTE = ["..r.r..", ".wwwww.", "wwwwwww", "ppppppp", "wwwwwww"]
TF = {"r": (235, 30, 60), "w": (255, 250, 240), "p": (255, 130, 170)}
PUDDING = [".cc.", "ccpc", "pppp", "pppp"]
PF = {"c": (150, 80, 50), "p": (255, 220, 110)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 84), (114, 68, 62), 14)


def tisch(b, x, y, f, rennt=False):
    x, y = round(x), round(y)
    b.rechteck(x - 11, y - 4, 23, 1, TUCH)
    for k in range(23):                                 # die Tischdecke mit Zacken
        b.setze(x - 11 + k, y - 3, TUCH_D if k % 4 < 2 else TUCH)
    s = (f // 3) % 2 if rennt else 0
    for k, dx in enumerate((-9, -5, 4, 8)):
        d = (1 if (k + s) % 2 else -1) if rennt else 0
        b.rechteck(x + dx, y - 2, 2, 1, HOLZ)
        b.rechteck(x + dx + d, y - 1, 2, 2 - (1 if rennt and (k + s) % 2 else 0), HOLZ_D if not rennt else HOLZ)


def leckereien(b, f, x, y, n):
    """n Gänge stehen schon auf dem Tisch (Tischplatte auf Zeile y)."""
    x, y = round(x), round(y)
    if n >= 1:
        for dx, dy in ((-10, 0), (-7, 0), (-9, -2)):
            b.rechteck(x + dx, y - 1 + dy, 3, 2, (250, 190, 90))
            b.setze(x + dx + 1, y - 1 + dy, (150, 80, 50))
    if n >= 2:
        mal(b, x + 0.5, y, TORTE, TF)
    if n >= 3:
        mal(b, x + 8, y, KAESE, KAESEF)
    if n >= 4:
        mal(b, x + 1, y - 4, PUDDING, PF)
    if n >= 5:
        b.rechteck(x + 7, y - 6, 3, 2, (240, 50, 60))     # ein Apfel
        b.setze(x + 7, y - 6, (255, 170, 160))
        b.setze(x + 8, y - 7, (110, 220, 110))


def extra(bild, f, leer):
    n = sum(f >= t + 6 for t in KLATSCH)
    zittert = ZITTERT <= f < LOS
    if f < LOS:
        x = TX + ((f // 2) % 2 if zittert else 0)
        tisch(bild, x, 13, f)
        leckereien(bild, f, x, 8, n)
        if zittert:
            bild.setze(TX - 13, 5, (255, 90, 90))
            bild.setze(TX + 14, 5, (255, 90, 90))
            ausruf(bild, TX - 14, 0)
    for k, t in enumerate(KLATSCH):
        if t + 6 <= f < t + 16:
            funkeln(bild, f, TX + (-8, 0, 8, 1, 8)[k], (7, 6, 6, 3, 3)[k])
    # der Kater klatscht immer gieriger
    if f < LOS:
        gierig = f >= KLATSCH[2] - 6
        katersitzt(bild, 54, 13 - (huepft(f, 1, 5) if gierig and f < ZITTERT else 0), f, augen="weit" if gierig or KLATSCH[0] + 8 <= f < KLATSCH[0] + 20 else "links", maul="zunge" if KLATSCH[1] + 10 < f < ZITTERT else "zu")
        for t in KLATSCH[2:]:
            if t <= f < t + 8:
                bild.rechteck(48, 8 - (f - t) // 3, 2, 2, (255, 245, 230))
                bild.rechteck(46, 5, 1, 1, (255, 240, 150))
                bild.rechteck(45, 8, 1, 1, (255, 240, 150))
    # die Maus
    if f < SPRUNG:
        k = next((t for t in KLATSCH[:2] if t <= f < t + 8), None)
        maus(bild, 10, 13 - (huepft(f, 2, 8) if k else 0), f)
        if k:                                           # klatsch!
            for dx, dy in ((14, 8), (15, 10), (14, 12)):
                bild.setze(dx, dy, (255, 240, 150))
    elif f < LOS:
        px, py = bogen((f - SPRUNG) / (LOS - SPRUNG), 10, 13, TX - 5, 8, 2)
        maus(bild, px, py, f)
    # der Tisch läuft davon, der Kater hinterher
    if f >= LOS:
        if f < RUNDE:
            x = TX + 46 * ((f - LOS) / (RUNDE - LOS)) ** 1.3
        else:
            x = -14 + 54 * weich(f, RUNDE - 2, RUNDE + 38)
        h = (f // 3) % 2
        tisch(bild, x, 13 - h, f, rennt=True)
        leckereien(bild, f, x, 8 - h, 5)
        maus(bild, x - 5, 8 - h, f)
        if f < LOS + 8:                                 # vor Schreck springt er hoch
            katersitzt(bild, 54, 13 - huepft(f - LOS, 3, 8), f, augen="weit")
        elif f < RUNDE:
            kater(bild, 56 + 24 * weich(f, LOS + 8, RUNDE), 13 - (f // 4) % 2, f, geht=True, augen="weit")
        if f >= RUNDE + 14:                             # er keucht hinterher
            cx = -12 + 24 * weich(f, RUNDE + 14, RUNDE + 50)
            kater(bild, cx, 13 - (f // 4) % 2, f, geht=True, maul="zunge")
        if f > RUNDE + 30:
            herzen(bild, f, RUNDE + 30, ((round(x) + 15, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
