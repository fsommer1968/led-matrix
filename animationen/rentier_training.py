"""Rentier-Training beim Weihnachtsmann: Vor einem verschneiten Hang neben dem Haus des
Weihnachtsmanns (Schneedach, warmes Fenster) stehen drei Rentiere aufrecht nebeneinander, von
vorn gesehen, jedes mit eigenem Schal. Links gibt ein Wichtel mit Trillerpfeife den Takt. Alle
drei turnen synchron: Hampelmann, Kniebeugen, Strecken mit Seitbeugen nach links und rechts, dann
Laufen auf der Stelle. Dabei kommt das dritte (gelber Schal) aus dem Tritt, die Hufe verhaken
sich, es wankt hin und her und kippt seitlich in den Schnee, dass es stiebt. Die beiden anderen
schauen hin – und dann lachen alle: Köpfe wackeln, Mäuler offen, die Läufe am Bauch, der Wichtel
hüpft vor Lachen. Das gestürzte strampelt lachend im Schnee, rappelt sich auf, schüttelt den
Schnee vom Geweih und lacht mit; dann beruhigen sich alle und stehen wieder wie im ersten Bild –
255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; teuer ist jede Spalte, die es im Bild noch nicht gibt. Darum
turnen die drei Rentiere mit genau gleichen Figuren (das zweite und dritte sind Kopien des ersten),
Hang, Himmel und Boden sind waagerechte Streifen, das Haus besteht aus lauter gleichen Spalten,
nur drei Sterne, kein Schneefall. Das Fell ist sehr dunkel gehalten (Braun leuchtet auf den LEDs
sonst orange) und steht vor dem helleren Schneehang statt vor dem Nachthimmel.

0–12     alle stehen, der Wichtel hebt die Pfeife
12–60    Hampelmann (sechsmal)
68–116   Kniebeugen (viermal)
122–156  Strecken, Seitbeuge links, Seitbeuge rechts
160–180  Laufen auf der Stelle; das dritte kommt aus dem Tritt, wankt, kippt in den Schnee
180–188  die anderen schauen hin
188–236  alle lachen; das gestürzte strampelt, steht auf (206–216) und lacht mit
236–255  ausatmen, alle stehen wie im ersten Bild
"""
from basis import B, BRAUN, DUNKELROT, GELB, HAUT, HELLBRAUN, NACHTBLAU, ROT, Bild, dimmen

NAME = "rentier_training"
TITEL = "Rentier-Morgensport"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = NACHTBLAU
GRAT = (150, 160, 200)                         # Oberkante des Hangs hinter den Rentieren
HANG = (82, 92, 138)                           # Hang gedämpft, aber deutlich heller als das Fell
KANTE = (215, 225, 250)                        # Schneedecke vorn
BODEN = (105, 118, 165)
STERN = (255, 240, 200)
STERNE = [(9, 0, 0, 51), (27, 1, 30, 85), (47, 0, 12, 51)]          # x, y, Phase, Periode (teilt 255)
FELL = HELLBRAUN                               # (49,19,0): auf den LEDs Braun, am Bildschirm fast schwarz
LAUF = BRAUN                                   # Hinterläufe noch dunkler
GEWEIH = (205, 180, 145)                       # blass, sonst leuchtet es orange
HUF = (40, 40, 55)
AUGE = (230, 230, 245)
MAUL = DUNKELROT                               # offenes Maul beim Lachen
SCHALS = (ROT, (0, 190, 70), GELB)
WAND = BRAUN                                   # Blockhaus
DACH = (200, 210, 240)
FENSTER = (255, 190, 40)
TUER = (120, 0, 20)
MUETZE = ROT
JACKE = (0, 150, 60)
STIEFEL = (30, 30, 40)
PFEIFE = (200, 205, 220)
TON = (235, 240, 255)

BODEN_Y = 14                                   # Schneekante vorn; die Hufe stehen auf Zeile 13
GRAT_Y = 3
HAUS_X = 56

