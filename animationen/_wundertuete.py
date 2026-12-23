"""Figuren und Kniffe der fünfzigsten Welle in hellen Farben: Figuren, die sich biegen, Lichtkreis im Dunkeln, verkleinerte und gedrehte Figuren."""
import math

from _stell import mischen


def biegen(b, x, y, zeilen, farben, winkel, links=False):
    """Figur, die sich wie ein Halm biegt: der Fuß (Mitte x, Zeile y) steht fest, die Spitze neigt sich um winkel (Bogenmaß, nach rechts positiv).
    Liefert den Ort der Spitze."""
    breit, n = max(map(len, zeilen)), len(zeilen)
    zeilen = [z.ljust(breit, ".") for z in zeilen]
    if links:
        zeilen = [z[::-1] for z in zeilen]
    x, y = round(x), round(y)
    mitte = (breit - 1) / 2
    if abs(winkel) < 0.05:
        b.figur(x - round(mitte), y - n + 1, zeilen, farben)
        return x, y - n + 1
    s, r = (1 if winkel > 0 else -1), (n - 1) / abs(winkel)     # r = Halbmesser des Bogens
    weit = int(n + mitte + 2)
    for py in range(y - weit, y + 2):
        for px in range(x - weit, x + weit + 1):
            dx, dy = r - s * (px - x), y - py
            hoch = math.atan2(dy, dx) * r               # Länge am Bogen entlang = Zeile über dem Fuß
            quer = (r - math.hypot(dx, dy)) * s
            zeile, spalte = n - 1 - round(hoch), round(mitte + quer)
            if 0 <= zeile < n and 0 <= spalte < breit and hoch > -0.6 and zeilen[zeile][spalte] != ".":
                b.setze(px, py, farben[zeilen[zeile][spalte]])
    return x + s * r * (1 - math.cos(winkel)), y - r * abs(math.sin(winkel))


def lichtkreis(b, x, y, r, dunkel=(8, 10, 44), p=0.55):
    """Alles außerhalb des Kreises um (x, y) wird dunkler; r = -1: überall dunkel, r = None: überall hell."""
    if r is None:
        return
    for py in range(16):
        for px in range(64):
            if math.hypot(px - x, py - y) > r:
                b.px[py][px] = mischen(b.px[py][px], dunkel, p)


def verkleinert(b, zeichne, x, y, p):
    """Zeichnet mit zeichne(ebene, x0, y0) eine Figur und legt sie auf den Anteil p verkleinert ab, Füße bei (x, y)."""
    from _fundus import ebene
    e = ebene()
    zeichne(e, 32, 15)
    if p > 0.97:
        for yy, z in enumerate(e.px):
            for xx, c in enumerate(z):
                b.setze(xx - 32 + round(x), yy - 15 + round(y), c)
        return
    for yy in range(round(y) - 16, round(y) + 1):
        for xx in range(round(x) - 20, round(x) + 21):
            qx, qy = round(32 + (xx - round(x)) / p), round(15 + (yy - round(y)) / p)
            if 0 <= qx < 64 and 0 <= qy < 16:
                b.setze(xx, yy, e.px[qy][qx])


def gedrehte_ebene(ziel, quelle, x, y, winkel, dx=0, dy=0):
    """Legt die Ebene quelle auf ziel, um den Punkt (x, y) gedreht (im Uhrzeigersinn) und um (dx, dy) verschoben."""
    c, s = math.cos(winkel), math.sin(winkel)
    for py in range(16):
        for px in range(64):
            u, v = px - x - dx, py - y - dy
            qx, qy = round(x + c * u + s * v), round(y - s * u + c * v)
            if 0 <= qx < 64 and 0 <= qy < 16 and quelle.px[qy][qx] is not None:
                ziel.setze(px, py, quelle.px[qy][qx])
