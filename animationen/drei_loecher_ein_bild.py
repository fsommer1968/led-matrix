"""In der Wand sind drei Löcher, ein rundes, ein dreieckiges und ein sternförmiges, und die Maus hat drei bunte Klötze. Sie wirft den runden in das dreieckige Loch, doch er prallt ab. Im runden passt er, und er ist der Mond, der dreieckige ist die Tanne, und als zuletzt der Stern von ihrem Kopf hinaufhüpft und oben einrastet, wird es Nacht, und die Lichter am Christbaum gehen an."""
from szene import szene
from _beiwerk import frage
from _buehne import scheibe
from _form import mal
from _gestalten import huepft, maus, wurf
from _raffen import gerafft
from _schublade import funkenkranz

NAME = "drei_loecher_ein_bild"
TITEL = "Drei Löcher, ein Bild"
MODELL = "Opus 5.6"

WAND, BRETT, RAND, LOCH = (54, 92, 160), (176, 156, 226), (196, 140, 80), (34, 24, 78)
NACHT, SCHNEE = (14, 22, 84), (238, 242, 255)
GRUEN, GRUEN_D, GOLD, MOND = (0, 160, 80), (0, 112, 62), (255, 206, 50), (255, 226, 110)
TANNE = ["....t....", "...ttt...", "..ttttt..", "..ddddd..", ".ttttttt.", "ttttttttt", "ddddddddd", "....b...."]
STERN = ["..s..", "sssss", ".sss.", ".s.s."]
TX, RX, RY, MX = 40, 55, 4, 13                                  # Mitte der Tanne, Mitte vom runden Loch
KUGELN = ((40, 6, (255, 70, 90)), (38, 8, (90, 200, 255)), (42, 9, (255, 214, 60)), (37, 10, (255, 120, 210)), (40, 10, (255, 90, 70)), (43, 11, (90, 200, 255)))
WIRFT, PRALL, LIEGT, RUND, RUND_, TANN, TANN_, STERN_W, STERN_D, HELL, ENDE = 34, 50, 68, 92, 110, 130, 150, 172, 190, 200, 288


def tanne(b, x, y, loch=False):
    f = {"t": GRUEN, "d": GRUEN_D, "b": (130, 76, 40)} if not loch else {"t": LOCH, "d": LOCH, "b": LOCH}
    mal(b, x + 0.5, y, TANNE, f)


def stern(b, x, y, farbe=GOLD):
    mal(b, x + 0.5, y, STERN, {"s": farbe})


def brett(b, f):
    nacht = f >= HELL
    b.rechteck(27, 0, 37, 14, RAND)
    b.rechteck(28, 0, 35, 13, NACHT if nacht else BRETT)
    if nacht:
        b.rechteck(28, 12, 35, 1, SCHNEE)
        for x, y in ((31, 2), (34, 7), (48, 2), (61, 9), (49, 8)):
            b.setze(x, y, (200, 210, 255))
    else:
        tanne(b, TX, 12, True)
        stern(b, TX, 4, LOCH)
        scheibe(b, RX, RY, 3.3, LOCH)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (150, 84, 60))
        b.rechteck(0, 15, 64, 1, (96, 52, 48))
    dunkel = f >= HELL
    if dunkel:
        bild.rechteck(0, 0, 64, 14, (30, 48, 104))
    brett(bild, f)
    # der runde Klotz: erst ins falsche Loch, dann ins runde, und er ist der Mond
    if f < RUND_:
        if f < WIRFT:
            x, y = 21, 10
        elif f < PRALL:
            x, y = wurf((f - WIRFT) / (PRALL - WIRFT), 21, 10, TX - 2, 8, 3)
        elif f < LIEGT:
            x, y = wurf((f - PRALL) / (LIEGT - PRALL), TX - 2, 8, 21, 10, 3)
        else:
            x, y = wurf(max(0, (f - RUND) / (RUND_ - RUND)), 21, 10, RX, RY, 5)
        scheibe(bild, x, max(3, y), 3.3, MOND)
    else:
        scheibe(bild, RX, RY, 3.3, MOND)
        if dunkel:
            for s in (-1, 1):
                bild.rechteck(RX + 1 * s, RY - 1, 1, 2 if f % 50 > 3 else 1, (120, 70, 50))
            bild.rechteck(RX - 1, RY + 2, 3, 1, (226, 100, 80))
    # die Tanne
    if f < TANN_:
        x, y = wurf(max(0, (f - TANN) / (TANN_ - TANN)), 4, 13, TX, 12, 2) if f >= TANN else (4, 13)
        tanne(bild, x, y)
    else:
        tanne(bild, TX, 12)
    # die Maus steht hinter den Klötzen und hüpft bei jedem Wurf
    hop = 0
    for t in (WIRFT, RUND, TANN, STERN_W):
        if t - 4 <= f < t + 8:
            hop = huepft(f - t + 4, 3, 12)
    if f >= HELL:
        hop = huepft(f, 3, 11)
    # der Stern sitzt ihr auf dem Kopf, bis er an der Reihe ist
    if f < STERN_W:
        sx, sy = MX - 1, 8 - hop
    elif f < STERN_D:
        sx, sy = wurf((f - STERN_W) / (STERN_D - STERN_W), MX - 1, 6, TX, 4, 2)
    else:
        sx, sy = TX, 4
    # Lichter am Baum
    if dunkel:
        for k, (x, y, c) in enumerate(KUGELN):
            if (f // 9 + k) % 4:
                bild.setze(x, y, c)
            else:
                bild.setze(x, y, (255, 255, 255))
        funkenkranz(bild, f - HELL, TX, 3, r0=4, r1=7)
    maus(bild, MX, 13 - hop, f, schal=(255, 80, 120))
    stern(bild, sx, max(3, sy), GOLD)
    if PRALL <= f < PRALL + 6:                          # es macht klack
        for dx, dy in ((-3, -6), (-6, 4), (9, -2)):
            bild.setze(TX - 2 + dx, 8 + dy, (255, 90, 70))
    if LIEGT + 2 <= f < RUND - 4:
        frage(bild, 17, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