# ── Rentier, aufrecht von vorn (9 breit, 12 hoch): a Geweih, h Fell, e Auge, m Schnauze (blass),
#    r offenes Maul, s Schal, b Brust (blass), d Läufe, k Hufe
KOPF = ["..a...a..", "..aa.aa..", "...hhh...", "...ehe...", "...mmm...", "...sss..."]
KOPF_LACHT = ["..a...a..", "..aa.aa..", "...hhh...", "...ehe...", "...mrm...", "...sss..."]
ARME = [".hhhbhhh.", ".h.hbh.h.", ".h.hbh.h.", ".k.hhh.k."]
BEINE = ["...d.d...", "...k.k..."]
STEHT = KOPF + ARME + BEINE
HAMPEL = ["..a...a..", "..aa.aa..", "...hhh...", "k..ehe..k", "h..mmm..h", ".h.sss.h.",
          "..hhbhh..", "...hbh...", "...hbh...", "...hhh...", "..d...d..", ".k.....k."]
HALB = ["........."] + KOPF + ["khhhbhhhk", "...hbh...", "...hhh...", "..d...d..", "...k.k..."]
TIEF = ["........."] * 2 + KOPF + ["khhhbhhhk", "...hbh...", "..dhhhd..", "..k...k.."]
STRECK = [".ka...ak.", ".haa.aah.", ".h.hhh.h.", ".h.ehe.h.", ".h.mmm.h.", ".h.sss.h.",
          ".hhhbhhh.", "...hbh...", "...hbh...", "...hhh...", "...d.d...", "...k.k..."]
LAUF_A = KOPF + ARME[:3] + [".k.hhh.h.", "...k.d...", ".....k..."]
LAUF_B = KOPF + ARME[:3] + [".h.hhh.k.", "...d.k...", "...k....."]
VERHAKT = HAMPEL[:9] + ["...hhh...", "....d....", "...k.k..."]     # Hufe über Kreuz, Arme rudern
LACHT = KOPF_LACHT + [".hhhbhhh.", ".h.hbh.h.", "..khbhk..", "...hhh..."] + BEINE
STRAMPELT = LACHT[:10] + ["..d...d..", ".k.....k."]


def rentier_farben(schal):
    return {"a": GEWEIH, "h": FELL, "e": AUGE, "m": HAUT, "r": MAUL, "s": schal, "b": HAUT,
            "d": LAUF, "k": HUF, "w": KANTE}


# ── Wichtel (Blick nach rechts, 6 breit, 9 hoch): m Mütze, w Krempe, h Gesicht, a Auge,
#    p Pfeife, j Jacke, b Stiefel
WICHTEL = ["m.....", ".mm...", ".mmm..", ".www..", ".hha..", ".hhh..", "jjjj..", ".jjj..", ".b.b.."]
WICHTEL_PFEIFT = ["m.....", ".mm...", ".mmm..", ".www..", ".hha..", ".hhhp.", ".jjjj.", ".jjj..",
                  ".b.b.."]                    # die Hand hält die Pfeife am Mund
WICHTEL_LACHT = ["m.....", ".mm...", ".mmm..", ".www..", ".hha..", ".hrh..", ".jjj..", "jjjjj.",
                 ".b.b.."]                     # Maul offen, hält sich den Bauch
WICHTEL_FARBEN = {"m": MUETZE, "w": KANTE, "h": HAUT, "a": (40, 20, 10), "p": PFEIFE, "j": JACKE,
                  "b": STIEFEL, "r": MAUL}
WICHTEL_X = 1

RENTIER_X = (11, 24, 37)                       # linke Kante der 9 breiten Figur

# ── Ablauf ─────────────────────────────────────────────────────────
HAMPEL_VON, HAMPEL_BIS = 12, 60
KNIE_VON, KNIE_BIS = 68, 116
STRECK_VON, STRECK_BIS = 122, 156
LAUF_VON = 160
TRITT = 168                                    # ab hier ist das dritte aus dem Takt
WANKT = 172                                    # Hufe verhakt, wankt
FAELLT = 178                                   # kippt …
LIEGT = 180                                    # … und liegt im Schnee
LACHEN_VON, LACHEN_BIS = 188, 236
AUFSTEHEN = 206                                # das gestürzte rappelt sich auf
STEHT_WIEDER = 216
PFEIFE_HOCH, PFEIFE_RUNTER = 6, 244


