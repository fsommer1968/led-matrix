"""Lichterkette entwirren: In der Weihnachtsstube steht links das Sofa, daneben die rote
Weihnachtskiste, rechts wartet ein kahler Christbaum, an der Wand dazwischen die Steckdose. Papa
holt das Kabelknäuel aus der Kiste, schüttelt es ratlos und zieht am Ende – dabei dreht er sich
und dreht sich, und Windung um Windung läuft die Kette von unten nach oben um ihn herum, bis er
als grüner Kegel mit dunklen Birnchen dasteht; zuletzt hüpft ihm der Stern vom Kettenende auf den
Kopf. Verdutzt hüpft er zur Steckdose, der Stecker rutscht hinein, und Papa leuchtet selbst wie ein
Christbaum: bunte Birnchen laufen, der Stern strahlt, die Stube glüht warm. Beim Freudenhüpfer
fällt der Stecker heraus, Papa wirbelt sich aus der Kette, trägt das Knäuel zurück und legt es in
die Kiste – 255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Dielen, Sofa, Kiste und Baum aus
wenigen gleichen Spalten, Papa fünf Spalten breit, die Birnchen nur in jeder dritten Spalte.
"""
import math

from basis import (BLAU, GELB, GOLD, HAUT, HELLBLAU, HELLBRAUN, ORANGE, PINK, ROT, WEISS, Bild,
                   dimmen, mischen)

NAME = "lichterkette_entwirren"
TITEL = "Papa entwirrt die Lichterkette"
MODELL = "Opus 5.5 hoch"

WAND = (10, 6, 26)                             # dunkle Stube (wie vorlesen)
WAND_WARM = (34, 14, 30)                       # die Stube glüht, solange Papa leuchtet
DIELE = HELLBRAUN                              # sehr dunkles Holz (leuchtet sonst orange)
SOFA = (0, 38, 105)
KISTE = (150, 0, 20)
KISTE_RAND = GOLD
TANNE = (0, 85, 30)
STAMM = (49, 19, 0)
FUSS = (150, 0, 20)
DOSE = (150, 150, 170)                         # Steckdose
STECKER = (225, 225, 235)
KABEL = (0, 110, 30)                           # die Kette: grünes Kabel
HAAR = (82, 46, 10)
AUGE = (50, 25, 10)
MUND = (150, 0, 20)
PULLI = (0, 60, 200)                           # blauer Pulli (das Kabel ist grün)
HOSE = (60, 60, 80)
SCHUH = (20, 20, 20)
BIRNEN = [ROT, GELB, BLAU, PINK, ORANGE, HELLBLAU]

X_START, X_DOSE = 24, 34                       # Papa (Mitte): an der Kiste, an der Steckdose
KISTE_X, KISTE_B = 12, 8
KNAEUEL_KISTE = (16, 9)
DOSE_X = 41
BAUM_X = 56

# Kegel, zu dem Papa eingewickelt wird: Zeile → halbe Breite (von unten nach oben gewickelt)
KEGEL = [(13, 4), (12, 4), (11, 3), (10, 3), (9, 3), (8, 2), (7, 2), (6, 2), (5, 2)]

# ── Ablauf ─────────────────────────────────────────────────────────
NEHMEN = (20, 35)                              # holt das Knäuel aus der Kiste
SCHUETTELN = (35, 55)
WICKELN = (55, 127)                            # neun Windungen à 8 Bilder
STERN_FLUG = (127, 137)
VERDUTZT = (137, 145)
HUEPFEN = (145, 160)                           # fünf Hüpfer à 3 Bilder zur Steckdose
AN = 161                                       # Stecker drin: Licht an
FREUDE = (205, 211)                            # Freudenhüpfer, der Stecker fällt heraus
ABWICKELN = (211, 231)
ZURUECK = (231, 245)
ABLEGEN = (245, 255)

# Papa, fünf Spalten, Mitte = Spalte 2, Zeilen 2 bis 13. h Haar, s Haut, a Auge, m Mund,
# j Pulli, p Hose, k Schuh
VORN = [".hhh.", ".asa.", ".sss.", "jjjjj", "jjjjj", "jjjjj", "jjjjj", "sjjjs",
        ".ppp.", ".ppp.", ".p.p.", "kk.kk"]
VORN_HAELT = [".hhh.", ".asa.", ".sss.", "jjjjj", "jjjjj", "jjjjj", "jsssj", "jjjjj",
              ".ppp.", ".ppp.", ".p.p.", "kk.kk"]
HINTEN = [".hhh.", ".hhh.", ".sss.", "jjjjj", "jjjjj", "jjjjj", "jjjjj", "jjjjj",
          ".ppp.", ".ppp.", ".p.p.", "kk.kk"]
