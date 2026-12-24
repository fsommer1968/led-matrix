"""Figuren und Kniffe der vierundsechzigsten Welle in hellen Farben: große Ziffern 9 und 6, bunter Kringel, riesiger Hundekopf, Wolke mit Pustebacken, Glühwürmchen, Spatz, Bär mit wanderndem Blick, runder Keks und Mond in Phasen."""
import math

from _buehne import scheibe
from _form import mal, oval
from _sammelsurium import BAERCHEN, BCF
from _stell import zu

DUNKEL, WEISS = (30, 14, 36), (255, 255, 255)
NEUN = [".yyyyy.", "yyyyyyy", "yy...yy", "yy...yy", "yyyyyyy", ".yyyyyy", ".....yy", "yy...yy", "yyyyyyy", ".yyyyy."]
SECHS = [z[::-1] for z in reversed(NEUN)]
ACHT = [".yyyyy.", "yyyyyyy", "yy...yy", "yyyyyyy", ".yyyyy.", "yyyyyyy", "yy...yy", "yy...yy", "yyyyyyy", ".yyyyy."]
BUNT = ((255, 70, 90), (255, 214, 60), (80, 220, 120), (80, 170, 255), (230, 110, 255), (255, 150, 50))


def wirbel(b, x, y, r, winkel, farben=((255, 70, 120), (255, 220, 70), (70, 200, 255)), dreh=0.5):
    """Bunter Kringel um (x, y): eine Scheibe aus geschwungenen farbigen Streifen, die sich mit winkel dreht."""
    n = len(farben)
    for py in range(math.floor(y - r - 1), math.ceil(y + r + 2)):
        for px in range(math.floor(x - r - 1), math.ceil(x + r + 2)):
            d = math.hypot(px - x, py - y)
            if d <= r + 0.2:
                w = (math.atan2(py - y, px - x) - winkel) / (2 * math.pi) * n + d * dreh
                b.setze(px, py, farben[math.floor(w) % n])


FELL, OHR, SCHNAUZE = (246, 206, 140), (176, 98, 52), (255, 240, 214)


def hundekopf(b, x, y, augen="auf", mund="zu", blick=0, zunge=0):
    """Riesiger Hundekopf von vorn mit braunen Schlappohren, 33 breit, füllt die Höhe; y = Mitte (7); augen: auf, zu, froh; mund: zu, lacht."""
    x, y = round(x), round(y)
    oval(b, x, y, 12, 7.4, FELL)
    for s in (-1, 1):                                   # Schlappohren
        oval(b, x + s * 13, y - 0.5, 3, 6, OHR)
        b.rechteck(x + s * 11 - 2 + (s < 0), y - 7, 4, 3, OHR)
    oval(b, x + 6, y - 2.5, 3.4, 3, OHR)                # ein brauner Fleck um das eine Auge
    oval(b, x, y + 4, 6.5, 3.6, SCHNAUZE)
    for s in (-1, 1):
        ex = x + s * 6
        if augen == "auf":
            b.rechteck(ex - 1 + blick, y - 4, 3, 4, DUNKEL)
            b.setze(ex + blick, y - 4, WEISS)
        else:
            b.rechteck(ex - 1, y - 3 + (augen == "zu"), 3, 1, DUNKEL)
            if augen == "froh":
                b.setze(ex - 2, y - 2, DUNKEL)
                b.setze(ex + 2, y - 2, DUNKEL)
    oval(b, x, y + 1.5, 2.6, 1.4, DUNKEL)
    b.setze(x - 1, y, (150, 140, 180))
    b.rechteck(x, y + 3, 1, 2, DUNKEL)
    if mund == "lacht":
        b.rechteck(x - 4, y + 5, 9, 1, (150, 20, 60))
        b.rechteck(x - 2, y + 6, 5, 2 + zunge, (255, 120, 150))
        b.setze(x - 5, y + 4, DUNKEL)
        b.setze(x + 5, y + 4, DUNKEL)
    else:
        b.rechteck(x - 3, y + 5, 7, 1, DUNKEL)
        b.setze(x - 4, y + 4, DUNKEL)
        b.setze(x + 4, y + 4, DUNKEL)


