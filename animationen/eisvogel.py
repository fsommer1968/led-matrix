"""Eisvogel am Eisloch: Nacht am zugefrorenen Bach, im Schnitt gezeichnet – oben das Eis, darunter
das dunkle Wasser. Links sitzt der Eisvogel (türkis, orange Brust, weißer Halsfleck, langer
Schnabel) auf einem verschneiten Ast. Unter dem Eis schwimmt ein silberner Fisch von rechts am
Eisloch vorbei, kehrt um und bleibt unter dem Loch stehen. Der Vogel späht hinunter, duckt sich,
fliegt über das Loch, rüttelt dort und stößt senkrecht hinein – Wasser spritzt, Ringe laufen,
Blasen steigen. Dann taucht er mit dem Fisch im Schnabel wieder auf, fliegt tropfend zum Ast
zurück, schlägt den Fisch dreimal auf den Ast und schluckt ihn. Satt dreht er sich wieder zum
Loch, während der nächste Fisch schon heranschwimmt – die Runde schließt ohne Sprung, 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Ufer, Eis und Wasser als waagerechte Streifen
(gleiche Nachbarspalten), zwei Fichten, zwei Sterne, kein Schneefall. Der Ast ist sehr dunkel
(Braun leuchtet auf den LEDs sonst orange) und trägt Schnee, damit er sich vom Himmel abhebt;
Eis und Ufer sind gedämpft, damit Vogel und Fisch die Farbe tragen.
"""
from basis import B, H, HELLBRAUN, NACHTBLAU, Bild, dimmen, mischen

NAME = "eisvogel"
TITEL = "Eisvogel am Eisloch"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
STERN = (255, 240, 200)
STERNE = [(25, 1, 0, 51), (36, 5, 30, 85)]      # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 170)
UFER = (38, 48, 92)                             # fernes Ufer, gedämpft
FICHTE = (0, 62, 30)
UFER_SCHNEE = (120, 130, 175)
SCHNEE = (190, 200, 235)                        # Schnee auf dem Ast, Eisbrocken am Loch
EIS_OBEN = (125, 145, 200)
EIS = (62, 84, 140)
WASSER = (0, 24, 80)
OFFEN = (0, 60, 150)                            # offenes Wasser im Loch
WELLE = (110, 165, 240)
TROPFEN = (170, 215, 255)

VOGEL = {"k": (0, 200, 255), "f": (0, 70, 235), "o": (255, 90, 0), "w": (240, 240, 255),
         "s": (140, 140, 160), "a": (0, 0, 0), "r": (255, 30, 0), "t": (0, 70, 235)}
FISCH = {"f": (205, 218, 250), "t": (110, 135, 215), "a": (0, 0, 0)}

# ── Aufbau ─────────────────────────────────────────────────────────
UFER_Y, EIS_Y, WASSER_Y = 9, 10, 12             # Ufer Zeile 9, Eis 10–11, Wasser 12–15
LOCH = (38, 46)                                 # Spalten des Eislochs
LOCH_X = 42
AST_Y, AST_BIS = 8, 18                          # Holz in Zeile 8, Schnee darüber
SITZ_R, SITZ_L = 8, 5                           # linke Kante des Sitzbilds, Blick rechts / links

# ── Vogel ──────────────────────────────────────────────────────────
# sitzend, Blick nach rechts: k Kopf/Rücken, f Flügel, o Brust, w Halsfleck/Kehle, s Schnabel
SITZT = ["..kkk....", ".kkkak...", ".kwoossss", ".fkoow...", "ffkooo...", "fffoo....", "t..r....."]
NICKT = [".........", "..kkk....", ".kkkak...", ".kwoossss", "ffkooow..", "fffoo....", "t..r....."]
SPAEHT = ["..kkk....", ".kkkak...", ".kwoos...", ".fkoowss.", "ffkooo..s", "fffoo....", "t..r....."]
SATT = ["..kkk....", ".kkkak...", ".kwoossss", ".fkoooo..", "ffkoooo..", "fffooo...", "t..r....."]
# fliegend, Blick nach rechts: Flügel oben / unten
FLUG = [["...ff........", "..fff..kkk...", "tkkfffkkkak..", ".ooooowoossss", ".............", "............."],
        [".............", ".......kkk...", "tkkkkkkkkak..", ".offfowoossss", "..fff........", "...ff........"]]
# rüttelnd über dem Loch: Schnabel zeigt hinunter
RUETTELT = [["...ff........", "..fff..kkk...", "tkkfffkkkak..", ".ooooowoos...", "..........s..", "...........s."],
            [".............", ".......kkk...", "tkkkkkkkkak..", ".offfowoos...", "..fff.....s..", "...ff......s."]]
# Sturz senkrecht, Schnabel voran
STURZ = ["..f..", ".fff.", ".kfoo", ".kfoo", ".kwo.", ".kak.", "..s..", "..s..", "..s.."]

