"""Der Kater kommt mit großen Schritten auf die kleine Maus zu, da stellt sie sich hin und piepst ihn an, so laut sie kann, doch er lacht nur. Sie piepst noch einmal, und hinter ihr taucht lautlos der riesige Bär auf und reißt das Maul auf, und der Kater rennt davon. Stolz schaut sie ihm nach, und dann dreht sie sich um."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import baerkopf, seitenkater
from _setzkasten import herzchen, nacht

NAME = "mutige_maus"
TITEL = "So laut kann ich piepsen"
MODELL = "Opus 5.6"

STERNE = ((36, 1), (61, 2))
FELL, HELL, OHR = (196, 118, 58), (246, 210, 160), (240, 150, 140)
BX, MX = 14, 33
KOMMT, DA, PIEPS1, LACHT, PIEPS2, TAUCHT, BRUELLT, FLIEHT, STOLZ, DREHT, FREUND, ENDE = 8, 44, 54, 66, 100, 106, 122, 134, 160, 188, 206, 266


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def pieps(b, u):
    """Kleine Klangbögen vor der Maus."""
    if 0 <= u < 12:
        for k in range(2):
            x = MX + 5 + u // 3 + 2 * k
            b.rechteck(x, 9 - k, 1, 2 + 2 * k, (255, 226, 90))
            b.setze(x - 1, 8 - k, (255, 226, 90))
            b.setze(x - 1, 11 + k, (255, 226, 90))


def extra(bild, f, leer):
    # der Bär taucht hinter ihr auf
    if f >= TAUCHT:
        y = 24 - round(16 * weich(f, TAUCHT, BRUELLT))
        bruellt = BRUELLT <= f < FLIEHT + 14
        froh = f >= FREUND
        baerkopf(bild, BX, y, FELL, HELL, OHR, "weit" if f < FLIEHT + 14 else "froh" if froh and (f // 14) % 3 == 0 else "auf",
                 "bruellt" if bruellt else "lacht" if froh else "froh", blick=(1, 0))
        bild.rechteck(0, 14, 64, 1, (238, 242, 255))    # er steht hinter dem Schnee
        bild.rechteck(0, 15, 64, 1, (150, 168, 226))
        if bruellt:                                     # sein Brüllen geht über das ganze Bild
            for k in range(3):
                x = 31 + (f - BRUELLT) + 5 * k
                if x < 40 + 3 * k and x < 62:
                    bild.rechteck(x, 2, 1, 4, (255, 150, 60))
                    bild.setze(x - 1, 1, (255, 150, 60))
                    bild.setze(x - 1, 6, (255, 150, 60))
    # der Kater kommt, lacht und rennt davon
    x = wegpunkt(f, ((KOMMT, 74), (DA, 51), (FLIEHT, 51)))
    if f < FLIEHT:
        schreck = f >= BRUELLT
        lacht = LACHT <= f < PIEPS2 or LACHT + 48 <= f < TAUCHT + 8
        seitenkater(bild, x + ((f // 2) % 2 if schreck else 0), 13 - (1 if schreck and f < BRUELLT + 6 else 0), f, links=True, geht=f < DA,
              augen="weit" if schreck else "zu" if lacht and (f // 5) % 2 else "auf", maul="auf" if lacht or schreck else "zu", nickt=(f // 5) % 2 if lacht else 0)
    else:
        u = (f - FLIEHT) / 24
        if u < 1:
            kx = 51 + 26 * u ** 1.4
            seitenkater(bild, kx, 13 - (f // 3) % 2, f, geht=(f // 2) % 2 == 0, augen="weit")
            for k in range(3):
                bild.rechteck(round(kx) - 12 - 3 * k, 12 - 2 * k + (f // 2) % 2, 2, 1, (225, 232, 255))
    # die Maus
    if f < PIEPS1 - 4:
        mx, hop = MX + (0.99 if DA - 14 <= f and (f // 2) % 2 else 0), 0
    else:
        mx = MX
        hop = 2 if PIEPS1 <= f < PIEPS1 + 8 or PIEPS2 <= f < PIEPS2 + 8 else huepft(f, 2, 9) if STOLZ <= f < DREHT - 4 or f >= FREUND else huepft(f, 3, 10) if DREHT + 4 <= f < DREHT + 14 else 0
    maus(bild, mx, 13 - hop, f, links=f >= DREHT, schal=(255, 90, 150))
    pieps(bild, f - PIEPS1)
    pieps(bild, f - PIEPS2)
    if DREHT + 6 <= f < FREUND:
        ausruf(bild, MX + 6, 1)
    if f >= FREUND + 4:
        herzchen(bild, 42, 4 + (f // 10) % 2)
        herzchen(bild, 52, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
