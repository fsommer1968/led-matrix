"""Der Wichtel schleppt einen Sack Konfetti über das verschneite Dach und schüttet ihn in den Schornstein. Es rumpelt, der Schornstein wackelt, und als die Turmuhr auf Mitternacht springt, sprüht ein buntes Feuerwerk heraus."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad
from basis import dimmen

NAME = "schornsteinkonfetti"
TITEL = "Konfetti im Schornstein"
MODELL = "Opus 5.6"

HIMMEL, KANTE, ZIEGEL, FUGE, DACH, INNEN = (4, 6, 30), (240, 245, 255), (165, 34, 16), (110, 18, 10), (110, 16, 10), (10, 4, 8)
TURM, BLATT, ZEIGER = (44, 46, 78), (255, 235, 170), (60, 10, 0)
SACK, FALTE = (225, 205, 165), (150, 128, 95)
BUNT = ((255, 40, 40), (255, 210, 0), (0, 200, 255), (255, 60, 170), (60, 230, 60), (190, 90, 255))
STEHT, WF = gestalt("wichtel", "steht")
GEHT = [gestalt("wichtel", "geht", k)[0] for k in range(2)]
JUBEL = [["w...." + "..", "h.rr..h", "g.rrr.g", ".ghahg.", "..gww..", "..ggg..", "..ggg..", "..b.b.."],
         ["w......", "..rr...", "..rrr..", "h.hah.h", ".ggwwg.", "..ggg..", "..ggg..", "..b.b.."]]
VOLL = ["..1234..", ".ssssss.", "ssssssss", "ssssssss", "sfssssfs", ".ffffff."]
KIPPT = ["..sss....", ".ssssss..", "ssssssss1", "fssssss23", ".fffss.4."]
HALB = [".........", "..ssss...", ".ssssssss", "ffsssss12", "..fff..3."]
LEER = [".........", ".........", "..ssss...", ".ssssssss", ".fff..fff"]
LIEGT = [".sssss...", "sssssff13"]        # leer auf dem Dach, zwei Schnipsel hängen noch an der Öffnung
X0, X1 = 28, 38                                     # der Schornstein: erste und letzte Spalte
OBEN = 7
WX = 20                                             # linke Kante des Wichtels am Schornstein
DA, HEBT, SCHUETTET, FERTIG, WEG, RUMPELT, ZWOELF, ENDE = 36, 42, 52, 88, 98, 124, 160, 240
SF = {"s": SACK, "f": FALTE, **{str(k + 1): BUNT[k] for k in range(4)}}

# der Funkenfächer: fünf Strahlen (Tempo zur Seite, Tempo nach oben, Farbe)
STRAHLEN = ((-0.5, 0.88, BUNT[0]), (-0.24, 0.98, BUNT[1]), (0, 1.0, BUNT[4]), (0.24, 0.98, BUNT[2]), (0.5, 0.88, BUNT[3]))
BLUMEN = ((ZWOELF + 16, 16, 4, BUNT[1]), (ZWOELF + 30, 45, 4, BUNT[2]), (ZWOELF + 46, 16, 4, BUNT[3]))


def bluete(bild, f, t, x, y, farbe):
    """Ein Kranz aus acht Strahlen, der aufgeht und verglüht."""
    u = f - t
    if 0 <= u < 26:
        c = dimmen(farbe, 1 if u < 16 else 0.5 if u < 21 else 0.25)
        rad = min(4, 1 + u * 0.6)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)
            if u > 4:
                bild.setze(x + (rad - 2) * math.cos(w), y + (rad - 2) * math.sin(w), c)
        if u < 10:
            bild.setze(x, y, (255, 255, 255))


def kamin(b, dx=0):
    b.rechteck(X0 + dx, OBEN + 1, X1 - X0 + 1, 5, ZIEGEL)
    b.rechteck(X0 + dx, 10, X1 - X0 + 1, 1, FUGE)
    for x, y in ((X0 + 3, 8), (X0 + 7, 8), (X0 + 3, 11), (X0 + 7, 11)):
        b.rechteck(x + dx, y, 1, 2, FUGE)
    b.rechteck(X0 - 1 + dx, OBEN, X1 - X0 + 3, 1, KANTE)
    b.rechteck(X0 + 2 + dx, OBEN, X1 - X0 - 3, 1, INNEN)


def turm(b, stand):
    """Kirchturm mit Uhr; stand 0 = Viertel vor, 1 = gleich, 2 = zwölf."""
    b.rechteck(51, 2, 11, 11, TURM)
    b.rechteck(52, 1, 9, 1, KANTE)
    b.rechteck(54, 0, 5, 1, KANTE)
    for k, (x, breit) in enumerate(((54, 5), (53, 7), (53, 7), (53, 7), (53, 7), (53, 7), (54, 5))):
        b.rechteck(x, 4 + k, breit, 1, BLATT)
    b.rechteck(56, 5, 1, 3, ZEIGER)                 # der Stundenzeiger steht auf zwölf
    for x, y in (((55, 7), (54, 7), (53, 7)), ((55, 6), (54, 5)), ())[stand]:
        b.setze(x, y, ZEIGER)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((4, 2), (47, 3)):
            b.setze(x, y, (150, 150, 190))
        turm(b, (0 if f < 100 else 1 if f < ZWOELF else 2) if b is bild else 0)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, DACH)
    kamin(leer)


def extra(bild, f, leer):
    # Konfetti rieselt aus dem Sack in den Schornstein
    if SCHUETTET <= f < FERTIG:
        for k in range(7):
            u = (f - SCHUETTET + k * 2) % 14 / 14
            if f - SCHUETTET >= 6 * u:
                bild.setze(32 + (k * 2) % 4 + u, 4 + 4 * u, BUNT[(k + (f + k * 2) // 14) % 6])
    dx = 0
    if RUMPELT <= f < ZWOELF:
        dx = (0, 1, 0, -1)[(f // (3 if f < RUMPELT + 16 else 2)) % 4]
    # Funken sprühen heraus
    for k, (vx, vy, farbe) in enumerate(STRAHLEN):
        for start in range(ZWOELF + k % 2, ZWOELF + 60, 3):
            u = f - start
            if 0 <= u < 28:
                x, y = 33 + vx * u, OBEN - vy * u + 0.036 * u * u
                bild.setze(x, y, farbe if u < 22 else dimmen(farbe, 0.5))
    for t, x, y, farbe in BLUMEN:
        u = f - t + 9
        if 0 <= u < 9:
            bild.setze(33 + (x - 33) * u / 9, OBEN + (y - OBEN) * u / 9 - 2 * math.sin(math.pi * u / 9), (255, 255, 255))
        bluete(bild, f, t, x, y, farbe)
    kamin(bild, dx)
    if RUMPELT + 8 <= f < ZWOELF:                   # ein paar Schnipsel hüpfen schon oben heraus
        for k, x in enumerate((31, 34, 36)):
            u = (f + k * 5) % 12
            bild.setze(x + dx, OBEN - 1 - (3 * u * (11 - u)) // 30, BUNT[(k * 2 + f // 12) % 6]) if u < 11 else None
    # der leere Sack liegt auf dem Dach
    if f >= WEG:
        bild.figur(11, 11, LIEGT, SF)
    # der Wichtel
    if f < DA:
        x = round(-6 + (WX + 6) * f / DA)
        bild.figur(x - 7, 5 + (f // 4) % 2, VOLL, SF)
        bild.figur(x, 5 + (f // 4) % 2, GEHT[(f // 4) % 2], WF)
        bild.setze(x, 9, WF["h"])
    elif f < WEG:
        bild.figur(WX, 5, STEHT, WF)
        if f < HEBT:
            bild.figur(WX - 7, 5, VOLL, SF)
            bild.setze(WX, 9, WF["h"])
        else:
            x, y = pfad(f, [(HEBT, WX - 7, 5), (HEBT + 5, WX - 3, 0), (SCHUETTET - 1, WX + 3, 0), (FERTIG, WX + 3, 0), (FERTIG + 5, 15, 2), (WEG, 11, 8)])
            form = VOLL if f < SCHUETTET - 4 else KIPPT if f < SCHUETTET + 14 else HALB if f < FERTIG - 8 else LEER
            ruettelt = (f // 3) % 2 if SCHUETTET <= f < FERTIG else 0
            bild.figur(round(x), round(y) - ruettelt * (form is not VOLL), form, SF)
            for ax, ay in ((WX + 4, 8), (WX + 5, 7), (WX + 5, 6), (WX + 5, 5)) if f < FERTIG + 2 else ():     # die Arme nach oben
                bild.setze(ax, ay, WF["g"] if ay > 5 else WF["h"])
    elif f < ZWOELF:                                # er lauscht, dann weicht er zurück
        x = pfad(f, [(WEG, WX, 0), (RUMPELT + 4, WX, 0), (RUMPELT + 20, 5, 0)])[0]
        laeuft = RUMPELT + 4 <= f < RUMPELT + 20
        bild.figur(round(x), 5, GEHT[(f // 3) % 2] if laeuft else STEHT, WF)
    else:
        k = (f // 5) % 2
        bild.figur(4, 5 - k, JUBEL[k], WF)


bilder = szene("kammer", [],
    [eff("frage", WEG + 6, 18, 24, 0), eff("ausruf", RUMPELT + 2, 14, 24, 1)],
    ende=ENDE, hinten=hinten, extra=extra)
