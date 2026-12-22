"""Der Weihnachtsmann steht vor dem goldenen Spiegel, und das Spiegelbild macht ihm alles nach, nur bei der Kniebeuge kommt es zu spät. Da rutscht ihm der Bart herunter: Im leeren Rahmen steht der Wichtel mit falschem Bart, und beide lachen."""
import math

from szene import eff, gestalt, szene

NAME = "spiegeltrick"
TITEL = "Der Spiegeltrick"
MODELL = "Opus 5.6"

WAND, STREIF, BODEN, DIELE = (0, 50, 40), (0, 62, 48), (140, 72, 18), (76, 36, 8)
GOLD, GOLD_D, GLAS, BLINK = (255, 190, 20), (180, 104, 0), (58, 92, 128), (120, 165, 205)
RF = dict(gestalt("weihnachtsmann")[1], a=(20, 10, 10), k=(70, 70, 92), m=(150, 0, 20), g=(0, 165, 60), d=(150, 95, 70), b=(110, 60, 24))
STEHT = gestalt("weihnachtsmann")[0]
UNTEN = STEHT[9:]                                       # Gürtel, Hose, Stiefel
# Haltungen von Kopf und Rumpf (Zeile 0 bis 8), 10 breit, Blick nach rechts
KOPF = ["....rrw...", "...rrrr...", "..wwwwww..", "...hahah..", "...hhhhh.."]
RUMPF = {"steht": ["...wwwww..", "..rrwwwrr.", ".rrrrwrrr.", ".hrrrrrrh."],
         "winkt": ["...wwwww.h", "..rrwwwrrr", ".rrrrwrrr.", ".hrrrrrr.."],
         "bart": ["...wwwwhh.", "..rrwwwrr.", ".rrrrwrr..", ".hrrrrrr.."],
         "beide": ["h..wwwww.h", "r.rrwwwr.r", ".rrrrwrrr.", "..rrrrrr.."]}
HOCKE = [".kkkyykk..", ".kkrrrkk.."]                       # tief in den Knien
BEINE = [".kkkyykk..", ".rrrrrr...", ".rr..rr...", ".kk..kk..."]
MUND_AUF = ["....rrw...", "...rrrr...", "..wwwwww..", "...hdhdh..", "...hhhhh..", "...wmmmw.."]      # so lacht der Weihnachtsmann
OHNE = ["....rrw...", "...rrrr...", "..wwwwww..", "...hahah..", "...hhhhh..", "...hmmmh.."]          # der Bart ist weg
MANTEL = ["..rrgggrr.", ".rrrgggrr.", ".hrrgggrh."]
# darunter steckt der kleine Wichtel im grünen Anzug
WICHTEL = ["....w...", "...gg...", "..gggg..", ".wwwwww.", ".hahhah.", ".hhhhhh.", ".hmmmmh.", "..gggg..", ".gggggg.", "..gggg..", "..b..b.."]
WM, SP = 14, 41                                         # linke Kanten: Weihnachtsmann und Spiegelbild
RAHMEN = (34, 25)                                       # linke Kante und Breite des Rahmens
KOMMT = 22
# was der Weihnachtsmann vormacht: Beginn, Ende, Haltung
TUT = ((32, 54, "winkt"), (62, 84, "beide"), (92, 114, "bart"), (124, 144, "hockt"))
NACH, STAUNT, RUTSCHT, FAELLT, LACHEN, HERAUS, ENDE = 11, 150, 168, 182, 188, 208, 248


