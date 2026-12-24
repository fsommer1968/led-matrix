"""Hinter dem Hügel geht die Sonne auf, und die frierende Maus wärmt sich. Da geht daneben noch eine zweite auf, genauso golden und mit Strahlen ringsherum, und die Maus wundert sich. Die zweite macht die Augen auf und gähnt mit weit offenem Maul, denn es ist der Löwe mit seiner Mähne, der auch in die Sonne wollte."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import zu

NAME = "zweite_sonne"
TITEL = "Zwei Sonnen am Morgen"
MODELL = "Opus 5.6"

HIMMEL = (60, 116, 206)
GOLD, STRAHL, DUNKEL = (255, 214, 60), (255, 146, 30), (60, 26, 40)
AUF1, OBEN1, AUF2, OBEN2, WACH, GAEHNT, ZUGEKLAPPT, FROH, ENDE = 10, 52, 74, 118, 136, 158, 184, 198, 256
X1, X2 = 14, 48


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def scheibchen(b, x, y, f, gross=1.0):
    """Goldene Scheibe mit gezacktem Strahlenkranz – so sieht die Sonne aus und auch der Löwe."""
    x, y = round(x), round(y)
    for py in range(y - 9, y + 10):
        for px in range(x - 9, x + 10):
            r, w = math.hypot(px - x, py - y), math.atan2(py - y, px - x)
            if r <= 4.2 + (0.9 + 2.0 * abs(math.cos(4 * w + (0.2 if (f // 8) % 2 else 0)))) * gross:
                b.setze(px, py, STRAHL)
    scheibe(b, x, y, 4.2, GOLD)


def sonne(b, x, y, f, froh):
    scheibchen(b, x, y, f)
    x, y = round(x), round(y)
    for s in (-1, 1):
        if froh and (f // 11) % 2 or zu(f, 50, 14):
            b.rechteck(x + 2 * s - (s < 0), y - 1, 2, 1, DUNKEL)
        else:
            b.rechteck(x + 2 * s, y - 2, 1, 2, DUNKEL)
    b.rechteck(x - 1, y + 2, 3, 1, (230, 60, 60))
    b.setze(x - 2, y + 1, (230, 60, 60))
    b.setze(x + 2, y + 1, (230, 60, 60))


def loewe(b, x, y, f, augen="ohne", maul="ohne"):
    scheibchen(b, x, y, f)
    x, y = round(x), round(y)
    if augen != "ohne":
        for s in (-1, 1):                               # runde Ohren in der Mähne
            b.rechteck(x + 5 * s - (s < 0), y - 5, 2, 2, (190, 90, 30))
    if augen in ("zu", "froh") or augen == "auf" and zu(f, 50, 14):
        for s in (-1, 1):
            b.setze(x + 2 * s, y - 1, DUNKEL)
            b.setze(x + s, y - 2, DUNKEL)
            b.setze(x + 3 * s, y - 2, DUNKEL)
    elif augen == "auf":
        for s in (-1, 1):
            b.rechteck(x + 2 * s, y - 2, 1, 2, DUNKEL)
    if maul == "ohne":
        return
    if maul == "auf":
        scheibe(b, x, y + 2, 2.3, (170, 20, 50))
        b.rechteck(x - 1, y + 3, 3, 1, (255, 130, 150))
        b.rechteck(x - 1, y, 3, 1, DUNKEL)
    else:
        b.rechteck(x - 2, y + 1, 5, 2, (255, 246, 220))
        b.rechteck(x - 1, y + 3, 3, 1, (255, 246, 220))
        b.rechteck(x - 1, y, 3, 1, DUNKEL)
        b.setze(x, y + 1, DUNKEL)
        b.rechteck(x - 1, y + 2, 3, 1, (170, 40, 60))


def hoehe(x):
    return 13.4 - 2.6 * abs(math.sin((x + 3) * math.pi / 34))


def extra(bild, f, leer):
    froh = f >= FROH
    y1 = wegpunkt(f, ((AUF1, 22), (OBEN1, 7)))
    sonne(bild, X1, y1, f, f > OBEN1 + 10)
    # die zweite „Sonne“
    y2 = wegpunkt(f, ((AUF2, 22), (OBEN2, 7)))
    if f < WACH:
        augen, maul = "ohne", "ohne"
    elif f < WACH + 10:
        augen, maul = "zu", "zu"
    elif f < GAEHNT:
        augen, maul = "auf", "zu"
    elif f < ZUGEKLAPPT:
        augen, maul = "zu", "auf"
    else:
        augen, maul = "froh" if froh and (f // 11 + 1) % 2 else "auf", "zu"
    if f >= AUF2:
        loewe(bild, X2, y2, f, augen, maul)
    # der Hügel davor
    for x in range(64):
        h = round(hoehe(x))
        bild.rechteck(x, h, 1, 14 - h, (210, 224, 255))
        bild.rechteck(x, h, 1, 1, (250, 252, 255))
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # die Maus dazwischen
    zittert = (f // 2) % 2 if f < OBEN1 - 4 else 0
    mx = 31
    hop = huepft(f, 2, 9) if froh or OBEN1 <= f < OBEN1 + 18 else 0
    links = OBEN1 - 20 < f < AUF2 + 16
    maus(bild, mx + zittert, 13 - hop, f, links=links, schal=(230, 60, 110))
    if AUF2 + 24 <= f < WACH:
        frage(bild, 31, 1, (255, 240, 120))
    if WACH + 4 <= f < GAEHNT:
        ausruf(bild, 32, 1, (255, 240, 120))
    if froh:
        herzchen(bild, 31, 1 + (f // 10) % 2, (255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
