"""Der graue Roboter steht beim Silvesterfest nur da und kann sich nicht freuen, alle tanzen, da klappt die Maus seine Brust auf, und darin ist es ganz leer. Sie legt ein rotes Herz hinein, es beginnt zu klopfen, er wird bunt, lacht und tanzt, und aus seinen Antennen sprüht das Feuerwerk."""
import math

from szene import szene
from _beiwerk import herz, note
from _buehne import huepft, weich
from _figurinen import bogen, hase, kind
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _strahlen import strahlen

NAME = "roboterherz"
TITEL = "Ein Herz für den Roboter"
MODELL = "Opus 5.6"

WAND = (44, 30, 96)
RX = 34
KOMMT, KLAPPT, LEER, HOLT, HINEIN, KLOPFT, BUNT_AB, TANZT, FEUER, ENDE = 34, 58, 66, 78, 100, 112, 128, 156, 168, 254
KOPF = ["ccccccc", "cweeewc", "cweeewc", "ccccccc", "ccmmmcc"]
GRAU, GRAU_H, GRAU_D = (120, 126, 150), (166, 172, 196), (76, 80, 108)
BUNTES = ((70, 170, 255), (255, 205, 60), (255, 110, 170), (110, 230, 130))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 100, 90), (96, 54, 70), 14)
    for b in (bild, leer):
        for k, x in enumerate(range(3, 64, 8)):         # Girlande
            c = ((255, 90, 100), (255, 215, 70), (110, 200, 255), (130, 230, 130))[k % 4]
            b.rechteck(x, 0, 2, 1, c)
    for n in range(7):                                  # aus den Antennen
        t = FEUER + 12 * n
        s = -1 if n % 2 else 1
        strahlen(bild, f, t, RX + s * (13 + (n * 5) % 9), (5, 5, 6, 7, 5, 6, 5)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[n % 5]), 4, WAND, 28)


