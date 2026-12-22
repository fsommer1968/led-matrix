"""Kräftige Feuerwerksblumen der einunddreißigsten Welle: acht durchgezogene, zweifarbige Strahlen, die wachsen und nach außen verglühen."""
import math

from _stell import mischen


def strahlen(bild, f, t, x, y, farben, r=6, grund=None, dauer=30, dreh=0.0):
    """Blume platzt bei Bild t um (x, y); farben = (innen, außen); grund = Farbe, in die sie verglüht."""
    u = f - t
    if not 0 <= u < dauer:
        return
    aussen = min(r, 1 + u * r / 9)
    innen = 0 if u < dauer * 0.5 else r * (u - dauer * 0.5) / (dauer * 0.5)
    hell = 1 if u < dauer * 0.7 else 0.6
    for k in range(8):
        w = k * math.pi / 4 + dreh
        for q in range(int(aussen) + 1):
            if q < innen:
                continue
            c = farben[0] if q < r * 0.6 else farben[1]
            if grund and hell < 1:
                c = mischen(grund, c, hell)
            # schräge Strahlen treffen genau die Diagonale
            d = q if k % 2 == 0 or dreh else round(q * 0.75)
            sx, sy = (math.cos(w), math.sin(w)) if dreh else (round(math.cos(w)), round(math.sin(w)))
            bild.setze(x + d * sx, y + d * sy, c)
    if u < dauer * 0.4:
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, (255, 250, 220))
