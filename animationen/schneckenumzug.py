"""Die Schnecke zieht um, und aus ihrem winzigen alten Haus holt die Maus erst die Lampe, dann das Bett und dann die Standuhr und schiebt alles hinüber in das neue rote Schneckenhaus. Die Schnecke kriecht hinterher, und das rote Haus hüpft ihr auf den Rücken, da kommt die Maus auch noch mit einem ganzen Klavier an, und zuletzt kriecht sie müde in das leere alte Haus und schläft ein."""
from basis import Bild
from szene import szene
from _form import mal
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "schneckenumzug"
TITEL = "Die Schnecke zieht um"
MODELL = "Opus 5.6"

ALT = ["...ssss...", ".ssssssss.", ".sttttsss.", "sttsssttss", "ststtsstss", "ststsstsdd", "sttssttddd", ".sttttsddd", "..sssssddd"]
ALTF = {"s": (150, 120, 130), "t": (206, 184, 180), "d": (30, 14, 40)}
NEU = ["....ssss....", "..ssssssss..", ".sstttttss..", ".sttssssttss", "sstssttsstss", "sstststtstss", "sstssttsttss", ".ddtsssstsss", "ddddttttssss", "ddddsssssss.", "ddddssssss.."]
NEUF = {"s": (240, 40, 56), "t": (255, 214, 70), "d": (60, 6, 34)}
LEIB = {"f": (150, 226, 70), "w": WEISS, "k": DUNKEL, "m": (200, 30, 80), "r": (255, 130, 150)}
NACKT = ["..........w..w.", "..........k..k.", "..........f..f.", "..........fffff", "..........frfff", "....fff..fffmm.", "..fffffffffff..", "fffffffffffff.."]
LAMPE = ["..yyy..", ".yyyyy.", "yyyyyyy", "yyyyyyy", "...p...", "...p...", "...p...", "...p...", "...p...", "...p...", ".ppppp."]
BETT = ["h............h", "h.ww.........h", "hwwwvvvvvvvvvh", "hwwwvvvvvvvvvh", "hhhhhhhhhhhhhh", "h............h"]
UHR = ["..hhh..", ".hhhhh.", "hwwwwwh", "hwwkwwh", "hwwkkwh", "hwwwwwh", ".hhhhh.", ".hdydh.", ".hdydh.", ".hdydh.", ".hhhhh.", "hhhhhhh"]
KLAVIER = ["kkkkkkkkkkkkkkk", "kpppppppppppppk", "kppppwwwwwppppk", "kppppwwwwwppppk", "kpppppppppppppk", "wkwkwwkwkwkwwkw", "wwwwwwwwwwwwwww", "kkkkkkkkkkkkkkk", "kk...........kk", "kk...........kk"]
MF = {"y": (255, 230, 70), "p": (90, 50, 110), "h": (190, 96, 30), "w": WEISS, "v": (170, 70, 230), "k": DUNKEL, "d": (70, 30, 20)}
KF = {**MF, "k": (44, 22, 60), "p": (104, 52, 130)}
STUECKE = ((LAMPE, MF, 12), (BETT, MF, 55), (UHR, MF, 98), (KLAVIER, KF, 141))      # Bild, Farben, wann die Maus es holen geht
MAUS = ["...bb......", "..baab.b...", "..baabbbb..", "...bbbbbbb.", "...bbbbbbbn", "..gggggg...", "a.gggggg...", "a.gggggg...", ".aabb.bb..."]
MAUSF = {"a": (255, 130, 170), "b": (214, 218, 240), "n": (255, 80, 130), "g": (0, 150, 84), "d": (110, 100, 150)}
AX, NX, TUER = 10, 53, 14                                # altes und neues Haus, rechte Kante der alten Tür
GEHT_REIN, RUMPEL, RAUS, SCHIEBT, HINEIN, ZURUECK = 4, 5, 8, 10, 6, 10
LEER, HUPF, DRAUF, KLAVIER_RAUS = 149, 176, 186, 192      # die Schnecke kriecht hinüber, das rote Haus hüpft auf ihren Rücken
HEIM, SCHAUT, KRIECHT, SCHLAEFT, ENDE = 231, 246, 251, 262, 290
MSTART = 20                                              # hier steht die Maus vor der Tür


def aus_der_tuer(b, zeichne):
    """Was zeichne(bild) malt, erscheint nur rechts von der Kante der alten Tür."""
    e = Bild(None)
    zeichne(e)
    for y in range(16):
        for x in range(TUER, 64):
            if e.px[y][x]:
                b.setze(x, y, e.px[y][x])


