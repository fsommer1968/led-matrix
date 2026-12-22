"""Der große Pinguin wärmt in der Silvesternacht sein Ei auf den Füßen, und bei jeder Rakete wackelt es ein bisschen mehr. Genau beim großen Feuerwerk springt die Schale auf, und heraus hüpft jubelnd ein winziges Küken mit Partyhütchen."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "mitternachtskueken"
TITEL = "Das Mitternachtsküken"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 10, 46), (225, 232, 250), (120, 136, 192)
SCHALE, FLECK, RISS = (255, 226, 160), (225, 130, 60), (60, 30, 20)
F = {"s": (58, 84, 190), "w": (250, 252, 255), "k": (8, 8, 20), "o": (255, 130, 0), "y": (255, 205, 0), "g": (170, 182, 214), "p": (255, 40, 150), "h": (160, 176, 220)}
# der große Pinguin, Blick nach rechts: Leib und Kopf einzeln, damit er zum Ei hinunter und zum Himmel hinauf schauen kann
LEIB = ["..sswwww...", ".ssswwwww..", ".ssswwwww..", ".ssswwwwwh.", ".ssswwwwwh.", ".ssswwwwwh.", "..sswwwwh..", "..sswwwwh.."]
FLUEGEL = {"ruht": ["s..", "ss.", "ss.", "ss.", ".s."], "hoch": ["s...", "ss..", ".ss.", "..ss"]}
KOPF = {"da": ["..ssss...", ".ssssss..", ".sswkssoo", ".syssso..", "..yywww.."],
        "unten": ["..ssss...", ".ssssss..", ".ssssss..", ".syskks..", "..yywsoo.", "......oo."],
        "hoch": ["..ssss.o.", ".sswksoo.", ".ssssso..", ".sysss...", "..yywww.."],
        "froh": ["..ssss...", ".ssskssoo", ".sskskoo.", ".sysssoo.", "..yywww.."]}
KUEKEN = [".ggg.", "wkwkw", "wwoww", "ggggg", "ggggg", ".o.o."]
HUT = ["..y..", "..p..", ".pyp."]
PX, EX = 16, 31                                         # linke Kante des Pinguins, Mitte des Eis
EIHALB = (1, 2, 3, 3, 3, 3, 2)                          # halbe Breite des Eis je Zeile, Zeile 6 bis 12
R = ((12, 46, (255, 60, 80)), (48, 54, (60, 190, 255)), (86, 44, (255, 200, 0)))
RUND = 12                                               # so lange steigt eine Rakete
ZWOELF, AUF, SPRINGT, HUEPFT, LEER, HEIM, KUSCHELT, ENDE = 130, 144, 156, 168, 170, 206, 218, 246
FEUERWERK = ((ZWOELF + 12, 47, 5, (255, 60, 80), 5), (ZWOELF + 14, 58, 5, (90, 255, 120), 5), (ZWOELF + 16, 7, 5, (255, 210, 0), 5), (ZWOELF + 52, 36, 4, (80, 200, 255), 4), (ZWOELF + 48, 7, 4, (255, 80, 220), 4), (ZWOELF + 76, 56, 4, (255, 210, 0), 4))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for t, x, farbe in R:
        steigt(bild, f, t, x, 5)
        blume(bild, f, t + RUND, x, 5, farbe, 5)
    for t, x, y, farbe, r in FEUERWERK:
        if t < ZWOELF + 20:
            steigt(bild, f, t - RUND, x, y)
        blume(bild, f, t, x, y, farbe, r)


def steigt(bild, f, t, x, y):
    u = f - t
    if 0 <= u < RUND:
        h = round(13 - (13 - y) * u / RUND)
        for k, farbe in enumerate(((255, 255, 255), (255, 200, 60), (190, 100, 20))):
            if h + k < 14:
                bild.setze(x, h + k, farbe)


def wackelt(f):
    """Neigung des Eis: nach jedem Knall ein bisschen mehr."""
    for (t, _x, _f), weit, lang in zip(R, (1.0, 2.0, 3.0), (18, 24, 28)):
        u = f - t - RUND
        if 0 <= u < lang:
            return weit * math.sin(u * 0.9) * (1 - u / lang) ** 0.5
    if ZWOELF + 4 <= f < AUF:                           # es zittert vor Aufregung
        return 1.4 * (1 if f // 2 % 2 else -1)
    return 0


def ei(bild, f):
    n = wackelt(f)
    hopp = 1 if ZWOELF + 4 <= f < AUF and f // 2 % 3 == 0 or R[2][0] + RUND <= f < R[2][0] + RUND + 12 and f % 4 < 2 else 0
    for k, h in enumerate(EIHALB):
        d = round(n * (6 - k) / 6)
        bild.rechteck(EX - h + d, 6 + k - hopp, 2 * h + 1, 1, SCHALE)
        for fx, fy in ((-1, 1), (2, 2), (-2, 4), (1, 5)):
            if fy == k:
                bild.setze(EX + fx + d, 6 + k - hopp, FLECK)
    zacken = ((0, 0), (1, 1), (-1, 1), (2, 0), (-2, 0), (3, 1), (-3, 1))
    m = 7 if f >= R[2][0] + RUND + 10 else 3 if f >= R[1][0] + RUND + 10 else 0
    for x, y in zacken[:m]:                             # der Sprung in der Schale wird länger
        bild.setze(EX + x + round(n * 0.5), 8 + y - hopp, RISS)


def deckel(bild, f):
    """Die obere Schalenhälfte fliegt in hohem Bogen davon."""
    u = f - AUF
    if 0 <= u < 9:
        z = ["..ccc..", ".cfccc.", "c.c.c.c"] if u < 4 else ["c.c.c.c", ".cfccc.", "..ccc.."]
        bild.figur(EX - 3 + u, 5 - round(1.1 * u), z, {"c": SCHALE, "f": FLECK})


def pinguin(bild, f):
    froh = f >= AUF + 6
    schaut = any(t + 4 <= f < t + RUND + 14 for t, _x, _f in R) or ZWOELF <= f < AUF
    if f >= KUSCHELT + 4:
        art = "unten"
    elif froh:
        art = "froh"
    else:
        art = "hoch" if schaut else "unten"
    hopp = 1 if LEER <= f < HEIM and (f // 6) % 2 else 0
    bild.rechteck(EX - 12, 13 - hopp, 5, 1, F["o"])
    bild.rechteck(EX - 6, 13 - hopp, 9, 1, F["o"])      # auf den langen Füßen liegt das Ei
    bild.figur(PX + 2, 5 - hopp, LEIB, F)
    bild.figur(PX + 3, 0 + (1 if art == "unten" else 0) - (hopp if art == "froh" else 0), KOPF[art], F)
    if froh and f < HEIM and (f // 6) % 2:
        bild.figur(PX, 4 - hopp, FLUEGEL["hoch"], F)
    else:
        bild.figur(PX + 1, 6 - hopp, FLUEGEL["ruht"], F)


def kueken(bild, f):
    if f < AUF + 2:
        return
    if f < SPRINGT:                                     # erst schaut nur der Kopf heraus
        y = 13 - round(6 * min(1, (f - AUF - 2) / 9))
        x = EX
        for k, z in enumerate(HUT + KUEKEN):
            if y - 5 + k < 10:
                bild.figur(x - 2, y - 5 + k, [z], F)
        return
    x = pfad(f, [(SPRINGT, EX, 0), (HUEPFT, 51, 0), (HEIM, 51, 0), (KUSCHELT, EX + 1, 0)])[0]
    if f < HUEPFT:
        p = (f - SPRINGT) / (HUEPFT - SPRINGT)
        y = 10 + 3 * p - 13 * p * (1 - p)
    elif f < HEIM:                                      # hoch die Flügel: hurra!
        y = 13 - 3.4 * abs(math.sin((f - HUEPFT) * math.pi / 9.5))
        x += 2 * math.sin((f - HUEPFT) * 2 * math.pi / 38)
    elif f < KUSCHELT:
        p = (f - HEIM) / (KUSCHELT - HEIM)
        y = 13 - p - 5 * min(1, 1.3 * math.sin(p * math.pi))       # über die leere Schale hinweg
    else:                                               # zurück auf die warmen Füße
        y = 12
    x, y = round(x), round(y)
    hoch = SPRINGT <= f < HEIM and (f // 4) % 2 == 0
    bild.figur(x - 2, y - 8, HUT + KUEKEN, F)
    for s in (-1, 1):
        bild.setze(x + 3 * s, y - 3 if hoch else y - 2, F["g"])


def schalenrest(bild, f):
    """Die leere untere Hälfte plumpst von den Füßen, sobald das Küken heraus ist."""
    p = min(1, max(0, (f - LEER) / 10))
    x, y = round(EX + 11 * p), 12 + round(p) - round(5 * p * (1 - p) * 2)
    bild.figur(x - 3, y - 4, ["c.c.c.c", "ccccccc", "cfccccc", "ccccfcc", ".ccccc."], {"c": SCHALE, "f": FLECK})


def extra(bild, f, leer):
    pinguin(bild, f)
    if f < AUF:
        ei(bild, f)
    elif f < SPRINGT:                                   # das Küken steckt noch in der unteren Hälfte
        kueken(bild, f)
        schalenrest(bild, f)
    else:
        schalenrest(bild, f)
        kueken(bild, f)
    deckel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", AUF + 2, 14, 13, 0), eff("herz", KUSCHELT + 4, 24, 38, 3)], ende=ENDE, hinten=hinten, extra=extra)
