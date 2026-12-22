"""Das Chamäleon sitzt auf seinem Ast und nimmt bei jeder Rakete deren Farbe an, erst rot, dann blau, dann gelb. Beim großen bunten Knall kommt es durcheinander, ist auf einmal kunterbunt gestreift und schnappt sich mit der Zunge den letzten Funken."""
import math

from szene import blume, eff, szene
from _buehne import NACHT, weich

NAME = "chamaeleon"
TITEL = "Das Silvester-Chamäleon"
MODELL = "Opus 5.6"

AST, AST_D, SCHNEE = (150, 84, 30), (96, 50, 14), (230, 238, 255)
GRUEN, ROT, BLAU, GELB, PINK, LILA = (60, 200, 70), (245, 45, 55), (50, 140, 255), (255, 200, 0), (255, 80, 200), (170, 80, 255)
AUGE, WEISS, ZUNGE = (12, 8, 20), (255, 255, 255), (255, 90, 130)
# c = Haut, e = Augenwulst; der Kopf links, der Schwanz rechts eingerollt
TIER = ["....cc......ccccccc...........",
        "...cccc...ccccccccccc.........",
        "..ccccccccccccccccccccc.......",
        ".cccccccccccccccccccccccc.cccc",
        "ccccccccccccccccccccccccccc..c",
        "cccccccccccccccccccccccccc.c.c",
        ".ccccccccccccccccccccccccc.ccc",
        "....cccccccccccccccccccc.....c",
        "......ccc..cc....ccc.cc...ccc."]
X0, Y0 = 15, 3                                          # linke obere Ecke
RAKETEN = ((14, 7, 5, ROT), (52, 56, 4, BLAU), (90, 7, 4, GELB))
GROSS, WIRR, BUNT, HICKS, FUNKE, SCHNAPP, SCHLUCK, ENDE = 128, 140, 164, 176, 188, 206, 216, 248
VIELE = ((GROSS, 6, 4, ROT), (GROSS + 2, 57, 5, BLAU), (GROSS + 5, 15, 3, GELB), (GROSS + 7, 50, 2, PINK))
STREIFEN = (ROT, GELB, GRUEN, BLAU, LILA, PINK)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 12, 64, 2, AST)
        b.rechteck(0, 14, 64, 1, AST_D)
        b.rechteck(0, 12, 10, 1, SCHNEE)
        b.rechteck(50, 12, 14, 1, SCHNEE)
    for t, x, y, farbe in RAKETEN + VIELE:
        blume(bild, f, t, x, y, farbe, 5)


def haut(f, x, y):
    """Die Farbe läuft vom Kopf bis zur Schwanzspitze durch."""
    if f >= WIRR:
        if f < BUNT:                                    # es weiß nicht mehr, welche: alles flackert
            return STREIFEN[(x // 5 + f // 5 * (1 + x // 9 % 2)) % 6]
        wandert = (f - FUNKE) // 4 if f >= SCHLUCK else 0
        return STREIFEN[(x // 4 - wandert) % 6]
    farbe = GRUEN
    for t, _x, _y, neu in RAKETEN:
        if f >= t + 8 and x <= (f - t - 8) * 1.6:
            farbe = neu
    return farbe


def tier(bild, f):
    hicks = HICKS <= f < HICKS + 5
    froh = f >= SCHLUCK
    hopp = 1 if hicks or froh and (f // 6) % 2 else 0
    for y, z in enumerate(TIER):
        for x, c in enumerate(z):
            if c != ".":
                bild.setze(X0 + x, Y0 + y - hopp, haut(f, x, y))
    # das große Kegelauge rollt zur Rakete
    ex, ey = X0 + 3, Y0 + 2 - hopp
    bild.rechteck(ex, ey, 4, 3, WEISS)
    if WIRR <= f < BUNT:
        k = (f // 3) % 4
        px, py = ((0, 0), (3, 0), (3, 2), (0, 2))[k]
    else:
        px, py = 0, 1
        for t, x, *_ in RAKETEN:
            if t - 8 <= f < t + 28:
                px, py = (0 if x < 30 else 3), 0
        if FUNKE <= f < SCHLUCK:
            px, py = 0, 0
        elif froh:
            px, py = 1, 1
    if f % 61 < 3 or froh and f % 30 < 16:
        bild.rechteck(ex, ey, 4, 3, haut(f, 3, 2))
        bild.rechteck(ex, ey + 1, 4, 1, AUGE)
    else:
        bild.rechteck(ex + min(px, 2), ey + py, 2, 1 if py == 2 else 2, AUGE)
    # der Mund
    bild.rechteck(X0, Y0 + 5 - hopp, 5 if not froh else 7, 1, AUGE)
    if froh:
        bild.setze(X0 + 7, Y0 + 4 - hopp, AUGE)


def extra(bild, f, leer):
    # der letzte Funke schwebt heran
    if FUNKE <= f < SCHNAPP + 3:
        p = weich(f, FUNKE, SCHNAPP)
        x, y = 1 + 3 * p, 1 + 5 * p + math.sin(f * 0.4)
        if f >= SCHNAPP:
            x, y = 4, 7
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, WEISS if not dx and not dy else GELB)
    tier(bild, f)
    if SCHNAPP - 2 <= f < SCHLUCK:                      # schwupp, die lange Zunge
        u = f - SCHNAPP + 2
        n = min(10, u * 4) if u < 5 else max(0, 10 - (u - 5) * 2)
        bild.rechteck(X0 - n, Y0 + 5, n + 1, 1, ZUNGE)
        bild.rechteck(X0 - n - 1, Y0 + 4, 2, 3, ZUNGE)
        if f >= SCHNAPP + 3:
            bild.rechteck(X0 - n - 1, Y0 + 4, 2, 2, GELB)


bilder = szene("kammer", [], [eff("frage", WIRR + 4, 18, 48, 6), eff("ausruf", HICKS, 9, 12, 1), eff("herz", SCHLUCK + 4, 24, 10, 4)], ende=ENDE, hinten=hinten, extra=extra)
