"""Kinoabend zwischen den Jahren: links läuft der Fernseher, rechts sitzt die Familie unter einer
Decke auf dem Sofa (Vater, Tochter, Popcorn-Eimer, Sohn, Mutter), die Gesichter zum Fernseher
gedreht und im flackernden Licht des Films.
Ablauf der Runde (255 Bilder, schließt ohne Sprung):
  1. ruhiger Film (blauer Himmel, Wiese): der Sohn wirft sich Popcorn in den Mund, die Tochter nascht,
  2. es wird dunkel und spannend (zwei Augen im Dunkeln), die Tochter hält sich die Hand vors Gesicht,
  3. Schreck: der Bildschirm blitzt, ein rotes Monster – alle fahren hoch, der Eimer springt
     und das Popcorn fliegt in hohem Bogen durchs Zimmer,
  4. es regnet auf Köpfe, Armlehnen und Decke, der Film wird hell (Sonnenaufgang), alle lachen,
  5. sie sammeln das Popcorn ein und werfen es Stück für Stück in den Eimer zurück.

Sparsam gezeichnet: Die Matrix komprimiert jedes Bild einzeln und spaltenweise. Darum schwarze
Wand, Sofa und Decke in waagerechten Flächen (alle Spalten gleich), Beine unter der Decke, Köpfe
mit nur einer besonderen Spalte (Auge und Mund vorn). Das Flackern kostet nichts, weil es nur die
Farbe der Haut, der Sofakante und des Scheins um den Fernseher ändert (deutliche Stufen, keine
Verläufe). Haare und Holz dunkel, damit sie auf den LEDs nicht orange leuchten.
"""
from basis import HAUT, Bild

NAME = "kinoabend"
TITEL = "Kinoabend auf dem Sofa"
MODELL = "Fable xhigh"

# ── Ablauf ─────────────────────────────────────────────────────────
DUNKEL, SCHRECK, MONSTER, SONNE, WIESE = 74, 112, 115, 131, 206     # Schnitte im Film
LACHEN, LACH_ENDE = 134, 164
AUFRAEUMEN = 168                               # ab hier fliegt alle fünf Bilder ein Korn zurück

# ── Farben ─────────────────────────────────────────────────────────
HAUT_GRUND = tuple(round(c * 0.5) for c in HAUT)   # Haut im dunklen Zimmer; der Film legt sein Licht darauf
AUGE = (40, 20, 10)
MUND = (110, 0, 0)
SOFA = (34, 22, 84)
ARMLEHNE = (48, 32, 112)
KANTE = (60, 40, 130)
DECKE = (125, 0, 25)
SAUM = (210, 50, 70)
HOLZ = (60, 25, 0)
RAHMEN = (45, 45, 60)
KORN = (255, 235, 150)
EIMER_ROT = (230, 0, 0)
EIMER_WEISS = (225, 225, 225)

# Schein des Films: Farbe, Stärke, Flimmerstufen, Bilder je Stufe
LICHT = {
    "wiese": ((40, 110, 255), 0.5, (1.0, 0.75, 0.5), 4),
    "dunkel": ((130, 0, 255), 0.2, (1.0, 0.7, 0.45), 4),
    "blitz": ((255, 255, 255), 0.75, (1.0, 1.0, 1.0), 1),
    "monster": ((255, 20, 0), 0.6, (1.0, 0.75, 0.5), 2),
    "sonne": ((255, 160, 30), 0.55, (1.0, 0.78, 0.56), 4),
}
ZUFALL = [int(z) for z in "0010210010201201" * 4]                 # Flimmerstufe je Schritt, unregelmäßig

# ── Fernseher: Bildschirm 10×7 ─────────────────────────────────────
F_MONSTER = ["rrrrrrrrr", "rkkrrrkkr", "rkkrrrkkr", "rrrrrrrrr", "rwkwkwkwr", "rkwkwkwkr", "rrrrrrrrr"]
F_SONNE = [".yyyy.", "yyyyyy", "yyyyyy"]
F_FARBEN = {"b": (0, 70, 220), "g": (0, 150, 40), "y": (255, 210, 0), "r": (230, 0, 0), "k": (0, 0, 0),
            "w": (255, 255, 255), "o": (255, 100, 0), "v": (22, 0, 45)}

