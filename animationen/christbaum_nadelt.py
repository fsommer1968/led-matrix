"""Der Christbaum nadelt (zwischen den Jahren): Der Baum steht links im Zimmer und wirft in drei
Schüben Nadeln ab, mit jedem Schub werden Zweigspitzen kahl. Die Katze kommt hinter dem Baum
hervor, sieht dem zweiten Schub zu, springt in den Nadelhaufen und wirft die Nadeln durch die
Luft, dann angelt sie nach der roten Kugel – der Baum wackelt und der dritte, große Schub rieselt
auf sie herab. Sie schüttelt sich, da kommt von rechts der Staubsauger: Buckel, Flucht hinter den
Baum, und der Sauger zieht einmal quer durchs Zimmer und nimmt alle Nadeln mit – 255 Bilder.

Die Runde schließt ohne Sprung: Am Ende ist der Boden sauber und das Zimmer leer wie am Anfang;
die kahlen Spitzen sind wieder grün, sobald die Person mit dem Sauger vor ihnen vorbeigegangen ist
(der Wechsel geschieht verdeckt).

Sparsam gezeichnet: einfarbige Wand, zwei Zeilen Boden, ein Fenster mit zwei langsamen Flocken;
Nadeln sind einzelne Pixel, die nur im Flug wechseln, sonst still liegen.
"""
import math

from basis import GELB, GOLD, HAUT, HELLBLAU, PINK, ROT, SCHNEE, B, Bild

NAME = "christbaum_nadelt"
TITEL = "Der Christbaum nadelt"
MODELL = "Fable xhigh"

WAND = (20, 6, 26)                             # dunkles Pflaume, kaum sichtbar
DIELE = (60, 26, 4)                            # Boden: zwei Zeilen Holz, sehr dunkel (sonst orange)
DIELE_UNTEN = (33, 11, 0)
TANNE = (0, 110, 32)
ZWEIG = (70, 34, 6)                            # kahle Spitze
STAMM = (66, 38, 9)
NADEL = (150, 215, 30)                         # trockene Nadel: gelbgrün, hebt sich vom Baum ab
FELL = (255, 105, 0)
WEISS_FELL = (235, 225, 205)
AUGE = (0, 0, 0)
RAHMEN = (62, 62, 96)
SIMS = (110, 110, 150)
NACHT = (0, 8, 52)
ROHR = (140, 140, 165)
DUESE = (200, 200, 225)
SCHLAUCH = (90, 90, 115)
PULLI = HELLBLAU
HOSE = (64, 64, 120)
HAAR = (190, 140, 30)

BX = 13                                        # Mitte des Baums
BODEN = 13                                     # unterste Zeile über den Dielen
# Baum: Zeile → halbe Breite (drei Stufen), Zeile 13 ist der Stamm
REIHEN = {2: 0, 3: 1, 4: 2, 5: 1, 6: 2, 7: 3, 8: 4, 9: 2, 10: 3, 11: 5, 12: 6}
KUGELN = [(12, 4, PINK), (14, 7, HELLBLAU), (11, 8, GOLD), (13, 10, ROT), (9, 12, HELLBLAU), (15, 12, GELB)]
PENDEL = (18, 9)                               # rote Kugel an der Spitze der mittleren Stufe (2×2)

# ── Ablauf ─────────────────────────────────────────────────────────
SCHUB1, SCHUB2, RUETTELN, SCHUB3 = 6, 56, 134, 136
KOMMT, HALT, DREHT, SITZT_AB, LAUERT_AB, SPRINGT, SPIELT = 20, 55, 62, 66, 80, 88, 93
TATZE_BEI = [95, 100, 105, 110, 115]           # Hiebe in den Nadelhaufen
STEHT_AB = 120
HIEB_BEI = [122, 127, 132]                     # Hiebe nach der Kugel
DUCKT, SCHUETTELT, RUHIG, SCHAUT, BUCKELT, FLIEHT = 136, 156, 166, 176, 179, 188
SAUGER = 168                                   # Düse erscheint rechts, ein Pixel je Bild nach links