def klein(zeilen, p):
    """Dasselbe Möbelstück auf den Anteil p verkleinert."""
    h, w = len(zeilen), max(map(len, zeilen))
    hh, ww = max(1, round(h * p)), max(1, round(w * p))
    if w % 2:                                            # die Mitte (Lampenfuß, Pendel) bleibt erhalten
        ww = 2 * round((w * p - 1) / 2) + 1
    return [''.join(zeilen[min(h - 1, int((r + 0.5) * h / hh))].ljust(w, ".")[min(w - 1, int((q + 0.5) * w / ww))] for q in range(ww)) for r in range(hh)]


def haus(b, x, y, neu, wackelt=0, licht=False):
    """Schneckenhaus, Mitte bei x, unterste Zeile y; das alte ist grau und klein, das neue rot und groß."""
    z, fb = (NEU, NEUF) if neu else (ALT, ALTF)
    if licht:                                            # im neuen Haus brennt Licht
        fb = {**fb, "d": (255, 236, 140)}
    mal(b, x + wackelt, y, z, fb)


def schnecke_kopf(b, x, links):
    """Kopf und Hals, 5 breit und 8 hoch; x ist die Spalte am Hals."""
    z = ["w..w.", "k..k.", "f..f.", "fffff", "frfff", "ffmm.", "fff..", "ff..."]
    b.figur(x if not links else x - 4, 6, z, LEIB, spiegeln=links)


