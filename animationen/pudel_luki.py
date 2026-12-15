"""Der schwarze Pudel Luki mit weißer Brust, weißen Pfoten und blauem Geschirr schnappt im Schnee nach einem Schneeball, der ihm im Maul zerfällt, und springt danach kopfüber in eine Schneewehe. Schneeweiß kommt er heraus, schüttelt sein Frauchen mit der türkisen Mütze nass, bis sein schwarzes Fell wieder da ist, und lässt sich zum Schluss kraulen, während sein Name am Himmel erscheint."""
import math

from szene import ball, eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad
from basis import WEISS, textbreite

NAME = "pudel_luki"
TITEL = "Luki im Schnee"
MODELL = "Opus 5.5"

FARBEN = {"w": (245, 245, 250), "s": (34, 34, 44), "g": (75, 75, 90), "a": (150, 150, 175), "n": (0, 0, 0),
          "b": (0, 70, 220)}
WEISSE = dict(FARBEN, s=FARBEN["w"], g=FARBEN["w"])     # frisch aus der Schneewehe: alles Schwarze ist zugeschneit
RUMPF = ["..........sss.",                         # wie der echte Luki: schwarz, weiße Brust und Pfoten,
         ".........sssss",                         # graue Schnauze, blaues Geschirr; Blick nach rechts
         ".........ssagg",
         ".........ssggn",
         ".s.......sbww.",
         ".sssssssssbww.",
         "..ssssssssbww."]
BEINE = [["..ww.....ww...", "..ww.....ww...", "..ww.....ww...", "..ww.....ww..."],      # stehend
         ["..ww.....ww...", "...ww...ww....", "...ww...ww....", "...ww...ww...."],      # im Lauf: Beine zusammen
         [".ww......ww...", ".ww.......ww..", "ww........ww..", "w..........ww."]]      # im Lauf: Beine weit
VERBEUGT = [".s............",                      # Spielverbeugung: hinten hoch, Brust und Kopf unten
            "ssssss........",
            ".sssssssb.sss.",
            "..ww..sssbssss",
            "..ww...wwssagg",
            "..ww..wwwwsggn"]
MENSCH = dict(gestalt("knirps_rot")[1], b=(0, 200, 190), h=(34, 34, 44), x=(240, 240, 245))     # Lukis Frauchen: türkise Mütze, kurze schwarze Haare mit weißer Strähne


def gross(haltung):
    """Die Figur mit Gesicht, aber erwachsen: längere Jacke und längere Beine (13 Pixel hoch),
    dazu kurze schwarze Haare am Hinterkopf mit einem weißen Pixel."""
    z = list(gestalt("knirps_rot", haltung)[0])
    kopf = min(z[3].index(c) for c in "c" if c in z[3])
    for y, haar in ((2, "h"), (3, "x"), (4, "h")):
        x = kopf - 1
        if x >= 0 and z[y][x] == ".":
            z[y] = z[y][:x] + haar + z[y][x + 1:]
    return z[:7] + [z[7]] + z[7:9] + [z[9], z[9]] + z[9:]


HALTUNG = {h: gross(h) for h in ("steht", "ausholen", "wurf", "getroffen")}
PX = 5                                              # linke Kante des Menschen
HX = 44                                             # Mitte der Schneewehe
LX = 22                                             # linke Kante von Luki am Anfang
WURF, FANG, DREHT, SPRUNG, DRIN, RAUS, SCHUETTELN, BUNT, KRAULEN = 18, 32, 48, 70, 88, 110, 132, 152, 168