def roboter(b, x, y, f):
    """Roboter, 11 breit und 14 hoch; wird Stück für Stück bunt."""
    stufe = 0 if f < BUNT_AB else min(4, 1 + (f - BUNT_AB) // 7)
    tanzt = f >= TANZT
    x, y = round(x), round(y)
    s = (f // 7) % 2 if tanzt else 0
    haupt = BUNTES[0] if stufe > 0 else GRAU
    kopf = BUNTES[1] if stufe > 1 else GRAU_H
    arme = BUNTES[2] if stufe > 2 else GRAU_D
    beine = BUNTES[3] if stufe > 3 else GRAU_D
    # Beine und Arme
    for k, dx in enumerate((-3, 1)):
        hoch = 1 if tanzt and k == s else 0
        b.rechteck(x + dx, y - 1 - hoch, 2, 2, beine)
    for k, dx in enumerate((-6, 5)):
        if tanzt and k == s or KLOPFT + 8 < f < BUNT_AB:
            b.rechteck(x + dx, y - 9, 1, 4, arme)
            b.rechteck(x + dx - (1 if dx < 0 else 0), y - 10, 2, 1, arme)
        else:
            b.rechteck(x + dx, y - 6, 1, 4, arme)
            b.rechteck(x + dx - (1 if dx < 0 else 0), y - 2, 2, 1, arme)
    # Rumpf mit Klappe
    b.rechteck(x - 5, y - 7, 10, 6, haupt)
    offen = KLAPPT <= f < KLOPFT + 4
    if f < KLAPPT:
        b.rechteck(x - 2, y - 6, 5, 4, GRAU_H)
        b.setze(x + 1, y - 4, (50, 54, 80))
    else:
        b.rechteck(x - 2, y - 6, 5, 4, (14, 12, 40))
        if offen:
            b.rechteck(x + 3, y - 6, 1, 4, GRAU_H)
            b.rechteck(x + 4, y - 7, 1, 5, GRAU_H)
    if f >= HINEIN:                                     # das Herz schlägt
        puls = (f - HINEIN) % 14 < 5 and f >= KLOPFT
        z = ["r.r", "rrr", ".r."] if not puls else ["rr.rr", "rrrrr", ".rrr.", "..r.."]
        mal(b, x + 0.5, y - 3 + (1 if puls else 0), z, {"r": (255, 60, 90) if not puls else (255, 110, 130)})
    # Kopf
    nick = 1 if tanzt and (f // 7) % 2 else 0
    ky = y - 8 + nick
    z = list(KOPF)
    if f < KLOPFT:                                      # müde Augen, gerader Mund
        z[1] = "ccccccc"
        if (f // 20) % 3 == 0:
            z[2] = "ccccccc"
        z[4] = "ccmmmcc"
    elif tanzt:
        z[1], z[2] = ("cweeewc", "cweeewc") if (f // 9) % 3 else ("ccccccc", "cweeewc")
        z[3], z[4] = "cmcccmc", "ccmmmcc"
    z = [r.replace("e", "c") for r in z]
    mal(b, x, ky, z, {"c": kopf, "w": (255, 255, 255) if f >= KLOPFT else (90, 100, 140), "m": (60, 30, 70) if f < KLOPFT else (230, 50, 80)})
    # die beiden Antennen
    for s2 in (-1, 1):
        b.setze(x + 2 * s2 - (1 if s2 > 0 else 0), ky - 5, arme)
        an = f >= FEUER - 6 and (f // 3) % 2
        b.setze(x + 3 * s2 - (1 if s2 > 0 else 0), ky - 6, (255, 245, 160) if an else (255, 80, 90) if stufe > 1 else GRAU_H)


def extra(bild, f, leer):
    ruhig = KLAPPT - 6 < f < BUNT_AB                    # alle bleiben stehen und schauen
    # die Gäste tanzen
    for k, (x, wer) in enumerate(((7, "kind"), (17, "hase"))):
        h = 0 if ruhig else huepft(f + 5 * k, 2, 8)
        dx = 0 if ruhig else round(1.4 * math.sin(f * 0.2 + k))
        links = x > RX if ruhig else (f // 16 + k) % 2 == 0
        {"kind": kind, "hase": hase}[wer](bild, x + dx, 13 - h, f, links=links, froh=not ruhig, versatz=9 * k)
    roboter(bild, RX, 13, f)
    if not ruhig:
        note(bild, f, 23, 3, (255, 235, 120), 16)
        if f < FEUER:
            note(bild, f + 6, 47, 3, (120, 230, 255), 16)
    # die Maus klappt ihm die Brust auf und holt ein Herz
    if f < HOLT:
        mx = 70 - 26 * weich(f, KOMMT, KLAPPT - 4)
        links = True
    elif f < HINEIN:
        mx = 44 + 28 * (weich(f, HOLT, HOLT + 9) - weich(f, HOLT + 10, HINEIN - 6))
        links = f > HOLT + 10
    else:
        mx, links = 44, True
    huepf = huepft(f, 2, 7) if f > TANZT or KLAPPT + 2 < f < HOLT else huepft(f, 1, 4) if HOLT <= f < HINEIN - 6 else 0
    if f >= KOMMT:
        maus(bild, mx, 13 - huepf, f, links=links)
    if HOLT + 10 <= f < HINEIN:                         # sie trägt das Herz und legt es hinein
        q = weich(f, HINEIN - 6, HINEIN)
        x, y = bogen(q, mx - 1, 5, RX, 7, 1)
        herz(bild, round(x), round(y), (255, 60, 90))
    if LEER <= f < HOLT and (f // 5) % 2:               # leer! ein Fragezeichen
        for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
            bild.setze(46 + dx, 2 + dy, (255, 215, 0))
    if KLOPFT <= f < TANZT and (f - HINEIN) % 14 < 7:   # poch, poch
        for s in (-1, 1):
            bild.rechteck(RX + 8 * s, 6, 1, 3, (255, 110, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 188)
