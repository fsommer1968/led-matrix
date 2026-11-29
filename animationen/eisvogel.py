"""Eisvogel am gefrorenen Bach: In der Abenddämmerung ragt von links ein verschneiter Zweig über den
zugefrorenen Bach, hinten liegen das verschneite Ufer und ein dunkler Waldsaum, im Eis ein dunkles
Loch. Auf dem Zweig sitzt ein Eisvogel (leuchtend türkisblau, orange Brust, weißer Halsfleck, langer
Schnabel). Er wippt, späht hinunter, duckt sich und stürzt sich kopfüber ins Eisloch – das Wasser
spritzt, Ringe laufen aus. Kurz ist er verschwunden, dann schießt er mit einem silbernen Fischchen
im Schnabel heraus, fliegt in einem Bogen auf seinen Zweig zurück (Schnee stäubt beim Landen),
schlägt den Fisch ein paarmal auf den Ast, dass Schnee herabrieselt, und schluckt ihn Stück für
Stück hinunter. Zufrieden wippt er, hüpft herum und schaut wieder aufs Loch – Anfang und Ende
zeigen dasselbe Bild, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in drei waagerechten Streifen, Zweig, Ufer und
Eis waagerecht, der Waldsaum mit nur drei Fichtenspitzen, zwei Sterne, kein Schneefall – nur ein
paar Krümel vom Zweig und die Spritzer am Loch. Der Zweig ist sehr dunkel gehalten (Braun leuchtet
auf den LEDs sonst orange) und hat eine Schneeauflage, damit er sich vom Himmel abhebt; Eis und
Schnee sind gedämpft, damit der Vogel der Farbklecks bleibt.
"""
import math

from basis import B, HELLBRAUN, Bild, dimmen

NAME = "eisvogel"
TITEL = "Eisvogel am Eisloch"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = [(6, 12, 44)] * 3 + [(12, 24, 66)] * 3 + [(20, 36, 88)] * 4      # Zeilen 0–9, deutliche Stufen
STERN = (255, 240, 200)
STERNE = [(40, 1, 0, 51), (55, 4, 30, 85)]      # x, y, Phase, Periode (teilt 255)
SAUM = (0, 38, 22)                              # dunkler Waldsaum hinter dem Bach
UFER = (150, 160, 205)                          # verschneites Ufer hinten (gedämpft)
EIS = (60, 74, 118)                             # Bacheis, große Fläche gedämpft
EIS_HELL = (84, 100, 148)                       # ein paar Streifen im Eis
WASSER = (0, 12, 40)                            # das dunkle Loch
RING = (60, 110, 190)                           # Wellenringe
SPRITZER = (170, 205, 250)
HOLZ = HELLBRAUN                                # Zweig, sehr dunkel (auf den LEDs Holzbraun)
ZWEIG_SCHNEE = (165, 176, 222)
KRUEMEL = (225, 232, 250)
SILBER = (215, 225, 242)                        # Fischchen: Rücken glänzt …
BAUCH = (120, 138, 172)                         # … Bauch und Schwanz dunkler

# Eisvogel: b Türkisblau (Kopf, Rücken), B Kobaltblau (Flügel, Schwanz), o Orange, w weißer Halsfleck,
# a Auge, s Schnabel, r Füße
VOGEL = {"b": (0, 190, 235), "B": (0, 70, 205), "o": (255, 95, 0), "w": (230, 236, 248),
         "a": (0, 0, 0), "s": (95, 95, 108), "r": (235, 30, 20)}

# ── Orte ───────────────────────────────────────────────────────────
ZWEIG_Y = 6                                     # Schneeauflage; Holz darunter in Zeile 7
ZWEIG_BIS = 23                                  # Zweigspitze
SAUM_VON = 28
FICHTEN = [(33, 3), (46, 4), (58, 3)]           # Mitte, Höhe über dem Saum
UFER_Y = 10
EIS_Y = 11                                      # Eis in den Zeilen 11–15
H_EIS = 16 - EIS_Y
LOCH = [(12, 36, 40), (13, 35, 41), (14, 36, 40)]   # Zeile, von, bis
LOCH_X = 38                                     # Mitte des Lochs
TAUCH_Y = 13                                    # ab hier ist der Vogel unter Wasser
PLATZ_X = 12                                    # linke Spalte des sitzenden Vogels

