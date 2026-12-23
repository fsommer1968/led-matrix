"""Die Lampe geht kaputt, und die Maus sitzt im Dunkeln vor ihrem Buch, da wirft sie eine gelbe Birne in die Fassung, und sie leuchtet so schön wie die alte. Doch der Kater hat Hunger und schnappt sie sich, da leuchtet auf einmal sein Bauch durch das Fell, sie setzt ihm den Lampenschirm auf und liest in seinem Licht weiter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt
from _wundertuete import lichtkreis

NAME = "birnenlicht"
TITEL = "Die Birne in der Lampe"
MODELL = "Opus 5.6"

WAND = (120, 80, 160)
BIRNE = ["..s..", "..y..", ".yyy.", "yyyyy", "yhyyy", ".yyy."]
BF = {"s": (120, 170, 70), "y": (255, 225, 70), "h": (255, 255, 210)}
SCHIRM = ["...rrr...", "..rrrrr..", ".rrrrrrr."]
RF = {"r": (240, 70, 90)}
LX = 34
AUS, FAELLT, HOLT, ZURUECK, WIRFT, AN, KATER, DA, SPRUNG, SCHNAPP, SITZT, GLUEHT, HUT, ENDE = 26, 36, 50, 64, 76, 90, 110, 128, 140, 148, 160, 168, 190, 256


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (220, 140, 80), (140, 80, 60))


def birne(b, x, y, leuchtet=False):
    """Birne, 5 breit und 6 hoch, Mitte x, unterste Zeile y."""
    mal(b, x + 0.5, y, BIRNE, {**BF, "y": (255, 240, 120)} if leuchtet else BF)


def buch(b, f, liest):
    b.rechteck(23, 12, 7, 1, (70, 130, 240))
    b.rechteck(23, 11, 3, 1, (255, 255, 255))
    b.rechteck(27, 11, 3, 1, (255, 255, 255))
    b.setze(26, 12, (255, 255, 255))
    if liest and f % 40 < 5:                            # umblättern
        b.rechteck(25 + (f % 40) // 2, 9, 1, 2, (255, 255, 255))


def extra(bild, f, leer):
    # die Lampe
    haengt = f < HUT
    if haengt:
        bild.setze(LX, 0, (230, 220, 240))
        mal(bild, LX + 0.5, 3, SCHIRM, RF)
        bild.rechteck(LX - 1, 4, 3, 1, (210, 180, 110))
    else:
        bild.setze(LX, 0, (230, 220, 240))
    flackert = AUS - 9 <= f < AUS - 5
    if f < FAELLT:
        an = f < AUS and not flackert
        bild.rechteck(LX - 1, 5, 3, 3, (255, 250, 190) if an else (110, 110, 150))
    elif f < FAELLT + 30:                               # die alte Glühlampe fällt heraus und rollt davon
        u = f - FAELLT
        if u < 8:
            x, y = LX, 7 + 6 * (u / 8) ** 2
        else:
            x, y = LX + (u - 8) * 1.5, 13 - (1 if u in (9, 10, 11) else 0)
        bild.rechteck(round(x) - 1, round(y) - 2, 3, 3, (110, 110, 150))
    # die Obstschale
    bild.rechteck(2, 12, 9, 1, (90, 200, 220))
    bild.rechteck(4, 13, 5, 1, (60, 150, 190))
    bild.rechteck(3, 9, 3, 3, (255, 70, 80))
    bild.setze(4, 8, (90, 200, 90))
    if f < HOLT + 10:
        birne(bild, 8, 11)
    # die Maus liest, holt die Birne und wirft sie hinauf
    x = 18
    if HOLT <= f < WIRFT:
        x = 18 - 3 * weich(f, HOLT, HOLT + 8) + 3 * weich(f, ZURUECK, WIRFT - 4)
    wirft = WIRFT <= f < WIRFT + 6
    buch(bild, f, f < AUS - 12 or AN + 6 < f < DA or f > HUT + 14)
    maus(bild, x, 13 - (1 if wirft else 0), f, links=HOLT <= f < ZURUECK, zu_=f > HUT + 14 and (f // 14) % 4 == 0)
    if HOLT + 10 <= f < WIRFT:
        q = weich(f, HOLT + 10, HOLT + 14)
        birne(bild, 8 + (x - 8) * q, 11 - 3 * q)
    elif WIRFT <= f < AN - 2:
        bx, by = bogen((f - WIRFT) / (AN - 2 - WIRFT), 18, 8, LX, 10, 1.5)
        birne(bild, bx, max(6, by))
    elif AN - 2 <= f < SCHNAPP:
        birne(bild, LX, 10, f >= AN)
    # der Kater kommt und schnappt sie sich
    if f >= KATER:
        if f < SPRUNG:
            kx, ky = 70 - 20 * weich(f, KATER, DA), 13
        elif f < SITZT:
            p = min(1, (f - SPRUNG) / (SCHNAPP - SPRUNG))
            kx, ky = 50 - 15 * p, 13 - round(2 * math.sin(math.pi * p))
        else:
            kx, ky = 35, 13
        kx = 35 if f >= SCHNAPP else kx
        kaut = SCHNAPP <= f < GLUEHT
        augen = "weit" if DA <= f < SCHNAPP or GLUEHT <= f < GLUEHT + 16 else "links" if f < DA else "zu" if f > HUT + 20 and (f // 12) % 3 == 0 else "auf"
        maul = "auf" if SPRUNG <= f < SCHNAPP + 3 or kaut and (f // 4) % 2 else "zunge" if DA <= f < SPRUNG else "zu"
        if KATER <= f < DA:
            ky -= (f // 4) % 2
        katersitzt(bild, kx, ky, f, augen=augen, maul=maul)
        if f >= GLUEHT and not (f < GLUEHT + 9 and (f // 3) % 2):
            scheibe(bild, 35, 11, 2, (255, 235, 110))
            bild.rechteck(34, 10, 2, 2, (255, 255, 215))
        if f >= HUT - 8:                                # der Schirm fällt ihm auf den Kopf
            q = min(1, max(0, (f - HUT) / 6))
            if f >= HUT:
                mal(bild, 35.5, 3 + round(q), SCHIRM, RF)
    if GLUEHT + 4 <= f < GLUEHT + 18:
        ausruf(bild, 18, 3)
    if FAELLT + 2 <= f < HOLT:
        ausruf(bild, 18, 3)
    # Licht
    if f < AUS and not flackert or AN <= f < SCHNAPP:
        r = None
    elif f < AN or f < GLUEHT or f < GLUEHT + 9 and (f // 3) % 2:
        r = -1
    else:
        r = 8 + 13 * weich(f, GLUEHT + 6, GLUEHT + 22)
    if f > ENDE - 10:
        r = None if f > ENDE - 9 else r
    lichtkreis(bild, 34, 10, r)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208))
