"""Zwischen zwei Häufchen Kekse sitzt ein hungriges Zeichen wie ein offenes Maul, und es schnappt immer dorthin, wo mehr liegt. Erst frisst es rechts zwei Kekse weg und dann links noch zwei. Da legt die Maus ihren eigenen dazu, nun liegen auf jeder Seite gleich viele, das Maul schaut hin und her, klappt zu und ist ein Gleichheitszeichen."""
from szene import szene
from _figurinen import bogen
from _form import strich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer, zu
from _wunderkammer import keks4, schaubaer

NAME = "gerecht_geteilt"
TITEL = "Hier wird gerecht geteilt"
MODELL = "Opus 5.6"

WAND = (30, 44, 122)
GRUEN, HELL, ZAHN, K = (50, 200, 90), (150, 250, 150), (255, 255, 255), (16, 14, 40)
ZX = 32                                                 # Mitte des Zeichens
LINKS, RECHTS = ((13, 11), (18, 11), (13, 6), (18, 6)), ((46, 11), (51, 11), (46, 6), (51, 6))
# Zeitpunkt, Seite, Nummer des Kekses, der gefressen wird
BISSE = ((44, 1, 3), (49, 1, 2), (98, -1, 2), (103, -1, 1))
WURF, LIEGT, PRUEFT, ZU, ENDE = 148, 162, 166, 200, 258


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 60), (100, 56, 50))


def richtung(f):
    """-1 = das Maul ist nach links offen, 1 = nach rechts, 0 = Gleichheitszeichen."""
    d = wegpunkt(f, ((12, 0.7), (22, 1), (72, 1), (86, -1), (124, -1), (138, 1), (PRUEFT, 1), (PRUEFT + 10, -0.7), (PRUEFT + 20, 0.7), (PRUEFT + 28, -0.5), (ZU, 0)))
    for t, s, k in BISSE:                               # auf und zu beim Schnappen
        if t + 7 <= f < t + 17:
            d *= (0.25, 0.6, 1, 0.6)[((f - t - 7) // 3) % 4]
    return d


def zeichen(b, f, d):
    auf, spitz = abs(d), 1 if d >= 0 else -1
    def hoehe(x):                                       # Abstand der Striche von der Mitte, x von -1 bis 1
        q = (x * spitz + 1) / 2
        return 2.6 * (1 - auf) + auf * 5.6 * q
    y0 = 7
    if auf > 0.5:                                       # der rote Rachen dazwischen
        for px in range(-6, 7):
            h = round(hoehe(px / 6))
            b.rechteck(ZX + px, y0 - h, 1, 2 * h + 1, (150, 20, 60) if px * spitz < 4 else (190, 40, 80))
    for s in (-1, 1):
        punkte = [(ZX + 6 * x, y0 + s * hoehe(x)) for x in (-1, 1)]
        for dy in (0, 1):
            strich(b, [(px, py + (dy if s > 0 else -dy)) for px, py in punkte], GRUEN if dy == 0 else HELL)
        if auf > 0.45:                                  # die Zähne
            for x in (0.0, 0.5, 1.0):
                x *= spitz
                b.rechteck(round(ZX + 6 * x), round(y0 + s * hoehe(x)) - s, 1, 1, ZAHN)
    # zwei Augen oben auf dem oberen Strich
    for x in (-0.35, 0.35):
        ex, ey = round(ZX + 6 * x), round(y0 - hoehe(x)) - 2
        ey = max(0, ey)
        b.rechteck(ex - 1, ey, 2, 2, ZAHN)
        if zu(f, 46, 30) or f > ZU + 8 and (f // 9) % 2:
            b.rechteck(ex - 1, ey, 2, 2, HELL)
        else:
            b.setze(ex - (1 if d < 0 else 0), ey + 1, K)


def extra(bild, f, leer):
    froh = f >= ZU + 6
    d = richtung(f)
    for s, haufen in ((-1, LINKS), (1, RECHTS)):
        bild.rechteck(haufen[0][0] - 3, 13, 11, 1, (200, 214, 255))     # die Teller
        for k, (x, y) in enumerate(haufen):
            if s < 0 and k == 3:
                continue                                # links liegen nur drei
            t = next((t for t, q, n in BISSE if q == s and n == k), None)
            if t is None or f < t:
                keks4(bild, x, y)
            elif f < t + 9:                             # er fliegt ins Maul
                px, py = bogen((f - t) / 9, x, y, ZX + 3 * s, 7, 0.6)
                keks4(bild, px, py)
            elif f < t + 18:                            # Krümel
                u = f - t - 9
                for q, (dx, dy) in enumerate(((1.0, 0.4), (0.7, 0.9), (1.2, -0.2))):
                    bild.setze(ZX + s * (4 + dx * u * 0.6), 7 + dy * u * 0.6, (246, 184, 100))
    zeichen(bild, f, d)
    # die Maus legt links einen dazu
    if WURF <= f < LIEGT:
        px, py = bogen((f - WURF) / (LIEGT - WURF), 5, 7, 18, 11, 0.8)
        keks4(bild, px, py)
    elif f >= LIEGT:
        keks4(bild, 18, 11)
    if f < WURF:                                        # ihren eigenen Keks hat sie auf dem Kopf
        keks4(bild, 4, 7)
    maus(bild, 4, 13 - (2 if WURF - 2 <= f < WURF + 6 else huepft(f, 2, 9) if froh else 0), f, schal=(255, 90, 150))
    schaubaer(bild, 60, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=-1, staunt=any(t + 8 <= f < t + 18 for t, _, _ in BISSE), froh=froh)
    if froh:
        herzchen(bild, 16, 2 + (f // 10) % 2)
        herzchen(bild, 48, 2 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
