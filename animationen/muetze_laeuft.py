"""Der Wind weht dem Weihnachtsmann die Mütze vom Kopf, und sie fällt genau auf eine kleine Maus. Nun läuft die Mütze ganz allein davon, bis der verdutzte Weihnachtsmann sie hochhebt und die Maus darunter entdeckt."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "muetze_laeuft"
TITEL = "Die Mütze läuft davon"
MODELL = "Opus 5.6"

ROT, WEISS, HAAR, WIND = (255, 0, 0), (255, 255, 255), (225, 225, 240), (90, 110, 170)
STEHT, WF = gestalt("weihnachtsmann", "steht")
GEHT = [gestalt("weihnachtsmann", "geht", k)[0] for k in range(2)]
WF = dict(WF, s=HAAR)
KAHL = ["........", "...hhh..", "..shhhs."]         # ohne Mütze: Glatze mit weißem Haarkranz
MUETZE = ["..rrr...", ".rrrrrww", ".rrrr.ww", ".rrrrr..", "wwwwwww."]
MAUS = ["....aa.aa", "...bbbbb.", "a..bbbcba", ".abbbbbb.", "...b..b.."]
MF = {"a": (255, 110, 150), "b": (165, 165, 180), "c": (0, 0, 0), "r": ROT, "w": WEISS}
BOE, FLIEGT, LANDET, LAEUFT, GEFASST, AUF = 34, 44, 68, 92, 176, 214
MAUS_X = 40                                         # hier sitzt die Maus, die Mütze landet darüber
# Weg der laufenden Mütze (linke Kante): sie stockt einmal, als er näher kommt
WEG = [(LAEUFT, MAUS_X, 0), (108, 46, 0), (118, 46, 0), (134, 36, 0), (142, 36, 0), (GEFASST - 14, 52, 0), (240, 52, 0)]
SANTA = [(0, 8, 0), (104, 8, 0), (118, 24, 0), (140, 24, 0), (GEFASST - 6, 43, 0), (240, 43, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def weihnachtsmann(bild, f, x):
    laeuft = pfad(f + 1, SANTA)[0] != pfad(f, SANTA)[0]
    zeilen = list(GEHT[(f // 4) % 2] if laeuft else STEHT)
    if FLIEGT <= f < AUF:
        zeilen[:3] = KAHL
    if GEFASST <= f < AUF - 6:                      # der vordere Arm hält die Mütze hoch
        zeilen[7] = zeilen[7][:7] + "."
        zeilen[8] = zeilen[8][:7] + "."
        bild.rechteck(x + 7, 5, 1, 2, ROT)
        bild.setze(x + 8, 4, WF["h"])
    bild.figur(x, 0, zeilen, WF)


def extra(bild, f, leer):
    if BOE <= f < LANDET + 6:                       # der Windstoß
        for k, y in enumerate((2, 6, 9)):
            x = (f - BOE) * 3 - k * 14
            bild.rechteck(x, y, 7, 1, WIND)
    sx = round(pfad(f, SANTA)[0])
    weihnachtsmann(bild, f, sx)
    mx = round(pfad(f, WEG)[0])
    if f < LANDET or f >= GEFASST:                  # die Maus ist zu sehen
        huepf = 1 if f >= AUF and (f // 5) % 2 else 0   # zum Schluss hüpft sie vor Freude
        bild.figur(MAUS_X - 1 if f < LANDET else mx + 1, 8 - huepf, MAUS, MF, spiegeln=True)
    if FLIEGT <= f < LANDET:                        # die Mütze segelt hinüber
        p = (f - FLIEGT) / (LANDET - FLIEGT)
        x, y = sx + 1 + (MAUS_X - sx - 1) * p, -2 + 2 * min(1, 6 * p) + 8 * p * p
        bild.figur(round(x), round(y), MUETZE, MF, spiegeln=(f // 6) % 2 == 1)
    elif LANDET <= f < GEFASST:
        laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
        zuckt = LANDET + 10 <= f < LAEUFT and (f // 3) % 2
        bild.figur(mx + (1 if zuckt else 0), 7 if laeuft else 8, MUETZE, MF, spiegeln=118 <= f < 142)
        if laeuft:                                  # nur die Füßchen schauen heraus
            a = (f // 2) % 2
            bild.setze(mx + 1 + a, 12, MF["a"])
            bild.setze(mx + 4 + a, 12, MF["a"])
    elif GEFASST <= f < AUF:                        # hochgehoben, dann wieder aufgesetzt
        p = max(0, (f - (AUF - 8)) / 8)
        bild.figur(round(mx + (sx - mx) * p), -round(2 * p), MUETZE, MF)


bilder = szene("kammer", [],
    [eff("ausruf", FLIEGT + 10, 18, 18, 3), eff("frage", LAEUFT + 2, 14, 18, 3),
     eff("ausruf", GEFASST + 2, 14, 61, 3), eff("herz", AUF + 2, 24, 57, 4)],
    ende=240, hinten=hinten, extra=extra)