# Schübe: (Quelle x, y am Baum, wird kahl, Landespalte oder Platz auf der Katze)
SCHUEBE = [
    (SCHUB1, 2, [(17, 8, 1, 21), (19, 12, 1, 23), (15, 4, 1, 20), (16, 7, 0, 25), (18, 11, 0, 22),
                 (9, 8, 1, 10), (16, 10, 0, 16), (17, 12, 0, 24), (7, 12, 1, 5)]),
    (SCHUB2, 2, [(16, 7, 1, 22), (18, 11, 1, 24), (14, 3, 1, 21), (15, 6, 0, 26), (18, 12, 1, 23),
                 (16, 11, 0, 17), (10, 7, 1, 9), (16, 8, 1, 25), (15, 8, 0, 20)]),
    (SCHUB3, 1, [(17, 12, 1, 29), (11, 4, 1, 19), (16, 10, 1, (22, 8)), (15, 7, 0, 30), (8, 11, 1, 6),
                 (16, 11, 1, 28), (14, 5, 1, (25, 10)), (17, 11, 1, 31), (15, 10, 0, 18), (14, 9, 0, 15),
                 (10, 10, 1, 8), (15, 11, 0, (26, 11)), (12, 6, 0, 32), (16, 12, 1, 20), (15, 9, 1, 33)]),
]
# Die Katze schlägt Nadeln aus dem Haufen: (Bild, aus Spalte, nach Spalte)
WUERFE = [(97, 22, 32), (102, 23, 17), (107, 21, 34), (112, 24, 36), (117, 22, 31)]
ABSCHUETTELN = [(157, 30), (159, 19), (161, 34)]                     # Nadeln aus dem Fell: Bild, Landespalte

# ── Katze (alle Figuren mit Blick nach rechts; t Schwanz, w weiß, a Auge) ──
GEHT = [["t.......e.e", "t.......fff", "t.......faf", ".ffffffffff", ".fffffffff.", ".f.f...f.f.", ".f.f...f.f."],
        ["t.......e.e", "t.......fff", ".t......faf", ".ffffffffff", ".fffffffff.", "..ff...ff..", ".f..f.f..f."]]
SITZT = [[".....e.e", ".....fff", ".....faf", "...fffff", "..ffffwf", "..ffffwf", "ttffff.f"],
         [".....e.e", ".....fff", ".....faf", "...fffff", "..ffffwf", "t.ffffwf", ".tffff.f"]]
TATZE = [[".....e.e..", ".....fff..", ".....faf..", "...fffffff", "..ffffw...", "..ffffw...", "ttffff.f.."],
         [".....e.e..", ".....fff..", ".....faf..", "...fffff..", "..ffffwf..", "..ffffwfff", "ttffff...."]]
LAUERT = [["........e.e", ".ff.....fff", "tffffffffaf", "t.fffffffff", "..ff....ff."],
          [".fff....e.e", "tfff....fff", "tffffffffaf", "..fffffffff", "..ff....ff."]]
SPRUNG = [".........e.e", "........ffff", "t.fffffffaff", ".tfffffff..f", ".f.........."]
STEHT = [["..e.e..", "..fff..", "..faf..", "..fffff", "..fwf..", "..fwf..", ".tfff..", "t.f.f..", "t.f.f.."],
         ["..e.e..", "..fff..", "..faf..", "..fff..", "..fwfff", "..fwf..", ".tfff..", "t.f.f..", "t.f.f.."]]
BUCKEL = ["t..fff....", "t.fffffe.e", "tfffffffff", ".ffffffaff", ".ff...ff..", ".f.....f..", ".f.....f.."]
RENNT = [[".........e.e", "tt.......fff", "..tffffffaff", "...fffffff..", ".ff.......ff"],
         ["........e.e.", "t.......fff.", ".tfffffffaf.", "..fffffff...", "...ff.ff...."]]
KATZE_FARBEN = {"f": FELL, "t": FELL, "e": FELL, "w": WEISS_FELL, "a": AUGE}

# ── Person mit Bodenstaubsauger (Blick nach links); Spalte 0 ist die Düsenspitze ──
PERSON = [["..hhh.", "..ash.", "..ssh.", ".jjjjj", ".jjjjj", ".jjjjj", "sjjjjj", ".jjjjj", "..bbb.", "..bbb.",
           "..b.b.", ".bb.b."],
          ["..hhh.", "..ash.", "..ssh.", ".jjjjj", ".jjjjj", ".jjjjj", "sjjjjj", ".jjjjj", "..bbb.", "..bbb.",
           "..bbb.", "..bb.."]]
PERSON_FARBEN = {"h": HAAR, "a": AUGE, "s": HAUT, "j": PULLI, "b": HOSE}
KESSEL = [".rrrr.", "rrrrrr", "rrrrrr", ".o..o."]
KESSEL_FARBEN = {"r": ROT, "o": ROHR}