# ── Figuren (Blick nach rechts; gespiegelt nach links) ──────────────
# Jede Figur: (Zeilen, Schnabelspitze (dx, dy)); sitzend stehen die Füße in Zeile 6 (auf dem Schnee)
SITZT = (["....bb.....",
          "...bbbb....",
          "...boabsss.",
          "..Bbwoo....",
          ".BBbooo....",
          "BBBBoo.....",
          "B...rr....."], (9, 2))
WIPPT = (["...........",
          "....bb.....",
          "...bbbb....",
          "B..boabsss.",
          "BBbbwoo....",
          ".BBbooo....",
          "....rr....."], (9, 3))
DUCKT = (["...........",
          "...........",
          "....bbb....",
          "B.bbbbab...",
          "BBBbbwoss..",
          ".BBbooo.s..",
          "....rr....."], (8, 5))
SCHLAEGT = (["...........",           # Kopf hinunter: der Fisch klatscht auf den Ast
             "...........",
             "...bb......",
             "..Bbbbb....",
             ".BBbwoab...",
             "BBBbooo.s..",
             "B...rr...s."], (9, 6))
RECKT = (["....bb.s...",             # Kopf hoch beim Schlucken
          "...bbbs....",
          "...boab....",
          "..Bbwoo....",
          ".BBbooo....",
          "BBBBoo.....",
          "B...rr....."], (7, 0))
# Sturzflug: schräg und senkrecht (Kopf voran, Flügel angelegt)
SCHRAEG = (["BB.......",
            ".BBbb....",
            "..Bbbbo..",
            "...bbboo.",
            "....bbab.",
            "......s..",
            ".......s."], (7, 6))
STEIL = ([".BB.",
          ".BB.",
          "BbbB",
          "bbbo",
          "bbwo",
          ".bb.",
          ".ab.",
          ".ss.",
          ".s.."], (1, 8))
STEIGT = (STEIL[0][::-1], (1, 0))               # schießt senkrecht heraus, Schnabel oben
# Flug: Flügel oben und unten
FLUG_OBEN = (["...BB........",
              "....BB..bb...",
              "BBbbbbbbbasss",
              "...oooooo....",
              ".............",
              "............."], (12, 2))
FLUG_UNTEN = ([".............",
               "........bb...",
               "BBbbbbbbbasss",
               "...oooooo....",
               "....BB.......",
               ".....BB......"], (12, 2))

# Fischchen der Länge nach, vom Schnabel weg: je Spalte (Rücken, Bauch); die letzte ist die Schwanzflosse
FISCH = [("s", "b"), ("s", "b"), ("s", "b"), ("s", None), ("f", "f")]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
WIPPEN = [(9, 13), (23, 27), (36, 40), (212, 216), (238, 242)]
DUCKT_AB, SPRUNG, STEIL_AB, EIN = 46, 56, 61, 68        # duckt sich, springt ab, stürzt senkrecht, taucht ein
WEG = 74                                                # ganz unter Wasser
AUF, OBEN = 92, 98                                      # schießt heraus, ist oben
LANDET = 124                                            # zurück auf dem Zweig (Blick nach links)
SCHLAEGE = [134, 142, 150, 158]                         # Fisch auf den Ast schlagen
SCHLUCK_AB, SCHLUCK_BIS = 170, 196                      # Fisch verschwindet Stück für Stück
DREHT = (224, 230)                                      # hüpft herum, schaut wieder aufs Loch


def figur(bild, x, y, sprite, rechts=True, bis_y=99):
    """Zeichnet den Vogel mit der linken oberen Ecke (x, y); liefert die Schnabelspitze.
    Pixel ab Zeile bis_y sind unter Wasser (nur über dem Loch)."""
    zeilen, (sx, sy) = sprite
    breite = max(len(z) for z in zeilen)
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != "." and y + dy < bis_y:
                bild.setze(x + (dx if rechts else breite - 1 - dx), y + dy, VOGEL[c])
    return (x + (sx if rechts else breite - 1 - sx), y + sy)


