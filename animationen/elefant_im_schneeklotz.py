"""Die Maus steht mit ihrer Schaufel vor einem riesigen Klotz aus Schnee und rennt darum herum, dass es nur so stiebt. Eine Ecke fliegt weg und noch eine und noch eine, und langsam kommt ein Rüssel heraus und ein Ohr und vier Beine. Als der Schnee sich legt, steht da ein Elefant aus Schnee, und der echte kommt und staunt."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import wintertag
from _setzkasten import herzchen
from _tiere import ELEFANT, ELEFANTF
from _stell import zu

NAME = "elefant_im_schneeklotz"
TITEL = "Der Klotz aus Schnee"
MODELL = "Opus 5.6"

HIMMEL = (78, 142, 224)
SCHNEE, MATT, KANTE = (250, 252, 255), (206, 220, 250), (150, 176, 236)
AUSSCHNEE = {"b": SCHNEE, "e": MATT, "k": (70, 90, 170), "d": MATT, "z": (255, 255, 255)}
X0, Y0 = 17, 2                                          # linke obere Ecke vom Klotz, 18 breit und 12 hoch
#        in dieser Reihenfolge fliegen die Stücke weg: Bild, Spalten, Zeilen
STUECKE = ((44, 0, 5, 0, 3), (62, 14, 18, 0, 4), (84, 7, 11, 9, 12), (102, 0, 2, 3, 12), (120, 14, 18, 4, 12), (138, 0, 18, 0, 12))
MITTE = [(X0 + (a + b) / 2, Y0 + (c + d) / 2) for _, a, b, c, d in STUECKE]
FERTIG, KOMMT, STEHT, FROH, ENDE = 146, 168, 206, 218, 282


def statue(b, bis):
    """Der Klotz; bis = Bild: was schon weggeschaufelt ist, zeigt nur noch den Elefanten darunter."""
    fertig = [s for s in STUECKE if bis >= s[0]]
    for y in range(12):
        for x in range(18):
            ez = ELEFANT[y - 1] if 1 <= y else "................"
            c = ez[x - 1] if 1 <= x <= 16 else "."
            frei = any(a <= x < e and o <= y < u for _, a, e, o, u in fertig)
            if frei:
                if c != ".":
                    b.setze(X0 + x, Y0 + y, AUSSCHNEE[c])
            else:
                rand = x == 17 or y == 0 or (x + y * 5) % 23 == 0
                b.setze(X0 + x, Y0 + y, KANTE if x == 17 else MATT if rand else SCHNEE)
    if len(fertig) == len(STUECKE):                     # das Ohr und die Falten bekommen eine Kante
        for x, y in ((5, 3), (4, 4), (4, 5), (5, 6), (9, 6), (10, 5), (10, 4), (9, 3)):
            b.setze(X0 + 1 + x, Y0 + y, KANTE)


def extra(bild, f, leer):
    wintertag(bild, leer, HIMMEL)
    statue(bild, f)
    # Brocken fliegen in hohem Bogen davon
    for (t, *_), (cx, cy) in zip(STUECKE, MITTE):
        u = f - t
        if 0 <= u < 16:
            for k in range(6):
                s = -1 if k % 2 else 1
                bx = cx + s * (2 + (0.5 + 0.22 * k) * u)
                by = cy - 5 * math.sin(math.pi * u / 15) * (0.6 + 0.12 * k) + u * u * 0.03
                if by < 13:
                    bild.rechteck(round(bx), round(by), 2 if k < 4 else 1, 2 if k < 2 else 1, SCHNEE)
    # die Maus rennt mit der Schaufel um den Klotz herum: vorn sieht man sie, hinten verschwindet sie
    froh = f >= FROH
    if f < 26:
        x, links, vorn, rennt = wegpunkt(f, ((4, -8), (22, 11))), False, True, f < 22
    elif f < FERTIG:
        w = (f - 26) / 20 * math.pi                     # ein halber Kreis dauert zwanzig Bilder
        x = 26 - 15.5 * math.cos(w)
        links, vorn, rennt = math.sin(w) < 0, math.sin(w) >= 0, True
    else:
        w = (FERTIG - 26) / 20 * math.pi
        x, links, vorn, rennt = wegpunkt(f, ((FERTIG, 26 - 15.5 * math.cos(w)), (FERTIG + 14, 10))), False, True, f < FERTIG + 14
    hop = (f // 3) % 2 if rennt else huepft(f, 2, 9) if froh else 0
    if vorn or not 19 < x < 34:
        maus(bild, x, 13 - hop, f, links=links, schal=(255, 80, 110))
        s = -1 if links else 1
        if f < FERTIG + 14:                             # sie schiebt die rote Schneeschaufel vor sich her
            bild.rechteck(round(x + s * 4) - 1, 12 - hop, 3, 1, (255, 206, 90))
            bild.rechteck(round(x + s * 6) - (s < 0), 10 - hop, 2, 4, (240, 60, 80))
        else:                                           # und steckt sie zum Schluss neben sich in den Schnee
            bild.rechteck(3, 7, 1, 5, (255, 206, 90))
            bild.rechteck(2, 6, 3, 1, (255, 206, 90))
            bild.rechteck(2, 12, 3, 2, (240, 60, 80))
    if rennt and f > 26:                                # hinter ihr stiebt der Schnee
        for k in range(3):
            s = -1 if links else 1
            u = (f + 4 * k) % 12
            if vorn:
                bild.setze(x - s * (4 + u * 0.6), 13 - 3 * math.sin(math.pi * u / 11), SCHNEE)
    # der echte Elefant kommt und staunt
    if f >= KOMMT:
        ex = wegpunkt(f, ((KOMMT, 74), (STEHT, 53)))
        z = list(ELEFANT)
        if zu(f, 50, 16) or froh and (f // 9) % 2:
            z[3] = z[3].replace("k", "b")
        if f < STEHT and (f // 5) % 2:
            z[-2], z[-1] = "..bb....bbb..bb.", "..dd....ddd....."
        mal(bild, ex, 13 - (huepft(f, 1, 9) if froh else 0), z, ELEFANTF, links=True)
    if STEHT <= f < FROH + 8:
        ausruf(bild, 42, 1)
    if f >= FROH + 14:
        herzchen(bild, 40, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
