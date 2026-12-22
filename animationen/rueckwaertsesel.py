"""Der Hirte will mit dem Esel zur Krippe, doch zieht er vorn, geht der Esel einen Schritt zurück, und schiebt er hinten, geht er noch einen zurück, ratlos setzt er sich hin. Da dreht er den Esel einfach um und zieht ihn vom Stall weg, und der läuft brav rückwärts genau bis vor die Krippe."""
from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import draussen, huepft, weich
from _figurinen import stern
from _form import mal
from _manege import ESEL, ESELF, herzen, tier
from _raffen import gerafft
from _stell import zu

NAME = "rueckwaertsesel"
TITEL = "Der Esel im Rückwärtsgang"
MODELL = "Opus 5.6"

NACHT = (24, 32, 108)
HOLZ, HOLZ_D, STROH = (190, 116, 66), (120, 72, 50), (255, 215, 90)
HIRTE = ["..ggg..", ".ggggg.", "gghkhk.", ".hhhhh.", ".wwwww.", ".tttttt", ".ttttth", ".ttttt.", ".d...d."]
HF = {"g": (110, 190, 90), "h": (246, 204, 170), "k": (24, 16, 44), "w": (250, 245, 235), "t": (230, 120, 60), "d": (110, 66, 60)}
ZIEHT1, ZIEHT2, HINTER, SCHIEBT, SETZT, IDEE, DREHT, ZIEHT, DA, ENDE = 24, 52, 66, 78, 104, 128, 140, 156, 214, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        b.rechteck(0, 4, 17, 2, HOLZ)                   # der Stall
        b.rechteck(2, 3, 13, 1, HOLZ)
        b.rechteck(0, 6, 1, 8, HOLZ_D)
        b.rechteck(15, 6, 2, 8, HOLZ_D)
        b.rechteck(1, 6, 14, 8, (66, 44, 84))
        for x, y in ((28, 2), (41, 1), (59, 3)):
            b.setze(x, y, (190, 200, 250))
    stern(bild, 8, 2)


def krippe(b, f, lacht):
    b.rechteck(4, 10, 8, 1, STROH)
    b.rechteck(3, 11, 10, 2, HOLZ)
    b.setze(4, 13, HOLZ)
    b.setze(11, 13, HOLZ)
    b.rechteck(4, 8, 3, 2, (250, 208, 172))
    b.rechteck(7, 9, 4, 1, (255, 255, 255))
    if not (zu(f, 40, 8) or lacht and (f // 8) % 2):
        b.setze(5, 8, (24, 16, 44))


def esel_x(f):
    """Der Hirte zieht nach links, doch der Esel geht jedes Mal nach rechts."""
    if f < 16:
        return 62 - 28 * weich(f, 0, 16)
    x = 34 + 5 * weich(f, ZIEHT1 + 8, ZIEHT1 + 16) + 4 * weich(f, SCHIEBT + 8, SCHIEBT + 16)
    if f >= ZIEHT:
        x -= 21 * weich(f, ZIEHT + 4, DA)
    return x


def extra(bild, f, leer):
    froh = f >= DA
    krippe(bild, f, froh)
    ex = esel_x(f)
    rechts = f >= DREHT + 8
    geht = f < 16 or ZIEHT1 + 8 <= f < ZIEHT1 + 16 or SCHIEBT + 8 <= f < SCHIEBT + 16 or ZIEHT + 4 <= f < DA
    # der Esel, auf dem Rücken ein Bündel Heu
    if DREHT <= f < DREHT + 8 and f >= DREHT + 3 and f < DREHT + 6:
        tier(bild, ex, 13, f, ["..g.g..", "..g.g..", ".ggggg.", ".gkgkg.", ".ggggg.", ".wwwww.", ".gwwwg.", ".ggggg.", ".gg.gg.", ".gg.gg."], ESELF)
    else:
        tier(bild, ex, 13 - (1 if geht and (f // 4) % 2 else 0), f, ESEL, ESELF, links=not rechts, haut="g")
        s = 1 if rechts else -1
        liegt = f >= DA + 4
        if not liegt:
            bild.rechteck(round(ex - s * 3) - 3, 7 - (1 if geht and (f // 4) % 2 else 0), 6, 2, STROH)
    # der Hirte
    z = list(HIRTE)
    if zu(f, 50, 14):
        z[2] = "gghhhh."
    if f < 16:
        hx, links = ex - 11, True
    elif f < HINTER - 6:                                # vorn: er zieht nach links
        hx, links = 22.5 + (f // 5) % 2 + (5 * weich(f, ZIEHT1 + 8, ZIEHT1 + 16) if f > ZIEHT1 + 8 else 0), True
        if f < ZIEHT1:
            hx = 23
        if ZIEHT1 <= f < ZIEHT2:
            hx -= 1
    elif f < SCHIEBT:                                   # im Bogen hinter dem Esel herum
        hx, links = 27 + 25 * weich(f, HINTER - 6, SCHIEBT), False
    elif f < SETZT:
        hx, links = 52 + 4 * weich(f, SCHIEBT + 8, SCHIEBT + 16) - (f // 5) % 2 * 0.5, True
    elif f < DREHT:
        hx, links = 57, True
    elif f < ZIEHT:
        hx, links = 57 + 1 * weich(f, DREHT, DREHT + 8), True
    else:                                               # er zieht nach rechts – und wird nach links gezogen
        hx, links = ex + 15, False
    y = 13
    if HINTER - 6 <= f < SCHIEBT:
        y = 14
    if SETZT <= f < IDEE:
        z = z[:7] + [".tttdd."]
    if froh:
        y -= huepft(f, 2, 8)
        links = True
    mal(bild, hx, y, z, HF, links)
    # das Seil
    if f < HINTER - 6 and f >= 16:
        maul = round(ex) - 7
        bild.linie(round(hx) + 2, 10, maul, 8, (255, 235, 170))
    if ZIEHT - 8 <= f < DA:
        bild.linie(round(ex) + 6, 8, round(hx) - 3, 10, (255, 235, 170))
    if ZIEHT1 < f < ZIEHT2 or SCHIEBT < f < SETZT:
        tropfen(bild, f, round(hx) + 4, 4)
    if ZIEHT1 + 16 <= f < ZIEHT2 + 6:
        ausruf(bild, 20, 6)
    if SETZT + 4 <= f < IDEE:
        frage(bild, 51, 0)
    if IDEE <= f < DREHT:
        ausruf(bild, 53, 0, (255, 240, 120))
    if f >= DA + 4:                                     # das Heu liegt in der Krippe
        bild.rechteck(13, 12, 3, 2, STROH)
        herzen(bild, f, DA + 4, ((29, 2), (46, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
