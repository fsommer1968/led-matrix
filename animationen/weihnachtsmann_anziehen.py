"""Beim Weihnachtsmann: Ankleiden am Morgen des großen Tages. Ein Wichtel springt an den
Lichtschalter, das Licht geht an: Der Weihnachtsmann steht groß im Ankleidezimmer, noch mit Glatze
und in Socken, und reckt sich gähnend. Links an der Garderobe hängen Mütze und Gürtel, neben ihm
stehen die schwarzen Stiefel. Ächzend zieht er den ersten Stiefel an und hüpft dabei auf einem Bein,
beim zweiten hüpft und wackelt er noch heftiger (der Wichtel hüpft vor Vergnügen mit), dann stampft
er auf. Er holt den Gürtel, legt ihn um und zieht ihn in drei Rucken enger: Der Bauch quillt über
und unter dem Gürtel hervor, das Gesicht läuft rot an, der Knopf über dem Gürtel zittert – und
springt ab. Er fliegt in hohem Bogen durchs Zimmer, der Wichtel rennt hin, springt und fängt ihn.
Der Weihnachtsmann schaut verdutzt hinterher, lockert den Gürtel um ein Loch und atmet aus, setzt
die Mütze auf und zeigt den Daumen hoch; der Wichtel hält stolz den Knopf in die Höhe. Dann stapft
der Weihnachtsmann links hinaus, der Wichtel springt wieder an den Schalter, und das Licht geht aus.
Die Runde schließt ohne Sprung (dunkel – Licht an … Licht aus – dunkel) – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Dielen, die Garderobe als ein
Brett mit zwei Haken, Stiefel und Gürtel schwarz (kein Licht), der Weihnachtsmann aus waagerechten
Streifen (gleiche Nachbarspalten), Arme als einfache Linien, Wichtel fünf Spalten breit; die
Dunkelheit am Rundenende kostet fast nichts. Gemessen: rund 63 KB.
"""
import math

from basis import B, GELB, GOLD, GRAU, GRUEN, HAUT, HELLBLAU, HELLBRAUN, ROT, WEISS, Bild

NAME = "weihnachtsmann_anziehen"
TITEL = "Der Weihnachtsmann zieht sich an"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (10, 20, 50)                            # gedämpft (große Fläche), Schwarz hebt sich ab
BODEN = HELLBRAUN                              # Dielen (sehr dunkel, Holz leuchtet sonst orange)
BRETT = HELLBRAUN                              # Garderobenbrett
SCHWARZ = (0, 0, 0)                            # Stiefel und Gürtel
GLANZ = GRAU                                   # Glanzpunkt auf der Stiefelspitze
SOCKE = (150, 150, 175)
AUGE = (50, 25, 10)
NASE = (255, 70, 70)
MUND = (120, 0, 20)
# Gesicht beim Einziehen: blass wie HAUT, dann immer röter
GESICHT = [HAUT, (240, 135, 115), (255, 90, 80), (255, 40, 40)]
SCHALTER = GRAU
STIEFEL_W = (150, 0, 20)                       # Stiefelchen des Wichtels

# ── Ort ────────────────────────────────────────────────────────────
CX = 20                                        # Mittelspalte des Weihnachtsmanns
HUT_HAKEN = (3, 4)                             # Mütze am Haken: Mittelspalte, oberste Zeile
GURT_X = 9                                     # Gürtel am Haken: Spalten 9–10, Zeilen 4–8, Schnalle 9
STIEFEL1_X = 8                                 # linker Stiefel steht: Spitze 8, Schaft 9–11
STIEFEL2_X = 32                                # rechter Stiefel steht: Spitze 32, Schaft 29–31
W_X = 54                                       # Wichtel (linke Spalte), steht am Schalter
SCHALTER_X = 59                                # Lichtschalter, Zeilen 5–6

# ── Zeitplan (Bild) ────────────────────────────────────────────────
LICHT_AN, LICHT_AUS = 6, 250
GAEHNT = (8, 16)
S1 = 16                                        # erster Stiefel: greifen, tragen, hüpfen, ab
S2 = 58                                        # zweiter Stiefel
S_PULL1, S_PULL2 = 24, 30                      # so lange wird gezogen und gehüpft
GURT = 106                                     # Gürtel holen
WICKELN = 118                                  # umlegen
RUCKE = (126, 134, 142)                        # enger ziehen (je 4 Bilder)
ZITTERN = 148
PLOPP = 156                                    # der Knopf springt ab …
FANG = 184                                     # … und der Wichtel fängt ihn
LOCKERN = 186
HUT = 196
DAUMEN = (212, 224)
GEHT = 224                                     # stapft links hinaus

