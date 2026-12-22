"""Im Weltall lässt der Saturn um Mitternacht seinen Ring kreisen wie einen Hula-Hoop-Reifen, der kleine Mond will es auch, doch der große Reifen rutscht ihm immer wieder herunter. Da schenkt ihm der Saturn einen kleinen, und beide tanzen zwischen den Sternen."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _figurinen import bogen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "hulasaturn"
TITEL = "Der Hula-Saturn"
MODELL = "Opus 5.6"

ALL_ = (12, 10, 52)
SATURN, SATURN_D, RING, RING_H = (250, 180, 90), (214, 130, 60), (120, 220, 255), (220, 246, 255)
MOND, MOND_D, KLEIN, KLEIN_H = (236, 238, 250), (180, 188, 220), (255, 110, 170), (255, 200, 225)
AUGE, MUND = (24, 16, 44), (200, 50, 80)
SX, SY, MX, MY = 17, 8, 49, 7
WILL, WIRFT, HAT, RUTSCHT1, NOCHMAL, RUTSCHT2, ZURUECK, DAHEIM, SCHENKT, FERTIG, ENDE = 40, 58, 72, 88, 104, 122, 138, 152, 162, 178, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL_)
        for x, y in ((3, 2), (33, 14), (4, 14)):
            b.setze(x, y, (170, 176, 230))


def reif(bild, x, y, rx, ry, neig, farben, halb):
    """Halber Reifen: halb = -1 hinten, 1 vorn; neig kippt ihn."""
    n = max(12, round(rx * 5))
    for k in range(n + 1):
        w = math.pi * k / n * halb
        dx, dy = rx * math.cos(w), ry * math.sin(w)
        bild.setze(x + dx, y + dy + dx * neig, farben[0] if halb < 0 or k % 9 > 1 else farben[1])


def gesicht(bild, x, y, art, f, weit=2):
    """Augen im Abstand weit von der Mitte und Mund; art: froh, traurig oder leer."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        if art == "froh" and weit < 3:                  # der kleine Mond strahlt mit rosa Backen
            bild.setze(x + 2 * s, y - 1, AUGE)
            bild.setze(x + 3 * s, y, (255, 160, 170))
        elif art == "froh" and (f // 12) % 3:           # lachende Bögen
            bild.setze(x + weit * s, y - 2, AUGE)
            bild.setze(x + (weit - 1) * s, y - 1, AUGE)
            bild.setze(x + (weit + 1) * s, y - 1, AUGE)
        else:
            bild.rechteck(x + weit * s, y - 2, 1, 2, AUGE)
    if art == "traurig":
        bild.rechteck(x - 1, y + 1, 3, 1, MUND)
        bild.setze(x - 2, y + 2, MUND)
        bild.setze(x + 2, y + 2, MUND)
    else:
        bild.rechteck(x - 1, y + 1, 3, 1, MUND)


def tanz(f, versatz=0.0):
    """Hüftschwung: (Ausschlag des Körpers, Neigung und Versatz des Reifens)."""
    w = f * 0.3 + versatz
    return 1.2 * math.sin(w), 0.13 * math.cos(w), -1.6 * math.sin(w), 0.7 * math.cos(w)


def extra(bild, f, leer):
    # wo ist der große Ring?
    s_tanzt = f < WIRFT or f >= DAHEIM
    d, neig, rx, ry = tanz(f)
    sx = SX + (d if s_tanzt else 0)
    # Mond: hüpft vor Verlangen, schwingt die Hüften
    m_tanzt = HAT <= f < RUTSCHT1 or NOCHMAL <= f < RUTSCHT2 or f >= FERTIG
    md, mneig, mrx, mry = tanz(f, 1.5)
    mx = MX + (md if m_tanzt else 0)
    my = MY - (abs(math.sin(f * 0.3)) * 2 if WILL <= f < WIRFT else 0)
    ring = None                                         # (x, y, rx, ry, Neigung)
    if s_tanzt:
        ring = (sx + rx, SY + 1 + ry, 11, 2.6, neig)
    elif f < HAT:
        x, y = bogen((f - WIRFT) / (HAT - WIRFT), SX, SY + 1, MX, MY + 1, 5)
        ring = (x, max(2, y), 11, 2.6, 0.1 * math.sin(f))
    elif f < ZURUECK:                                   # beim Mond: ein paar Schwünge, dann rutscht er
        if f >= NOCHMAL - 8:
            hoch = 1 - weich(f, RUTSCHT2, RUTSCHT2 + 8)
            hebt = weich(f, NOCHMAL - 8, NOCHMAL)
            y = MY + 1 + 7 * (1 - hebt) if f < NOCHMAL else MY + 1 + 7 * (1 - hoch)
            y += 0.12 * max(0, min(f, RUTSCHT2) - NOCHMAL)
        else:
            y = MY + 1 + 0.15 * max(0, min(f, RUTSCHT1) - HAT) + 5 * weich(f, RUTSCHT1, RUTSCHT1 + 8)
        ring = (mx + (mrx if m_tanzt else 0), min(13, y), 11, 2, mneig if m_tanzt else 0)
    else:
        x, y = bogen((f - ZURUECK) / (DAHEIM - ZURUECK), MX, 13, SX, SY + 1, 6)
        ring = (x, max(2, y), 11, 2.6, 0.1 * math.sin(f))
    klein_ = None
    if SCHENKT <= f < FERTIG:
        x, y = bogen((f - SCHENKT) / (FERTIG - SCHENKT), SX, SY, MX, MY + 1, 5)
        klein_ = (x, max(2, y), 6.4, 1.8, 0.1 * math.sin(f))
    elif f >= FERTIG:
        klein_ = (mx + 0.7 * mrx, MY + 1 + 0.6 * mry, 6.4, 1.8, mneig * 1.2)
    # Funken um Mitternacht
    for k, (x, y) in enumerate(((33, 5), (60, 3), (33, 10), (60, 13), (33, 4))):
        strahlen(bild, f, FERTIG + 4 + 13 * k, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[k % 3], 4 if x < 50 else 3, ALL_, 24)
    # hintere Hälften, Körper, vordere Hälften
    for r, farben in ((ring, (RING, RING_H)), (klein_, (KLEIN, KLEIN_H))):
        if r:
            reif(bild, *r, farben, -1)
    scheibe(bild, sx, SY, 5.2, SATURN)
    for y, b in ((-3, 3), (3, 4)):
        bild.rechteck(round(sx) - b, SY + y, 2 * b + 1, 1, SATURN_D)
    lacht = f >= DAHEIM or RUTSCHT1 <= f < NOCHMAL
    gesicht(bild, sx, SY - 1, "froh" if lacht or s_tanzt else "", f, 3)
    scheibe(bild, mx, my, 3.6, MOND)
    bild.setze(mx - 2, my + 3, MOND_D)
    bild.setze(mx + 3, my - 2, MOND_D)
    traurig = RUTSCHT1 <= f < NOCHMAL - 8 or RUTSCHT2 <= f < SCHENKT + 8
    gesicht(bild, mx, my, "traurig" if traurig else "froh" if m_tanzt and f >= FERTIG else "", f)
    for r, farben in ((ring, (RING, RING_H)), (klein_, (KLEIN, KLEIN_H))):
        if r:
            reif(bild, *r, farben, 1)


bilder = gerafft(szene("kammer", [], [eff("ausruf", WILL, 14, 58, 0), eff("frage", RUTSCHT1 + 4, 16, 58, 0), eff("herz", FERTIG + 2, 22, 41, 3)], ende=ENDE, hinten=hinten, extra=extra), 253)
