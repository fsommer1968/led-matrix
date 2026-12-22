"""Die lange gelbe Schlange verschluckt eine bunte Christbaumkugel nach der anderen, und die Maus schimpft. Doch dann ringelt sich die Schlange um den kahlen Christbaum, und die Kugeln leuchten durch ihren Bauch wie eine Lichterkette."""
from szene import eff, szene
from _buehne import huepft
from _figurinen import kugel
from _form import mal, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "kugelschlange"
TITEL = "Die Kugelschlange"
MODELL = "Opus 5.6"

WAND = (44, 30, 104)
GELB, GELB_D, ZUNGE, AUGE = (255, 205, 50), (235, 140, 20), (255, 50, 90), (25, 16, 40)
FARBEN = ((250, 45, 60), (60, 140, 255), (255, 80, 200), (40, 220, 170))
ORTE = (9, 17, 25, 33)                                  # hier liegen die vier Kugeln
BX, SPITZE = 45, 2                                      # Mitte und Spitze des Baums
LEUCHTET, ENDE = 196, 254


def _weg():
    """Der Weg des Kopfes: über den Boden, dann in Windungen den Baum hinauf (x, y, sichtbar?)."""
    w = [(x, 12, True) for x in range(-62, BX - 8)]
    baender = ((-9, 12, 9, 10), (-7, 9, 7, 7), (-5, 6, 4, 5), (-3, 3, 2, 2))
    for n, (x0, y0, x1, y1) in enumerate(baender):
        if n:
            w += [(BX + x0, y0, False)] * 4             # hinter dem Baum
        m = x1 - x0
        w += [(BX + x0 + k, round(y0 + (y1 - y0) * k / m), True) for k in range(m + 1)]
    return w


WEG = _weg()
LANG = 61                                               # Länge der Schlange
START = 60                                              # Stelle des Kopfes im ersten Bild
ABSTAND = (14, 26, 37, 51)                               # Kugeln im Bauch, gemessen vom Kopf


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def kopf_ort(f):
    """Stelle des Kopfes auf dem Weg: zum Schlucken hält er kurz an."""
    s = START - 2
    halte = [x - 4 + 62 for x in ORTE]
    t = 8
    for h in halte:
        n = (h - s) / 0.75
        if f < t + n:
            return s + (f - t) * 0.75 if f > t else s
        s, t = h, t + n
        if f < t + 12:
            return s
        t += 12
    return min(len(WEG) - 1, s + (f - t) * 1.05)


def schluckzeit(n):
    for f in range(300):
        if kopf_ort(f) >= ORTE[n] - 4 + 62:
            return f + 6
    return 300


ZEITEN = [schluckzeit(n) for n in range(4)]
OBEN = next(f for f in range(300) if kopf_ort(f) >= len(WEG) - 1)


def extra(bild, f, leer):
    tannenbaum(bild, BX, SPITZE + 1, 12)
    s = kopf_ort(f)
    for n, x in enumerate(ORTE):
        if f < ZEITEN[n]:
            kugel(bild, x, 12, FARBEN[n])
    # der Leib
    dicken = {}
    for n in range(4):
        if f >= ZEITEN[n]:                              # rutscht nach hinten an seinen Platz
            dicken[n] = min(ABSTAND[3 - n], 3 + (f - ZEITEN[n]) * 0.8)
    for d in range(LANG, 1, -1):
        i = int(s) - d
        if 0 <= i < len(WEG) and WEG[i][2]:
            x, y, _ = WEG[i]
            am_boden = i < 62 + BX - 8
            c = GELB_D if (i // 3) % 4 == 0 else GELB
            if d > LANG - 4:
                bild.setze(x, y + 1 if am_boden else y, GELB)
            elif am_boden:
                bild.rechteck(x, y, 1, 2, c)
            else:
                bild.setze(x, y, c)
    for n, d in dicken.items():
        i = int(s - d)
        if 0 <= i < len(WEG) and WEG[i][2]:
            x, y, _ = WEG[i]
            c = FARBEN[n]
            if f >= LEUCHTET and (f // 7 + n) % 3 == 0:
                c = tuple(min(255, v + 120) for v in c)
            am_boden = i < 62 + BX - 8
            bild.rechteck(x - 1, y - 1, 3, 3, c)
            if am_boden:
                bild.rechteck(x - 2, y, 1, 2, GELB)
                bild.rechteck(x + 2, y, 1, 2, GELB)
                bild.rechteck(x - 1, y - 2, 3, 1, GELB)
            bild.setze(x - 1, y - 1, (255, 255, 255))
    # der Kopf
    x, y, _ = WEG[int(s)]
    schluckt = any(t - 7 <= f < t for t in ZEITEN)
    if schluckt:                                        # reißt das Maul auf
        mal(bild, x + 1, 13, ["ggg..", "gkggg", "gg...", "gg...", "ggggg"], {"g": GELB, "k": AUGE})
    else:
        blinkt = zu(f, 50, 20) or f >= LEUCHTET and (f // 12) % 2
        yy = y + 1 if s < 62 + BX - 8 else y
        mal(bild, x + 1, yy, ["ggg.", "g" + ("g" if blinkt else "k") + "gg", "gggg"], {"g": GELB, "k": AUGE})
        if (f // 6) % 4 == 0:                           # züngelt
            bild.rechteck(x + 3, yy, 2, 1, ZUNGE)
    # die Maus schimpft, dann freut sie sich
    froh = f >= OBEN
    hoch = huepft(f, 2, 7) if froh or ZEITEN[0] < f < ZEITEN[3] + 14 else 0
    maus(bild, 59, 13 - hoch, f, links=True)


bilder = gerafft(szene("kammer", [], [eff("ausruf", ZEITEN[0] + 2, 16, 59, 1), eff("ausruf", ZEITEN[1] + 6, 16, 59, 1), eff("ausruf", ZEITEN[2] + 6, 16, 59, 1), eff("herz", LEUCHTET + 4, 26, 59, 5)], ende=ENDE, hinten=hinten, extra=extra), 236)