def duese(f):
    """Spalte der Düsenspitze; vor dem Auftritt weit rechts außerhalb."""
    return B - (f - SAUGER) if f >= SAUGER else 999


def ruck(f):
    """Der Baum ruckt bei jedem Schub um ein Pixel; beim dritten zerrt die Katze an der Kugel."""
    for start in (SCHUB1, SCHUB2):
        if f - start in (0, 1, 4, 5):
            return 1
    u = f - RUETTELN
    if 0 <= u < 14:
        return (1, 1, 0, 0, -1, -1, 0, 0, 1, 1, 0, 0, -1, 0)[u]
    return 0


def _lebenslaeufe():
    """Jede Nadel als Folge von Wegen (t0, t1, von, nach, bogen, im Fell); dazu die kahlen Stellen
    (x, y) → ab Bild."""
    stapel, nadeln, kahl = {}, [], {}

    def platz(x):
        """Nächster freier Platz ab Spalte x: unter dem Baum einer je Spalte, sonst bis drei übereinander."""
        while abs(x - BX) <= 1 or stapel.get(x, 0) >= (1 if abs(x - BX) <= 6 else 3):
            x += 1
        stapel[x] = stapel.get(x, 0) + 1
        return (x, BODEN + 1 - stapel[x])

    def oberste(x):
        ort = (x, BODEN + 1 - stapel[x])
        stapel[x] -= 1
        return next(n for n in nadeln if n[-1][3] == ort)

    ereignisse = []
    for start, abstand, liste in SCHUEBE:
        for i, (sx, sy, wird_kahl, ziel) in enumerate(liste):
            ereignisse.append((start + 2 + i * abstand, "fall", (sx, sy, wird_kahl, ziel)))
    ereignisse += [(t, "wurf", (von, nach)) for t, von, nach in WUERFE]
    fell = []                                                        # Nadeln, die auf der Katze liegen
    for t, art, daten in sorted(ereignisse, key=lambda e: e[0]):
        if art == "fall":
            sx, sy, wird_kahl, ziel = daten
            if wird_kahl:
                kahl[(sx, sy)] = t
            auf_katze = isinstance(ziel, tuple)
            nach = ziel if auf_katze else platz(ziel)
            nadel = [(t, t + round(6 + (nach[1] - sy) * 1.1), (sx, sy), nach, 0, auf_katze)]
            nadeln.append(nadel)
            if auf_katze:
                fell.append(nadel)
        else:
            von, nach = daten
            nadel = oberste(von)
            nadel.append((t, t + 9, nadel[-1][3], platz(nach), 5, False))
    for nadel, (t, nach) in zip(fell, ABSCHUETTELN):
        nadel.append((t, t + 7, nadel[-1][3], platz(nach), 3, False))
    return nadeln, kahl


NADELN, KAHL = _lebenslaeufe()


def nadel_ort(nadel, f):
    """(x, y, fliegt) oder None, solange die Nadel noch am Baum hängt oder schon aufgesaugt ist."""
    ort = None
    for t0, t1, von, nach, bogen, im_fell in nadel:
        if f < t0:
            break
        if f >= t1:
            ort = (nach[0], nach[1], im_fell)                        # liegt (im Fell: vor der Katze)
        else:
            a = (f - t0) / (t1 - t0)
            x = von[0] + (nach[0] - von[0]) * a
            y = von[1] + (nach[1] - von[1]) * a ** 1.3 - bogen * math.sin(math.pi * a)
            ort = (round(x), round(y), True)
    if ort and not ort[2]:
        d = duese(f) - ort[0]
        if d <= 1:
            return None                                              # aufgesaugt
        if d <= 3:
            return (ort[0] + d - 1, BODEN, True)                     # wird zur Düse gezogen
    return ort


def baum(bild, f):
    dx = ruck(f)
    for y, halb in REIHEN.items():
        for x in range(BX - halb, BX + halb + 1):
            ab = KAHL.get((x, y))
            # kahl, bis die Person (ihre geschlossene Spalte, Düse + 9) davor steht
            ist_kahl = ab is not None and ab <= f < SAUGER + B + 9 - x
            bild.setze(x + dx, y, ZWEIG if ist_kahl else TANNE)
    for x, y, farbe in KUGELN:
        bild.setze(x + dx, y, farbe)
    bild.setze(BX + dx, 0, GOLD)                                     # Stern
    bild.rechteck(BX - 1 + dx, 1, 3, 1, GOLD)
    bild.rechteck(BX - 1, BODEN, 3, 1, STAMM)
    stoss = -1 if any(0 <= f - t < 3 for t in HIEB_BEI) else 0       # die Kugel pendelt vom Hieb weg
    bild.rechteck(PENDEL[0] + dx + stoss, PENDEL[1], 2, 2, ROT)


