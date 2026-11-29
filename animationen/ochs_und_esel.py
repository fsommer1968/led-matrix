"""Ochs und Esel: Nahaufnahme im Stall in der Heiligen Nacht. In der Mitte steht die Krippe mit
gelbem Stroh, aus dem ein schwacher warmer Schein dringt. Links schaut ein großer dunkler
Ochsenkopf mit hellen Hörnern vor dem Heustapel herein, rechts ein grauer Eselkopf mit langen
Ohren. Beide atmen abwechselnd über die Krippe, die Atemwölkchen ziehen hinüber, steigen auf und
färben sich im Schein golden; der Ochse blinzelt gemächlich, der Esel wackelt mit den Ohren.
Durch die Lücke im Dach funkelt der Stern; sein Strahl wird stärker, fällt auf die Krippe und
lässt sie hell aufleuchten, dann wird er wieder schwächer. Anfang und Ende zeigen denselben
ruhigen Stall, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist das Bild spiegelgleich um die Mitte gebaut
(Heu, Strohboden, Dachlücke, Stern, Strahl, Krippe), beide Köpfe schauen von vorn und sind in
sich spiegelgleich, und fast alles ist aus Paaren gleicher Spalten gezeichnet: eine wiederholte
Spalte kostet kaum etwas. Darum auch kantige Köpfe, Augen und Nüstern in denselben Spalten, ein
Stern, der die schmale Dachlücke ausfüllt, und Strahl und Schein in wenigen deutlichen Stufen.
Stallholz und Ochsenfell sind sehr dunkel, damit sie auf den LEDs braun statt orange leuchten;
der Ochse hebt sich vom helleren Heustapel ab, das Stroh ist gelb, nicht orange.
"""
import math

from basis import Bild, dimmen, mischen

NAME = "ochs_und_esel"
TITEL = "Ochs und Esel an der Krippe"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
WAND = (33, 11, 0)                             # Stallbretter (sehr dunkles Braun)
HIMMEL = (0, 0, 45)
STERN = (255, 240, 200)
STERN_GELB = (255, 210, 0)
HEU = (80, 64, 0)                              # Heustapel hinter den Tieren (gedämpftes Gelb)
STROH = (230, 190, 0)                          # Stroh in der Krippe: gelb, nicht orange
STROH_HELL = (255, 235, 90)
KRIPPE = (66, 30, 4)
SCHEIN = [(60, 46, 0), (85, 66, 0), (115, 90, 4), (150, 120, 8)]   # Schein über dem Stroh je Strahlstufe
STRAHL = [None, (75, 68, 30), (115, 105, 55), (165, 155, 95)]   # Sternstrahl in drei Stufen
SAUM = (75, 68, 30)                            # Saum des vollen Strahls
FELL = (66, 30, 4)                             # Ochse
OHR = (49, 19, 0)
HORN = (215, 205, 165)
MAUL = (125, 100, 100)
NUESTER = (25, 15, 15)
AUGE = (0, 0, 0)
ESEL = (95, 95, 108)
SCHOPF = (45, 45, 55)
ESEL_MAUL = (175, 175, 188)
ATEM = (200, 205, 225)


def spiegel(bild, x, y, farbe):
    """Setzt den Punkt und sein Spiegelbild (Bildmitte zwischen Spalte 31 und 32)."""
    bild.setze(x, y, farbe)
    bild.setze(63 - x, y, farbe)


def doppelt(zeilen):
    """Jedes Zeichen wird zwei Spalten breit: gleiche Nachbarspalten packen sich fast umsonst."""
    return ["".join(c * 2 for c in z) for z in zeilen]


