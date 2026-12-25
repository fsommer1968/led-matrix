"""Figuren und Kniffe der vierundsiebzigsten Welle in hellen Farben: dichter großer Christbaum, Kugel mit Kappe, Glocke, Hase von der Seite, Bär auf vier Pfoten, mittelgroßer Katerkopf, Schnecke mit Fenster im Haus, Zipfelmütze in jeder Größe und Konfettiregen, der Figuren frei lässt."""

from _buehne import scheibe
from _form import mal
from _stell import zu

DUNKEL, WEISS, GOLD = (24, 14, 40), (255, 255, 255), (255, 206, 50)
TANNE, TANNE_D, TANNE_H = (0, 142, 66), (0, 104, 56), (44, 196, 98)
BUNT = ((255, 80, 90), (255, 214, 60), (90, 190, 255), (130, 230, 120), (255, 130, 220), (255, 150, 60))


def dichtbaum(b, x, oben, halb):
    """Großer dichter Christbaum: halb = halbe Breite je Zeile ab der Zeile oben; unter jeder Zweigstufe liegt ein dunkler Schatten."""
    for k, h in enumerate(halb):
        y = oben + k
        schatten = k and halb[k - 1] > h
        b.rechteck(x - h, y, 2 * h + 1, 1, TANNE_D if schatten else TANNE)
        if k + 1 == len(halb) or halb[k + 1] < h:
            b.setze(x - h, y, TANNE_H)
            b.setze(x + h, y, TANNE_H)


