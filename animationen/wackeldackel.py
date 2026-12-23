"""Der Kater fragt den Wackeldackel, ob er einen Keks nehmen darf, und der nickt, denn er nickt immer, und beim zweiten und dritten nickt er auch. Da kommt der Weihnachtsmann, sieht den leeren Teller und fragt den Wackeldackel, ob das der Kater war, und der nickt, und der Kater hält ihm schnell den Kopf fest, doch da wackelt das Hinterteil."""
from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer, zu
from _truhe import katersitzt
from _wunderkiste import KEKSF

NAME = "wackeldackel"
TITEL = "Der Wackeldackel sagt immer Ja"
MODELL = "Opus 5.6"

WAND = (58, 60, 150)
LEIB = ["d..........", "ddddddddddr", "ddddddddddr", "dddddddddd.", ".hh.....hh."]
KOPF = [".ddddd..", "bbdkddd.", "bbdddddn", "bbddddd.", "bb......"]
DF = {"d": (226, 140, 70), "h": (250, 190, 120), "b": (150, 74, 50), "k": (20, 14, 34), "n": (40, 26, 50), "r": (255, 60, 80)}
KEKS = [".kk.", "kckk", "kkck", ".kk."]
ORTE = ((44, 9), (48, 9), (46, 5))                      # drei Kekse auf dem Teller
NIMMT = (34, 66, 94)
KOMMT, SIEHT, FRAGT, ENTDECKT, HAELT, ENDE = 114, 134, 146, 168, 184, 256
KX = 31


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 130, 84), (130, 84, 60))


def keks(b, x, y):
    mal(b, x, y, KEKS, KEKSF)


def extra(bild, f, leer):
    # Tisch mit Teller
    bild.rechteck(40, 11, 13, 1, (236, 150, 96))
    bild.rechteck(41, 12, 1, 2, (180, 104, 70))
    bild.rechteck(51, 12, 1, 2, (180, 104, 70))
    bild.rechteck(42, 10, 9, 1, (255, 255, 255))
    for n, (x, y) in enumerate(ORTE):
        t = NIMMT[2 - n]
        if f < t:
            keks(bild, x, y)
        elif f < t + 10:
            px, py = bogen((f - t) / 10, x, y, KX + 1, 9, 2)
            keks(bild, px, py)
    # der Wackeldackel auf seinem Kissen
    bild.rechteck(3, 12, 17, 2, (240, 70, 110))
    bild.rechteck(4, 11, 15, 1, (255, 130, 160))
    gehalten = f >= HAELT
    hinten_hoch = (f // 3) % 2 if gehalten else 0
    z = list(LEIB)
    x0, y0 = 5, 6
    for dy, r in enumerate(z):
        for dx, c in enumerate(r):
            if c != ".":
                q = hinten_hoch if dx < 6 and dy < 4 else 0
                bild.setze(x0 + dx, y0 + dy - q + 1, DF[c])
    # der Kopf nickt: ruhig, auf eine Frage hin kräftig
    fragen = [(t - 22, t - 2) for t in NIMMT] + [(FRAGT + 4, HAELT - 4)]
    stark = any(a + 6 <= f < b + 2 for a, b in fragen)
    takt = 3 if FRAGT <= f < HAELT else 4
    if gehalten:
        nick = 0
    elif stark:
        nick = (0, 1, 2, 1)[(f // takt) % 4]
    else:
        nick = (0, 0, 1, 1)[(f // 6) % 4]
    for dy, r in enumerate(KOPF):
        for dx, c in enumerate(r):
            if c != ".":
                if c == "k" and zu(f, 60, 20):
                    c = "d"
                bild.setze(13 + dx, 2 + dy + nick + (1 if gehalten else 0), DF[c])
    # der Kater
    kx, ky = KX, 13
    if f >= HAELT - 8:
        kx = KX - 4 * weich(f, HAELT - 8, HAELT)
    fragt = any(a <= f < b for a, b in fragen[:3])
    kaut = any(t + 8 <= f < t + 24 for t in NIMMT)
    schuldig = f >= SIEHT
    augen = "links" if fragt or HAELT - 8 <= f < HAELT + 20 else "weit" if SIEHT <= f < HAELT - 8 else "zu" if kaut and (f // 8) % 3 == 0 else "auf"
    maul = "auf" if any(t + 4 <= f < t + 9 for t in NIMMT) or kaut and (f // 4) % 2 else "zu"
    katersitzt(bild, kx, ky, f, augen=augen, maul=maul)
    if f >= HAELT:                                      # er hält ihm den Kopf fest
        bild.rechteck(round(kx) - 5, 8, 2, 2, (255, 140, 40))
        bild.rechteck(round(kx) - 8, 6, 4, 2, (255, 140, 40))
        bild.rechteck(round(kx) - 8, 7, 2, 1, (255, 245, 230))
    for a, b in fragen[:3]:
        if a <= f < b:
            frage(bild, 23, 1, (255, 230, 90))
    if schuldig and f < HAELT:
        tropfen(bild, f, KX + 6, 2)
    # der Weihnachtsmann
    if f >= KOMMT:
        sx = 70 - 12 * weich(f, KOMMT, SIEHT)
        lacht = f > HAELT + 18
        santa(bild, sx, 13 - (huepft(f, 1, 7) if lacht else 0), f, links=True, geht=f < SIEHT, froh=lacht)
        if FRAGT <= f < FRAGT + 20:
            frage(bild, 50, 1, (255, 230, 90))
        elif ENTDECKT <= f < HAELT + 10:
            ausruf(bild, 51, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
