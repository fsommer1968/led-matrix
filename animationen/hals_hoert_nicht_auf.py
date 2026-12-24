"""Oben auf dem Schneehügel läuft die Maus einem kleinen gelben Kopf nach, der dahinter vorbeizieht, denn der Neue ist genauso klein wie sie. Da ist der Hügel zu Ende, und unter dem Kopf kommt ein Hals heraus und hört gar nicht mehr auf, denn es ist die Giraffe. Die Maus staunt und springt ihr auf den Rücken."""
from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import zu
from _zettelkasten import GIRAFFE, GIRAFFEF

NAME = "hals_hoert_nicht_auf"
TITEL = "Der Hals, der nicht aufhörte"
MODELL = "Opus 5.6"

HIMMEL, HANG = (14, 22, 84), (96, 132, 214)
KANTE = 31                                              # hier hört der Hügel auf
HALT, STAUNT, DREHT, SPRINGT, SITZT, LOS, ENDE = 128, 124, 146, 182, 196, 210, 250
GX = 50


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def giraffe(b, x, y, f, links=False, geht=False, froh=False):
    z = list(GIRAFFE)
    if zu(f, 52, 18) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "y")
    if geht and (f // 5) % 2:
        z[11], z[12], z[13] = "...yy..yy......", "...yy..yy......", "...oo..oo......"
    mal(b, x, y, z, GIRAFFEF, links)


def extra(bild, f, leer):
    # die Giraffe geht hinter dem Hügel nach rechts
    weg_ = ((0, -14), (HALT, GX), (LOS, GX), (ENDE + 14, GX + 26))
    if f < HALT:
        gx = -14 + (GX + 14) * f / HALT
    else:
        gx = wegpunkt(f, weg_[1:])
    geht = f < HALT or f >= LOS + 2
    links = DREHT <= f < SPRINGT - 4
    giraffe(bild, gx, 13, f, links=links, geht=geht, froh=f >= SITZT)
    # der Hügel davor: oben flach, rechts fällt er steil ab
    for x in range(0, KANTE + 6):
        oben = 6 if x <= KANTE else 6 + (x - KANTE) * 2
        if oben < 14:
            bild.rechteck(x, oben, 1, 14 - oben, HANG)
            bild.rechteck(x, oben, 1, 1 if x <= KANTE else 2, SCHNEE)
    # die Maus oben auf dem Hügel, dem Kopf hinterher
    if f < SPRINGT:
        mx = min(26, gx - 5)
        laeuft = gx - 5 < 26
        hop = (f // 3) % 2 if laeuft else huepft(f, 0, 8)
        if f > 6 and mx > -6:
            maus(bild, mx, 5 - hop, f, schal=(90, 210, 255))
    else:
        p = min(1, (f - SPRINGT) / (SITZT - SPRINGT))
        x, y = wurf(p, 26, 5, gx - 4, 7, 0.6)
        maus(bild, x, max(4, y) if p < 1 else 7, f, schal=(90, 210, 255))
    if STAUNT <= f < SPRINGT - 14:
        ausruf(bild, 31, 0)
    if f >= LOS:
        herzchen(bild, round(gx) - 13, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