def nackt(b, x, f):
    """Die grüne Schnecke ohne Haus kriecht nach rechts, 15 breit und 8 hoch, die Fühler hoch erhoben."""
    z = list(NACKT)
    if (f // 5) % 2:                                     # der Leib zieht sich zusammen
        z[5], z[6], z[7] = "...ffff..fffmm.", "..fffffffffff..", ".ffffffffffff.."
    mal(b, x + 0.5, 13, z, LEIB)


def maus(b, x, y, f, links=False, geht=False, augen="auf", schiebt=0):
    """Maus im grünen Pulli, 11 breit und 9 hoch; schiebt = so weit lehnt sie sich nach vorn."""
    z = list(MAUS)
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    s = -1 if links else 1
    x, y = round(x), round(y)
    for r, zeile in enumerate(z):
        mal(b, x + 0.5 + s * (schiebt if r < 5 else schiebt // 2 if r < 7 else 0), y - 8 + r, [zeile], MAUSF, links)
    ax = x + s * (2 + schiebt)
    if augen == "zu" or augen == "auf" and zu(f, 50, 30):
        b.rechteck(min(ax, ax + s), y - 5, 2, 1, MAUSF["d"])
    else:
        b.rechteck(ax, y - 6, 1, 2, DUNKEL)
    if schiebt:
        b.rechteck(min(x + s * 2, x + s * 5), y - 3, 4, 2, MAUSF["g"])
        b.rechteck(x + s * 6, y - 3, 1, 2, MAUSF["a"])


def schlaf(b, f, x, y):
    u = f % 36
    if u < 30:
        k = u // 10                                      # steigt auf
        b.figur(x + k, y - k, ["zzzzz", "...z.", "..z..", ".z...", "zzzzz"], {"z": WEISS})


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    w = (f // 2) % 2
    mx, zeig, schiebt, geht, links, moebel = MSTART, True, 0, False, True, None
    ruettelt = schluckt = False
    for k, (z, fb, t) in enumerate(STUECKE):
        u = f - t
        if u < 0:
            continue
        halb, schwer = max(map(len, z)) // 2, k == 3
        weg = 16 if schwer else SCHIEBT                  # am Klavier plagt sie sich viel länger
        x0, x1 = MSTART + 7 + halb, NX - 7 - halb        # hier steht es vor der alten und vor der neuen Tür
        t1 = KLAVIER_RAUS - t if schwer else GEHT_REIN + RUMPEL
        moebel, schiebt, geht, links, zeig = None, 0, True, True, True
        ruettelt = GEHT_REIN <= u < t1 and not (schwer and (u // 8) % 2)
        schluckt = HINEIN - 2 <= u - t1 - RAUS - weg < HINEIN + 4
        if u < GEHT_REIN:
            mx = MSTART - (MSTART - 8) * u / GEHT_REIN
        elif u < t1:
            zeig = False
        elif u < t1 + RAUS:                              # es kommt klein aus der Tür und wird groß, dahinter schiebt die Maus
            p = (u - t1 + 1) / RAUS
            links, schiebt, mx = False, 1, 8 + (MSTART - 8) * p
            g = klein(z, 0.4 + 0.6 * p)
            moebel = (mx + 7 + len(g[0]) // 2, g)
        elif u < t1 + RAUS + weg:
            p = (u - t1 - RAUS) / weg
            links, schiebt = False, 1 + schwer
            moebel = (round(x0 + (x1 - x0) * p), z)
            mx = moebel[0] - halb - 7
        elif u < t1 + RAUS + weg + HINEIN:               # hinein damit, es wird wieder klein
            p = (u - t1 - RAUS - weg + 1) / HINEIN
            links, geht, mx = False, False, x1 - halb - 7
            g = klein(z, 1 - 0.65 * p)
            moebel = (x1 + halb - len(g[0]) // 2 + 3 * p, g)
        elif not schwer:
            m0 = x1 - halb - 7
            mx = m0 + (MSTART - m0) * min(1, (u - t1 - RAUS - weg - HINEIN) / ZURUECK)
        elif f < HEIM:                                   # geschafft, sie schnauft
            mx, links, geht = x1 - halb - 7, False, False
        elif f < SCHAUT:                                 # müde schleicht sie zum alten Haus zurück
            m0 = x1 - halb - 7
            mx = m0 + (MSTART + 1 - m0) * (f - HEIM) / (SCHAUT - HEIM)
        else:
            mx, geht = MSTART + 1, False
    # die alte Schnecke; vor dem letzten Stück zieht sie den Kopf ein und kriecht aus der Tür
    if f < LEER:
        b.rechteck(AX - 5, 13, 10, 1, LEIB["f"])
    zieht_ein = f >= LEER - 5
    if f < LEER and zieht_ein:
        schnecke_kopf(b, AX - 5 + f - LEER + 5, True)
    haus(b, AX, 12 if f < LEER else 13, False, w if ruettelt else 0)
    if not zieht_ein:
        schnecke_kopf(b, AX - 5, True)
    # die Schnecke ohne Haus, und das neue rote Haus hüpft auf ihren Rücken
    if f < DRAUF:
        if f >= LEER:
            x = wegpunkt2(f, ((LEER, 6), (HUPF, 44), (DRAUF, NX + 2)))
            aus_der_tuer(b, lambda e: nackt(e, x, f))
        p = (f - HUPF) / (DRAUF - HUPF)
        haus(b, NX, 13 - (round(3 * 4 * p * (1 - p)) if p > 0 else 0), True, w if schluckt else 0)
        if f < STUECKE[0][2] + 20:                       # so schön neu
            for q, r, v in ((45, 4, 0), (60, 2, 5), (61, 11, 9)):
                if (f + v) % 14 < 6:
                    b.setze(q, r, WEISS)
                    for d in (-1, 1):
                        b.setze(q + d, r, (210, 236, 255))
                        b.setze(q, r + d, (210, 236, 255))
    else:
        b.rechteck(NX - 7, 13, 13, 1, LEIB["f"])
        haus(b, NX, 12, True, w if schluckt else 0)
        schnecke_kopf(b, NX + 5, False)
        if f >= HEIM - 4:
            herzchen(b, 60, 0 + (f // 9) % 2)
    if moebel:
        aus_der_tuer(b, lambda e: mal(e, moebel[0], 13, moebel[1], STUECKE[max(k for k in range(4) if f >= STUECKE[k][2])][1]))
        if f < KLAVIER_RAUS or f > KLAVIER_RAUS + RAUS + 16:
            b.rechteck(NX - 6, 13, 1, 1, LEIB["f"]) if f >= DRAUF else None
    # die Maus schiebt, und am Ende kriecht sie in das leere alte Haus
    if KRIECHT <= f < SCHLAEFT - 3:
        x = MSTART + 1 - 14 * (f - KRIECHT) / (SCHLAEFT - 3 - KRIECHT)
        aus_der_tuer(b, lambda e: maus(e, x, 13, f, True, True))
    elif f >= SCHLAEFT - 3:                              # nun schaut ihr Kopf heraus wie bei einer Schnecke
        vor = min(6, f - SCHLAEFT + 4)
        aus_der_tuer(b, lambda e: schlafkopf(e, 12 + vor))
        if f >= SCHLAEFT + 4:
            schlaf(b, f, 22, 3)
    elif zeig:
        muede = f >= HEIM and f < SCHAUT
        aus_der_tuer(b, lambda e: maus(e, mx, 13, f // (2 if muede else 1), links, geht, "zu" if schiebt == 2 or muede else "auf", schiebt))


def schlafkopf(b, x):
    z = list(MAUS[:5])
    z[3] = "...bbbddbb."
    mal(b, x + 0.5, 13, z, MAUSF)


def wegpunkt2(f, punkte):
    """Ort auf einem Weg aus (Bild, x), gleichmäßig."""
    for (t0, a), (t1, z) in zip(punkte, punkte[1:]):
        if f < t1:
            return a + (z - a) * max(0, f - t0) / (t1 - t0)
    return punkte[-1][1]


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 204)