def haltung(f):
    for a, e, art in TUT:
        if a <= f < e:
            return art, f - a
    return "steht", 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)
        x, breit = RAHMEN
        b.rechteck(x, 0, breit, 14, GOLD)
        b.rechteck(x + breit - 1, 1, 1, 13, GOLD_D)
        b.rechteck(x + 2, 1, breit - 4, 12, GLAS if b is bild and f < RUTSCHT else (26, 12, 40))
        b.rechteck(x + 2, 13, breit - 4, 1, GOLD_D)
    if f < RUTSCHT:                                     # Glanz auf dem Glas
        d = (f // 3) % 60
        for k in range(12):
            gx = RAHMEN[0] + 2 + d - k // 2
            if RAHMEN[0] + 2 <= gx < RAHMEN[0] + RAHMEN[1] - 2:
                bild.setze(gx, 1 + k, BLINK)


def mann(bild, x, y, art, f, links, kopf=None, unten=13):
    """Weihnachtsmann oder Spiegelbild; y = Zeile der Mützenspitze, nichts unterhalb von unten."""
    form = (kopf or KOPF) + RUMPF[art if art in RUMPF else "steht"][len(kopf or KOPF) - 5:] + (HOCKE if art == "hockt" else BEINE)
    for k, z in enumerate(form):
        if 0 <= y + k <= unten:
            bild.figur(x, y + k, [z], RF, spiegeln=links)


def tief(art):
    """So viele Zeilen sinkt er bei der Kniebeuge."""
    return 2 if art == "hockt" else 0


def bart(bild, x, y):
    bild.figur(x, y, ["wwwww", ".www.", "..w.."], {"w": (255, 255, 255)})


def extra(bild, f, leer):
    # der Weihnachtsmann kommt herein und macht vor
    x = WM if f >= KOMMT else round(-12 + (WM + 12) * f / KOMMT)
    art, u = haltung(f)
    if f < KOMMT:
        zeilen = gestalt("weihnachtsmann", "geht", (f // 4) % 2)[0]
        bild.figur(x + 1, 1, zeilen, RF)
    else:
        y = 1 + tief(art)
        if STAUNT <= f < RUTSCHT:                       # er beugt sich neugierig vor
            x += min(4, (f - STAUNT) // 2)
        elif RUTSCHT <= f < LACHEN:
            x += 4 - min(4, (f - RUTSCHT) // 2)
        elif f >= LACHEN:
            art = "beide"
            y = 1 - (f // 5) % 2
        mann(bild, x, y, art, f, False, MUND_AUF if f >= LACHEN else None)
    # das Spiegelbild: bis zur Kniebeuge auf die Zehntelsekunde genau
    if f < KOMMT:
        sx = SP + round((WM - x) * 0.6)
        zeilen = gestalt("weihnachtsmann", "geht", (f // 4) % 2)[0]
        for k, z in enumerate(zeilen[:12]):
            for i, c in enumerate(reversed(z)):
                px = sx + 1 + i
                if c != "." and RAHMEN[0] + 2 <= px < RAHMEN[0] + RAHMEN[1] - 2:
                    bild.setze(px, 1 + k, RF[c])
        return
    art, u = haltung(f)
    if TUT[3][0] <= f < STAUNT:                         # zu spät!
        art, u = haltung(f - NACH)
    if f < RUTSCHT:
        y = 1 + tief(art)
        mann(bild, SP, y, art, f, True, unten=12)
        return
    fall = f - RUTSCHT                                  # der Bart rutscht herunter
    by = min(11, 6 + round(fall * 0.4))
    if f < FAELLT:
        for k, z in enumerate(OHNE + MANTEL + BEINE):
            if 1 + k <= 12:
                bild.figur(SP, 1 + k, [z], RF, spiegeln=True)
        bart(bild, SP + 2, by)
        return
    # der viel zu große Mantel fällt auf einen Haufen, da steht der kleine Wichtel
    m = f - FAELLT
    raus = min(6, max(0, (f - HERAUS) // 3))            # er steigt aus dem Rahmen
    hopp = (f // 5) % 2 if f >= LACHEN else 0
    if 0 < raus < 6:
        hopp = 1 + raus % 2
    unten = 13 if raus >= 2 else 12
    wx, wy = SP - raus * 2 + 1, unten - 10 - hopp
    if m < 8:                                           # man sieht den Mantel sinken
        h = max(2, 5 - m // 2)
        bild.figur(wx, wy, WICHTEL, RF, spiegeln=True)
        bild.rechteck(SP + 1, 13 - h, 8, h, RF["r"])
    else:
        bild.rechteck(SP, 12, 10, 1, RF["r"])
        bild.rechteck(SP + 2, 11, 6, 1, RF["r"])
        bild.rechteck(SP + 3, 11, 4, 1, RF["w"])        # der falsche Bart liegt obenauf
        bild.figur(wx, wy, WICHTEL, RF, spiegeln=True)
        auf = (f // 5) % 2
        for ax in (wx, wx + 7):                         # Arme hoch
            bild.setze(ax, wy + 8 - auf, RF["g"])
            bild.setze(ax, wy + 7 - auf, RF["h"])


bilder = szene("kammer", [], [eff("frage", STAUNT, 17, 29, 1), eff("ausruf", RUTSCHT + 2, 15, 29, 1), eff("herz", HERAUS + 12, 26, 29, 3)], ende=ENDE, hinten=hinten, extra=extra)
