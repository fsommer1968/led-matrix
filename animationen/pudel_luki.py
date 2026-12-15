"""Der schwarze Pudel Luki mit der weißen Brust und dem blauen Geschirr tobt durch den Schnee, macht vor einer Schneewehe eine Spielverbeugung und springt kopfüber hinein. Ganz weiß wie ein Schneepudel kommt er wieder heraus, schüttelt sich kräftig, und schon ist sein schwarzes Fell wieder da, und sein Name erscheint am Himmel."""
import math

from szene import eff, szene
from _winterbild import winterhimmel
from _pfad import pfad
from basis import WEISS, textbreite

NAME = "pudel_luki"
TITEL = "Luki im Schnee"
MODELL = "Opus 5.5"

FARBEN = {"w": (245, 245, 250), "s": (34, 34, 44), "g": (75, 75, 90), "a": (150, 150, 175), "n": (0, 0, 0),
          "b": (0, 70, 220)}
WEISSE = dict(FARBEN, s=FARBEN["w"], g=FARBEN["w"])     # frisch aus der Schneewehe: alles Schwarze ist zugeschneit
RUMPF = ["..........sss.",                         # wie der echte Luki: ganz schwarz bis auf die weiße Brust,
         ".........sssss",                         # graue Schnauze, blaues Geschirr; Blick nach rechts
         ".........ssagg",
         "s........ssggn",
         "ss.......sbww.",
         ".ssssssssssbww",
         "..sssssssssbw."]
BEINE = [["..ss.....ss...", "..ss.....ss...", "..ss.....ss...", "..ss.....ss..."],      # stehend
         ["..ss.....ss...", "...ss...ss....", "...ss...ss....", "...ss...ss...."],      # im Lauf: Beine zusammen
         [".ss......ss...", ".ss.......ss..", "ss........ss..", "s..........ss."]]      # im Lauf: Beine weit
VERBEUGT = ["s.............",                      # Spielverbeugung: hinten hoch, Brust und Kopf unten
            "ssssss........",
            ".sssssssb.sss.",
            "..ss..sssbssss",
            "..ss...wwssagg",
            "..ss..ssswsggn"]
HX = 40                                             # Mitte der Schneewehe
TOBEN, VERBEUGUNG, SPRUNG, DRIN, RAUS, SCHUETTELN, BUNT = 0, 46, 74, 92, 120, 150, 172


def pudel(bild, x, y, farben, art=0, links=False):
    """Pudel mit linker Kante x und Fußzeile y; art 0 steht, 1/2 Laufbilder, 3 verbeugt."""
    if art == 3:
        bild.figur(x, y - 5, VERBEUGT, farben, spiegeln=links)
    else:
        bild.figur(x, y - 10, RUMPF + BEINE[art], farben, spiegeln=links)


def wehe(b, wackel=0):
    for dx, oben in zip(range(-8, 9), (13, 12, 11, 10, 9, 9, 8, 8, 8, 8, 8, 9, 9, 10, 11, 12, 13)):
        b.rechteck(HX + dx + wackel, oben, 1, 16 - oben, (205, 220, 245))
        b.setze(HX + dx + wackel, oben, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        wehe(b)


def extra(bild, f, leer):
    if f >= BUNT + 10:                                  # sein Name erscheint Buchstabe für Buchstabe
        n = min(4, (f - BUNT - 10) // 6 + 1)
        bild.text(16 - textbreite("LUKI") // 2, 2, "LUKI"[:n], (230, 0, 50))
    if f < VERBEUGUNG:                                  # Luki tobt in Sprüngen herein
        x = -14 + f * 30 // VERBEUGUNG
        hops = abs((f % 12) - 6) // 2
        pudel(bild, x, 13 - hops, FARBEN, 1 + (f // 4) % 2)
    elif f < SPRUNG:                                    # Spielverbeugung, der Pompon wedelt
        if f < VERBEUGUNG + 22:
            pudel(bild, 16, 13, FARBEN, 3)
            if (f // 3) % 2:                            # der Schwanzpompon wedelt
                bild.setze(16, 7, WEISS)
        else:
            pudel(bild, 16, 13, FARBEN, 0)
    elif f < DRIN:                                      # Satz kopfüber in die Wehe
        x, y = pfad(f, [(SPRUNG, 16, 13), (SPRUNG + 8, 24, 9), (DRIN, HX - 7, 23)])
        x, y = round(x), round(y)
        pudel(bild, x, y, FARBEN, 2)
        wehe(bild)
    elif f < RAUS:                                      # die Wehe bebt
        wehe(bild, (f // 3) % 2 * 2 - 1 if f >= DRIN + 8 else 0)
        if f < DRIN + 10:
            for k in range(6):
                bild.setze(HX - 5 + 2 * k, 7 - (f - DRIN) // 2 - k % 2, WEISS)
    else:                                               # heraus, ganz weiß; Schütteln bringt die Flecken zurück
        x = round(min(HX + 9, HX - 1 + (f - RAUS) * 10 / 12))
        y = 13 if f >= RAUS + 12 else round(16 - (f - RAUS) / 4)
        farben = FARBEN if f >= BUNT else WEISSE
        wackel = (f // 2) % 2 * 2 - 1 if SCHUETTELN <= f < BUNT else 0
        art = 0 if f >= RAUS + 12 else 1 + (f // 4) % 2
        if f >= BUNT + 30 and (f // 20) % 3 == 0:
            art = 3
        pudel(bild, x + wackel, y, farben, art, links=True)
        if f < RAUS + 12:
            wehe(bild)
        if SCHUETTELN <= f < BUNT + 8:                 # Schneespritzer beim Schütteln
            u = f - SCHUETTELN
            for k in range(10):
                w = k * 0.63 + u * 0.2
                r = 4 + (u + k * 3) % 6
                bild.setze(x + 7 + r * 1.4 * (1 if k % 2 else -1) * abs(math.cos(w)),
                           8 - r * 0.6 * abs(math.sin(w)) + (u % 6) * 0.3, WEISS)


bilder = szene("kammer", [],
    [eff("frage", RAUS + 16, 30, HX + 6, 0), eff("herz", BUNT + 6, 40, HX + 2, 0)],
    ende=240, hinten=hinten, extra=extra)
