"""Der Kater schleicht sich an die Maus heran, da findet sie im Schnee eine große Lupe und hält sie vor sich, und auf einmal schaut ihn ein riesiges Mausgesicht mit gewaltigen Zähnen an, er nimmt Reißaus. Dann hält sie die Lupe vor ihren winzigen Käse, und der ist nun so groß wie sie selbst."""
from basis import Bild
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _requisiten import KAESEF
from _truhe import kater

NAME = "lupenmaus"
TITEL = "Die Maus hinter der Lupe"
MODELL = "Opus 5.6"

HIMMEL = (50, 104, 206)
GLAS, RING, GRIFF = (196, 232, 255), (255, 206, 70), (190, 100, 60)
GESICHT = ["aaa.....aaa", "aAAb...bAAa", "aAbbbbbbbAa", ".bbbbbbbbb.", ".bwkbbbwkb.", ".bkkbbbkkb.", ".bbbaaabbb.", ".rrrrrrrrr.", ".rwwrwwrwr.", "..wwrwwrw..", "...rrrrr..."]
GF = {"a": (255, 120, 160), "A": (255, 180, 200), "b": (185, 188, 210), "k": (20, 14, 36), "w": (255, 255, 255), "r": (150, 20, 50)}
KAESE = [".......yy.", ".....yyyyy", "...yyyyoyy", ".yyooyyyyy", "yyyooyyyyy", "yyyyyyyooy", "yyoyyyyooy", "yyyyyyyyyy"]
SX = 49                                                 # Platz der Maus
SCHLEICHT, FINDET, HOCH, ERSCHRICKT, FLIEHT, WEG, SCHIEBT, DRUEBER, STAUNT, ENDE = 14, 42, 58, 72, 94, 122, 140, 178, 184, 254
KX = 24                                                 # hier liegt der winzige Käse


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


class Glas(Bild):
    """Zeichnet nur innerhalb der runden Linse."""

    def __init__(self, bild, x, y):
        self.px, self.x, self.y = bild.px, x, y

    def setze(self, x, y, farbe):
        if (round(x) - self.x) ** 2 + (round(y) - self.y) ** 2 <= 38:
            super().setze(x, y, farbe)


def lupe(b, x, y, inhalt):
    """Lupe mit der Glasmitte bei (x, y), Halbmesser 7; der Griff zeigt schräg nach rechts unten."""
    scheibe(b, x, y, 7, RING)
    scheibe(b, x, y, 6, GLAS)
    inhalt(Glas(b, x, y))
    for k in range(2, 5):
        b.rechteck(x + 3 + k, y + 3 + k, 2, 1, GRIFF)


def extra(bild, f, leer):
    # der Kater
    if f < ERSCHRICKT:
        x = 9 + 12 * weich(f, SCHLEICHT, FINDET + 10)
        y = 13 + (0 if (f // 8) % 2 else 0)
        kater(bild, x, y, f, geht=SCHLEICHT < f < FINDET + 10, maul="zunge" if (f // 10) % 2 else "zu", nickt=1)
    elif f < FLIEHT:
        kater(bild, 21 - (f // 2) % 2, 13 - (huepft(f - ERSCHRICKT, 3, 10) if f < ERSCHRICKT + 10 else 0), f, augen="weit", maul="auf")
        ausruf(bild, 12, 1)
        ausruf(bild, 15, 1)
    elif f < WEG:
        x = 21 - 40 * ((f - FLIEHT) / (WEG - FLIEHT)) ** 1.2
        kater(bild, x, 13, f, links=True, geht=True, augen="weit")
        for k in range(3):
            bild.setze(x + 9 + 3 * k, 13 - (f + k) % 3, (240, 246, 255))
    # der winzige Käse, die Lupe und die Maus
    if f >= WEG:
        mal(bild, KX, 13, ["..y", "yoy", "yyy"], KAESEF)
    if f < SCHIEBT:
        if f < FINDET:                                  # die Lupe steckt noch im Schnee
            bild.rechteck(41, 12, 5, 2, RING)
            bild.rechteck(42, 13, 3, 1, GLAS)
        links = SCHLEICHT + 14 <= f
        maus(bild, SX + (2 if f < HOCH else 9), 13 - (huepft(f, 2, 8) if FLIEHT + 10 < f < WEG + 8 else 0), f, links=links)
        if FINDET <= f:
            y = round(18 - 11 * weich(f, FINDET, HOCH))

            def drin(_b):
                if HOCH + 6 <= f < WEG + 4:
                    zu = GESICHT[:7] + [".bbkkkkkbb.", ".bbwwwwwbb.", "..bwwwwwb..", "...bbbbb..."]
                    mal(bild, SX - 4 + 0.5, 12, GESICHT if (f // 6) % 2 or f < HOCH + 12 else zu, GF)
            lupe(bild, SX - 4, y, drin)
        if SCHLEICHT + 16 <= f < FINDET:
            ausruf(bild, SX + 1, 3)
        if WEG + 6 <= f < SCHIEBT:
            ausruf(bild, 32, 5)
    else:                                               # nun schiebt sie die Lupe vor den Käse
        lx = round(45 - (45 - KX) * weich(f, SCHIEBT, DRUEBER))

        def kaese(b):
            mal(b, lx + (KX - lx) * 2.2 + 0.5, 11, KAESE, KAESEF)
        lupe(bild, lx, 7, kaese)
        maus(bild, lx + 13, 13 - (huepft(f, 2, 7) if f > STAUNT else (f // 4) % 2 if f < DRUEBER else 0), f, links=True)
        if f >= STAUNT + 6:
            herzen(bild, f, STAUNT + 6, ((47, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
