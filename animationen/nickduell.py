"""Das Rentier nickt dem neuen Schaukelpferd höflich zu, das nickt zurück und hört gar nicht mehr auf. Das Rentier nickt mit, immer schneller, bis es schwindelig auf dem Po sitzt, und das Schaukelpferd schaukelt noch immer."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "nickduell"
TITEL = "Das Nickduell"
MODELL = "Opus 5.6"

WAND, LEISTE, BODEN, DIELE = (24, 58, 92), (32, 72, 112), (140, 72, 18), (76, 36, 8)
RF = {"g": (240, 205, 140), "b": (150, 74, 28), "d": (96, 44, 14), "h": (222, 168, 116), "k": (10, 6, 10), "n": (255, 20, 30), "w": (255, 255, 255), "r": (225, 20, 40), "y": (255, 200, 0)}
# Rentier, Blick nach rechts: Kopf mit Geweih und Hals einzeln, damit es nicken kann
KOPF = ["g..g.g..g..", ".gg...gg...", "..gg.gg....", "..dbbbb....", ".ddbbkbbb..", "...bbbbbhn.", "...bbbbhhh."]
KOPF_WIRR = KOPF[:4] + [".ddbkbkb...", "...bbbbbhn.", "...bbbbhhh."]
LEIB = ["..........bbb", "d........bbbb", "dbbbbbbbbbrrr", ".bbbbbbbbbbb.", ".bbbbbbbbbbb.", ".bb.dd.dd.bb.", ".bb.dd.dd.bb.", ".kk.kk.kk.kk."]
SITZT = [".......bbbb..", "......bbbbb..", "....bbbbbrrr.", "...bbbbbbbbb.", "..bbbbbbbdbb.", ".bbbdbbb.dbb.", "dbbbbdbbb.bb.", ".bbbbbbkk.kk."]
PF = {"w": (245, 245, 255), "s": (185, 195, 225), "m": (255, 190, 0), "k": (10, 6, 10), "r": (225, 20, 40), "h": (255, 150, 160), "u": (235, 30, 50), "y": (255, 205, 40)}
# Schaukelpferd, Blick nach links zum Rentier
PFERD = ["...ww...........", "..wwwm..........", ".wwkwmm.........", "wwwwwwmm........", "hwwwwwwmm.....m.", ".w..wwwwwwwwwwmm", "....wwwrrrrwwwsm", "....wwwryyrwwws.", ".....wwwwwwwwws.", ".....ww.....ws..", "....ww.......ws."]
KUFE_Y = 13
RX, SX = 5, 37                                          # linke Kanten von Rentier und Schaukelpferd
KOMMT, GRUSS, ANTWORT, WETT, SITZ_T, ENDE = 20, 27, 44, 74, 164, 226


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)


def nick_pferd(f):
    """Neigung des Schaukelpferds, −1 (Nase unten) bis 1."""
    if f < ANTWORT:
        return 0
    u = f - ANTWORT
    return math.sin(u * 0.36) * min(1, u / 8)


def nick_rentier(f):
    """Wie tief der Kopf des Rentiers gerade ist (0 bis 1)."""
    if GRUSS <= f < GRUSS + 16:
        return math.sin(math.pi * (f - GRUSS) / 16)
    if f < WETT - 14:
        return 0
    if f < WETT:                                        # höflich noch einmal
        return math.sin(math.pi * (f - WETT + 14) / 14)
    if f < SITZ_T:                                      # immer schneller
        u = f - WETT
        return 0.5 - 0.5 * math.cos(u * 0.22 + u * u * 0.0023)
    return 0


def schaukelpferd(bild, f):
    s = nick_pferd(f)
    for i in range(18):                                 # die gebogenen Kufen rollen mit
        x = SX - 1 + i
        y = KUFE_Y - max(0, abs(i - 8.5 + s * 3) - 5) * 0.5
        bild.setze(x, y, PF["u"])
    for dy, z in enumerate(PFERD):
        for dx, c in enumerate(z):
            if c != ".":
                kipp = round((dx - 8) * -s * 0.16)      # vorn hinunter, hinten hinauf
                bild.setze(SX + dx, 2 + dy + kipp, PF[c])


def rentier(bild, f):
    if f < KOMMT:
        x = round(-14 + (RX + 14) * f / KOMMT)
        bild.figur(x, 6, LEIB if (f // 4) % 2 else LEIB[:5] + ["..bbdd..ddbb.", "..bbdd..ddbb.", "..kkkk..kkkk."], RF)
        bild.figur(x + 7, (f // 4) % 2, KOPF, RF)
        return
    if f >= SITZ_T:                                     # plumps
        u = f - SITZ_T
        kreist = math.sin(u * 0.2) * max(0.35, 1 - u / 60)
        bild.figur(RX, 6 if u > 3 else 5, SITZT, RF)
        bild.figur(RX + 6 + round(1.4 * kreist), 1 - (0 if u > 3 else 1), KOPF_WIRR, RF)
        for k in range(3):                              # Sternchen kreisen um das Geweih
            w = f * 0.16 + k * 2.1
            sx, sy = RX + 10 + 8 * math.cos(w), 1.5 + 1.5 * math.sin(w)
            if math.sin(w) > -0.35 or bild.hole(sx, sy) == WAND:
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(sx + dx, sy + dy, (255, 220, 40))
        return
    n = nick_rentier(f)
    wackelt = 1 if f > SITZ_T - 26 and (f // 3) % 2 else 0
    bild.figur(RX + wackelt, 6, LEIB, RF)
    bild.figur(RX + 7 + wackelt + round(n), round(4 * n), KOPF, RF)


def extra(bild, f, leer):
    schaukelpferd(bild, f)
    rentier(bild, f)
    if 188 <= f < 212:                                  # vergnügt schaukelt es weiter
        bild.figur(55, 5 - (f - 188) // 6, ["..xx", "..x.", "xxx.", "xx.."], {"x": (0, 255, 170)})


bilder = szene("kammer", [], [eff("frage", WETT + 8, 20, 30, 0), eff("ausruf", SITZ_T, 14, 29, 1)], ende=ENDE, hinten=hinten, extra=extra)
