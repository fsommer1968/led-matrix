"""Ein Elch spaziert durch den Schnee, doch seine Beine sind sehr kurz, denn darin stecken zwei Mäuse, da kommt ein zweiter Elch und schaut ihn verliebt an. Vor Schreck reißt das Kostüm in der Mitte auseinander, und da klappt auch der andere Elch auf, und heraus schauen zwei Hasen."""
from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _truhe import MAUSVORN, MVF

NAME = "elchkostuem"
TITEL = "Zwei falsche Elche"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (52, 74, 160), (238, 243, 255), (170, 188, 236)
# Elch nach rechts: hinten 7 Spalten, vorn 11 Spalten; die Beine kommen extra
HINTEN = [".......", ".......", ".......", ".......", "..bbbbn", ".bbbbbn", "bbbbbbn", "wbbbbbn", "wbbbbbn", ".bbbbbn"]
VORN = ["...g..g..g.", "...gg.g.gg.", "....ggggg..", ".....bbbb..", "nbbbbbkbbb.", "nbbbbbbbbbb", "nbbbbb.mmmm", "nbbbbb..mm.", "nbbbb......", "nbbbb......"]
EF = {"b": (200, 126, 72), "g": (246, 218, 150), "k": (24, 14, 34), "m": (240, 196, 146), "w": (255, 250, 235), "n": (255, 240, 200)}
EF2 = {**EF, "b": (176, 104, 110), "m": (236, 184, 170)}
HASE = [".w.w.", ".w.w.", ".www.", "kwwwk", "wwpww", ".www."]
KOPF_H = {"w": (250, 250, 255), "k": (24, 14, 34), "p": (255, 130, 160)}
GEHT1, DA1, GEHT2, DA2, VERLIEBT, REISST, STAUNT, KLAPPT, ALLE, ENDE = 4, 44, 48, 84, 90, 118, 136, 158, 178, 250
X1, X2 = 16, 49


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
        for x, y in ((3, 2), (33, 1), (60, 3)):
            b.setze(x, y, (190, 200, 245))


def beine(b, x, y, farbe, fuss, schritt):
    for k in range(2):
        dx = -1 + 3 * k + (1 if (schritt + k) % 2 and schritt >= 0 else 0)
        b.rechteck(x + dx, y - 1, 1, 1, farbe)
        b.rechteck(x + dx, y, 2, 1, fuss)


def elch(b, x, f, links, farben, tier, weit, geht, froh, verliebt=False):
    """x = Naht des Kostüms; weit = um so viele Spalten rücken die Hälften auseinander."""
    s = -1 if links else 1
    y = 13
    bein, fuss = ((196, 200, 226), (255, 120, 160)) if tier == "maus" else ((250, 250, 255), (214, 220, 245))
    schritt = f // 3 if geht else -1
    hopp = (f // 6) % 2 if geht else 0
    hf = [huepft(f + 5 * n, 1, 8) if froh else 0 for n in range(2)]
    xh, xv = x - s * weit, x + s * weit
    if weit:                                            # wer steckt denn da drin?
        for n, (kx, dy) in enumerate(((xh + s * 3, hf[0]), (xv - s * 3, hf[1]))):
            z = list(MAUSVORN if tier == "maus" else HASE)
            r = 2 if tier == "maus" else 3
            if zu(f, 40, 5 + 13 * n) or froh and (f // 8 + n) % 2:
                z[r] = z[r].replace("k", "b" if tier == "maus" else "w")
            mal(b, kx + 0.5, y - dy, z, MVF if tier == "maus" else KOPF_H)
    beine(b, xh - s * 4 - (1 if links else 0), y - hf[0], bein, fuss, schritt)
    beine(b, xv + s * 3 - (1 if links else 0), y - hf[1], bein, fuss, schritt + 1 if geht else -1)
    fb = dict(farben)
    if not weit:
        fb["n"] = (150, 88, 60)
    v = list(VORN)
    if zu(f, 52, 16 if links else 30) or froh and (f // 9) % 2:
        v[4] = v[4].replace("k", "b")
    z = [r.ljust(7, ".") for r in HINTEN]
    mal(b, xh - s * 3.5, y - 2 - hopp - hf[0], z, fb, links)
    mal(b, xv + s * 5.5, y - 2 - hopp - hf[1], v, fb, links)


def extra(bild, f, leer):
    # der linke Elch, darin zwei Mäuse
    x1 = -12 + (X1 + 12) * min(1, max(0, (f - GEHT1) / (DA1 - GEHT1)))
    x2 = 78 - (78 - X2) * min(1, max(0, (f - GEHT2) / (DA2 - GEHT2)))
    froh = f >= ALLE
    w1 = round(6 * weich(f, REISST, REISST + 6))
    w2 = round(6 * weich(f, KLAPPT, KLAPPT + 6))
    zittert = (f // 2) % 2 if VERLIEBT + 10 <= f < REISST else 0
    elch(bild, round(x1) + zittert - round(2 * weich(f, REISST, REISST + 6)), f, False, EF, "maus", w1, GEHT1 < f < DA1, froh)
    elch(bild, round(x2) + round(1 * weich(f, KLAPPT, KLAPPT + 6)), f, True, EF2, "hase", w2, GEHT2 < f < DA2, froh)
    if VERLIEBT <= f < REISST:
        for k in range(3):
            u = (f - VERLIEBT + 10 * k) % 30
            if f - VERLIEBT >= 10 * k:
                herz(bild, 35 - u // 4, 3 - u // 12 + k % 2)
    if VERLIEBT + 10 <= f < REISST:
        tropfen(bild, f, 14, 2)
    if REISST <= f < REISST + 14:
        ausruf(bild, 12, 1)
    if STAUNT <= f < KLAPPT:
        ausruf(bild, 32, 1)
    if froh:
        herz(bild, 12, 3 + (f // 10) % 2)
        herz(bild, 51, 3 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
