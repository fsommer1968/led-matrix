"""Trachtenkapelle im Schnee: Neben einem verschneiten Schwarzwaldhaus spielen drei Musikanten in
Tracht – dunkler Hut, rote Weste, weiße Ärmel und Strümpfe: links der Mann mit der großen Trommel,
in der Mitte der Trompeter, rechts am Haus der Tubist mit der großen goldenen Tuba, deren Trichter
über seinem Kopf zum Dach zeigt. Sie wippen im Takt, der Schlägel fällt aufs Fell, der Trichter
blitzt, bunte Noten steigen aus Trompete und Tuba in den Nachthimmel. Dann lehnt sich der Tubist
zurück, holt tief Luft und bläst mit rotem Kopf einen gewaltigen Ton: Schallbögen fegen über das
Dach, der Schnee wird von links nach rechts heruntergeblasen und fliegt in Brocken davon, das Dach
steht kahl da. Die beiden anderen fahren zusammen, der Trompeter setzt ab, der Tubist schnauft. Es
beginnt zu schneien, die Trommel zählt wieder ein, alle spielen weiter, und das Dach wird in drei
Stufen wieder weiß – die Runde geht ohne Sprung in sich über, 255 Bilder (Geschichte „Schwarzwald“).

0–105    alle spielen im 15er-Takt, Noten steigen aus Trompete und Tuba
105–120  der Tubist lehnt sich zurück und holt Luft (hebt die Tuba, wippt nicht mehr)
120–148  der große Ton: Schallbögen, der Schnee wird vom Dach geblasen, die anderen fahren zusammen
148–180  Stille, der Tubist schnauft; ab 158 fallen Flocken, ab 165 schlägt die Trommel wieder
180–255  alle spielen; 192, 212 und 232 wird das Dach stufenweise wieder weiß

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein einfarbiger Himmel ohne Sterne, das Haus aus
Flächen mit gleichen Spalten (nur die steile Dachkante links ist gestuft), alle drei Musikanten
mit demselben Körper im selben Takt (gleiche Spalten kosten fast nichts; eine eigene Figur mit
Bollenhut im Gegentakt hätte 15 KB gekostet), die Tuba in einer Farbe, der Schnee kehrt in ganzen
Zeilen aufs Dach zurück, wenige Flocken nur in dieser Zeit, höchstens drei Noten zugleich. Kein Text.
"""
import random

from basis import B, GELB, GOLD, HAUT, HELLBRAUN, NACHTBLAU, ROT, WEISS, Bild

NAME = "trachtenkapelle"
TITEL = "Trachtenkapelle im Schnee"
MODELL = "Fable xhigh"

HUT = (70, 70, 92)                             # „schwarzer“ Filzhut: dunkles Grau, auf den LEDs noch sichtbar
HEMD = (235, 235, 245)
AUGE = (50, 25, 10)
ROTKOPF = (255, 95, 70)                        # der Tubist beim großen Ton
BLECH = (255, 185, 0)                          # Messing
TRICHTER = (255, 235, 120)                     # Öffnung des Schalltrichters
FELL = (185, 188, 205)                         # Trommelfell
REIFEN = (0, 70, 255)                          # Spannreifen der Trommel
BODEN_OBEN = (165, 176, 215)
BODEN = (92, 104, 150)
DACH_SCHNEE = (150, 160, 200)
DACH = (86, 22, 4)                             # kahles Dach: dunkles Ziegelrot
WAND = HELLBRAUN
FENSTER = (255, 175, 40)
FLOCKE = (200, 208, 235)
NOTEN = [ROT, GELB, (60, 255, 60), (255, 0, 160), (0, 200, 255), (255, 90, 0)]

TAKT = 15
LUFT, TON, STILL, TROMMEL_WIEDER, WEITER = 105, 120, 148, 165, 180
FEGEN_AB, FEGEN_BIS = 122, 146                 # so lange läuft die Schneekante über das Dach
STUFEN = (192, 212, 232)                       # ab hier ist das Dach wieder zu einem, zwei Dritteln, ganz weiß

X_TROMMLER, X_TROMPETE, X_TUBIST = 2, 16, 31
HAUS_X, WAND_X = 47, 49                        # Traufe links, Wand
DACH_OBEN, DACH_UNTEN, WAND_UNTEN = 1, 6, 13

