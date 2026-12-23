"""Figuren und Kniffe der sechsundfünfzigsten Welle in hellen Farben: Straßenlaterne mit Augen, Stern mit Gesicht, Socke, radelnder Bär, Honigtopf, Zebra, Schneeflocke mit Gesicht, Flamingo mit Schlittschuh und kleine Bärin."""
import math

from _form import mal
from _sammelsurium import BAERCHEN
from _spielkiste import vieleck
from _stell import zu

LATERNE = ["...k...", "..kkk..", ".kkkkk.", ".yyyyy.", ".yeyey.", ".yyyyy.", ".kkkkk.", "...k...", "...k...", "...k...", "...k...", "..kkk.."]
LATERNEF = {"k": (136, 148, 206), "y": (255, 224, 110), "e": (60, 36, 60)}
RADBAER = ["....bb..bb", "...bbbbbbb", "...bbbkbbk", "..bbbbbbnn", "..bbbbbbnk", ".bbbbbbbb.", ".bbbbbbb..", ".bbbbbb..."]
RBF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34)}
SOCKE = [".www", ".ccc", "cccc", "ccc."]
TOPF = [".yyyy.", "wyywyw", "cycyyc", "cccycc", ".cccc."]
TOPFF = {"c": (90, 140, 255), "w": (230, 240, 255), "y": (255, 204, 40)}


def laterne(b, x, y, f, augen="auf", blick=1):
    """Straßenlaterne, 7 breit und 12 hoch, Fuß auf Zeile y; augen: ohne, auf, zu, froh."""
    z = list(LATERNE)
    if augen == "ohne":
        z[4] = ".yyyyy."
    elif augen in ("zu", "froh") or zu(f, 52, 18):
        z[4] = ".yyyyy."
        z[5] = ".yeyey."
    elif blick > 0:
        z[4] = ".yyeye."
    elif blick < 0:
        z[4] = ".eyeyy."
    mal(b, x + 0.5, y, z, LATERNEF)


def fuenfstern(x, y, r, dreh=0.0, innen=0.52):
    """Eckpunkte eines fünfzackigen Sterns um (x, y); die erste Spitze zeigt nach oben, dann geht es im Uhrzeigersinn."""
    return [(x + (r if k % 2 == 0 else r * innen) * math.sin(k * math.pi / 5 + dreh), y - (r if k % 2 == 0 else r * innen) * math.cos(k * math.pi / 5 + dreh))
            for k in range(10)]


def gesichtstern(b, x, y, r, f, augen="auf", mund="froh", farbe=(255, 214, 60), dreh=0.0, ohne=None):
    """Dicker Stern mit Gesicht um (x, y); augen: auf, zu, fest (zugekniffen), eins (nur das rechte offen), froh; mund: froh, o, bang."""
    p = fuenfstern(x, y, r, dreh)
    if ohne is not None:
        a, c = p[2 * ohne - 1], p[2 * ohne + 1]
        p[2 * ohne] = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
    vieleck(b, p, farbe)
    x, y, k = round(x), round(y), (70, 30, 50)
    if augen == "auf" and zu(f, 54, 20):
        augen = "zu"
    for s in (-1, 1):
        if augen == "auf" or augen == "eins" and s > 0:
            b.rechteck(x + 2 * s - (s > 0), y - 1, 1, 2, k)
        elif augen == "froh":
            b.setze(x + 2 * s - (s > 0), y - 1, k)
            b.setze(x + 2 * s - (s > 0) - 1, y, k)
            b.setze(x + 2 * s - (s > 0) + 1, y, k)
        else:
            b.rechteck(x + 2 * s - (s > 0) - (s < 0), y, 2, 1, k)
    if mund == "froh":
        b.rechteck(x - 1, y + 2, 2, 1, (220, 60, 90))
    elif mund == "o":
        b.setze(x - 1, y + 2, (220, 60, 90))
    elif mund == "bang":
        b.setze(x - 1, y + 2, k)
        b.setze(x, y + 2, k)


def socke(b, x, y, farbe, bund=(255, 255, 255), links=False, dunkel=1.0):
    """Kleine Socke, 4 breit und 4 hoch, oberste Zeile y, Mitte bei x."""
    c = tuple(round(v * dunkel) for v in farbe)
    mal(b, x, y + 3, SOCKE, {"w": tuple(round(v * dunkel) for v in bund), "c": c}, links)


def radbaer(b, x, y, f, augen="auf"):
    """Kleiner Bär von der Seite im Sattel, 10 breit und 8 hoch, ohne Beine; schaut nach rechts."""
    z = list(RADBAER)
    if augen == "zu" or augen == "auf" and zu(f, 50, 24):
        z[2] = "...bbbnbbn"
    elif augen == "weit":
        z[1], z[2] = "...bbbwbbw", "...bbbkbbk"
    mal(b, x, y, z, {**RBF, "w": (255, 255, 255)})


def honigtopf(b, x, y):
    """Kleiner Honigtopf, 6 breit und 5 hoch, unterste Zeile y; der Honig läuft über."""
    mal(b, x, y, TOPF, TOPFF)


ZEBRA = ["..........w.w..", ".........swwww.", "........swwkwww", "........wswwwgg", ".wswwswwswwswgg", "wwswwswwswws...", "wwswwswwswws...", "s.swwswwswws...", "s.w.w...w.w....", "..s.s...s.s....", "..g.g...g.g...."]
ZEBRAF = {"w": (252, 252, 255), "s": (26, 18, 60), "k": (24, 14, 40), "g": (176, 150, 214)}


