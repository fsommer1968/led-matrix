"""Das Kind findet im Schnee eine Fernbedienung und drückt auf einen Knopf, da bleiben alle Flocken und der springende Hase mitten in der Luft stehen, beim nächsten Knopf fällt der Schnee nach oben, und der Schneemann baut sich rückwärts ab. Da schnappt sich der Hund das Ding, und nun steht das Kind still."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe, weich
from _figurinen import KIND, KINDF
from _form import anteil, mal
from _raffen import gerafft
from _stell import zu
from _truhe import hund

NAME = "fernbedienung"
TITEL = "Die Fernbedienung für den Winter"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (40, 70, 160), (236, 243, 255), (168, 188, 238)
HASE = [".....pp.", "....ww..", "....wwww", "wwwwwwkw", "wwwwwwww", ".ww..ww."]
SPRUNG = ["...pp...", "...wwww.", "wwwwwwkw", ".wwwwwww", "ww....ww"]
HF = {"w": (250, 250, 255), "p": (255, 150, 180), "k": (24, 16, 44)}
KX, SX = 25, 43                                         # Kind, Schneemann
FINDET, HEBT, PAUSE, ZURUECK, WEITER, HUND, SCHNAPPT, STARR, ENDE = 14, 26, 48, 84, 136, 134, 156, 168, 254
KNOPF = (PAUSE, ZURUECK, WEITER)


def zeit(f):
    """Die Zeit der Winterwelt: läuft, steht, läuft rückwärts und wieder vorwärts."""
    if f < PAUSE:
        return f
    if f < ZURUECK:
        return PAUSE
    if f < WEITER:
        return PAUSE - 1.7 * (f - ZURUECK)
    return PAUSE - 1.7 * (WEITER - ZURUECK) + 1.7 * (f - WEITER) if f < WEITER + 46 else PAUSE - 1.7 * (WEITER - ZURUECK) + 1.7 * 46 + (f - WEITER - 46)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
    t = zeit(f)
    # der Schneemann: rückwärts verschwindet erst der Hut, dann der Kopf, dann die Kugeln
    s = 4.2 * (1 - anteil(f, ZURUECK + 8, WEITER - 6) + anteil(f, WEITER + 2, WEITER + 28))
    if s > 0.2:
        r = 4 * min(1, s)
        scheibe(bild, SX, 14 - r, r, (255, 255, 255))
        if s > 0.95:
            for y in (9, 11):
                bild.setze(SX, y, (30, 26, 66))
    if s > 1.2:
        r = 2.6 * min(1, s - 1)
        scheibe(bild, SX, 7 - r * 0.9, r, (255, 255, 255))
    if s > 2.2:
        for dx in (-1, 1):
            bild.setze(SX + dx, 4, (30, 26, 66))
        bild.rechteck(SX, 5, 3, 1, (255, 140, 30))
        bild.rechteck(SX - 2, 7, 5, 1, (240, 50, 80))
    if s > 3.2:
        bild.rechteck(SX - 3, 2, 7, 1, (70, 60, 120))
        bild.rechteck(SX - 2, 0, 5, 2, (70, 60, 120))
    for k in range(9):                                  # die Flocken gehorchen der Zeit
        x = (k * 27 + 7) % 64 + round(1.4 * math.sin(t * 0.09 + k))
        y = (k * 5 + t * 0.42) % 15
        if y < 14:
            bild.setze(x, y, (255, 255, 255))


def hase(b, t):
    """Hüpft im Bogen über die Bühne, je nach Zeit vor oder zurück."""
    u = (t + 27) / 30
    p = u % 1
    x = 56.5 + 2.5 * math.sin(u * 2.1)
    hoch = 28 * p * (1 - p)
    links = math.cos(u * 2.1) < 0
    z = SPRUNG if hoch > 1.5 else HASE
    mal(b, x, 13 - round(hoch), z, HF, links)


def geraet(b, x, y, gedrueckt):
    """Fernbedienung, 3 breit und 5 hoch, mit bunten Knöpfen."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 4, 3, 5, (20, 20, 44))
    b.setze(x, y - 3, (255, 255, 255) if gedrueckt else (255, 60, 80))
    b.setze(x, y - 1, (90, 240, 130))
    b.setze(x, y - 5, (255, 230, 120) if gedrueckt else (120, 124, 160))


