"""Der Schneemann hält in der Silvesternacht eine Wunderkerze. Sie sprüht und sprüht und brennt immer weiter herunter – bis ihm die Möhrennase abtaut."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "schneemann_wunderkerze"
TITEL = "Die Wunderkerze des Schneemanns"
MODELL = "Opus 5.5"

AN, UNTEN, NASE = 40, 150, 175
MANN = gestalt("schneemann")
OBEN = 1


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        zeilen, farben = MANN
        b.figur(20, 2, zeilen, farben, False)
        b.linie(29, 9, 33, 7, (110, 70, 30))            # Arm


def extra(bild, f, leer):
    spitze = OBEN if f < AN else min(6, OBEN + (f - AN) * 5 // (UNTEN - AN))
    if f < UNTEN:
        bild.rechteck(34, spitze, 1, 7 - spitze, (150, 150, 160))
        if f >= AN:
            for k in range(6):
                if (f // 2 + k) % 3:
                    bild.setze(34 + (k * 5 + f) % 7 - 3, spitze + (k * 3 + f // 2) % 5 - 2, ((255, 230, 120), (255, 255, 255))[k % 2])
    tau = max(0, min(4, (f - UNTEN) // 6)) if f >= UNTEN else 0
    if tau < 4:                                         # Möhrennase, taut
        bild.rechteck(28, 6, 4 - tau, 1, (255, 130, 0))
    if UNTEN <= f < NASE + 30:
        for k in range(2):
            bild.setze(28 + k, 7 + (f + k * 4) // 3 % 6, (120, 180, 255))


bilder = szene("kammer", [
    fig("kind_pink", P(AN - 30, 70, **L), P(AN, 48, **L), P(UNTEN, 48, **L), P(NASE, 48, haltung="jubelt", **L), P(240, 48, haltung="jubelt", **L))],
    [eff("ausruf", UNTEN + 5, 20, 25, 0), eff("frage", NASE + 10, 40, 25, 0)],
    ende=240, hinten=hinten, extra=extra)
