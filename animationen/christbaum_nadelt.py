"""Christbaum nadelt: Zwischen den Jahren im Wohnzimmer. Der Christbaum lässt in Schüben grüne
Nadeln rieseln, unter ihm wächst ein Häufchen. Die rote Katze sitzt daneben, schaut zu und tippt
mit der Pfote, dann duckt sie sich, springt mitten hinein und wirbelt die Nadeln auf, sie liegen
über den ganzen Teppich verstreut; der Baum wird dabei immer kahler. Da kommt Papa mit dem roten
Staubsauger, die Katze sträubt das Fell und flüchtet nach rechts. Papa saugt alles weg, streift
im Vorbeigehen den Baum – der schwankt, die blaue Kugel wackelt, und hinter ihm rieseln schon
wieder ein paar Nadeln. Zum Schluss kommt die Katze von links zurück (einmal ums Haus) und setzt
sich auf ihren Platz. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Teppich, der Baum in einer Farbe,
wenige Lichter, je Schub nur drei bis vier rieselnde Nadeln zugleich; das Häufchen ist eine
Höhenkarte (höchstens zwei Zeilen). Die kahlen Stellen am Baumrand wachsen zu, während Papa
davor vorbeigeht – so schließt die Runde, ohne dass man es sieht.
"""
import math

from basis import B, GELB, HAUT, PINK, Bild, dimmen

NAME = "christbaum_nadelt"
TITEL = "Der Christbaum nadelt"
MODELL = "Opus 5.5 hoch"

WAND = (12, 8, 30)
TEPPICH = (50, 40, 72)                         # Zeilen 14–15, gedämpft
TANNE = (0, 105, 30)
STAMM = (49, 19, 0)
STAENDER = (95, 95, 110)
NADEL = (90, 230, 40)                          # rieselt: hellgrün
HAUFEN = (110, 150, 0)                         # liegt: trocken, gelblich grün
LICHT = (255, 200, 80)
SILBER = (200, 210, 240)
NACHT = (0, 0, 60)
SCHNEE_SIMS = (150, 160, 200)
KUGEL = (0, 160, 255)                          # die wackelnde Kugel
FELL = (255, 95, 0)                            # rote Katze (leuchtet orange)
STREIFEN = (120, 35, 0)
AUGE = (170, 255, 60)
HAAR = (120, 120, 135)                         # Papa: graue Haare, blauer Pulli, Jogginghose
PULLI = (0, 70, 220)
HOSE = (70, 70, 90)
SCHUH = (150, 0, 30)
SAUGER = (255, 0, 0)
ROHR = (150, 150, 170)
SCHLAUCH = (85, 85, 100)
DUESE = (120, 120, 135)
RAD = (60, 60, 70)

M = 40                                         # linke der beiden mittleren Spalten des Baums
# halbe Breite je Zeile (Zeile 1…11): Spalten M − k … M + 1 + k, vier Etagen
STUFEN = [0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6]
KUGELN = [(0, 4, PINK), (2, 9, SILBER), (-3, 10, PINK)]                # 2×2: x − M, y
LICHTER = [(1, 2, 0), (-2, 5, 1), (3, 6, 2), (-1, 8, 0), (5, 10, 1), (0, 11, 2)]   # x − M, y, Gruppe
HX, HY = M - 5, 8                              # die blaue Kugel hängt an der Spitze des Zweigs darüber
BODEN = 13                                     # unterste Zeile über dem Teppich

# kahle Stellen am Baumrand (Zweigspitzen verlieren ihre Nadeln): (ab Bild, x, y);
# jede wächst zu, sobald Papa sie verdeckt
KAHL = [(24, M + 6, 11), (24, M + 7, 11), (30, M - 4, 7), (30, M - 3, 7),
        (66, M - 5, 10), (66, M - 4, 10), (72, M + 5, 9), (72, M + 4, 9), (79, M - 3, 6),
        (139, M - 6, 11), (139, M - 5, 11), (144, M + 4, 6)]

# Ablauf (Bildnummern)
SCHUB1, SCHUB2, SCHUB3 = 20, 62, 136
PFOTE = [(46, 52), (84, 90)]                   # tippt nach einer Nadel
SCHLEICHT, DUCKT, SPRINGT, LANDET = 54, 92, 104, 112
FAUCHT, FLIEHT = 152, 160
PAPA_AB, PAPA_TEMPO = 138, 0.72
KOMMT_ZURUECK, SITZT_WIEDER = 216, 246
SITZ_X, NAH_X, HAUFEN_X = 16, 22, 31           # Plätze der Katze

