"""Große Gesichter und Kleinkram der dreißigsten Welle: Weihnachtsmannkopf, Zipfelmützen und ein Arm mit Handschuh."""
from _form import mal, strich
from _stell import zu

HAUT, BART, BART_D = (244, 200, 165), (250, 250, 255), (196, 206, 240)
KOPF = ["....hhhhhhhhh....", "...hhhhhhhhhhh...", "..hhhwwhhhwwhhh..", "..hhhkkhhhkkhhh..", "..hrrhhnnnhhrrh..",
        ".wwwwwwwwwwwwwww.", "wwwwwwwmmmwwwwwww", "wwwwwwwwwwwwwwwww", ".wwwdwwwwwwwdwww.", "..wwwwwwwwwwwww.."]
KOPFF = {"h": HAUT, "w": BART, "d": BART_D, "k": (25, 18, 45), "r": (255, 130, 125), "n": (240, 120, 110), "m": (200, 50, 70)}


def santa(bild, cx, oben, f, augen="auf", farben=None):
    """Kahler Weihnachtsmannkopf von vorn, 17 breit und 10 hoch; oben = Zeile des Scheitels. augen: auf, zu, froh, weit."""
    z = list(KOPF)
    if augen == "zu" or augen == "auf" and zu(f, 58, 30):
        z[3] = "..hhhhhhhhhhhhh.."
        z[4] = "..hhkkhnnnhkkhh.."
    elif augen == "froh":
        z[3] = "..hhkhkhhhkhkhh.."
        z[2] = "..hhhkhhhhhkhhh.."
    elif augen == "weit":
        z[1] = "...hhwwhhhwwhh..."
        z[2] = "..hhhwwhhhwwhhh.."
        z[3] = "..hhhkwhhhkwhhh.."
    mal(bild, cx + 0.5, oben + 9, z, {**KOPFF, **(farben or {})})


def muetze(bild, cx, unten, breit, hoch, farbe, rand=(255, 255, 255), dunkel=None, schief=1):
    """Zipfelmütze mit weißem Rand (unterste Zeile) und Bommel; breit ungerade, hoch mit Bommel gezählt."""
    cx, unten = round(cx), round(unten)
    halb = breit // 2
    dick = 2 if hoch > 5 else 1
    bild.rechteck(cx - halb, unten - dick + 1, 2 * halb + 1, dick, rand)
    n = hoch - dick - 1
    for k in range(n):
        h = max(0, round((halb - 1) * (1 - (k + 0.3) / n)))
        bild.rechteck(cx - h, unten - dick - k, 2 * h + 1, 1, farbe)
        if dunkel and h > 1:
            bild.setze(cx + h, unten - dick - k, dunkel)
    b = 2 if hoch > 5 else 1
    bild.rechteck(cx + (schief if b > 1 else 0) - (b - 1), unten - hoch + 1, b, b, rand)


def arm(bild, x0, y0, x1, y1, farbe=(215, 30, 45), hand=(60, 170, 90)):
    """Dicker Ärmel von der Schulter (x0, y0) bis zum Handschuh bei (x1, y1)."""
    strich(bild, [(x0, y0), (x1, y1)], farbe, 3)
    bild.rechteck(round(x1), round(y1), 3, 3, hand)
