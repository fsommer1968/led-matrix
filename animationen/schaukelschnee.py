"""Das Kind schaukelt unter dem verschneiten Ast, und bei jedem Schwung rieselt mehr Schnee auf es herab, bis es ganz weiß ist. Da springt es aus seiner Schneehülle, und auf der Schaukel schwingt ein kleiner Schneemann allein weiter."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "schaukelschnee"
TITEL = "Der Schaukelschneemann"
MODELL = "Opus 5.5"

PX = 26                                             # Aufhängung der Schaukel am Ast
STAMM, AST, KANTE = (33, 11, 0), (49, 19, 0), (240, 245, 255)
SEIL, BRETT = (130, 130, 150), (150, 0, 20)
SCHNEE, AUGE, NASE = (240, 245, 255), (0, 0, 0), (255, 90, 0)
TAKT, START, SPRUNG = 32, 10, 146                   # Schwungdauer; Absprung genau am vorderen Umkehrpunkt
RIESELN = [START + 24 + TAKT * k for k in range(4)]  # Schnee fällt am hinteren Umkehrpunkt
KIND, KF = gestalt("schneekind", "steht")
SCHAUT, _ = gestalt("schneekind", "schaut")
PUNKTE = [(x, y) for y, z in enumerate(KIND) for x, c in enumerate(z) if c != "."]
PUNKTE = sorted(PUNKTE, key=lambda p: (p[0] * 7 + p[1] * 13) % 17 - p[1] * 2)   # von oben nach unten weiß
MANN = ["..w..", ".waw.", ".wnw.", "wwwww", "wwwww", "wwwww", ".www."]
MANN_F = {"w": SCHNEE, "a": AUGE, "n": NASE}


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(0, 0, 4, 13, STAMM)
        b.rechteck(0, 1, 46, 1, AST)
        b.rechteck(0, 0, 44, 1, KANTE)
        b.rechteck(44, 1, 3, 1, AST)
    schaukel(leer, 0, 0)                            # beim Ein- und Ausblenden hängt die leere Schaukel still


def weite(f):
    """Ausschlag der Schaukel: schwingt sich auf, nach dem Absprung schwingt sie langsam aus."""
    if f < SPRUNG:
        a = 6 * min(1, max(0, (f - START) / 40))
    else:
        a = 6 * max(0, 1 - (f - SPRUNG) / 86)
    return a * math.sin(2 * math.pi * (f - START) / TAKT)


def schaukel(b, dx, _f):
    """Seile vom Ast zum Brett; liefert die Mitte des Bretts."""
    sx, sy = PX + dx, 12 - round(dx * dx / 25)
    for s in (-4, 4):
        for i in range(1, 10):
            p = i / 10
            b.setze(round(PX + s + dx * p), round(2 + (sy - 2) * p), SEIL)
    b.rechteck(sx - 4, sy, 9, 1, BRETT)
    return sx, sy


def extra(bild, f, leer):
    dx = round(weite(f))
    sx, sy = schaukel(bild, dx, f)
    weiss = sum(1 for t in RIESELN if f >= t + 6)
    if f < SPRUNG:
        n = len(PUNKTE) * weiss // 4
        bild.figur(sx - 3, sy - 9, KIND, KF)
        for x, y in PUNKTE[:n]:
            bild.setze(sx - 3 + x, sy - 9 + y, SCHNEE)
        if weiss == 4:                              # nur die Augen schauen noch heraus
            bild.setze(sx - 2, sy - 6, AUGE)
            bild.setze(sx, sy - 6, AUGE)
    else:
        bild.figur(sx - 2, sy - 7, MANN, MANN_F)
        kind(bild, f)
    for t in RIESELN:                               # ein Schneebrocken fällt vom Ast
        u = f - t
        if 0 <= u < 6:
            x = PX + round(weite(t))
            for k in range(3):
                bild.setze(x - 1 + k, 2 + u + (k % 2), SCHNEE)


def kind(bild, f):
    """Das Kind springt aus der Hülle nach rechts und schaut sich dann den Schneemann an."""
    u = f - SPRUNG
    if u < 18:
        p = u / 18
        x = round(PX + 6 + (48 - PX - 6) * p)
        y = round(2 + 2 * p - 2 * math.sin(math.pi * p))
        bild.figur(x - 3, y, KIND, KF)
        return
    bild.figur(45, 4, SCHAUT if (f // 24) % 3 else KIND, KF, spiegeln=True)
    if u < 26:                                      # Schnee stiebt bei der Landung
        r = 2 + (u - 18) // 2
        for s in (-1, 1):
            bild.setze(48 + s * r, 12 - (u - 18) // 3, SCHNEE)


bilder = szene("kammer", [],
    [eff("ausruf", SPRUNG + 28, 18, 52, 0),
     eff("herz", SPRUNG + 56, 30, 54, 0)],
    ende=240, hinten=hinten, extra=extra)