# ── Fisch ──────────────────────────────────────────────────────────
SCHWIMMT = [[".fff..t", "fafffft", ".fff..t"], [".fff...", "faffftt", ".fff..t"]]     # Blick nach links
HAENGT = [[".f.", "fff", "fff", ".f.", "tt."], [".f.", "fff", "fff", ".f.", ".tt"],
          [".f.", "fff", "fff", ".f.", "t.t"]]                                        # quer im Schnabel
LAENGS = ["t.ff.", "tffff", "t.ff."]            # Kopf voran in den Schnabel

# ── Ablauf ─────────────────────────────────────────────────────────
RUNDE = 255
T_SPAEHT, T_DUCKT, T_AB = 12, 26, 30            # hinunterspähen, ducken, abfliegen
T_VORBEI = (214, 232)                           # späht dem Fisch nach, der zuerst vorbeischwimmt
T_RUETTELT, T_STURZ = 46, 58                    # über dem Loch rütteln, hinabstoßen
T_EIN, T_FANG = 60, 61                          # Schnabel trifft das Wasser, den Fisch
T_RAUS, T_HEIM, T_LANDET = 80, 86, 106          # auftauchen, heimfliegen, landen
SCHLAEGE = (118, 128, 138)                      # Fisch auf den Ast schlagen
T_SCHLUCKT, T_SATT, T_RUHT, T_DREHT = 152, 164, 176, 196
T_FISCH = 176                                   # der nächste Fisch schwimmt ins Bild
NICKEN_R = (4, 5, 6, 204, 205, 206, 242, 243, 244)
NICKEN_L = (184, 185, 186, 194, 195)


def punkt(bild, x, y, farbe, trueb=0.3):
    """Punkt einer Figur: Das Eis verdeckt sie, unter Wasser ist sie blau getönt."""
    x, y = int(round(x)), int(round(y))
    if y >= EIS_Y:
        if y < WASSER_Y and not LOCH[0] <= x <= LOCH[1]:
            return
        farbe = mischen(farbe, WASSER, trueb)
    bild.setze(x, y, farbe)


def figur(bild, x0, y0, zeilen, farben, links=False, trueb=0.3):
    """Zeichnet ein Sprite; links=True spiegelt es."""
    breite = len(zeilen[0])
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                punkt(bild, x0 + (breite - 1 - dx if links else dx), y0 + dy, farben[c], trueb)


