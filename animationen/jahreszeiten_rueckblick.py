"""Am letzten Abend des Jahres schauen Opa und das Kind aus dem Fenster. Draußen ziehen die Jahreszeiten noch einmal vorbei: Blüten, Sommersonne, buntes Laub und zuletzt der Schnee."""
from szene import P, R, L, eff, fig, szene

NAME = "jahreszeiten_rueckblick"
TITEL = "Das Jahr im Fenster"
MODELL = "Opus 5.5"

X0, Y0, B, H = 18, 1, 28, 10
RAHMEN = (150, 100, 55)
DAUER = 55
ZEITEN = [((150, 210, 250), (90, 180, 70), (255, 170, 200)),     # Frühling
          ((90, 170, 250), (60, 160, 50), (60, 140, 40)),        # Sommer
          ((170, 160, 150), (140, 120, 60), (230, 120, 30)),     # Herbst
          ((40, 50, 90), (235, 240, 255), (235, 240, 255))]      # Winter


def szene_im_fenster(bild, f, i, dx):
    himmel, boden, laub = ZEITEN[i]
    for x in range(B):
        bild.rechteck(X0 + x, Y0, 1, H - 3, himmel)
        bild.rechteck(X0 + x, Y0 + H - 3, 1, 3, boden)
    bx = X0 + 9
    bild.rechteck(bx, Y0 + 4, 1, 3, (100, 60, 30))     # Baum
    if i != 3:
        bild.rechteck(bx - 3, Y0 + 1, 7, 3, laub)
    if i == 0:
        for k in range(4):
            bild.setze(bx - 3 + (k * 2 + f // 6) % 7, Y0 + 1 + k % 3, (255, 255, 255))
    if i == 1:
        bild.rechteck(X0 + 21, Y0 + 1, 3, 3, (255, 220, 40))
    if i == 2:
        for k in range(5):
            bild.setze(X0 + 4 + (k * 5 + f // 4) % 18, Y0 + (f // 2 + k * 3) % 7, ((230, 120, 30), (200, 60, 20))[k % 2])
    if i == 3:
        for k in range(10):
            bild.setze(X0 + (k * 7 + f // 5) % B, Y0 + (f // 3 + k * 4) % (H - 3), (235, 240, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(X0 - 1, Y0 - 1, B + 2, H + 2, RAHMEN)
    i = min(3, f // DAUER)
    szene_im_fenster(bild, f, i, 0)
    for b in (bild,):
        b.rechteck(X0 + B // 2, Y0, 1, H, RAHMEN)


bilder = szene("stube", [
    fig("opa", P(0, 10, **R), P(240, 10, **R)),
    fig("kind_gelb", P(0, 54, **L), P(3 * DAUER + 10, 54, **L), P(3 * DAUER + 12, 54, haltung="jubelt", **L), P(240, 54, haltung="jubelt", **L))],
    [eff("herz", 30, 25, 10, 0), eff("note", 90, 30, 54, 0), eff("stern", 3 * DAUER + 5, 15, 32, 0), eff("herz", 210, 30, 54, 0)],
    ende=240, hinten=hinten)
