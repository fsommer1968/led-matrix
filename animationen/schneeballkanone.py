"""Schneeballkanone: Links bauen zwei Kinder aus einem Brett und einem Eimer eine Wippe – das Kind
mit der roten Mütze stülpt den Eimer um, zusammen tragen sie das Brett heran und legen es darüber.
Das rote Kind formt einen großen Schneeball und legt ihn auf das untere Ende. Das Kind mit der
pinken Mütze nimmt Anlauf aus der Hocke und springt auf das hochstehende Ende: Die Wippe schnellt
herum, der Schneeball fliegt in hohem Bogen über das ganze Bild und trifft den Schneemann rechts
genau am Hut. Der Schnee stiebt, der Hut fliegt hoch, kreist sich drehend durch die Luft und landet
wieder schief auf dem Kopf. Die Kinder jubeln, der Schneemann staunt erst und grinst dann breit;
zum Schluss tragen die Kinder das Brett zurück und stellen den Eimer wieder auf. Kein Text –
255 Bilder.

0–12     das rote Kind stülpt den Eimer um (Hocke, Eimer kippt in zwei Stufen)
12–32    es geht zum Brett, beide bücken sich und heben es an
32–60    sie tragen es nach links und legen es über den Eimer (linkes Ende unten)
60–96    das rote Kind kniet und formt den Schneeball (wächst in drei Stufen), legt ihn aufs Brett
100–114  das pinke Kind geht in die Hocke und springt auf das hohe Ende
114–117  die Wippe schnellt herum; 117–150 der Ball fliegt im Bogen nach rechts
150–193  Treffer am Hut: Schnee stiebt, der Hut fliegt hoch, kreist zweimal gedreht, landet schief
150–194  die Kinder jubeln und hüpfen; der Schneemann staunt (150–193) und grinst (193–248)
194–230  die Kinder heben das Brett vom Eimer, tragen es zurück und legen es ab
230–250  das rote Kind geht zum Eimer und stellt ihn wieder auf

Die Runde schließt ohne Sprung: Das letzte Bild zeigt wieder den aufrechten Eimer, das Brett liegt
daneben im Schnee, die Kinder stehen an ihren Plätzen; der Hut sitzt vorher und nachher gleich
schief. Die Sterne funkeln im Takt von 51 und 85 Bildern (Teiler von 255).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Horizont und Schneefeld als waagerechte Bänder (gleiche
Spalten), drei Sterne, eine schmale Mondsichel, kein Schneefall, die Kinder drei
Spalten breit. Brett und Hut sehr dunkles Braun (leuchtet sonst orange): das Brett liegt immer auf
dem helleren Schneefeld, der Hut vor dem fast schwarzen Nachthimmel und mit rotem Hutband.
"""
import math

from basis import B, GELB, HAUT, HELLBRAUN, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "schneeballkanone"
TITEL = "Die Schneeballkanone"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (125, 138, 190)                        # Horizont: nur etwas heller als das Feld (der Kopf hebt sich ab)
FELD = (78, 90, 140)                           # Schneefeld, gedämpft (große Fläche)
SCHNEEMANN = (235, 240, 255)
KOHLE = (25, 25, 40)
MOEHRE = ORANGE
SCHAL = (0, 160, 60)
BRETT = HELLBRAUN                              # Holz sehr dunkel (Farbregel)
HUT = (60, 24, 2)                              # Braun sehr dunkel, Stufe 7 von 31
HUTBAND = (220, 0, 0)
EIMER = (40, 90, 230)
EIMER_RAND = (120, 170, 255)
HENKEL = (150, 150, 170)
BALL = WEISS
MOND = (240, 230, 175)
STERN = (255, 240, 200)
STERNE = [(19, 1, 0, 51), (33, 4, 20, 85), (47, 1, 37, 51)]           # x, y, Phase, Periode (teilen 255)
AUGE = (50, 25, 10)
HOSE = (40, 40, 85)

KIND_A = {"m": ROT, "h": HAUT, "a": AUGE, "j": (0, 110, 255), "b": HOSE, "g": GELB}
KIND_B = {"m": PINK, "h": HAUT, "a": AUGE, "j": (0, 190, 70), "b": HOSE, "g": ORANGE}

