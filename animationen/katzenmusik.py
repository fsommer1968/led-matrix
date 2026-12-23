"""Der Kater steht in der Silvesternacht auf der Mauer und singt so schauerlich, dass im Haus das Licht angeht, das Fenster springt auf, und ein roter Pantoffel fliegt heraus, der Kater fängt ihn und zieht ihn an. Er schaut auf seine andere Pfote und singt noch viel schauerlicher, da kommt auch der zweite Pantoffel geflogen, und nun tanzt er mit einem Paar warmer Pantoffeln."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _figurinen import bogen
from _form import mal
from _manege import note
from _raffen import gerafft
from _sammelsurium import baerchen, hut, mond
from _strahlen import strahlen
from _truhe import _gesicht
from _requisiten import KATER, KATERF
from _stell import zu

NAME = "katzenmusik"
TITEL = "Katzenmusik"
MODELL = "Opus 5.6"

NACHT, HAUS, HAUS_D, SCHNEE = (18, 20, 82), (92, 74, 170), (66, 50, 136), (232, 238, 255)
MAUER, FUGE, LICHT, DUNKEL, ROT, ROT_D = (190, 96, 80), (130, 56, 66), (255, 218, 110), (30, 26, 80), (250, 40, 60), (170, 16, 50)
SINGT, AN, WIRFT1, HAT1, FRAGT, SINGT2, WIRFT2, HAT2, TANZT, ENDE = 10, 40, 58, 74, 84, 100, 138, 154, 170, 254
KX, FX = 44, 10                                         # der Kater und die Mitte des Fensters
RUMPF = ["..ooo..", ".ooooo.", ".owwwo.", ".owwwo."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 1, 21, 15, HAUS)
        b.rechteck(0, 0, 23, 1, SCHNEE)
        b.rechteck(20, 1, 1, 15, HAUS_D)
        b.rechteck(21, 13, 43, 3, MAUER)                # die Mauer
        b.rechteck(21, 12, 43, 1, SCHNEE)
        for x in range(24, 64, 8):
            b.setze(x, 13, FUGE)
            b.setze(x + 4, 15, FUGE)
        b.rechteck(21, 14, 43, 1, FUGE)
        b.rechteck(FX - 6, 2, 13, 11, SCHNEE)
        b.rechteck(FX - 5, 3, 11, 9, DUNKEL)
        b.rechteck(FX, 3, 1, 9, SCHNEE)
    if f >= TANZT:
        for k, (x, y, c) in enumerate(((27, 5, ((255, 90, 120), (255, 220, 120))), (60, 5, ((120, 230, 255), (255, 255, 255))), (27, 6, ((140, 255, 140), (255, 240, 130))), (60, 6, ((255, 170, 60), (255, 235, 150))), (27, 5, ((255, 150, 220), (255, 230, 250))))):
            strahlen(bild, f, TANZT + 8 + 12 * k, x, y, c, 3)


def pantoffel(b, x, y, links=False):
    """Roter Pantoffel mit weißem Pelz, 5 breit und 2 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, ROT_D)
    b.rechteck(x - 2 if links else x, y - 1, 3, 1, ROT)
    b.rechteck(x if links else x - 1, y - 1, 1 if not links else 2, 1, (255, 255, 255))


