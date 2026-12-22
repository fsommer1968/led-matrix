"""Der Kater sitzt vor der Waschmaschine und schaut zu, wie die bunten Socken kreisen, immer schneller. Um Mitternacht wird daraus hinter dem runden Fenster ein sprühendes Feuerwerk, die Tür springt auf, und auf jedem Ohr des Katers landet eine Socke."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "waschtrommel"
TITEL = "Das Waschmaschinenfeuerwerk"
MODELL = "Opus 5.6"

WAND = (36, 74, 104)
BLECH, BLECH_D, RING, RING_H, GLAS = (232, 238, 250), (168, 182, 214), (120, 134, 176), (200, 210, 235), (16, 24, 84)
SCHAUM = (190, 225, 255)
SOCKEN = ((255, 80, 110), (255, 215, 70), (110, 230, 120), (120, 190, 255), (225, 130, 255))
MX, MY, R = 43, 8, 5.6                                  # Mitte des runden Fensters
# der Kater von hinten halb zur Seite, Blick nach rechts
KATER = ["...a...a..", "...aa.aa..", "...aaaaa..", "...akaka..", "...aacnc..", "...aaaaa..", "..aaaaaa..", ".aaaaaacc.", ".aaaaaacc.", ".aaaaaaaa.", ".aaaa.aa.."]
KF = {"a": (255, 125, 25), "k": (20, 14, 34), "c": (255, 232, 205), "n": (255, 110, 140)}
KX = 14
SCHNELL, FEUER, RUETTELT, AUF, LANDET, ENDE = 40, 116, 160, 172, 192, 252


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 156, 190), dunkel=(100, 106, 146))
    ruck = (1 if (f // 2) % 2 else 0) if RUETTELT <= f < AUF else 0
    for b, r in ((bild, ruck), (leer, 0)):
        b.rechteck(32 + r, 0, 24, 14, BLECH)
        b.rechteck(55 + r, 0, 1, 14, BLECH_D)
        b.rechteck(32 + r, 1, 24, 1, BLECH_D)
        b.rechteck(34 + r, 0, 4, 1, (90, 200, 255))     # Bedienfeld
        b.rechteck(50 + r, 0, 2, 1, (255, 90, 110))
        scheibe(b, MX + r, MY, R + 0.9, RING)
        scheibe(b, MX + r, MY, R - 0.4, GLAS)


def _winkel():
    w, liste = 0.0, []
    for f in range(FEUER + 1):
        w += 0.06 + 0.42 * weich(f, SCHNELL, FEUER) ** 1.4
        liste.append(w)
    return liste


WINKEL = _winkel()


def im_glas(bild, x, y, farbe):
    if math.hypot(x - MX, y - MY) <= R - 0.3:
        bild.setze(x, y, farbe)


def socke(bild, x, y, farbe, w):
    """Eine Socke als kleines L, in Vierteldrehungen mitgedreht."""
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[round(w / (math.pi / 2)) % 4]
    for a, b in ((-1, -1), (0, -1), (-1, 0), (0, 0), (-1, 1), (0, 1), (1, 1)):
        im_glas(bild, round(x) + a * c - b * s, round(y) + a * s + b * c, farbe)


def extra(bild, f, leer):
    ruck = (1 if (f // 2) % 2 else 0) if RUETTELT <= f < AUF else 0
    if f < FEUER:                                       # die Socken kreisen
        w = WINKEL[f]
        tempo = WINKEL[f] - WINKEL[max(0, f - 1)]
        for k in range(4):
            a = w + math.pi * k / 2
            if tempo < 0.24:
                socke(bild, MX + 3.3 * math.cos(a), MY + 3.3 * math.sin(a), SOCKEN[k], a)
            else:                                       # so schnell, dass nur Streifen bleiben
                for q in range(9):
                    b = a - q * 0.16
                    for rr in (4.4, 3.4, 2.4):
                        im_glas(bild, MX + rr * math.cos(b), MY + rr * math.sin(b), SOCKEN[k])
        for k in range(3):                              # Schaumblasen
            q = ((f + 13 * k) % 40) / 40
            im_glas(bild, MX - 3 + 3 * k + math.sin(q * 6), MY + 5 - 9 * q, SCHAUM)
    elif f < AUF:                                       # Feuerwerk hinter dem runden Fenster
        for n in range(5):
            u = f - FEUER - 11 * n
            if 0 <= u < 17:
                r = min(6, 1 + u * 0.8)
                innen = max(0, (u - 10) * 0.9)
                for k in range(8):
                    a = k * math.pi / 4 + (0.39 if n % 2 else 0)
                    q = innen
                    while q <= r:
                        im_glas(bild, MX + ruck + q * math.cos(a), MY + q * math.sin(a), SOCKEN[(k + n) % 5] if n % 2 else SOCKEN[(n + (1 if q > 3 else 0)) % 5])
                        q += 0.7
                if u < 3:
                    scheibe(bild, MX + ruck, MY, 1, (255, 252, 225))
    else:                                               # die Tür steht offen, die Trommel ist leer
        for k in range(4):
            a = k * math.pi / 2 + 0.6
            im_glas(bild, MX + 3.4 * math.cos(a), MY + 3.4 * math.sin(a), (60, 76, 150))
        for y in range(-6, 7):                          # die Tür ist nach rechts aufgeklappt
            b = round(math.sqrt(max(0, 1 - (y / 6.6) ** 2)) * 3)
            if b:
                bild.rechteck(56, MY + y, b, 1, RING)
                bild.rechteck(56, MY + y, max(1, b - 2), 1, RING_H)
    if f < AUF and (f // 6) % 4:                        # Glanz auf dem Glas
        im_glas(bild, MX + ruck - 4, MY - 2, (150, 190, 255))
        im_glas(bild, MX + ruck - 3, MY - 3, (150, 190, 255))
    # der Kater
    staunt = FEUER <= f < AUF + 6
    gelandet = f >= LANDET
    y = 13 - (1 if AUF <= f < AUF + 6 else huepft(f, 1, 8) if f > LANDET + 24 else 0)
    z = list(KATER)
    if zu(f, 56) or gelandet and f % 40 > 22:
        z[3] = "...aaaaa.."
    elif f < SCHNELL + 30:                              # die Augen folgen den Socken
        z[3] = ("...akaka..", "...aakak..")[int(WINKEL[min(f, FEUER)] / math.pi) % 2]
    elif f < FEUER:                                     # ihm wird schwindlig
        z[3] = "...akaka.." if (f // 3) % 2 else "...aakak.."
    if staunt:
        z[4] = "...aaknk.."
        z[5] = "...aakka.."
    kx = KX + (1 if SCHNELL + 30 <= f < FEUER and (f // 4) % 2 else 0)
    mal(bild, kx, y, z, KF)
    w = (f // 8) % 2                                    # Schwanz
    for k in range(4):
        bild.setze(kx - 5 - k, y - 1 - (k // 2) * (1 + w), KF["a"])
    # alles fliegt heraus: Funken und zwei Socken, die auf den Ohren landen
    if AUF <= f < AUF + 26:
        u = f - AUF
        for k in range(16):
            a = math.pi * (0.62 + 0.76 * k / 15)
            r = 5 + u * (0.9 + (k % 3) * 0.35)
            x, yy = MX - 4 + r * math.cos(a), MY - r * 0.55 * math.sin(a) * (1 if k % 2 else 0.3) + 0.012 * u * u
            if u < 22:
                bild.setze(x, yy, SOCKEN[k % 5])
                bild.setze(x + 1, yy, SOCKEN[k % 5])
    oy = y - 10
    for n, (dx, farbe) in enumerate(((-2, SOCKEN[0]), (2, SOCKEN[3]))):
        zx, zy = kx + dx, oy
        if AUF <= f < LANDET:
            p = min(1, max(0, (f - AUF - 3 * n) / (LANDET - AUF - 3 * n)))
            x, yy = bogen(p, MX - 4, MY, zx, zy, 3)
            bild.rechteck(round(x) - 1, max(0, round(yy) - 1), 2, 3, farbe)
            bild.rechteck(round(x) - 2, max(2, round(yy) + 1), 2, 1, farbe)
        elif gelandet:                                  # sie hängen wie Schlappohren über den Ohren
            s = -1 if n == 0 else 1
            bild.rechteck(round(zx) - 1, oy, 3, 2, farbe)
            bild.rechteck(round(zx) - 1 + s * 2, oy + 1, 2, 3, farbe)
            bild.rechteck(round(zx) - 1 + s * 3, oy + 4, 2, 1, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [eff("ausruf", FEUER + 2, 14, 22, 1), eff("herz", LANDET + 14, 24, 23, 3)], ende=ENDE, hinten=hinten, extra=extra), 246)
