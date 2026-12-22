"""Nur der Mond hat kein Geschenk bekommen, da schickt ihm die Maus ein Päckchen an einem Luftballon hinauf, darin sind zwei Ringelsocken. Der Mond schaut ratlos, denn er hat ja keine Füße, dann zieht er sie über seine beiden Spitzen und spaziert vergnügt über den Himmel."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import huepft, weich
from _figurinen import bogen, paket
from _form import strich
from _gestalten import maus
from _raffen import gerafft

NAME = "mondsocken"
TITEL = "Socken für den Mond"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (18, 22, 88), (225, 232, 250), (120, 136, 192)
GELB, GELB_H, K = (255, 220, 90), (255, 244, 170), (70, 40, 60)
ROT, WEISS = (240, 40, 60), (255, 255, 255)
MX, MY, R, RI, AB = 45, 7, 6.6, 5.6, 4.6                # Mond: Mitte, Halbmesser außen/innen, Abstand der Aussparung
STEIGT, OFFEN, RATLOS, ZIEHT, DREHT, GEHT, ENDE = 34, 84, 100, 128, 150, 166, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((22, 2), (30, 8), (60, 3), (57, 13), (20, 12), (3, 1)):
            b.setze(x, y, (160, 165, 220))
        for k, w in enumerate((14, 17, 19)):            # Hügel, auf dem die Maus wohnt
            b.rechteck(0, 13 + k, w, 1, SCHNEE if k == 0 else SCHATTEN)
        for k in range(5):                              # kleines Christbäumchen
            b.rechteck(3 - k // 2, 7 + k, 1 + 2 * (k // 2), 1, (0, 140, 60))
        b.setze(3, 6, (255, 215, 60))
        b.rechteck(3, 12, 1, 1, (150, 90, 50))
        for x, y, c in ((3, 9, (255, 60, 80)), (2, 11, (255, 215, 60)), (4, 11, (90, 170, 255))):
            b.setze(x, y, c)


def spitzen(cx, cy, richtung):
    """Die beiden Spitzen der Sichel, die Öffnung zeigt nach richtung."""
    a = (R * R - RI * RI + AB * AB) / (2 * AB)
    w = math.acos(max(-1, min(1, a / R)))
    return [(cx + (R - 0.6) * math.cos(richtung + s * w), cy + (R - 0.6) * math.sin(richtung + s * w)) for s in (-1, 1)]


def mond(bild, cx, cy, richtung, f, laune, socken, blick=(0, 0)):
    """Sichel mit Gesicht im dicken Teil; laune: traurig, ratlos, froh."""
    ox, oy = cx + AB * math.cos(richtung), cy + AB * math.sin(richtung)
    for y in range(16):
        for x in range(int(cx - 8), int(cx + 9)):
            if math.hypot(x - cx, y - cy) <= R + 0.15 and math.hypot(x - ox, y - oy) > RI:
                rand = math.hypot(x - cx, y - cy) > R - 1.2
                bild.setze(x, y, GELB if rand else GELB_H)
    # Gesicht: senkrecht zur Öffnung, immer aufrecht
    gx, gy = cx - 4.0 * math.cos(richtung), cy - 4.0 * math.sin(richtung)
    quer = abs(math.cos(richtung)) > 0.7
    if quer:
        augen = ((gx - 0.7, gy - 2), (gx + 1.3, gy - 2))
        mund = [(gx, gy + 1), (gx + 1, gy + 1)]
    else:
        augen = ((gx - 2, gy), (gx + 2, gy))
        mund = [(gx - 1, gy + 1), (gx, gy + 2), (gx + 1, gy + 1)]
    blinzelt = f % 50 in (10, 11, 12)
    for x, y in augen:
        if not blinzelt:
            bild.setze(x + blick[0], y + blick[1], K)
    if laune == "traurig":
        mund = [(gx, gy + 1), (gx + 1, gy + 1), (gx + 2, gy + 2)] if quer else mund
    elif laune == "froh" and quer:
        mund = [(gx, gy + 1), (gx + 1, gy + 1), (gx + 2, gy)]
    for x, y in mund:
        bild.setze(x, y, (200, 60, 80))
    for n, (x, y) in enumerate(spitzen(cx, cy, richtung)):
        if socken > n:
            socke(bild, x, y, richtung, n, f)


def socke(bild, x, y, richtung, n, f, los=False):
    """Kleine Ringelsocke; der Schaft folgt der Spitze, der Fuß zeigt nach rechts."""
    x, y = round(x), round(y)
    if los:                                             # schwebt noch: größer, damit man die Socke erkennt
        for k in range(5):
            bild.rechteck(x - 1, y - 2 + k, 3 if k < 3 else 5, 1, WEISS if k % 2 else ROT)
        return
    if abs(math.cos(richtung)) > 0.7:       # an der waagerechten Sichel: Schaft quer, Fuß nach außen
        for k in range(3):
            bild.rechteck(x - 1 + k, y - 1, 1, 3, ROT if k % 2 else WEISS)
        s = -1 if n == 0 else 1
        bild.rechteck(x + 1, y + (2 if s > 0 else -2), 1, 1, ROT)
    else:
        for k in range(3):
            bild.rechteck(x - 1, y - 1 + k, 3, 1, WEISS if k % 2 else ROT)
        bild.setze(x + 2, y + 1, ROT)


def extra(bild, f, leer):
    # der Mond
    richtung, cx, cy, socken, laune, blick = 0.0, MX, MY, 0, "traurig", (0, 0)
    if f >= STEIGT + 20:
        laune = "ratlos"
    if f >= ZIEHT + 8:
        socken = 1
    if f >= ZIEHT + 18:
        socken, laune = 2, "froh"
    if f >= DREHT:                                      # er dreht sich, bis die Spitzen nach unten zeigen wie Beine
        richtung = math.pi / 2 * weich(f, DREHT, GEHT)
        cy = MY + 0.4 * weich(f, DREHT, GEHT)
    if f >= GEHT + 6:                                   # und spaziert los, hin und her
        w = (f - GEHT - 6) * 0.055
        cx = MX - 9 * math.sin(w)
        richtung = math.pi / 2 + 0.24 * math.sin(f * 0.42)
        cy = MY - abs(math.sin(f * 0.42)) * 0.8
    mond(bild, cx, cy, richtung, f, laune, socken, blick)
    if f < STEIGT and f > 10 and f % 26 < 18:           # eine Träne
        bild.setze(MX - 6, 7 + (f % 26) // 4, (150, 220, 255))
    # die Maus, der Ballon und das Päckchen
    froh = f >= DREHT
    maus(bild, 11, 12 - (huepft(f, 2, 9) if froh else 0), f, schal=(255, 80, 110), zu_=froh and (f // 9) % 2 == 1)
    if f < OFFEN:
        p = weich(f, STEIGT, OFFEN - 8)
        px, py = 16 + (MX - 16 - 13) * p, 12 - 1.5 * p
        if f < STEIGT:
            py = 12
        s = round(math.sin(f * 0.15)) if f > STEIGT else 0
        bild.rechteck(round(px) - 1 + s, round(py) - 10, 4, 4, (255, 120, 50))
        bild.rechteck(round(px) + s, round(py) - 11 if py > 11 else 0, 2, 1, (255, 120, 50))
        bild.setze(round(px) - 1 + s, round(py) - 10, (255, 200, 140))
        strich(bild, [(px + s, py - 6), (px, py - 4)], (220, 225, 255))
        paket(bild, px, py, 5, 4, (110, 200, 120), (255, 240, 130))
    elif f < DREHT:
        px, py = MX - 13, 10
        if f < OFFEN + 8:                               # es springt auf
            for k in range(6):
                w = k * math.pi / 3
                q = 2 + (f - OFFEN) * 0.5
                bild.setze(px + q * math.cos(w), py - 2 + q * math.sin(w), (255, 240, 130))
        for n in range(2):                              # zwei Socken schweben davor
            t = ZIEHT + 10 * n
            zx, zy = spitzen(MX, MY, 0)[n]
            if f < t:
                y0 = (3, 10)[n] + round(0.7 * math.sin(f * 0.2 + n * 2))
                x0 = px + 1 if f >= OFFEN + 6 else px
                socke(bild, x0, y0 if f >= OFFEN + 6 else 8, 1.6, n, f, True)
            elif f < t + 10:
                x, y = bogen((f - t) / 9, px, (3, 10)[n], zx, zy, 1.5 if n == 0 else -1)
                socke(bild, x, y, 1.6, n, f, True)
        if RATLOS <= f < ZIEHT - 2:
            frage(bild, 55, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