def pustewolke(b, x, y, f, pustet=False, augen="auf", rechts=True, versatz=0, froh=False):
    """Dicke Wolke mit Gesicht, 15 breit und 11 hoch, Mitte bei (x, y); schaut nach rechts oder links und bläst die Backen auf."""
    x, y, s = round(x), round(y), 1 if rechts else -1
    w, d, k = (240, 244, 255), (176, 190, 236), (40, 44, 110)
    for dx, dy, r in ((-4, 1, 3.3), (4, 1, 3.3), (0, -2, 3.6), (-2, 2, 3.0), (3, 2, 3.0)):
        scheibe(b, x + dx, y + dy, r, w)
    b.rechteck(x - 5, y + 5, 11, 1, d)
    zu_ = augen == "zu" or zu(f, 50, 14 + versatz)
    for e in (0, 4):
        ex = x + s * e
        if froh and (f // 9) % 2 or zu_:
            b.rechteck(ex, y - 1, 2, 1, k)
        else:
            b.rechteck(ex, y - 2, 1 if augen != "weit" else 2, 2, k)
    if pustet:                                          # rote Backe und runder Mund
        scheibe(b, x + s * 3, y + 2, 1.4, (255, 150, 170))
        b.rechteck(min(x + s * 6, x + s * 7), y + 1, 2, 2, (110, 120, 200))
    elif froh:
        b.rechteck(x + (0 if s > 0 else -4), y + 2, 5, 1, (220, 60, 110))
        b.rechteck(x + (1 if s > 0 else -3), y + 3, 3, 1, (255, 130, 160))
    else:
        b.rechteck(x + (1 if s > 0 else -3), y + 2, 3, 1, k)


def gluehwurm(b, x, y, f, licht=True, augen="auf", fluegel=0, mund="", dunkel=(98, 98, 140)):
    """Glühwürmchen, rund wie ein Lämpchen, 5 breit und 5 hoch, Mitte unten bei (x, y); fluegel: 0 angelegt (keine Fühler), 1 und 2 im Schlag; mund: froh, gaehnt oder nichts."""
    x, y, k = round(x), round(y), (40, 18, 44)
    c = (255, 232, 90) if licht else dunkel
    if fluegel:
        for s in (-1, 1):
            for n in range(3):                          # Flügel, abwechselnd oben und unten
                b.rechteck(x + s * (3 + n), y - (4 if fluegel == 1 else 2) - (n if fluegel == 1 else 0), 1, 3 - (n == 2), (214, 232, 255))
            b.setze(x + s, y - 5, (170, 180, 230))      # Fühler
            b.setze(x + s * 2, y - 6, (170, 180, 230))
    b.rechteck(x - 1, y - 4, 3, 5, c)
    b.rechteck(x - 2, y - 3, 5, 3, c)
    for s in (-1, 1):
        if augen == "zu":
            b.rechteck(x + s * 1 - (s < 0), y - 2, 2, 1, k)
        elif augen == "auf":
            b.rechteck(x + s, y - 3, 1, 2, k)
    if mund == "froh":
        b.rechteck(x - 1, y if augen == "zu" else y - 1, 3, 1, (220, 60, 90))
    elif mund == "gaehnt":
        b.rechteck(x - 1, y - 1, 3, 2, (255, 120, 150))


SPF = {"b": (196, 120, 70), "k": (20, 12, 30), "o": (255, 190, 60), "w": (255, 232, 196), "t": (130, 76, 48)}


def spatz(b, x, y, f, versatz=0, links=False, fliegt=False, froh=False, zu_=False):
    """Kleiner runder Spatz von der Seite, 5 breit und 5 hoch (Schwanz hinten unten)."""
    z = [".bbb..", ".bkbo.", ".bbww.", "tbbww.", "t.bb.."]
    if zu_ or zu(f, 46, 8 + versatz) or froh and (f // 8 + versatz) % 2:
        z[1] = ".bbbo."
    if fliegt:
        z[2], z[3] = ("bbbww.", "bbbww.") if (f // 2) % 2 else (".tttw.", "tbbww.")
    mal(b, x, y, z, SPF, links)


def schaubaer(b, x, y, f, blick=0, staunt=False, froh=False, haube=0, farben=None, zu_=False):
    """Kleiner Bär von vorn (7×7), dessen Augen wandern: blick -1 links, 0 vorn, 1 rechts, 2 nach oben; haube = so viele Zeilen Schnee liegen auf seinem Kopf."""
    z = list(BAERCHEN)
    if zu_ or zu(f, 50, 14) or froh and (f // 9) % 2:
        z[2] = "bobbbob"
    elif blick == 2:
        z[1], z[2] = "bbkbkbb", "bbbbbbb"
    elif blick:
        z[2] = "kbbbkbb" if blick < 0 else "bbkbbbk"        # nie über der Nase, sonst verschmelzen sie
    if staunt:
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    mal(b, x + 0.5, y, z, {**BCF, **(farben or {})})
    x, y = round(x), round(y)
    if haube:
        b.rechteck(x - 2, y - 6, 5, 1, WEISS)
        if haube > 1:
            b.rechteck(x - 1, y - 7, 3, 1, WEISS)
            b.rechteck(x - 3, y - 6 + 1, 1, 1, WEISS)
        if haube > 2:
            b.rechteck(x - 2, y - 7, 5, 1, WEISS)
            b.rechteck(x - 1, y - 8, 3, 1, WEISS)


def keks4(b, x, y):
    """Runder Keks mit Schokoladenstückchen, 4 breit und 4 hoch, Mitte bei (x, y)."""
    b.figur(round(x) - 2, round(y) - 2, [".cc.", "cdcc", "cccd", ".cc."], {"c": (246, 184, 100), "d": (110, 50, 30)})


def mondphase(b, x, y, r, voll, farbe=(255, 238, 176), schatten=(34, 40, 104)):
    """Mond um (x, y), der von rechts her abnimmt; voll = 1 rund, 0.5 halb, 0 weg; der dunkle Teil schimmert schwach."""
    for py in range(math.floor(y - r - 1), math.ceil(y + r + 2)):
        for px in range(math.floor(x - r - 1), math.ceil(x + r + 2)):
            dx, dy = px - x, py - y
            if math.hypot(dx, dy) <= r + 0.2:
                rand = math.sqrt(max(0, (r + 0.2) ** 2 - dy * dy))
                hell = dx <= rand * (2 * voll - 1) and voll > 0
                c = farbe if hell else schatten
                if c:
                    b.setze(px, py, c)
