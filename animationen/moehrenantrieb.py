"""Das Rentier döst vor dem Schlitten und will einfach nicht ziehen, so sehr der Wichtel auch hüpft und ruft. Da hält er ihm eine Möhre an der Angel vor die Nase, und schon trabt es los, bis zum Haus, wo es die Möhre endlich bekommt."""
from szene import eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "moehrenantrieb"
TITEL = "Der Möhrenantrieb"
MODELL = "Opus 5.6"

RUTE, SCHNUR, ORANGE, KRAUT, ZUEGEL = (90, 40, 10), (250, 250, 255), (255, 110, 0), (0, 160, 40), (200, 0, 10)
DACH, WAND, FENSTER, SCHNEE, TANNE = (170, 20, 10), (95, 60, 45), (255, 210, 60), (245, 250, 255), (0, 105, 45)
REN, RF = gestalt("rentier", "steht")
DOEST = [z.replace("c", "b") for z in REN]          # Augen zu
TRAB = [gestalt("rentier", "geht", k)[0] for k in range(2)]
SCHLITTEN, SF = gestalt("schlitten", "steht")
WICHTEL, WF = gestalt("wichtel", "steht")
RUFT, _ = gestalt("wichtel", "jubelt")
PAKETE = ((1, 6, (0, 90, 220)), (1, 3, (255, 190, 0)))
ANGEL, LOS, DA, FRISST, SATT = 66, 86, 184, 200, 214
SX = 6                                              # der Schlitten bleibt im Bild stehen, die Landschaft zieht vorbei
FAHRT = [(LOS, 0, 0), (LOS + 14, 8, 0), (DA - 12, 124, 0), (DA, 130, 0)]
BAEUME = (46, 74, 104, 132)
HAUS = 178                                          # linke Kante des Hauses in der Landschaft


def hinten(bild, f, leer):
    weit = round(pfad(f, FAHRT)[0])
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    for x in BAEUME:
        for k in range(6):
            bild.rechteck(x - weit - k // 2, 7 + k, 2 * (k // 2) + 1, 1, TANNE)
        bild.setze(x - weit, 7, SCHNEE)
    x = HAUS - weit
    if x < 64:
        bild.rechteck(x + 1, 6, 14, 7, WAND)
        bild.rechteck(x - 1, 5, 18, 1, DACH)
        bild.rechteck(x, 4, 16, 1, SCHNEE)
        bild.rechteck(x + 2, 3, 12, 1, SCHNEE)
        bild.rechteck(x + 3, 8, 3, 3, FENSTER)
        bild.rechteck(x + 9, 8, 3, 5, DACH)


def moehre(bild, x, y, h=4):
    bild.rechteck(x, y - 1, 3, 1, KRAUT)
    bild.rechteck(x, y, 3, min(2, h), ORANGE)
    if h > 2:
        bild.rechteck(x + 1, y + 2, 1, h - 2, ORANGE)


def extra(bild, f, leer):
    faehrt = LOS <= f < DA
    doest = f < ANGEL + 12                          # Augen zu, es rührt sich nicht
    rx = SX + 17
    hupf = 1 if faehrt and (f // 3) % 2 else 0
    # Schlitten, Pakete, Zügel
    for px, py, c in PAKETE:
        bild.rechteck(SX + px, py + 1, 3, 3, c)
    bild.linie(SX + 10, 9, rx + 7, 8, ZUEGEL)
    bild.figur(SX, 7, SCHLITTEN, SF)
    # der Wichtel steht auf dem Schlitten
    ruft = f < ANGEL - 6 and f % 24 >= 12
    wy = 1 - (1 if ruft and (f // 3) % 2 else 0)
    bild.figur(SX + 4, wy, RUFT if ruft else WICHTEL, WF)
    bild.figur(rx, 3 - hupf, TRAB[(f // 3) % 2] if faehrt else DOEST if doest else REN, RF)
    if doest and f < ANGEL + 6:
        schnarchen(bild, f, rx + 12, 4, (255, 255, 255))
    # die Angel mit der Möhre
    if f >= ANGEL and f < SATT:
        p = min(1, (f - ANGEL) / 12)
        spitze = SX + 9 + (rx + 14 - SX - 9) * p
        bild.linie(SX + 8, 5, round(spitze), round(5 - 5 * p), RUTE)
        if p == 1:
            tief = 0 if f < DA else min(1, (f - DA) // 6)
            schwingt = (1 if (f // 4) % 2 else 0) if faehrt else 0
            mx = rx + 13 + schwingt - (1 if f >= DA + 6 else 0)
            bild.linie(rx + 14, 0, mx + 1, 4 + tief, SCHNUR)
            rest = 4 if f < FRISST else 4 - (f - FRISST) // 4
            if rest > 0:
                moehre(bild, mx, 5 + tief, rest)
            if f >= FRISST:
                for k in range(3):
                    bild.setze(rx + 12 + (k * 2 + f) % 4, 8 + (k + f // 2) % 4, ORANGE)
    if f >= SATT and (f // 8) % 3:
        bild.figur(rx + 13, 3, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})


bilder = szene("kammer", [],
    [eff("ausruf", 14, 10, 20, 0), eff("ausruf", 38, 10, 20, 0)],
    ende=234, hinten=hinten, extra=extra)
