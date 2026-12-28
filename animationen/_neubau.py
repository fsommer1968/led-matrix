"""Große Figuren für den Neubau nach dem Blindtest, in hellen Farben: Kind (auch auf Skiern), Pferd, Reh, Gämse, Ente, Opa und Oma am Tisch, Hund, Fuchs, Robbe, Pinguin zum Drehen, Weihnachtsmann, dazu Windstriche, Schneewurf und Luftballon."""
import math
import random

from _form import mal
from _stell import zu

DUNKEL, WEISS, GOLD = (24, 14, 36), (255, 255, 255), (255, 206, 50)
SCHNEE, SCHATTEN = (238, 242, 255), (160, 180, 236)
HAUT = (250, 206, 170)
TAG = (92, 164, 240)


def tag(b, leer, himmel=TAG, boden=14, schnee=SCHNEE, schatten=SCHATTEN):
    """Heller Himmel und Schneeboden ab Zeile boden auf beide Ebenen."""
    for e in (b, leer):
        e.rechteck(0, 0, 64, boden, himmel)
        e.rechteck(0, boden, 64, 16 - boden, schnee)
        e.rechteck(0, 15, 64, 1, schatten)


KIND = ["...ww....", "..mmmm...", ".mmmmmm..", ".wwwwwww.", ".hhkhkh..", ".hhkhkhh.", ".hhhhhh..", ".sssssss.", ".jjjjjj..", ".jjjjjj..", "..pp.pp..", "..bb.bbb."]