def an_spitze(sprite, spitze, rechts=True):
    """Linke obere Ecke, damit die Schnabelspitze bei spitze liegt."""
    zeilen, (sx, sy) = sprite
    breite = max(len(z) for z in zeilen)
    return (spitze[0] - (sx if rechts else breite - 1 - sx), spitze[1] - sy)


def fisch(bild, spitze, rechts, laenge=5):
    """Fischchen im Schnabel; laenge < 5: nur noch das hintere Ende schaut heraus."""
    r = 1 if rechts else -1
    for k, (oben, unten) in enumerate(FISCH[5 - laenge:]):
        x = spitze[0] + r * (k + 1)
        if oben == "f":                                          # Schwanzflosse gegabelt
            bild.setze(x, spitze[1] - 1, BAUCH)
            bild.setze(x, spitze[1] + 1, BAUCH)
        else:
            bild.setze(x, spitze[1], SILBER)
            if unten:
                bild.setze(x, spitze[1] + 1, BAUCH)


def hintergrund(bild, f):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    for x, y, phase, periode in STERNE:                          # zwei Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(SAUM_VON, UFER_Y - 2, B - SAUM_VON, 2, SAUM)
    for x, h in FICHTEN:
        for k in range(h):
            bild.rechteck(x - k, UFER_Y - 2 - h + k, 2 * k + 1, 1, SAUM)
    bild.rechteck(0, UFER_Y, B, 1, UFER)
    bild.rechteck(0, EIS_Y, B, H_EIS, EIS)
    bild.rechteck(5, 14, 9, 1, EIS_HELL)                         # Streifen im Eis
    bild.rechteck(50, 12, 8, 1, EIS_HELL)
    for y, x0, x1 in LOCH:
        bild.rechteck(x0, y, x1 - x0 + 1, 1, WASSER)
    # der Zweig von links: Schnee oben, Holz darunter, am Ansatz dicker
    bild.rechteck(0, ZWEIG_Y, ZWEIG_BIS + 1, 1, ZWEIG_SCHNEE)
    bild.rechteck(0, ZWEIG_Y + 1, ZWEIG_BIS + 1, 1, HOLZ)
    bild.rechteck(0, ZWEIG_Y + 2, 7, 1, HOLZ)
    bild.setze(ZWEIG_BIS + 1, ZWEIG_Y, HOLZ)                     # Spitze ohne Schnee


def ringe(bild, k):
    """Wellenringe im Loch: k = 0 eng, 1 mittel, 2 am Rand."""
    if k == 0:
        bild.rechteck(LOCH_X - 1, 13, 3, 1, RING)
    elif k == 1:
        bild.setze(LOCH_X - 2, 13, RING)
        bild.setze(LOCH_X + 2, 13, RING)
        bild.rechteck(LOCH_X - 1, 12, 3, 1, RING)
    elif k == 2:
        bild.setze(LOCH_X - 3, 13, RING)
        bild.setze(LOCH_X + 3, 13, RING)


def spritzer(bild, t):
    """Wasser spritzt aus dem Loch, t = Bilder seit dem Eintauchen (0–7)."""
    for vx, vy in ((-1.0, 2.2), (1.0, 2.2), (-0.5, 3.0), (0.5, 3.0), (-1.6, 1.4), (1.6, 1.4)):
        x = LOCH_X + vx * t
        y = 12 - vy * t + 0.45 * t * t
        if y < 12.5:
            bild.setze(x, y, SPRITZER if t < 5 else dimmen(SPRITZER, 0.6))


def kruemel(bild, f, start, x0):
    """Schnee rieselt vom Zweig bis aufs Eis."""
    t = f - start
    if 0 <= t < 6:
        for k, dx in enumerate((0, 2)):
            y = ZWEIG_Y + 2 + t - k
            if ZWEIG_Y + 2 <= y < EIS_Y:
                bild.setze(x0 + dx, y, KRUEMEL)


def bahn(t, a, b, hoch):
    """Punkt auf einem Bogen von a nach b (t = 0…1), in der Mitte um hoch angehoben."""
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - hoch * math.sin(math.pi * t))