# Mütze (Mittelspalte 3, Zipfel mit Bommel rechts): r rot, w weiß
MUETZE = ["..rrrrr.", ".wwwwwwr", ".......w"]
MUETZE_FARBEN = {"r": ROT, "w": WEISS}

# Wichtel von vorn, 5 breit: w Bommel/Bart, y Mütze, h Gesicht/Hände, g Gewand, s Stiefelchen
W_STEHT = ["..w..", "..y..", ".yyy.", ".hhh.", ".www.", "ggggg", ".ggg.", ".s.s."]
W_GEHT = ["..w..", "..y..", ".yyy.", ".hhh.", ".www.", "ggggg", ".ggg.", "..s.s"]
W_HOCH = ["h.w.h", "g.y.g", "gyyyg", ".hhh.", ".www.", ".ggg.", ".ggg.", ".s.s."]
W_EIN_ARM = ["..w.h", "..y.g", ".yyyg", ".hhh.", ".www.", "gggg.", ".ggg.", ".s.s."]
W_FARBEN = {"w": WEISS, "y": GELB, "h": HAUT, "g": GRUEN, "s": STIEFEL_W}


def rund(v):
    return int(math.floor(v + 0.5))


def zwischen(a, b, t):
    t = max(0.0, min(1.0, t))
    return (rund(a[0] + (b[0] - a[0]) * t), rund(a[1] + (b[1] - a[1]) * t))


# ── Zeichnen ───────────────────────────────────────────────────────
def stiefel_steht(bild, spitze, unten, nach_links):
    """Stiefel von der Seite: Schaft 3 breit, Fuß 4 breit, Glanz auf der Spitze."""
    schaft = spitze + 1 if nach_links else spitze - 3
    bild.rechteck(schaft, unten - 2, 3, 2, SCHWARZ)
    bild.rechteck(min(spitze, schaft), unten, 4, 1, SCHWARZ)
    bild.setze(spitze, unten, GLANZ)


def stiefel_an(bild, x0, unten, nach_links):
    """Stiefel am Bein (von vorn): Schaft 4 breit, die Spitze zeigt nach außen."""
    bild.rechteck(x0, unten - 2, 4, 3, SCHWARZ)
    spitze = x0 - 1 if nach_links else x0 + 4
    bild.setze(spitze, unten, GLANZ)


def bein(bild, x0, nach_links, dy, hub, stiefel, rest):
    """Ein Bein, 4 Spalten ab x0. hub: um so viele Zeilen gehoben. stiefel: angezogen;
    rest: der Stiefel hängt noch so viele Zeilen unter dem Fuß (wird gerade angezogen)."""
    fuss = 14 - hub + dy
    oben = 11 + dy
    if stiefel and not rest:
        bild.rechteck(x0, oben, 4, fuss - 2 - oben, ROT)
        stiefel_an(bild, x0, fuss, nach_links)
        return
    bild.rechteck(x0, oben, 4, fuss - 1 - oben, ROT)
    bild.rechteck(x0, fuss - 1, 4, 2, SOCKE)
    if rest:
        stiefel_an(bild, x0, fuss + rest, nach_links)


def arm(bild, sx, sy, hx, hy, standard, daumen=False):
    """Arm von der Schulter (sx, sy) zur Hand (hx, hy): Ärmel rot, Bündchen weiß, Hand."""
    if standard:                                                     # hängt am Bauch herab
        r = -1 if hx < sx else 1
        bild.setze(sx, sy, ROT)
        bild.rechteck(sx + r, sy + 1, 1, 2, ROT)
        bild.setze(sx + r, sy + 3, WEISS)
        bild.setze(sx + r, sy + 4, HAUT)
        return
    n = max(abs(hx - sx), abs(hy - sy), 1)
    punkte = [(rund(sx + (hx - sx) * i / n), rund(sy + (hy - sy) * i / n)) for i in range(n + 1)]
    for x, y in punkte[:-2]:
        bild.setze(x, y, ROT)
    if len(punkte) >= 2:
        bild.setze(*punkte[-2], WEISS)
    bild.setze(hx, hy, HAUT)
    if daumen:                                                       # Faust (2×2) mit Daumen nach oben
        bild.rechteck(hx, hy - 1, 2, 2, HAUT)
        bild.setze(hx, hy - 2, HAUT)


