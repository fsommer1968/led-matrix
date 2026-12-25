"""Eine kleine Schneewolke läuft der Maus überallhin nach, und immer schneit es nur auf sie. Auf der grünen Wiese sitzt der Bär traurig auf seinem Schlitten, denn dort liegt kein Schnee. Da kommt die Maus mit ihrer Wolke, und wo sie geht, wird alles weiß, und die beiden sausen zusammen davon, und die Wolke hinterher."""
from szene import szene
from _gestalten import huepft, maus
from _krimskrams import baersitzt, wegpunkt
from _raffen import gerafft
from _rappelkiste import rodel
from _stell import zu

NAME = "wolke_bringt_die_piste"
TITEL = "Die Wolke bringt die Piste"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (62, 126, 214), (80, 196, 84), (40, 148, 70)
SCHNEE, SCHATTEN, WEISS, K = (246, 249, 255), (176, 194, 242), (255, 255, 255), (40, 44, 110)
DA, WOLKE_VOR, WEISS_ALLES, AUF, LOS, ENDE = 92, 108, 168, 184, 206, 262
BX = 42


def wolke(b, x, f):
    """Kleine Wolke mit Gesicht, 11 breit und 5 hoch, ganz oben am Himmel."""
    x = round(x)
    for y, (a, w) in enumerate(((-2, 5), (-4, 8), (-5, 11), (-5, 11), (-4, 9))):
        b.rechteck(x + a, y, w, 1, (190, 206, 246) if y == 4 else WEISS)
    if zu(f, 50, 14):
        b.setze(x - 2, 2, (150, 160, 210))
        b.setze(x + 2, 2, (150, 160, 210))
    else:
        b.setze(x - 2, 2, K)
        b.setze(x + 2, 2, K)
    b.rechteck(x - 1, 3, 3, 1, (236, 90, 130))


def extra(bild, f, leer):
    # die Wolke läuft der Maus nach und zieht dann voraus über den Bären
    wx = wegpunkt(f, ((8, -10), (30, 2), (DA, 24), (WOLKE_VOR, 24), (WEISS_ALLES, 62)))
    if f >= LOS:
        wx = wegpunkt(f, ((LOS, 62), (LOS + 22, 50), (ENDE - 8, 78)))
    weiss_bis = 64 if f >= WEISS_ALLES else round(wegpunkt(f, ((8, -10), (30, 2), (DA, 24), (WOLKE_VOR, 24), (WEISS_ALLES, 62)))) + 5
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, WIESE)
        e.rechteck(0, 15, 64, 1, WIESE_D)
        for x, c in ((29, (255, 220, 70)), (52, (255, 130, 180)), (60, (255, 220, 70)), (18, (255, 130, 180)), (7, (255, 220, 70))):
            if e is leer or x > weiss_bis:              # Blumen, die noch kein Schnee zudeckt
                e.setze(x, 13, c)
    if weiss_bis > 0:
        bild.rechteck(0, 14, weiss_bis, 1, SCHNEE)
        bild.rechteck(0, 15, weiss_bis, 1, SCHATTEN)
    for k in range(8):                                  # es schneit nur unter ihr
        y = 5 + (f * 0.45 + k * 3.1) % 8
        bild.setze(round(wx) - 4 + (k * 5) % 9, y, WEISS)
    fahrt = max(0, f - LOS)
    schub = 0.012 * fahrt * fahrt + 0.1 * fahrt
    b = 13
    ruckelt = (0, 1, 0, -1)[(f // 3) % 4] if 20 <= f < 40 or 60 <= f < 78 else 0
    rodel(bild, BX + ruckelt + schub, b, 15)
    froh = f >= WEISS_ALLES - 14
    baersitzt(bild, BX + 2 + ruckelt + schub, b - 3, f, froh=froh)
    mx = wegpunkt(f, ((8, -9), (30, 3), (DA, 25), (AUF - 6, 25), (AUF, 31)))
    geht = 8 <= f < DA
    if f < AUF - 6:
        maus(bild, mx, 13 - ((f // 3) % 2 if geht else huepft(f, 1, 9) if froh else 0), f, schal=(255, 90, 160))
    elif f < AUF + 4:                                   # sie springt hinten auf
        p = (f - AUF + 6) / 10
        maus(bild, 25 + 11 * p, 13 - 3 * p - 8 * p * (1 - p) * 0.6, f, schal=(255, 90, 160))
    else:
        maus(bild, 36 + schub, b - 3, f, schal=(255, 90, 160))
    wolke(bild, wx, f)
    if f >= LOS + 4:                                    # Fahrtwind
        for k in range(3):
            x = BX + schub - 12 - (f * 2 + 5 * k) % 9
            bild.rechteck(round(x), 6 + 2 * k, 3, 1, (214, 232, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
