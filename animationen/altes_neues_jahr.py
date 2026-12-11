"""Das alte Jahr kommt müde angeschlichen und übergibt den Staffelstab. Ein Baby nimmt ihn und saust mit dem neuen Jahr davon."""
from basis import GELB, GOLD, NEUES_JAHR, klein_text
from szene import L, P, R, blume, eff, fig, szene, zwischen

NAME = "altes_neues_jahr"
TITEL = "Altes Jahr, neues Jahr"
MODELL = "Opus 5.5"

GIBT = 124
BABY = [["..hh...", ".hhhh..", ".hahah.", "..hhhh.", "h.yww.h", ".hwyww.", "..hh.h."],
        ["..hh...", ".hhhh..", ".hahah.", "..hhhh.", ".hywwh.", "..wyww.", ".h..hh."]]
FB = {"h": (255, 185, 140), "a": (40, 20, 10), "w": (235, 240, 255), "y": (255, 60, 60)}


def stab(bild, x, y):
    bild.rechteck(x, y, 5, 1, GOLD)
    bild.setze(x, y, (255, 60, 0))
    bild.setze(x + 4, y, (255, 60, 0))


def extra(bild, f, leer):
    if f < GIBT:
        klein_text(bild, 2, 0, str(NEUES_JAHR - 1), (110, 120, 190))
    elif f >= GIBT + 8 and (f > GIBT + 40 or f // 5 % 2):
        klein_text(bild, 47, 0, str(NEUES_JAHR), GELB)
    if f < 176:                                 # das Baby kommt, hüpft und läuft los
        x = round(zwischen(f, 30, 96, 68, 34))
    else:
        x = round(zwischen(f, 176, 232, 34, 72))
    laeuft = 30 < f < 96 or f >= 176
    hopp = f // 6 % 2 * 2 if GIBT + 10 < f < 176 else 0
    bild.figur(x, 7 - hopp, BABY[f // 4 % 2 if laeuft else 0], FB, spiegeln=f < 176)
    if f < GIBT:                                # der Stab: erst beim alten Mann, dann beim Baby
        ax = round(zwischen(f, 4, 92, -8, 22))
        stab(bild, ax + 2, 8)
    elif f < GIBT + 12:
        stab(bild, round(zwischen(f, GIBT, GIBT + 12, 24, 29)), 8)
    else:
        stab(bild, x - 3 if f < 176 else x + 5, 8 - hopp)
    if f < 92 or f > 190:                       # der Gehstock
        ax = round(zwischen(f, 4, 92, -8, 22)) if f < 92 else round(zwischen(f, 190, 244, 22, -8))
    blume(bild, f, GIBT + 14, 12, 6, (255, 80, 80))
    blume(bild, f, GIBT + 30, 33, 3, (80, 200, 255), 4)
    blume(bild, f, GIBT + 46, 12, 5, (120, 255, 80))
    blume(bild, f, GIBT + 62, 40, 4, (255, 200, 60), 4)
    blume(bild, f, GIBT + 78, 22, 4, (255, 90, 255), 4)
    blume(bild, f, GIBT + 94, 38, 5, (80, 255, 200))


bilder = szene("schneefeld", [
    fig("opa", P(4, -8, **R), P(92, 22, **R), P(GIBT + 10, 22, **R), P(178, 22, bewegung="huepfen", **R), P(190, 22, **L), P(246, -8, **L))],
    [eff("herz", GIBT + 16, 20, 23, 0)], ende=250, extra=extra)
