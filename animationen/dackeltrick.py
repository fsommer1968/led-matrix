"""Die Maus im Zauberhut lässt den langen Dackel in eine Kiste steigen, schwingt den Stab, und die Kiste rollt in zwei Hälften auseinander, vorne bellt der Kopf, und hinten läuft das Hinterteil ganz allein davon. Erschrocken zaubert sie noch einmal, da springen auf einmal zwei kleine Dackel heraus und wedeln."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _schelme import buehne
from _truhe import Ausschnitt
from _zutaten import puff

NAME = "dackeltrick"
TITEL = "Der geteilte Dackel"
MODELL = "Opus 5.6"

WAND = (34, 48, 140)
KOPF = [".dddd..", "dnnkn..", "dnnnnnk", "dnnnnnn", ".nnnn.."]                 # schaut nach rechts
HINTEN = ["n........", ".n.......", ".nnnnnnnn", ".nnnnnnnn", ".nnnnnnnn", ".nn...nn.", ".nn...nn."]
KLEIN = ["n.....ddd..", ".n...dnkn..", ".nnnndnnnnk", ".nnnnnnnn..", ".nn...nn...", ".nn...nn..."]
DF = {"n": (222, 130, 66), "d": (150, 74, 50), "k": (20, 12, 34)}
KISTE, KISTE_H, STERN = (220, 50, 90), (255, 130, 160), (255, 220, 80)
GANZ = ["n................ddd..", ".n..............dnkn..", ".nnnnnnnnnnnnnnndnnnnk", ".nnnnnnnnnnnnnnnnnnn..", ".nnnnnnnnnnnnnnnnn....", ".nn...........nn......", ".nn...........nn......"]
MX = 9
KOMMT, DRIN, ZAUBER1, TEILT, GETEILT, LAEUFT, WEG, ZAUBER2, PUFF_, ENDE = 12, 48, 66, 78, 98, 112, 146, 162, 176, 254


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def zauberer(b, x, y, f, schwingt=False):
    maus(b, x, y, f, links=False)
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 5, 7, 1, (120, 60, 210))      # der Zauberhut
    b.rechteck(x - 3, y - 6, 5, 1, (120, 60, 210))
    b.rechteck(x - 2, y - 8, 3, 2, (150, 90, 240))
    b.setze(x - 1, y - 9, (150, 90, 240))
    b.setze(x - 1, y - 7, STERN)
    h = (f // 3) % 3 if schwingt else 0
    b.linie(x + 3, y - 1, x + 6, y - 3 - h, (240, 240, 255))
    b.setze(x + 6, y - 3 - h, STERN)


def haelfte(b, x, breit):
    """Eine halbe Kiste auf Rollen, linke Kante x."""
    x = round(x)
    b.rechteck(x, 5, breit, 7, KISTE)
    b.rechteck(x, 5, breit, 1, KISTE_H)
    b.setze(x + breit // 2, 8, STERN)
    b.setze(x + breit // 2 - 1, 8, STERN)
    b.setze(x + breit // 2 + 1, 8, STERN)
    b.setze(x + breit // 2, 7, STERN)
    b.setze(x + breit // 2, 9, STERN)
    for q in (1, breit - 2):
        b.setze(x + q, 12, (30, 20, 50))


def extra(bild, f, leer):
    # die Kiste (zwei Hälften, anfangs zusammen von 26 bis 45)
    p = weich(f, TEILT, GETEILT) if f < PUFF_ else 0
    lx, rx = 26, 36 + 9 * p
    if f < PUFF_ + 4:
        if KOMMT <= f < DRIN:                           # der Dackel spaziert von rechts hinein
            x = 76 - 41 * (f - KOMMT) / (DRIN - KOMMT)
            z = GANZ[:-1] + ["..nn...........n......"] if (f // 4) % 2 else GANZ
            mal(bild, x, 12, z, DF, True)
        drin = f >= DRIN
        if drin:                                        # links schaut der Kopf heraus, rechts das Hinterteil
            heraus = min(1, (f - DRIN) / 6)
            bellt = f >= GETEILT and (f // 6) % 2
            mal(bild, lx + 3.5 - 7 * heraus + 0.5, 11 - (1 if bellt else 0), KOPF, DF, True)
            if bellt and f < ZAUBER2:
                for q in range(2):
                    bild.setze(17, 4 + 3 * q, STERN)
            if f < LAEUFT:
                s = (f // 5) % 2
                hx = round(rx) + 7 + round(3 * heraus)
                bild.rechteck(hx, 8, 3, 3, DF["n"])
                bild.rechteck(hx, 11, 2, 2, DF["n"])
                bild.rechteck(hx + 3, 6 - s, 1, 3, DF["n"])
        haelfte(bild, lx, 10)
        haelfte(bild, rx, 10)
    # das Hinterteil macht sich selbstständig
    if LAEUFT <= f < WEG:
        x = 57 + 0.45 * (f - LAEUFT)
        z = HINTEN[:-1] + ["nn.....nn"] if (f // 4) % 2 else HINTEN
        mal(Ausschnitt(bild, round(rx) + 10, 0, 59, 15), x, 12, z, DF)
    # die Maus
    if f < PUFF_:
        schreck = LAEUFT + 2 <= f < LAEUFT + 20
        zauberer(bild, MX, 12 - (huepft(f, 2, 7) if schreck else 0), f, ZAUBER1 <= f < TEILT or ZAUBER2 <= f)
        if LAEUFT <= f < LAEUFT + 34:
            ausruf(bild, 15, 1)
    else:
        zauberer(bild, MX, 12 - (huepft(f, 2, 8) if f > PUFF_ + 20 else 0), f)
    if ZAUBER1 <= f < TEILT + 6 or ZAUBER2 <= f < PUFF_:
        funkeln(bild, f, 35, 5, (255, 245, 170), 5)
    # Puff, und es sind zwei
    puff(bild, 36, 7, f - PUFF_, 14, (235, 230, 255), 9)
    if f >= PUFF_ + 6:
        for k, x in enumerate((28, 49)):
            y = 12 - huepft(f + 5 * k, 2, 9)
            z = list(KLEIN)
            if (f // 4 + k) % 2:                        # sie wedeln
                z[0], z[1] = ".n" + z[0][2:], ".n" + z[1][2:]
            mal(bild, x, y, z, DF, k == 1)
        if f > PUFF_ + 20:
            herzen(bild, f, PUFF_ + 20, ((38, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