# ── Familie ────────────────────────────────────────────────────────
# Köpfe zum Fernseher gedreht: vordere Spalte mit Auge (a) und Mund (m), dahinter Wange, hinten Haar
GROSS = [".hhhh.", ".sssh.", ".assh.", ".mssh.", "jjjjjj", "jjjjjj", "jjjjjj", "jjjjjj", "jjjjjj"]
MUTTER = ["hhhh.", "sssh.", "assh.", "mssh.", "jjjhj", "jjjhj", "jjjhj", "jjjjj", "jjjjj"]    # langes Haar
MAEDCHEN = ["hhhh", "sssh", "assh", "mssh", "jjjh", "jjjh", "jjjj"]         # langes Haar
JUNGE = ["hhhh", "sssh", "assh", "mssh", "jjjj", "jjjj", "jjjj"]

# x, Kopf oben, Oberkörper, Breite, Schulterhöhe, Haar, Pulli, Verzögerung beim Schreck
VATER, TOCHTER, SOHN, MAMA = 0, 1, 2, 3
PERSONEN = [
    dict(x=23, y=1, oben=GROSS, breit=6, schulter=5, spaet=1, farben={"h": (66, 28, 0), "j": (0, 160, 40)}),
    dict(x=31, y=3, oben=MAEDCHEN, breit=4, schulter=7, spaet=0, farben={"h": (235, 170, 0), "j": (255, 0, 150)}),
    dict(x=43, y=3, oben=JUNGE, breit=4, schulter=7, spaet=0, farben={"h": (70, 30, 0), "j": (0, 180, 255)}),
    dict(x=52, y=1, oben=MUTTER, breit=5, schulter=5, spaet=2, farben={"h": (200, 45, 0), "j": (160, 0, 255)}),
]
HOCH_GROSS = [1, 1, 1, 1, 1, 1, 1]             # Hochfahren beim Schreck (Pixel je Bild)
HOCH_KIND = [1, 2, 2, 2, 2, 1, 1]
LACH_PHASE = [0, 3, 1, 4]
BLINZELN = [(20, 228), (60, 180), (4, 90, 240), (36, 196)]

# ── Popcorn ────────────────────────────────────────────────────────
# Landeplatz, Person darunter (wackelt mit), Flugdauer, Bogenhöhe,
# Rückwurf: (Werfer, Seite, Ärmel-Pixel, Hand) – None: fällt in den Eimer zurück oder hinter die Lehne
KOERNER = [
    ((24, 0), VATER, 22, 3, (VATER, "l", [(22, 4), (22, 3), (22, 2), (22, 1)], (23, 0))),
    ((20, 7), None, 26, 4, (VATER, "l", [(22, 6)], (21, 7))),
    ((30, 5), None, 18, 2.5, None),
    ((29, 9), None, 24, 5, (TOCHTER, "l", [(30, 8)], (30, 9))),
    ((32, 2), TOCHTER, 16, 3, (TOCHTER, "l", [(30, 6), (30, 5), (30, 4), (30, 3)], (31, 2))),
    ((44, 2), SOHN, 17, 3, (SOHN, "l", [(42, 6), (42, 5), (42, 4), (42, 3)], (43, 2))),
    ((49, 9), None, 23, 4.5, (SOHN, "r", [(47, 8)], (48, 9))),
    ((50, 5), None, 19, 3, None),
    ((53, 0), MAMA, 22, 3, (MAMA, "l", [(51, 4), (51, 3), (51, 2), (51, 1)], (52, 0))),
    ((57, 5), None, 24, 3.5, None),
    ((60, 7), None, 27, 4.5, (MAMA, "r", [(57, 6), (58, 6)], (59, 7))),
    ((38, 5), None, 20, 5, None),
    ((40, 5), None, 25, 6, None),
    ((39, 5), None, 15, 2.5, None),
]
REIHENFOLGE = [1, 8, 4, 10, 5, 3, 0, 6]                    # so wird eingesammelt
RUECK = {k: AUFRAEUMEN + 5 * i for i, k in enumerate(REIHENFOLGE)}
WUERFE = (10, 44, 222)                             # der Sohn wirft sich ein Korn in den Mund
NASCHEN = 28                                   # die Tochter greift in den Eimer
ERSTARRT = 84                                  # die Hand des Sohns bleibt im Eimer stecken
AUGEN_ZU = 96                                  # die Tochter hält sich die Hand vors Gesicht