def bilder():
    liste = []
    sitz_spitze = (PLATZ_X + SITZT[1][0], SITZT[1][1])
    spitze_links = (PLATZ_X + 10 - SITZT[1][0], SITZT[1][1])          # Schnabelspitze nach links
    for f in range(255):
        bild = Bild()
        hintergrund(bild, f)

        if f < DUCKT_AB or f >= DREHT[1]:                            # sitzt, schaut aufs Loch, wippt
            sprite = WIPPT if any(a <= f < b for a, b in WIPPEN) else SITZT
            figur(bild, PLATZ_X, 0, sprite)
        elif f < SPRUNG:                                             # duckt sich, zielt
            figur(bild, PLATZ_X, 0, DUCKT)
        elif f < WEG:                                                # Sturzflug kopfüber
            t = (f - SPRUNG) / (EIN - SPRUNG)
            x = sitz_spitze[0] + (LOCH_X - sitz_spitze[0]) * (1 - (1 - min(t, 1)) ** 2)
            y = 4 + (TAUCH_Y - 4) * min(t, 1) ** 2 + max(0, f - EIN) * 1.5
            sprite = SCHRAEG if f < STEIL_AB else STEIL
            ecke = an_spitze(sprite, (round(x), round(y)))
            figur(bild, ecke[0], ecke[1], sprite, bis_y=TAUCH_Y)
        elif f < AUF:                                                # unter Wasser: zwei Luftblasen
            if f in (82, 83, 87):
                bild.setze(LOCH_X + (1 if f < 85 else -1), 13 if f != 82 else 14, RING)
        elif f < OBEN + 4:                                           # schießt mit dem Fisch heraus
            y = TAUCH_Y - (f - AUF) * 1.2
            ecke = an_spitze(STEIGT, (LOCH_X, round(y)))
            figur(bild, ecke[0], ecke[1], STEIGT, bis_y=TAUCH_Y)
            if y < TAUCH_Y:                                          # Fisch quer im Schnabel
                fisch(bild, (LOCH_X - 3, round(y)), True)
        elif f < LANDET:                                             # fliegt im Bogen zurück
            t = (f - OBEN - 4) / (LANDET - OBEN - 4)
            x, y = bahn(t, (LOCH_X - 6, 3), spitze_links, 1.5)
            sprite = FLUG_OBEN if (f // 2) % 2 else FLUG_UNTEN
            ecke = an_spitze(sprite, (round(x), round(y)), rechts=False)
            spitze = figur(bild, ecke[0], ecke[1], sprite, rechts=False)
            fisch(bild, spitze, False)
        elif f < DREHT[0]:                                           # auf dem Zweig, Blick nach links
            schlag = any(s <= f < s + 3 for s in SCHLAEGE)
            if SCHLUCK_AB <= f < SCHLUCK_BIS:
                laenge = 5 - (f - SCHLUCK_AB) * 6 // (SCHLUCK_BIS - SCHLUCK_AB)
                sprite = RECKT if (f // 3) % 2 else SITZT
            else:
                laenge = 5 if f < SCHLUCK_AB else 0
                wippt = laenge == 0 and any(a <= f < b for a, b in WIPPEN)
                sprite = SCHLAEGT if schlag else (WIPPT if wippt else SITZT)
            spitze = figur(bild, PLATZ_X, 0, sprite, rechts=False)
            if laenge > 0:
                fisch(bild, spitze, False, laenge)
        else:                                                        # hüpft herum
            t = f - DREHT[0]
            figur(bild, PLATZ_X, -1 if 1 <= t < 5 else 0, SITZT, rechts=t >= 3)

        # Spritzer und Ringe am Loch
        for start in (EIN, AUF):
            t = f - start
            if 0 <= t < 8:
                spritzer(bild, t)
        for start in (EIN, AUF):
            t = f - start
            if 2 <= t < 14:
                ringe(bild, min(2, (t - 2) // 4))
        # Krümel vom Zweig: beim Landen und bei jedem Schlag
        kruemel(bild, f, SPRUNG, PLATZ_X + 4)
        kruemel(bild, f, LANDET, PLATZ_X - 1)
        for s in SCHLAEGE:
            kruemel(bild, f, s, PLATZ_X - 2 + (s // 8) % 3)
        liste.append(bild)
    return liste
