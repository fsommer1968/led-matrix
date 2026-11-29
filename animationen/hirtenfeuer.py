"""Hirtenfeuer: Nacht auf dem Feld. Drei Hirten in Umhängen kommen mit ihren Stäben von links und
setzen sich ans Lagerfeuer, vorn liegen die Schafe als weiße Bällchen im Gras. Das Feuer lodert
auf, ab und zu steigt ein Funke. Von links zieht langsam ein heller Stern mit Schweif über den
Himmel; die Hirten heben nacheinander die Köpfe, zeigen hinauf, stehen auf und folgen ihm nach
rechts. Zurück bleiben die schlafenden Schafe und das Feuer, das herunterbrennt – 255 Bilder.

Die Runde schließt ohne Sprung: Zu Beginn und am Ende ist niemand am Feuer und kein Stern am
Himmel, das Feuer glimmt nur; alles Blinken hat Perioden, die 255 teilen.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel, Wiese aus zwei Farben, sechs
Sterne, die nur zeitweise leuchten, ein Feuer aus drei Flammenstufen, das nur alle drei Bilder
flackert, und wenige Funken. Die Schafe liegen vorn unter den Hirten (keine Überdeckung). Stäbe
und Scheite sind sehr dunkel braun (Braun leuchtet auf den LEDs sonst orange).
"""
import random

from basis import B, BRAUN, GELB, HAUT, HELLBRAUN, NACHTBLAU, WEISS, Bild, dimmen, mischen

NAME = "hirtenfeuer"
TITEL = "Hirten am Feuer sehen den Stern"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
HIMMEL = NACHTBLAU
KANTE = (10, 60, 25)                           # hintere Wiesenkante: hier stehen die Hirten
WIESE = (4, 30, 14)                            # vorn, gedämpft (große Fläche)
BODEN = 12                                     # Füße der Hirten auf Zeile 12
SCHEIN = (110, 40, 0)                          # Feuerschein auf der Wiese

STERN = (255, 240, 200)
STERN_AN = 0.4                                 # Anteil der Zeit, in der ein Himmelsstern leuchtet
# (x, y, Periode, Phase): Perioden teilen 255
STERNE = [(4, 6, 85, 0.0), (15, 9, 51, 0.4), (40, 7, 85, 0.6), (52, 9, 51, 0.2), (58, 5, 85, 0.3),
          (30, 8, 51, 0.75)]

FLAMME = [(255, 30, 0), (255, 110, 0), (255, 210, 0)]           # unten rot, Mitte orange, Spitze gelb
FUNKE = (255, 170, 30)
FEUER_X = 26

WOLLE = (230, 230, 220)
SCHAFKOPF = (70, 70, 80)
# Schafe liegen vorn: (x, Blick nach rechts)
SCHAFE = [(2, True), (9, False), (45, True), (52, True), (59, False)]
SCHAF = [".www.", "wwwwk", ".www."]

STAB = HELLBRAUN
# Hirten: (Platz x, sitzt mit Blick nach rechts, Umhang, Kopftuch, kommt ab, schaut auf, steht auf, geht ab)
HIRTEN = [(17, True, (130, 40, 30), (210, 200, 160), 16, 100, 146, 162),
          (32, False, (40, 60, 140), (200, 200, 215), 8, 112, 150, 166),
          (40, False, (70, 100, 30), (150, 40, 40), 0, 124, 154, 170)]
TEMPO_KOMMT, TEMPO_GEHT = 0.75, 0.6

# Hirte 6 breit, 9 hoch, Blick nach rechts: c Stab, t Kopftuch, h Haut, u Umhang
HIRTE = {
    # sitzt, über das Feuer gebeugt
    "sitzt": ["cc....", "c.....", "c.....", "c.tt..", "c.th..", "cuuuh.", "cuuu..", "cuuuu.", "cuuuu."],
    # sitzt, Kopf gehoben
    "schaut": ["cc....", "c.....", "c.....", "cth...", "ctt...", "cuuu..", "cuuu..", "cuuuu.", "cuuuu."],
    # sitzt und zeigt hinauf
    "zeigt": ["cc...h", "c...u.", "c..u..", "cth...", "cttu..", "cuuu..", "cuuu..", "cuuuu.", "cuuuu."],
    # setzt sich
    "setzt": ["......", "cc....", "c.....", "c.tt..", "c.th..", "cuuuh.", "cuuu..", "cuuu..", "c.u.u."],
    # halb aufgestanden, zeigt noch
    "halb": ["......", "cc...h", "c...u.", "cth.u.", "cttu..", "cuuu..", "cuuu..", "cuuu..", "c.u.u."],
    # steht und zeigt
    "steht": ["cc...h", "cth.u.", "cttu..", "cuuu..", "cuuu..", "cuuu..", "cuuu..", "cuuu..", "c.u.u."],
    # geht, Stab vorn
    "geht0": ["....cc", ".th.c.", ".tt.c.", "uuuhc.", "uuu.c.", "uuu.c.", "uuu.c.", "uuu.c.", "u..uc."],
    "geht1": ["....cc", ".th.c.", ".tt.c.", "uuuhc.", "uuu.c.", "uuu.c.", "uuu.c.", "uuu.c.", ".uu.c."],
}


def glut(f):
    """Wie hoch das Feuer brennt: 1 glimmt, 2 mittel, 3 lodert."""
    if f < 44 or f >= 232:
        return 1
    if f < 58 or f >= 206:
        return 2
    return 3


