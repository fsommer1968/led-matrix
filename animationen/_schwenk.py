"""Kamerahilfe der zweiunddreißigsten Welle: auf einer Bühne zeichnen, die breiter als die Matrix ist, und den Blick darüber schwenken."""
from basis import Bild


class Blick(Bild):
    """Zeichnet auf ein vorhandenes Bild; dx (und dy) ist die Bühnenspalte (Zeile), die am linken (oberen) Rand steht."""

    def __init__(self, bild, dx=0, dy=0):
        self.px, self.dx, self.dy = bild.px, round(dx), round(dy)

    def setze(self, x, y, farbe):
        super().setze(int(round(x)) - self.dx, int(round(y)) - self.dy, farbe)

    def hole(self, x, y):
        return super().hole(int(round(x)) - self.dx, int(round(y)) - self.dy)


def flaeche(leer, farbe):
    """Die leere Bühne einfarbig: Anfang und Ende blenden dann über dieselbe Farbe, die Runde schließt."""
    leer.rechteck(0, 0, 64, 16, farbe)