# ── Figuren ────────────────────────────────────────────────────────
# Ochse von vorn, in Doppelspalten: h Horn, o Ohr, f Fell, a Auge, m Maul, n Nüster
OCHSE = doppelt([
    "h......h",
    "h......h",
    "hh....hh",
    ".hffffh.",
    "offffffo",
    ".ffffff.",
    ".faffaf.",
    ".ffffff.",
    ".ffffff.",
    ".ffffff.",
    ".mmmmmm.",
    ".mnmmnm.",
    "..mmmm..",
    "..ffff..",
    "..ffff..",
])
OCHSE_X, OCHSE_Y = 2, 1
OCHSE_NASE = (OCHSE_X + 12, OCHSE_Y + 11)      # rechts an der Nüster (zur Krippe hin)

# Esel von vorn, in Doppelspalten: g Fell, d Stirnschopf, a Auge, m helles Maul;
# die Ohren kommen eigens dazu (sie wackeln)
ESEL_KOPF = doppelt([
    ".ggdgg.",
    "ggggggg",
    "gagggag",
    ".ggggg.",
    "..ggg..",
    "..ggg..",
    ".mmmmm.",
    ".mmmmm.",
    "..mmm..",
    "..ggg..",
    "..ggg..",
])
ESEL_X, ESEL_Y = 47, 5
ESEL_NASE = (ESEL_X + 1, ESEL_Y + 7)           # links am Maul (zur Krippe hin)
OHR_LAENGE = 5