# Katze (Blick nach rechts): k Fell, d Streifen, a Auge, t Schwanz
SITZT = ["....k.k", "....kkk", "....kak", "...kkk.", "..kdkdk", "tkkdkkk"]
TATZE = ["....k.k", "....kkk", "....kakk", "...kkk.k", "..kdkd..", "tkkdkkk."]
DUCKT_FIG = [["......k.k", "......kak", "tkkdkdkkk", ".kk...kk."],
             ["......k.k", "t.....kak", ".kkdkdkkk", ".kk...kk."]]
SPRUNG = ["......k.k", "tt....kak", "..kdkdkk.", ".k.....k."]
TOBT = [["..k..k...", "tkdkdkkkk", "..kkkkkak"],
        ["...k..k..", ".kdkdkkkk", "tkkkkkkak"]]
FAUCHT_FIG = ["t........", "t.....k.k", "t.kkk.kak", ".kkkkkkk.", ".kdkdkkk.", ".k.k..k.k"]
RENNT = [["t.......k.k", ".tkkdkdkkak", ".kk.....kk.", "k.........k"],
         ["........k.k", "ttkkdkdkkak", "...kk.kk...", "....kk....."]]
GEHT = [["t......k.k", "t......kak", ".kkdkdkkk.", ".kkkkkkk..", ".k.k..k.k."],
        ["t......k.k", ".t.....kak", ".kkdkdkkk.", ".kkkkkkk..", "..kk..kk.."]]
KATZE = {"k": FELL, "d": STREIFEN, "a": AUGE, "t": FELL}

# Papa (Blick nach rechts): h Haar, s Haut, a Auge, j Pulli, b Hose, f Hausschuhe, g Hand
PAPA = [[".hh.", "hhs.", "hsa.", "jjj.", "jjjj", "jjjg", "jjj.", "bbb.", "bbb.", "b..b", "f..f"],
        [".hh.", "hhs.", "hsa.", "jjj.", "jjjj", "jjjg", "jjj.", "bbb.", "bbb.", ".bb.", ".ff."]]
PAPA_FARBEN = {"h": HAAR, "s": HAUT, "a": (40, 20, 10), "j": PULLI, "b": HOSE, "f": SCHUH, "g": HAUT}
PAPA_Y = 3


def versatz(y, dx):
    """Der Baum schwankt um den Fuß: unterste Etage fest, Mitte um dx, Spitze doppelt."""
    return 0 if y >= 9 else dx if y >= 5 else 2 * dx


def papa_x(f):
    return round(-6 + (f - PAPA_AB) * PAPA_TEMPO)


