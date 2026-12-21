"""Der Pinguin steht allein auf seiner Eisscholle, da kommt ein Schneesturm auf, und er spannt einen roten Schirm auf. Der Wind trägt ihn über das Wasser, und als der Sturm sich legt, schwebt er sanft zu den anderen Pinguinen hinunter."""
from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "schirmflug"
TITEL = "Der fliegende Schirm"
MODELL = "Opus 5.6"

RUHIG, STURM = (110, 160, 220), (72, 88, 128)
KANTE, EIS, WASSER, WELLE = (245, 248, 255), (185, 210, 240), (0, 45, 125), (60, 115, 200)
FLOCKE, ROT, DUNKELROT, STOCK = (235, 240, 255), (235, 0, 25), (150, 0, 15), (255, 200, 60)
# kleine Pinguine, 7 breit und 7 hoch, Blick nach rechts
PING = ["..sss..", ".ssws..", ".sswkoo", ".swwws.", "sswwwss", ".swwws.", ".ff.ff."]
ARM = ["..sss..", ".ssws..", ".sswkoo", ".swwwss", "sswwws.", ".swwws.", ".ff.ff."]
HAENGT = ["..sss..", ".ssws..", ".sswkoo", ".swwwss", "sswwws.", ".swwws.", "ff.ff.."]
WINKT = ["s.sss..", "sssws..", ".sswkoo", ".swwws.", ".swwwss", ".swwws.", ".ff.ff."]
PF = {"s": (20, 26, 80), "w": (255, 255, 255), "k": (0, 0, 0), "o": (255, 150, 0), "f": (255, 110, 0)}
SCHAL = ((255, 200, 0), (0, 200, 80), (255, 60, 170))
BODEN, UFER1, UFER2 = 14, 18, 38                    # dazwischen liegt das Wasser
STURM_AN, AUF, HEBT, STILL, LANDET = 22, 38, 50, 142, 184
# linke Kante und Zeile der Füße des Pinguins mit dem Schirm
WEG = [(0, -8, 13), (18, 5, 13), (HEBT, 5, 13), (HEBT + 14, 8, 10), (HEBT + 34, 14, 9), (HEBT + 48, 19, 11),
       (HEBT + 66, 26, 9), (STILL, 33, 9), (LANDET, 37, 13), (240, 37, 13)]


def pinguin(bild, x, fuss, form, schal, links=False):
    bild.figur(x, fuss - 6, form, PF, spiegeln=links)
    bild.rechteck(x + 2, fuss - 3, 3, 1, schal)


def schirm(bild, x, oben, offen):
    """Der Stock steht in Spalte x; offen: 0 zu, 1 halb, 2 ganz."""
    bild.rechteck(x, oben + 1, 1, 6, STOCK)
    if offen == 0:
        bild.rechteck(x, oben + 1, 1, 4, ROT)
        return
    halb = 2 if offen == 1 else 4
    bild.rechteck(x - halb + 2, oben, 2 * halb - 3, 1, ROT)
    bild.rechteck(x - halb, oben + 1, 2 * halb + 1, 1, ROT)
    for k in range(-halb, halb + 1):
        bild.setze(x + k, oben + 2, ROT if k % 2 == 0 else DUNKELROT)


def hinten(bild, f, leer):
    dunkel = min(1, max(0, (f - STURM_AN + 6) // 3 / 4)) - min(1, max(0, (f - STILL) // 4 / 4))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, mischen(RUHIG, STURM, dunkel))
        b.rechteck(0, BODEN, 64, 2, WASSER)
        for x in range(UFER1 + 2, UFER2 - 2, 6):
            b.rechteck(x + (f // 8) % 3, BODEN + (x // 6) % 2, 2, 1, WELLE)
        for x, breit in ((0, UFER1), (UFER2, 64 - UFER2)):
            b.rechteck(x, BODEN, breit, 1, KANTE)
            b.rechteck(x, BODEN + 1, breit, 1, EIS)


def extra(bild, f, leer):
    # der Sturm: schräge, schnelle Flocken von links nach rechts
    if STURM_AN <= f < STILL + 14:
        viele = 9 if STURM_AN + 8 <= f < STILL else 4
        for k in range(viele):
            fx = (k * 23 + f * 3) % 78 - 8
            fy = (k * 5 + (k * 23 + f * 3) // 78 * 3 + fx // 9) % BODEN
            bild.rechteck(fx, fy, 3, 1, FLOCKE)
    # die beiden anderen auf der großen Scholle
    da = f >= LANDET
    for k, x in enumerate((50, 57)):
        winkt = f < STURM_AN and (f // 5 + k) % 2 or da and (f // 4 + k) % 2 or HEBT + 50 <= f < LANDET and (f // 5 + k) % 2
        hoch = 1 if da and winkt else 0
        pinguin(bild, x, 13 - hoch, WINKT if winkt else PING, SCHAL[1 + k], links=True)
    # der mit dem Schirm
    x, fuss = pfad(f, WEG)
    fliegt = HEBT <= f < LANDET
    x, fuss = round(x), round(fuss)
    if f < 18:
        pinguin(bild, x, fuss - (f // 3) % 2, PING, SCHAL[0])
        schirm(bild, x + 7, fuss - 7, 0)
    else:
        form = HAENGT if fliegt and (f // 4) % 2 else ARM
        schirm(bild, x + 7, fuss - 9 if f >= AUF else fuss - 7, 0 if f < AUF else 1 if f < AUF + 4 else 2)
        pinguin(bild, x, fuss, form, SCHAL[0])


bilder = szene("kammer", [],
    [eff("ausruf", STURM_AN + 4, 12, 3, 1), eff("herz", LANDET + 10, 42, 56, 3)],
    ende=240, hinten=hinten, extra=extra)
