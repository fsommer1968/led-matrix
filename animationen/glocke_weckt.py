"""Die drei Kinder wollten Mitternacht erleben, liegen aber schon schnarchend im Schnee, als Opa mit der Handglocke herbeistapft. Er läutet kräftig, die Kinder springen jubelnd auf, und über ihnen geht das Silvesterfeuerwerk los."""
from szene import blume, eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "glocke_weckt"
TITEL = "Opa läutet Mitternacht"
MODELL = "Opus 5.5"

KINDER = ["kind_rot", "kind_gelb", "kind_pink"]
KX = [4, 15, 26]                                    # linke Kante der Kinder
OPA = gestalt("opa")
GLOCKE, KLANG = (255, 190, 0), (255, 240, 150)
DA, LAEUTET, AUF = 84, 96, 108
OPAWEG = [(0, 68, 0), (30, 68, 0), (DA, 42, 0), (240, 42, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def schlaefer(name):
    zeilen, farben = gestalt(name, liegend=True)
    return [z.replace("a", "h") for z in zeilen[:3]], farben


def extra(bild, f, leer):
    for t, x, y, farbe, r in ((AUF + 14, 54, 4, (255, 0, 160), 3), (AUF + 30, 12, 2, (0, 200, 255), 2), (AUF + 46, 58, 3, (255, 210, 0), 3),
                              (AUF + 64, 26, 2, (0, 220, 90), 2), (AUF + 82, 52, 5, (255, 90, 0), 3), (AUF + 100, 56, 3, (0, 200, 255), 3)):
        blume(bild, f, t, x, y, farbe, r)
    for i, (name, x) in enumerate(zip(KINDER, KX)):
        auf = AUF + i * 4
        if f < auf:
            bild.figur(x, 11, *schlaefer(name))
            if f < LAEUTET:
                schnarchen(bild, f + i * 14, x + 5, 6)
        else:
            u = f - auf
            y = 6 - (3 if u < 8 else 0)             # Satz in die Höhe
            if u >= 20 and (u // 10) % 2:
                y -= 1
            haltung = "jubelt" if u < 8 or (u // 10) % 2 else "steht"
            bild.figur(x, y, *gestalt(name, haltung))
    # Opa stapft heran und läutet die Glocke in der ausgestreckten Hand
    ox = round(pfad(f, OPAWEG)[0])
    bild.figur(ox, 4, *OPA, spiegeln=True)
    laeutet = LAEUTET <= f < AUF + 30 or (f >= AUF + 60 and (f // 30) % 2 == 0)
    schwung = (f // 3) % 2 if laeutet else 0
    gx, gy = ox - 3, 6 - (1 if laeutet else -2)
    bild.setze(ox - 1, gy, (214, 173, 143))                                      # Hand
    bild.setze(gx + 1, gy, (110, 70, 20))                                        # Griff
    bild.rechteck(gx + schwung - 1, gy + 1, 3, 2, GLOCKE)
    bild.setze(gx + schwung, gy + 3, (200, 120, 0))                              # Klöppel
    if laeutet and f % 6 < 3:                       # Klangbögen
        for dy in (-1, 0, 1, 2):
            bild.setze(gx - 3 - (1 if dy in (0, 1) else 0), gy + 1 + dy, KLANG)


bilder = szene("kammer", [],
    [eff("ausruf", AUF + 2, 14, 6, 0), eff("note", LAEUTET + 4, 20, 36, 1), eff("herz", AUF + 40, 36, 17, 0)],
    ende=240, hinten=hinten, extra=extra)