def zebra(b, x, y, f, links=False, geht=False, staunt=False):
    """Zebra, 15 breit und 11 hoch, schaut nach rechts."""
    z = list(ZEBRA)
    if zu(f, 50, 18) and not staunt:
        z[2] = z[2].replace("k", "g")
    if geht and (f // 4) % 2:
        z[8], z[9], z[10] = "s..ww....ww....", "...ss....ss....", "...gg....gg...."
    mal(b, x, y, z, ZEBRAF, links)


FLOCKE = ["....w....", ".w..w..w.", "..wwwww..", "..wkwkw..", "wwwkwkwww", "..wwwww..", "..wwmww..", ".w..w..w.", "....w...."]
FLOCKE_M = ["...w...", ".w.w.w.", "..www..", "wwkwkww", "..wmw..", ".w.w.w.", "...w..."]
FLOCKE_K = ["w.w.w", ".www.", "wwwww", ".www.", "w.w.w"]


def flockengesicht(b, x, y, f, groesse=3, bang=False, froh=False):
    """Schneeflocke mit Gesicht um (x, y); groesse 3 = 9×9, 2 = 7×7, 1 = 5×5, 0 = Tropfen."""
    fb = {"w": (240, 248, 255), "k": (40, 50, 120), "m": (255, 100, 150)}
    if groesse >= 3:
        z = list(FLOCKE)
        if zu(f, 48, 12) or froh and (f // 9) % 2:
            z[3] = "..wwwww.."
        if bang:
            z[6] = "..wkkkw.."
        mal(b, x + 0.5, y + 4, z, fb)
    elif groesse == 2:
        z = list(FLOCKE_M)
        if bang:
            z[4] = "..wkw.."
        mal(b, x + 0.5, y + 3, z, fb)
    elif groesse == 1:
        mal(b, x + 0.5, y + 2, FLOCKE_K, fb)
    else:
        b.rechteck(round(x) - 1, round(y) - 1, 2, 2, (170, 220, 255))


FLAMI = ["......ppp.", "......pkpw", "......p..n", "......pp..", ".......p..", ".ppppppp..", "pppppppp..", "pddddpp...", "..pppp...."]
FLAMIF = {"p": (255, 120, 170), "d": (255, 180, 205), "k": (40, 20, 50), "w": (255, 250, 235), "n": (60, 40, 80)}


def flami(b, x, y, f, links=False, schuh=False, einbein=False, zu_=False, hinten=False):
    """Flamingo auf dem Eis, 10 breit; y = Zeile der Füße, 12 Zeilen darüber der Kopf. schuh = ein roter Schlittschuh am Standbein (Kufe auf y + 1);
    hinten = er dreht den Kopf nach hinten weg."""
    z = list(FLAMI)
    if zu_ or zu(f, 50, 16):
        z[1] = z[1].replace("k", "d")
    x, y, s = round(x), round(y), -1 if links else 1
    if hinten:                                          # beleidigt: der Schnabel zeigt nach hinten
        z[0:3] = [".....ppp..", "....wpkp..", "....n..p.."]
    mal(b, x, y - 4, z, FLAMIF, links)
    bein, m = (255, 90, 120), x - s - (1 if not links else 0)
    b.rechteck(m, y - 3, 1, 4, bein)
    if einbein:                                         # das andere Bein ist angewinkelt
        b.rechteck(min(m + 2 * s, m + 3 * s), y - 3, 2, 1, bein)
        b.setze(m + 2 * s, y - 2, bein)
    else:
        b.rechteck(m + 3 * s, y - 3, 1, 4, bein)
        if not schuh:
            b.setze(m + 4 * s, y, bein)
    if schuh:
        schlittschuh(b, m, y, links)
    else:
        b.setze(m + s, y, bein)


def schlittschuh(b, x, y, links=False, schaft=1):
    """Roter Schlittschuh, 5 breit; x = Schaft (so viele Zeilen hoch), Sohle auf y, Kufe auf y + 1."""
    s = -1 if links else 1
    x, y = round(x), round(y)
    b.rechteck(min(x, x + s), y - schaft, 2, schaft, (240, 50, 70))
    if schaft > 1:
        b.rechteck(min(x, x + s), y - schaft, 2, 1, (255, 255, 255))
    b.rechteck(min(x, x + 2 * s), y, 3, 1, (240, 50, 70))
    b.rechteck(min(x - s, x + 3 * s), y + 1, 5, 1, (225, 235, 255))


BAERIN = {"b": (238, 172, 104), "o": (255, 222, 170), "n": (255, 236, 200), "k": (24, 14, 34)}


def baerin(b, x, y, f, zu_=False, froh=False, staunt=False, geht=False):
    """Kleine Bärin wie baerchen, aber honigblond und mit einer rosa Blume am Ohr; 7 breit und 9 hoch."""
    z = list(BAERCHEN)
    if zu_ or zu(f, 50, 34) or froh and (f // 9) % 2:
        z[2] = "bobbbob" if zu_ or froh else "bbbbbbb"
    if staunt:
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    if geht and (f // 4) % 2:
        z[-1] = "..bbb.."
    mal(b, x + 0.5, y, z, BAERIN)
    mal(b, x + 2.5, y - 6, [".p.", "pyp", ".p."], {"p": (255, 110, 190), "y": (255, 235, 120)})
