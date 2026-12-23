"""Der große Elefant schleicht auf Zehenspitzen durch den Laden voller gläserner Christbaumkugeln, und der Wichtel hält sich vor Angst die Augen zu, doch keine einzige Kugel fällt. Alle atmen auf, da muss die winzige Maus niesen, und es klirrt und scheppert, nur eine einzige Kugel fängt der Elefant mit dem Rüssel auf."""
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import WICHTEL, WICHTELF, wichtel
from _form import mal, strich
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _stell import platzer, zimmer, zu
from _tiere import ELEFANT, ELEFANTF

NAME = "porzellanelefant"
TITEL = "Elefant im Kugelladen"
MODELL = "Opus 5.6"

WAND = (30, 74, 116)
BRETT, BRETT_H = (222, 150, 90), (255, 200, 140)
KUGELN = ((255, 70, 90), (255, 215, 60), (100, 200, 255), (255, 130, 220), (130, 235, 130), (255, 150, 50))
ORTE = tuple(range(4, 63, 6))                           # zehn Kugeln auf dem Brett
RETTET = 9                                              # diese fängt der Elefant auf
SCHRITTE = (16, 34, 52, 70)
STEHT, ATMET, KRIBBELT, NIEST, FAENGT, ZEIGT, ENDE = 88, 94, 118, 138, 168, 180, 254
Z = ELEFANT[:7] + ELEFANT[8:]                           # etwas geduckt: 10 Zeilen


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 70), (126, 74, 50))
    for b in (bild, leer):
        b.rechteck(0, 3, 64, 1, BRETT)


def kugel(b, x, y, farbe):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, farbe)
    b.setze(x - 1, y - 1, (255, 255, 255))


def elefant(b, x, y, f, spitz=0, zu_=False, ruessel=0.0, froh=False):
    z = list(Z)
    if zu_ or zu(f, 50, 9) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "b")
    if spitz:                                           # auf den Zehenspitzen
        z[-1] = "..d...d..d....." if spitz == 1 else "...d.d....d...."
    if ruessel:                                         # der Rüssel streckt sich nach oben
        z = [r[:14] + ".." if n >= 5 else r for n, r in enumerate(z)]
        z[5] = z[5][:13] + "..."
    mal(b, x, y, z, ELEFANTF)
    if ruessel:
        x0, y0 = round(x) + 6, round(y) - 5
        strich(b, [(x0, y0), (x0 + 3, y0), (x0 + 4, y0 - round(1.4 * ruessel))], ELEFANTF["b"], 2)


def extra(bild, f, leer):
    # der Weg des Elefanten: vier vorsichtige Schritte
    x = 18.0
    schritt = None
    for t in SCHRITTE:
        x += 6 * weich(f, t, t + 10)
        if t <= f < t + 10:
            schritt = t
    beben = 1 if NIEST <= f < NIEST + 16 and (f // 2) % 2 else 0
    # die Kugeln auf dem Brett
    for n, kx in enumerate(ORTE):
        farbe = KUGELN[n % len(KUGELN)]
        t = NIEST + 6 + (n * 7) % 10 * 2                # so fallen sie durcheinander
        if n == RETTET:
            t = FAENGT - 8
        if f < t:
            w = 0
            if schritt is not None and (f + n) % 6 < 3 and abs(kx - x) < 16:
                w = 1                                   # sie klirren leise
            if beben and (n + f // 2) % 2:
                w = 1
            kugel(bild, kx + w, 1, farbe)
            if schritt is not None and w and n % 3 == 0:
                bild.setze(kx, 0, (255, 255, 255))
        elif n == RETTET:
            continue
        else:
            u = f - t
            # über dem Elefanten prallen sie an seinem Rücken ab
            grund = 5 if abs(kx - x) < 7 else 12
            fy = 1 + 0.16 * u * u
            if fy < grund - 1:
                kugel(bild, kx, fy, farbe)
            else:
                platzer(bild, f, t + int(((grund - 2) / 0.16) ** 0.5) + 1, kx, grund - 1, farbe, 4, 10)
    if f >= NIEST + 34:                                 # bunte Scherben am Boden
        for n in range(16):
            sx = (n * 11 + 3) % 62
            if abs(sx - x) > 7 or sx > 60:
                bild.setze(sx, 13, KUGELN[n % len(KUGELN)])
    # der Elefant
    spitz = 0
    if schritt is not None:
        spitz = 1 + ((f - schritt) // 5) % 2
    r = weich(f, FAENGT - 10, FAENGT - 2)
    elefant(bild, x, 13, f, spitz, zu_=NIEST <= f < NIEST + 10, ruessel=round(r * 2) / 2, froh=f > ZEIGT)
    if schritt is not None and f % 18 < 12:
        tropfen(bild, f, round(x) + 8, 5, weit=1)
    if f >= FAENGT - 8:                                 # die letzte Kugel
        u = f - FAENGT + 8
        ky = min(5, 1 + 0.1 * u * u)
        kx = ORTE[RETTET] - (ORTE[RETTET] - 52) * weich(f, FAENGT - 8, FAENGT)
        kugel(bild, kx, ky - (1 if f < FAENGT - 8 else 0), KUGELN[RETTET % len(KUGELN)])
        if f > ZEIGT:
            funkeln(bild, f, 52, 5, (255, 240, 150), 4)
    # der Wichtel
    angst = f < ATMET or NIEST <= f < ZEIGT
    if angst:
        z = list(WICHTEL)
        z[3], z[4], z[5] = "ghhhhg", ".ghhg.", ".wwww."
        mal(bild, 5 + (f // 3) % 2 * (0 if f % 40 > 20 else 1), 13, z, WICHTELF)
    else:
        wichtel(bild, 5, 13 - (huepft(f, 1, 9) if f > ZEIGT or ATMET + 2 < f < KRIBBELT else 0), f, froh=True)
    if f > ZEIGT + 6:
        herzen(bild, f, ZEIGT + 6, ((11, 5),))
    # die Maus
    if KRIBBELT <= f < NIEST:                           # ha … ha …
        n = (f - KRIBBELT) // 7
        maus(bild, 59, 13 - n, f, links=True, zu_=True)
        ausruf(bild, 63, 5, (255, 120, 120)) if (f // 4) % 2 else None
    elif NIEST <= f < NIEST + 8:                        # … tschi!
        maus(bild, 59, 13, f, links=True, zu_=True)
        for k in range(5):
            bild.setze(54 - (f - NIEST) * 0.6 - k % 2, 9 + k, (235, 245, 255))
    else:
        maus(bild, 59, 13, f, links=True)
        if NIEST + 30 < f:                              # sie wird rot
            bild.setze(58, 11, (255, 110, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
