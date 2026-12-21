"""Der Pinguin beugt sich neugierig über das Eisloch, da rutscht ihm die rote Mütze vom Kopf und versinkt. Traurig schaut er ihr nach, Blasen steigen auf, und heraus schaut die Robbe mit der Mütze auf dem Kopf und wirft sie ihm zurück."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "muetze_taucht"
TITEL = "Die Mütze im Eisloch"
MODELL = "Opus 5.6"

HIMMEL, KANTE, EIS, WASSER, TIEF, GISCHT = (4, 6, 30), (240, 245, 255), (120, 170, 225), (0, 55, 150), (0, 32, 100), (190, 220, 255)
MIT, PF = gestalt("pinguin", "steht")
JUBELT = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
MUETZE = MIT[:4]
OHNE = ["..sss...", ".sssss..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."]
TRAURIG = ["........", "...ssss.", "..sswkss", "..swwsoo", "ssswws..", "sswwws..", ".ff.ff.."]
ARME = [["s.sss...", "ssssss..", ".sswksoo", ".swwwss.", ".swwws.s", ".swwws..", ".ff.ff.."], OHNE]
ROBBE = gestalt("robbe", "vorn")[0][:3] + [".....aaaaaaa....", ".....aaaaaaa....", "....aaaaaaaaa..."]
RF = gestalt("robbe")[1]
L0, L1 = 29, 47                                     # das Eisloch: erste Spalte, erste Spalte danach
OBEN = 12                                           # hier beginnen Eis und Wasser
BEUGT, RUTSCHT, PLATSCH, WEG_IST, BLASEN, KOMMT, DA, WURF, FAENGT = 24, 40, 54, 76, 98, 126, 138, 184, 200
PX = 17                                             # linke Kante des Pinguins am Loch
BLUBBER = ((0, 34, 2), (7, 40, 1), (12, 37, 2), (18, 42, 2), (22, 35, 1), (24, 38, 2))


def wasser(b, f):
    b.rechteck(L0, OBEN, L1 - L0, 4, WASSER)
    b.rechteck(L0, OBEN + 2, L1 - L0, 2, TIEF)


def eis(b):
    for x, breit in ((0, L0), (L1, 64 - L1)):
        b.rechteck(x, OBEN, breit, 1, KANTE)
        b.rechteck(x, OBEN + 1, breit, 3, EIS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, OBEN, HIMMEL)
        for sx, sy in ((5, 2), (55, 3), (61, 8)):
            b.setze(sx, sy, (150, 150, 190))
        wasser(b, f)
        eis(b)


def ringe(bild, f, t):
    """Es platscht: Tropfen springen hoch."""
    u = f - t
    if 0 <= u < 12:
        for k, dx in enumerate((-4, -2, 2, 4)):
            bild.setze(38 + dx * (1 + u * 0.08), OBEN - 1 - (2 + k % 2) * u * 0.6 + u * u * 0.13, GISCHT)


def extra(bild, f, leer):
    # die Robbe taucht auf, die Mütze sitzt ihr auf dem Kopf
    if f >= KOMMT:
        hoch = min(6, round(6 * (f - KOMMT) / (DA - KOMMT)))
        nickt = 1 if DA + 14 <= f < WURF - 6 and (f // 6) % 2 or WURF - 4 <= f < WURF else 0
        y = OBEN - hoch + nickt
        for k, z in enumerate(ROBBE):
            if y + k < OBEN:
                bild.figur(30, y + k, [z], RF)
        if f < WURF:
            bild.figur(35, y - 4, MUETZE, PF)
        if DA <= f and (f // 8) % 2:                # Wellen am Fell
            bild.setze(L0 + 1, OBEN, GISCHT)
            bild.setze(L1 - 2, OBEN, GISCHT)
    # Blasen steigen auf und platzen
    if BLASEN <= f < DA:
        for start, x, r in BLUBBER:
            u = f - BLASEN - start
            if 0 <= u < 14:
                y = 15 - u // 3
                if y >= OBEN - 1:
                    bild.rechteck(x, y, r, r, GISCHT)
                    if r == 2:
                        bild.setze(x + 1, y + 1, (90, 140, 220))
                else:
                    bild.setze(x - 1, y, GISCHT)
                    bild.setze(x + 2, y, GISCHT)
    # der Pinguin
    if f < 16:
        bild.figur(round(-9 + (PX + 9) * f / 16), 2 - (f // 3) % 2, GEHT[(f // 3) % 2], PF)
    elif f < BEUGT:
        bild.figur(PX, 2, MIT, PF)
    elif f < RUTSCHT:                               # er beugt sich vor, Reihe für Reihe
        weit = min(3, (f - BEUGT) // 3)
        for k, z in enumerate(MIT):
            bild.figur(PX + max(0, weit - k // 3), 2 + k + (1 if weit > 1 and k < 6 else 0), [z], PF)
    elif f < WURF + 2 or f < FAENGT:
        froh = f >= DA + 12
        form = OHNE if f < PLATSCH + 4 or DA <= f < DA + 12 else TRAURIG if f < DA else ARME[(f // 5) % 2]
        hopst = 1 if froh and (f // 5) % 2 == 0 else 0
        bild.figur(PX, 5 - hopst, form, PF)
        if PLATSCH + 14 <= f < KOMMT:               # Tränen kullern
            u = (f - PLATSCH) % 14
            if u < 8:
                bild.rechteck(PX + 7, 9 + u // 3, 1, 1, (110, 190, 255))
    else:
        bild.figur(PX, 2 - (f // 5) % 2, JUBELT[(f // 5) % 2], PF)
    # die Mütze rutscht ab, schwimmt kurz und versinkt
    if RUTSCHT <= f < WEG_IST:
        x, y = pfad(f, [(RUTSCHT, PX + 3, 3), (RUTSCHT + 5, PX + 11, 2), (PLATSCH, 34, 9), (PLATSCH + 10, 35, 9), (WEG_IST, 35, 14)])
        bild.figur(round(x), round(y), MUETZE, PF)
        if f >= PLATSCH:                            # im Wasser nur noch dunkel zu sehen
            for k in range(4):
                yy = round(y) + k
                if yy > OBEN and yy < 16:
                    for xx in range(round(x), round(x) + 7):
                        c = bild.hole(xx, yy)
                        if c not in (WASSER, TIEF):
                            bild.setze(xx, yy, (110, 0, 40) if c == PF["m"] else (70, 100, 170))
    elif WURF <= f < FAENGT:                        # die Robbe wirft sie ihm zurück
        p = (f - WURF) / (FAENGT - WURF)
        bild.figur(round(35 + (PX - 35) * p), max(0, round(3 - 2 * p - 8 * p * (1 - p))), MUETZE, PF)
    ringe(bild, f, PLATSCH)
    ringe(bild, f, KOMMT + 2)


bilder = szene("kammer", [],
    [eff("frage", BEUGT + 2, 14, 13, 1), eff("ausruf", DA + 1, 14, 28, 0), eff("herz", FAENGT + 6, 28, 30, 3)],
    ende=240, hinten=hinten, extra=extra)