# Mann (Blick nach rechts), 5 breit, 9 hoch; h Hut, f Gesicht, a Auge, w Hemd, r Weste, k Hose, s Strumpf
MANN = [".hhh.", "hhhhh", ".ffa.", ".fff.", "wrrrw", "wrrrw", ".kkk.", ".k.k.", ".s.s."]
TROMMEL = [".bbb.", "bdddb", "bdddb", "bdddb", ".bbb."]
TROMPETE = [".....g", "gggggg", ".f...g"]
# Tuba vor dem Bauch, der Trichter über dem Kopf nach rechts oben; y Öffnung, g Messing (eine Farbe:
# jede weitere Stufe je Spalte kostet Bytes)
TUBA = ["...yyy.", "..gggyy", "..gggg.", "..ggg..", "..gg...", "..gg...", "gggg...", "..ggg..", ".gggg..", ".gggg..",
        "..gg..."]


def gebeugt(zeilen):
    """Die Figur wippt: alles einen Pixel tiefer, dafür fehlt die Zeile über den Füßen."""
    return ["." * len(zeilen[0])] + zeilen[:-2] + [zeilen[-1]]


def dach(bild, f, kante):
    """Haus rechts: Wand mit zwei Fenstern, darüber das Dach mit schräger linker Kante. `kante` ist
    die Spalte, bis zu der der Schnee schon heruntergeblasen ist (an der Traufe gemessen)."""
    bild.rechteck(WAND_X, DACH_UNTEN + 1, B - WAND_X, WAND_UNTEN - DACH_UNTEN, WAND)
    for x in (53, 59):
        bild.rechteck(x, 9, 2, 2, FENSTER)
    weiss = {0: (), 1: (2, 5), 2: (1, 2, 4, 5), 3: range(DACH_OBEN, DACH_UNTEN + 1)}[
        sum(f >= s for s in STUFEN)] if f >= FEGEN_BIS else range(DACH_OBEN, DACH_UNTEN + 1)
    for y in range(DACH_OBEN, DACH_UNTEN + 1):
        schraeg = (DACH_UNTEN - y) // 2                              # steil: zwei Zeilen je Spalte
        for x in range(HAUS_X + schraeg, B):
            bild.setze(x, y, DACH_SCHNEE if y in weiss and x >= kante + schraeg else DACH)


def note(bild, x, y, farbe):
    """Achtelnote, 3 breit und 4 hoch: Kopf unten links, Hals mit Fähnchen."""
    for dx, dy in ((0, 3), (1, 3), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0)):
        bild.setze(x + dx, y + dy, farbe)