def szene(f):
    if f < DUNKEL or f >= WIESE:
        return "wiese"
    if f < SCHRECK:
        return "dunkel"
    if f < MONSTER:
        return "blitz"
    return "monster" if f < SONNE else "sonne"


def schein(grund, f, anteil=1.0):
    """Grundfarbe plus Licht des Films (flimmert in drei deutlichen Stufen)."""
    farbe, staerke, stufen, halt = LICHT[szene(f)]
    s = staerke * stufen[ZUFALL[(f // halt) % len(ZUFALL)]] * anteil
    return tuple(min(255, round(g + c * s)) for g, c in zip(grund, farbe))


def flug(x0, y0, x1, y1, bogen, s):
    """Wurfbahn von (x0, y0) nach (x1, y1), in der Mitte um `bogen` Pixel höher."""
    return round(x0 + (x1 - x0) * s), round(y0 + (y1 - y0) * s - 4 * bogen * s * (1 - s))


def rueckflug(k):
    """Dauer und Bogen des Rückwurfs in den Eimer."""
    (x, y) = KOERNER[k][0]
    return 10 + abs(x - 39) // 4, max(2, (y + 5) / 2 - 1)


def fernseher(bild, f):
    bild.rechteck(1, 2, 12, 10, RAHMEN)                              # Rahmen nur oben und unten sichtbar
    bild.rechteck(1, 12, 12, 4, HOLZ)                                # Lowboard, so breit wie der Fernseher
    s = szene(f)
    if s == "wiese":                                                 # Himmel, Wiese, Sonne, Wolke zieht
        bild.rechteck(1, 3, 12, 6, F_FARBEN["b"])
        bild.rechteck(1, 9, 12, 2, F_FARBEN["g"])
        bild.rechteck(10, 4, 2, 2, F_FARBEN["y"])
        bild.rechteck(2 + ((f - WIESE) % 255) // 25, 5, 3, 1, F_FARBEN["w"])
    elif s == "dunkel":
        bild.rechteck(1, 3, 12, 8, F_FARBEN["v"])
        t = f - DUNKEL
        if t >= 8 and t % 13 != 0:                                   # zwei Augen im Dunkeln, kommen näher
            gross = 1 + (t >= 20)
            for x in (6 - gross, 8):
                bild.rechteck(x, 6, gross, 1 + (t >= 30), F_FARBEN["y"])
    elif s == "blitz":
        bild.rechteck(1, 3, 12, 8, F_FARBEN["w"])
    elif s == "monster":
        bild.rechteck(1, 3, 12, 8, F_FARBEN["r"])
        bild.figur(2 + (f // 2) % 2, 3, F_MONSTER, F_FARBEN)         # zittert
    else:
        bild.rechteck(1, 3, 12, 6, F_FARBEN["o"])
        bild.figur(4, max(5, 8 - (f - SONNE) // 12), F_SONNE, F_FARBEN)          # die Sonne geht auf
        bild.rechteck(1, 9, 12, 2, F_FARBEN["g"])


def sofa(bild, f):
    kante = schein(KANTE, f, 0.35)
    bild.rechteck(22, 5, 38, 5, SOFA)                                # Lehne
    bild.rechteck(22, 5, 38, 1, kante)
    bild.rechteck(22, 10, 38, 6, DECKE)                              # Decke über allen Beinen
    bild.rechteck(22, 10, 38, 1, SAUM)                               # umgeschlagener Saum
    for x in (19, 60):                                               # Armlehnen
        bild.rechteck(x, 8, 3, 8, ARMLEHNE)
        bild.rechteck(x, 8, 3, 1, kante)


def haltung(i, f):
    """→ hoch (Pixel), Mund offen, beide Arme oben."""
    p = PERSONEN[i]
    t = f - SCHRECK - p["spaet"]
    folge = HOCH_KIND if p["schulter"] == 7 else HOCH_GROSS
    if 0 <= t < 20:
        return (folge[t] if t < len(folge) else 0), True, t < 14
    if LACHEN <= f < LACH_ENDE:
        oben = ((f + LACH_PHASE[i]) // 3) % 2
        return oben, bool(oben), False
    return 0, False, False


def person(bild, i, f, hoch, mund, arme):
    p = PERSONEN[i]
    x, y, n = p["x"], p["y"], len(p["oben"])
    haut = schein(HAUT_GRUND, f)
    zu = any(b <= f < b + 2 for b in BLINZELN[i]) or (i == TOCHTER and AUGEN_ZU <= f < SCHRECK)
    farben = dict(p["farben"], s=haut, m=MUND if mund else haut, a=haut if zu else AUGE)
    for k in range(hoch):                                            # Rumpf streckt sich
        bild.rechteck(x, y + n - 1 - k, p["breit"], 1, farben["j"])
    bild.figur(x, y - hoch, p["oben"], farben)
    for aermel, hand in arme.values():
        for ax, ay in aermel:
            bild.setze(ax, ay, farben["j"])
        bild.setze(*hand, haut)


def eimer(bild, stufe, hoch):
    y = 7 - hoch
    for k in range(5):                                               # rot-weiß gestreift
        bild.rechteck(37 + k, y, 1, 4, EIMER_ROT if k % 2 == 0 else EIMER_WEISS)
    if stufe >= 1:
        bild.rechteck(37, y - 1, 5, 1, KORN)
    if stufe >= 2:                                                   # zwei Höcker auf den weißen Streifen
        bild.setze(38, y - 2, KORN)
        bild.setze(40, y - 2, KORN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        fernseher(bild, f)
        sofa(bild, f)

        # ── Arme: Schreck, Naschen, Einsammeln ──
        zustand = [haltung(i, f) for i in range(4)]
        arme = [{}, {}, {}, {}]
        for i, (hoch, _, beide) in enumerate(zustand):
            if beide:
                p = PERSONEN[i]
                for seite, ax in (("l", p["x"] - 1), ("r", p["x"] + p["breit"])):
                    ys = p["schulter"] - hoch
                    arme[i][seite] = ([(ax, ys), (ax, ys - 1)], (ax, ys - 2))
        mund = [z[1] for z in zustand]
        if ERSTARRT <= f < SCHRECK or any(w <= f < w + 9 for w in WUERFE):
            arme[SOHN]["l"] = ([(42, 7)], (42, 6))                   # Hand im Eimer
        for w in WUERFE:                                             # Mund auf, fangen, kauen
            if w + 10 <= f < w + 22 or (w + 22 <= f < w + 32 and (f // 2) % 2):
                mund[SOHN] = True
        if NASCHEN <= f < NASCHEN + 6:
            arme[TOCHTER]["r"] = ([(35, 7)], (36, 6))
        if NASCHEN + 6 <= f < NASCHEN + 16 and (f // 2) % 2:
            mund[TOCHTER] = True
        if AUGEN_ZU <= f < SCHRECK:
            arme[TOCHTER]["l"] = ([(30, 7), (30, 6)], (30, 5))
        for k, c in RUECK.items():
            if c - 5 <= f <= c + 1:
                wer, seite, aermel, hand = KOERNER[k][4]
                arme[wer][seite] = (aermel, hand)
        for i in range(4):
            person(bild, i, f, zustand[i][0], mund[i], arme[i])

        # ── Eimer und Popcorn ──
        zurueck = 0
        fliegt = []
        for k, (ziel, wer, dauer, bogen, rueck) in enumerate(KOERNER):
            start = SCHRECK + k % 4
            if f < start:
                continue
            if f < start + dauer:
                fliegt.append(flug(37 + k % 5, 5, *ziel, bogen, (f - start) / dauer))
            elif rueck is None:
                zurueck += 1
            else:
                c = RUECK[k]
                dauer2, bogen2 = rueckflug(k)
                if f < c:
                    fliegt.append((ziel[0], ziel[1] - (zustand[wer][0] if wer is not None else 0)))
                elif f < c + dauer2:
                    fliegt.append(flug(*ziel, 38 + k % 3, 5, bogen2, (f - c) / dauer2))
                else:
                    zurueck += 1
        stufe = 2 if f < SCHRECK or zurueck == len(KOERNER) else (1 if zurueck >= 3 else 0)
        t = f - SCHRECK
        eimer(bild, stufe, [1, 2, 3, 3, 2, 1][t] if 0 <= t < 6 else 0)
        for w in WUERFE:
            if w + 6 <= f < w + 22:
                fliegt.append(flug(42, 5, 43, 6, 5.5, (f - w - 6) / 16))
        for x, y in fliegt:
            bild.setze(x, y, KORN)
        liste.append(bild)
    return liste
