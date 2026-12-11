"""Der Eichelhäher versteckt seine Eicheln im Schnee. Hinter seinem Rücken gräbt das Eichhörnchen jede wieder aus."""
from basis import WEISS
from szene import eff, gestalt, szene, zwischen

NAME = "eichelhaeher"
TITEL = "Der Eichelhäher"
MODELL = "Opus 5.5"

HAEHER = ["..rr....", ".rrkoo..", ".rrr....", "wbbrrr..", "wkbbrr..", ".bkrr...", "kk.o.o.."]
PICKT = ["........", "........", "..rr....", "wbbrrr..", "wkbbrrk.", ".bkrr.oo", "kk.o.o.."]
FARBEN = {"r": (215, 130, 110), "k": (15, 15, 25), "o": (255, 190, 80), "w": WEISS, "b": (0, 140, 255)}
ORTE = [16, 31, 46]
VERSTECKT = [40, 84, 128]
DREHT = 168


def eichel(bild, x, y):
    bild.rechteck(x, y, 3, 1, (110, 60, 20))
    bild.rechteck(x, y + 1, 3, 1, (255, 170, 50))
    bild.setze(x + 1, y + 2, (255, 170, 50))


def extra(bild, f, leer):
    # Häufchen im Schnee
    for n, (ox, t) in enumerate(zip(ORTE, VERSTECKT)):
        grab = t + 40
        if t + 6 <= f < grab:
            bild.rechteck(ox - 1, 13, 4, 1, WEISS)
            bild.rechteck(ox, 12, 2, 1, WEISS)
        elif f >= grab:
            bild.rechteck(ox - 1, 13, 4, 1, (60, 75, 130))
    # der Häher
    if f < DREHT:
        x, pickt = -10, False
        for n, (ox, t) in enumerate(zip(ORTE, VERSTECKT)):
            von = -10 if n == 0 else ORTE[n - 1] - 5
            start = 8 if n == 0 else VERSTECKT[n - 1] + 16
            if f >= start:
                x = zwischen(f, start, t - 4, von, ox - 5)
                pickt = t <= f < t + 12 and f // 3 % 2 == 0
                traegt = f < t + 6
        hopp = 1 if f // 4 % 2 and x != round(x) else 0
        bild.figur(round(x), 7 - hopp, PICKT if pickt else HAEHER, FARBEN)
        if f >= 8 and traegt:
            eichel(bild, round(x) + 6, (9 if pickt else 8) - hopp)
    else:
        bild.figur(41, 7, HAEHER, FARBEN, spiegeln=True)
    # das Eichhörnchen hinterdrein
    z, farben = gestalt("eichhoernchen")
    ex = -16
    for n, (ox, t) in enumerate(zip(ORTE, VERSTECKT)):
        von = -16 if n == 0 else ORTE[n - 1] - 14
        start = t + 14 if n == 0 else VERSTECKT[n - 1] + 44
        if f >= start:
            ex = zwischen(f, start, t + 34, von, ox - 14)
    if f >= 216:
        ex = zwischen(f, 216, 240, ORTE[-1] - 14, -20)
    laeuft = ex != round(ex)
    hopp = 1 if laeuft and f // 4 % 2 else 0
    if ex > -15:
        bild.figur(round(ex), 14 - len(z) - hopp, z, farben, spiegeln=f >= 216)
        n = sum(f >= t + 40 for t in VERSTECKT)  # die Beute türmt sich auf dem Kopf
        for k in range(n):
            eichel(bild, round(ex) + (8 if f < 216 else 2), 14 - len(z) - hopp - 3 * k)


bilder = szene("schneefeld", [], [eff("ausruf", 176, 16, 44, 0), eff("frage", 196, 20, 44, 0), eff("herz", 222, 20, 20, 0), eff("ausruf", 226, 20, 46, 0)], ende=250, extra=extra)