def bilder():
    z = random.Random(8)
    # Schneebrocken beim Fegen: Startbild, Zeile, Tempo x, Tempo y
    brocken = [(FEGEN_AB + 2 * i, z.randrange(DACH_OBEN, DACH_UNTEN + 1), z.choice([1.5, 2.0]),
                z.choice([-0.5, -0.3, 0.0])) for i in range(12)]
    # Flocken nach dem großen Ton: Spalte, Startbild (über dem Haus dichter)
    flocken = ([(z.randrange(HAUS_X + 2, B), 158 + 6 * i) for i in range(12)]
               + [(z.randrange(0, HAUS_X - 2), 162 + 11 * i) for i in range(6)])
    liste = []
    for f in range(255):
        p = f % TAKT
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 14, B, 1, BODEN_OBEN)
        bild.rechteck(0, 15, B, 1, BODEN)
        if f < FEGEN_AB:
            kante = 0
        elif f < FEGEN_BIS:
            kante = HAUS_X + round((f - FEGEN_AB) * (B - HAUS_X + 1) / (FEGEN_BIS - FEGEN_AB - 1))
        else:
            kante = 0 if f >= STUFEN[0] else B
        dach(bild, f, kante)

        alle = f < LUFT or f >= WEITER
        schreck = 1 if TON <= f < TON + 5 else 0                    # die beiden anderen fahren zusammen

        # Trommler: schlägt auf den Takt, außer zwischen großem Ton und Wiedereinsatz
        trommelt = f < TON or f >= TROMMEL_WIEDER
        tief = trommelt and p < 7
        farben = {"h": HUT, "f": HAUT, "a": AUGE, "w": HEMD, "r": ROT, "k": HUT, "s": WEISS}
        y0 = 5 - schreck
        bild.figur(X_TROMMLER, y0, gebeugt(MANN) if tief else MANN, farben)
        schlag = trommelt and p < 3
        ty = y0 + 3 + (1 if tief else 0)
        bild.figur(X_TROMMLER + 4, ty, TROMMEL, {"b": REIFEN, "d": WEISS if schlag else FELL})
        if schlag:                                                   # Schlägel auf dem Fell
            bild.setze(X_TROMMLER + 6, ty + 2, ROT)
        else:                                                        # Schlägel erhoben
            bild.setze(X_TROMMLER + 6, ty - 2, ROT)
            bild.setze(X_TROMMLER + 6, ty - 1, HEMD)

        # Trompeter: derselbe Körper, wippt im selben Takt (gleiche Spalten kosten fast nichts)
        spielt = alle or LUFT <= f < TON
        tief = spielt and p < 7
        y0 = 5 - schreck
        bild.figur(X_TROMPETE, y0, gebeugt(MANN) if tief else MANN, farben)
        if spielt:                                                   # Trompete am Mund
            bild.figur(X_TROMPETE + 4, y0 + 2 + (1 if tief else 0), TROMPETE, {"g": BLECH, "f": HAUT})
        else:                                                        # abgesetzt, schräg nach unten
            bild.figur(X_TROMPETE + 4, y0 + 4, ["wg..", ".fgg", "...g"], {"g": BLECH, "f": HAUT, "w": HEMD})

        # Tubist
        blaest = TON <= f < STILL
        tief = (alle and p < 7) or blaest or (STILL <= f < WEITER and (f // 8) % 2 == 0)
        luft = LUFT + 4 <= f < TON                                   # holt Luft: lehnt sich zurück, Tuba hoch
        x0 = X_TUBIST + (1 if blaest else -1 if luft else 0)
        heben = -1 if luft else 0
        tubist = {"h": HUT, "f": ROTKOPF if blaest else HAUT, "a": AUGE, "w": HEMD, "r": ROT,
                  "k": HUT, "s": WEISS}
        bild.figur(x0, 5, gebeugt(MANN) if tief else MANN, tubist)   # derselbe Körper wie der Trommler
        hell = blaest or (alle and p < 3)
        bild.figur(x0 + 4, 2 + heben + (1 if tief else 0), TUBA,
                   {"g": BLECH, "y": WEISS if hell else TRICHTER})

        # Noten: je Takt eine aus der Trompete und eine aus der Tuba, nur solange gespielt wird
        for takt in range(255 // TAKT):
            start = takt * TAKT
            if LUFT - TAKT < start < WEITER:
                continue
            alter = (f - start - 8) % 255                            # Trompete, zwischen den Schlägen
            if alter < 24:
                note(bild, X_TROMPETE + 10 + (alter // 6) % 2, 4 - alter // 3, NOTEN[takt % len(NOTEN)])
            alter = (f - start - 2) % 255                            # Tuba, auf den Schlag, nach rechts oben
            if alter < 12 and not LUFT - TAKT <= start < WEITER:
                note(bild, X_TUBIST + 11 + alter // 6, 0 - alter // 3, NOTEN[(takt + 3) % len(NOTEN)])

        # der große Ton: Schallbögen vom Trichter über das Dach, Brocken fliegen davon
        if TON <= f < STILL:
            for i, start in enumerate(range(TON, STILL - 8, 4)):
                t = f - start
                if 0 <= t < 11:
                    x = X_TUBIST + 12 + 2 * t
                    for dx, dy in ((0, 0), (1, 1), (1, 2), (1, 3), (0, 4)):
                        bild.setze(x + dx, 1 + dy, GELB if i % 2 else GOLD)
        for start, y, vx, vy in brocken:
            t = f - start
            if t >= 0:
                x0b = HAUS_X + (start - FEGEN_AB) * (B - HAUS_X + 1) / (FEGEN_BIS - FEGEN_AB - 1) + 2
                x, yy = x0b + vx * t, y + vy * t
                if x < B and yy >= 0:
                    bild.rechteck(round(x), round(yy), 2, 1 + start % 4 // 2, WEISS)

        # es schneit wieder: wenige Flocken, nur vor Himmel, Dach und Wand
        for x, start in flocken:
            t = f - start
            if 0 <= t < 28 and bild.hole(x, t // 2) in (NACHTBLAU, DACH, WAND):
                bild.setze(x, t // 2, FLOCKE)
        liste.append(bild)
    return liste