def mann(bild, s):
    cx, dy = s["cx"], s["dy"]
    g = GESICHT[s["rot"]]
    # Kopf: Glatze (oder Mütze), Haarkranz, Augen, Nase, Schnurrbart
    if not s["hut"]:
        bild.rechteck(cx - 1, 1 + dy, 3, 1, g)
    bild.rechteck(cx - 3, 2 + dy, 7, 2, WEISS)
    bild.rechteck(cx - 2, 2 + dy, 5, 2, g)
    for ax in (cx - 1, cx + 1):
        bild.setze(ax + s["blick"], 3 + dy, AUGE)
    bild.rechteck(cx - 3, 4 + dy, 7, 1, WEISS)
    bild.rechteck(cx - 1, 4 + dy, 3, 1, g)
    bild.setze(cx, 4 + dy, NASE)
    # Rumpf: Schultern, Bart, Bauch, Gürtelzeile, Pelzsaum
    bild.rechteck(cx - 5, 5 + dy, 11, 2, ROT)
    bild.rechteck(cx - 3, 5 + dy, 7, 1, WEISS)
    bild.rechteck(cx - 2, 6 + dy, 5, 1, WEISS)
    if s["mund"]:
        bild.setze(cx, 5 + dy, MUND)
    bild.rechteck(cx - 6, 7 + dy, 13, 1, ROT)
    stufe = s["eng"]
    b8, b9, b10 = [(6, 6, 6), (6, 5, 6), (7, 4, 7), (7, 4, 7)][stufe]
    if stufe == 3 and s["zittert"]:
        b8 = 6
    bild.rechteck(cx - b8, 8 + dy, 2 * b8 + 1, 1, ROT)
    bild.rechteck(cx - b9, 9 + dy, 2 * b9 + 1, 1, ROT)
    bild.rechteck(cx - b10, 10 + dy, 2 * b10 + 1, 1, WEISS)
    knopf = s["knopf"]
    if knopf == "dran":
        bild.setze(cx, 7 + dy, GOLD)
    elif knopf == "zittert":
        bild.setze(cx, 7 + dy, WEISS if s["zittert"] else GOLD)
    else:
        bild.setze(cx, 7 + dy, WEISS)                                # das Unterhemd blitzt durch
    gurt = s["gurt"]
    if gurt is not None:
        if gurt >= 7:                                                # zu: ganz herum, Schnalle
            bild.rechteck(cx - b9, 9 + dy, 2 * b9 + 1, 1, SCHWARZ)
            bild.rechteck(cx - 1, 9 + dy, 3, 1, GOLD)
        else:                                                        # wird von beiden Seiten umgelegt
            bild.rechteck(cx - 6, 9 + dy, gurt, 1, SCHWARZ)
            bild.rechteck(cx + 7 - gurt, 9 + dy, gurt, 1, SCHWARZ)
    # Beine
    (hub_l, st_l, rest_l), (hub_r, st_r, rest_r) = s["beine"]
    bein(bild, cx - 4, True, dy, hub_l, st_l, rest_l)
    bein(bild, cx + 1, False, dy, hub_r, st_r, rest_r)
    # Mütze
    if s["hut"]:
        bild.figur(cx - 3, 0 + dy, MUETZE, MUETZE_FARBEN)
    # Arme (Hände relativ zur Mitte, None = hängen herab)
    hl, hr = s["hl"], s["hr"]
    arm(bild, cx - 6, 6 + dy, cx - 7 if hl is None else cx + hl[0], 10 + dy if hl is None else hl[1] + dy,
        hl is None)
    arm(bild, cx + 6, 6 + dy, cx + 7 if hr is None else cx + hr[0], 10 + dy if hr is None else hr[1] + dy,
        hr is None, s["daumen"])


def wichtel(bild, x, hoch, zeilen):
    bild.figur(x, 7 - hoch, zeilen, W_FARBEN)


