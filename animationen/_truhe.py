"""Figuren und Kniffe der achtunddreißigsten Welle: Kater mit großem Gesicht, Hund, Mäuse von vorn, Glanz am Baum und ein Bildausschnitt."""
from _form import mal, tannenbaum
from _requisiten import KATER, KATERF
from _stell import zu
from basis import Bild

LEIB = [".oooooo.", "oooooooo", "oooooooo", ".oo..oo."]
SITZT = ["..ooo..", ".ooooo.", ".owwwo.", "oowwwoo"]
HUND = ["......bb....", ".....bhhh...", ".....bhkhh..", ".....bhhhhn.", ".hhhhhhhhh..", ".hhhhhhhh...", ".hhhhhhhh...", ".hh...hh....", ".hh...hh...."]
HUNDSITZT = [".bb....", "bhhh...", "bhkhh..", "bhhhhn.", ".hhhh..", "hhhhh..", "hhhhhh.", "hhh.hh."]
HF = {"h": (250, 228, 184), "b": (196, 106, 50), "k": (24, 16, 40), "n": (60, 40, 70), "z": (255, 100, 130)}
MAUSVORN = ["a...a", ".bbb.", "bkbkb", ".bab.", ".bbb."]
MVF = {"a": (255, 120, 160), "b": (196, 200, 226), "k": (18, 12, 34)}
LAMPEN = ((255, 70, 80), (255, 215, 60), (90, 170, 255), (255, 120, 220), (255, 150, 40))


def _gesicht(z, augen, maul):
    """augen: auf, zu, weit, links; maul: zu, auf, zunge."""
    if augen == "zu":
        z[3] = "ooooooo"
    elif augen == "links":
        z[3] = "okgokgo"
    elif augen == "weit":
        z[2], z[3] = "oggoggo", "ogkogko"
    if maul == "auf":
        z[5], z[6] = "wwkkkww", ".okkko."
    elif maul == "zunge":
        z[5], z[6] = "wwwnwww", ".oonoo."
    return z


def kater(b, x, y, f, links=False, geht=False, augen="auf", maul="zu", nickt=0, farben=None):
    """Kater auf vier Pfoten mit großem Gesicht: 13 breit, 10 hoch; reicht von x-8 bis x+4 (gespiegelt umgekehrt)."""
    x, y, s = round(x), round(y), -1 if links else 1
    fb = {**KATERF, **(farben or {})}
    z = list(LEIB)
    if geht and (f // 4) % 2:
        z[3] = "oo....oo"
    mal(b, x + 4 if links else x - 3, y, z, fb)
    for k in range(4):
        b.setze(x - s * (8 + (1 if k > 1 and (f // 7) % 2 else 0)), y - 2 - k, fb["o"])
    if augen == "auf" and zu(f, 52, 14):
        augen = "zu"
    if links and augen == "auf":
        augen = "links"
    mal(b, x + (0.5 - 1 if links else 1.5), y - 3 + nickt, _gesicht(list(KATER), augen, maul), fb)


def katersitzt(b, x, y, f, augen="auf", maul="zu", nickt=0, farben=None):
    """Kater sitzt von vorn, 7 breit und 11 hoch."""
    x, y = round(x), round(y)
    fb = {**KATERF, **(farben or {})}
    mal(b, x + 0.5, y, SITZT, fb)
    s = (f // 9) % 2
    b.setze(x + 4, y, fb["o"])
    b.setze(x + 5, y - s, fb["o"])
    if augen in ("auf", "links") and zu(f, 52, 14):
        augen = "zu"
    mal(b, x + 0.5, y - 4 + nickt, _gesicht(list(KATER), augen, maul), fb)


def hund(b, x, y, f, links=False, geht=False, sitzt=False, froh=False, schnuppert=False, farben=None):
    """Heller Hund mit braunem Ohr, 12 breit und 9 hoch (sitzend 7 breit und 8 hoch)."""
    z = list(HUNDSITZT if sitzt else HUND)
    if zu(f, 48, 20) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "h")
    if froh:
        z[4] = z[4][:-3] + "z" + z[4][-2:] if sitzt else ".hhhhhhhhz.."
    if geht and (f // 4) % 2 and not sitzt:
        z[-1] = "hh.....hh..."
    if schnuppert and not sitzt:
        z = ["............"] + z[:3] + [".hhhhbhhhhn.", ".hhhhhhhhh.."] + z[6:]
    fb = {**HF, **(farben or {})}
    mal(b, x, y, z, fb, links)
    s = -1 if links else 1
    w = (f // (4 if froh else 8)) % 2
    if sitzt:
        b.setze(round(x) - s * (4 if not links else 3), round(y) - w, fb["h"])
    else:
        for k in range(3):
            b.setze(round(x) - s * (6 if not links else 5) - s * (w if k else 0), round(y) - 5 - k, fb["h"])


def mausvorn(b, x, y, f, versatz=0, froh=False, schreck=False, farben=None, zu_=False):
    """Maus von vorn, 5 breit und 5 hoch."""
    z = list(MAUSVORN)
    if zu_ or zu(f, 44, 6 + versatz) or froh and (f // 9 + versatz) % 2:
        z[2] = "bbbbb"
    if schreck:
        z[3] = ".bkb."
    mal(b, x + 0.5, y, z, {**MVF, **(farben or {})})


def baumlicht(b, x, oben, unten, f, an=True, voll=False):
    """Christbaum ohne Spitze mit Lämpchen in weiten Abständen; voll = alle leuchten."""
    tannenbaum(b, x, oben, unten)
    k = 0
    for y in range(oben + 2, unten + 1, 2):
        breit = (0, 0, 1, 2, 1, 3, 4, 5, 3, 5, 7, 8)[min(11, y - oben)]
        for dx in range(-breit, breit + 1, 4):
            c = LAMPEN[k % 5]
            if not an:
                c = (40, 80, 70)
            elif not voll and (f // 14 + k) % 3 == 0:
                c = tuple(v // 2 for v in c)
            b.setze(x + dx, y, c)
            k += 1


class Ausschnitt(Bild):
    """Zeichnet nur innerhalb eines Fensters auf ein vorhandenes Bild."""

    def __init__(self, bild, x0, y0, x1, y1):
        self.px, self.f = bild.px, (x0, y0, x1, y1)

    def setze(self, x, y, farbe):
        x, y = int(round(x)), int(round(y))
        x0, y0, x1, y1 = self.f
        if x0 <= x <= x1 and y0 <= y <= y1:
            super().setze(x, y, farbe)


def gross(b, x, y, zeilen, farben, p, links=False):
    """Eigene Figur, auf den Anteil p (0 bis 1) verkleinert; Mitte unten bei (x, y) – so wächst etwas aus einem Fass heraus."""
    breit, hoch = max(map(len, zeilen)), len(zeilen)
    bn, hn = max(1, round(breit * p)), max(1, round(hoch * p))
    klein = []
    for r in range(hn):
        z = zeilen[min(hoch - 1, int((r + 0.5) * hoch / hn))].ljust(breit, ".")
        klein.append("".join(z[min(breit - 1, int((c + 0.5) * breit / bn))] for c in range(bn)))
    mal(b, x, y, klein, farben, links)