# ── Zeitplan ───────────────────────────────────────────────────────
ATEM_TAKT = 51                                 # 5 Atemzüge je Tier, um einen halben Takt versetzt
ATEM_DAUER = 30
# Wölkchen wächst: Punkte (dx in Zugrichtung, dy nach unten) je Stufe
WOLKE = [[(0, 0)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (2, 0), (1, -1), (2, -1)],
         [(0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (2, -1)]]


def strahl_staerke(f):
    """0 … 3: Sternstrahl in deutlichen Stufen, anfangs schwach, in der Mitte der Runde voll."""
    w = 0.5 - 0.5 * math.cos(2 * math.pi * f / RUNDE)
    return min(3, int(w * 4.4))


def hintergrund(bild):
    bild.rechteck(0, 4, 21, 12, HEU)                             # Heustapel links und rechts
    bild.rechteck(43, 4, 21, 12, HEU)
    bild.rechteck(21, 14, 22, 2, HEU)                            # Stroh am Boden
    bild.rechteck(29, 0, 6, 3, HIMMEL)                           # Lücke im Dach


def stern(bild, f):
    """Stern in der Dachlücke, zwei Spalten breit (spiegelgleich), funkelt ruhig."""
    stufe = (f // 5) % 3                                          # 15 Bilder je Funkeln, 17 in der Runde
    arm = dimmen(STERN_GELB, (1.0, 0.65, 0.4)[stufe])
    spiegel(bild, 31, 1, STERN)
    spiegel(bild, 31, 0, arm)
    spiegel(bild, 31, 2, arm)
    spiegel(bild, 30, 1, arm)
    spiegel(bild, 29, 1, arm)


def strahl(bild, s):
    """Lichtstrahl von der Dachlücke hinab auf das Stroh, zwei Spalten breit; voll mit Saum."""
    if s == 0:
        return
    kern = STRAHL[s]
    for y in range(3, 6):
        spiegel(bild, 31, y, kern)
    if s == 3:
        for y in (4, 5):
            spiegel(bild, 30, y, SAUM)
            spiegel(bild, 29, y, SAUM)


def krippe(bild, s):
    """Krippe aus Brettern auf kurzen Beinen, ein Haufen gelbes Stroh obenauf und warmer Schein.
    Alles in Doppelspalten und spiegelgleich."""
    h = (0.3, 0.5, 0.75, 1.0)[s]
    schein = SCHEIN[s]
    stroh = dimmen(STROH, 0.75 + 0.25 * h)
    mitte = mischen(STROH, STROH_HELL, h)
    spiegel(bild, 31, 6, mitte)                                    # Strohhaufen, innen am hellsten
    for x in (29, 30, 31):
        spiegel(bild, x, 7, mitte)
        spiegel(bild, x, 8, mitte)
    for x in (25, 26, 27, 28):                                     # Schein über dem Stroh
        spiegel(bild, x, 7, schein)
    for x in range(23, 29):
        spiegel(bild, x, 8, stroh)
    for x in (23, 24):
        spiegel(bild, x, 7, stroh)                                 # Halme stehen über den Rand
    if s == 3:                                                     # im vollen Sternlicht leuchtet sie auf
        spiegel(bild, 29, 6, schein)
        spiegel(bild, 30, 6, schein)
    for x in range(23, 32):
        spiegel(bild, x, 9, KRIPPE)
    for y in (10, 11):
        for x in range(25, 32):
            spiegel(bild, x, y, KRIPPE)
    for y in (12, 13):                                             # Beine
        spiegel(bild, 25, y, KRIPPE)
        spiegel(bild, 26, y, KRIPPE)


def ochse(bild, f):
    zu = f % 85 in (60, 61, 62) or f in (148, 149)                 # Blinzeln, einmal ganz gemächlich
    bild.figur(OCHSE_X, OCHSE_Y, OCHSE, {"h": HORN, "o": OHR, "f": FELL, "m": MAUL, "n": NUESTER,
                                         "a": FELL if zu else AUGE})


def ohr(bild, x, neigung, rechts):
    """Eselsohr, zwei gleiche Spalten mit dunkler Spitze, unten am Kopf angesetzt;
    neigung kippt die Spitze um so viele Pixel nach außen (0 = aufrecht)."""
    for r in range(OHR_LAENGE):
        versatz = round(neigung * (OHR_LAENGE - 1 - r) / (OHR_LAENGE - 1)) * (1 if rechts else -1)
        farbe = SCHOPF if r == 0 else ESEL
        bild.setze(x + versatz, ESEL_Y - OHR_LAENGE + r, farbe)
        bild.setze(x + 1 + versatz, ESEL_Y - OHR_LAENGE + r, farbe)


def esel(bild, f):
    bild.figur(ESEL_X, ESEL_Y, ESEL_KOPF, {"g": ESEL, "d": SCHOPF, "m": ESEL_MAUL, "a": AUGE})
    # Ohren wackeln zu festen Zeiten: erst das linke, später beide
    links = rechts = 0
    if 70 <= f < 94:
        links = (1, 2, 1, 0, 1, 2)[(f - 70) // 4]
    if 175 <= f < 203:
        rechts = (1, 3, 1, 0, 1, 3, 1)[(f - 175) // 4]
        links = (0, 0, 1, 2, 1, 0, 0)[(f - 175) // 4]
    ohr(bild, ESEL_X + 4, links, False)
    ohr(bild, ESEL_X + 8, rechts, True)


def atem(bild, f, nase, richtung, start):
    """Atemwölkchen: quillt aus der Nüster, zieht schräg hinauf über die Krippe, wird größer
    und verblasst; über dem Stroh färbt es sich im Schein golden."""
    t = (f - start) % ATEM_TAKT
    if t >= ATEM_DAUER:
        return
    x = nase[0] + richtung * (t // 2)
    y = nase[1] - min(7, (t + 1) // 3)                           # steigt, über der Krippe waagerecht
    hell = 1.0 if t < 12 else (0.8 if t < 20 else (0.55 if t < 26 else 0.3))
    for dx, dy in WOLKE[min(3, t // 5)]:
        px, py = x + richtung * dx, y + dy
        farbe = mischen(ATEM, STROH, 0.4) if 23 <= px <= 40 and py <= 8 else ATEM
        alt = bild.hole(px, py)
        if alt is not None:
            bild.setze(px, py, mischen(alt, farbe, hell))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        hintergrund(bild)
        s = strahl_staerke(f)
        stern(bild, f)
        strahl(bild, s)
        krippe(bild, s)
        ochse(bild, f)
        esel(bild, f)
        atem(bild, f, OCHSE_NASE, 1, 0)
        atem(bild, f, ESEL_NASE, -1, ATEM_TAKT // 2)
        liste.append(bild)
    return liste
