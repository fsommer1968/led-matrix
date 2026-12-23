"""Kleine Hilfen der zweiundvierzigsten Welle: Zuckerstange, Krone, Verbeugung, Schnecke, runde Vögel, Vorhangbühne und Tempo-Striche."""
from _form import mal
from _stell import zu

ROT, WEISS, GOLD = (240, 40, 60), (255, 255, 255), (255, 210, 60)

VOGEL = {"duenn": [".bb.", "bkbo", "bbb.", ".r.."], "dick": [".bbb..", "bbkbo.", "brrbb.", "brrrb.", ".rrb.."],
         "rund": ["..bbb..", ".bbkbo.", "bbbbbbb", "brrrrrb", "brrrrrb", ".brrrb."]}
SCHNECKE = ["....sss....", "...stttsf.f", "..sttsttsff", "..stsstts.f", "..sttttsfff", "ffffffffff."]


def zuckerstange(b, x, oben, hoch, licht=0.0, ab=99):
    """Zuckerstange, Stiel zwei Pixel breit ab Spalte x, Haken nach rechts; ab Zeile ab mit licht aufgehellt (im Eis)."""
    x, oben = round(x), round(oben)
    orte = [(x + 1, oben), (x + 2, oben), (x + 3, oben), (x + 4, oben), (x + 4, oben + 1), (x + 5, oben + 1), (x + 4, oben + 2), (x + 5, oben + 2)]
    orte += [(x + d, oben + k) for k in range(1, hoch) for d in (0, 1)]
    for px, py in orte:
        c = ROT if ((px + py) // 2) % 2 else WEISS
        if py >= ab:
            c = tuple(round(v + (w - v) * licht) for v, w in zip(c, (150, 214, 250)))
        b.setze(px, py, c)


def krone(b, x, y, farbe=GOLD):
    """Kleine Krone, 5 breit und 3 hoch, Mitte x, unterste Zeile y."""
    mal(b, x + 0.5, y, ["y.y.y", "yyyyy", "yryry"], {"y": farbe, "r": (255, 80, 110)})


def verneigt(zeilen, weg):
    """Dieselbe Figur ohne die Zeilen in weg: der Kopf sinkt nach unten, als mache sie einen Knicks."""
    return [z for k, z in enumerate(zeilen) if k not in weg]


def vogel(b, x, y, f, art="duenn", links=False, geht=False, farbe=(90, 140, 250), bauch=(255, 150, 60), versatz=0):
    """Kleiner Vogel in drei Größen, Füße auf Zeile y."""
    z = list(VOGEL[art])
    if zu(f, 46, 9 + versatz):
        z = [r.replace("k", "b") for r in z]
    fb = {"b": farbe, "r": bauch, "k": (16, 14, 40), "o": (255, 215, 60)}
    mal(b, x, y - 1, z, fb, links)
    x = round(x)
    s = 1 if geht and (f // 4 + versatz) % 2 else 0
    b.setze(x - 1 + s, y, fb["o"])
    b.setze(x + 1 - s, y, fb["o"])


def schnecke(b, x, y, f, links=False, haus=(255, 120, 60), streif=(255, 210, 120), leib=(250, 220, 160)):
    """Schnecke, 11 breit und 6 hoch, kriecht (der Leib zieht sich zusammen)."""
    z = list(SCHNECKE)
    if (f // 7) % 2:
        z[5] = ".fffffffff."
    mal(b, x, y, z, {"s": haus, "t": streif, "f": leib}, links)
    x0 = round(x - 5.5)
    for k in (9, 10):                                   # Augen an den Fühlern
        px = x0 + (10 - k if links else k)
        b.setze(px, round(y) - 4 - (1 if k == 10 else 0), (30, 20, 50) if k == 10 else leib)


def buehne(bild, leer, wand, vorhang=(150, 50, 190), dunkel=(106, 30, 150), holz=(206, 128, 76), holz_d=(134, 80, 60), breit=4, boden=13):
    """Kleine Bühne mit Vorhang an beiden Seiten auf beide Ebenen."""
    for b in (bild, leer):
        b.rechteck(0, 0, 64, boden, wand)
        for x in (0, 64 - breit):
            for k in range(breit):
                b.rechteck(x + k, 0, 1, boden, vorhang if k % 2 else dunkel)
        b.rechteck(0, boden, 64, 1, holz)
        b.rechteck(0, boden + 1, 64, 15 - boden, holz_d)


def fahrtwind(b, f, x, y, zeilen=3, weit=7, farbe=(220, 235, 255), rechts=True):
    """Waagerechte Striche hinter etwas, das schnell fährt; x = hinteres Ende."""
    for k in range(zeilen):
        u = (f * 2 + 5 * k) % 9
        n = 3 + k % 2
        for q in range(n):
            px = x - u - q if rechts else x + u + q
            if u + q < weit + 3:
                b.setze(px, y + 2 * k, farbe)
