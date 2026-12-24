"""Figuren und Kniffe der neunundsechzigsten Welle in hellen Farben: verschneites Häuschen mit abnehmbarem Dach, kleiner Weihnachtsmann, Eichhörnchen, Handschuh, der mit den Fingern zählt, Hase mit nur einem hochgestellten Ohr, Raupe, Schwingung nach einem Ruck, Kugel mit Schatten, Lider für die größere Maus und ein riesiger Eulenkopf, dessen Augen erst wie Monde leuchten."""
import math

from _buehne import scheibe
from _form import mal
from _stell import zu

ROT, GOLD, WEISS = (236, 40, 66), (255, 206, 50), (250, 252, 255)
WAND, DACH, DACH_D = (84, 132, 206), (246, 249, 255), (176, 196, 244)
LICHT, FINSTER = (255, 222, 110), (30, 36, 92)


def dach(b, x, y, breit, hoch, schornstein=None):
    """Verschneites Dach: unterste Zeile y, oben 5 breit; schornstein = Spaltenabstand von der Mitte, drei breit."""
    x, y, halb = round(x), round(y), (breit - 1) // 2
    if schornstein is not None:
        b.rechteck(x + schornstein - 1, y - hoch - 1, 3, hoch, (206, 92, 84))
        b.rechteck(x + schornstein - 1, y - hoch - 1, 3, 1, DACH)
    for k in range(hoch):
        h = round(halb - k * (halb - 2) / max(1, hoch - 1))
        b.rechteck(x - h, y - k, 2 * h + 1, 1, DACH if k else DACH_D)


def hauswand(b, x, y, breit, hoch, an=False, offen=False, fenster=(5, 4), tuer=True, wand=WAND):
    """Hauswand mit Tür in der Mitte und einem Fenster auf jeder Seite; an = drinnen brennt Licht, offen = die Tür steht auf."""
    x, y, halb = round(x), round(y), (breit - 1) // 2
    b.rechteck(x - halb, y - hoch + 1, breit, hoch, wand)
    fb, fh = fenster
    for s in (-1, 1):
        mitte = x + s * (halb + 3) // 2 if s > 0 else x - (halb + 3) // 2
        b.rechteck(mitte - fb // 2, y - hoch + 2, fb, fh, LICHT if an else FINSTER)
    if tuer:
        b.rechteck(x - 2, y - hoch + 2, 5, hoch - 1, LICHT if offen else (206, 128, 76))
        if not offen:
            b.setze(x + 1, y - 2, GOLD)


KLEINSANTA = ["..rrrr..", ".rrrrrw.", ".wwwwww.", ".hhkhkh.", ".wwwwww.", "rrwwwwrr", "hrrgyrrh", "..kk.kk."]
KSF = {"w": (255, 255, 255), "r": (235, 36, 52), "h": (245, 200, 165), "k": (40, 28, 56), "g": (255, 205, 50), "y": (255, 205, 50)}


def kleinsanta(b, x, y, f, links=False, geht=False, froh=False, arme=0):
    """Kleiner Weihnachtsmann, 8 breit und 8 hoch, schaut nach rechts; arme = 1: er streckt beide Hände hoch."""
    z = list(KLEINSANTA)
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "h")
    if geht and (f // 4) % 2:
        z[-1] = "...kkk.."
    if arme:
        z[3], z[4], z[5], z[6] = "h" + z[3][1:-1] + "h", "rwwwwwwr", ".rwwwwr.", ".rrgyrr."
    mal(b, x, y, z, KSF, links)


HOERNCHEN = ["..tt.......", ".tttt..o.o.", ".ttttt.ooo.", ".tttt..okoo", "..ttt..oooo", "...ttooow..", "...toooww..", "....ooow...", "....oo.oo.."]
HOERNCHEN_F = {"t": (206, 84, 30), "o": (240, 128, 48), "w": (255, 226, 190), "k": (24, 12, 30)}


def eichhoernchen(b, x, y, f, links=False, froh=False, zu_=False, traurig=False):
    """Eichhörnchen von der Seite, 11 breit und 9 hoch, schaut nach rechts; traurig = der Schwanz hängt am Boden."""
    z = list(HOERNCHEN)
    if zu_ or zu(f, 48, 14) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "o")
    if traurig:
        z = ["...........", ".......o.o.", ".......ooo.", ".......oooo", "......ooook", "....oooow..", "..ttoooww..", ".tttttoow..", "tttttt.oo.."]
    mal(b, x, y, z, HOERNCHEN_F, links)


HAND, HAND_D = (240, 44, 70), (150, 14, 50)


def handschuh(b, x, y, finger, daumen, bunt=HAND):
    """Riesiger Handschuh von vorn, 11 breit (mit Daumen 14) und 13 hoch, Mitte unten bei (x, y); finger = wie viele stehen (0 bis 4), vom Zeigefinger links an; daumen = er ist abgespreizt."""
    x0, u = round(x) - 5, round(y)
    b.rechteck(x0, u - 7, 11, 6, bunt)                  # Handfläche
    b.rechteck(x0 + 1, u - 1, 9, 2, WEISS)              # Bündchen
    b.rechteck(x0 + 1, u, 9, 1, (190, 204, 246))
    for k in range(4):
        fx = x0 + 3 * k
        if k < finger:
            lang = (5, 6, 5, 4)[k]
            b.rechteck(fx, u - 7 - lang, 2, lang, bunt)
        else:                                           # eingeklappt: runder Knöchel mit dunkler Falte
            b.rechteck(fx, u - 8, 2, 1, bunt)
            b.rechteck(fx, u - 5, 2, 1, HAND_D)
    if daumen:
        for k in range(4):
            b.rechteck(x0 - 1 - k, u - 4 - k, 2, 2, bunt)
    else:                                               # der Daumen liegt quer über den Fingern
        b.rechteck(x0, u - 4, 7, 1, HAND_D)
        b.rechteck(x0, u - 3, 7, 1, (255, 96, 112))


