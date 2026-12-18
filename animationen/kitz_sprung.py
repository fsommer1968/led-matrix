"""Die Rehmutter springt elegant über einen verschneiten Baumstamm, und ihr Kitz will es ihr nachmachen, bleibt aber zweimal bäuchlings auf dem Stamm hängen. Beim dritten Anlauf nimmt es so viel Schwung, dass es hoch durch die Luft fliegt und sogar über die Mutter hinwegsetzt."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "kitz_sprung"
TITEL = "Der große Satz"
MODELL = "Opus 5.5"

KF = {"f": (80, 42, 12), "e": (80, 42, 12), "a": (15, 8, 4), "k": (15, 8, 4), "s": (210, 200, 180), "w": (255, 255, 255)}
OBEN = ["......e.e", "......ff.", "......fak", "wffffff..", ".fsffsf.."]
KITZ = [(OBEN + [".f.f.f.f.", ".f.f.f.f."], KF), (OBEN + [".ff...ff.", "f..f.f..f"], KF)]
SATZ = (["........e.e", "w......ffak", ".wffffffff.", "f.f.....ff."], KF)
HAENGT = [([".......e.e", ".......ff.", ".......fak", "wfsffsfff.", "f.......f.", "f.......f."], KF),
          ([".......e.e", ".......ff.", ".......fak", "wfsffsfff.", "f.......f.", ".f.....f.."], KF)]
STAMM, RINDE, SCHNEE = (40, 14, 0), (70, 30, 5), (245, 248, 255)
SX, SB = 28, 6                                      # Baumstamm: linke Kante, Breite
MX = 38                                             # Mutter nach ihrem Sprung

# Kitz: (Bild, linke Kante, obere Zeile, Art) – s steht, l läuft, f springt zu kurz, h hängt, r rutscht ab,
# z tritt zurück, Z läuft zum großen Anlauf weg, F großer Satz
WEG = [(0, 1, 7, "s"), (50, 1, 7, "l"), (64, 15, 7, "f"), (72, 27, 6, "h"), (96, 27, 6, "r"), (102, 18, 7, "z"),
       (112, 8, 7, "s"), (120, 8, 7, "l"), (130, 15, 7, "f"), (138, 27, 6, "h"), (158, 27, 6, "r"), (164, 18, 7, "Z"),
       (182, 0, 7, "s"), (188, 0, 7, "l"), (198, 13, 7, "F"), (220, 53, 7, "s"), (240, 53, 7, "s")]
GROSS = [(0, 13, 10), (0.25, 24, 1), (0.4, 30, 0), (0.7, 45, 0), (0.85, 50, 3), (1, 53, 10)]   # (Anteil, x, y)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(SX, 11, SB, 3, STAMM)
        b.rechteck(SX, 12, SB, 1, RINDE)
        b.rechteck(SX - 1, 10, SB + 2, 1, SCHNEE)
        b.rechteck(SX + SB, 11, 1, 3, (90, 45, 10))      # Schnittfläche


def kitz(bild, f):
    for (t0, x0, y0, art), (t1, x1, y1, _a) in zip(WEG, WEG[1:]):
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
            break
    else:
        x, y, art, p = WEG[-1][1], WEG[-1][2], "s", 0
    if art == "s":
        bild.figur(round(x), round(y), *KITZ[0], spiegeln=f >= 226)
    elif art == "l":
        bild.figur(round(x), round(y), *KITZ[(f // 3) % 2])
    elif art == "r":                                    # rutscht rückwärts vom Stamm
        bild.figur(round(x), round(y), *HAENGT[0])
    elif art in "zZ":                                   # tritt zurück, beim großen Anlauf mit Blick nach hinten
        bild.figur(round(x), round(y), *KITZ[(f // 5) % 2], spiegeln=art == "Z")
    elif art == "h":                                    # hängt bäuchlings auf dem Stamm und strampelt
        bild.figur(round(x), round(y), *HAENGT[(f // 3) % 2])
    elif art == "f":                                    # zu kurzer Sprung
        bild.figur(round(x), round(10 - 3 * p - 3 * math.sin(math.pi * p)), *SATZ)
    else:                                               # der große Satz hoch über die Mutter hinweg
        x, y = pfad(p, GROSS)
        bild.figur(round(x), round(y), *SATZ)


def extra(bild, f, leer):
    # Mutter: springt vor, dreht sich um und schaut zu
    if f < 24:
        bild.figur(12, 5, *gestalt("reh"))
    elif f < 40:
        p = (f - 24) / 16
        bild.figur(round(12 + (MX - 12) * p), round(8 - 7.6 * math.sin(math.pi * p) ** 0.5), *gestalt("reh", "springt"))
    else:
        bild.figur(MX, 5, *gestalt("reh"), spiegeln=48 <= f < 222)
    kitz(bild, f)


bilder = szene("kammer", [],
    [eff("frage", 76, 16, 32, 0), eff("stern", 140, 10, 26, 7),
     eff("ausruf", 216, 12, 40, 0), eff("herz", 226, 14, 51, 1)],
    ende=240, extra=extra, hinten=hinten)
