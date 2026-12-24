"""Die Maus ist ganz allein, und sie hat nur einen halben Christbaum, die andere Hälfte fehlt. Da schiebt sie einen großen Spiegel daneben, und auf einmal ist der Baum ganz, und auch sie ist zu zweit. Sie winkt, und die Maus im Spiegel winkt zurück, doch dann hüpft die andere aus dem Spiegel heraus und bringt ihr ein Geschenk."""
from basis import Bild, mischen
from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen
from _form import STUFEN
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer

NAME = "halber_baum"
TITEL = "Der halbe Christbaum"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (72, 40, 104), (206, 128, 76), (134, 80, 60)
GOLD, GLAS = (255, 196, 80), (120, 170, 240)
GRUEN, GRUEN_H = (0, 150, 66), (70, 210, 110)
SX = 31                                                 # Mitte des Baums
MX, BREIT = 6, 29                                      # Platz der Maus und Breite des Spiegels
HOLT, KOMMT, STEHT, LICHT, WINKT, ANDERS, HOLT2, RAUS, DA, ENDE = 34, 62, 104, 110, 140, 174, 192, 208, 222, 274
LAMPEN = ((29, 6, (255, 80, 90)), (27, 9, (255, 220, 70)), (30, 11, (90, 200, 255)), (24, 12, (255, 130, 220)))


def links(b, f, licht):
    """Alles, was links vom Spiegel steht: Zimmer und der halbe Baum."""
    b.rechteck(0, 0, 64, 14, WAND)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)
    for k in range(12):
        halb = STUFEN[k]
        b.rechteck(SX - halb, 1 + k, halb + 1, 1, GRUEN)
        if k and halb:
            b.setze(SX - halb, 1 + k, GRUEN_H)
    b.rechteck(SX - 1, 13, 2, 1, (206, 128, 76))
    for n, (x, y, c) in enumerate(LAMPEN):
        b.setze(x, y, c if licht and f >= LICHT + 5 * n and ((f // 8 + n) % 3 or f < LICHT + 30) else tuple(v // 2 for v in c))
    if f >= LICHT + 22:                                 # zuletzt der halbe Stern an der Spitze
        b.rechteck(SX - 2, 1, 3, 1, (255, 226, 90))
        b.rechteck(SX - 1, 2, 2, 1, (255, 226, 90))
        b.setze(SX, 0, (255, 226, 90))


def spiegel(b, von, kante):
    """Spiegel mit goldenem Rahmen ab Spalte kante; er zeigt das Bild von seitenverkehrt und etwas bläulich."""
    kante = round(kante)
    for y in range(14):
        for k in range(BREIT + 2):
            x = kante + k
            if not 0 <= x < 64:
                continue
            q = kante - 1 - k
            if k >= BREIT or y == 0 and k > 3 or y == 13:
                b.px[y][x] = GOLD
            else:
                b.px[y][x] = mischen(von.px[y][q] if q >= 0 else WAND, GLAS, 0.22)
                if (k + y) in (26, 27, 30) and y < 7 and q >= 0 and von.px[y][q] == WAND:
                    b.px[y][x] = (170, 180, 240)        # ein Glanz auf dem Glas


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def paeckchen(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 3, 5, 4, (255, 70, 90))
    b.rechteck(x, y - 3, 1, 4, (255, 226, 90))
    b.setze(x - 1, y - 4, (255, 226, 90))
    b.setze(x + 1, y - 4, (255, 226, 90))


def extra(bild, f, leer):
    licht = f >= LICHT
    winkt = WINKT <= f < ANDERS
    # die echte Maus: holt den Spiegel herein und freut sich
    x = wegpunkt(f, ((HOLT, MX), (KOMMT, 70), (KOMMT + 1, 60), (STEHT, 29), (STEHT + 14, MX)))
    linksherum = KOMMT <= f < STEHT + 14 or f < HOLT and (f // 14) % 2 == 1
    hop = huepft(f - WINKT, 3, 9) if winkt else 2 if ANDERS + 6 <= f < ANDERS + 12 else huepft(f, 2, 9) if f >= DA + 6 else 0
    kante = wegpunkt(f, ((KOMMT, 64), (STEHT, SX + 1)))
    if f < KOMMT:
        kante = 64
    welt = Bild()
    links(welt, f, licht)
    eben = [list(z) for z in welt.px]
    if f < HOLT + 60 or f >= KOMMT:
        maus(welt, x, 13 - hop, f, links=linksherum, schal=(90, 210, 255))
    sicht = Bild()
    sicht.px = eben
    if f < ANDERS:                                      # die Maus im Spiegel macht alles nach
        maus(sicht, x, 13 - hop, f, links=linksherum, schal=(90, 210, 255))
    elif f < RAUS:                                      # dann geht sie eigene Wege und holt etwas
        x2 = wegpunkt(f, ((ANDERS, MX), (ANDERS + 12, 3), (HOLT2 - 4, 3), (RAUS, 18)))
        if f >= HOLT2 - 4:
            paeckchen(sicht, x2 + 6, 13)
        maus(sicht, x2, 13, f, links=f < HOLT2 - 4, schal=(90, 210, 255))
    bild.px = welt.px
    if kante < 64:
        spiegel(bild, sicht, kante)
    if KOMMT <= f < STEHT + 14:                         # sie schiebt ihn vor sich her, also steht sie davor
        maus(bild, x, 13, f, links=True, schal=(90, 210, 255))
    if f >= RAUS:                                       # sie springt über den Rahmen herunter
        q = (f - RAUS) / (DA - RAUS)
        gx, gy = bogen(q, 45, 12, 19, 13, 1.4)
        gh = huepft(f, 2, 9) if f >= DA + 6 else 0
        paeckchen(bild, gx - 6 if q < 1 else 13, gy)
        maus(bild, gx + (1 if q >= 1 else 0), gy - (gh if q >= 1 else 0), f, links=True, schal=(90, 210, 255), versatz=20)
    if 10 <= f < HOLT:                                  # ganz allein: eine Träne
        u = (f - 10) % 12
        bild.setze(MX + 1, 11 + min(2, u // 3), (140, 210, 255))
    if ANDERS + 6 <= f < ANDERS + 20:
        ausruf(bild, MX, 1)
    if f >= DA + 6:
        herzchen(bild, 12, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