def knopf_fliegt(bild, x, y, f):
    """Der Knopf dreht sich im Flug: mal flach, mal hochkant."""
    form = [((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0)), ((0, 0), (1, 0), (0, 1), (1, 1)),
            ((0, 0), (0, 1))][(f // 2) % 4]
    for dx, dy in form:
        bild.setze(x + dx, y + dy, GOLD)


# ── Ablauf ─────────────────────────────────────────────────────────
TROPFEN = [(0, 0), (1, -1), (2, -1), (3, 0), (4, 1), (5, 3)]          # Schweißtropfen fliegt seitlich weg


def stiefel_phase(f, start, links, s, welt, dauer, wackeln):
    """Einen Stiefel anziehen: greifen (6), tragen und Bein heben (6), ziehen und hüpfen
    (dauer), Bein absetzen (4), aufstampfen. Liefert True, solange die Phase läuft."""
    seite = -1 if links else 1
    i = 0 if links else 1
    q = f - start
    stehend = ((STIEFEL1_X - CX, 11) if links else (STIEFEL2_X - CX, 11))   # Hand an der Spitze/Schaftkante
    fuss_hand = (-5, 11) if links else (5, 11)
    if q < 6:                                                        # greifen
        hand = zwischen((7 * seite, 10), stehend, q / 5)
        s["hl" if links else "hr"] = hand
        return True
    if q < 12:                                                       # tragen, Bein heben
        hand = zwischen(stehend, fuss_hand, (q - 6) / 5)
        s["hl" if links else "hr"] = hand
        s["hr" if links else "hl"] = zwischen((7 * -seite, 10), (0, 11), (q - 6) / 5)
        s["beine"][i][0] = 0 if q < 8 else 1 if q < 10 else 2
        welt["traegt"] = (CX + hand[0], hand[1] + 3, links)
        return True
    q -= 12
    if q < dauer:                                                    # ziehen, hüpfen
        rest = 2 if q < 6 else 1 if q < dauer // 2 + 2 else 0
        s["beine"][i] = [2, True, rest]
        oben = 10 + rest
        s["hl"], s["hr"] = ((-5, oben), (0, oben)) if links else ((0, oben), (5, oben))
        if q % 6 in (2, 3, 4):
            s["dy"] = -1
        s["cx"] = CX + wackeln[(q // 6) % len(wackeln)]
        s["mund"] = q % 6 < 3
        if q % 12 == 4:
            welt["tropfen"].append((f, -seite))
        return True
    q -= dauer
    if q < 4:                                                        # Bein absetzen
        s["beine"][i] = [2 - q // 2 - (q == 3), True, None]
        return True
    if q < 6:                                                        # aufstampfen: Staub
        x0 = CX - 6 if links else CX + 5
        welt["staub"] = (x0, x0 + 2)
    return False


def zustand(f):
    s = dict(cx=CX, dy=0, beine=[[0, False, None], [0, False, None]], hl=None, hr=None, daumen=False,
             gurt=None, eng=0, knopf="dran", zittert=False, rot=0, mund=False, blick=0, hut=False)
    welt = dict(stiefel1=True, stiefel2=True, gurt_haken=True, gurt_hand=None, hut_haken=True,
                hut_pos=None, traegt=None, tropfen=[], staub=None, knopf=None, puste=None)
    if GAEHNT[0] <= f < GAEHNT[1]:                                   # reckt sich und gähnt
        oben = 1 if 10 <= f < 14 else 3
        s["hl"], s["hr"] = (-7, oben), (7, oben)
        s["mund"] = 9 <= f < 15
    # erster Stiefel (links)
    if f >= S1 + 6:
        welt["stiefel1"] = False
    if f >= S1 + 12:
        s["beine"][0] = [0, True, None]
    if S1 <= f:
        stiefel_phase(f, S1, True, s, welt, S_PULL1, (1, 0, -1, 0))
    # zweiter Stiefel (rechts): heftiger
    if f >= S2 + 6:
        welt["stiefel2"] = False
    if f >= S2 + 12:
        s["beine"][1] = [0, True, None]
    if S2 <= f:
        stiefel_phase(f, S2, False, s, welt, S_PULL2, (1, 2, 0, -2, 0))
    # Gürtel
    if GURT <= f < GURT + 6:                                         # greifen
        s["hl"] = zwischen((-7, 10), (GURT_X + 2 - CX, 6), (f - GURT) / 5)
    elif GURT + 6 <= f < WICKELN:                                    # holen
        s["hl"] = zwischen((GURT_X + 2 - CX, 6), (-7, 9), (f - GURT - 6) / 5)
    if f >= GURT + 6:
        welt["gurt_haken"] = False
    if GURT + 6 <= f < WICKELN:
        welt["gurt_hand"] = (CX + s["hl"][0], s["hl"][1])
    if WICKELN <= f < WICKELN + 6:                                   # von beiden Seiten umlegen
        t = (f - WICKELN) / 5
        s["gurt"] = 1 + (f - WICKELN)
        s["hl"] = zwischen((-7, 9), (-2, 9), t)
        s["hr"] = zwischen((7, 10), (2, 9), t)
    if f >= WICKELN + 6:
        s["gurt"] = 7
    if WICKELN + 6 <= f < LOCKERN + 8:                               # die Hände bleiben an der Schnalle
        s["hl"], s["hr"] = (-2, 9), (2, 9)
    for k, r in enumerate(RUCKE):                                    # dreimal enger
        if r <= f < r + 4:
            s["hl"], s["hr"] = (-3, 9), (3, 9)
            s["mund"] = True
        if f >= r + 2:
            s["eng"], s["rot"] = k + 1, k + 1
    if RUCKE[2] <= f < PLOPP and f % 8 == 2:
        welt["tropfen"].append((f, -1 if f % 16 == 2 else 1))
    if ZITTERN <= f < PLOPP:
        s["knopf"], s["zittert"] = "zittert", f % 2 == 1
    if f >= PLOPP:
        s["knopf"] = "weg"
    if PLOPP <= f < FANG:                                            # Flug im Bogen zum Wichtel
        t = (f - PLOPP) / (FANG - PLOPP)
        x = CX + (W_X - 10 + 2 - CX) * t
        y = 7 + (4 - 7) * t - 4 * 6 * t * (1 - t)
        welt["knopf"] = (rund(x), rund(y))
    if PLOPP <= f < PLOPP + 2:
        welt["plopp"] = True
    if PLOPP + 2 <= f < LOCKERN + 6:                                 # verdutzt, schaut hinterher
        s["blick"] = 1
        s["mund"] = f < PLOPP + 14
        s["rot"] = 3 if f < PLOPP + 8 else 2
    if LOCKERN + 2 <= f < LOCKERN + 6:                               # lockern
        s["hl"], s["hr"] = (-3, 9), (3, 9)
    if f >= LOCKERN + 4:
        s["eng"], s["rot"] = 0, 0 if f >= LOCKERN + 6 else 1
    if LOCKERN + 4 <= f < LOCKERN + 10:                              # pustet erleichtert aus
        welt["puste"] = f - LOCKERN - 4
    # Mütze
    if HUT <= f < HUT + 5:
        s["hl"] = zwischen((-7, 10), (HUT_HAKEN[0] + 5 - CX, 5), (f - HUT) / 4)
    elif HUT + 5 <= f < HUT + 13:
        t = (f - HUT - 5) / 7
        welt["hut_haken"] = False
        hx, hy = zwischen(HUT_HAKEN, (CX, 0), t)
        welt["hut_pos"] = (hx, hy)
        s["hl"] = zwischen((HUT_HAKEN[0] + 5 - CX, 5), (-4, 1), t)
    elif HUT + 13 <= f < HUT + 15:
        s["hl"] = (-6, 4)
    if f >= HUT + 5:
        welt["hut_haken"] = False
    if f >= HUT + 13:
        s["hut"] = True
    # Daumen hoch
    if DAUMEN[0] <= f < DAUMEN[1]:
        s["hr"] = (8, 4) if f >= DAUMEN[0] + 2 else (7, 6)
        s["daumen"] = f >= DAUMEN[0] + 2
    # hinausstapfen
    if f >= GEHT:
        q = f - GEHT
        s["cx"] = CX - rund(q * 29 / 24)
        p = (q // 3) % 2
        s["beine"] = [[p, True, None], [1 - p, True, None]]
    return s, welt


def wichtel_zustand(f):
    """Liefert (x, Höhe, Zeilen, Knopf-Position oder None)."""
    if f < LICHT_AN + 3:                                             # landet nach dem Sprung an den Schalter
        return W_X, max(0, 2 - (f - LICHT_AN)), W_EIN_ARM if f < LICHT_AN + 2 else W_STEHT, None
    if f < PLOPP:
        hoch = 1 if S2 + 12 <= f < S2 + 12 + S_PULL2 and (f - S2) % 8 < 3 else 0      # hüpft vor Vergnügen mit
        return W_X, hoch, W_STEHT, None
    if f < FANG - 7:                                                 # rennt unter den Knopf
        q = f - PLOPP
        x = W_X - rund(10 * q / (FANG - 7 - PLOPP))
        return x, 0, W_GEHT if (q // 2) % 2 else W_STEHT, None
    x = W_X - 10
    if f < FANG:                                                     # springt mit erhobenen Armen
        hoch = [0, 0, 1, 2, 2, 2, 2][f - (FANG - 7)]
        return x, hoch, W_HOCH, None
    if f < FANG + 4:                                                 # gefangen!
        hoch = [2, 1, 0, 0][f - FANG]
        return x, hoch, W_HOCH, (x + 2, 6 - hoch)
    if f < GEHT:                                                     # hält ihn stolz hoch
        hoch = 1 if (f - FANG) % 10 < 3 and f < DAUMEN[1] else 0
        return x, hoch, W_EIN_ARM, (x + 4, 6 - hoch)
    if f < LICHT_AUS - 4:                                            # zurück zum Schalter
        q = f - GEHT
        x = W_X - 10 + rund(10 * q / (LICHT_AUS - 4 - GEHT))
        return x, 0, W_GEHT if (q // 2) % 2 else W_STEHT, None
    hoch = [1, 2, 2, 2][f - (LICHT_AUS - 4)]                         # springt an den Schalter
    return W_X, hoch, W_EIN_ARM, None


def bilder():
    liste = []
    for f in range(255):
        if f < LICHT_AN or f >= LICHT_AUS:                           # dunkel
            liste.append(Bild(SCHWARZ))
            continue
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, BODEN)
        bild.rechteck(0, 2, 12, 1, BRETT)                            # Garderobe mit zwei Haken
        bild.setze(HUT_HAKEN[0], 3, GLANZ)
        bild.setze(GURT_X + 1, 3, GLANZ)
        bild.rechteck(SCHALTER_X, 5, 1, 2, SCHALTER)
        bild.setze(SCHALTER_X, 5, WEISS)
        s, welt = zustand(f)
        if welt["hut_haken"]:
            bild.figur(HUT_HAKEN[0] - 3, HUT_HAKEN[1], MUETZE, MUETZE_FARBEN)
        if welt["gurt_haken"]:
            bild.rechteck(GURT_X, 4, 2, 5, SCHWARZ)
            bild.rechteck(GURT_X, 9, 2, 1, GOLD)
        if welt["stiefel1"]:
            stiefel_steht(bild, STIEFEL1_X, 14, True)
        if welt["stiefel2"]:
            stiefel_steht(bild, STIEFEL2_X, 14, False)
        if welt["staub"]:
            for x in welt["staub"]:
                bild.setze(x, 14, GRAU)
        mann(bild, s)
        if welt["traegt"]:                                           # Stiefel in der Hand
            x, unten, links = welt["traegt"]
            stiefel_steht(bild, x, unten, links)
        if welt["gurt_hand"]:                                        # Gürtel hängt an der Hand
            x, y = welt["gurt_hand"]
            bild.rechteck(x - 2, y - 2, 2, 5, SCHWARZ)
            bild.rechteck(x - 2, y + 3, 2, 1, GOLD)
        if welt["hut_pos"]:
            hx, hy = welt["hut_pos"]
            bild.figur(hx - 3, hy, MUETZE, MUETZE_FARBEN)
        for start, seite in welt["tropfen"]:                         # Schweißtropfen
            i = f - start
            if 0 <= i < len(TROPFEN):
                dx, dy = TROPFEN[i]
                bild.setze(s["cx"] + seite * (4 + dx), 2 + dy + s["dy"], HELLBLAU)
        if welt.get("plopp"):                                        # Plopp!
            for dx, dy in ((-1, -1), (1, -1), (2, 0), (1, 1), (-1, 1), (-2, 0)):
                bild.setze(s["cx"] + dx, 7 + dy, GELB)
        if welt["puste"] is not None:                                # erleichtert ausgepustet
            i = welt["puste"]
            bild.setze(s["cx"] - 4 - i, 5 + i // 3, SOCKE)
            bild.setze(s["cx"] - 5 - i, 5 + i // 3, SOCKE)
        if welt["knopf"]:
            knopf_fliegt(bild, *welt["knopf"], f)
        x, hoch, zeilen, knopf = wichtel_zustand(f)
        wichtel(bild, x, hoch, zeilen)
        if knopf:
            bild.setze(*knopf, GOLD)
        liste.append(bild)
    return liste
