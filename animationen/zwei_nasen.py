"""Der Schneemann hat keine Nase. Da bringt ihm von links der Bär eine Möhre und von rechts die Maus auch eine, und beide stecken sie zugleich hinein, und nun hat er zwei. Der Hase sitzt daneben und hat Hunger, da schenkt ihm der Schneemann die eine, und die andere rutscht in die Mitte, wo eine Nase hingehört."""
from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _spielkiste import haeschen
from _stell import zu
from _wunderkammer import schaubaer

NAME = "zwei_nasen"
TITEL = "Der Schneemann mit den zwei Nasen"
MODELL = "Opus 5.6"

HIMMEL, WEISS, KOHLE, SCHAL, HUT, HUT_B, MOEHRE, MOEHRE_D, GRUEN = (76, 156, 240), (255, 255, 255), (30, 22, 60), (240, 56, 76), (110, 66, 200), (255, 190, 60), (255, 130, 24), (206, 84, 10), (70, 200, 90)
KOMMEN, STECKT, ZWEI, HASE, DENKT, SCHENKT, FRISST, ENDE = 24, 54, 68, 104, 132, 150, 170, 256
SX = 30


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def moehre(b, x, y, nach, rest=1.0):
    """Möhre, 7 breit und 3 hoch: dickes Ende bei x, die Spitze zeigt nach -1 (links) oder 1 (rechts)."""
    x, y = round(x), round(y)
    lang = round(6 * rest)
    for k in range(lang):
        h = 3 if k < 3 else 1
        b.rechteck(x + nach * k, y - h // 2, 1, h, MOEHRE)
    if lang > 2:
        b.setze(x + nach, y - 1, MOEHRE_D)
        b.setze(x + 2 * nach, y + 1, MOEHRE_D)
    b.setze(x - nach, y - 1, GRUEN)
    b.setze(x - nach, y + 1, GRUEN)
    b.setze(x - 2 * nach, y, GRUEN)


def schneemann(b, f, blick, mund, wackel=0):
    """Schneemann von vorn ohne Nase, 13 breit und 14 hoch."""
    x = SX + wackel
    mal(b, SX + 0.5, 13, [".wwwwwwwwwww.", "wwwwwwwwwwwww", "wwwwwwkwwwwww", "wwwwwwwwwwwww", ".wwwwwwwwwww."], {"w": WEISS, "k": KOHLE})
    b.rechteck(x - 5, 8, 11, 1, SCHAL)
    b.rechteck(x - 4, 9, 2, 2, SCHAL)
    b.rechteck(x - 4, 3, 9, 5, WEISS)
    b.rechteck(x - 5, 4, 11, 3, WEISS)
    b.rechteck(x - 3, 0, 7, 2, HUT)
    b.rechteck(x - 3, 1, 7, 1, HUT_B)
    b.rechteck(x - 5, 2, 11, 1, HUT)
    for s in (-1, 1):
        if zu(f, 50, 22) or mund == "froh" and (f // 10) % 3 == 1:
            b.rechteck(x + 2 * s - (s < 0) + blick, 4, 2, 1, KOHLE)
        else:
            b.rechteck(x + 2 * s + blick, 3, 1, 2, KOHLE)
    if mund == "froh":
        b.rechteck(x - 2, 7, 5, 1, KOHLE)
        b.setze(x - 3, 6, KOHLE)
        b.setze(x + 3, 6, KOHLE)
    elif mund == "o":
        b.rechteck(x, 7, 1, 1, KOHLE)
    else:
        b.rechteck(x - 1, 7, 3, 1, KOHLE)


def extra(bild, f, leer):
    zwei = f >= ZWEI
    fertig = f >= FRISST
    # Blick: nach links, nach rechts, dann hin und her
    if f < KOMMEN:
        blick, mund = 0, "zu"
    elif not zwei:
        blick, mund = (-1 if (f // 8) % 2 else 1), "zu"
    elif f < HASE:
        blick, mund = (-1 if (f // 6) % 2 else 1), "o"
    elif not fertig:
        blick, mund = 1, "zu"
    else:
        blick, mund = 0, "froh"
    # der Bär bringt eine, die Maus auch
    bx = wegpunkt(f, ((0, -8), (KOMMEN + 20, 13), (STECKT, 15), (ZWEI, 15), (ZWEI + 10, 11)))
    mx = wegpunkt(f, ((4, 72), (KOMMEN + 20, 46), (STECKT, 44), (ZWEI, 44), (ZWEI + 10, 49), (HASE - 12, 49), (HASE, 41)))
    p = min(1, max(0, (f - STECKT) / (ZWEI - STECKT)))
    schneemann(bild, f, blick, mund, ((f // 2) % 2 if ZWEI <= f < ZWEI + 8 else 0))
    lauf = f < STECKT and (f // 4) % 2
    schaubaer(bild, bx, 13 - (huepft(f, 2, 9) if fertig else lauf), f, blick=1, froh=fertig, staunt=ZWEI + 4 <= f < ZWEI + 24)
    maus(bild, mx, 13 - (huepft(f + 5, 2, 9) if fertig else (f // 3) % 2 if f < STECKT else 0), f, links=True, schal=(255, 214, 60))
    # die Möhren: getragen, hineingesteckt, verschenkt
    if p == 0:
        moehre(bild, bx + 5, 9 - lauf, 1)
        moehre(bild, mx - 4, 9, -1)
    elif not zwei:
        x, y = wurf(p, bx + 5, 9, SX - 3, 5, 0.6)
        moehre(bild, x - 5 * p, y, 1)
        x, y = wurf(p, mx - 4, 9, SX + 3, 5, 0.6)
        moehre(bild, x + 5 * p, y, -1)
    if zwei:                                            # nun steht links eine heraus und rechts eine
        ab = 4 if f < SCHENKT else round(wegpunkt(f, ((SCHENKT, 4), (SCHENKT + 8, 0))))
        if ab > 0:
            for k, h in ((0, 3), (1, 3), (2, 3), (3, 1), (4, 1), (5, 1)):
                for s in (-1, 1) if f < SCHENKT else (-1,):
                    bild.rechteck(SX + s * (ab + k), 5 - h // 2, 1, h, MOEHRE)
                    if k in (1, 2):
                        bild.setze(SX + s * (ab + k), 4 if k == 1 else 6, MOEHRE_D)
        else:                                           # die übrige rutscht in die Mitte und schaut nach links
            bild.rechteck(SX - 1, 5, 3, 2, MOEHRE)
            bild.rechteck(SX - 5, 5, 4, 1, MOEHRE)
            bild.setze(SX, 6, MOEHRE_D)
    # der hungrige Hase rechts
    hx = wegpunkt(f, ((ZWEI + 16, 72), (HASE, 56)))
    if hx < 70:
        haeschen(bild, hx, 13 - (huepft(f, 1, 7) if f < HASE or fertig else 0), f, froh=fertig)
    if DENKT - 18 <= f < SCHENKT:                       # er denkt an eine Möhre
        bild.rechteck(50, 0, 12, 5, (226, 238, 255))
        bild.rechteck(49, 1, 14, 3, (226, 238, 255))
        bild.setze(55, 5, (226, 238, 255))
        moehre(bild, 54, 2, 1)
    if SCHENKT <= f < FRISST:
        q = (f - SCHENKT) / (FRISST - SCHENKT)
        x, y = wurf(q, SX + 6, 5, 50, 11, 0.8)
        moehre(bild, x, y, 1)
    elif fertig:                                        # er knabbert von der Spitze her
        rest = max(0.5, 1 - (f - FRISST) / 90)
        moehre(bild, 54 - round(6 * rest), 11, 1, rest)
    if ZWEI + 4 <= f < ZWEI + 22:
        ausruf(bild, 11, 1)
        ausruf(bild, 49, 1)
    if fertig and f > FRISST + 8:
        herzchen(bild, 46, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