def pudel(bild, x, y, farben, art=0, links=False, wedeln=False, f=0):
    """Luki mit linker Kante x und Fußzeile y; art 0 steht, 1/2 Laufbilder, 3 verbeugt.
    Die Rutenspitze ist weiß und wedelt auf Wunsch."""
    zeilen = VERBEUGT if art == 3 else RUMPF + BEINE[art]
    oben = y - len(zeilen) + 1
    bild.figur(x, oben, zeilen, farben, spiegeln=links)
    spitze = (0, 0) if art == 3 else (0, 3)
    if wedeln and (f // 3) % 2:
        spitze = (2, 0) if art == 3 else (2, 3)
    sx = x + (13 - spitze[0] if links else spitze[0])
    bild.setze(sx, oben + spitze[1], farben["w"])


def wehe(b, wackel=0):
    for dx, oben in zip(range(-8, 9), (13, 12, 11, 10, 9, 9, 8, 8, 8, 8, 8, 9, 9, 10, 11, 12, 13)):
        b.rechteck(HX + dx + wackel, oben, 1, 16 - oben, (205, 220, 245))
        b.setze(HX + dx + wackel, oben, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        wehe(b)


def extra(bild, f, leer):
    if f >= BUNT + 12:                                  # sein Name erscheint Buchstabe für Buchstabe
        n = min(4, (f - BUNT - 12) // 6 + 1)
        bild.text(50 - textbreite("LUKI") // 2, 1, "LUKI"[:n], (230, 0, 50))
    if f < DREHT:                                       # Luki schaut zum Kind und schnappt nach dem Schneeball
        hops = round(3 * math.sin(math.pi * (f - FANG + 6) / 12)) if FANG - 6 <= f < FANG + 6 else 0
        pudel(bild, LX, 13 - hops, FARBEN, 0, links=True, wedeln=f < FANG - 6, f=f)
        ball(bild, f, WURF, FANG - WURF, PX + 9, 4, LX, 4, bogen=6)
    elif f < SPRUNG:                                    # dreht sich zur Wehe und macht die Spielverbeugung
        if f < SPRUNG - 6:
            pudel(bild, LX, 13, FARBEN, 3, wedeln=True, f=f)
        else:
            pudel(bild, LX, 13, FARBEN, 0)
    elif f < DRIN:                                      # Satz kopfüber in die Wehe
        x, y = pfad(f, [(SPRUNG, LX, 13), (SPRUNG + 8, LX + 8, 9), (DRIN, HX - 7, 23)])
        pudel(bild, round(x), round(y), FARBEN, 2)
        wehe(bild)
    elif f < RAUS:                                      # die Wehe bebt
        wehe(bild, (f // 3) % 2 * 2 - 1 if f >= DRIN + 8 else 0)
        if f < DRIN + 10:
            for k in range(6):
                bild.setze(HX - 5 + 2 * k, 7 - (f - DRIN) // 2 - k % 2, WEISS)
    else:                                               # heraus, schneeweiß, zurück zum Kind; Schütteln bringt das Schwarz zurück
        x = round(max(PX + 8, HX - 14 - (f - RAUS) * 17 / 16))
        y = 13 if f >= RAUS + 12 else round(16 - (f - RAUS) / 4)
        farben = FARBEN if f >= BUNT else WEISSE
        wackel = (f // 2) % 2 * 2 - 1 if SCHUETTELN <= f < BUNT else 0
        art = 0 if f >= RAUS + 16 else 1 + (f // 4) % 2
        pudel(bild, x + wackel, y, farben, art, links=True, wedeln=f >= KRAULEN, f=f)
        if f < RAUS + 12:
            wehe(bild)
        if SCHUETTELN <= f < BUNT + 8:                 # Schneespritzer, auch aufs Kind
            u = f - SCHUETTELN
            for k in range(10):
                w = k * 0.63 + u * 0.2
                r = 4 + (u + k * 3) % 6
                bild.setze(x + 7 + r * 1.4 * (1 if k % 2 else -1) * abs(math.cos(w)),
                           8 - r * 0.6 * abs(math.sin(w)) + (u % 6) * 0.3, WEISS)
    if WURF - 8 <= f < WURF:                            # der Mensch: ausholen, werfen, nass werden, kraulen
        h = "ausholen"
    elif WURF <= f < WURF + 8:
        h = "wurf"
    elif SCHUETTELN + 4 <= f < BUNT + 10:
        h = "getroffen"
    elif f >= KRAULEN and (f // 6) % 2:
        h = "wurf"
    else:
        h = "steht"
    bild.figur(PX, 1, HALTUNG[h], MENSCH)


bilder = szene("kammer", [],
    [eff("frage", FANG + 8, 24, LX + 4, 0), eff("ausruf", SCHUETTELN + 4, 16, 2, 2),
     eff("herz", KRAULEN + 10, 40, PX + 12, 0)],
    ende=240, hinten=hinten, extra=extra)
