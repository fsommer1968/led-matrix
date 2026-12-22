"""Ein kleiner Außerirdischer kommt mitten in der Silvesternacht geflogen, von allen Seiten zischen Raketen an ihm vorbei, erschrocken duckt er sich und schwenkt die weiße Fahne. Da winkt ihm das Kind mit einem Herzen zu, und seine Untertasse dreht sich und sprüht selbst ein Feuerwerk."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _raffen import gerafft
from _strahlen import strahlen

NAME = "weisse_flagge"
TITEL = "Die weiße Fahne"
MODELL = "Opus 5.6"

NACHT = (16, 20, 84)
METALL, METALL_H, METALL_D, GLAS, GRUEN, AUGE = (170, 180, 220), (225, 232, 255), (100, 110, 165), (110, 190, 240), (110, 235, 90), (16, 14, 40)
LICHTER = ((255, 80, 90), (255, 215, 70), (90, 225, 120), (90, 180, 255))
KOMMT, FAHNE, HERZ_T, SIEHT, TANZT, ENDE = 34, 92, 138, 156, 172, 254
# (Start, x, y des Platzens, Farbe): zischen links und rechts vorbei
RAKETEN = ((26, 48, 4, 0), (44, 19, 4, 1), (60, 53, 5, 2), (74, 19, 4, 3), (88, 58, 5, 0), (104, 19, 4, 1))
FARBEN = (((255, 215, 70), (255, 60, 80)), ((160, 240, 255), (60, 130, 255)), ((230, 255, 160), (70, 220, 110)), ((255, 220, 250), (255, 90, 210)))
UX, KX = 32, 9                                          # Untertasse, Kind


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def herz(bild, x, y, farbe=(255, 50, 100)):
    for dy, z in enumerate((".x.x.", "xxxxx", "xxxxx", ".xxx.", "..x..")):
        for dx, c in enumerate(z):
            if c == "x":
                bild.setze(x - 2 + dx, y + dy, farbe)
    bild.setze(x - 1, y + 1, (255, 190, 210))


def untertasse(bild, x, y, f, duckt, froh, dreht):
    """Untertasse mit Glaskuppel; y = Zeile der breiten Scheibe."""
    x, y = round(x), round(y)
    bild.rechteck(x - 3, y - 4, 7, 1, GLAS)             # Kuppel
    bild.rechteck(x - 4, y - 3, 9, 3, GLAS)
    bild.rechteck(x - 3, y - 3, 7, 3, (60, 110, 180))
    ky = y - (1 if duckt else 3)                        # der Außerirdische: Kopf mit großen Augen
    h = 1 if duckt else 3
    bild.rechteck(x - 2, ky, 5, h, GRUEN)
    if not duckt:
        lacht = froh and (f // 9) % 2 or f % 46 in (11, 12, 13)
        for s in (-1, 1):
            bild.rechteck(x + s, ky + (1 if lacht else 0), 1, 1 if lacht else 2, AUGE)
        bild.rechteck(x, ky + 2, 1, 1, (200, 50, 90) if froh else GRUEN)
    else:
        for s in (-1, 1):
            bild.setze(x + s, ky, AUGE)
    if not duckt:                                       # Fühler
        for s in (-2, 2):
            bild.setze(x + s, y - 5, GRUEN)
    bild.rechteck(x - 6, y, 13, 1, METALL_H)
    bild.rechteck(x - 8, y + 1, 17, 1, METALL)
    bild.rechteck(x - 5, y + 2, 11, 1, METALL_D)
    for k in range(5):                                  # Lämpchen laufen rundherum
        bild.setze(x - 6 + 3 * k, y + 1, LICHTER[(k + f // (2 if dreht else 6)) % 4])


def extra(bild, f, leer):
    froh = f >= TANZT
    duckt = 48 <= f < FAHNE - 4 and (f // 14) % 2 == 0 or FAHNE - 4 <= f < SIEHT
    # die Raketen: steigen, platzen, verglühen
    for t, x, y, c in RAKETEN:
        u = f - t
        if 0 <= u < 12:
            h = round(13 - (13 - y) * u / 12)
            for k, farbe in enumerate(((255, 255, 255), (255, 200, 60), (190, 100, 20))):
                if h + k < 14:
                    bild.setze(x, h + k, farbe)
        strahlen(bild, f, t + 12, x, y, FARBEN[c], 4 if x > 30 else 3, NACHT, 26)
    # die Untertasse schwebt herein, zittert, tanzt
    if f < KOMMT:
        x, y = 74 - (74 - UX) * weich(f, 4, KOMMT), 6 + 1.2 * math.sin(f * 0.25)
    elif f < SIEHT:
        x, y = UX + (f // 2) % 2 * (1 if duckt else 0), 6
    elif f < TANZT:
        x, y = UX, 6
    else:
        x, y = UX + 7 * math.sin((f - TANZT) * 0.12), 6 + 1.4 * math.sin((f - TANZT) * 0.24)
    if froh:                                            # sprüht rundherum selbst Funken
        for k in range(10):
            w = 2 * math.pi * k / 10 + f * 0.11
            for n in range(3):
                u = (f - TANZT + 5 * n) % 15
                if f - TANZT < 5 * n:
                    continue
                r = 6 + u * 1.1
                px, py = x + r * 1.25 * math.cos(w), y + r * 0.62 * math.sin(w)
                if py < 14:
                    bild.setze(px, py, LICHTER[(k + n) % 4] if u < 11 else tuple(v // 2 for v in LICHTER[(k + n) % 4]))
    untertasse(bild, x, y, f, duckt, froh or f >= SIEHT + 4, froh)
    if FAHNE <= f < SIEHT + 6:                          # die weiße Fahne kommt heraus und wird geschwenkt
        hoch = round(5 * weich(f, FAHNE, FAHNE + 8) * (1 - weich(f, SIEHT, SIEHT + 6)))
        neigt = round(1.6 * math.sin(f * 0.3)) if f > FAHNE + 8 else 0
        fx = round(x) + 8
        for k in range(hoch + 1):
            bild.setze(fx + neigt * k / 5, 6 - k, (240, 190, 110))
        if hoch > 2:
            for dy in range(4):
                for dx in range(6):
                    weht = 1 if (dx + f // 5) % 6 < 3 else 0
                    bild.setze(fx + 1 + neigt + dx, 6 - hoch + dy + weht - 1, (255, 255, 255))
    # das Kind unten: erst staunt es, dann hält es ein großes Herz hoch
    kx = KX
    zeigt = f >= HERZ_T
    kind(bild, kx, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh)
    if zeigt:
        p = weich(f, HERZ_T, HERZ_T + 8)
        y0 = 13 - (huepft(f, 2, 9) if froh else 0)
        if p > 0.3:
            herz(bild, kx, max(0, y0 - 8 - round(4 * p)))
    if FAHNE - 30 <= f < FAHNE - 16 or SIEHT <= f < SIEHT + 14:
        z = f >= SIEHT
        bild.rechteck(UX + 12 if not z else UX + 11, 0, 1, 3, (255, 215, 0))
        bild.setze(UX + 12 if not z else UX + 11, 4, (255, 215, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
