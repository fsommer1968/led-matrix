"""Am Silvestertag findet ein Kind einen glänzenden Glückspfennig im Schnee und hält ihn stolz hoch, da schnappt ihn ein Rabe und fliegt damit auf einen Zaunpfosten. Das Kind schaut bittend hinauf, der Rabe krächzt vor Freude los, und dabei fällt ihm der Pfennig genau zurück in die Hände."""
from szene import P, R, eff, fig, szene
from _pfad import pfad
from _winterbild import winterhimmel

NAME = "glueckspfennig"
TITEL = "Der Glückspfennig"
MODELL = "Opus 5.5"

GOLD, GLANZ = (255, 190, 0), (255, 255, 200)
RABE = {"k": (10, 10, 18), "w": (70, 70, 95), "b": (255, 170, 0), "l": (255, 170, 0)}
FLUG = (["..ww...", "...ww..", "bkkkkk.", "..kkkkk"], ["bkkkkk.", "..kkkkk", "...ww..", "..ww..."])
SITZT = (["..k....", ".kkk...", "bkkkkk.", "..kkkkk", "..l.l.."], ["..k....", "bkkk...", ".kkkkk.", "..kkkkk", "..l.l.."])
GRIFF, SCHNAPP, SITZ, RUF = 42, 104, 128, 164
POSTEN = 52
KIND = ((0, -5, None), (36, 22, None), (GRIFF + 4, 22, "jubelt"), (SCHNAPP, 22, None), (112, 22, None),
        (150, 45, None), (RUF + 7, 45, "jubelt"), (240, 45, "jubelt"))


def kind_x(f):
    return pfad(f, [(t, x, 0) for t, x, _ in KIND])[0]


def hand(f, jubel):
    links = round(kind_x(f) - 3.5)
    return (links + 6, 7) if jubel else (links + 5, 11)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(POSTEN, 5, 2, 8, (60, 26, 4))        # Zaunpfosten mit Schneehaube
        b.rechteck(POSTEN, 5, 2, 1, (240, 245, 255))


def extra(bild, f, leer):
    muenze = None
    if f < GRIFF:                                       # der Pfennig liegt im Schnee
        muenze = (27, 12)
    elif f < SCHNAPP:                                   # das Kind hält ihn hoch
        muenze = hand(f, f >= GRIFF + 4)
    if 82 <= f < SCHNAPP:                               # der Rabe stößt herab
        hx, hy = hand(SCHNAPP, True)
        rx, ry = pfad(f, [(82, 66, 0), (SCHNAPP, hx, hy - 2)])
        bild.figur(round(rx), round(ry), FLUG[f // 3 % 2], RABE)
    elif SCHNAPP <= f < SITZ:                           # und fliegt mit ihm auf den Pfosten
        hx, hy = hand(SCHNAPP, True)
        rx, ry = pfad(f, [(SCHNAPP, hx - 6, hy - 2), (SCHNAPP + 12, 36, -1), (SITZ, POSTEN - 3, 0)])
        rx, ry = round(rx), round(ry)
        bild.figur(rx, ry, FLUG[f // 3 % 2], RABE, spiegeln=True)
        muenze = (rx + 5, ry + (3 if f // 3 % 2 == 0 else 1))
    elif f >= SITZ:                                     # sitzt oben, bis er vor Freude krächzt
        offen = RUF <= f < RUF + 16 and f // 4 % 2
        bild.figur(POSTEN - 3, 0, SITZT[1 if offen else 0], RABE)
        if f < RUF:
            muenze = (POSTEN - 4, 3)
        elif f < RUF + 7:
            muenze = (POSTEN - 4, 3 + (f - RUF) * 4 / 7)
        else:
            muenze = hand(f, True)
    if muenze:
        x, y = round(muenze[0]), round(muenze[1])
        bild.rechteck(x, y, 2, 1, GOLD)
        if f // 5 % 3 == 0:
            bild.setze(x + 1, y - 1, GLANZ)


bilder = szene("kammer", [
    fig("kind_rot", *[P(t, x, haltung=h, **R) for t, x, h in KIND])],
    [eff("stern", 16, 22, 28, 9), eff("ausruf", SCHNAPP + 2, 16, 22, 2), eff("frage", 150, 14, 43, 2),
     eff("note", RUF, 20, 47, 0), eff("herz", RUF + 26, 34, 43, 2)],
    ende=240, hinten=hinten, extra=extra)
