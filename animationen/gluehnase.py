"""Mitten in der Nacht flackert dem Rentier die rote Nase und geht aus, da dreht sie der Wichtel heraus wie eine Glühbirne. Grün gefällt dem Rentier nicht, Blau auch nicht, erst mit einer roten strahlt es wieder über das ganze Gesicht."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "gluehnase"
TITEL = "Die Glühbirnen-Nase"
MODELL = "Opus 5.6"

NACHT, STERN, SCHNEE, SCHATTEN = (8, 14, 58), (150, 150, 190), (235, 241, 255), (118, 134, 192)
HOLZ, FUGE, RAND = (150, 78, 20), (88, 42, 8), (235, 241, 255)
RF = {"g": (235, 195, 125), "b": (165, 84, 34), "d": (108, 50, 18), "h": (228, 172, 118), "w": (255, 255, 255), "k": (10, 6, 10), "m": (120, 20, 30), "o": (255, 140, 130)}
KOPF = ["..g..g....g.........", "..gg.g...gg.g.......", "...gggg.ggggg.......", ".....ggg.gg.........", "..dd..gbbbg.........", ".dodbbbbbbbb........", "..ddbbbbbbbbb.......", "...bbbbbbbbbbbhhh...",
        "...bbbbbbbbbbhhhhh..", "...bbbbbbbbbbhhhhh..", "...bbbbbbbbbbhhhh...", "...bbbbbbb.........."]
WF = {"r": (225, 20, 40), "w": (245, 248, 255), "h": (225, 178, 146), "k": (25, 14, 10), "g": (0, 165, 60), "b": (110, 60, 24)}
WICHTEL = [["...w....", "...rr...", "..rrrr..", ".wwwwww.", ".hkhhhh.", ".wwhhhh.", ".wwwggg.", "..wgggg.", "..gg.gg.", "..bb.bb."],
           ["...w....", "...rr...", "..rrrr..", ".wwwwww.", ".hkhhhh.", ".wwhhhh.", ".wwwggg.", "..wgggg.", "...ggg..", "...bbb.."]]
ROT, GRUEN, BLAU, AUS = (255, 20, 30), (30, 255, 70), (50, 120, 255), (92, 62, 70)
RX, RY, NX, NY = 7, 2, 25, 9                            # linke obere Ecke des Rentierkopfs, linke obere Ecke der Nase
KISTE, JUBELT = 49, 181
FLACKERT, DUNKEL, KOMMT, DREHT, RAUS = 22, 38, 44, 62, 72
# je neue Birne: (greift in die Kiste, zurück, leuchtet, wieder heraus, Farbe)
BIRNEN = ((79, 86, 92, 112, GRUEN), (119, 126, 132, 151, BLAU), (158, 165, 171, 999, ROT))
ENDE = 208
WEG = [(KOMMT, 68, 0), (DREHT - 4, 31, 0), (RAUS, 31, 0)]
for _g, _z, _an, _weg, _f in BIRNEN:
    WEG += [(_g, KISTE - 9, 0), (_z, 31, 0)] + ([(_an + 2, 31, 0), (_an + 7, 34, 0), (_weg - 6, 34, 0), (_weg - 3, 31, 0), (_weg, 31, 0)] if _weg < 900 else [(_an + 2, 31, 0), (_an + 10, 36, 0), (ENDE, 36, 0)])


def birne(f):
    """(Farbe oder None, leuchtet?) der Nase im Bild f."""
    if f < RAUS:
        an = f < FLACKERT or f < DUNKEL and (f // 3) % 3 != 0 and (f // 2) % 5 != 1
        return (ROT if an else AUS), an
    for greift, zurueck, an, weg, farbe in BIRNEN:
        if zurueck + 2 <= f < weg:
            return (farbe if f >= an else mischen(AUS, farbe, 0.35)), f >= an
    return None, False


def kopf_dx(f):
    for greift, zurueck, an, weg, farbe in BIRNEN[:2]:      # nein, nein: es schüttelt den Kopf
        if an + 8 <= f < weg - 5:
            return (0, -1, -1, 0, 1, 1)[(f // 2) % 6]
    return 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        for x, y in ((4, 1), (46, 2), (59, 1)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)
    farbe, an = birne(f)
    if an:                                              # der Schein der Nase
        cx, r = NX + 1.5 + kopf_dx(f), 5.5 if (f // 8) % 2 else 5
        for y in range(3, 13):
            breit = round(math.sqrt(max(0, r * r + 3 - (y - NY - 1) ** 2)))
            if breit:
                bild.rechteck(round(cx) - breit, y, 2 * breit + 1, 1, mischen(NACHT, farbe, 0.3))
        bild.rechteck(round(cx - 3), 13, 7, 1, mischen(SCHNEE, farbe, 0.4))


def kugel(bild, x, y, farbe, an, dreh=0):
    """Birne 4×4 mit Glanzpunkt, der beim Drehen wandert."""
    bild.rechteck(x, y + 1, 4, 2, farbe)
    bild.rechteck(x + 1, y, 2, 4, farbe)
    gx, gy = ((1, 1), (2, 1), (2, 2), (1, 2))[dreh % 4]
    bild.setze(x + gx, y + gy, (255, 255, 255) if an else mischen(farbe, (255, 255, 255), 0.4))


def rentier(bild, f):
    dx = kopf_dx(f)
    farbe, an = birne(f)
    strahlt = f >= BIRNEN[2][2] + 2
    hopp = 1 if strahlt and (f // 6) % 2 else 0
    y = RY - hopp
    bild.figur(RX + dx, y, KOPF, RF)
    ax, ay = RX + dx + 9, y + 6                         # das Auge
    if strahlt:
        bild.rechteck(ax, ay + 1, 3, 1, RF["k"])
        bild.setze(ax - 1, ay + 2, RF["k"])
        bild.rechteck(RX + dx + 11, y + 10, 5, 1, RF["m"])
        bild.setze(RX + dx + 10, y + 9, RF["m"])
    else:
        schielt = DUNKEL - 8 <= f
        bild.rechteck(ax, ay, 3, 2, RF["w"])
        if f % 60 in (0, 1, 2):
            bild.rechteck(ax, ay, 3, 2, RF["b"])
        bild.rechteck(ax + (2 if schielt else 1), ay + (1 if schielt else 0), 1, 1 if schielt else 2, RF["k"])
        bild.rechteck(RX + dx + 12, y + 10, 4, 1, RF["m"])
    if farbe is None:                                   # nur das Gewinde
        bild.rechteck(NX + dx, NY + 1 - hopp, 1, 2, RF["m"])
    else:
        dreht = DREHT <= f < RAUS or any(z + 2 <= f < a or w - 4 <= f < w for g, z, a, w, c in BIRNEN)
        kugel(bild, NX + dx, NY - hopp, farbe, an, f // 2 if dreht else 0)
        if strahlt:                                     # Strahlen ringsum
            for k in range(8):
                w, r = k * math.pi / 4 + 0.4, 5 + (f // 3) % 4
                sx, sy = NX + 1.5 + r * math.cos(w), NY + 1.5 - hopp + r * math.sin(w)
                if sy < 13 and bild.hole(sx, sy) not in RF.values():
                    bild.setze(sx, sy, (255, 190, 90) if (f // 3) % 4 < 2 else (255, 90, 60))
    # die Stalltür, über die es schaut
    bild.rechteck(0, 13, 21, 3, HOLZ)
    bild.rechteck(0, 13, 21, 1, RAND)


def extra(bild, f, leer):
    rentier(bild, f)
    # die Kiste mit den Ersatzbirnen; der Wichtel bringt sie mit
    x = pfad(f, WEG)[0]
    kx = max(KISTE, round(x) + 9) if f < DREHT else KISTE
    if f >= KOMMT:
        for k, (greift, z, a, w, farbe) in enumerate(BIRNEN):
            if f < greift:
                bild.rechteck(kx + 1 + k * 4, 8, 3, 3, farbe)
                bild.setze(kx + 1 + k * 4, 8, (255, 255, 255))
        bild.rechteck(kx, 10, 13, 3, HOLZ)
        # der Wichtel
        x = round(x)
        laeuft = round(pfad(f + 1, WEG)[0]) != x or round(pfad(f - 1, WEG)[0]) != x
        rechts = any(raus <= f < greift + 1 for raus, greift in ((RAUS, 79), (112, 119), (151, 158)))
        hopp = round(2 * abs(math.sin((f - JUBELT) * 0.32))) if f >= JUBELT else 0
        bild.figur(x, 3 - hopp, WICHTEL[(f // 3) % 2 if laeuft and not hopp else 0], WF, spiegeln=rechts)
        # Arm und Birne
        haelt = None
        for greift, z, a, w, farbe in BIRNEN:
            if greift <= f < z + 2:
                haelt = mischen(AUS, farbe, 0.35)
            if w <= f < w + 3:
                haelt = mischen(AUS, farbe, 0.35)
        if RAUS <= f < RAUS + 3:
            haelt = AUS
        amwerk = DREHT <= f < RAUS or any(z <= f < a + 2 or w - 4 <= f < w for g, z, a, w, c in BIRNEN)
        if amwerk:                                      # die Hand an der Nase
            bild.rechteck(x - 1, 10, 3, 1, WF["g"])
            bild.rechteck(x - 2, 9 + (f // 3) % 3, 1, 2, WF["h"])
        elif haelt:
            hx = x + 8 if rechts else x - 4
            bild.rechteck(x + (6 if rechts else -1), 10, 2, 1, WF["g"])
            kugel(bild, hx, 8, haelt, False)
        elif f >= JUBELT:                                  # Arme hoch
            for ax, hx in ((x, x - 1), (x + 7, x + 8)):
                bild.setze(ax, 9 - hopp, WF["g"])
                bild.rechteck(hx, 7 - hopp, 1, 2, WF["h"])
    for t, farbe in ((RAUS + 3, AUS), (115, mischen(AUS, GRUEN, 0.35)), (154, mischen(AUS, BLAU, 0.35))):
        u = f - t                                       # die alte Birne fliegt im Bogen davon
        if 0 <= u < 16:
            kugel(bild, round(44 + u * 1.6), round(8 - u * 1.1 + u * u * 0.09), farbe, False, u // 2)


bilder = szene("kammer", [], [eff("rauch", DUNKEL, 18, 30, 7), eff("frage", DUNKEL + 5, 18, 23, 1), eff("herz", JUBELT + 2, 26, 33, 3)], ende=ENDE, hinten=hinten, extra=extra)