EINOHR = [".ww.....", ".wp.ww..", ".wp.wwww", ".wwwwwpw", ".wkwwkww", ".wwppww.", "..wwww..", ".wwwwww.", "..w..w.."]
EINOHR_F = {"w": (248, 248, 255), "p": (255, 150, 180), "k": (20, 15, 40), "z": (150, 130, 170)}


def einohrhase(b, x, y, f, links=False, froh=False, versatz=0):
    """Kleiner Hase, 8 breit und 9 hoch, dessen eines Ohr steht und dessen anderes abknickt."""
    z = list(EINOHR)
    if zu(f, 50, 12 + versatz) or froh and (f // 9) % 2:
        z[4] = ".wzwwzww"
    mal(b, x, y, z, EINOHR_F, links)


def ruck(u, hoch=1.0, takt=7.0, dauer=26):
    """Nachschwingen nach einem Ruck: 1 bei u = 0, dann hin und her und immer schwächer."""
    return hoch * math.cos(u * math.pi / takt) * max(0, 1 - u / dauer) ** 1.4 if 0 <= u < dauer else 0.0


def schneekugel(b, x, y, r, farbe=(250, 252, 255), schatten=(170, 190, 240)):
    """Kugel aus Schnee mit Schatten unten rechts."""
    scheibe(b, x, y, r, schatten)
    for py in range(math.floor(y - r - 1), math.ceil(y + r + 2)):
        for px in range(math.floor(x - r - 1), math.ceil(x + r + 2)):
            if math.hypot(px - x, py - y) <= r + 0.2 and math.hypot(px - x + r * 0.22, py - y + r * 0.1) <= r * 0.98:
                b.setze(px, py, farbe)


def raupe(b, orte, farben, f, zu_=False, froh=False, blick=1):
    """Raupe aus runden Gliedern an den orten (das erste ist der Kopf); farben = eine je Glied."""
    for (x, y), c in list(zip(orte, farben))[:0:-1]:
        scheibe(b, x, y, 1.5, c)
        b.setze(x, round(y) + 1, tuple(v * 2 // 3 for v in c))
    (x, y), c = orte[0], farben[0]
    x, y = round(x), round(y)
    scheibe(b, x, y, 2.3, c)
    for s in (-1, 1):                                   # Fühler
        b.setze(x + s, y - 3, (255, 214, 60))
    if zu_:                                             # sie schläft und schaut uns an
        for s in (-1, 1):
            b.setze(x + s, y, (20, 60, 30))
    elif zu(f, 48, 10) or froh and (f // 8) % 2:
        b.rechteck(x + (0 if blick > 0 else -1), y, 2, 1, (20, 60, 30))
    else:
        b.rechteck(x + (0 if blick > 0 else -1), y - 1, 2, 2, (255, 255, 255))
        b.rechteck(x + blick, y - 1, 1, 2, (16, 20, 34))
        b.setze(x + 2 * blick, y + 1, (230, 50, 80))


def lider(b, x, y, farbe=(96, 92, 140)):
    """Geschlossene Augen für die größere Maus aus _stoeberkiste (Mitte x, Füße y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 3, y - 4, 2, 1, farbe)
    b.rechteck(x + 2, y - 4, 2, 1, farbe)


UHU, UHU_D, UHU_H = (190, 120, 66), (126, 72, 48), (240, 196, 130)


def uhukopf(b, x, y, augen="auf", blick=0, hell=1.0):
    """Riesiger Eulenkopf von vorn, 31 breit, füllt die Höhe; y = Mitte der Augen; augen: auf, zu oder rund (nur die gelben Scheiben, ohne Pupille)."""
    from _form import oval
    oval(b, x, y + 1.5, 15, 8.5, UHU)
    for s in (-1, 1):                                   # Federohren
        for k in range(5):
            b.rechteck(x + s * (10 + k) - (2 if s < 0 else 1), y - 4 - k, 4, 2, UHU)
        scheibe(b, x + s * 8, y, 5.6, UHU_H)
    for k in range(5):                                  # Brustfedern
        for q in range(4):
            b.rechteck(x - 12 + 6 * k + 3 * (q % 2), y + 6 + q, 2, 1, UHU_D)
    uhuaugen(b, x, y, augen, blick)
    for k, h in enumerate((3, 2, 1)):                   # Schnabel
        b.rechteck(x - h // 2 - (h == 2) * 0, y + 1 + k, h, 1, (255, 150, 40))


def uhuaugen(b, x, y, augen="auf", blick=0, nur=0, lid=1.0):
    """Die beiden gelben Augen des Uhus; nur = -1 oder 1 zeigt eines davon; lid 0 bis 1 = wie weit sie offen sind."""
    for s in (-1, 1):
        if nur and s != nur:
            continue
        ex = x + s * 8
        if augen == "zu":
            b.rechteck(ex - 3, y + 1, 7, 1, (70, 36, 40))
            continue
        ebene = 4.2
        for py in range(y - 5, y + 6):
            for px in range(ex - 5, ex + 6):
                if math.hypot(px - ex, py - y) <= ebene + 0.2 and abs(py - y) <= 4.6 * lid:
                    b.setze(px, py, (255, 226, 90))
        if augen == "auf":
            scheibe(b, ex + blick, y, 1.8, (24, 14, 34))
            b.setze(ex + blick - 1, y - 1, (255, 255, 255))