def feuer(bild, f):
    stufe = glut(f)
    z = random.Random(f // 3)                                     # flackert nur alle drei Bilder
    x = FEUER_X
    hell = (stufe - 1) / 2
    schein = mischen(KANTE, SCHEIN, 0.35 + 0.65 * hell)
    for dx in range(-3, 4):                                       # Schein auf der Wiese
        bild.setze(x + dx, BODEN, schein if abs(dx) < 3 else mischen(KANTE, schein, 0.5))
    for dx in (-2, -1, 1, 2):                                     # Scheite
        bild.setze(x + dx, BODEN, BRAUN)
    bild.setze(x - 2, BODEN - 1, BRAUN)
    bild.setze(x + 2, BODEN - 1, BRAUN)
    bild.setze(x, BODEN, FLAMME[0])                               # Glut
    if stufe == 1:
        if (f // 9) % 3:
            bild.setze(x, BODEN - 1, FLAMME[0])
        return
    for dx in (-1, 0, 1):
        bild.setze(x + dx, BODEN - 1, FLAMME[0])
    bild.setze(x, BODEN - 2, FLAMME[1])
    bild.setze(x + z.choice((-1, 1)), BODEN - 2, FLAMME[1])
    if stufe == 3:
        bild.setze(x - 1, BODEN - 1, FLAMME[1] if z.random() < 0.3 else FLAMME[0])
        bild.setze(x + z.choice((-1, 0, 0, 1)), BODEN - 3, FLAMME[2])
        if z.random() < 0.5:
            bild.setze(x + z.choice((0, 1)), BODEN - 4, FLAMME[2])


# Funken: Startbild, Versatz nach links/rechts; steigen 7 Zeilen, solange das Feuer lodert
FUNKEN = [(62, 1), (75, -1), (91, 0), (104, 1), (118, -1), (133, 1), (147, 0), (160, -1), (176, 1),
          (191, -1)]


def funken(bild, f):
    for start, seite in FUNKEN:
        t = f - start
        if 0 <= t < 14:
            y = BODEN - 4 - t // 2
            x = FEUER_X + seite * (t // 6)
            bild.setze(x, y, FUNKE if t < 9 else dimmen(FUNKE, 0.5))


def stern_xy(f):
    """Der helle Stern zieht ab Bild 70 von links nach rechts und leicht hinab."""
    if f < 70:
        return None
    x = -3 + (f - 70) * 75 / 175
    return round(x), 1 + round(x / 64 * 2)


def stern(bild, f):
    pos = stern_xy(f)
    if pos is None:
        return
    sx, sy = pos
    for k, h in enumerate((1.0, 0.75, 0.55, 0.4, 0.3, 0.2)):       # Schweif nach links
        bild.setze(sx - 2 - k, sy - (1 if k >= 3 else 0), dimmen((255, 170, 40), h))
    puls = (f // 5) % 2
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(sx + dx, sy + dy, GELB)
    if puls:
        for dx, dy in ((2, 0), (0, 2)):
            bild.setze(sx + dx, sy + dy, dimmen(GELB, 0.5))
    bild.setze(sx, sy, WEISS)


def sterne(bild, f):
    for x, y, periode, phase in STERNE:
        t = abs((f / periode + phase) % 1 - 0.5) / STERN_AN
        if t < 0.5:
            bild.setze(x, y, STERN if t < 0.25 else dimmen(STERN, 0.5))


def hirte_zustand(f, platz, rechts, kommt, schaut, steht, geht):
    """(x, Pose, Blick nach rechts) oder None, wenn der Hirte nicht zu sehen ist."""
    ankunft = kommt + (platz + 6) / TEMPO_KOMMT
    if f < kommt:
        return None
    if f < ankunft:                                               # kommt von links
        x = -6 + (f - kommt) * TEMPO_KOMMT
        return round(x), f"geht{(f // 4) % 2}", True
    if f < ankunft + 3:
        return platz, "setzt", rechts
    if f < schaut:
        return platz, "sitzt", rechts
    if f < schaut + 10:
        return platz, "schaut", rechts
    if f < steht:
        return platz, "zeigt", rechts
    if f < steht + 4:
        return platz, "halb", rechts
    if f < geht:
        return platz, "steht", rechts
    x = platz + (f - geht) * TEMPO_GEHT                           # folgt dem Stern nach rechts
    if x >= B:
        return None
    return round(x), f"geht{(f // 4) % 2}", True


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        sterne(bild, f)
        stern(bild, f)
        bild.rechteck(0, BODEN, B, 1, KANTE)
        bild.rechteck(0, BODEN + 1, B, 16 - BODEN - 1, WIESE)
        for sx, rechts in SCHAFE:                                 # Schafe liegen vorn im Gras
            bild.figur(sx, BODEN + 1, SCHAF, {"w": WOLLE, "k": SCHAFKOPF}, spiegeln=not rechts)
        for platz, rechts, umhang, tuch, kommt, schaut, steht, geht in HIRTEN:
            z = hirte_zustand(f, platz, rechts, kommt, schaut, steht, geht)
            if z is None:
                continue
            x, pose, blick = z
            bild.figur(x, BODEN - 8, HIRTE[pose], {"c": STAB, "t": tuch, "h": HAUT, "u": umhang},
                       spiegeln=not blick)
        feuer(bild, f)                                            # vor den Hirten: wer vorbeigeht, geht dahinter
        if glut(f) == 3:
            funken(bild, f)
        liste.append(bild)
    return liste
