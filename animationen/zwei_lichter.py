"""Der Bär geht in der Silvesternacht nach Hause, da kommen ihm in der Dunkelheit zwei Lichter entgegen, rund und gelb wie zwei riesige Augen. Sie werden größer und größer, und er zittert und hält sich die Augen zu. Da stehen vor ihm zwei winzige Mäuse mit Hütchen, jede mit einer Laterne, und sie feiern zusammen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import zittern
from _fundstuecke import mischbild
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _schwenk import flaeche
from _setzkasten import feuerblume, herzchen
from _stell import mischen
from basis import Bild

NAME = "zwei_lichter"
TITEL = "Zwei Augen in der Dunkelheit"
MODELL = "Opus 5.6"

DUNKEL, SCHNEE_D, SCHATTEN_D = (8, 12, 44), (96, 112, 170), (50, 62, 116)
HELL, SCHNEE, SCHATTEN = (14, 22, 84), (238, 242, 255), (150, 168, 226)
LICHT = (255, 226, 90)
KOMMT, SIEHT, NAH, ZU, DA, LACHT, FEST, ENDE = 24, 40, 128, 100, 150, 176, 186, 262
BX, MX = 13, 40                                         # der Bär und die Mitte zwischen den Lichtern


def hinten(bild, f, leer):
    p = round(4 * weich(f, DA - 6, DA + 6)) / 4
    flaeche(leer, DUNKEL)
    flaeche(bild, mischen(DUNKEL, HELL, p))
    bild.rechteck(0, 14, 64, 1, mischen(SCHNEE_D, SCHNEE, p))
    bild.rechteck(0, 15, 64, 1, mischen(SCHATTEN_D, SCHATTEN, p))
    for x, y in ((5, 2), (26, 1), (60, 2)):
        bild.setze(x, y, (110, 124, 190))


def extra(bild, f, leer):
    # die beiden Lichter kommen näher: sie wachsen und rücken auseinander
    q = weich(f, KOMMT, NAH)
    r = 0.4 + 2.9 * q
    weit = 2 + 7 * q
    y = 9 - 3 * q + (0.8 * math.sin(f / 5) if f < NAH else 0)
    hell = weich(f, DA - 6, DA + 6)
    froh = f >= LACHT
    if f >= KOMMT:
        for s in (-1, 1):
            x = MX + s * weit
            hop = huepft(f + 4 * s, 1, 9) if froh else 0
            klein = r - (r - 2.3) * hell                # am Schluss sind es nur noch kleine Laternen
            ly = y
            if hell > 0:                                # sie tauchen langsam aus dem Dunkel auf
                davor = Bild()
                davor.px = [list(z) for z in bild.px]
                mx = x + 6
                maus(bild, mx, 13 - hop, f, links=True, schal=((90, 230, 140), (255, 130, 200))[s > 0], versatz=9 * (s > 0), zu_=froh and (f // 9 + (s > 0)) % 2 == 0)
                bild.setze(round(mx) - 2, 8 - hop, (255, 225, 90))        # ein kleines Hütchen
                bild.rechteck(round(mx) - 3, 9 - hop, 3, 1, (255, 80, 160))
                bild.linie(round(x) + 1, round(ly) + 2, round(mx) - 3, 12 - hop, (220, 160, 100))
                mischbild(bild, davor, 1 - hell)
            if f < NAH + 8 and r > 1.2 and hell == 0:   # der Schein ringsum
                scheibe(bild, round(x), round(ly), r + 1, (110, 96, 60))
            scheibe(bild, round(x), round(ly), klein, LICHT)
            if hell > 0.6:                              # ein Lampion mit Streifen
                for dy in (-1, 1):
                    bild.rechteck(round(x) - 2, round(ly) + dy, 5, 1, (255, 150, 50))
                bild.rechteck(round(x), round(ly) - 3, 1, 1, (200, 140, 90))
            elif klein > 1.6:
                scheibe(bild, round(x), round(ly), klein * 0.45, (255, 255, 220))
    # der Bär
    x = wegpunkt(f, ((0, -4), (KOMMT + 6, BX)))
    bang = SIEHT <= f < DA + 4
    zuhalten = ZU <= f < DA + 2
    px = x + (zittern(f) if bang and f > SIEHT + 14 else 0)
    if f >= FEST + 10:
        px = BX
    baerchen(bild, px, 13 - (huepft(f, 1, 9) if froh else 0), f, geht=f < KOMMT + 6, staunt=bang and not zuhalten or DA + 4 <= f < DA + 14, zu_=False, froh=froh)
    if zuhalten:                                        # die Tatzen vor den Augen
        x0 = round(px)
        for s in (-1, 1):
            bild.rechteck(x0 + (1 if s > 0 else -2), 9, 2, 2, (225, 160, 96))
            bild.rechteck(x0 + 3 * s, 10, 1, 2, (225, 160, 96))
    if SIEHT <= f < SIEHT + 16:
        ausruf(bild, BX, 0)
    if froh:
        herzchen(bild, 22, 9 + (f // 10) % 2)
    for t, a, c in ((FEST, 23, (255, 90, 110)), (FEST + 14, 4, (110, 210, 255)), (FEST + 30, 23, (120, 240, 130))):
        feuerblume(bild, f - t, a, 3, c, 3, 26)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
