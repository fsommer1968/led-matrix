"""Von oben sieht man, wie das Kind einen Schneeengel macht, und der Hund legt sich daneben und macht es nach. In seinem Abdruck hat der wedelnde Schwanz einen großen Fächer gemalt, und beide freuen sich über die zwei Engel."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "hundeengel"
TITEL = "Der Hundeengel"
MODELL = "Opus 5.6"

SCHNEE, SPUR, TIEF = (150, 172, 232), (70, 100, 190), (46, 72, 160)
KF = {"m": (230, 20, 50), "w": (255, 255, 255), "s": (240, 194, 160), "k": (20, 12, 20), "j": (0, 160, 90), "h": (40, 60, 190), "b": (120, 60, 20), "p": (255, 210, 0)}
HF = {"c": (240, 200, 130), "b": (150, 76, 24), "k": (14, 8, 12), "r": (230, 20, 50), "z": (255, 90, 130)}
# beide liegen auf dem Rücken, der Kopf ist oben
KIND = ["..mmm..", ".mmmmm.", ".wwwww.", ".sksks.", ".sssss.", "..sss..", ".jjjjj.", ".jjpjj.", ".jjjjj.", ".jjpjj."]
HUND = [".bcccb.", "bbcccbb", "bkccckb", ".cckcc.", ".rrrrr.", ".ccccc.", ".ccccc.", ".ccccc.", ".ccccc.", "..ccc.."]
KX, HX = 16, 46                                         # die Mitten der beiden
LEGT, WISCHT, STEHT, HUND_T, HLEGT, WEDELT, HSTEHT, BEIDE, ENDE = 10, 20, 70, 82, 96, 106, 164, 180, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SCHNEE)


def faecher(bild, cx, cy, r0, r1, w0, w1, farbe):
    """Kreisausschnitt, Winkel in Grad, 0 rechts, 90 unten."""
    for y in range(16):
        for x in range(int(cx - r1 - 1), int(cx + r1 + 2)):
            d = math.hypot(x - cx, y - cy)
            if r0 <= d <= r1 + 0.3:
                w = math.degrees(math.atan2(y - cy, x - cx)) % 360
                if (w - w0) % 360 <= (w1 - w0) % 360:
                    bild.setze(x, y, farbe)


def abdruck_kind(bild, p):
    """Der Engel des Kindes: Flügel aus den Armen, ein Rock aus den Beinen."""
    if p <= 0:
        return
    faecher(bild, KX - 3, 6, 2, 8, 180 - 55 * p, 180 + 35 * p, SPUR)
    faecher(bild, KX + 3, 6, 2, 8, 360 - 35 * p, 55 * p, SPUR)
    faecher(bild, KX, 5, 5, 10, 90 - 34 * p, 90 + 34 * p, SPUR)


def abdruck_hund(bild, p, s):
    """Der Abdruck des Hundes: vier kurze Pfotenbögen und unten der riesige Fächer vom Schwanz."""
    if p > 0:
        for sx in (-1, 1):
            w = 0 if sx > 0 else 180
            faecher(bild, HX + 3 * sx, 6, 1, 5, w - 40 * p, w + 40 * p, SPUR)
    if s > 0:
        faecher(bild, HX, 8, 2, 13, 90 - 58 * s, 90 + 58 * s, SPUR)


def kind(bild, f):
    if f < LEGT:                                        # rückwärts in den Schnee
        y = round(3 * weich(f, 0, LEGT)) - 3
    else:
        y = 0
    bewegt = WISCHT <= f < STEHT - 6
    a = 0.5 - 0.5 * math.cos((f - WISCHT) * 2 * math.pi / 22) if bewegt else 0.2
    if f >= STEHT:
        return kind_steht(bild, f)
    arme = math.radians(55 - 90 * a)
    beine = math.radians(6 + 26 * a)
    for s in (-1, 1):
        for d in (0, 1):
            bild.linie(KX + 3 * s, 6 + d + y, round(KX + s * (3 + 6 * math.cos(arme))), round(6 + 6 * math.sin(arme)) + d + y, KF["j"])
        bild.setze(round(KX + s * (3 + 7 * math.cos(arme))), round(6 + 7 * math.sin(arme)) + y, KF["p"])
        for d in (0, 1):
            bild.linie(KX + s * (1 + d), 10 + y, round(KX + s * (1 + d + 5 * math.sin(beine))), 14 + y, KF["h"])
        bild.setze(round(KX + s * (2 + 5 * math.sin(beine))), 15 + y, KF["b"])
    bild.figur(KX - 3, 0 + y, KIND, KF)
    if f % 57 < 3 or bewegt and (f // 22) % 2:
        bild.rechteck(KX - 2, 3 + y, 2, 1, KF["k"])
        bild.rechteck(KX + 1, 3 + y, 2, 1, KF["k"])


def kopf_oben(bild, x, y, art, f):
    """Aufgestanden sieht man sie schräg von oben: nur Kopf und Schultern."""
    if art == "kind":
        bild.figur(x - 3, y, ["..mmm..", ".mmmmm.", ".wwwww.", ".sksks.", ".sssss.", "jjjjjjj", ".hh.hh."], KF)
    else:
        bild.figur(x - 3, y, [".bcccb.", "bbcccbb", "bkccckb", ".cckcc.", ".rrrrr.", ".ccccc.", ".cc.cc."], HF)
        s = round(2 * math.sin(f * 0.9))
        bild.linie(x + 4, y + 5, x + 5 + abs(s) // 2, y + 3 + s, HF["c"])


def kind_steht(bild, f):
    x = KX + 15 * weich(f, STEHT, STEHT + 14)           # das Kind tritt zur Seite und schaut zu
    hopp = round(2 * abs(math.sin((f - BEIDE) * 0.27))) if f >= BEIDE else 0
    kopf_oben(bild, round(x), 5 - hopp, "kind", f)


def hund(bild, f):
    if f < HUND_T:
        if f >= WISCHT + 20:                            # er kommt neugierig von rechts dazu
            x = 70 - 17 * weich(f, WISCHT + 20, STEHT - 8)
            kopf_oben(bild, round(x), 4 + (f // 4) % 2, "hund", f)
        return
    if f < HLEGT:                                       # Anlauf und plumps
        p = weich(f, HUND_T, HLEGT)
        kopf_oben(bild, round(53 - 7 * p), round(4 - 6 * math.sin(math.pi * p) * 0.6), "hund", f)
        return
    if f >= HSTEHT:
        x = HX + 13 * weich(f, HSTEHT, HSTEHT + 10)
        hopp = round(2 * abs(math.sin((f - BEIDE) * 0.27 + 1))) if f >= BEIDE else 0
        kopf_oben(bild, round(x), 4 - hopp, "hund", f)
        return
    a = math.sin((f - WEDELT) * 0.6) if WEDELT <= f < HSTEHT - 6 else 0
    s = math.sin((f - WEDELT) * 0.75) * weich(f, WEDELT, WEDELT + 16) if f >= WEDELT else 0
    w = math.radians(90 + 55 * s)                       # der Schwanz wedelt mit aller Kraft
    for d in (0, 1):
        bild.linie(HX + d, 9, round(HX + 7.5 * math.cos(w)) + d, round(8 + 7 * math.sin(w)), HF["c"])
    for sx in (-1, 1):
        for y, l in ((5, 4), (8, 3)):
            yy = y + a * 1.6 * (1 if y == 5 else -1)
            bild.linie(HX + 2 * sx, y, HX + (2 + l) * sx, round(yy), HF["c"])
            bild.setze(HX + (2 + l) * sx, round(yy), HF["b"])
    bild.figur(HX - 3, 0, HUND, HF)
    bild.setze(HX, 4, HF["z"])


def extra(bild, f, leer):
    abdruck_kind(bild, weich(f, WISCHT, WISCHT + 24))
    abdruck_hund(bild, weich(f, WEDELT, WEDELT + 14), weich(f, WEDELT, WEDELT + 26))
    if f >= STEHT:                                      # wo sie lagen, ist der Schnee am tiefsten
        for x, y, b, h in ((-1, 0, 3, 5), (-2, 1, 5, 3), (-2, 6, 5, 5)):
            bild.rechteck(KX + x, y, b, h, TIEF)
    if f >= HSTEHT:
        for x, y, b, h in ((-3, 1, 2, 3), (2, 1, 2, 3), (-1, 0, 3, 5), (-2, 6, 5, 5)):
            bild.rechteck(HX + x, y, b, h, TIEF)
    if f < STEHT:
        kind(bild, f)
        hund(bild, f)
    else:
        hund(bild, f)
        kind_steht(bild, f)


bilder = szene("kammer", [], [eff("ausruf", STEHT + 2, 10, 58, 0), eff("herz", BEIDE + 4, 26, 31, 1)], ende=ENDE, hinten=hinten, extra=extra)
