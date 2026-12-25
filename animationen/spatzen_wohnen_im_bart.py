"""Es schneit und schneit, und die kleinen Vögel zittern vor Kälte. Da beugt sich der Weihnachtsmann ganz groß ins Bild und zwinkert ihnen zu, und einer nach dem anderen fliegt in seinen dicken weißen Bart. Nun schauen überall bunte Köpfchen heraus, und er macht vor Freude ganz vorsichtig die Augen zu."""
from szene import szene
from _buehne import scheibe
from _form import mal, oval
from _gestalten import wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "spatzen_wohnen_im_bart"
TITEL = "Die Vögel wohnen im Bart"
MODELL = "Opus 5.6"

HIMMEL = (34, 56, 150)
HAUT, HAUT_D, WEISS, GRAU, ROT, ROT_D, K = (246, 204, 170), (226, 160, 136), (250, 251, 255), (196, 208, 246), (232, 36, 56), (170, 16, 50), (30, 20, 54)
AST, SCHNEE = (176, 120, 96), (240, 244, 255)
MX = 31
KOMMT, DA, ZWINKERT, SCHLAF, ENDE = 34, 66, 76, 236, 288
#        Platz auf dem Ast, Farbe, Bauch, Platz im Bart, Abflug
VOEGEL = ((3, (255, 90, 100), (255, 210, 190), 18, 12, 148), (59, (90, 190, 255), (220, 240, 255), 44, 12, 174),
          (9, (255, 200, 50), (255, 240, 180), 24, 14, 96), (53, (120, 220, 120), (224, 250, 210), 38, 14, 122))


def kopf(b, y0, f, blick, augen):
    """Riesiges Gesicht vom Weihnachtsmann mit dickem Bart; y0 = so viele Zeilen sitzt es noch tiefer."""
    x = MX
    b.rechteck(x - 8, y0 + 3, 17, 7, HAUT)
    for s in (-1, 1):
        b.rechteck(x + 9 if s > 0 else x - 9, y0 + 5, 1, 3, HAUT_D)
    b.rechteck(x - 7, y0 - 1, 15, 2, ROT)               # Mütze, der Zipfel hängt nach rechts
    b.rechteck(x + 8, y0, 4, 2, ROT)
    b.rechteck(x + 11, y0 + 1, 3, 3, ROT_D)
    scheibe(b, x + 13, y0 + 5, 1.5, WEISS)
    b.rechteck(x - 10, y0 + 1, 21, 2, WEISS)
    oval(b, x, y0 + 13.5, 19, 4.6, WEISS)               # der Bart
    b.rechteck(x - 10, y0 + 8, 3, 3, WEISS)
    b.rechteck(x + 8, y0 + 8, 3, 3, WEISS)
    for dx in (-13, 13, -4, 5):
        b.rechteck(x + dx - 1, y0 + 15, 3, 1, GRAU)
    for s in (-1, 1):
        ax = x + 4 * s + (0 if s > 0 else -1)
        lid = augen == "zu" or augen == "zwinkert" and s > 0 or zu(f, 60, 16)
        if lid:
            b.rechteck(ax, y0 + 5, 2, 1, K)
        else:
            b.rechteck(ax - (blick < 0), y0 + 4, 3, 2, WEISS)
            b.rechteck(ax + (blick > 0) - (blick < 0), y0 + 4, 2 if not blick else 1, 2, K)
        b.rechteck(x + 6 * s - (s < 0), y0 + 7, 2, 1, (255, 130, 120))
    b.rechteck(x - 5, y0 + 8, 11, 2, WEISS)             # Schnurrbart, Nase und Mund
    b.rechteck(x - 1, y0 + 6, 3, 2, (240, 130, 116))
    b.rechteck(x - 2, y0 + 11, 5, 1, (214, 60, 80))
    b.setze(x - 3, y0 + 10, (214, 60, 80))
    b.setze(x + 3, y0 + 10, (214, 60, 80))


SITZ = ["..ccc.", ".cckcg", "ccccc.", "ccbbc.", ".cbb..", "..g.g."]
FLUG = [("d..ccc.", "dd.ckcg", ".dcccc.", "c.cbbc."), ("...ccc.", "...ckcg", "cdcccc.", "dd.cbbc")]


def vogel(b, x, y, f, c, bauch, links, fliegt, versatz=0):
    z = list(FLUG[(f // 3) % 2]) if fliegt else list(SITZ)
    if not fliegt and zu(f, 40, 6 + versatz):
        z[1] = z[1].replace("k", "c")
    mal(b, x, y, z, {"c": c, "b": bauch, "k": K, "g": (255, 170, 40), "d": tuple(v * 4 // 5 for v in c)}, links)


def koepfchen(b, x, y, c, f, versatz, schlaeft):
    """Vogelkopf von vorn, 5 breit und 4 hoch, schaut aus dem Bart."""
    z = [".ccc.", "ckckc", "ccgcc", ".ccc."]
    if schlaeft or zu(f, 44, versatz):
        z[1] = "cdcdc"
    mal(b, x + 0.5, y, z, {"c": c, "k": K, "g": (255, 150, 30), "d": tuple(v // 2 for v in c)})


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x0 in (0, 50):                              # links und rechts ein verschneiter Ast
            e.rechteck(x0, 9, 14, 1, SCHNEE)
            e.rechteck(x0, 10, 14, 1, AST)
    for k in range(6):
        bild.setze((k * 23 + f // 3) % 66 - 1, (k * 7 + f * 0.4) % 18 - 1, (214, 226, 255))
    if f >= KOMMT:
        y0 = round(wegpunkt(f, ((KOMMT, 17), (DA, 0))))
        blick = 0
        for v in VOEGEL:
            if v[5] - 8 <= f < v[5] + 14:
                blick = -1 if v[0] < 31 else 1
        kopf(bild, y0, f, blick, "zwinkert" if ZWINKERT <= f < ZWINKERT + 10 else "zu" if f >= SCHLAF else "auf")
    for k, (ax, c, bauch, bx, by, t) in enumerate(VOEGEL):
        zittert = (f // 2 + k) % 2 if f < t - 6 else 0
        if f < t:
            vogel(bild, ax + zittert, 8, f, c, bauch, ax > 31, False, 5 * k)
        elif f < t + 18:
            x, y = wurf((f - t) / 18, ax, 8, bx, by, 3.4)
            vogel(bild, x, y, f, c, bauch, ax > 31, True)
        else:
            koepfchen(bild, bx, by, c, f, 7 * k, f >= SCHLAF + 12 + 6 * k)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