def gedreht(zeilen):
    """Figur um 90° im Uhrzeigersinn gedreht (der Kopf zeigt nach rechts)."""
    hoch = len(zeilen)
    return ["".join(zeilen[hoch - 1 - r][c] for r in range(hoch)) for c in range(len(zeilen[0]))]


def zeichnen(bild, x0, y0, zeilen, farben, versatz=None):
    """Figur zeichnen; versatz[zeile] schiebt einzelne Zeilen waagerecht (Kopfwackeln, Kippen)."""
    for dy, zeile in enumerate(zeilen):
        v = versatz[dy] if versatz else 0
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx + v, y0 + dy, farben[c])


def kopf_versatz(dx, zeilen=5):
    return [dx] * zeilen + [0] * 7


def kippen(k):
    """Schräglage: oben k Pixel nach rechts, zu den Füßen hin weniger."""
    return [round(k * (11 - r) / 11) for r in range(12)]


def pfiff(f):
    """Bilder, in denen der Wichtel pfeift (Takt der Übungen)."""
    if HAMPEL_VON - 2 <= f < HAMPEL_VON:
        return True
    if HAMPEL_VON <= f < HAMPEL_BIS:
        return (f - HAMPEL_VON) % 8 < 2
    if KNIE_VON <= f < KNIE_BIS:
        return (f - KNIE_VON) % 12 in (2, 3)
    if STRECK_VON <= f < STRECK_BIS:
        return (f - STRECK_VON) in (0, 1, 4, 5, 14, 15, 24, 25)
    if LAUF_VON <= f < FAELLT:
        return (f - LAUF_VON) % 6 < 2
    return LACHEN_BIS + 2 <= f < LACHEN_BIS + 5                      # Schlusspfiff: Feierabend