# ── Kinder (Blick nach rechts, Körper in den Spalten 1–3, unten bündig) ──
STEHT = [".mmm.", ".hha.", ".jjj.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]
GEHT = [STEHT, STEHT[:-1] + ["..b.."]]
TRAGT = [[".mmm.", ".hha.", ".jjj.", ".jjjg", ".jjj.", ".bbb.", beine] for beine in (".b.b.", "..b..")]
HOCKE = [".mmm.", ".hha.", ".jjj.", ".jjjg", ".bbb."]                # Hand eine Zeile über dem Boden
KNIET = [[".mmm.", ".hha.", ".jjjg", "bbbb."], [".mmm.", ".hhag", ".jjj.", "bbbb."]]
SPRUNG = [".mmm.", ".hha.", "gjjjg", ".jjj.", ".jjj.", ".bbb.", "b...b"]
JUBEL = ["g...g", "jmmmj", ".hha.", ".jjj.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]

# ── Wippe ──────────────────────────────────────────────────────────
DREH_X, DREH_Y = 14, 12                        # Brettmitte auf dem umgestülpten Eimer
HALB = 7                                       # Brett 15 Pixel lang
LIEGT_X = 18                                   # Brett liegt anfangs von 18 bis 32 im Schnee
EIMER_X = 12                                   # Eimer in den Spalten 12–16
EIMER_AUF = [(11, ".ggg."), (12, "g...g"), (13, "rrrrr"), (14, ".eee."), (15, ".eee.")]
EIMER_KIPP = [(13, "rr..."), (14, "reeee"), (15, "reeee")]
EIMER_AB = [(13, ".eee."), (14, ".eee."), (15, "rrrrr")]

# ── Schneemann (Mitte x = 57) ──────────────────────────────────────
SM_X = 54                                      # linke Spalte des Körpers (7 breit)
KOERPER = [(11, ".kkkkk."), (12, "wkwwwws"), (13, "wkwmwws"), (14, "wwwwwws"), (15, ".wwmws.")]
KOPF = [(6, "..www.."), (7, ".wawaw."), (8, "nnwwww."), (9, ".wwwww."), (10, "..www..")]
MUND = {"normal": [(9, ".wmmmw.")],                                     # gerader Mund
        "staunt": [(9, ".wwmww.")],                                     # kleines O
        "grinst": [(9, ".mwwwm."), (10, "..mmm..")]}                    # Mundwinkel hoch
# Hut: gerade (zum Drehen im Flug, Mitte zwischen Zeile 1 und 2, Spalte 3) und schief in Ruhe
HUT_FORM = ["..ccc..", "..ccc..", "..rrr..", ".ccccc."]
HUT_RUHE = [(2, "...ccc."), (3, "..ccc.."), (4, "..rrr.."), (5, "cccc..."), (6, "....cc.")]
HUT_MITTE = (57.5, 4.0)                        # Ruhelage der Hutmitte (für die Flugbahn)
HUT_SCHIEF = 0.4                               # ungefähre Neigung der Ruhelage (im Uhrzeigersinn)

# ── Zeitplan ───────────────────────────────────────────────────────
SPRUNG_AB, LANDET, LOS, TREFFER = 104, 114, 117, 150
HUT_FLUG = 43                                  # Bilder vom Treffer bis zur Landung
START = (8, 7)                                 # Ballmitte beim Abschuss
ZIEL = (55, 3)                                 # Ballmitte beim Treffer (links an der Hutkrone)


def brett_y(x, d):
    """Höhe des Bretts auf dem Eimer in Spalte x; d > 0: linkes Ende unten."""
    return round(DREH_Y + d * (DREH_X - x) / HALB + 1e-9)


def wippe(f):
    """Neigung d der Wippe (nur solange das Brett auf dem Eimer liegt)."""
    if f < LANDET:
        return 3
    if f < LOS:
        return [3, 1, -1][f - LANDET]
    return -3


def zeichne(bild, x0, y_unten, zeilen, farben, links=False):
    """Kind mit Körper ab Spalte x0 (drei breit), Füße auf Zeile y_unten; links: Blick nach links."""
    y0 = y_unten - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                x = x0 - 1 + (4 - dx if links else dx)
                bild.setze(x, y0 + dy, farben[c])


def zeilen_bild(bild, x0, zeilen, farben):
    for y, zeile in zeilen:
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, y, farben[c])


def ball(bild, x, y, gross=3):
    x, y = round(x), round(y)
    if gross == 1:
        bild.setze(x, y, BALL)
    elif gross == 2:
        bild.rechteck(x - 1, y, 2, 2, BALL)
    else:
        bild.rechteck(x - 1, y - 1, 3, 3, BALL)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(x + dx, y + dy, dimmen(BALL, 0.7))


def hut(bild, cx, cy, winkel):
    """Gedrehter Hut um (cx, cy): jedes Zielpixel holt seine Farbe aus der geraden Form (keine Lücken)."""
    s, c = math.sin(winkel), math.cos(winkel)
    for y in range(math.floor(cy) - 4, math.floor(cy) + 5):
        for x in range(math.floor(cx) - 4, math.floor(cx) + 5):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            sx, sy = math.floor(dx * c + dy * s + 3.5), math.floor(-dx * s + dy * c + 2)
            if 0 <= sy < 4 and 0 <= sx < 7 and HUT_FORM[sy][sx] != ".":
                bild.setze(x, y, HUT if HUT_FORM[sy][sx] == "c" else HUTBAND)


def hut_bahn(t):
    """Hutmitte und Drehwinkel t Bilder nach dem Treffer (Schleife über dem Kopf, dann Landung)."""
    punkte = [HUT_MITTE, (59, 1.5), (57, 0.5), (53, 0.5), (49.5, 2), (49.5, 4.5), (52.5, 5),
              (55.5, 3), (57.5, 1), HUT_MITTE]
    u = min(1.0, t / HUT_FLUG)
    g = (1 - math.cos(math.pi * u)) / 2 * 0.15 + u * 0.85           # sanft ab- und auslaufend
    s = g * (len(punkte) - 1)
    i = min(len(punkte) - 2, int(s))
    a = s - i
    p0, p1, p2, p3 = (punkte[max(0, i - 1)], punkte[i], punkte[i + 1], punkte[min(len(punkte) - 1, i + 2)])
    lage = tuple(0.5 * (2 * q1 + (-q0 + q2) * a + (2 * q0 - 5 * q1 + 4 * q2 - q3) * a * a
                        + (-q0 + 3 * q1 - 3 * q2 + q3) * a ** 3) for q0, q1, q2, q3 in zip(p0, p1, p2, p3))
    winkel = HUT_SCHIEF + 4 * math.pi * (1 - (1 - u) ** 2)           # zwei Drehungen, zuletzt langsamer
    return lage, winkel


def flugbahn(t):
    """Ballmitte t Bilder nach dem Abschuss: hoher Bogen, Scheitel kurz unter dem oberen Rand."""
    s = t / (TREFFER - LOS)
    h = 2 + math.sqrt(3)                                              # Scheitel bei y = 1
    x = START[0] + (ZIEL[0] - START[0]) * s
    y = START[1] + (ZIEL[1] - START[1]) * s - 4 * h * s * (1 - s)
    return x, y


def schneemann(bild, f):
    farben = {"w": SCHNEEMANN, "s": SCHNEEMANN, "k": SCHAL, "m": KOHLE, "a": KOHLE, "n": MOEHRE}
    zeilen_bild(bild, SM_X, KOERPER, farben)
    zeilen_bild(bild, SM_X, KOPF, farben)
    if TREFFER <= f < TREFFER + HUT_FLUG:
        zeilen_bild(bild, SM_X, MUND["staunt"], farben)
    elif TREFFER + HUT_FLUG <= f < 248:
        zeilen_bild(bild, SM_X, MUND["grinst"], farben)
    else:
        zeilen_bild(bild, SM_X, MUND["normal"], farben)
    if TREFFER <= f < TREFFER + HUT_FLUG:
        (cx, cy), w = hut_bahn(f - TREFFER)
        hut(bild, cx, cy, w)
    else:
        zeilen_bild(bild, SM_X, HUT_RUHE, {"c": HUT, "r": HUTBAND})


def kulisse(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    for x, y in ((4, 1), (3, 2), (3, 3), (4, 4)):                    # schmale Mondsichel
        bild.setze(x, y, MOND)
    bild.rechteck(0, 9, B, 1, KANTE)
    bild.rechteck(0, 10, B, 6, FELD)


def eimer(bild, f):
    if f < 8 or f >= 248:
        form = EIMER_AUF
    elif f < 10 or 244 <= f < 248:
        form = EIMER_KIPP
    else:
        form = EIMER_AB
    zeilen_bild(bild, EIMER_X, form, {"e": EIMER, "r": EIMER_RAND, "g": HENKEL})


def brett(bild, f):
    """Brett: liegt im Schnee, wird getragen (waagerecht) oder liegt als Wippe auf dem Eimer."""
    if f < 32:                                                       # liegt im Schnee, wird angehoben
        bild.rechteck(LIEGT_X, 15 - max(0, f - 28), 2 * HALB + 1, 1, BRETT)
        return
    if f >= 226:                                                     # zurück in den Schnee legen
        bild.rechteck(LIEGT_X, 12 + min(3, f - 226), 2 * HALB + 1, 1, BRETT)
        return
    if f < 54:                                                       # nach links tragen
        bild.rechteck(LIEGT_X - (f - 32) // 2, 12, 2 * HALB + 1, 1, BRETT)
        return
    if f < 60:                                                       # auf den Eimer legen
        d = (f - 54) * 3 / 5
    elif f < 194:
        d = wippe(f)
    elif f < 200:
        d = -3
    elif f < 204:                                                    # vom Eimer heben (waagerecht)
        d = -3 + (f - 199) * 3 / 4
    else:                                                            # nach rechts tragen
        x0 = min(LIEGT_X, DREH_X - HALB + (f - 204) // 2)
        bild.rechteck(x0, 12, 2 * HALB + 1, 1, BRETT)
        return
    for x in range(DREH_X - HALB, DREH_X + HALB + 1):
        bild.setze(x, brett_y(x, d), BRETT)


def kind_a(bild, f):
    if f < 6:
        zeichne(bild, 9, 15, STEHT, KIND_A)
    elif f < 12:
        zeichne(bild, 9, 15, HOCKE, KIND_A)
    elif f < 24:
        zeichne(bild, 9 + (f - 12) // 2, 15, GEHT[(f // 2) % 2], KIND_A)
    elif f < 28:
        zeichne(bild, 15, 15, HOCKE, KIND_A)
    elif f < 32:
        zeichne(bild, 15, 15, TRAGT[0], KIND_A)
    elif f < 54:
        zeichne(bild, 15 - (f - 32) // 2, 15, TRAGT[(f // 2) % 2], KIND_A)
    elif f < 60:
        zeichne(bild, 4, 15, TRAGT[0] if f < 57 else HOCKE, KIND_A)
    elif f < 66:
        zeichne(bild, 4 - (f - 60) // 2, 15, GEHT[(f // 2) % 2], KIND_A)
    elif f < 92:
        zeichne(bild, 1, 15, KNIET[(f // 3) % 2], KIND_A)
    elif f < 98:
        zeichne(bild, 2, 15, TRAGT[0], KIND_A)
    elif f < 150:
        zeichne(bild, 1, 15, STEHT, KIND_A)
    elif f < 194:
        hopp = 1 if (f - 150) % 8 < 3 else 0
        zeichne(bild, 1, 15 - hopp, JUBEL if (f - 150) % 8 < 5 else STEHT, KIND_A)
    elif f < 200:
        zeichne(bild, 1 + (f - 194) // 2, 15, GEHT[(f // 2) % 2], KIND_A)
    elif f < 204:
        zeichne(bild, 4, 15, TRAGT[0], KIND_A)
    elif f < 226:
        zeichne(bild, 4 + (f - 204) // 2, 15, TRAGT[(f // 2) % 2], KIND_A)
    elif f < 230:
        zeichne(bild, 15, 15, HOCKE, KIND_A)
    elif f < 242:
        zeichne(bild, 15 - (f - 230) // 2, 15, GEHT[(f // 2) % 2], KIND_A, links=True)
    elif f < 250:
        zeichne(bild, 9, 15, HOCKE, KIND_A)
    else:
        zeichne(bild, 9, 15, STEHT, KIND_A)


def kind_b(bild, f):
    if f < 24:
        zeichne(bild, 34, 15, STEHT, KIND_B, links=True)
    elif f < 28:
        zeichne(bild, 34, 15, HOCKE, KIND_B, links=True)
    elif f < 32:
        zeichne(bild, 34, 15, TRAGT[0], KIND_B, links=True)
    elif f < 54:
        zeichne(bild, 34 - (f - 32) // 2, 15, TRAGT[(f // 2) % 2], KIND_B, links=True)
    elif f < 60:
        zeichne(bild, 23, 15, STEHT, KIND_B, links=True)
    elif f < 66:
        zeichne(bild, 23 + (f - 60) // 2, 15, GEHT[(f // 2) % 2], KIND_B)
    elif f < 100:
        zeichne(bild, 26, 15, STEHT, KIND_B, links=True)
    elif f < SPRUNG_AB:
        zeichne(bild, 26, 15, HOCKE, KIND_B, links=True)
    elif f < LANDET:                                                 # Sprung aufs hohe Ende
        s = (f - SPRUNG_AB) / (LANDET - SPRUNG_AB)
        x = round(26 + (19 - 26) * s)
        y = round(15 + (8 - 15) * s - 14 * s * (1 - s))
        zeichne(bild, x, y, SPRUNG, KIND_B, links=True)
    elif f < 152:                                                    # steht auf dem Brett
        zeichne(bild, 19, brett_y(19, wippe(f)) - 1, HOCKE if f < LOS + 2 else STEHT, KIND_B,
                links=f < LOS + 6)
    elif f < 158:                                                    # springt hinunter
        s = (f - 152) / 6
        zeichne(bild, round(19 + 4 * s), round(13 + 2 * s - 6 * s * (1 - s)), SPRUNG, KIND_B)
    elif f < 194:
        hopp = 1 if (f - 154) % 8 < 3 else 0
        zeichne(bild, 23, 15 - hopp, JUBEL if (f - 154) % 8 < 5 else STEHT, KIND_B)
    elif f < 200:
        zeichne(bild, 23, 15, STEHT, KIND_B, links=True)
    elif f < 204:
        zeichne(bild, 23, 15, TRAGT[0], KIND_B, links=True)
    elif f < 226:
        zeichne(bild, 23 + (f - 204) // 2, 15, TRAGT[(f // 2) % 2], KIND_B, links=True)
    elif f < 230:
        zeichne(bild, 34, 15, HOCKE, KIND_B, links=True)
    else:
        zeichne(bild, 34, 15, STEHT, KIND_B, links=True)


def schneeball(bild, f):
    if 66 <= f < 74:
        ball(bild, 6, 15, 1)
    elif 74 <= f < 82:
        ball(bild, 6, 14, 2)
    elif 82 <= f < 92:
        ball(bild, 6, 14)
    elif 92 <= f < 96:
        ball(bild, *[(6, 13), (7, 12), (8, 12), (8, 13)][f - 92])
    elif 96 <= f < LOS:
        ball(bild, 8, brett_y(8, wippe(f)) - 2)
    elif LOS <= f < TREFFER:
        x, y = flugbahn(f - LOS)
        if f > LOS + 1:                                              # kurze Spur
            vx, vy = flugbahn(f - LOS - 1.6)
            bild.setze(round(vx) - 1, round(vy), dimmen(BALL, 0.4))
        ball(bild, x, y)


def stieben(bild, f):
    """Schnee stiebt am Hut auseinander und rieselt hinunter."""
    t = f - TREFFER
    if 0 <= t < 12:
        for k, (vx, vy) in enumerate([(-1.0, -0.8), (-0.6, -1.2), (0.2, -1.0), (-1.3, -0.2),
                                      (0.8, -0.6), (-0.4, 0.2)]):
            x = ZIEL[0] + vx * t * 0.9
            y = ZIEL[1] + vy * t * 0.9 + 0.12 * t * t
            bild.setze(x, y, dimmen(WEISS, 1.0 if t < 6 else 0.6))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        eimer(bild, f)
        brett(bild, f)
        schneeball(bild, f)
        schneemann(bild, f)
        stieben(bild, f)
        kind_a(bild, f)
        kind_b(bild, f)
        liste.append(bild)
    return liste