def fisch_im_wasser(bild, f):
    """Der Fisch unter dem Eis: schwimmt von rechts am Loch vorbei, kehrt um, bleibt unter dem
    Loch stehen und wird vom Schnabel hinabgestoßen."""
    s = (f - T_FISCH) % RUNDE
    y, flosse, nach_links = WASSER_Y, (f // 3) % 2, s < 76
    if s < 72:
        x = 64 - s // 2
    elif s < 80:
        x = 28                                                       # hält an und wendet
    elif s < 102:
        x = 28 + (s - 80) // 2
    elif f <= T_FANG + 1:
        x, flosse = 39, (f // 6) % 2
        y += 2 * max(0, f - T_FANG)
    else:
        return
    figur(bild, x, y, SCHWIMMT[flosse], FISCH, links=not nach_links, trueb=0.15)


def fichte(bild, x, hoehe):
    for k in range(hoehe):
        bild.rechteck(x - k // 2, UFER_Y - 1 - hoehe + k, 2 * (k // 2) + 1, 1, FICHTE)
    bild.setze(x, UFER_Y - 1 - hoehe, UFER_SCHNEE)                   # Schnee auf der Spitze


def hintergrund(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(56, 0, 2, 4, MOND)                                 # Mond zwischen den Fichten
    bild.rechteck(55, 1, 4, 2, MOND)
    bild.rechteck(0, UFER_Y, B, 1, UFER)                             # fernes Ufer
    bild.rechteck(50, UFER_Y - 1, B - 50, 1, UFER)
    fichte(bild, 52, 6)                                              # zwei gleiche Fichten
    fichte(bild, 61, 6)
    bild.rechteck(0, EIS_Y, B, 1, EIS_OBEN)                          # Eisdecke
    bild.rechteck(0, EIS_Y + 1, B, 1, EIS)
    bild.rechteck(0, WASSER_Y, B, H - WASSER_Y, WASSER)
    bild.rechteck(LOCH[0], EIS_Y, LOCH[1] - LOCH[0] + 1, 2, OFFEN)   # Eisloch
    bild.setze(LOCH[0] - 1, UFER_Y, SCHNEE)                          # Eisbrocken am Rand
    bild.setze(LOCH[1] + 1, UFER_Y, SCHNEE)
    bild.rechteck(0, AST_Y, AST_BIS, 1, HELLBRAUN)                   # Ast mit Schnee
    bild.rechteck(0, AST_Y + 1, 4, 1, HELLBRAUN)
    bild.rechteck(0, AST_Y - 1, AST_BIS, 1, SCHNEE)
    bild.setze(AST_BIS, AST_Y - 1, HELLBRAUN)                        # Zweigspitze
    bild.setze(AST_BIS + 1, AST_Y - 2, HELLBRAUN)


def spritzer(bild, t):
    """Tropfen aus dem Loch, t Bilder nach dem Eintauchen oder Auftauchen."""
    for vx, vy in ((-1.1, 1.6), (-0.4, 2.2), (0.5, 2.0), (1.2, 1.5)):
        y = EIS_Y - 1 - vy * t + 0.3 * t * t
        if 0 < t and y < EIS_Y:
            bild.setze(LOCH_X + vx * t, y, TROPFEN)


def ringe(bild, t):
    if 0 <= t < 20:
        r = 1 + (t // 2) % 4
        bild.setze(LOCH_X - r, EIS_Y, WELLE)
        bild.setze(LOCH_X + r, EIS_Y, WELLE)


def x_heim(f):
    """Linke Kante des Flugbilds auf dem Heimweg (Blick nach links)."""
    if f < T_HEIM:
        return 39 - (f - T_RAUS)
    return 33 - round((f - T_HEIM) * 29 / (T_LANDET - 1 - T_HEIM))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)

        fisch_im_wasser(bild, f)

        # Blasen, solange der Vogel unter Wasser ist
        for x, t0 in ((41, 66), (43, 70)):
            if t0 <= f < T_RAUS and (f - t0) // 2 <= 4:
                punkt(bild, x, 14 - (f - t0) // 2, WELLE)

        if f < T_AB or f >= T_DREHT:                                 # sitzt, Blick zum Loch
            if T_SPAEHT <= f < T_DUCKT or T_VORBEI[0] <= f < T_VORBEI[1]:
                zeilen = SPAEHT
            elif T_DUCKT <= f < T_AB or f in NICKEN_R or T_DREHT <= f < T_DREHT + 2:
                zeilen = NICKT
            else:
                zeilen = SITZT
            figur(bild, SITZ_R, 0, zeilen, VOGEL)
        elif f < T_RUETTELT:                                         # fliegt zum Loch
            figur(bild, 6 + (f - T_AB) * 30 // (T_RUETTELT - T_AB), 0, FLUG[(f // 2) % 2], VOGEL)
        elif f < T_STURZ:                                            # rüttelt über dem Loch
            figur(bild, 36, 0, RUETTELT[(f // 2) % 2], VOGEL)
        elif f < T_STURZ + 9:                                        # stößt hinab
            figur(bild, LOCH_X - 2, -2 + 2 * (f - T_STURZ), STURZ, VOGEL)
        elif f < T_RAUS:
            pass                                                     # unter Wasser
        elif f < T_LANDET:                                           # taucht auf, fliegt heim
            x0 = x_heim(f)
            y0 = max(0, 9 - 3 * (f - T_RAUS) // 2)
            figur(bild, x0, y0, FLUG[(f // 2) % 2], VOGEL, links=True)
            figur(bild, x0 - 1, y0 + 1, HAENGT[(f // 3) % 2], FISCH)
        elif f < T_SCHLUCKT:                                         # sitzt mit Fisch, schlägt ihn auf den Ast
            schlag = any(s0 <= f < s0 + 3 for s0 in SCHLAEGE)
            figur(bild, SITZ_L, 0, SPAEHT if schlag else SITZT, VOGEL, links=True)
            zappelt = (f // 3) % 2 if f < SCHLAEGE[-1] else 2
            figur(bild, SITZ_L - 1, 2 if schlag else 0, HAENGT[zappelt], FISCH)
            for s0 in SCHLAEGE:                                      # Schnee stäubt vom Ast
                if f == s0 + 1:
                    bild.setze(3, 6, SCHNEE)
                    bild.setze(7, 6, SCHNEE)
                elif f == s0 + 2:
                    bild.setze(2, 5, SCHNEE)
                    bild.setze(7, 5, SCHNEE)
        elif f < T_SATT:                                             # schluckt den Fisch Kopf voran
            figur(bild, SITZ_L, 0, SITZT, VOGEL, links=True)
            n = 5 if f < T_SCHLUCKT + 4 else 4 - (f - T_SCHLUCKT - 4) // 2
            for dy, zeile in enumerate(LAENGS):
                for c in range(n):
                    if zeile[c] != ".":
                        bild.setze(SITZ_L - n + c, 1 + dy, FISCH[zeile[c]])
        else:                                                        # satt, dreht sich dann um
            zeilen = SATT if f < T_RUHT else (NICKT if f in NICKEN_L else SITZT)
            figur(bild, SITZ_L, 0, zeilen, VOGEL, links=True)

        # Wasser am Loch: Spritzer, Ringe, Tropfen vom Fisch auf dem Heimweg
        spritzer(bild, f - T_EIN)
        spritzer(bild, f - T_RAUS)
        ringe(bild, f - T_EIN)
        ringe(bild, f - T_RAUS)
        for t0 in (89, 95, 101):
            if 0 <= f - t0 < 4:
                bild.setze(x_heim(t0), 6 + f - t0, TROPFEN)
        liste.append(bild)
    return liste
