"""Zwei Rentiere sind vor den Schlitten gespannt, aber eines vorne und eines hinten. Beide ziehen, so fest sie können, das eine nach links und das andere nach rechts, und der Weihnachtsmann in der Mitte kommt nicht vom Fleck. Da drehen sie sich verdutzt um und schauen sich an, das linke läuft nach vorn zum anderen, und nun sausen sie zusammen los."""
from szene import szene
from _beiwerk import ausruf, frage
from _krimskrams import wegpunkt
from _klimperkasten import SCHLITTEN, SCHLITTENF
from _form import mal
from _raffen import gerafft
from _requisiten import SANTA, santa
from _rumpelkammer import FERN, wintertag
from _setzkasten import tanne
from _tiere import rentier

NAME = "jeder_zieht_woanders"
TITEL = "Zwei Rentiere, zwei Richtungen"
MODELL = "Opus 5.6"

SEIL = (255, 240, 170)
ZIEHT, PAUSE, SCHAUT, LOS, VORN, AB, ENDE = 14, 82, 96, 124, 160, 172, 226


def hinten(bild, f, leer):
    wintertag(bild, leer)
    cam = wegpunkt(f, ((LOS, 0), (VORN, 18), (AB, 18), (ENDE, 130)))
    for x in range(4, 220, 22):                         # Tannen am Weg zeigen, ob es vorangeht
        tanne(bild, round(x - cam * 0.8), 13, FERN, False)


def extra(bild, f, leer):
    zieht = ZIEHT <= f < PAUSE
    faehrt = f >= AB
    ruck = (f // 3) % 2 if zieht else 0
    zug = wegpunkt(f, ((ZIEHT + 10, 0), (ZIEHT + 24, 1), (ZIEHT + 34, -1), (ZIEHT + 48, 1), (PAUSE - 4, 0)))
    raus = wegpunkt(f, ((AB + 20, 0), (ENDE - 2, 70)))
    trab = lambda v: 1 if faehrt and (f // 4 + v) % 2 else 0
    sx = wegpunkt(f, ((LOS, 32), (VORN, 9))) + zug + raus
    lx = wegpunkt(f, ((LOS, 8), (VORN, 27))) + zug + raus - ruck
    rx = wegpunkt(f, ((LOS, 56), (VORN, 45))) + zug + raus + ruck
    # die Seile hängen durch, wenn keiner zieht
    y = 7 if zieht or faehrt else 8
    if f < LOS:
        bild.rechteck(round(lx) + 5, y, round(sx) - 7 - round(lx) - 5, 1, SEIL)
    bild.rechteck(round(sx) + 7, y, round(rx) - 5 - round(sx) - 7, 1, SEIL)
    # das linke Rentier läuft später hinter dem Schlitten nach vorn
    rennt = LOS <= f < VORN
    rentier(bild, lx, 13 - (1 if rennt and (f // 4) % 2 else trab(1)), f, links=f < PAUSE + 10, geht=zieht or rennt or faehrt)
    rentier(bild, rx, 13 - trab(0), f, links=PAUSE + 6 <= f < LOS + 10, geht=zieht or faehrt)
    # der Weihnachtsmann im Schlitten
    wippt = (f // 5) % 2 if faehrt or zieht else 0
    santa(bild, sx - 1, 9 - wippt, f, links=PAUSE + 8 <= f < LOS and (f // 11) % 2 == 0, froh=faehrt, zeilen=SANTA[:9])
    mal(bild, sx, 13, SCHLITTEN, SCHLITTENF)
    if PAUSE + 12 <= f < SCHAUT + 14:
        frage(bild, 18, 0)
        frage(bild, 43, 0)
    elif SCHAUT + 14 <= f < LOS:
        ausruf(bild, 19, 0)
        ausruf(bild, 44, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
