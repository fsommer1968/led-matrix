"""Der Pinguin angelt am Eisloch, doch der kluge Fisch nimmt den Haken ins Maul, schwimmt unter dem Eis hindurch, kommt hinter ihm aus dem zweiten Loch und hängt ihn dem Pinguin an den Schal. Es zuckt, er zieht mit aller Kraft und zieht sich selbst rückwärts ins Wasser, und als er aus dem anderen Loch wieder herausfliegt, hält der Fisch stolz die Angel."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import PINGUF, bogen, pinguin
from _form import mal
from _fundus import faden
from _pfad import pfad
from _raffen import gerafft
from _wunderkiste import spritzer

NAME = "eigenfang"
TITEL = "Der Pinguin angelt sich selbst"
MODELL = "Opus 5.6"

HIMMEL, WASSER, EIS, EIS_D = (92, 168, 236), (14, 58, 140), (238, 246, 255), (150, 196, 240)
LOCH_L, LOCH_R = (6, 15), (33, 42)                      # die beiden Löcher im Eis
PX, SCHALROT = 25, (240, 50, 70)
FISCH = ["..ooo..y", ".okoooyy", "ooooooy.", "..ooo..y"]
SCHWIMMT = ["...kkkrkkk..", "ookkkkrkwkoo", ".kkwwwrwwwk.", "ookwwwrwww..", "...wwwww...."]
FF = {"o": (255, 150, 60), "y": (255, 214, 100), "k": (30, 16, 40)}
KOMMT, BEISST, DRUEBEN, HAENGT, TAUCHT, ZUCKT, ZIEHT, RUTSCHT, FAELLT, UNTEN, HOCH, OBEN, ENDE = 16, 42, 84, 98, 110, 114, 124, 134, 152, 172, 200, 214, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 1, EIS)
        b.rechteck(0, 9, 64, 1, EIS_D)
        b.rechteck(0, 10, 64, 6, WASSER)
        for a, e in (LOCH_L, LOCH_R):
            b.rechteck(a, 8, e - a + 1, 1, HIMMEL)
            b.rechteck(a, 9, e - a + 1, 1, WASSER)


def fisch(b, x, y, links=True):
    """Fisch 8 breit und 4 hoch, Mitte bei x, unterste Zeile y."""
    mal(b, x, y, FISCH, FF, links=not links)


def schnur(b, x0, y0, x1, y1):
    """Dünne Angelschnur; unter Wasser schimmert sie nur."""
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for k in range(n + 1):
        x, y = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
        b.setze(x, y, (232, 238, 250) if y < 9 else (84, 130, 206))


def schal(b, x, y, links=False):
    s = -1 if links else 1
    b.rechteck(round(x) - 3, y - 4, 6, 1, SCHALROT)
    b.rechteck(round(x) - (4 if s > 0 else -3), y - 4, 1, 3, SCHALROT)


def extra(bild, f, leer):
    rute = (170, 90, 50)
    # der Fisch
    fx, fy = pfad(f, [(KOMMT, 70, 14), (BEISST, 41, 14), (DRUEBEN - 6, 13, 14), (DRUEBEN + 2, 13, 11), (HAENGT, 15, 6), (HAENGT + 4, 15, 6),
                      (TAUCHT + 2, 12, 14), (ZIEHT, 24, 14), (FAELLT, 54, 14), (HOCH + 4, 54, 14), (HOCH + 14, 38, 13), (OBEN + 6, 37, 9)])
    links = f < TAUCHT - 8 or FAELLT + 4 <= f < OBEN
    # der Pinguin
    haken = None
    lage = "steht"
    if f < ZIEHT:
        px, py = PX, 7
    elif f < RUTSCHT:
        px, py = PX + (1 if (f // 2) % 2 else 0), 7
    elif f < FAELLT:
        px, py = PX - 14 * weich(f, RUTSCHT, FAELLT), 7
    elif f < UNTEN:
        px, py, lage = 11, 7 + 5 * ((f - FAELLT) / (UNTEN - FAELLT)) ** 1.5, "taucht"
    elif f < HOCH:
        px, py, lage = 11 + 27 * weich(f, UNTEN, HOCH), 12, "schwimmt"
    elif f < OBEN:
        p = (f - HOCH) / (OBEN - HOCH)
        px, py = bogen(p, 38, 13, 51, 7, 3)
        px, py = px, max(7, py)
    else:
        px, py = 51, 7
    # Schnur und Angel
    spitze = (37, 1)
    if RUTSCHT > f >= ZIEHT:
        spitze = (35, 0)
    if f < BEISST:
        ende = [(37, 12)]
    elif f < DRUEBEN - 6:
        ende = [(37, 11), (35, 13), (round(fx) - 4, 13)]
    elif f < HAENGT + 2:
        ende = [(37, 11), (35, 13), (13, 13), (11, 11), (11, 8), (round(fx) - 4, round(fy) - 1)] if fy < 10 else [(37, 11), (35, 13), (max(11, round(fx) - 4), 13)]
    elif f < FAELLT:
        ende = [(37, 11), (35, 13), (13, 13), (11, 11), (11, 8), (round(px) - 4, 5)]
        if f >= RUTSCHT:
            ende = [(37, 11), (35, 13), (13, 13), (11, 11), (11, 9)]
    elif f < HOCH:
        ende = [(37, 12)] + ([(max(12, round(px) + 1), 12)] if px < 35 else [])
    else:
        ende = [(44, 3), (round(px) - 4, round(py) - 2)]
    if f < RUTSCHT:                                     # die Angel in seinen Flügeln
        faden(bild, 28, 4, *spitze, rute)
    elif f < HOCH:                                      # sie bleibt am Loch liegen
        spitze = (35, 6)
        faden(bild, 26, 7, 35, 6, rute)
    elif f < OBEN + 6:
        spitze = (35, 6)
        faden(bild, 26, 7, 35, 6, rute)
    else:                                               # jetzt hat sie der Fisch
        spitze = (44, 2)
        faden(bild, 41, 6, 44, 2, rute)
    if f < HOCH or f >= OBEN + 6:
        a = spitze
        for e in ende:
            schnur(bild, *a, *e)
            a = e
        if f < BEISST:
            bild.setze(36, 13, (210, 220, 240))
            bild.setze(37, 13, (210, 220, 240))
    # Figuren
    if KOMMT <= f:
        fisch(bild, fx, round(fy), links=links)
        if f >= OBEN + 6:                               # nur der Kopf schaut aus dem Loch
            bild.rechteck(LOCH_R[0], 9, 10, 1, WASSER)
    if lage in ("taucht", "schwimmt"):
        if lage == "schwimmt":
            mal(bild, px, 14 + round(0.6 * math.sin(f * 0.5)), SCHWIMMT, {**PINGUF, "k": (104, 120, 200), "r": SCHALROT})
        else:
            pinguin(bild, px, round(py) + 2 if py > 9 else round(py), 0)
            schal(bild, px, round(py) + 2 if py > 9 else round(py))
            if py > 8:
                bild.rechteck(0, 8, LOCH_L[0], 1, EIS)
    else:
        pinguin(bild, px, round(py), f if f < OBEN else 0, geht=RUTSCHT <= f < FAELLT, froh=False)
        schal(bild, px, round(py))
    if ZUCKT <= f < ZIEHT:
        ausruf(bild, 17, 0)
    spritzer(bild, 11, 8, f - UNTEN + 6, (200, 236, 255), n=6, kraft=2, dauer=12)
    spritzer(bild, 37, 8, f - HOCH - 2, (200, 236, 255), n=6, kraft=2, dauer=12)
    spritzer(bild, 12, 8, f - DRUEBEN - 2, (200, 236, 255), n=4, kraft=1.4, dauer=9)
    if f >= OBEN + 6:
        frage(bild, 59, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
