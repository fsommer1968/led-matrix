"""An der Stubenwand hängt ein Rentierkopf, das Kind wundert sich, denn auf dem Teller fehlt ein Keks nach dem anderen. Da schwenkt der Blick nach draußen: Im Schnee steht das ganze Rentier und hat nur den Kopf durch die Wand gesteckt."""
from szene import szene
from _buehne import huepft, weich
from _figurinen import kind
from _form import mal, zeichen
from _raffen import gerafft
from _schwenk import Blick, flaeche

NAME = "wandrentier"
TITEL = "Das Wandrentier"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (12, 20, 84), (228, 235, 252), (128, 146, 208)
WAND, ZIEGEL, BRETT, BODEN, BODEN_D = (92, 44, 92), (206, 116, 84), (226, 160, 86), (150, 84, 44), (90, 46, 26)
FELL, FELL_H, GEWEIH, AUGE, NASE, HUF = (186, 112, 58), (238, 190, 140), (250, 214, 150), (24, 14, 30), (255, 40, 50), (90, 56, 50)
TISCH, TELLER, KEKS, KEKS_H = (214, 140, 76), (236, 240, 255), (240, 176, 84), (255, 226, 150)
KOPF = ["g.g.g.......",
        "ggg.g.g.....",
        ".gggggg.....",
        "...gg.......",
        "bb.gbb......",
        "bbbbbbbb....",
        "bbbbkbbbo...",
        "bbbbbbbooorr",
        "bbbbbbboooor",
        "..bbbbooooo."]
F = {"b": FELL, "o": FELL_H, "g": GEWEIH, "k": AUGE, "r": NASE}
INNEN, TX = 48, 67                                      # Innenseite der Wand, linker Rand des Tisches
# (Kopf schnellt vor, das Kind dreht sich wieder um): Dreimal fehlt ein Keks
GRIFFE = ((34, 62), (82, 108), (126, 134))
KIND_X, SCHWENK, DA, DRAUSSEN, ENDE = 92, 154, 190, 196, 252


def kamera(f):
    return INNEN * (1 - weich(f, SCHWENK, DA))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    b = Blick(bild, kamera(f))
    b.rechteck(0, 0, INNEN, 14, NACHT)                  # draußen
    for x, y in ((4, 2), (32, 2)):
        b.setze(x, y, (150, 162, 230))
    b.rechteck(0, 14, INNEN, 1, SCHNEE)
    b.rechteck(0, 15, INNEN, 1, SCHATTEN)
    b.rechteck(INNEN, 0, 66, 14, WAND)                  # die Stube
    b.rechteck(INNEN, 14, 66, 1, BODEN)
    b.rechteck(INNEN, 15, 66, 1, BODEN_D)
    b.rechteck(INNEN - 4, 0, 4, 16, ZIEGEL)             # die Wand von der Seite
    b.rechteck(99, 2, 10, 8, BRETT)                     # Fenster
    b.rechteck(100, 3, 8, 6, NACHT)
    b.rechteck(103, 3, 1, 6, BRETT)
    b.rechteck(TX, 11, 15, 1, TISCH)                    # Tisch mit Teller
    b.rechteck(TX + 1, 12, 1, 2, TISCH)
    b.rechteck(TX + 13, 12, 1, 2, TISCH)
    b.rechteck(TX + 1, 10, 13, 1, TELLER)


def vor(f):
    """Wie weit schnellt der Kopf vor, und wie viele Kekse sind weg?"""
    weit, weg = 0, 0
    for n, (t, _) in enumerate(GRIFFE):
        lang = 6 + 4 * n
        if n < 2:
            weit += lang * (weich(f, t, t + 7) - weich(f, t + 9, t + 17))
        else:                                           # ertappt: er bleibt mittendrin stehen
            weit += lang * (weich(f, t, t + 7) - weich(f, SCHWENK - 6, SCHWENK + 6))
        weg += f >= t + 8
    return round(weit), weg


def keks(b, x, y):
    b.rechteck(x, y, 3, 2, KEKS)
    b.setze(x + 1, y, KEKS_H)


def rentier(b, f):
    weit, weg = vor(f)
    wedelt = f > DA - 14 and (f // 4) % 2
    # draußen: Rumpf, Beine, Schwanz
    b.rechteck(23, 7, 18, 4, FELL)
    b.rechteck(22, 8, 1, 3, FELL)
    b.rechteck(25, 10, 13, 1, FELL_H)
    b.rechteck(20, 5 if wedelt else 7, 3, 2, (255, 255, 255))
    for x in (23, 27, 35, 39):
        b.rechteck(x, 11, 2, 2, FELL)
        b.rechteck(x, 13, 2, 1, HUF)
    b.rechteck(38, 6, 3, 1, FELL)
    b.rechteck(39, 5, INNEN - 39, 4, FELL)              # Hals, geht durch die Wand
    b.rechteck(INNEN - 4, 0, 4, 5, ZIEGEL)
    # drinnen: Schild und Kopf
    b.rechteck(INNEN, 3, 2, 9, BRETT)
    b.rechteck(INNEN + 1, 6, 4 + weit, 4, FELL)
    greift = any(t <= f < t + 17 for t, _ in GRIFFE[:2]) or f >= GRIFFE[2][0]
    z = list(KOPF)
    starr = not greift and f < SCHWENK
    if not starr and f >= SCHWENK and (f // 12) % 3 == 0:
        z[6] = z[6].replace("k", "o")                   # zwinkert
    kopf_x = INNEN + 3 + weit
    if any(t + 9 <= f < t + 30 for t, _ in GRIFFE[:2]) and (f // 3) % 2:
        z[9] = "..bbbbbbbb.."                           # kaut
    b.figur(kopf_x, 0, z, F)
    for n, (t, _) in enumerate(GRIFFE):                 # der Keks im Maul
        if t + 8 <= f < (t + 19 if n < 2 else SCHWENK + 12):
            keks(b, kopf_x + 11, 9)
    return weg


def extra(bild, f, leer):
    b = Blick(bild, kamera(f))
    weg = rentier(b, f)
    for n in range(3):                                  # Kekse auf dem Teller
        if n >= weg:
            keks(b, TX + 2 + 4 * n, 8)
    # das Kind in der Stube: schaut zum Tisch, dreht sich zum Fenster, schaut wieder
    if f < DRAUSSEN:
        abgewandt = any(t - 10 <= f < z for t, z in GRIFFE)
        p = weich(f, 4, 18)
        x = KIND_X + 12 * (1 - p)
        kind(b, x, 13 - ((f // 3) % 2 if 0 < p < 1 else 0), f, not abgewandt)
        for n, (t, z) in enumerate(GRIFFE):
            zeichen(b, f, "frage" if n < 2 else "ausruf", z + 2, 14, KIND_X - 1, 0, (255, 220, 60))
    # und draußen: Es findet den Rest des Rentiers
    else:
        p = weich(f, DRAUSSEN, DRAUSSEN + 16)
        x = -5 + 15 * p
        jubel = f > DRAUSSEN + 32
        kind(b, x, 13 - ((f // 3) % 2 if p < 1 else huepft(f, 2, 8) if jubel else 0), f, froh=jubel)
        zeichen(b, f, "ausruf", DRAUSSEN + 16, 14, 10, 0, (255, 220, 60))
        zeichen(b, f, "herz", DRAUSSEN + 34, 20, 14, 1, (255, 70, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 244)
