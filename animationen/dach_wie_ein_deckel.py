"""Das Haus der Maus ist so klein, dass der Weihnachtsmann mit seinem Päckchen nicht durch den Schornstein kommt. Er probiert es zweimal, und beide Male springt es wieder heraus. Da hebt er einfach das ganze Dach ab wie einen Deckel, stellt es sich auf den Kopf und legt ihr das Päckchen leise ans Bett."""
from szene import szene
from _beiwerk import frage
from _gestalten import MAUS, MF, huepft, wurf
from _form import mal
from _krabbelkiste import LICHT, WAND, dach, kleinsanta
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import platzer
from _zettelkasten import paeckchen

NAME = "dach_wie_ein_deckel"
TITEL = "Das Dach als Hut"
MODELL = "Opus 5.6"

HX, SX = 49, 26
KOMMT, WIRFT1, WIRFT2, RATLOS, HEBT, HUT, LEGT, LIEGT, ZURUECK, ZU, FROH, ENDE = 6, 40, 68, 94, 122, 146, 156, 174, 190, 210, 216, 266
GRUEN, WEISS = (50, 190, 96), (255, 255, 255)
FLUG, PRALL = 12, 24


def hinten(bild, f, leer):
    winternacht(bild, leer, ((7, 3), (61, 1)))


def zimmerchen(b, f):
    """Das Haus ohne Dach: Lichterschein, Bett und Maus."""
    b.rechteck(HX - 10, 8, 21, 6, WAND)
    b.rechteck(HX - 9, 8, 19, 6, LICHT)
    b.rechteck(HX - 8, 12, 9, 2, (250, 252, 255))       # Bett mit blauer Decke
    b.rechteck(HX - 8, 11, 3, 1, (250, 252, 255))
    wach = f >= LIEGT + 4
    mal(b, HX - 6, 12 if not wach else 11, [z[:5] for z in MAUS[:4]], {**MF, "k": MF["k"] if wach else (120, 124, 160)})
    b.rechteck(HX - 4, 11, 5, 2, (90, 110, 255))
    b.rechteck(HX - 8, 13, 9, 1, (190, 120, 90))


def extra(bild, f, leer):
    offen = HEBT + 6 <= f < ZU
    froh = f >= FROH
    if offen or HEBT <= f < ZU:
        zimmerchen(bild, f)
    else:                                               # geschlossen: Wand, Fenster und Tür
        bild.rechteck(HX - 10, 8, 21, 6, WAND)
        bild.rechteck(HX - 7, 9, 5, 4, LICHT)
        bild.rechteck(HX + 2, 9, 4, 5, (206, 128, 76))
        if froh:
            mal(bild, HX - 5 + 0.5, 12, [z[:5] for z in MAUS[:4]], MF, True)
    # das Dach
    if f < HEBT:
        dx, dy = HX, 7
    elif f < HUT:
        p = (f - HEBT) / (HUT - HEBT)
        dx, dy = HX + (SX - HX) * max(0, p - 0.25) / 0.75, 7 - 2 * min(1, p * 4)
    elif f < ZURUECK:
        dx, dy = SX, 5
    else:
        p = min(1, (f - ZURUECK) / (ZU - ZURUECK))
        dx, dy = SX + (HX - SX) * min(1, p / 0.75), 5 + 2 * max(0, p * 4 - 3)
    dach(bild, dx, dy, 23, 4, schornstein=5)
    # der kleine Weihnachtsmann
    sx = wegpunkt(f, ((KOMMT, -8), (WIRFT1 - 10, SX), (HEBT - 14, SX), (HEBT - 4, SX + 8), (HEBT + 6, SX + 8), (HUT, SX), (ZURUECK, SX), (ZU - 6, SX + 8), (ZU + 2, SX + 8), (FROH + 10, SX), (ENDE - 6, SX - 4)))
    laeuft = f < WIRFT1 - 10 or HEBT - 14 <= f < HEBT - 4 or ZU + 2 <= f < FROH + 10
    kleinsanta(bild, sx, 13 - (huepft(f, 1, 9) if froh else 0), f, geht=laeuft, froh=froh, arme=1 if HEBT - 4 <= f < HUT - 6 or ZURUECK + 4 <= f < ZU + 2 else 0)
    # das Päckchen: zweimal passt es nicht durch den Schornstein
    kx, ky = HX + 5, 2                                  # oben auf dem Schornstein
    if f < WIRFT1:
        px, py = sx + 7, 13
    elif f < RATLOS:
        u = (f - WIRFT1) % (WIRFT2 - WIRFT1) if f < WIRFT2 else f - WIRFT2
        if u < FLUG:
            px, py = wurf(u / FLUG, SX + 7, 13, kx, ky, 0.5)
            py = max(3, py)
        elif u < FLUG + 5:
            px, py = kx, 3
        elif u < PRALL + 1:
            px, py = wurf((u - FLUG - 5) / (PRALL - FLUG - 4), kx, 3, SX + 7, 13, 0.8)
            py = max(3, py)
        else:
            px, py = SX + 7, 13
        for t in (WIRFT1, WIRFT2):
            platzer(bild, f, t + FLUG, kx, 3, (255, 236, 160), 6, 9)
    elif f < LEGT:
        px, py = SX + 7, 13
    elif f < LIEGT:
        p = (f - LEGT) / (LIEGT - LEGT)
        px, py = wurf(p, SX + 7, 13, HX + 5, 13, 9)
        py = max(4, py)
    else:
        px, py = HX + 5, 13
    if f < ZU:
        paeckchen(bild, round(px) - 2, round(py), 5, 3, GRUEN, WEISS)
    if RATLOS + 2 <= f < HEBT - 14:
        frage(bild, SX - 1, 0, (255, 214, 0))
    if froh:
        herzchen(bild, 34, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
