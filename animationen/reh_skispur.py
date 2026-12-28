"""Ein Kind gleitet auf Langlaufskiern vorbei und lässt zwei blaue Spuren im Schnee, und das kleine Reh läuft neugierig hinein. Doch da ist es glatt, alle vier Beine rutschen ihm weg, und es liegt auf dem Bauch, also bringt ihm das Kind eigene kleine Skier, und nun gleiten beide zusammen durch den Wald."""
from szene import szene
from _form import zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import SCHATTEN, SCHNEE, TAG, kind, reh, skier, skistoecke
from _setzkasten import herzchen, tanne

NAME = "reh_skispur"
TITEL = "Vier kleine Skier"
MODELL = "Opus 5.6"

SPUR, FERN, ROT, GELB = (110, 160, 236), (70, 130, 206), (236, 40, 66), (255, 200, 40)
WEG, REH, RUTSCHT, LIEGT, KOMMT, DA, BRINGT, STEHT, LOS, ENDE = 48, 44, 72, 94, 106, 126, 132, 146, 152, 210


def hintergrund(b, fahrt=0):
    b.rechteck(0, 0, 64, 11, TAG)
    b.rechteck(0, 11, 64, 5, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for x in range(-14, 80, 22):
        tanne(b, (x - fahrt) % 88 - 12, 10, FERN, False)


def laeufer(b, x, f, links=False, gleitet=True, froh=False, stoecke=True):
    """Das Kind auf zwei roten Langlaufskiern mit Stöcken."""
    u = (f // 6) % 2 if gleitet else 0
    s = -1 if links else 1
    skier(b, x - 2 * s, 12, 13, (180, 24, 54), links)
    skier(b, x + (2 if u else 1) * s, 13, 13, ROT, links)
    kind(b, x, 12, f, links=links, geht=gleitet and u, froh=froh, mund="lacht" if froh else "", arme="vor")
    if stoecke:                                         # zwei Stöcke stoßen schräg nach hinten ab
        for k in range(7):
            b.setze(round(x) + 5 * s - s * round(k * (0.9 + 0.5 * u)), 8 + k * 5 // 6, (90, 90, 150))


def extra(bild, f, leer):
    fahrt = max(0, f - LOS)
    fahrt = round(0.8 * fahrt if fahrt > 10 else 0.4 * fahrt)
    hintergrund(bild, fahrt)
    hintergrund(leer, fahrt if f > LOS else 0)
    x = wegpunkt(f, ((4, -12), (WEG, 76)))
    # zwei Spuren wachsen hinter dem Kind
    bis = 64 if f >= WEG else max(0, min(64, round(x) - 4))
    if bis > 0:
        bild.rechteck(0, 12, bis, 1, SPUR)
        bild.rechteck(0, 14, bis, 1, SPUR)
    if f < WEG:
        laeufer(bild, x, f)
    # das Reh
    if REH <= f < RUTSCHT:
        reh(bild, wegpunkt(f, ((REH, -9), (RUTSCHT, 12))), 13, f, geht=True)
    elif RUTSCHT <= f < STEHT:                          # die Beine rutschen weg, es saust auf dem Bauch weiter
        rx = wegpunkt(f, ((RUTSCHT, 12), (LIEGT, 22)))
        if f < RUTSCHT + 8:
            reh(bild, rx, 13 - ((f // 2) % 2), f, geht=(f // 2) % 2, weit=True)
        else:
            reh(bild, rx, 13, f, liegt=True, weit=f < KOMMT, zu_=LIEGT + 4 <= f < LIEGT + 10)
        if RUTSCHT + 8 <= f < LIEGT:
            for k in range(3):
                bild.rechteck(round(rx) - 12 - 3 * k, 9 + 2 * k, 3, 1, (240, 248, 255))
        zeichen(bild, f, "ausruf", RUTSCHT + 4, 24, 33, 0, (255, 60, 90))
    # das Kind kommt zurück und schiebt ihm kleine Skier hin
    if KOMMT <= f < STEHT:
        kx = wegpunkt(f, ((KOMMT, 74), (DA, 52)))
        laeufer(bild, kx, f, links=True, gleitet=f < DA, stoecke=False)
    if BRINGT - 4 <= f < STEHT:
        sx = wegpunkt(f, ((BRINGT, 42), (STEHT, 28)))
        skier(bild, sx, 14, 6, GELB)
        skier(bild, sx - 9 if f > BRINGT + 6 else sx, 14, 6, GELB)
    if f >= STEHT:                                      # beide gleiten durch den Wald
        froh = f >= LOS
        dx = wegpunkt(f, ((STEHT, 0), (LOS + 20, 4)))
        hop = 0
        reh(bild, 20 + dx, 12 - hop, f, froh=froh)
        for q in (-5, 3):                               # vorn und hinten ein kleiner gelber Ski
            skier(bild, 20 + dx + q, 13, 7, GELB)
        laeufer(bild, 50, f, gleitet=froh, froh=froh)
        if froh:
            herzchen(bild, 37, 0 + (f // 10) % 2)
            for k in range(3):
                q = 63 - (f * 2 + 23 * k) % 70
                if q < 10:
                    bild.rechteck(q, 3 + 3 * k, 5, 1, (214, 236, 255))


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