def papa_deckt(f, x, y):
    """Verdeckt Papa (Körper) in Bild f das Pixel (x, y)?"""
    if f < PAPA_AB:
        return False
    px, zeilen = papa_x(f), PAPA[(f // 4) % 2]
    dy, dx = y - PAPA_Y, x - px
    return 0 <= dy < len(zeilen) and 0 <= dx < 4 and zeilen[dy][dx] != "."


ANSTOSS = None                                 # Bild, in dem Papa den Baum streift (unten berechnet)
for _f in range(PAPA_AB, 255):
    if papa_x(_f) + 3 >= M - 4:
        ANSTOSS = _f
        break


def schwanken(f):
    for start in (LANDET, ANSTOSS):
        t = f - start
        if 0 <= t < 12:
            return 1 if (t // 2) % 2 == 0 else -1
        if 12 <= t < 24:
            return (1, 0, -1, 0)[((t - 12) // 3) % 4]
    return 0


def pendel(f):
    """Auslenkung der blauen Kugel in Spalten (klingt ab)."""
    for start, weite, dauer in ((LANDET + 2, 1, 16), (ANSTOSS + 2, 2, 30)):
        t = f - start
        if 0 <= t < dauer:
            return round(weite * (1 - t / dauer) * math.sin(2 * math.pi * t / 8))
    return 0


# ── Nadeln: rieseln, liegen, wirbeln, werden gesaugt ────────────────
# eine fallende Nadel: (Startbild, x, y); sie fällt mit 0,5 Zeilen je Bild und pendelt leicht
START_HAUFEN = {36: 1, 38: 1, 43: 1, 45: 1}
FALLEN = [(20, 37, 7), (23, 44, 9), (27, 35, 10), (31, 46, 8), (36, 41, 6), (39, 33, 11),
          (62, 36, 9), (64, 43, 7), (67, 38, 10), (70, 47, 10), (73, 34, 8), (76, 45, 9),
          (79, 40, 6), (82, 30, 11),
          (136, 37, 8), (139, 44, 10), (142, 35, 9), (146, 42, 7)]


def _fall_bahn(t0, x, y0):
    """Positionen einer fallenden Nadel je Bild ab t0, bis sie unten ist."""
    bahn, k = [], 0
    while True:
        y = y0 + k * 0.5
        if y >= BODEN:
            return bahn
        sx = x + (1 if (k // 3) % 4 == 1 else -1 if (k // 3) % 4 == 3 else 0)
        bahn.append((t0 + k, sx, int(y)))
        k += 1


def _simulieren():
    """Häufchen (x → Höhe) und fliegende Nadeln für jedes Bild."""
    flug = []                                  # (Bild → (x, y)), Landeplatz x, Landebild
    for t0, x, y0 in FALLEN:
        bahn = _fall_bahn(t0, x, y0)
        flug.append(({t: (bx, by) for t, bx, by in bahn}, x, bahn[-1][0] + 1))
    for i, x in enumerate(sorted(START_HAUFEN)):    # Anstoß: rieseln hinter Papa auf den gesaugten Boden
        t0 = ANSTOSS + 2 + i * 3
        bahn = _fall_bahn(t0, x, 9 + i % 2)
        flug.append(({t: (bx, by) for t, bx, by in bahn}, x, bahn[-1][0] + 1))
    haufen = dict(START_HAUFEN)
    zustaende = []
    wirbel = []
    for f in range(255):
        if f == LANDET:                        # die Katze landet: alles fliegt auf und verteilt sich
            alle = sorted(x for x, h in haufen.items() for _ in range(h))
            haufen = {}
            ziele = [20 + sum((2, 1, 3, 2, 2, 1, 3)[j % 7] for j in range(i)) for i in range(len(alle))]
            for i, x in enumerate(alle):
                ziel = ziele[i % len(ziele)]
                dauer = 10 + i % 4 * 2
                hoehe = 3 + (i * 7) % 4
                bahn = {}
                for k in range(dauer):
                    s = k / dauer
                    bahn[f + k] = (round(x + (ziel - x) * s), round(BODEN - hoehe * 4 * s * (1 - s)))
                wirbel.append((bahn, ziel, f + dauer))
        for bahn, x, ende in flug + wirbel:
            if f == ende:
                haufen[x] = haufen.get(x, 0) + 1
        if f >= PAPA_AB:                       # die Düse saugt, was unter ihr liegt
            d = papa_x(f) + 7
            for x in (d - 1, d, d + 1, d + 2):
                haufen.pop(x, None)
        fliegend = [bahn[f] for bahn, x, ende in flug + wirbel if f in bahn]
        zustaende.append((dict(haufen), fliegend))
    assert not any(kahl_offen(254, x, y, t0) for t0, x, y in KAHL)
    assert zustaende[-1][0] == START_HAUFEN and not zustaende[-1][1], zustaende[-1]
    return zustaende


# ── Zeichnen ───────────────────────────────────────────────────────
def kahl_offen(f, x, y, t0):
    """Ist die kahle Stelle in Bild f zu sehen? Ab t0 offen, bis Papa sie zum ersten Mal verdeckt."""
    if f < t0:
        return False
    for g in range(max(t0, PAPA_AB), f + 1):
        if papa_deckt(g, x + versatz(y, schwanken(g)), y):
            return False
    return True


def baum(bild, f, dx):
    for r, k in enumerate(STUFEN):
        y = 1 + r
        bild.rechteck(M - k + versatz(y, dx), y, 2 + 2 * k, 1, TANNE)
    for t0, x, y in KAHL:
        if kahl_offen(f, x, y, t0):
            bild.setze(x + versatz(y, dx), y, WAND)
    bild.rechteck(M + 2 * dx, 0, 2, 1, GELB)                         # Stern auf der Spitze
    for x, y, farbe in KUGELN:
        bild.rechteck(M + x + versatz(y, dx), y, 2, 2, farbe)
    for x, y, gruppe in LICHTER:                                     # Lichterkette: eine Gruppe ruht
        bild.setze(M + x + versatz(y, dx), y, dimmen(LICHT, 0.4) if (f // 17) % 3 == gruppe else LICHT)
    kx = HX + versatz(HY, dx) + pendel(f)                            # die blaue Kugel hängt am Zweig
    bild.rechteck(kx, HY, 2, 2, KUGEL)
    bild.rechteck(M - 1, 12, 4, 2, STAENDER)
    bild.rechteck(M, 12, 2, 1, STAMM)


def fenster(bild):
    """Fenster links: draußen Nacht, Schnee auf dem Sims."""
    bild.rechteck(4, 3, 8, 6, NACHT)
    bild.rechteck(4, 8, 8, 1, SCHNEE_SIMS)


def katze(bild, x0, zeilen, unten=BODEN):
    bild.figur(x0, unten - len(zeilen) + 1, zeilen, KATZE)


def katze_zeichnen(bild, f):
    if f < SCHLEICHT or f >= SITZT_WIEDER:                           # sitzt auf ihrem Platz
        figur = TATZE if any(a <= f < b for a, b in PFOTE) else SITZT
        katze(bild, SITZ_X, figur)
        if f % 15 < 5:                                               # Schwanzspitze zuckt
            bild.setze(SITZ_X, BODEN, WAND)
            bild.setze(SITZ_X, BODEN - 1, FELL)
    elif f < SCHLEICHT + 8:                                          # rückt näher heran
        x = SITZ_X + round((NAH_X - SITZ_X) * (f - SCHLEICHT) / 8)
        katze(bild, x - 2, GEHT[(f // 2) % 2])
    elif f < DUCKT:
        figur = TATZE if any(a <= f < b for a, b in PFOTE) else SITZT
        katze(bild, NAH_X, figur)
    elif f < SPRINGT:                                                # duckt sich, wackelt mit dem Po
        katze(bild, NAH_X - 1, DUCKT_FIG[((f - DUCKT) // 2) % 2 if f >= DUCKT + 3 else 0])
    elif f < LANDET:                                                 # Sprung ins Häufchen
        s = (f - SPRINGT) / (LANDET - SPRINGT)
        x = round(NAH_X - 1 + (HAUFEN_X - NAH_X + 1) * s)
        katze(bild, x, SPRUNG, round(BODEN - 5 * 4 * s * (1 - s)))
    elif f < FAUCHT:                                                 # tobt in den Nadeln
        katze(bild, HAUFEN_X, TOBT[(f // 4) % 2])
    elif f < FLIEHT:                                                 # hört den Sauger: Fell gesträubt
        katze(bild, HAUFEN_X, FAUCHT_FIG)
    else:                                                            # flüchtet nach rechts
        x = HAUFEN_X + round((f - FLIEHT) * 2.2)
        if x < B:
            katze(bild, x, RENNT[(f // 2) % 2])
        if KOMMT_ZURUECK <= f:                                       # … und kommt von links zurück
            x = round(-10 + (SITZ_X + 10) * (f - KOMMT_ZURUECK) / (SITZT_WIEDER - KOMMT_ZURUECK))
            katze(bild, x, GEHT[(f // 3) % 2])


def papa_zeichnen(bild, f):
    if f < PAPA_AB:
        return
    x = papa_x(f)
    if x - 9 >= B:
        return
    ruckeln = (f // 2) % 2                                           # der Sauger brummt
    bild.rechteck(x - 9, 10 + ruckeln, 5, 3 - ruckeln, SAUGER)       # Kessel, dahinter
    bild.rechteck(x - 8, 9 + ruckeln, 3, 1, SAUGER)
    bild.setze(x - 9, BODEN, RAD)
    bild.setze(x - 5, BODEN, RAD)
    for sx, sy in ((x - 4, 10), (x - 3, 9), (x - 2, 8), (x - 1, 8)):  # Schlauch zur Hand
        bild.setze(sx, sy, SCHLAUCH)
    for sx, sy in ((x + 4, 9), (x + 5, 10), (x + 5, 11), (x + 6, 12)):  # Rohr zur Düse
        bild.setze(sx, sy, ROHR)
    bild.rechteck(x + 6, BODEN, 3, 1, DUESE)
    bild.figur(x, PAPA_Y, PAPA[(f // 4) % 2], PAPA_FARBEN)


def bilder():
    zustaende = _simulieren()
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 14, B, 2, TEPPICH)
        fenster(bild)
        dx = schwanken(f)
        baum(bild, f, dx)
        haufen, fliegend = zustaende[f]
        for x, h in haufen.items():
            bild.rechteck(x, BODEN - h + 1, 1, h, HAUFEN)
        katze_zeichnen(bild, f)
        for x, y in fliegend:
            bild.setze(x, y, NADEL)
        papa_zeichnen(bild, f)
        liste.append(bild)
    return liste