# von der Seite (Blick nach rechts), die Arme halten das Knäuel vor sich
SEITE = [[".hhh..", ".hsa..", ".hss..", ".jjj..", ".jjj..", ".jjjjs", ".jjj..", ".jjj..",
          ".ppp..", ".ppp..", ".p.p..", ".k.kk."],
         [".hhh..", ".hsa..", ".hss..", ".jjj..", ".jjj..", ".jjjjs", ".jjj..", ".jjj..",
          ".ppp..", ".ppp..", "..pp..", "..kk.."]]


def papa(bild, cx, zeilen, farben, links=False, y0=2):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(cx - (dx - 2) if links else cx + (dx - 2), y0 + dy, farben[c])


def birnchen(zeile, halb):
    """Birnchen einer Kegelzeile: jede dritte Spalte, von Zeile zu Zeile versetzt."""
    return [dx for dx in range(-halb, halb + 1) if (dx + zeile) % 3 == 0]


def kegel(bild, cx, reihen, an, f, y_auf=0):
    for i, (y, halb) in enumerate(KEGEL[:reihen]):
        bild.rechteck(cx - halb, y - y_auf, 2 * halb + 1, 1, KABEL)
        for dx in birnchen(y, halb):
            k = ((dx + 6) // 3 + y) % len(BIRNEN)
            if an is None:
                farbe = dimmen(BIRNEN[k], 0.3)
            elif an:
                farbe = WEISS                          # Aufblitzen beim Einstecken
            else:
                farbe = BIRNEN[(k + f // 3) % len(BIRNEN)]
            bild.setze(cx + dx, y - y_auf, farbe)


def knaeuel(bild, x, y, r, f, wackeln=False):
    """Kabelknäuel: grüne Kugel mit abstehenden Schlaufen und dunklen Birnchen."""
    if r <= 0:
        return
    if wackeln:
        x += (-1, 0, 1, 0)[(f // 2) % 4]
    bild.kreis(x, y, r, KABEL)
    if r >= 1.5:
        for dx, dy in ((-r - 1, -1), (r + 1, 1), (0, -r - 1)):
            bild.setze(x + dx, y + dy, KABEL)
        for k, (dx, dy) in enumerate(((-1, 0), (1, -1), (0, 1))):
            bild.setze(x + dx, y + dy, dimmen(BIRNEN[k], 0.3))


def stern(bild, x, y, farbe):
    bild.setze(x, y, farbe)
    bild.rechteck(x - 1, y + 1, 3, 1, farbe)


def bilder():
    liste = []
    for f in range(255):
        an = f >= AN and f < FREUDE[0] + 2
        bild = Bild(WAND_WARM if an else WAND)
        bild.rechteck(0, 14, 64, 2, DIELE)
        # Sofa, Kiste, Steckdose, kahler Baum
        bild.rechteck(0, 6, 2, 8, SOFA)
        bild.rechteck(2, 10, 5, 4, SOFA)
        bild.rechteck(7, 8, 2, 6, SOFA)
        bild.rechteck(DOSE_X, 11, 2, 2, DOSE)
        for y in range(2, 13):
            halb = (y - 1) // 3 + (y % 3 == 0)
            bild.rechteck(BAUM_X - halb, y, 2 * halb + 1, 1, TANNE)
        bild.setze(BAUM_X, 13, STAMM)
        bild.rechteck(BAUM_X - 1, 13, 1, 1, FUSS)
        bild.rechteck(BAUM_X + 1, 13, 1, 1, FUSS)

        farben = {"h": HAAR, "s": HAUT, "a": AUGE, "m": MUND, "j": PULLI, "p": HOSE, "k": SCHUH}
        knaeuel_ort = None                       # (x, y, r, wackeln)
        cx = X_START
        if f < NEHMEN[0]:                                            # steht vor der Kiste
            papa(bild, cx, VORN, farben)
            knaeuel_ort = (*KNAEUEL_KISTE, 2.5, False)
        elif f < NEHMEN[1]:                                          # holt das Knäuel heraus
            t = (f - NEHMEN[0]) / (NEHMEN[1] - NEHMEN[0])
            papa(bild, cx, SEITE[0], farben, links=True)
            hx, hy = cx - 4, 7
            knaeuel_ort = (round(KNAEUEL_KISTE[0] + (hx - KNAEUEL_KISTE[0]) * t),
                           round(KNAEUEL_KISTE[1] + (hy - KNAEUEL_KISTE[1]) * t - 2 * math.sin(math.pi * t)),
                           2.5, False)
        elif f < SCHUETTELN[1]:                                      # schüttelt ratlos
            papa(bild, cx, VORN_HAELT, farben)
            knaeuel_ort = (cx, 8, 2.5, True)
        elif f < WICKELN[1]:                                         # dreht sich ein
            t = f - WICKELN[0]
            reihen = t // 8
            ansicht = (t // 2) % 4
            r = 2.5 * (1 - reihen / 9)
            if ansicht == 0:
                papa(bild, cx, SEITE[0], farben)
                knaeuel_ort = (cx + 4, 7, r, False)
            elif ansicht == 1:
                papa(bild, cx, VORN_HAELT, farben)
                knaeuel_ort = (cx, 8, r, False)
            elif ansicht == 2:
                papa(bild, cx, SEITE[0], farben, links=True)
                knaeuel_ort = (cx - 4, 7, r, False)
            else:
                papa(bild, cx, HINTEN, farben)
            kegel(bild, cx, reihen, None, f)
            if knaeuel_ort and reihen < 9:                           # Strang vom Knäuel zur Windung
                y, halb = KEGEL[reihen]
                seite = 1 if knaeuel_ort[0] >= cx else -1
                bild.linie(knaeuel_ort[0], knaeuel_ort[1], cx + seite * halb, y, KABEL)
        else:
            reihen, y_auf, licht, stecker, stern_ort = 9, 0, None, None, (cx, 1)
            augen = ".asa."
            if f < STERN_FLUG[1]:
                t = (f - STERN_FLUG[0]) / (STERN_FLUG[1] - STERN_FLUG[0])
                stern_ort = (round(cx + 3 - 3 * t), round(8 - 7 * t - 3 * math.sin(math.pi * t)))
                stecker = cx + 6
            elif f < VERDUTZT[1]:
                augen = ".aas." if (f // 3) % 2 else ".saa."
                stecker = cx + 6
            elif f < HUEPFEN[1]:
                t = f - HUEPFEN[0]
                cx = X_START + 2 * (t // 3) + (1 if t % 3 else 0)
                y_auf = 1 if t % 3 == 1 else 0
                stecker = cx + 6
            elif f < ABWICKELN[0]:
                cx = X_DOSE
                licht = (f < AN + 2) if f >= AN else None
                if FREUDE[0] <= f < FREUDE[1]:
                    y_auf = 1 if f - FREUDE[0] in (1, 2, 3) else 0
                if f >= AN and f < FREUDE[0] + 2:
                    licht = f < AN + 2
                    stecker = "drin"
                else:
                    licht = None
                    stecker = DOSE_X - 1
            if f >= ABWICKELN[0]:
                cx = X_DOSE if f < ZURUECK[0] else X_START + round((X_DOSE - X_START) * (1 - (f - ZURUECK[0]) / (ZURUECK[1] - ZURUECK[0])))
            if f < ABWICKELN[0]:
                farben["a"] = AUGE
                kopf = [".hhh.", augen, ".sms." if licht is not None and not licht else ".sss."]
                papa(bild, cx, kopf, farben, y0=2 - y_auf)
                kegel(bild, cx, reihen, licht, f, y_auf)
                hell = licht is not None
                stern(bild, cx if f >= STERN_FLUG[1] else stern_ort[0], stern_ort[1] - (y_auf if f >= STERN_FLUG[1] else 0),
                      (GELB if (f // 4) % 3 else WEISS) if hell else dimmen(GELB, 0.4))
                if stecker == "drin":
                    bild.rechteck(cx + 5, 13, DOSE_X - cx - 5, 1, KABEL)
                    bild.setze(DOSE_X - 1, 12, KABEL)
                    bild.setze(DOSE_X, 12, STECKER)
                elif stecker is not None:
                    bild.rechteck(cx + 5, 13, max(0, stecker - cx - 5), 1, KABEL)
                    bild.rechteck(stecker, 13, 2, 1, STECKER)
            elif f < ABWICKELN[1]:                                   # wirbelt sich heraus
                t = f - ABWICKELN[0]
                reihen = max(0, 9 - (t * 9) // 18)
                ansicht = (t // 1) % 4
                zeilen = [SEITE[0], VORN_HAELT, SEITE[0], HINTEN][ansicht]
                papa(bild, cx, zeilen, farben, links=ansicht == 2)
                kegel(bild, cx, reihen, None, f)
                knaeuel_ort = (cx + 4, 7, 2.5 * (1 - reihen / 9), False)
            elif f < ZURUECK[1]:                                     # trägt das Knäuel zurück
                papa(bild, cx, SEITE[(f // 2) % 2], farben, links=True)
                knaeuel_ort = (cx - 4, 7, 2.5, False)
            else:                                                    # legt es in die Kiste
                t = (f - ABLEGEN[0] + 1) / (ABLEGEN[1] - ABLEGEN[0])
                papa(bild, cx, SEITE[0], farben, links=True)
                hx, hy = cx - 4, 7
                knaeuel_ort = (round(hx + (KNAEUEL_KISTE[0] - hx) * t),
                               round(hy + (KNAEUEL_KISTE[1] - hy) * t - 2 * math.sin(math.pi * t)),
                               2.5, False)
        if knaeuel_ort:
            knaeuel(bild, knaeuel_ort[0], knaeuel_ort[1], knaeuel_ort[2], f, knaeuel_ort[3])
        bild.rechteck(KISTE_X, 10, KISTE_B, 4, KISTE)                # Kiste vor dem Knäuel
        bild.rechteck(KISTE_X, 10, KISTE_B, 1, KISTE_RAND)
        liste.append(bild)
    return liste