def saenger(b, x, y, f, augen, maul, links_an, rechts_an, hebt=None):
    """Kater auf zwei Beinen, 7 breit und 12 hoch; hebt = welcher Fuß gerade oben ist."""
    x, y = round(x), round(y)
    if augen == "auf" and zu(f, 50, 14):
        augen = "zu"
    for s, an in ((-1, links_an), (1, rechts_an)):
        h = 1 if hebt == s else 0
        if an:
            pantoffel(b, x + 2 * s + s, y - h, links=s < 0)
        else:
            b.rechteck(x + 2 * s - (s > 0), y - h, 2, 1, KATERF["o"])
    mal(b, x + 0.5, y - 1, RUMPF, KATERF)
    w = (f // 8) % 2
    for k in range(3):                                  # der Schwanz
        b.setze(x + 4 + (k > 0) + (w if k == 2 else 0), y - 2 - k, KATERF["o"])
    mal(b, x + 0.5, y - 5, _gesicht(list(KATER), augen, maul), KATERF)


def krumme_note(b, f, x, y, farbe):
    """Eine verbogene, zittrige Note."""
    x, y = round(x), round(y)
    s = (f // 3) % 2
    b.setze(x + 1 + s, y, farbe)
    b.setze(x + 2 + s, y, farbe)
    b.setze(x + 1, y + 1, farbe)
    b.setze(x + 1 + s, y + 2, farbe)
    b.rechteck(x, y + 3, 2, 1, farbe)


def extra(bild, f, leer):
    singt1, singt2 = SINGT <= f < WIRFT1, SINGT2 <= f < WIRFT2
    singt = singt1 or singt2
    tanzt = f >= TANZT
    # der Mond kneift die Augen zu
    if f < TANZT:
        mond(bild, 58, 4, 4, f, mund="zu" if singt else "froh", zu_=singt)
    # das Fenster
    if f >= AN:
        offen = f >= WIRFT1 - 8
        bild.rechteck(FX - 5, 3, 11, 9, LICHT)
        if not offen:
            bild.rechteck(FX, 3, 1, 9, SCHNEE)
        else:                                           # die Fensterflügel
            bild.rechteck(FX - 6, 3, 1, 9, (180, 200, 250))
            bild.rechteck(FX + 6, 3, 1, 9, (180, 200, 250))
        baerchen(bild, FX, 12, f, zu_=tanzt and (f // 16) % 2 == 0, staunt=offen and not tanzt)
        hut(bild, FX, 5, "schlaf")
        bild.rechteck(FX - 5, 12, 11, 1, SCHNEE)
        if offen and not tanzt and (f // 5) % 2:        # er schüttelt die Pfote
            bild.rechteck(FX + 4, 7, 2, 2, (190, 114, 54))
        if AN + 2 <= f < AN + 14:
            ausruf(bild, 18, 2)
    # die Pantoffeln fliegen
    for t, t2, zielx in ((WIRFT1, HAT1, KX + 3), (WIRFT2, HAT2, KX - 3)):
        if t <= f < t2:
            p = (f - t) / (t2 - t - 1)
            x, y = bogen(p, FX + 6, 7, zielx if p > 0.9 else zielx - 2, 10, 5)
            pantoffel(bild, x, max(1, y), links=(f // 4) % 2 == 1)
    # der Kater
    if singt:
        augen, maul = "zu", "auf" if (f // 6) % 4 else "zu"
    elif f < HAT1 + 6 and f >= WIRFT1 or WIRFT2 <= f < HAT2 + 8:
        augen, maul = "weit", "zu"
    elif tanzt:
        augen, maul = "zu" if (f // 18) % 2 else "auf", "zu"
    else:
        augen, maul = "auf", "zu"
    x, hebt = KX, None
    if FRAGT <= f < SINGT2:                             # und der andere Fuß?
        hebt = -1 if (f // 8) % 2 else None
        frage(bild, KX - 8, 1)
    if tanzt:
        x = KX + 5 * math.sin((f - TANZT) * 0.09)
        hebt = -1 if (f // 7) % 2 else 1
    saenger(bild, x, 11, f, augen, maul, f >= HAT2, f >= HAT1, hebt)
    # die schauerlichen Töne
    if singt:
        for k in range(4 if singt2 else 2):
            u = (f + 9 * k) % 36
            if u < 28:
                krumme_note(bild, f + k, KX - 6 - u * 0.5 - (k % 2) * 2, 5 - (k % 2) * 3 + 1.2 * math.sin(u * 0.5), ((150, 255, 90), (255, 110, 200), (255, 180, 60), (120, 230, 255))[k])
    if tanzt:
        for k in range(2):
            u = (f + 15 * k) % 30
            if u < 24:
                note(bild, x + (-8 if k else 6), 4 - u // 9, ((255, 235, 110), (130, 240, 255))[k])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 194)