def turnen(f):
    """Pose aller drei im Gleichtakt: (Zeilen, Höhe über dem Stand, Zeilenversatz)."""
    if HAMPEL_VON <= f < HAMPEL_BIS:
        if (f - HAMPEL_VON) % 8 < 4:
            return HAMPEL, 1, None
        return STEHT, 0, None
    if KNIE_VON <= f < KNIE_BIS:
        p = (f - KNIE_VON) % 12
        return (HALB if p in (0, 1, 7, 8) else TIEF if p < 7 else STEHT), 0, None
    if STRECK_VON <= f < STRECK_BIS:
        p = f - STRECK_VON
        if p < 4 or 24 <= p < 30:
            return STRECK, 1, None
        if p < 24:                                                   # Seitbeuge links, dann rechts
            q = p - 4 if p < 14 else p - 14
            k = 1 if q in (0, 9) else 2
            return STRECK, 1, kippen(-k if p < 14 else k)
        return STEHT, 0, None
    if LAUF_VON <= f < FAELLT:
        return (LAUF_A if (f - LAUF_VON) // 3 % 2 else LAUF_B), 0, None
    return STEHT, 0, None


def lach_wackeln(f, phase):
    """Kopfwackeln beim Lachen: alle drei Bilder hin und her, am Ende langsamer."""
    if f >= LACHEN_BIS - 8:
        return (1 if (f + phase) // 4 % 2 else 0)
    return (1 if (f + phase) // 3 % 2 else -1)


def rentier(bild, f, nr):
    x0 = RENTIER_X[nr]
    farben = rentier_farben(SCHALS[nr])
    zeilen, hoch, versatz = turnen(f)
    if nr == 2 and TRITT <= f < LACHEN_VON:                          # das dritte: stolpert
        if f < WANKT:                                                # aus dem Tritt
            zeilen = LAUF_B if (f - LAUF_VON) // 3 % 2 else LAUF_A
        elif f < FAELLT:                                             # Hufe verhakt, wankt hin und her
            zeilen, hoch = VERHAKT, 0
            versatz = kippen((1, 1, -1, -1, 2, 2)[f - WANKT])
        elif f < LIEGT:
            zeilen, versatz = VERHAKT, kippen(4 if f == FAELLT else 7)
        else:                                                        # liegt im Schnee
            liegt = gedreht(STEHT)
            zeichnen(bild, x0 + 3, 7, liegt, farben)        # halb im Schnee
            return
    if nr == 2 and LACHEN_VON <= f < STEHT_WIEDER:
        if f < AUFSTEHEN:                                            # strampelt lachend im Schnee
            liegt = gedreht(STRAMPELT if f // 3 % 2 else LACHT)
            zeichnen(bild, x0 + 3, 7 - (f // 3 % 2), liegt, farben)
            return
        k = 5 if f < AUFSTEHEN + 4 else 2 if f < AUFSTEHEN + 8 else 1
        zeichnen(bild, x0, BODEN_Y - 12, LACHT, farben, kippen(k))
        return
    if LIEGT <= f < LACHEN_VON and nr < 2:                           # schauen zum gestürzten
        zeilen, versatz = STEHT, kopf_versatz(1)
    if LACHEN_VON <= f < LACHEN_BIS:
        zeilen = LACHT
        versatz = kopf_versatz(lach_wackeln(f, nr))
        hoch = 1 if (f + nr * 2) // 3 % 4 == 0 else 0                # hüpft vor Lachen
    zeichnen(bild, x0, BODEN_Y - 12 - hoch, zeilen, farben, versatz)
    if nr == 2 and STEHT_WIEDER <= f < STEHT_WIEDER + 8:              # Schnee fällt vom Geweih
        a = f - STEHT_WIEDER
        if a < 3:
            for dx in (2, 6):
                bild.setze(x0 + dx + versatz[0], BODEN_Y - 12 - hoch, KANTE)
        else:
            bild.setze(x0 - 1 - a // 2, BODEN_Y - 12 + a, KANTE)
            bild.setze(x0 + 9 + a // 2, BODEN_Y - 11 + a, KANTE)


def wichtel(bild, f):
    y = BODEN_Y - 9
    if LACHEN_VON + 2 <= f < LACHEN_BIS - 4:                          # lacht mit
        zeichnen(bild, WICHTEL_X, y - (f // 3 % 2), WICHTEL_LACHT, WICHTEL_FARBEN)
        return
    hat_pfeife = PFEIFE_HOCH <= f < PFEIFE_RUNTER and not (LIEGT <= f < LACHEN_BIS)
    zeichnen(bild, WICHTEL_X, y, WICHTEL_PFEIFT if hat_pfeife else WICHTEL, WICHTEL_FARBEN)
    if hat_pfeife and pfiff(f):                                      # Triller: zwei Tonstriche
        bild.setze(WICHTEL_X + 6, y + 5, TON)
        bild.setze(WICHTEL_X + 7, y + 4, dimmen(TON, 0.6))


def stieben(bild, f, start, x):
    """Schnee stiebt beim Sturz hoch und fällt wieder: fünf Punkte, zehn Bilder."""
    a = f - start
    if not 0 <= a < 10:
        return
    for vx, vy in ((-1.1, 1.0), (-0.6, 1.5), (0.2, 1.8), (0.7, 1.4), (1.2, 1.0)):
        y = BODEN_Y - 1 - (vy * a - 0.17 * a * a)
        if y <= BODEN_Y - 1:
            bild.setze(x + vx * a, y, KANTE if a < 6 else BODEN)


def haus(bild):
    """Blockhaus des Weihnachtsmanns am rechten Rand: verschneites Dach in zwei Stufen, zwei warme
    Fenster (gleiche Spaltenpaare, das zweite kostet fast nichts)."""
    bild.rechteck(HAUS_X + 2, 2, B - HAUS_X - 2, 2, DACH)
    bild.rechteck(HAUS_X - 1, 4, B - HAUS_X + 1, 2, DACH)
    bild.rechteck(HAUS_X, 6, B - HAUS_X, BODEN_Y - 6, WAND)
    for dx in (2, 5):
        bild.rechteck(HAUS_X + dx, 8, 2, 2, FENSTER)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(0, GRAT_Y, B, 1, GRAT)
        bild.rechteck(0, GRAT_Y + 1, B, BODEN_Y - GRAT_Y - 1, HANG)
        haus(bild)
        wichtel(bild, f)
        for nr in range(3):
            rentier(bild, f, nr)
        bild.rechteck(0, BODEN_Y, B, 1, KANTE)
        bild.rechteck(0, BODEN_Y + 1, B, 1, BODEN)
        stieben(bild, f, LIEGT, RENTIER_X[2] + 8)
        liste.append(bild)
    return liste
