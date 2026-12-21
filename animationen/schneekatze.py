"""Zwei Kinder bauen im Schnee eine Katze und gehen zufrieden heim. Da kommt der Kater vorbei, macht vor Schreck einen Buckel, schnuppert und schmiegt sich dann schnurrend an seine neue Freundin, und die blinzelt ihm zu."""
from szene import P, L, R, eff, fig, gestalt, szene

NAME = "schneekatze"
TITEL = "Die Schneekatze"
MODELL = "Opus 5.6"

SF = {"w": (250, 252, 255), "s": (150, 170, 215), "k": (0, 0, 0), "p": (255, 90, 150), "g": (0, 200, 90)}
# die Schneekatze von vorn, 11 breit, von oben nach unten
KATZE = [".w.....w...",
         ".ww...ww...",
         ".wwwwwww...",
         ".wkwwwkw...",
         ".wwwpwww...",
         "..wwwww....",
         "..wwwww..w.",
         ".wwwwwww.ww",
         ".wwswsww.ww",
         "wwwswswwww."]
BLINZELT = {3: ".wkwwwsw..."}
SX, SY = 27, 3                                      # linke obere Ecke
KATER = {h: gestalt("kater", h) [0] for h in ("steht", "sitzt", "buckel", "lauert")}
GEHT = [gestalt("kater", "geht", k)[0] for k in range(2)]
LAUERT = [gestalt("kater", "lauert", k)[0] for k in range(2)]
SITZT = [gestalt("kater", "sitzt", k)[0] for k in range(2)]
KF = gestalt("kater")[1]
STUFEN = (12, 30, 48, 60)                           # Leib, Kopf, Ohren und Schwanz, Gesicht
FERTIG, HEIM, KATER_DA, SCHRECK, SCHLEICHT, SCHNUPPERT, SCHMIEGT = 64, 84, 108, 132, 152, 164, 186


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (240, 245, 255))
        b.rechteck(0, 14, 64, 2, (190, 205, 235))
        for sx, sy in ((3, 2), (52, 3), (61, 1)):
            b.setze(sx, sy, (150, 150, 190))


def schneekatze(bild, f):
    stufe = sum(f >= t for t in STUFEN)
    if stufe == 0:                                  # erst nur ein Häufchen
        bild.rechteck(SX + 1, 11, 7, 2, SF["w"])
        bild.rechteck(SX + 2, 10, 5, 1, SF["w"])
        return
    for k, z in enumerate(KATZE):
        if stufe == 1 and k < 6 or stufe == 2 and k < 2:
            continue
        if f >= SCHMIEGT + 22 and (f - SCHMIEGT) % 24 < 5 and k in BLINZELT:
            z = BLINZELT[k]
        if stufe < 4:
            z = z.replace("k", "w").replace("p", "w")
        if stufe < 3:
            z = z[:8] + "..."
        bild.figur(SX, SY + k, [z], SF)


def extra(bild, f, leer):
    schneekatze(bild, f)
    for t in STUFEN[:3]:                            # es stäubt, wenn die Kinder Schnee anklopfen
        u = f - t
        if 0 <= u < 6:
            for k, dx in enumerate((-2, 0, 9, 11)):
                bild.setze(SX + dx - (u // 2 if k < 2 else -u // 2), 5 + (k % 2) * 3 + u // 3, SF["w"])
    if f < KATER_DA:
        return
    if f < SCHRECK:                                 # der Kater kommt von links
        x = round(-12 + 18 * (f - KATER_DA) / (SCHRECK - KATER_DA))
        bild.figur(x, 6, GEHT[(f // 4) % 2], KF)
    elif f < SCHLEICHT:                             # Buckel
        u = f - SCHRECK
        bild.figur(6 - min(2, u // 2) + ((u // 2) % 2 if u < 12 else 0), 6 - (2 if u < 3 else 0), KATER["buckel"], KF)
    elif f < SCHNUPPERT:                            # Schritt für Schritt näher
        x = round(4 + 12 * (f - SCHLEICHT) / (SCHNUPPERT - SCHLEICHT))
        bild.figur(x, 8, LAUERT[(f // 4) % 2], KF)
    elif f < SCHMIEGT:                              # die Nase wippt
        bild.figur(16 + (f // 4) % 2, 8, KATER["lauert"], KF)
    else:                                           # er sitzt dicht bei ihr und reibt den Kopf
        zeilen = list(SITZT[(f // 8) % 2])
        reibt = (f // 6) % 2
        if f >= SCHMIEGT + 8:                       # die Augen genüsslich zu
            zeilen[2] = zeilen[2].replace("b", "d")
        bild.figur(19, 9, zeilen[3:], KF)
        bild.figur(19 + reibt, 6, zeilen[:3], dict(KF, d=(150, 50, 0)))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 21, y=12, **R), P(10, 21, y=12, haltung="winkt", **R), P(FERTIG, 21, y=12, haltung="jubelt", bewegung="huepfen", **R),
        P(HEIM, 21, y=12, **L), P(HEIM + 22, -6, y=12, **L)),
    fig("kind_gelb", P(0, 44, y=12, **L), P(10, 44, y=12, haltung="winkt", **L), P(FERTIG, 44, y=12, haltung="jubelt", bewegung="huepfen", **L),
        P(HEIM, 44, y=12, **R), P(HEIM + 20, 70, y=12, **R))],
    [eff("ausruf", SCHRECK, 18, 16, 0), eff("frage", SCHNUPPERT + 2, 18, 22, 1), eff("herz", SCHMIEGT + 8, 20, 18, 3), eff("herz", SCHMIEGT + 32, 22, 42, 4)],
    ende=240, hinten=hinten, extra=extra)
