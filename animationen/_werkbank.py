"""Kniffe und Figuren der neununddreißigsten Welle: gekippte Figuren, Seile, Ostereier und ein Wichtel im Sitzen."""
import math

from _form import mal

WICHTELSITZT = ["...rr.", "..rrr.", ".rrrr.", ".hkhk.", ".wwww.", "gghhgg", ".ggddd"]
WSF = {"r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40), "w": (255, 255, 255), "g": (50, 190, 90), "d": (150, 96, 70)}


def gekippt(b, x0, y, zeilen, farben, angel, neigung):
    """Figur ab Spalte x0, unterste Zeile y, spaltenweise geschert: links von der Spalte angel geht es mit der Neigung nach oben."""
    hoch = len(zeilen)
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c != ".":
                b.setze(round(x0) + dx, y - hoch + 1 + dy - max(0, round((angel - dx) * neigung)), farben[c])


def gedreht(b, x, y, zeilen, farben, winkel, links=False):
    """Figur um ihre Mitte bei (x, y) gedreht (Winkel im Bogenmaß, im Uhrzeigersinn), ohne Löcher."""
    hoch, breit = len(zeilen), max(map(len, zeilen))
    c, s = math.cos(winkel), math.sin(winkel)
    r = int(math.hypot(hoch, breit) / 2) + 2
    for py in range(round(y) - r, round(y) + r + 1):
        for px in range(round(x) - r, round(x) + r + 1):
            u, v = px - x, py - y
            qx, qy = c * u + s * v + (breit - 1) / 2, -s * u + c * v + (hoch - 1) / 2
            ix, iy = round(qx), round(qy)
            if links:
                ix = breit - 1 - ix
            if 0 <= iy < hoch and 0 <= ix < len(zeilen[iy]) and zeilen[iy][ix] != ".":
                b.setze(px, py, farben[zeilen[iy][ix]])


def ei(b, x, y, farbe, band=(255, 255, 255), gross=True):
    """Buntes Osterei mit weißem Band, 4 breit und 5 (klein: 4) hoch; Mitte bei x, unterste Zeile y."""
    mal(b, x, y, [".cc.", "cccc", "wwww", "cccc", ".cc."] if gross else [".cc.", "cccc", "wwww", ".cc."], {"c": farbe, "w": band})


def wichtelsitzt(b, x, y, f, links=False, froh=False, schreck=False):
    """Wichtel im Sitzen, 6 breit und 7 hoch."""
    z = list(WICHTELSITZT)
    if f % 54 in (9, 10, 11) or froh and (f // 9) % 2:
        z[3] = ".hhhh."
    if schreck:
        z[4] = ".wkkw."
    if froh and (f // 6) % 2:
        z[4], z[5] = "hwwwwh", ".gggg."
    mal(b, x, y, z, WSF, links)