def fenster(bild, f):
    bild.rechteck(46, 2, 11, 8, RAHMEN)
    bild.rechteck(47, 3, 4, 6, NACHT)
    bild.rechteck(52, 3, 4, 6, NACHT)
    bild.rechteck(46, 9, 11, 1, SIMS)
    for x, phase, runde in ((48, 0, 51), (54, 30, 85)):
        y = 2 + (f + phase) % runde * 8.5 / runde                    # langsame Flocken hinter der Scheibe
        if 3 <= round(y) <= 8:
            bild.setze(x, round(y), SCHNEE)


def katze(f):
    """(Figur, x, gespiegelt, hinter dem Baum) oder None; gespiegelt = Blick nach links."""
    if f < KOMMT:
        return None
    if f < HALT:
        return GEHT[(f // 3) % 2], f - KOMMT - 11, False, True
    if f < DREHT:
        return GEHT[0], 24, False, False
    if f < SITZT_AB:
        return GEHT[0], 24, True, False
    if f < LAUERT_AB:
        return SITZT[(f // 6) % 2], 25, True, False
    if f < SPRINGT:
        return LAUERT[(f // 2) % 2], 25, True, False
    if f < SPIELT:
        return SPRUNG, 25 - (f - SPRINGT), True, False
    if f < STEHT_AB - 2:
        for t in TATZE_BEI:
            if 0 <= f - t < 4:
                return TATZE[(f - t) // 2], 21, True, False
        return SITZT[0], 23, True, False
    if f < STEHT_AB:
        return SITZT[0], 22, True, False
    if f < DUCKT:
        return STEHT[1 if any(0 <= f - t < 2 for t in HIEB_BEI) else 0], 20, True, False
    if f < SCHUETTELT:
        return SITZT[0], 21, True, False
    if f < RUHIG:
        return SITZT[0], 21 + f % 2, True, False                    # schüttelt sich
    if f < SCHAUT:
        return SITZT[(f // 6) % 2], 21, True, False
    if f < BUCKELT:
        return SITZT[0], 21, False, False
    if f < FLIEHT:
        return BUCKEL, 20, False, False
    x = 20 - 2 * (f - FLIEHT)
    return (RENNT[(f // 2) % 2], x, True, True) if x > -13 else None


def katze_zeichnen(bild, k):
    figur, x, gespiegelt, _ = k
    y = BODEN + 1 - len(figur)
    if figur is SPRUNG:
        y -= {25: 1, 24: 3, 23: 3, 22: 2}.get(x, 0)                  # Bogen des Sprungs
    bild.figur(x, y, figur, KATZE_FARBEN, spiegeln=gespiegelt)


def sauger(bild, f):
    n = duese(f)
    if n > B:
        return
    bild.linie(n + 14, 9, n + 12, 7, SCHLAUCH)                       # Schlauch vom Kessel zur Hand
    bild.figur(n + 15, 10, KESSEL, KESSEL_FARBEN)
    bild.linie(n + 3, 12, n + 7, 8, ROHR)                            # Saugrohr
    bild.rechteck(n, BODEN, 4, 1, DUESE)
    bild.figur(n + 7, 2, PERSON[(f // 4) % 2], PERSON_FARBEN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        fenster(bild, f)
        bild.rechteck(0, 14, B, 1, DIELE)
        bild.rechteck(0, 15, B, 1, DIELE_UNTEN)
        k = katze(f)
        if k and k[3]:                                               # läuft hinter dem Baum durch
            katze_zeichnen(bild, k)
        baum(bild, f)
        orte = [o for o in (nadel_ort(n, f) for n in NADELN) if o]
        for x, y, fliegt in orte:                                    # liegende Nadeln (die Katze sitzt darauf)
            if not fliegt:
                bild.setze(x, y, NADEL)
        if k and not k[3]:
            katze_zeichnen(bild, k)
        for x, y, fliegt in orte:                                    # fallende und geworfene davor
            if fliegt:
                bild.setze(x, y, NADEL)
        sauger(bild, f)
        liste.append(bild)
    return liste
