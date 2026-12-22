"""Das Kind hält im Schneefall eine leere Eiswaffel hoch, Kugel um Kugel türmt sich der Schnee darin auf. Dann streicht das Nordlicht darüber und färbt sie rosa, grün und blau, und der Hund schleckt sie als Erster an."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import kind
from _form import mal
from _raffen import gerafft

NAME = "schneewaffel"
TITEL = "Die Schneewaffel"
MODELL = "Opus 5.6"

NACHT = (12, 18, 76)
WAFFEL, WAFFEL_D, WEISS, SCHATTEN = (240, 170, 80), (180, 105, 45), (255, 255, 255), (190, 205, 245)
SORTEN = (((255, 120, 190), (255, 195, 225)), ((90, 225, 150), (190, 255, 210)), ((90, 160, 255), (185, 220, 255)))
KUGELN = ((27, 7), (34, 7), (30.5, 3.6))                # Mitten der drei Kugeln
HUND = ["........aa..", "a.......aoao", "a......baaak", ".aaaaaabaaaa", ".aaaaaaaaa..", ".aaaaaaaa...", ".a.a...a.a.."]
LECKT = ["........aa..", ".a......aoao", "a......baaak", ".aaaaaabaaaa", ".aaaaaaaazz.", ".aaaaaaaa...", ".a.a...a.a.."]
HF = {"a": (255, 214, 150), "b": (180, 100, 50), "o": (24, 18, 44), "k": (24, 18, 44), "z": (255, 80, 120)}
WAECHST = (24, 52, 80)
LICHT, BUNT, HUND_T, SCHLECKT, LACHT, ENDE = 110, 128, 164, 184, 206, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def nordlicht(bild, f):
    """Ein breiter bunter Schleier zieht von links nach rechts über das Bild."""
    if not LICHT <= f < HUND_T + 10:
        return
    mitte = -14 + 92 * (f - LICHT) / (HUND_T + 10 - LICHT)
    for x in range(64):
        d = abs(x - mitte)
        if d < 13:
            y = round(1.2 * math.sin(x * 0.35 + f * 0.1))
            hoch = 9 if d < 8 else 6
            c = ((40, 170, 110), (60, 100, 210), (170, 60, 150))[(x // 5 + 90) % 3]
            for k in range(hoch):
                if bild.hole(x, 1 + y + k) == NACHT:
                    bild.setze(x, 1 + y + k, c if k < hoch - 3 else tuple(v // 2 for v in c))


def extra(bild, f, leer):
    nordlicht(bild, f)
    # Schneeflocken, dichter über der Waffel
    if f < LICHT + 6:
        for k in range(8):
            u = (f * 0.45 + k * 5.3) % 17
            x = (5, 13, 25, 31, 36, 44, 52, 60)[k] + round(math.sin(u * 0.6 + k))
            if u < 13.5:
                bild.setze(x, u, WEISS)
    # die Kugeln wachsen
    for n, (x, y) in enumerate(KUGELN):
        p = weich(f, WAECHST[n], WAECHST[n] + 26)
        if p > 0.05:
            r = 0.6 + 2.8 * p
            um = f >= BUNT + 9 * n
            c, h = SORTEN[n] if um else (WEISS, WEISS)
            yy = y + (3.4 - r) * (1 if n < 2 else 0.6)
            if n == 1 and f >= SCHLECKT + 8:            # der Hund hat genascht
                r -= 0.5 * weich(f, SCHLECKT + 8, SCHLECKT + 20)
            scheibe(bild, x, yy, r, c)
            if p > 0.8:
                bild.rechteck(round(x) - 2, round(yy) - 2, 2, 1, h)
                if not um:
                    bild.rechteck(round(x), round(yy) + 2, 2, 1, SCHATTEN)
    # die Waffel
    bild.rechteck(24, 9, 14, 1, WAFFEL)
    for k in range(5):
        h = (6, 5, 3, 2, 1)[k]
        for x in range(31 - h, 31 + h):
            bild.setze(x, 10 + k - (k > 3), WAFFEL_D if (x + k) % 3 == 0 else WAFFEL)
    # das Kind hält sie fest
    froh = f >= BUNT + 20
    kx = 14
    kind(bild, kx, 13 - (huepft(f, 1, 7) if froh and f < SCHLECKT or f > LACHT else 0), f, froh=froh)
    bild.rechteck(kx + 3, 11, 9, 1, (50, 130, 245))
    bild.rechteck(kx + 12, 11, 2, 1, (245, 200, 165))
    # der Hund kommt von rechts und schleckt
    if f >= HUND_T:
        p = weich(f, HUND_T, SCHLECKT - 2)
        x = 72 - 27 * p
        leckt = f >= SCHLECKT and (f - SCHLECKT) % 12 < 6 and f < LACHT + 26
        z = list(LECKT if leckt else HUND)
        if 0 < p < 1 and (f // 3) % 2:
            z[-1] = "..aa...aa..."
        y = 13 - (2 + (f // 2) % 2 if leckt else 0)     # er hüpft zur grünen Kugel hinauf
        mal(bild, x, y, z, HF, links=True)
        if f >= SCHLECKT + 14:                          # ein grüner Klecks auf der Nase
            bild.rechteck(round(x) - 6, y - 5, 1, 2, SORTEN[1][0])


bilder = gerafft(szene("kammer", [], [eff("frage", 8, 16, 20, 1), eff("ausruf", BUNT + 24, 12, 14, 0), eff("herz", LACHT, 24, 46, 3)], ende=ENDE, hinten=hinten, extra=extra), 220)
