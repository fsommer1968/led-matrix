"""Der Weihnachtsmann findet keinen Parkplatz, zwischen den beiden Autos ist die Lücke für seinen Schlitten viel zu klein. Da klappt er ihn einfach zusammen, einmal und noch einmal und noch einmal, bis er so klein ist wie ein Taschentuch, und steckt ihn in die Tasche."""
from szene import szene
from _beiwerk import ausruf, note
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft
from _klimperkasten import SCHLITTEN, SCHLITTENF
from _raffen import gerafft
from _raritaeten import auto, falten
from _requisiten import santa

NAME = "faltschlitten"
TITEL = "Der Schlitten für die Tasche"
MODELL = "Opus 5.6"

HIMMEL = (44, 96, 190)
FB = {**SCHLITTENF, "R": (255, 120, 130), "G": (255, 226, 130), "Y": (255, 236, 170), "w": (255, 255, 255)}
S1 = ["rrrrrrrr", "rrrrrrrr", "rgrgrgrg", "rrrrrrrr", "rrrrrrrr", "yyyyyyyy"]
S2 = ["rrrrrrrr", "rgrgrgrg", "yyyyyyyy"]
S3 = ["rwrr", "rrrw", "rwrr"]                            # so klein wie ein getupftes Taschentuch
AN, STEIGT, F1, F2, F3, NIMMT, TASCHE, GEHT, ENDE = 34, 62, 80, 106, 130, 156, 176, 212, 254
X = 18                                                  # Mitte des Schlittens vor der Lücke


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    # Parkplatzschild und zwei Autos mit einer viel zu kleinen Lücke
    bild.rechteck(46, 6, 1, 8, (200, 210, 240))
    bild.rechteck(43, 0, 7, 7, (16, 40, 170))
    for dx, dy in ((0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (0, 3), (0, 4)):
        bild.setze(45 + dx, 1 + dy, (255, 255, 255))
    auto(bild, 35, 13, (90, 210, 120))
    auto(bild, 56, 13, (255, 176, 60))


def extra(bild, f, leer):
    if f < STEIGT + 1:                                  # er fährt vor, probiert und fährt wieder zurück
        x = -12 + (X + 12) * weich(f, 0, AN)
        x += 2 * weich(f, AN + 4, AN + 10) * (1 - weich(f, AN + 12, AN + 18))
        santa(bild, x - 1, 11, f)
        mal(bild, x, 13, SCHLITTEN, FB)
        if AN + 6 <= f < AN + 24:
            ausruf(bild, 27, 0, (255, 230, 70))
        return
    # der Schlitten wird gefaltet: rechte Hälfte, obere Hälfte, rechte Hälfte
    x0 = X - 8
    if f < F1:
        z = SCHLITTEN
    elif f < F2:
        z = falten(SCHLITTEN, weich(f, F1, F1 + 16)) if f < F1 + 16 else S1
    elif f < F3:
        z = falten(S1, weich(f, F2, F2 + 14), "y") if f < F2 + 14 else S2
    else:
        z = falten(S2, weich(f, F3, F3 + 12)) if f < F3 + 12 else S3
    # der Weihnachtsmann steigt ab und fasst an
    geht = f >= GEHT
    sx, sy = bogen((f - STEIGT) / 12, X - 1, 11, 5, 13, 1)
    if f < TASCHE:
        if f >= NIMMT:                                  # das Päckchen wandert in die Manteltasche
            p = weich(f, NIMMT, TASCHE)
            bild.figur(round(x0 + (6 - x0) * p), round(11 - 3 * p), S3, FB)
        else:
            bild.figur(x0, 14 - len(z), z, FB)
    froh = f >= TASCHE + 4
    y = sy - (huepft(f, 1, 10) if froh and not geht else 0)
    if geht:                                            # und spaziert davon
        sx = 5 - 14 * max(0, f - GEHT - 8) / (ENDE - GEHT - 8)
    santa(bild, sx, y, f, geht=geht and f > GEHT + 8, froh=froh, links=geht)
    if f < NIMMT and any(t <= f < t + 16 for t in (F1, F2, F3)):
        bild.rechteck(9, 9, 2, 1, (235, 60, 70))        # sein Ärmel reicht zum Schlitten
        bild.setze(10, 9, (90, 200, 110))
    if TASCHE <= f < TASCHE + 14:
        for dx, dy in ((0, 0), (3, -2), (4, 2)):
            if (f // 3 + dx) % 2:
                bild.setze(10 + dx, 8 + dy, (255, 240, 150))
    if TASCHE + 10 <= f < GEHT + 10:
        note(bild, f, 13, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
