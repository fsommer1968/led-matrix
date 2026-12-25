"""Eine kleine Blume ist viel zu früh aufgewacht und zittert im Schnee. Da nimmt der Schneemann seinen Hut ab und stülpt ihn über sie. Die Nacht vergeht, und am Morgen hebt sich der Hut höher und höher, denn darunter ist sie groß und gelb geworden, und nun wirft sie ihm den Hut zurück auf den Kopf."""
from szene import szene
from _buehne import scheibe
from _gestalten import wurf
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "hut_fuer_die_blume"
TITEL = "Ein Hut für die Blume"
MODELL = "Opus 5.6"

ABEND, NACHT, MORGEN = (84, 100, 196), (24, 34, 104), (112, 176, 240)
SCHNEE, WEISS, SCHATTEN, K = (240, 244, 255), (252, 253, 255), (170, 190, 240), (30, 22, 60)
SX, BX = 13, 38                                         # Schneemann und Blume
WIRFT, SITZT, DUNKEL, TAG, WAECHST, GROSS, ZURUECK, DA, ENDE = 56, 72, 92, 138, 146, 196, 226, 244, 312
HF = {"h": (120, 60, 200), "o": (255, 190, 60)}


def hut(b, x, y):
    b.rechteck(round(x) - 2, round(y) - 3, 5, 3, HF["h"])
    b.rechteck(round(x) - 2, round(y) - 1, 5, 1, HF["o"])
    b.rechteck(round(x) - 4, round(y), 9, 1, HF["h"])


def schneemann(b, f, froh, blick, arm):
    b.rechteck(SX - 4, 8, 9, 6, WEISS)                  # Bauch und Kopf
    b.rechteck(SX - 5, 9, 11, 4, WEISS)
    b.rechteck(SX - 4, 13, 9, 1, SCHATTEN)
    b.rechteck(SX - 3, 3, 7, 5, WEISS)
    b.rechteck(SX - 4, 4, 9, 3, WEISS)
    b.rechteck(SX - 3, 8, 7, 1, (236, 50, 70))          # Schal
    b.rechteck(SX + 3, 9, 1, 2, (236, 50, 70))
    for y in (10, 12):
        b.setze(SX, y, (70, 90, 190))
    if zu(f, 54, 20) or froh and (f // 9) % 2:
        for s in (-2, 2):
            b.setze(SX + s + blick, 4, SCHATTEN)
    else:
        for s in (-2, 2):
            b.setze(SX + s + blick, 4, K)
    b.rechteck(SX + blick, 5, 3, 1, (255, 130, 30))     # Möhre
    if froh:
        b.rechteck(SX - 1 + blick, 7, 3, 1, (226, 70, 90))
    # zwei Arme aus Zweigen
    for s in (-1, 1):
        hoch = arm if s > 0 else 0
        b.linie(SX + 6 * s, 10, SX + 8 * s, 9 - 4 * hoch, (190, 126, 84))
        b.setze(SX + 9 * s, 8 - 4 * hoch, (190, 126, 84))


def blume(b, f, hoch, wackelt):
    """Gelbe Blume mit Gesicht; hoch 0 bis 1 = klein bis groß."""
    x = BX + wackelt
    my = round(12 - 5 * hoch)
    b.rechteck(BX, my, 1, 14 - my, (40, 170, 80))
    if hoch > 0.5:
        b.rechteck(BX + 1, 12, 2, 1, (70, 210, 100))
        b.rechteck(BX - 2, 11, 2, 1, (70, 210, 100))
    if hoch < 0.35:
        b.rechteck(x - 1, my - 1, 3, 1, (255, 214, 60)) # noch ganz klein
        b.rechteck(x, my - 2, 1, 3, (255, 214, 60))
        b.setze(x, my - 1, (255, 130, 40))
        b.setze(BX + 1, 13, (70, 210, 100))
        return
    for dx, dy in ((0, -3), (0, 3), (-3, 0), (3, 0), (-2, -2), (2, -2), (-2, 2), (2, 2)):
        r = 0.6 + 0.8 * hoch
        scheibe(b, x + dx * hoch, my + dy * hoch, r, (255, 206, 50))
    scheibe(b, x, my, 2.3 * hoch, (255, 246, 190))
    if hoch > 0.9:
        if zu(f, 50, 8) or f >= DA and (f // 9) % 2:
            b.setze(x - 1, my, (200, 130, 60))
            b.setze(x + 1, my, (200, 130, 60))
        else:
            b.setze(x - 1, my, K)
            b.setze(x + 1, my, K)
        b.rechteck(x - 1, my + 1, 3, 1, (236, 90, 80))


def extra(bild, f, leer):
    p = 0 if f < DUNKEL else (f - DUNKEL) / 20 if f < DUNKEL + 20 else 1 if f < TAG else 1 - (f - TAG) / 18 if f < TAG + 18 else 0
    himmel = himmelsfarbe((ABEND, NACHT), p) if f < TAG else himmelsfarbe((MORGEN, NACHT), p)
    if f > ENDE - 16:                                   # Anfang und Schluss sehen gleich aus
        himmel = himmelsfarbe((ABEND, MORGEN), (ENDE - 6 - f) / 10)
    for e, h in ((bild, himmel), (leer, ABEND)):
        e.rechteck(0, 0, 64, 14, h)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    if p > 0.6:
        for x, y in ((27, 2), (49, 5), (58, 1), (32, 6)):
            bild.setze(x, y, (220, 226, 255))
    if TAG + 6 <= f <= ENDE - 10:                       # die Sonne geht auf
        y = wegpunkt(f, ((TAG + 6, 18), (TAG + 40, 3)))
        scheibe(bild, 58, y, 3.3, (255, 220, 70))
    if f < TAG:                                         # es schneit
        for k in range(9):
            bild.setze((k * 23 + f // 3) % 66 - 1, (k * 7 + f * 0.4) % 16 - 1, WEISS)
    arm = 1 if WIRFT - 14 <= f < WIRFT + 6 else 0
    schneemann(bild, f, SITZT <= f < DUNKEL + 10 or f >= DA, 1 if f < DA + 10 else 0, arm)
    hoch = wegpunkt(f, ((WAECHST, 0), (GROSS, 1)))
    zittert = (f // 2) % 2 if f < WIRFT + 10 else 0
    wackelt = (0, -1, 0, 1)[(f // 3) % 4] if ZURUECK - 14 <= f < ZURUECK else 0
    if f < SITZT or f >= WAECHST:
        blume(bild, f, hoch, zittert + wackelt)
    if f < WIRFT - 14:
        hut(bild, SX, 3)
    elif f < WIRFT:                                     # er hebt ihn mit dem Zweigarm hoch
        q = (f - WIRFT + 14) / 14
        hut(bild, SX + 9 * q, 3)
    elif f < SITZT:
        x, y = wurf((f - WIRFT) / (SITZT - WIRFT), SX + 9, 3, BX, 13, 0.4)
        hut(bild, x, max(3, y))
    elif f < ZURUECK:
        hut(bild, BX + wackelt, 13 - round(10 * hoch))
    elif f < DA:
        x, y = wurf((f - ZURUECK) / (DA - ZURUECK), BX, 3, SX, 3, 0)
        hut(bild, x, y)
    else:
        hut(bild, SX, 3)
    if f >= DA + 6:
        herzchen(bild, 26, 6 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
