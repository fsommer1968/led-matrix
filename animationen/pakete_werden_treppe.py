"""Die Maus will den Stern auf den Christbaum setzen, doch sie ist viel zu klein und hüpft vergeblich. Da schiebt sie ein großes Paket heran und ein mittleres und ein kleines, und auf einmal ist es eine Treppe. Sie steigt hinauf und setzt den Stern auf die Spitze, und der ganze Baum fängt an zu leuchten."""
from szene import szene
from _form import tannenbaum
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _rumpelkammer import lampen, spitzenstern
from _schublade import funkenkranz
from _setzkasten import herzchen
from _zettelkasten import paeckchen

NAME = "pakete_werden_treppe"
TITEL = "Die Treppe aus Paketen"
MODELL = "Opus 5.6"

WAND, GOLD = (70, 92, 176), (255, 214, 60)
BAUM, SPITZE = 53, 4
#        linke Spalte, Breite, Höhe, Farbe, Band, Ankunft
PAKETE = ((33, 11, 5, (236, 48, 72), GOLD, 96), (23, 10, 3, (150, 84, 226), (255, 170, 210), 138), (14, 9, 2, (60, 176, 220), (255, 250, 220), 176))
SCHIEBT = ((64, 96), (112, 138), (154, 176))            # von wann bis wann sie schiebt
STEIGT, OBEN, WIRFT, SITZT, ENDE = 186, 214, 220, 230, 286
KUGELN = ((53, 6), (52, 8), (55, 8), (50, 10), (54, 10), (57, 10), (48, 12), (51, 12), (54, 12), (58, 12))


def stufe(x):
    """Zeile, auf der die Maus steht, wenn alle Pakete da sind."""
    for x0, breit, hoch, *_ in PAKETE:
        if x0 - 1 <= x < x0 + breit:
            return 13 - hoch
    return 13


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    an = f >= SITZT
    tannenbaum(bild, BAUM, SPITZE, 12, (0, 140, 66), (40, 190, 96))
    if an:
        lampen(bild, KUGELN, f, takt=8)
    else:
        for x, y in KUGELN:
            bild.setze(x, y, (0, 96, 70))
    # die Pakete werden nacheinander hereingeschoben
    for (x0, breit, hoch, farbe, band, _), (t0, t1) in zip(PAKETE, SCHIEBT):
        if f >= t0:
            px = wegpunkt(f, ((t0, -breit - 2), (t1, x0)))
            paeckchen(bild, px, 13, breit, hoch, farbe, band, schleife=False)
            bild.rechteck(round(px), 14 - hoch, breit, 1, tuple(min(255, v + 60) for v in farbe))
            m = round(px) + (breit - 1) // 2
            bild.rechteck(m, 14 - hoch, 1 + (breit % 2 == 0), 1, band)
    # die Maus
    links = False
    hop = 0
    if f < 14:
        mx, my = 40, 13
    elif f < 46:                                        # sie hüpft, und es reicht nicht
        mx, my, hop = 40, 13, huepft(f - 14, 3, 11)
    elif f < SCHIEBT[0][0] - 2:
        mx, my, links = wegpunkt(f, ((46, 40), (62, -10))), 13, True
        hop = (f // 3) % 2
    elif f < STEIGT:
        mx, my = -10, 13
        for (x0, breit, *_), (t0, t1), danach in zip(PAKETE, SCHIEBT, (SCHIEBT[1][0], SCHIEBT[2][0], STEIGT)):
            if t0 <= f < t1:
                mx = wegpunkt(f, ((t0, -breit - 2), (t1, x0))) - 4
                hop = (f // 4) % 2
            elif t1 <= f < danach and danach != STEIGT:
                mx, links = wegpunkt(f, ((t1 + 2, x0 - 4), (danach - 1, -14))), True
                hop = (f // 3) % 2
            elif t1 <= f:
                mx = x0 - 4
    else:                                               # Stufe um Stufe hinauf
        mx = wegpunkt(f, ((STEIGT, 10), (OBEN, 39)))
        my = stufe(mx + 2)
        if f < OBEN:
            hop = 1 if (f // 3) % 2 else 0
        elif an and f > SITZT + 8:
            hop = huepft(f, 1, 9)
    maus(bild, mx, my - hop, f, links=links, schal=(255, 200, 60))
    # der Stern: erst auf ihrem Kopf, dann auf der Spitze
    if f < WIRFT:
        spitzenstern(bild, mx, my - hop - 8)
    elif f < SITZT:
        p = (f - WIRFT) / (SITZT - WIRFT)
        spitzenstern(bild, 39 + (BAUM - 39) * p, 0)
    else:
        spitzenstern(bild, BAUM, 0)
        funkenkranz(bild, f - SITZT, BAUM, 3, r0=4, r1=9)
        if f > SITZT + 14:
            herzchen(bild, 27, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 218)
