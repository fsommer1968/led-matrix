"""Im Museum steht nachts ein riesiges Dinosaurierskelett, um Mitternacht reckt es sich und tanzt mit klappernden Knochen. Als die Maus mit der Lampe nachschaut, steht es wieder still, nur auf seinem Kopf sitzt noch das Partyhütchen."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "dinotanz"
TITEL = "Der Dinotanz"
MODELL = "Opus 5.6"

WAND, NACHT = (58, 26, 74), (8, 12, 52)
KNOCHEN, KNOCHEN_D = (250, 244, 222), (190, 176, 160)
SOCKEL, SOCKEL_D = (120, 130, 180), (76, 84, 132)
HUT, GOLD = (255, 70, 130), (255, 220, 70)
DX = 27                                                 # Mitte des Skeletts
UHR, RECKT, TANZT, KOMMT, STARR, SCHAUT, ZWINKERT, WEITER, ENDE = 14, 30, 48, 132, 142, 160, 190, 206, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 96, 70), dunkel=(96, 58, 46))
    for b in (bild, leer):
        b.rechteck(50, 1, 12, 8, (150, 96, 70))         # hohes Fenster
        b.rechteck(51, 2, 10, 6, NACHT)
        b.setze(53, 3, (190, 195, 245))
        b.setze(59, 5, (190, 195, 245))
    if f >= UHR:                                        # draußen Feuerwerk
        n, u = (f - UHR) // 20, (f - UHR) % 20
        c = ((255, 90, 120), (110, 230, 255), GOLD, (140, 240, 130))[n % 4]
        if u < 14:
            r = 0.6 + min(u, 8) * 0.35
            for k in range(8):
                w = k * math.pi / 4
                x, y = 55.5 + r * math.cos(w), 4.5 + 0.8 * r * math.sin(w)
                if 2 <= y < 7.6 and 51 <= x < 61:
                    bild.setze(x, y, c if u < 10 else mischen(NACHT, c, 0.5))
    bild.rechteck(DX - 14, 14, 30, 1, SOCKEL)           # der Sockel
    bild.rechteck(DX - 15, 15, 32, 1, SOCKEL_D)
    leer.rechteck(DX - 14, 14, 30, 1, SOCKEL)
    leer.rechteck(DX - 15, 15, 32, 1, SOCKEL_D)


def skelett(bild, f, stark, hut):
    """Skelett eines Langhalses, Kopf links; stark = Schwung des Tanzes von 0 bis 1."""
    t = f * 0.36
    wipp = stark * abs(math.sin(t)) * 2.2
    schwung = stark * math.sin(t)
    x0 = DX + stark * 3.4 * math.sin(t * 0.5)
    huefte = (x0 + 8, 6.4 - wipp)
    schulter = (x0 - 6, 6.2 - stark * abs(math.sin(t + 0.9)) * 2.2)
    # Schwanz
    spitze = (x0 + 21, 10.5 - 5 * stark * (0.5 + 0.5 * math.sin(t + 1.2)))
    mitte = (x0 + 14, 8 - 2 * stark * (0.5 + 0.5 * math.sin(t + 0.6)))
    strich(bild, [huefte, mitte, spitze], KNOCHEN)
    for k in range(1, 4):                               # Dornen am Schwanz
        bild.setze(huefte[0] + 2.4 * k, huefte[1] + 0.8 * k - 1.2, KNOCHEN_D)
    # Beine: hinten, dann vorn; beim Tanzen schwingen sie abwechselnd hoch
    for n, (hx, hy) in enumerate((huefte, schulter)):
        for m in range(2):
            fx = hx + (3 if m else 0) - (1 if n == 0 else 2)
            hebt = stark * max(0, math.sin(t + math.pi * m + n * 0.8)) * 3
            knie = (fx + (1 if n == 0 else -1) + (hebt * 0.6 if n == 0 else -hebt * 0.8), (hy + 13) / 2 + 0.6 - hebt * 0.4)
            fuss = (fx + (hebt if n == 0 else -hebt), 13 - hebt)
            strich(bild, [(fx, hy), knie, fuss], KNOCHEN if m == 0 else KNOCHEN_D)
            bild.setze(fuss[0] - 1, fuss[1], KNOCHEN if m == 0 else KNOCHEN_D)
    # Rippen
    for k in range(5):
        x = schulter[0] + 2 + 2 * k
        y = schulter[1] + (huefte[1] - schulter[1]) * k / 5
        lang = (4, 5, 5, 4, 3)[k]
        for q in range(1, lang):
            bild.setze(x + (1 if q == lang - 1 else 0), y + q, KNOCHEN)
    strich(bild, [schulter, ((schulter[0] + huefte[0]) / 2, min(schulter[1], huefte[1]) - 0.8), huefte], KNOCHEN)
    # Hals und Schädel
    kopf = (x0 - 16 - schwung * 1.5, 3.4 - 0.8 * stark * math.sin(t * 2) + 0.4 * stark)
    hals = (x0 - 10, 3.6 + schwung * 0.8)
    strich(bild, [schulter, hals, (kopf[0] + 2, kopf[1])], KNOCHEN)
    kx, ky = round(kopf[0]), round(kopf[1])
    bild.rechteck(kx - 3, ky - 1, 6, 2, KNOCHEN)
    auf = stark > 0.3 and (f // 5) % 2
    bild.rechteck(kx - 3, ky + 1 + (1 if auf else 0), 4, 1, KNOCHEN_D)
    zwinkert = ZWINKERT <= f < ZWINKERT + 10
    bild.setze(kx + 1, ky - 1 + (1 if zwinkert else 0), KNOCHEN_D if zwinkert else (20, 10, 40))
    if zwinkert:
        bild.setze(kx + 1, ky - 1, KNOCHEN)
    if hut:                                             # das Hütchen schwebt herab und bleibt sitzen
        hy = min(ky - 2, -4 + (f - TANZT) // 3)
        bild.rechteck(kx - 1, hy, 4, 1, HUT)
        bild.rechteck(kx, hy - 1, 2, 1, GOLD)
    return kx, ky


def extra(bild, f, leer):
    # Schwung: reckt sich, tanzt, erstarrt, tanzt mit der Maus weiter
    stark = 0
    if RECKT <= f < STARR:
        stark = 0.35 * weich(f, RECKT, RECKT + 10) + 0.65 * weich(f, TANZT, TANZT + 10)
    if f >= WEITER:
        stark = weich(f, WEITER, WEITER + 8)
    if STARR - 3 <= f < STARR:
        stark *= 0.4
    skelett(bild, f, stark, f >= TANZT)
    if f < STARR and stark > 0.8 and f % 16 < 5:        # Knochen klappern
        for x, y in ((DX - 12, 9), (DX + 14, 3)):
            bild.setze(x, y, GOLD)
            bild.setze(x + 2, y - 1, GOLD)
    # die Maus mit der Lampe
    if f >= KOMMT:
        p = weich(f, KOMMT, SCHAUT)
        x = 70 - 18 * p
        geht = p < 1
        y = 13 - ((f // 3) % 2 if geht else huepft(f, 2, 7) if f >= WEITER + 4 else 0)
        maus(bild, x, y, f, True)
        lx, ly = round(x) - 5, y - 3
        an = f < WEITER
        bild.rechteck(lx, ly, 2, 2, (255, 200, 60))
        if an:                                          # Lichtkegel fällt auf den Schädel
            for q in range(1, 40):
                bx = lx - q
                if bx < 2:
                    break
                oben, unten = ((10, 11), (8, 11), (7, 10), (5, 9), (3, 8), (2, 7), (0, 6))[min(6, q // 5)]
                for yy in range(oben, unten):
                    if bild.hole(bx, yy) == WAND:
                        bild.setze(bx, yy, (120, 84, 92))
    if f < UHR + 16:                                    # Staub und Stille: ein Spinnweben-Faden am Hals
        bild.setze(DX - 13, 6, (120, 100, 150))
        bild.setze(DX - 13, 7, (120, 100, 150))


bilder = gerafft(szene("kammer", [], [eff("note", TANZT + 4, 24, 44, 1), eff("note", TANZT + 40, 24, 2, 7), eff("frage", SCHAUT + 4, 22, 46, 2), eff("note", WEITER + 6, 22, 45, 1), eff("herz", WEITER + 18, 22, 46, 3)], ende=ENDE, hinten=hinten, extra=extra), 208)
