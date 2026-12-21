"""Opa und das Kind tragen den Tannenbaum nach Hause, und der Hund läuft hinterher und hält stolz die Baumspitze im Maul. Dann stellen sie den Baum auf, und der Hund setzt sich zufrieden davor."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "baumtraeger"
TITEL = "Der Baum kommt heim"
MODELL = "Opus 5.5"

NADEL, NADEL_H, STAMM = (0, 110, 25), (0, 170, 40), (49, 19, 0)
OPA, OF = gestalt("opa", "steht")
OGEHT = [gestalt("opa", "geht", k)[0] for k in range(2)]
KIND, KF = gestalt("kind_rot", "steht")
KGEHT = [gestalt("kind_rot", "geht", k)[0] for k in range(2)]
JUBEL, _ = gestalt("kind_rot", "jubelt")
HUND, HF = gestalt("hund", "steht")
HGEHT = [gestalt("hund", "geht", k)[0] for k in range(2)]
HSITZT, _ = gestalt("hund", "sitzt")
BAUM, BF = gestalt("tannenbaum")
LANG = 22                                           # liegender Baum: Spitze links, Stamm rechts
AN, STELLT = 130, 150                               # angekommen, aufgestellt


def liegend(bild, x, y):
    """Der liegende Baum, x = Spitze, y = Mittelzeile."""
    for c in range(LANG):
        if c >= LANG - 3:
            bild.setze(x + c, y, STAMM)
            continue
        h = min(3, c * 4 // (LANG - 3))             # spitz zulaufend
        bild.rechteck(x + c, y - h, 1, 2 * h + 1, NADEL)
        if c % 4 == 3:                              # Zweigspitzen stehen schräg nach hinten ab
            bild.setze(x + c, y - h, NADEL_H)
            bild.setze(x + c, y + h, NADEL_H)
            bild.setze(x + c + 1, y - h - 1, NADEL_H)
            bild.setze(x + c + 1, y + h + 1, NADEL_H)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    if f < STELLT:
        spitze = round(-28 + 40 * min(f, AN) / AN)   # die Gruppe zieht von links herein
        laeuft = f < AN
        k = (f // 5) % 2
        liegend(bild, spitze, 8)
        bild.figur(spitze - 12, 7, HGEHT[k] if laeuft else HUND, HF)
        bild.figur(spitze + 8, 5, KGEHT[k] if laeuft else KIND, KF)
        bild.figur(spitze + LANG, 3, OGEHT[1 - k] if laeuft else OPA, OF)
    else:                                           # aufgestellt: Baum in der Mitte, alle drumherum
        bild.figur(27, 1, BAUM, BF)
        bild.figur(50, 3, OPA, OF, spiegeln=True)
        bild.figur(18, 5, JUBEL if (f // 6) % 2 else KIND, KF)
        bild.figur(38, 5, HSITZT, HF)


bilder = szene("kammer", [],
    [eff("ausruf", AN + 4, 14, 26, 0), eff("herz", STELLT + 14, 40, 38, 1), eff("stern", STELLT, 14, 32, 1)],
    ende=240, hinten=hinten, extra=extra)
