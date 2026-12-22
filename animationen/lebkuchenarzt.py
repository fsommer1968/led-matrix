"""Der große Lebkuchenmann winkt so stürmisch, dass ihm ein Arm abbricht. Da kommt der Wichtel mit dem Spritzbeutel, klebt den Arm mit Zuckerguss wieder an, und zum Dank wird er ganz fest gedrückt."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "lebkuchenarzt"
TITEL = "Der Lebkuchenarzt"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (0, 52, 66), (74, 34, 6), (130, 66, 16)
TEIG, GUSS = (168, 82, 22), (250, 250, 255)
LF = {"l": TEIG, "w": GUSS, "r": (255, 30, 50), "g": (40, 210, 80), "k": (30, 10, 4), "m": (255, 250, 250), "t": (90, 170, 255)}
# Kopf und Leib ohne Arme, 9 breit; die Schultern liegen in Zeile 6
KOPF = {"froh": ["..lllll..", ".lllllll.", ".lkllkll.", ".lkllkll.", ".lwlllwl.", "..lwwwl.."],
        "schreck": ["..lllll..", ".lwllwll.", ".lkllkll.", ".lllllll.", ".llkkkll.", "..lkkkl.."],
        "traurig": ["..lllll..", ".lllllll.", ".lkllkll.", ".lkllkll.", ".llwwwll.", "..wlllw.."],
        "zu": ["..lllll..", ".lllllll.", ".lllllll.", ".kklkkll.", ".lwlllwl.", "..lwwwl.."]}
LEIB = ["..lllll..", "..llrll..", "..lllll..", "..llgll..", ".lllllll.", ".lll.lll.", ".www.www."]
WF = {"r": (225, 20, 40), "w": (245, 248, 255), "h": (225, 178, 146), "k": (25, 14, 10), "g": (0, 175, 60), "b": (110, 60, 24)}
WICHTEL = [["...w....", "...rr...", "..rrrr..", ".wwwwww.", ".hkhhhh.", ".wwhhhh.", ".wwwggg.", "..wgggg.", "..gg.gg.", "..bb.bb."],
           ["...w....", "...rr...", "..rrrr..", ".wwwwww.", ".hkhhhh.", ".wwhhhh.", ".wwwggg.", "..wgggg.", "...ggg..", "...bbb.."]]
PF = {"w": GUSS, "p": (255, 90, 170), "s": (190, 40, 120)}
BEUTEL = ["ppp", "psp", "ppp", ".p.", ".w."]
LX, LY = 16, 1                                          # linke obere Ecke des Lebkuchenmanns
BRICHT, KOMMT, HEBT, KLEBT, FEST, PROBT, DRUECKT, ENDE = 44, 70, 96, 112, 142, 150, 186, 240
SX, SY = LX + 7, LY + 7                                 # die rechte Schulter
WEG = [(KOMMT, 68, 0), (HEBT - 4, 38, 0), (HEBT + 4, 38, 0), (KLEBT - 4, 31, 0), (FEST + 2, 31, 0), (FEST + 8, 38, 0), (DRUECKT - 4, 38, 0), (DRUECKT + 6, 23, 0), (ENDE, 23, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, TISCH)
        for x, farbe in ((3, (255, 200, 60)), (55, (255, 200, 60))):        # Plätzchen liegen auf dem Tisch
            b.rechteck(x, 12, 6, 2, (196, 120, 40))
            b.rechteck(x + 1, 12, 4, 1, GUSS)


def arm(bild, x, y, grad, seite, risse=False):
    """Ein Arm, zwei Pixel dick und fünf lang, mit weißem Zuckergussrand an der Hand; grad 0 = waagerecht, 90 = steil nach oben."""
    a = math.radians(grad)
    for i in range(11):
        r = i / 10 * 4.6
        px, py = x + seite * r * math.cos(a), y - r * math.sin(a)
        farbe = GUSS if r > 4 else TEIG
        bild.setze(px, py, farbe)
        if abs(math.sin(a)) < 0.75:
            bild.setze(px, py + 1, farbe)
        else:
            bild.setze(px - seite, py, farbe)
    if risse:                                           # die Naht aus Zuckerguss
        bild.rechteck(round(x), round(y), 1, 2, GUSS)


def liegt(bild, x, y):
    bild.rechteck(x, y, 5, 2, TEIG)
    bild.rechteck(x + 4, y, 1, 2, GUSS)


def drueckt(f):
    """Die beiden wiegen sich beim Drücken sacht hin und her."""
    return (f // 10) % 2 if f >= DRUECKT + 14 else 0


def lebkuchenmann(bild, f):
    if f < BRICHT:
        kopf = "froh"
    elif f < BRICHT + 14:
        kopf = "schreck"
    elif f < FEST:
        kopf = "traurig"
    elif f < DRUECKT + 6:
        kopf = "froh"
    else:
        kopf = "zu"
    hopp = 0
    if 10 <= f < BRICHT:
        hopp = (f // 5) % 2
    elif PROBT + 4 <= f < DRUECKT - 4:
        hopp = round(1.3 * abs(math.sin((f - PROBT) * 0.35)))
    y, d = LY - hopp, drueckt(f)
    bild.figur(LX, y + 6, LEIB, LF)
    bild.figur(LX + d, y, KOPF[kopf], LF)
    if kopf == "traurig" and (f // 4) % 5 < 4:          # eine Träne aus Zucker
        bild.setze(LX + 2, y + 4 + (f // 4) % 5, LF["t"])
    # linker Arm
    links = -25
    if BRICHT <= f < BRICHT + 14:
        links = 40
    elif PROBT + 4 <= f < DRUECKT - 4:
        links = 50 if (f // 5) % 2 else 10
    if f < DRUECKT + 4:
        arm(bild, LX + 1, y + 7, links, -1)
    # rechter Arm
    if f < BRICHT:
        g = 10 if f < 10 else 5 + 48 * (0.5 + 0.5 * math.sin((f - 10) * (0.45 + (f - 10) * 0.006)))
        arm(bild, SX, y + 7, g, 1)
    elif f >= HEBT + 4:                                 # der Wichtel hält ihn an die Schulter
        x, yy = pfad(f, [(HEBT + 4, SX + 10, SY + 2), (KLEBT, SX, SY)])
        if f < KLEBT:
            liegt(bild, round(x), round(yy))
        elif f < DRUECKT + 4:
            g = 0 if f < PROBT + 4 else 5 + 48 * (0.5 + 0.5 * math.sin((f - PROBT) * 0.5))
            if f >= DRUECKT - 4:
                g = 0
            arm(bild, SX, y + 7, g, 1, risse=f >= KLEBT + 8)
    if BRICHT <= f < HEBT + 4:                          # knacks, er fällt herunter
        u = f - BRICHT
        ay = min(12, 5 + u * u * 0.09)
        if u > 9:
            ay = 12 - (1 if u in (11, 12, 13) else 0)
        liegt(bild, round(min(33, SX + 2 + u * 0.9)), round(ay))
        if u < 8:
            for k in range(5):                          # Krümel
                bild.setze(SX + 1 + k * (0.4 + u * 0.12), SY - 1 + (k % 3) - u * 0.3 + u * u * 0.12, TEIG)


def wichtel(bild, f):
    if f < KOMMT:
        return
    x = round(pfad(f, WEG)[0]) + drueckt(f)
    laeuft = abs(pfad(f + 1, WEG)[0] - pfad(f - 1, WEG)[0]) > 0.2
    hopp = round(1.6 * abs(math.sin((f - PROBT) * 0.35))) if PROBT + 4 <= f < DRUECKT - 6 else 0
    zeilen = list(WICHTEL[(f // 3) % 2 if laeuft else 0])
    if f >= DRUECKT + 6:                                # ganz fest gedrückt: die Augen zu
        zeilen[4] = ".kkhhhh."
    if HEBT - 4 <= f < HEBT + 4:                        # er bückt sich nach dem Arm
        bild.figur(x, 6, zeilen[:8], WF)
        return
    bild.figur(x, 4 - hopp, zeilen, WF)
    if f < KLEBT - 4 or FEST + 2 <= f < DRUECKT - 4:    # den Spritzbeutel über der Schulter
        bild.setze(x + 7, 10 - hopp, WF["h"])
        bild.figur(x + 8, 8 - hopp, BEUTEL, PF)
    elif KLEBT - 4 <= f < FEST + 2:                     # er spritzt den Zuckerguss auf die Bruchstelle
        d = (f // 4) % 2
        bild.figur(x - 5, 3 + d, ["...pp", "..psp", ".ppp.", "wp..."], PF)
        bild.setze(x + 1, 7, WF["g"])
        bild.setze(x, 6 + d, WF["h"])
        if f >= KLEBT:
            bild.setze(SX + 1 + d, SY - 1, GUSS)


def extra(bild, f, leer):
    lebkuchenmann(bild, f)
    wichtel(bild, f)
    if f >= DRUECKT + 4:                                # beide Arme um den Wichtel
        d = drueckt(f)
        bild.rechteck(LX + 6 + d, 10, 8, 2, TEIG)       # der vordere Arm quer über den Bauch
        bild.rechteck(LX + 14 + d, 10, 2, 2, GUSS)


bilder = szene("kammer", [], [eff("ausruf", BRICHT + 2, 16, 29, 0), eff("stern", FEST, 10, 29, 3), eff("herz", DRUECKT + 8, 40, 36, 4)], ende=ENDE, hinten=hinten, extra=extra)
