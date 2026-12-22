"""Die Schnecke trägt ein Weihnachtspäckchen durch den Schnee, sie kriecht und kriecht, der Schnee schmilzt, und Blumen blühen. Als sie endlich beim Hasen ankommt, ist es Frühling, doch er setzt die Weihnachtsmütze trotzdem überglücklich auf."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich

NAME = "schneckenpost"
TITEL = "Die Schneckenpost"
MODELL = "Opus 5.6"

NACHT, TAG, SCHNEE, SCHATTEN, WIESE, WIESE_D = (34, 48, 130), (70, 150, 235), (238, 243, 255), (150, 168, 222), (60, 180, 60), (30, 125, 45)
WAND, TUER, INNEN, DACH = (225, 120, 70), (120, 40, 60), (70, 30, 90), (180, 40, 50)
LEIB, LEIB_D, HAUS, HAUS_D, AUGE = (245, 200, 110), (210, 150, 70), (200, 80, 190), (255, 170, 240), (20, 16, 40)
ROT, GOLD, WEISS = (230, 30, 45), (255, 210, 60), (255, 255, 255)
SCHNECKE = ["............a.a.", "....hhhh....l.l.", "..hhhhhhhh..l.l.", ".hhhggggghh.lll.", ".hhghhhhghhlllll", "hhhghgghghhllkll", "hhhghhghghhlllll", ".hhhggghhhlllll.", ".llllllllllllll.", "dllllllllllll..."]
S = {"h": HAUS, "g": HAUS_D, "l": LEIB, "d": LEIB_D, "a": AUGE, "k": (225, 100, 90)}
HASE = [".w...w.", ".wp.pw.", ".wp.pw.", ".wwwww.", "wwkwkww", "wwwpwww", ".wwwww.", ".wwwww.", "wwwwwww"]
HF = {"w": (255, 255, 255), "p": (255, 150, 170), "k": (20, 16, 40)}
BODEN = 13
TAUT, FRUEHLING, DA, OEFFNET, GIBT, HAT, MUETZE, ENDE = 66, 116, 124, 130, 144, 156, 168, 232
FARBEN = [(255, 80, 120), (255, 225, 60), (255, 140, 40), (190, 110, 255)]


def fruehling(f):
    """0 = Winter, 1 = Frühling; ganz am Ende wird es wieder Winter, damit die Runde schließt."""
    return weich(f, TAUT, FRUEHLING) - weich(f, ENDE - 22, ENDE - 8)


def hintergrund(b, p):
    b.rechteck(0, 0, 64, BODEN, mischen(NACHT, TAG, round(p * 5) / 5))
    if p > 0:                                           # die Sonne steigt
        scheibe(b, 9, round(17 - 14 * p), 3.1, (255, 225, 70))
    for x in range(64):                                 # der Schnee taut fleckenweise
        b.rechteck(x, BODEN, 1, 1, WIESE if (x // 4 * 29 % 16) / 16 < p else SCHNEE)
        b.rechteck(x, BODEN + 1, 1, 2, WIESE_D if (x // 4 * 29 % 16) / 16 < p else SCHATTEN)


def haus(b, p, offen):
    b.rechteck(49, 4, 15, 9, WAND)
    b.rechteck(48, 2, 16, 2, DACH)
    b.rechteck(50, 0, 14, 2, DACH)
    if p < 0.6:                                         # Schnee auf dem Dach
        b.rechteck(50, 0, 14, 1, SCHNEE)
        b.rechteck(48, 2, 16 if p < 0.3 else 6, 1, SCHNEE)
    b.rechteck(52, 3, 9, 10, INNEN if offen else TUER)
    if not offen:
        b.setze(53, 8, GOLD)


def hinten(bild, f, leer):
    p = fruehling(f)
    hintergrund(bild, p)
    haus(bild, p, f >= OEFFNET)
    hintergrund(leer, 0)
    haus(leer, 0, False)


def blumen(bild, f):
    for n, x in enumerate((3, 12, 20, 29, 37, 45)):
        t = TAUT + 26 + 9 * n
        h = min(4, max(0, (f - t) // 5), max(0, (ENDE - 8 - f) // 3))
        if not h:
            continue
        bild.rechteck(x, BODEN - h + 1, 1, h, WIESE_D)
        if h >= 4:
            y = BODEN - 4 + 1
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                bild.setze(x + dx, y + dy, FARBEN[n % 4])
            bild.setze(x, y, WEISS if n % 2 else GOLD)


def schnecke(bild, f):
    x = 30 * min(1, f / DA)
    kriecht = f < DA
    x = round(x)
    y = BODEN - 10
    dehnt = kriecht and (f // 6) % 2
    z = list(SCHNECKE)
    if f % 52 in (30, 31, 32, 33):
        z[0] = "." * 16
        z[1] = "....hhhh....a.a."
    bild.figur(x, y, z, S)
    if dehnt:
        bild.rechteck(x - 1, y + 9, 2, 1, LEIB_D)
    if f < GIBT:
        paeckchen(bild, x + 3, y - 3)


def paeckchen(bild, x, y):
    bild.rechteck(x, y, 6, 4, ROT)
    bild.rechteck(x + 2, y, 2, 4, GOLD)
    bild.setze(x + 1, y - 1, GOLD)
    bild.setze(x + 4, y - 1, GOLD)


def hase(bild, f):
    if f < OEFFNET + 4:
        return
    hoch = round(3 * (1 - weich(f, OEFFNET + 4, OEFFNET + 12)))
    huepf = 1 if f >= MUETZE and (f // 5) % 2 else 0
    x, y = 53, BODEN - len(HASE) + hoch - huepf
    muetze = f >= MUETZE
    z = HASE[3:] if muetze else HASE
    yy = y + 3 if muetze else y
    for dy, r in enumerate(z):
        if yy + dy < BODEN:
            bild.figur(x, yy + dy, [r], HF)
    if muetze:                                          # rote Mütze mit weißem Rand, die Ohren schauen seitlich heraus
        bild.rechteck(x, y + 2, 7, 1, WEISS)
        bild.rechteck(x + 1, y + 1, 5, 1, ROT)
        bild.rechteck(x + 2, y, 3, 1, ROT)
        bild.rechteck(x + 5, y, 1, 1, ROT)
        bild.rechteck(x + 6, y, 2, 2, WEISS)
        for ex in (x - 1, x + 7):                       # die Ohren hängen darunter heraus
            bild.rechteck(ex, y + 3, 1, 4, HF["p"])
        if (f // 14) % 2:
            bild.setze(x + 2, y + 4, HF["w"])
            bild.setze(x + 4, y + 4, HF["w"])
            bild.rechteck(x + 1, y + 4, 2, 1, HF["k"])
            bild.rechteck(x + 4, y + 4, 2, 1, HF["k"])


def extra(bild, f, leer):
    blumen(bild, f)
    hase(bild, f)
    schnecke(bild, f)
    if GIBT <= f < HAT:                                 # das Päckchen fliegt hinüber
        q = (f - GIBT) / (HAT - GIBT)
        paeckchen(bild, round(33 + 20 * q), round(0 + 8 * q - 3 * q * (1 - q)))
    elif HAT <= f < MUETZE:
        paeckchen(bild, 53 + (f // 2) % 2, 8)
    if f < TAUT + 20:                                   # es schneit
        for n in range(4):
            v = (f * 0.3 + n * 5.3) % 15
            x = (n * 14 + 5 + round(math.sin(v * 0.6 + n))) % 47
            if v < BODEN and bild.hole(x, v) == NACHT:
                bild.setze(x, v, SCHNEE)


bilder = szene("kammer", [], [eff("ausruf", OEFFNET + 12, 12, 49, 0), eff("herz", MUETZE + 6, 24, 46, 5), eff("herz", MUETZE + 32, 22, 46, 5)], ende=ENDE, hinten=hinten, extra=extra)