def kind(b, x, y, f, links=False, geht=False, froh=False, arme="", farben=None, zu_=False, mund="", beine=True, versatz=0, profil=False):
    """Kind mit Bommelmütze, 9 breit und 12 hoch, schaut nach rechts; arme: '' (hängen), hoch, vor; mund: '', o, lacht; farben: m Mütze, s Schal, j Jacke, p Hose."""
    fb = {"w": WEISS, "m": (236, 40, 66), "h": HAUT, "k": DUNKEL, "s": (255, 206, 50), "j": (40, 110, 240), "p": (90, 70, 170), "b": (150, 84, 60), **(farben or {})}
    z = list(KIND)
    if zu_ or froh and (f // 9) % 2 or zu(f, 54, 12 + versatz):
        z[4] = ".hhhhhh.."
        z[5] = ".hhghghh."
        fb["g"] = (150, 90, 80)
    if profil:                                          # genau von der Seite: hinten Haare, vorn nur ein Auge
        z[4], z[5] = ".aahhkh..", ".aahhkhh." if not zu(f, 54, 12 + versatz) else ".aahhhhh."
        fb["a"] = (170, 100, 50)
    if geht and (f // 4) % 2:
        z[-2], z[-1] = "...ppp...", "..bb.bb.."
    if not beine:
        z = z[:-2]
    x, y = round(x), round(y)
    if not beine:
        mal(b, x + 0.5, y - 2, z, fb, links)
    else:
        mal(b, x + 0.5, y, z, fb, links)
    s = -1 if links else 1
    if mund:
        b.rechteck(min(x, x + s), y - 5, 2, 1, (196, 70, 90) if mund == "lacht" else (130, 60, 70))
    if arme == "hoch":
        for d in (-4, 4):
            b.rechteck(x + d, y - 6, 1, 3, fb["j"])
            b.rechteck(x + d, y - 8, 1, 2, HAUT)
    elif arme == "vor":
        b.rechteck(min(x + 3 * s, x + 5 * s), y - 3, 3, 1, fb["j"])
        b.setze(x + 6 * s, y - 3, HAUT)


def skier(b, x, y, lang, farbe, links=False):
    """Ein Ski von der Seite: langer Strich mit hochgebogener Spitze, Mitte bei x, auf Zeile y."""
    x, y, s = round(x), round(y), -1 if links else 1
    b.rechteck(x - lang // 2, y, lang, 1, farbe)
    b.setze(x + s * (lang // 2 + 1), y - 1, farbe)
    b.setze(x + s * (lang // 2 + 2), y - 2, farbe)


def skistoecke(b, x, y, u=0.0, links=False):
    """Zwei Skistöcke mit Teller, schräg nach hinten; (x, y) = die Hand."""
    s = -1 if links else 1
    for k in range(6):
        b.setze(round(x - s * k * (0.5 + 0.4 * u)), y + k, (250, 232, 120))


PFERD = ["...............b.b....", "..............mbbbb...", ".............mmbbkbb..", ".............mmbbbbbbb", "............mmbbbbbbnn", "............mmbbbb.nnn", ".m.bbbbbbbbbmbbbbb....", "mmbbbbbbbbbbbbbbb.....", "mmbbbbbbbbbbbbbbb.....", "mm.bbbbbbbbbbbbb......", "m..bbb.......bbb......", "...bb.d.....bb.d......", "...bb.d.....bb.d......", "...hh.h.....hh.h......"]
PFERDF = {"b": (214, 124, 62), "m": (120, 58, 50), "n": (250, 210, 170), "k": DUNKEL, "d": (166, 88, 48), "h": (70, 44, 60)}


def pferd(b, x, y, f, links=False, geht=False, zu_=False, froh=False, farben=None, dx=0):
    """Großes Pferd mit Mähne, langem Kopf und Hufen, 22 breit und 14 hoch, schaut nach rechts; der Rücken liegt auf Zeile y - 7."""
    z = list(PFERD)
    if geht and (f // 4) % 2:
        z[11], z[12], z[13] = "...db.b.....db.b......", "..dd..bb...dd..bb.....", "..hh..hh...hh..hh....."
    if zu_ or zu(f, 52, 20) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "d")
    mal(b, x + dx, y, z, {**PFERDF, **(farben or {})}, links)


REH = ["..........e...e", "..........be.eb", "...........bbb.", "...........bkbb", "...........bbbn", "..........bbb..", "w.bbwbbwbbbbb..", "wwbbbbwbbwbbb..", ".bbwbbbwbbbb...", ".bb......bbb...", ".b.d.....b.d...", ".b.d.....b.d...", ".k.k.....k.k..."]
REHF = {"b": (222, 134, 66), "e": (255, 196, 160), "w": WEISS, "k": DUNKEL, "n": (60, 30, 44), "d": (170, 92, 46)}
REH_LIEGT = ["...........e...e", "...........be.eb", "............bbb.", "............bkbb", "............bbbn", ".w.bbwbbwbbbbb..", ".wwbbbbwbbwbbb..", "dbbbwbbbwbbbbbdd", "dd.dd......dd.dd"]


def reh(b, x, y, f, links=False, geht=False, liegt=False, zu_=False, froh=False, weit=False):
    """Rehkitz mit weißen Tupfen und großen Ohren, 15 breit und 13 hoch; liegt = auf dem Bauch, alle viere von sich gestreckt (16 breit, 9 hoch)."""
    z = list(REH_LIEGT if liegt else REH)
    r = 3
    if zu_ or zu(f, 50, 14) or froh and (f // 9) % 2:
        z[r] = z[r].replace("k", "d")
    if weit:                                            # erschrocken: helles Auge
        z[r] = z[r].replace("bkb", "wkb")
    if geht and not liegt and (f // 4) % 2:
        z[10], z[11], z[12] = "..bd.....bd....", "..db....b..d...", "..kk....k..k..."
    mal(b, x, y, z, REHF, links)


GAEMSE = [".......hh.hh...", ".........h..h..", ".........h..h..", "........ewwww..", "........wkkwww.", "........kkwwwwn", "b......bbwwww..", ".bbbbbbbbbb....", ".bbbbbbbbbb....", ".bbbbbbbbbb....", ".bbb....bbb....", ".b.d....b.d....", ".b.d....b.d....", ".k.k....k.k...."]
GAEMSEF = {"b": (150, 86, 56), "d": (110, 60, 46), "h": (40, 26, 44), "w": (255, 244, 224), "k": (40, 24, 36), "e": (120, 70, 50), "n": (40, 24, 36)}


def gaemse(b, x, y, f, links=False, geht=False, springt=False, froh=False):
    """Gämse mit Hakenhörnern und schwarzem Streifen im weißen Gesicht, 15 breit und 14 hoch."""
    z = list(GAEMSE)
    if springt:
        z[10], z[11], z[12], z[13] = "bbb.....bbbb...", "b.........bbb..", "k...........bk.", "..............."
    elif geht and (f // 4) % 2:
        z[11], z[12], z[13] = ".bd.....bd.....", "b..d...b..d....", "k..k...k..k...."
    if froh and (f // 9) % 2 or zu(f, 52, 22):
        z[4] = "........wddwww."
    mal(b, x, y, z, GAEMSEF, links)


ENTE = [".......ggg...", "......ggkgg..", "......gggyyy.", "......www....", "t..aarrrr....", "ttaaaarrrr...", ".taaaaarrr...", "..aaaaaaa....", "....oo.oo...."]
ENTE_VORN = ["...ggg...", "..gkgkg..", "..gyyyg..", "...www...", "..rrrrr..", ".arrrrra.", ".arrrrra.", "..aaaaa..", "..oo.oo.."]
ENTE_HINTEN = ["...ggg...", "..ggggg..", "..ggggg..", "...www...", "..aaaaa..", ".aaattaa.", ".aattttaa", "..aattaa.", "..oo.oo.."]
ENTEF = {"g": (24, 170, 100), "k": DUNKEL, "y": (255, 206, 40), "w": WEISS, "a": (206, 196, 190), "r": (176, 96, 60), "t": (120, 100, 130), "o": (255, 130, 30)}


def ente(b, x, y, f, sicht="rechts", augen="auf", sitzt=False, froh=False):
    """Erpel mit grünem Kopf, von der Seite 13 breit und 9 hoch; sicht: rechts, links, vorn, hinten; sitzt = ohne Füße."""
    z = list({"vorn": ENTE_VORN, "hinten": ENTE_HINTEN}.get(sicht, ENTE))
    if sicht != "hinten" and (augen == "zu" or zu(f, 50, 16) or froh and (f // 9) % 2):
        z[1] = z[1].replace("k", "g")
    if augen == "weit":
        z[1] = z[1].replace("k", "k").replace("gkg", "wkg" if sicht != "vorn" else "gkg")
    if sitzt:
        z = z[:-1]
    mal(b, x + 0.5, y, z, ENTEF, sicht == "links")


OPA = ["..hhhhh..", ".hhhhhhh.", "ghhhhhhhg", "gyyyhyyyg", "gywyhywyg", "hyyynyyyh", ".hggggghh"[:9], ".hggrggh.", "..hhhhh.."]
OMA = ["...ggg...", ".ggggggg.", "ggghhhggg", "gyyyhyyyg", "gywyhywyg", "gyyynyyyg", ".hhhhhhh.", ".hhrrrhh.", "..hhhhh.."]
ALTF = {"h": HAUT, "g": (236, 238, 255), "y": (120, 90, 200), "w": WEISS, "n": (240, 150, 130), "r": (220, 50, 80), "k": DUNKEL}


def alter_kopf(b, art, x, y, f, blick=0, augen="auf", mund="zu", kaut=False):
    """Kopf von Opa (Glatze, Schnauzbart) oder Oma (grauer Dutt), beide mit Brille, 9 breit und 9 hoch, Mitte bei x, Kinn auf y; blick -1 bis 1 wandert in der Brille."""
    z = list(OPA if art == "opa" else OMA)
    if kaut and (f // 4) % 2:
        z[7] = ".hhhhhhh." if art == "oma" else ".hggghhh."
    if art == "oma":
        z[3], z[5] = "ghhhhhhhg", "ghhhnhhhg"
    else:
        z[3], z[5] = "ghhhhhhhg", "hhhhnhhhh"
    z[4] = "gwwwhwwwg"
    mal(b, x + 0.5, y, z, ALTF)
    x, y = round(x), round(y)
    for s in (-1, 1):                                   # Brille: helles Glas, Bügel und wandernde Pupille
        m = x + s * 2 + (0 if s < 0 else 0)
        b.rechteck(m - 1, y - 6, 3, 1, ALTF["y"])
        if augen == "zu" or zu(f, 56, 20):
            b.rechteck(m - 1, y - 4, 3, 1, HAUT)
            b.rechteck(m - 1, y - 4 - 0, 3, 1, (170, 110, 100))
        else:
            b.setze(m + blick, y - 4, DUNKEL)
    b.setze(x, y - 5, ALTF["y"])


HUND = ["....bbbb...", "...dbbbbb..", "...ddbkbbb.", "...ddbbbbbn", "....dbbwww.", "....rrrr...", "t..bbbbb...", "t.bbbbwww..", ".tbbbbwww..", "..bbbbbbbb."]
HUND_LAUF = ["..........bbbb..", ".........dbbbbb.", ".........ddbkbbb", "t........ddbbbbn", ".t.......dbbwww.", ".bbbbbbbbrrrr...", ".bbbbbbbbbbb....", ".bbbbbbbwwbb....", ".bb.bb..bb.bb...", ".bb.bb..bb.bb..."]
HUNDF = {"b": (240, 180, 100), "d": (170, 92, 50), "k": DUNKEL, "n": (40, 20, 40), "w": (255, 246, 226), "r": (230, 40, 70), "t": (240, 180, 100), "z": (255, 110, 140)}


def hund(b, x, y, f, links=False, laeuft=None, zunge=False, zu_=False, kaut=False, froh=False):
    """Brauner Hund mit Schlappohr und rotem Halsband, sitzend 11 breit und 10 hoch; laeuft = True oder False: auf vier Beinen, 16 breit und 10 hoch."""
    z = list(HUND if laeuft is None else HUND_LAUF)
    if zu_ or zu(f, 48, 8) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "d")
    if kaut and (f // 3) % 2:
        z[4] = z[4].replace("www", "ww.")
    if (froh or zunge) and (f // 3) % 2 and laeuft is None:
        z[6], z[7] = "...bbbbb...", "ttbbbbwww.."
    if laeuft and (f // 3) % 2:
        z[8], z[9] = "..bbb....bbb....", "..b.bb..bb.b...."
    if zunge:
        if laeuft is None:
            z[5] = "....rrrrz.."
        else:
            z[5] = ".bbbbbbbbrrrrz.."
    mal(b, x, y, z, HUNDF, links)


FUCHS = ["...........f..f..", "...........ff.ff.", "...........fffff.", ".fff.......ffkfff", "ffffff.....fwwwwn", "wfffffffffffwww..", "wwffffffffffff...", ".ww..ffffffff....", ".....ff.ff.ff....", ".....dd.dd.dd...."]
FUCHSF = {"f": (255, 132, 40), "w": (255, 250, 240), "k": DUNKEL, "n": (40, 20, 40), "d": (120, 60, 60)}


def fuchs(b, x, y, f, links=False, geht=False, froh=False, zu_=False, schwanz=0):
    """Fuchs mit dickem Schwanz und weißer Spitze, 17 breit und 10 hoch; schwanz = 0 oder 1 (nach unten geschwungen, zum Fegen)."""
    z = list(FUCHS)
    if geht and (f // 4) % 2:
        z[8], z[9] = "......fff.fff....", ".....d..d.d.d...."
    if zu_ or zu(f, 50, 10) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "d")
    if schwanz:
        z[3], z[4], z[5], z[6], z[7] = "...........ffkfff", "...........fwwwwn", "....ffffffffwww..", "..ffffffffffff...", ".ffffffffffff...."
        z[8] = "wfff." + z[8][5:]
        z[9] = "www.." + z[9][5:]
    mal(b, x, y, z, FUCHSF, links)


ROBBE = ["..........gggg...", ".........ggkggg..", ".........gggmmmn.", "........ggggmmm..", "......gggggg.....", "g...gggggggg.....", "gg.ggggggggg.....", "gggggggggmgg.....", ".ggggggmmm.ggg..."]
ROBBEF = {"g": (150, 170, 220), "m": (226, 234, 255), "k": DUNKEL, "n": (50, 34, 70)}


def robbe(b, x, y, f, links=False, froh=False, klatscht=False):
    """Robbe von der Seite, 17 breit und 9 hoch, den Kopf erhoben; klatscht = die Flosse geht auf und ab."""
    z = list(ROBBE)
    if zu(f, 50, 14) or froh and (f // 9) % 2:
        z[1] = z[1].replace("k", "n")
    if klatscht and (f // 3) % 2:
        z[6], z[7], z[8] = "gg.gggggggggggg..", "gggggggggmggg....", ".ggggggmmm......."
    mal(b, x, y, z, ROBBEF, links)


PV = ["...kkkkk...", "..kkkkkkk..", "..kwwkwwk..", "..kwewewk..", "..kwoowwk.."[:11], "..sssssss..", ".kkwwwwwkk.", ".kwwwwwwwk.", ".kwwwwwwwk.", "..wwwwwww..", "..kwwwwwk.."]
PS = ["...kkkk....", "..kkkkkk...", "..kkkwwk...", "..kkkwew...", "..kkkwwooo.", "..sssssss..", "..kkkwwww..", ".kkkkwwwww.", ".kkkkwwwww.", "..kkwwwww..", "..kkkwwww.."]
PH = ["...kkkkk...", "..kkkkkkk..", "..kkkkkkk..", "..kkkkkkk..", "..kkkkkkk..", "..sssssss..", ".kkkkskkkk.", ".kkkkskkkk.", ".kkkkkkkkk.", "..kkkkkkk..", "..kkkkkkk.."]
PF = {"k": (66, 90, 200), "w": WEISS, "e": DUNKEL, "o": (255, 150, 30), "s": (240, 50, 80)}


def grosspinguin(b, x, y, f, sicht="vorn", augen="auf", arme="", schuhe=True, froh=False):
    """Großer Pinguin, 11 breit und 13 hoch mit roten Schlittschuhen; sicht: vorn, rechts, links, hinten; arme: '', aus, hoch."""
    z = list({"vorn": PV, "hinten": PH}.get(sicht, PS))
    if sicht == "vorn":
        z[4] = "..kwwowwk.."
    if sicht != "hinten" and (augen == "zu" or zu(f, 50, 18) or froh and (f // 9) % 2):
        z[3] = "..kwwwwwk.." if sicht == "vorn" else "..kkkwww..."
        if sicht == "vorn":
            z[3] = "..kddwddk.."
    fb = {**PF, "d": (90, 90, 130)}
    x, y = round(x), round(y)
    mal(b, x + 0.5, y - 2, z, fb, sicht == "links")
    if arme == "aus":
        for s in (-1, 1):
            b.rechteck(min(x + s * 5, x + s * 7), y - 6, 3, 1, fb["k"])
    elif arme == "hoch":
        for s in (-1, 1):
            b.rechteck(x + s * 5, y - 9, 1, 4, fb["k"])
    if schuhe:
        for s in (-2, 1):
            b.rechteck(x + s, y - 1, 2, 1, (230, 40, 60))
            b.rechteck(x + s - (sicht == "links"), y, 3, 1, (210, 226, 255))
    else:
        for s in (-3, 1):
            b.rechteck(x + s, y - 1, 3, 1, fb["o"])


SANTA = ["....rrrr...", "..rrrrrrww.", ".rrrrrr.ww.", ".wwwwwwww..", "..hhkhkh...", "..hhhnhh...", ".wwwwwwww..", ".wwwmwwww..", "..wwwwww...", ".rrwwwwrr..", "rrrrwwrrrr.", "yyyyyyyyyy."]
SANTAF = {"r": (236, 36, 56), "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (240, 130, 110), "m": (190, 40, 70), "y": (255, 200, 50)}


def windstriche(b, f, x0, x1, zeilen, rechts=True, farbe=(214, 236, 255), tempo=2.2, lang=7):
    """Lange helle Windstriche sausen zwischen den Spalten x0 und x1 durchs Bild."""
    weite = x1 - x0 + lang
    for k, y in enumerate(zeilen):
        u = (f * tempo + k * weite * 0.37) % weite
        x = x0 - lang + u if rechts else x1 - u
        for q in range(lang):
            px = round(x) + q
            if x0 <= px <= x1:
                b.setze(px, y, farbe)


def schneewurf(b, u, x, y, weit=9, hoch=6, n=8, farbe=WEISS, dauer=16, seite=0):
    """Schneeklumpen fliegen auf (seite 0 = nach beiden Seiten, sonst nur nach -1 oder 1); u = Bilder seit dem Anfang."""
    if 0 <= u < dauer:
        p = u / dauer
        for k in range(n):
            s = seite or (-1 if k % 2 else 1)
            a = 0.35 + 0.65 * ((k * 7) % n) / n
            px = x + s * weit * a * p
            py = y - (k * 3) % 5 - 4 * hoch * (0.4 + 0.6 * ((k * 5) % n) / n) * p * (1 - p) + 2 * p
            g = 2 if k % 3 else 1
            b.rechteck(round(px), round(py), g, g, farbe)


_Z = random.Random(7)
FLECK = [[_Z.random() for _ in range(16)] for _ in range(12)]


def fleck(q, r, teil):
    """Ist der Bildpunkt (q, r) schon umgefärbt, wenn der Anteil teil (0 bis 1) bedeckt ist? Ergibt runde Flecken statt eines Rasters."""
    return FLECK[(r // 2) % 12][(q // 2) % 16] < teil


def zuschneien(b, y, hoch, teil, farbe=SCHNEE):
    """Der Boden ab Zeile y wird weiß: von einigen Stellen aus wachsen die Flecken zusammen."""
    for x in range(64):
        if min(abs(x - m) for m in (3, 15, 25, 38, 47, 60)) < 7.5 * teil:
            b.rechteck(x, y, 1, hoch, farbe)


def ballon(b, x, y, farbe, r=3, schnur=4, seil=(200, 220, 255)):
    """Luftballon mit Glanz und Knoten, 7 breit und 8 hoch, Mitte (x, y); darunter hängt die Schnur."""
    x, y = round(x), round(y)
    for dy, w in enumerate((3, 5, 7, 7, 7, 5, 3)):
        b.rechteck(x - w // 2, y - 3 + dy, w, 1, farbe)
    hell = tuple(min(255, v + 110) for v in farbe)
    b.setze(x - 2, y - 1, hell)
    b.setze(x - 1, y - 2, hell)
    b.setze(x, y + 4, farbe)
    for k in range(schnur):
        b.setze(x + (k // 2) % 2, y + 5 + k, seil)


def kreisbahn(x, y, rx, ry, w):
    return x + rx * math.cos(w), y + ry * math.sin(w)


MAUS = ["...aa......", "..aaaa.b...", "..aaaabbb..", "...aabbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "a.bbbbbb...", ".aabb.bb..."]
MAUSF = {"a": (255, 130, 170), "b": (200, 204, 228), "k": DUNKEL}


def maus(b, x, y, f, links=False, geht=False, froh=False, zu_=False, schal=None, arm="", farben=None):
    """Maus von der Seite mit großem Ohr, 11 breit und 9 hoch, schaut nach rechts; arm: '', vor, hoch; schal = Farbe des Halstuchs."""
    z = list(MAUS)
    if zu_ or zu(f, 46, 12) or froh and (f // 9) % 2:
        z[3] = "...aabbdbb."
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    if schal:
        z[5] = "..bsssssb.."
    fb = {**MAUSF, "d": (120, 110, 150), "s": schal or (0, 0, 0), **(farben or {})}
    mal(b, x + 0.5, y, z, fb, links)
    x, y, s = round(x), round(y), -1 if links else 1
    if arm == "vor":
        b.rechteck(min(x + 3 * s, x + 5 * s), y - 3, 3, 1, fb["b"])
        b.setze(x + 5 * s, y - 3, fb["a"])
    elif arm == "hoch":
        for k in range(3):
            b.setze(x + (3 + k) * s, y - 3 - k, fb["b"])
        b.setze(x + 5 * s, y - 5, fb["a"])


WICHTEL = ["...r.....", "...rr....", "..rrrr...", ".rrrrrrr.", ".hhkhkh..", ".hhkhkhh.", ".wwwwww..", ".gwwwwg..", ".gggggg..", ".yyyyyy..", "..gg.gg..", "..bb.bbb."]
WICHTELF = {"r": (236, 40, 60), "h": HAUT, "k": DUNKEL, "w": WEISS, "g": (40, 170, 90), "y": (255, 206, 50), "b": (150, 84, 60), "z": (150, 90, 80)}


def wichtel(b, x, y, f, links=False, geht=False, froh=False, arme="", versatz=0, staunt=False):
    """Wichtel mit roter Zipfelmütze und weißem Bart, 9 breit und 12 hoch; arme: '', vor, hoch."""
    z = list(WICHTEL)
    if froh and (f // 9) % 2 or zu(f, 52, 16 + versatz):
        z[4], z[5] = ".hhhhhh..", ".hhzhzhh."
    if geht and (f // 4) % 2:
        z[10], z[11] = "...ggg...", "..bb.bb.."
    mal(b, x + 0.5, y, z, WICHTELF, links)
    x, y, s = round(x), round(y), -1 if links else 1
    if froh or staunt:
        b.rechteck(x + (0 if s > 0 else -1), y - 5, 2, 1, (200, 40, 70))
    if arme == "hoch":
        for d in (-4, 4):
            b.rechteck(x + d, y - 6, 1, 3, WICHTELF["g"])
            b.setze(x + d, y - 7, HAUT)
    elif arme == "vor":
        b.rechteck(min(x + 3 * s, x + 5 * s), y - 3, 3, 1, WICHTELF["g"])
        b.setze(x + 6 * s, y - 3, HAUT)


KATER = ["o.......o..", "oo.....oo..", "ooooooooo..", "oggoooggo..", "ogkoookgo..", "oowwnwwoo..", ".owwwwwo...", ".oowwwoo..o", ".oowwwoo..o", ".ow.w.woooo"]
KATERF = {"o": (255, 146, 50), "g": (180, 255, 150), "k": DUNKEL, "w": (255, 246, 230), "n": (255, 100, 140), "d": (140, 64, 30)}


def kater(b, x, y, f, augen="auf", blick=0, links=False, farben=None):
    """Sitzender Kater von vorn, 11 breit und 10 hoch; augen: auf, zu, froh, weit."""
    z = list(KATER)
    if augen == "zu" or augen == "auf" and zu(f, 52, 24) or augen == "froh" and (f // 9) % 2:
        z[3], z[4] = "ooooooooo..", "oddoooddo.."
    elif augen == "weit":
        z[3], z[4] = "oggoooggo..", "okgoookgo.."
    elif blick:
        z[4] = "okgookggo.." if blick < 0 else "ogkooogko.."
    mal(b, x + 0.5, y, z, {**KATERF, **(farben or {})}, links)
