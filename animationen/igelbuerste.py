"""Der Weihnachtsmann kämmt sich verschlafen den zerzausten Bart mit einer Bürste, da macht die Bürste zwei Augen auf und kichert. Es ist der Igel, und auf seinen Stacheln hängt so viel Watte, dass ihn das Schaf für seinesgleichen hält."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gesichter import BART, arm, santa
from _stell import stell, zimmer

NAME = "igelbuerste"
TITEL = "Die Igelbürste"
MODELL = "Opus 5.6"

WAND = (30, 44, 116)
CX = 18
# hochkant in der Hand: Borsten nach links, der Bauch nach rechts
BUERSTE = ["yy.bbb..", ".yybbbb.", "yy.bbbbg", ".yybbbbg", "yy.bbbbg", ".yybbbbg", "yy.bbbbg", ".yybbbb.", "yy.bbb.."]
WOLLE = ["..b.bw.bb....", ".bwwbbwwbbw..", "bbwwbwwbbbgg.", "wbbbwwbwwgkgg", "bwwbbbwbwgggn", ".wwbwwbbggg..", "..gg....gg..."]
IF = {"y": (255, 220, 150), "b": (164, 96, 54), "g": (246, 200, 146), "k": (25, 18, 40), "n": (70, 30, 45), "w": BART}
STRICHE = (28, 54, 80)
WACHT, SPRINGT, SCHAF, ENDE = 106, 138, 162, 234


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def buerste(bild, x, y, watte):
    """x = Mitte, y = unterste Zeile; watte 0 bis 3 = wie viel Bart in den Borsten hängt."""
    z = list(BUERSTE)
    for k in range(3 * watte):
        r = (8 - k) % 9
        z[r] = "ww" + ("w" if r % 2 else z[r][2]) + z[r][3:]
    mal(bild, x, y, z, IF)


def igel(bild, x, y, f):
    z = list(WOLLE)
    if f % 44 < 3:
        z[3] = z[3].replace("k", "g")
    mal(bild, x, y, z, IF)


def extra(bild, f, leer):
    # mit jedem Strich wird der Bart ordentlicher
    ordnung = sum(f >= t + 14 for t in STRICHE)
    augen = "zu" if f < 20 else "auf"
    if WACHT + 6 <= f < SPRINGT + 10:
        augen = "weit"
    elif f >= SPRINGT + 10:
        augen = "froh"
    santa(bild, CX, 5, f, augen)
    for k, (x, y) in enumerate(((-11, 12), (9, 13), (-11, 9), (9, 10), (-11, 14), (9, 15))):
        if k >= 2 * ordnung:                            # abstehende Büschel
            bild.rechteck(CX + x, y, 3, 1, BART)
            bild.setze(CX + x + (-1 if x < 0 else 3), y - 1, BART)
    bild.rechteck(CX - 6, 4, 13, 2, (255, 255, 255))    # Schlafmütze
    for k in range(3):
        bild.rechteck(CX - 5 + k, 3 - k, 11 - k, 1, (90, 170, 255))
    bild.rechteck(CX + 6, 2, 3, 3, (90, 170, 255))
    bild.rechteck(CX + 8, 5, 2, 2, (255, 255, 255))
    if f < SPRINGT:
        bx, by = 34, 12
        for t in STRICHE:                               # von oben nach unten durch den Bart
            if t - 8 <= f < t + 18:
                an = weich(f, t - 8, t) - weich(f, t + 12, t + 18)
                ab = weich(f, t, t + 12)
                bx = 34 - 7 * an
                by = 12 - 1 * an * (1 - ab) + 2 * an * ab
        if f < WACHT:
            arm(bild, 47, 14, bx + 3, by - 4)
            buerste(bild, bx, by, ordnung)
            bild.rechteck(round(bx) + 3, round(by) - 4, 2, 3, (60, 170, 90))
        else:                                           # er rollt sich auf und kichert auf der Hand
            arm(bild, 47, 14, 36, 10)
            igel(bild, 36 + ((f // 2) % 2 if (f - WACHT) % 18 > 8 else 0), 9, f)
    else:
        if f < SPRINGT + 14:                            # die Hand zieht sich zurück
            q = weich(f, SPRINGT, SPRINGT + 14)
            arm(bild, 47, 14 + 5 * q, 37 + 3 * q, 8 + 10 * q)
        p = min(1, (f - SPRINGT) / 16)
        x, y = bogen(p, 36, 9, 39, 13, 3)
        if p >= 1:
            y -= huepft(f, 1, 7) if f > SCHAF + 30 else 0
        igel(bild, x, y, f)
    if f >= SCHAF:                                      # das Schaf kommt dazu
        u = weich(f, SCHAF, SCHAF + 22)
        x = 70 - 16 * u - 3 * weich(f, SCHAF + 34, SCHAF + 40)
        stell(bild, "schaf", x, 13 - (huepft(f + 3, 1, 7) if f > SCHAF + 42 else 0), "geht" if u < 1 else "steht", f // 4, True)


bilder = szene("kammer", [], [eff("ausruf", WACHT + 4, 16, 45, 1), eff("frage", SCHAF + 16, 16, 56, 2), eff("herz", SCHAF + 38, 28, 48, 4)], ende=ENDE, hinten=hinten, extra=extra)