def zeichen(b, art, x, y, farbe=(255, 225, 80)):
    """Pause, zurück oder Abspielen – so groß wie auf dem Fernseher."""
    if art == "pause":
        b.rechteck(x, y, 2, 5, farbe)
        b.rechteck(x + 3, y, 2, 5, farbe)
    elif art == "zurueck":
        for k in range(3):
            for o in (0, 4):
                b.rechteck(x + 2 - k + o, y + k, 1, 5 - 2 * k, farbe)
    else:
        for k in range(3):
            b.rechteck(x + 1 + k, y + k, 1, 5 - 2 * k, farbe)


def extra(bild, f, leer):
    t = zeit(f)
    hase(bild, t)
    starr = f >= STARR
    # das Kind schaut nach links, dort liegt etwas im Schnee
    z = list(KIND)
    hat = HEBT <= f < SCHNAPPT
    if not starr and zu(f, 50, 40):
        z[3] = ".hhhh."
    y = 13
    if starr:                                           # mitten im Schritt erwischt
        z[6], z[5] = ".bbbb.", "bbbbbh"
        z[-1] = "d...d."
    elif ZURUECK < f < WEITER - 4:
        y -= huepft(f, 1, 8)
    fb = {k: mischen(v, (120, 170, 255), 0.45) for k, v in KINDF.items()} if starr else KINDF
    mal(bild, KX, y, z, fb, True)
    drueckt = any(t0 - 2 <= f < t0 + 5 for t0 in KNOPF)
    if f < HEBT:
        geraet(bild, KX - 7, 13, False)
        bild.rechteck(KX - 9, 13, 5, 1, SCHNEE)
        if FINDET - 4 <= f < HEBT:
            ausruf(bild, KX - 7, 2)
    elif hat:
        geraet(bild, KX - 5, 10 - (y != 13), drueckt)
    # der Hund sitzt daneben, bis er sie sich schnappt
    if f < HUND:
        hund(bild, 7, 13, f, sitzt=True, froh=ZURUECK + 10 < f < WEITER)
    else:
        hx, hy, geht = 7 + 4 * weich(f, HUND, SCHNAPPT), 13, False
        if SCHNAPPT - 8 <= f < SCHNAPPT + 6:
            hy -= round(3 * math.sin((f - SCHNAPPT + 8) / 14 * math.pi))
        if f >= SCHNAPPT:
            hx = 11 - 4 * weich(f, SCHNAPPT, STARR)
            hy -= huepft(f, 2, 8) if f > STARR + 8 else 0
        hund(bild, hx, hy, f, geht=geht)
        if f >= SCHNAPPT:                               # quer im Maul
            gx, gy = round(hx) + 7, round(hy) - 5
            bild.rechteck(gx - 2, gy - 1, 5, 3, (20, 20, 44))
            bild.setze(gx - 1, gy, (255, 255, 255) if STARR - 4 <= f < STARR + 6 else (255, 60, 80))
            bild.setze(gx + 1, gy, (90, 240, 130))
    if starr:                                           # auf dem Kind sammelt sich der Schnee
        h = weich(f, STARR + 14, ENDE - 24)
        if h > 0.2:
            bild.rechteck(KX - 2, 5, 4, 1, (255, 255, 255))
        if h > 0.6:
            bild.rechteck(KX - 1, 4, 2, 1, (255, 255, 255))
            bild.rechteck(KX + 1, 9, 2, 1, (255, 255, 255))
    # das Zeichen am Himmel
    if PAUSE <= f < ZURUECK:
        zeichen(bild, "pause", 29, 1)
    elif ZURUECK <= f < WEITER and (f // 5) % 4:
        zeichen(bild, "zurueck", 28, 1)
    elif WEITER <= f < WEITER + 20:
        zeichen(bild, "ab", 30, 1)
    elif starr:
        zeichen(bild, "pause", KX + 4, 1) if (f // 10) % 3 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
