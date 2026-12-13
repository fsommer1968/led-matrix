"""Auf der Silvestertorte brennen zwei Wunderkerzen, und der Kater sitzt davor und schaut gebannt in die sprühenden Funken. Als ein Funke zu ihm herüberhüpft, tappt er vorsichtig mit der Pfote danach, und als die Kerzen verglühen, ist er ganz verzaubert."""
from szene import P, R, eff, fig, szene

NAME = "kuchen_wunderkerze"
TITEL = "Wunderkerzen auf der Torte"
MODELL = "Opus 5.5"

TISCH, BEIN = (110, 50, 10), (60, 26, 4)
TEIG, CREME, KIRSCHE = (150, 60, 90), (240, 230, 235), (230, 0, 30)
STAB, GLUT = (110, 110, 120), (255, 255, 200)
FUNKEN = ((255, 240, 120), (255, 255, 255), (255, 170, 30))
KERZEN = (31, 37)
AN, AUS = 20, 190


def hinten(bild, f, leer):
    pass


def extra(bild, f, leer):
    bild.rechteck(24, 10, 22, 1, TISCH)                 # Tisch und Torte
    bild.rechteck(26, 11, 1, 2, BEIN)
    bild.rechteck(43, 11, 1, 2, BEIN)
    bild.rechteck(28, 7, 13, 3, TEIG)
    bild.rechteck(28, 7, 13, 1, CREME)
    bild.rechteck(28, 8, 13, 1, CREME)
    for x in (29, 34, 39):
        bild.setze(x, 6, KIRSCHE)
    if f >= AUS:
        laenge = 1
    else:
        laenge = 5 - round(3 * max(0, f - AN) / (AUS - AN))
    for i, x in enumerate(KERZEN):
        bild.rechteck(x, 7 - laenge, 1, laenge, STAB)
        if AN <= f < AUS:
            spitze = 7 - laenge
            bild.setze(x, spitze, GLUT)
            for k in range(7):                          # sprühende Funken
                u = (f + k * 3 + i * 5) % 9
                dx = ((k * 5 + i) % 7 - 3) * u / 4
                bild.setze(x + dx, spitze - u * 0.6 + 0.08 * u * u, FUNKEN[(k + f // 3) % 3])
    if 96 <= f < 112:                                   # ein Funke hüpft zum Kater
        p = (f - 96) / 16
        bild.setze(31 - 7 * p, 2 + 9 * p - 8 * p * (1 - p), FUNKEN[0])


bilder = szene("kammer", [
    fig("kater", P(0, -6, **R), P(30, 19, **R), P(32, 19, haltung="sitzt", **R), P(108, 19, haltung="sitzt", **R),
        P(110, 19, haltung="tatze", **R), P(128, 19, haltung="tatze", **R), P(130, 19, haltung="sitzt", **R), P(240, 19, haltung="sitzt", **R))],
    [eff("stern", 44, 14, 21, 3), eff("ausruf", 112, 14, 21, 1), eff("rauch", AUS, 30, 31, 3), eff("rauch", AUS + 4, 30, 37, 3),
     eff("herz", 200, 34, 21, 3)],
    ende=240, hinten=hinten, extra=extra)
