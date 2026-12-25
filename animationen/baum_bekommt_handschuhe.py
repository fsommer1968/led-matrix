"""Der alte Baum hat alle Blätter verloren, und nun zittert er im Schnee mit seinen kahlen Ästen. Da bringt ihm die Maus Handschuhe, einen roten, einen gelben, einen blauen und einen grünen, und wirft auf jeden Ast einen. Dem Baum wird warm, und er winkt mit allen vier Händen zugleich."""
import math

from szene import szene
from _form import mal, strich
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "baum_bekommt_handschuhe"
TITEL = "Der Baum bekommt Handschuhe"
MODELL = "Opus 5.6"

HIMMEL = (22, 36, 112)
RINDE, RINDE_D, K = (196, 128, 82), (140, 84, 58), (44, 20, 40)
MX = 32                                                 # Mitte des Stamms
#        Äste: Ansatz am Stamm, Ellbogen, Hand (von der Mitte aus); erst die linken, dann die rechten
AESTE = [((-3, 10), (-10, 10), (-16, 8)), ((-3, 4), (-7, 4), (-11, 3)), ((3, 10), (10, 10), (16, 8)), ((3, 4), (7, 4), (11, 3))]
FARBEN = ((255, 70, 90), (255, 214, 60), (90, 190, 255), (120, 230, 120))
ZITTERT, KOMMT, WUERFE, WECHSELT, WARM, ENDE = 10, 34, (66, 92, 156, 182), (104, 146), 200, 304
HAND = [".ccc..", "cccc..", "cccc.c", "cccccc", ".cccc.", ".www.."]


def handschuh(b, x, y, c, links):
    """Fäustling mit Daumen, 6 breit und 6 hoch, um (x, y); links = der Daumen zeigt nach links."""
    mal(b, x, y + 2, HAND, {"c": c, "w": (255, 255, 255)}, links)


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (60, 3)), HIMMEL)
    warm = f >= WARM
    x = MX + ((f // 2) % 2 if ZITTERT <= f < WUERFE[0] + 12 else 0)
    for k in range(6):                                  # ein paar Flocken
        bild.setze((k * 23 + f // 2) % 66 - 1, (k * 7 + f * 0.4) % 16 - 1, (226, 234, 255))
    haende = []
    for k, (a, e, h) in enumerate(AESTE):
        winkt = round(1.4 * math.sin(f * 0.45 + 1.5 * k)) if warm else 0
        hx, hy, s = x + h[0] + winkt, h[1], -1 if h[0] < 0 else 1
        strich(bild, [(x + a[0] - (s > 0), a[1]), (x + e[0], e[1])], RINDE, 2)
        strich(bild, [(x + e[0], e[1]), (hx, hy)], RINDE, 1)
        haende.append((hx, hy))
        if f < WUERFE[k] + 14:                          # kahle Zweiglein
            bild.setze(hx + s, hy - 1, RINDE)
            bild.setze(hx - s, hy - 2, RINDE)
            bild.setze(hx, hy - 1, RINDE)
    for r in range(12):                                 # der Stamm, unten breiter
        h = 4 + (r == 11)
        bild.rechteck(x - h, 2 + r, 2 * h + 1, 1, RINDE)
        bild.setze(x + h, 2 + r, RINDE_D)
    bild.rechteck(x - 5, 1, 11, 1, (246, 249, 255))     # Schneehaube
    bild.rechteck(x - 3, 0, 7, 1, (246, 249, 255))
    blick = 0 if f < KOMMT or warm else -1 if f < WECHSELT[0] + 20 else 1
    for s in (-1, 1):                                   # Gesicht
        ax = x + 2 * s - (s < 0)
        if zu(f, 52, 14) or warm and (f // 10) % 2:
            bild.rechteck(ax, 5, 2, 1, K)
        else:
            bild.rechteck(ax, 4, 2, 2, (255, 255, 255))
            bild.rechteck(ax + (blick > 0 or not blick and s < 0), 4, 1, 2, K)
    m = (130, 36, 50)
    if f >= WUERFE[1] + 14:
        bild.rechteck(x - 1, 8, 3, 1, m)
        bild.setze(x - 2, 7, m)
        bild.setze(x + 2, 7, m)
    else:                                               # er schaut traurig
        bild.rechteck(x - 1, 7, 3, 1, m)
        bild.setze(x - 2, 8, m)
        bild.setze(x + 2, 8, m)
    # die Maus wirft erst links, läuft dann vorn vorbei und wirft rechts
    mx = wegpunkt(f, ((KOMMT, -8), (WUERFE[0] - 8, 6), (WECHSELT[0], 6), (WECHSELT[1], 58)))
    geht = KOMMT <= f < WUERFE[0] - 8 or WECHSELT[0] <= f < WECHSELT[1]
    rechts = f >= WECHSELT[1]
    wirft = any(t - 3 <= f < t + 5 for t in WUERFE)
    hop = (f // 4) % 2 if geht else 2 if wirft else huepft(f, 2, 10) if warm else 0
    if f >= KOMMT:
        maus(bild, mx, 13 - hop, f, links=rechts, schal=(255, 130, 220))
    naechster = sum(f >= t for t in WUERFE)
    for k in range(4):
        t, zur_mitte = WUERFE[k], AESTE[k][2][0] > 0
        hx, hy = haende[k]
        if f < t:
            if k == naechster and f >= KOMMT and (k == 0 or f >= WUERFE[k - 1] + 14) and not (WECHSELT[0] <= f < WECHSELT[1]):
                handschuh(bild, round(mx), 5 - hop, FARBEN[k], zur_mitte)       # sie hält ihn hoch
        elif f < t + 14:
            px, py = wurf((f - t) / 14, mx, 4, hx, hy, 1)
            handschuh(bild, round(px), max(3, round(py)), FARBEN[k], zur_mitte)
        else:
            handschuh(bild, hx, max(3, hy), FARBEN[k], zur_mitte)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
