"""Eine kleine Maus schleicht in der dunklen Stube zur brennenden Adventskerze und wärmt sich die Pfoten. Der Kater daneben schnarcht scheinbar, linst aber heimlich herüber und rückt am Ende einfach mit ans warme Licht."""
from szene import P, R, L, eff, fig, flamme, gestalt, schnarchen, szene

NAME = "adventskerze_maus"
TITEL = "Warme Pfoten"
MODELL = "Opus 5.5"

KX, KATER_X, AUF = 30, 45, 170
AUGE = (140, 255, 40)


def hinten(bild, f, leer):
    flamme(bild, f, KX - 1, 5)
    if f % 20 < 14:                                     # sanfter Lichtschein
        for x, y in ((KX - 3, 3), (KX + 2, 3), (KX - 1, 1)):
            bild.setze(x, y, (90, 50, 0))
    if f < AUF:                                         # der Kater liegt und tut, als schliefe er
        zeilen, farben = gestalt("kater", "lauert")
        offen = f in range(100, 108) or f in range(140, 150)
        farben = dict(farben, b=AUGE if offen else farben["a"])
        bild.figur(KATER_X - 5, 9, [z[::-1] for z in zeilen], farben)
        if not offen:
            schnarchen(bild, f, KATER_X - 3, 3)


bilder = szene("kammer", [
    fig("kerze", P(0, KX, **R), P(240, KX, **R)),
    fig("maus", P(40, -8, **R), P(80, 19, **R), P(82, 21, haltung="sitzt", **R), P(240, 21, haltung="sitzt", **R)),
    fig("kater", P(AUF, KATER_X, haltung="lauert", **L), P(195, 41, haltung="lauert", **L),
        P(196, 39, haltung="sitzt", **L), P(240, 39, haltung="sitzt", **L))],
    [eff("frage", 86, 18, 21, 0), eff("herz", 112, 30, 24, 1), eff("ausruf", AUF + 4, 16, 21, 0),
     eff("herz", 205, 30, 24, 1), eff("herz", 210, 30, 40, 2)],
    ende=240, hinten=hinten)
