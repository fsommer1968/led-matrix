"""Drei Raketen stehen in der Silvesternacht im Schnee, zwei zischen um Mitternacht los, die dritte schnarcht unter ihrer Schlafmütze einfach weiter. Erst der letzte Knall weckt sie, da saust sie hastig hinterher und platzt am allergrößten."""
import math

from szene import blume, eff, schnarchen, szene
from basis import mischen

NAME = "rakete_verschlaeft"
TITEL = "Die verschlafene Rakete"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (5, 7, 38), (150, 150, 190), (235, 241, 255), (118, 134, 192)
KNOPF, MUND, STAB, LOCH, WEISS = (8, 8, 24), (120, 0, 30), (150, 90, 30), (70, 82, 140), (255, 255, 255)
RUMPF = [".........", ".........", ".........", ".........", "..bbbbb..", "..bbbbb..", "..bbbbb..", "..bbbbb..", "..ttttt..", ".tbbbbbt.", ".t..s..t.", "....s....", "....s...."]
SPITZE = ["....t....", "...ttt...", "...ttt...", "..ttttt.."]
MUETZE = ["...nnn...", "..nnnnnn.", ".nnnnn.nn", ".wwwwwwww"]
MFALL = ["...nnn..", "..nnnnn.", ".nnnn.nn", "wwwwww.w"]
ERSTE = {"x": 5, "b": (0, 130, 255), "t": (255, 200, 0)}
ZWEITE = {"x": 20, "b": (0, 200, 70), "t": (255, 40, 130)}
DRITTE = {"x": 45, "b": (255, 40, 40), "t": (255, 200, 0)}
NACHT = (70, 90, 255)
ZUEND, LOS1, KNALL1, LOS2, KNALL2 = 22, 40, 52, 66, 78
WACH, SCHAUT, ZITTERT, LOS3, KNALL3, REGEN, ENDE = 82, 94, 114, 128, 150, 196, 236
CX, CY = 31.5, 6.5
FARBEN = ((255, 40, 40), (255, 210, 0), (0, 190, 255), (255, 60, 220), (60, 255, 90))
STRAHLEN = [math.radians(g) for g in (0, 15, 30, 48, 72, 98, 124, 146, 164, 180, 195, 210, 232, 262, 290, 314, 332, 346)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((3, 1), (16, 3), (61, 9)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


def rakete(bild, r, y, augen, blick=0, dx=0, muetze=False):
    """Eine Rakete mit Gesicht, oberste Zeile y; augen: auf, zu, gross, froh."""
    x = r["x"] + dx
    farben = {"b": r["b"], "t": r["t"], "w": WEISS, "s": STAB, "n": NACHT}
    bild.figur(x, y, RUMPF, farben)
    bild.figur(x, y, MUETZE if muetze else SPITZE, farben)
    for ax in (3, 5):
        if augen == "zu":
            bild.setze(x + ax, y + 6, KNOPF)
        elif augen == "gross":                          # weit aufgerissen
            bild.rechteck(x + ax + (-1 if ax == 3 else 0), y + 5, 2, 2, WEISS)
            bild.setze(x + ax + (-1 if ax == 3 else 0) + (1 if blick > 0 else 0), y + 6 if blick != 9 else y + 5, KNOPF)
        elif augen == "auf":
            bild.rechteck(x + ax, y + 5, 1, 2, KNOPF)
    if augen == "gross":
        bild.setze(x + 4, y + 7, MUND)
    elif augen == "auf":
        bild.rechteck(x + 3, y + 7, 3, 1, MUND)
    return x


def start(bild, f, r, los, augen="auf", muetze=False):
    """Zündet, zittert, zischt senkrecht davon; Rauch bleibt am Boden."""
    u = f - los
    if u >= 26:
        bild.rechteck(r["x"] + 4, 13, 1, 1, LOCH)
        return
    if u < 0:
        zittert = u > -14 and f >= ZUEND
        x = rakete(bild, r, 1, augen, dx=(f // 2) % 2 if zittert else 0, muetze=muetze)
        if zittert:
            for k in range(3):
                bild.setze(x + 3 + (f * 2 + k * 2) % 4, 11 + (f + k) % 2, ((255, 240, 120), (255, 130, 0))[k % 2])
        return
    y = round(1 - 0.16 * u * u - 0.4 * u)
    if y > -14:
        x = rakete(bild, r, y, augen, muetze=muetze)
        for k in range(9):                              # der Feuerstrahl
            bild.rechteck(x + 3 + (k + f) % 2, y + 11 + k, 2 if k < 6 else 1, 1, ((255, 250, 190), (255, 200, 0), (255, 110, 0))[min(2, k // 3)])
        bild.rechteck(0, 14, 64, 2, SCHATTEN)
    bild.rechteck(r["x"] + 4, 13, 1, 1, LOCH)
    for k, (dx, hoch) in enumerate(((-5, 0), (5, 0), (-2, 1), (3, 1), (0, 2))):     # Rauchwölkchen
        g = 1 if u < 3 or u > 13 else 2
        if u < 18 + k * 2 and (u > 2 or k > 1):
            bild.kreis(r["x"] + 4 + dx * (0.6 + u * 0.04), 12 - hoch - max(0, u - 12) * 0.25, g, (205, 210, 232) if k > 1 else (165, 170, 200))


def bumm(bild, f, t, x, y, farbe, zweite, gross):
    """Zwei Ringe platzen auf und verglühen."""
    u = f - t
    if 0 <= u < 3:
        bild.kreis(x, y, 2 + u, WEISS)
    blume(bild, f, t + 2, x, y, farbe, gross)
    if 8 <= u < 30:
        hell = 1 if u < 18 else 0.5
        for k in range(12):
            w = k * math.pi / 6 + 0.26
            bild.setze(x + (gross + 2) * math.cos(w), y + (gross + 1) * math.sin(w), mischen(HIMMEL, zweite, hell))


def riesig(bild, f):
    """Die Verschlafene füllt den ganzen Himmel, in der Mitte lacht sie selbst."""
    u = f - KNALL3
    if u < 0:
        return
    if u < 3:
        bild.kreis(CX, CY, 4 + u * 6, (255, 250, 200))
        return
    weit, fall = min(1, 0.25 + (u - 3) * 0.045), max(0, f - REGEN)
    for k, w in enumerate(STRAHLEN):
        c = FARBEN[k % len(FARBEN)]
        lang = 1 if k % 2 else 0.8
        for i in range(24):
            r = 0.2 + 0.8 * i / 23
            if r > weit * lang:
                break
            x, y = CX + 32 * r * math.cos(w), CY + 8.2 * r * math.sin(w)
            spitze = r > weit * lang - 0.06
            if y > 12.4:
                break
            if not fall:                                # Lichter laufen die Strahlen hinaus
                if (i - u // 2 + k * 2) % 6 < 4 or spitze:
                    bild.setze(x, y, WEISS if spitze and (f // 4 + k) % 2 else c)
            elif (i + k) % 4 == 0:                      # zum Schluss rieselt alles golden herab
                y += fall * (0.1 + (k * 7 + i) % 5 * 0.05)
                if y < 13:
                    bild.setze(x, y, mischen(HIMMEL, (255, 190, 40), max(0.4, 1 - fall // 5 * 5 / 45)))
    pocht = (u // 8) % 2
    bild.kreis(CX, CY, 4.6 + 0.6 * pocht, (255, 60, 40))
    bild.kreis(CX, CY, 4, (255, 215, 60))
    for ax in (29, 33):                                 # große, frohe Augen, die ab und zu zwinkern
        if u % 40 > 34:
            bild.rechteck(ax, 5, 2, 1, KNOPF)
        else:
            bild.rechteck(ax, 4, 2, 2, KNOPF)
            bild.setze(ax, 4, WEISS)
    bild.rechteck(29, 7, 6, 1, MUND)
    bild.rechteck(30, 8, 4, 1, MUND)


def extra(bild, f, leer):
    start(bild, f, ERSTE, LOS1)
    start(bild, f, ZWEITE, LOS2)
    bumm(bild, f, KNALL1, 9, 5, (0, 190, 255), (255, 210, 0), 4)
    bumm(bild, f, KNALL2, 24, 6, (60, 255, 90), (255, 60, 190), 5)
    if f < WACH:
        atmet = (f // 14) % 2
        x = rakete(bild, DRITTE, 1, "zu", muetze=True)
        bild.rechteck(x + 4, 8, 1, 1 if atmet else 0, MUND)
        schnarchen(bild, f, 55, 5, (170, 185, 255))
    elif f < LOS3 - 14:
        u = f - WACH
        hopp = round(3 * abs(math.sin(u * math.pi / 8))) if u < 8 else 0
        blick = 9 if f < SCHAUT else 0 if f < SCHAUT + 12 else 1 if f < SCHAUT + 18 else 0
        rakete(bild, DRITTE, 1 - min(hopp, 1), "gross", blick, muetze=True)
        if f >= SCHAUT + 4 and (f // 3) % 2:            # vor Schreck schwitzt sie
            bild.setze(53, 5 + (f // 3) % 3, (90, 200, 255))
            bild.setze(44, 6 + (f // 3 + 1) % 3, (90, 200, 255))
    elif f < KNALL3 + 4:
        start(bild, f, DRITTE, LOS3, "gross", muetze=True)
    if LOS3 + 12 <= f:                                  # die Schlafmütze segelt herunter
        u = f - LOS3 - 12
        y = min(10, -4 + u * 0.32)
        x = 47 + 3 * math.sin(min(u, 14 / 0.32) * 0.16)
    riesig(bild, f)
    if LOS3 + 12 <= f:
        bild.figur(round(x), round(y), MFALL, {"n": NACHT, "w": WEISS})


bilder = szene("kammer", [], [eff("ausruf", WACH, 12, 57, 3)], ende=ENDE, hinten=hinten, extra=extra)