def dicke_kugel(b, x, y, farbe=(255, 44, 60), kappe=True):
    """Dicke Christbaumkugel, 5 breit und 4 hoch, oberste Zeile y, Mitte bei x, mit Glanz und goldener Kappe darüber."""
    x, y = round(x), round(y)
    for dy, w in enumerate((3, 5, 5, 3)):
        b.rechteck(x - w // 2, y + dy, w, 1, farbe)
    b.setze(x - 1, y + 1, WEISS)
    b.setze(x - 1, y, (255, 170, 170) if farbe[0] > 200 else WEISS)
    if kappe:
        b.setze(x, y - 1, GOLD)


GLOCKE = ["....ggg....", "...ggggg...", "..gwggggo..", "..gwggggo..", "..gwggggo..", ".ggwggggoo.", "ggggggggooo", "ooooooooooo"]


def glocke(b, x, y, schief=0, kloeppel=False):
    """Goldene Glocke, 11 breit und 8 hoch, Mitte bei x, unterste Zeile y; schief = um so viele Spalten hängt sie oben zur Seite."""
    x, y = round(x), round(y)
    for k, z in enumerate(GLOCKE):
        dx = round(schief * (7 - k) / 7)
        for c, f in enumerate(z):
            if f != ".":
                b.setze(x - 5 + c + dx, y - 7 + k, {"g": (255, 200, 50), "w": (255, 246, 190), "o": (222, 140, 30)}[f])
    if kloeppel:
        b.rechteck(x - 1, y + 1, 3, 1, (222, 140, 30))


SEITENHASE = ["...ww.ww.", "...wp.wp.", "....wwww.", "....wwkww", ".wwwwwwwp", "wwwwwwww.", "wwwwwww..", ".ww..ww.."]


def seitenhase(b, x, y, f, links=False, geht=False, froh=False, versatz=0, fell=(246, 246, 255)):
    """Hase von der Seite, 9 breit und 8 hoch, schaut nach rechts; fell = seine Farbe (im Schnee besser braun)."""
    z = list(SEITENHASE)
    if zu(f, 50, 12 + versatz) or froh and (f // 9) % 2:
        z[3] = "....wwpww"
    if geht and (f // 3) % 2:
        z[-1] = "ww.....ww"
    mal(b, x + 0.5, y, z, {"w": fell, "p": (255, 150, 180), "k": (20, 15, 40)}, links)


LAUFBAER = ["..........bb.bb..", "..........bbbbbb.", "..bbbbbbbbbbbkbnn", ".bbbbbbbbbbbbbbnk", "bbbbbbbbbbbbbbbn.", "bbbbbbbbbbbbb....", "bbbbbbbbbbbbb....", ".bbbb..bbbb......", ".bb.....bb......."]


def laufbaer(b, x, y, f, links=False, geht=False, froh=False):
    """Bär auf vier Pfoten von der Seite, 17 breit und 9 hoch, schaut nach rechts; der Rücken liegt sieben Zeilen über den Füßen."""
    z = list(LAUFBAER)
    if zu(f, 52, 18) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "n")
    if geht and (f // 5) % 2:
        z[7], z[8] = ".bbbb..bbbb......", "...bb..bb........"
    mal(b, x + 0.5, y, z, {"b": (190, 114, 54), "n": (245, 208, 155), "k": DUNKEL}, links)


KATERKOPF = [".o.........o.", ".oo.......oo.", ".opo.ddd.opo.", ".ooooooooooo.", "ooooooooooooo", "oogggooogggoo", "oogkgooogkgoo", "oooowwwwwoooo", "ooowwwnwwwooo", ".oowwkwkwwoo.", "..ooowwwooo.."]
KKF = {"o": (255, 140, 40), "p": (255, 150, 160), "d": (206, 92, 24), "g": (190, 255, 150), "k": DUNKEL, "l": (140, 60, 20), "w": (255, 245, 230), "n": (255, 90, 130)}


def katerkopf(b, x, y, f, augen="auf", blick=0):
    """Mittelgroßer Katerkopf von vorn, 13 breit und 11 hoch, Mitte bei x, Kinn auf Zeile y; augen: auf, zu, froh, weit; blick -1 bis 1."""
    z = list(KATERKOPF)
    if augen in ("zu", "froh") or augen == "auf" and zu(f, 52, 20):
        z[5] = "oolllooollloo" if augen == "froh" else "ooooooooooooo"
        z[6] = "oloooloooloo"[:6] + "ol" + "ooo" + "lo" if augen == "froh" else "oolllooollloo"
    elif blick:
        z[6] = "ookggoookggoo" if blick < 0 else "ooggkoooggkoo".replace("ooo", "oo") + "o"
    if augen == "weit":
        z[4] = "oogggooogggoo"
        z[5] = z[6]
    mal(b, x + 0.5, y, [r[:13] for r in z], KKF)


def hausschnecke(b, x, y, f, licht=False, gast=None, links=False, haus=(236, 104, 84), haus_d=(186, 62, 70), kriecht=False):
    """Dicke Schnecke mit rundem Haus, 20 breit und 10 hoch; x = Mitte vom Haus, y = Sohle; im Haus ist ein Fenster, dahinter brennt auf Wunsch Licht; gast(b, x, y) zeichnet hinein."""
    x, y, s = round(x), round(y), -1 if links else 1
    leib, leib_d = (255, 214, 130), (222, 164, 90)
    lang = 1 if kriecht and (f // 8) % 2 else 0
    for dx in range(-7, 11 + lang):
        b.setze(x + s * dx, y, leib_d)
        if dx > -6:
            b.setze(x + s * dx, y - 1, leib)
    for k in range(5):                                  # Hals und Kopf
        b.rechteck(min(x + s * (8 + lang), x + s * (10 + lang)), y - 2 - k, 3, 1, leib)
    b.setze(x + s * (11 + lang), y - 5, leib)
    b.setze(x + s * (11 + lang), y - 4, leib)
    for d in (8, 11):                                   # Fühler mit Augen
        b.setze(x + s * (d + lang), y - 7, leib)
        b.setze(x + s * (d + lang), y - 8, (150, 90, 80))
    if zu(f, 54, 20):
        b.setze(x + s * (10 + lang), y - 5, leib_d)
    else:
        b.setze(x + s * (10 + lang), y - 5, DUNKEL)
    b.setze(x + s * (11 + lang), y - 3, (226, 90, 100))
    scheibe(b, x, y - 5, 4.4, haus_d)
    scheibe(b, x, y - 5, 3.4, haus)
    b.rechteck(x - 3, y - 7, 6, 4, (255, 226, 110) if licht else (70, 40, 90))
    if gast:
        gast(b, x, y - 4)


def zipfel(b, x, y, w, links=False):
    """Rote Zipfelmütze in jeder Größe: w = Breite des weißen Rands (ungerade, 3 bis 15), Mitte bei x, der Rand liegt auf Zeile y."""
    x, y, w = round(x), round(y), round(w) | 1
    s, h = -1 if links else 1, max(2, round(w * 0.33))
    halb = w // 2
    b.rechteck(x - halb, y, w, 1, WEISS)
    for k in range(1, h + 1):
        a = round(halb * (1 - k / (h + 1)) * 0.95)
        v = round(s * k * 0.9) if w > 5 else 0
        b.rechteck(x - a + v, y - k, 2 * a + 1, 1, (240, 40, 60))
    q = 1 if w < 9 else 2
    zx = x + (round(s * h * 0.9) + s * 2 if w > 5 else s)
    b.rechteck(min(zx, zx + s * (q - 1)), y - h - (0 if w > 5 else 0), q, q, WEISS)


def konfettiregen(b, u, n=22, x0=0, x1=64, boden=13, frei=()):
    """Buntes Konfetti fällt langsam und verschwindet am Boden; frei = (x0, x1, y0, y1)-Felder, in denen keines gezeichnet wird; u = Bilder seit dem Anfang."""
    if u < 0:
        return
    for k in range(n):
        y = (u * 0.34 + k * 5.3) % (boden + 6) - 3
        if u * 0.34 < y:                                # es kommt von oben herein
            continue
        x = x0 + (k * 23 + 7 * (k % 4)) % (x1 - x0) + (u // 9 + k) % 2
        if y < boden and not any(a <= x <= e and o <= y <= t for a, e, o, t in frei):
            b.setze(x, y, BUNT[k % 6])
