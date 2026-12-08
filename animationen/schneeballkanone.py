"""Schneeballkanone: Zwei Kinder richten ihre Kanone auf (das Rohr hochstemmen, festhämmern), formen
einen Schneeball, laden ihn, zünden die Lunte und ducken sich. Es knallt, der Ball fliegt im hohen
Bogen hinüber und schlägt dem Schneemann den Hut vom Kopf; der Hut trudelt davon in den Schnee.
Jubel – dann sackt das Rohr wieder nach vorn, ein Kind holt den Hut und setzt ihn dem Schneemann
wieder auf. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: Jede Spalte, die anders aussieht als ihre Nachbarin, kostet Speicher. Darum ein
leerer Nachthimmel und ein ebener Schneestreifen, der Schneemann spiegelgleich und ohne Arme und
Knöpfe, das Rad mit drei gleichen Spalten in der Mitte, kein Schneeballhaufen (der Ball wird aus dem
Schnee geformt). Die Farbe tragen die Kinder (zehn Pixel hoch), das messinggelbe Rohr mit rotem Rad
und der rote Hut.
"""
from basis import B, GELB, GOLD, HAUT, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "schneeballkanone"
TITEL = "Die Schneeballkanone"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Schnees (Zeile 14)
HANG = (78, 90, 140)                           # darunter gedämpft
SCHNEEMANN = (235, 240, 255)
SCHAL = (0, 170, 0)
KOHLE = (15, 15, 35)
MOEHRE = (255, 90, 0)
STIEL = (150, 130, 90)
EISEN = (150, 150, 175)
ROHR_HELL, ROHR, ROHR_DUNKEL = (255, 205, 0), GOLD, (200, 80, 0)
RAD_LUECKE = (60, 0, 0)
AUGE = (50, 25, 10)

# Kinder: Mütze, Schal, Jacke, Hose
FARBEN_1 = {"p": WEISS, "m": (0, 255, 170), "s": ROT, "j": (0, 80, 255), "b": (0, 30, 130),
            "h": HAUT, "a": AUGE, "g": EISEN, "t": STIEL}
FARBEN_2 = {"p": WEISS, "m": PINK, "s": GELB, "j": (0, 190, 70), "b": (100, 0, 160),
            "h": HAUT, "a": AUGE}

# Kind, Blick nach rechts; Spalte 0 ist die Rückseite, der Rumpf liegt in den Spalten 1 bis 3.
KOPF = ["..p..", ".mmm.", ".mmm.", ".hha.", ".hhh."]
STEHT = KOPF + ["jsssj", "jjjjj", ".jjj.", ".b.b.", ".b.b."]
SCHRITT = KOPF + ["jsssj", "jjjjj", ".jjj.", ".b.b.", "b...b"]
SCHRITT2 = KOPF + ["jsssj", "jjjjj", ".jjj.", "..bb.", "..b.."]
JUBEL = ["..p..", ".mmm.", "jmmmj", "jhhaj", "jhhhj", ".sss.", ".jjj.", ".jjj.", ".b.b.", ".b.b."]
HUT_HOCH = ["..p..", "jmmmj", "jmmmj", "jhhaj", "jhhhj", ".sss.", ".jjj.", ".jjj.", ".b.b.", ".b.b."]
VOR = KOPF + [".sssjj", ".jjj..", ".jjj..", ".b.b..", ".b.b.."]            # Arme nach vorn
VOR_HOCH = ["..p....", ".mmm...", ".mmm..j", ".hha.j.", ".hhhj..", ".sss...", ".jjj...", ".jjj...",
            ".b.b...", ".b.b..."]                                          # Arme schräg nach oben
HOCKT = KOPF + [".sssj.", ".jjj.j", ".bbb.."]                              # greift zum Boden
DUCKT = ["..p..", ".mmm.", ".mmm.", "jhhaj", "jhhhj", ".sss.", ".jjj.", ".bbb."]   # hält sich die Ohren zu
# Kind 1 mit Hammer (g Kopf, t Stiel): hängend, ausgeholt, zugeschlagen
HAMMER_HAENGT = KOPF + ["jsssj..", "jjjjj..", ".jjj.t.", ".b.b.gg", ".b.b.gg"]
HAMMER_OBEN = ["..p.ggg", ".mmmggg", ".mmm.t.", ".hha.t.", ".hhhj..", "jsssj..", "jjjj...", ".jjj...",
               ".b.b...", ".b.b..."]
HAMMER_UNTEN = ["..p......", ".mmm.....", ".mmm...gg", ".hha..tgg", ".hhh.j.gg", "jsssj....", "jjjj.....",
                ".jjj.....", ".b.b.....", ".b.b....."]

HUT = [[".rrr.", ".yyy.", "rrrrr"], ["r..", "ryr", "ryr", "ryr", "r.."],          # aufrecht, gekippt,
       ["rrrrr", ".yyy.", ".rrr."], ["..r", "ryr", "ryr", "ryr", "..r"]]          # kopfüber, gekippt
HUT_FARBEN = {"r": ROT, "y": GELB}
RAD = [".rrr.", "rlllr", "rnnnr", "rlllr", ".rrr."]          # drei gleiche Spalten in der Mitte
RAD_FARBEN = {"r": ROT, "l": RAD_LUECKE, "n": GOLD}
BLITZ = ["y.y.y", ".www.", "ywwwy", ".www.", "y.y.y"]

X1 = 5                                         # Kind 1 steht links hinter der Kanone
X2 = 32                                        # Kind 2 rechts davor
RAD_X = 18                                     # Radmitte
MANN_X = 49                                    # Mitte des Schneemanns
HUT_AUF = (MANN_X - 2, 2)                      # Hut auf dem Kopf (linke obere Ecke)
HUT_LIEGT = (58, 11)                           # … und im Schnee

# Ablauf (Bildnummern)
GEHT_HIN, HOCKT_AB, FLACH, HOCH = 6, 16, 22, 28            # Kind 2 stemmt das Rohr hoch
HAEMMERN, HAMMER_ABLEGEN, LOSLASSEN = 30, 58, 57           # Kind 1 schlägt dreimal zu
ZUM_SCHNEE, BALL_NEHMEN, BALL_DA, ZUR_KANONE = 60, 70, 76, 80
BALL_HOCH, BALL_REIN, ZURUECK = 84, 88, 98                 # laden und zurücktreten
ZUENDEN, LUNTE, DUCKEN = 94, 96, 100
SCHUSS, FLUG = 110, 24                                     # Ball fliegt FLUG Bilder
TREFFER = SCHUSS + FLUG                                    # 134
HUTFLUG = 22
JUBEL_ENDE = 162
SACKT, GEKIPPT = 162, 166                                  # das Rohr sackt wieder nach vorn
HOLT_HUT, BEIM_HUT, HUT_GENOMMEN, HUT_SETZEN, HUT_SITZT = 170, 191, 197, 201, 204
HEIMWEG, DAHEIM = 211, 230
HAMMER_HOLEN, HAMMER_HAT = 240, 246

FLUG_VON, FLUG_BIS, FLUG_OBEN = (26, 5), (47, 3), 1        # Mitte des Balls: Mündung, Hut, Scheitel


def bogen(von, bis, oben, s):
    """Punkt auf der Wurfparabel von `von` nach `bis` mit Scheitelhöhe `oben`, s von 0 bis 1."""
    r = ((bis[1] - oben) / (von[1] - oben)) ** 0.5
    sa = 1 / (1 + r)                                                  # hier liegt der Scheitel
    return von[0] + (bis[0] - von[0]) * s, oben + (von[1] - oben) * ((s - sa) / sa) ** 2


def kind(bild, xk, zeilen, farben, links=False, dy=0):
    """Kind mit den Füßen auf Zeile 13; xk ist die Rückenspalte beim Blick nach rechts, beim Blick
    nach links wird um die Rumpfmitte gespiegelt (der Rumpf bleibt in denselben Spalten)."""
    y0 = 14 - len(zeilen) + dy
    for r, zeile in enumerate(zeilen):
        for c, z in enumerate(zeile):
            if z != ".":
                bild.setze(xk + 4 - c if links else xk + c, y0 + r, farben[z])


def ball(bild, cx, cy):
    cx, cy = round(cx), round(cy)
    bild.rechteck(cx - 1, cy - 1, 3, 3, WEISS)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        bild.setze(cx + dx, cy + dy, KANTE if (dx, dy) != (-1, -1) else WEISS)


def hut(bild, cx, cy, lage=0):
    """Hut um die Mitte (cx, cy); lage 0 aufrecht, 1–3 weitergedreht."""
    zeilen = HUT[lage % 4]
    bild.figur(round(cx) - len(zeilen[0]) // 2, round(cy) - len(zeilen) // 2, zeilen, HUT_FARBEN)


def rohr(bild, stand, dx):
    """Rohr in drei Lagen: 0 nach vorn gekippt (Mündung im Schnee), 1 waagerecht, 2 gerichtet."""
    x = RAD_X + dx
    if stand == 2:
        teile = [(x - 5 + 2 * i, 2, 9 - i) for i in range(6)]          # (erste Spalte, Breite, obere Zeile)
        ring = (x + 6, 3)
        teile[-1] = (x + 5, 1, 4)
    elif stand == 1:
        teile = [(x - 5, 12, 7)]
        ring = (x + 7, 6)
    else:
        teile = [(x - 4, 3, 6), (x - 1, 3, 7), (x + 2, 3, 8), (x + 5, 2, 9)]
        ring = (x + 7, 8)
    for x0, breite, oben in teile:
        bild.rechteck(x0, oben, breite, 1, ROHR_HELL)
        bild.rechteck(x0, oben + 1, breite, 2, ROHR)
        bild.rechteck(x0, oben + 3, breite, 1, ROHR_DUNKEL)
    bild.rechteck(ring[0], ring[1], 1, min(6, 14 - ring[1]), ROT)     # Wulst an der Mündung


def schneemann(bild, hut_auf, kopf=0):
    """Spiegelgleich gebaut (gleiche Spalten links und rechts kosten kaum Speicher), nur die Möhre
    zeigt zur Kanone; `kopf` schiebt den Kopf zur Seite (er wackelt beim Treffer)."""
    x = MANN_X
    bild.rechteck(x - 2, 8, 5, 1, SCHAL)
    bild.rechteck(x - 2, 9, 5, 5, SCHNEEMANN)                         # Bauch
    bild.rechteck(x - 3, 10, 7, 3, SCHNEEMANN)
    x += kopf
    bild.rechteck(x - 1, 5, 3, 1, SCHNEEMANN)                         # Kopf
    bild.rechteck(x - 2, 6, 5, 2, SCHNEEMANN)
    bild.setze(x - 1, 6, KOHLE)
    bild.setze(x + 1, 6, KOHLE)
    bild.rechteck(x - 4, 7, 2, 1, MOEHRE)
    if hut_auf:
        bild.figur(HUT_AUF[0], HUT_AUF[1], HUT[0], HUT_FARBEN)


def eins(f):
    """Kind 1 (links, der Kanonier): Figur und Sprung."""
    if f < HAEMMERN or HAEMMERN + 24 <= f < HAMMER_ABLEGEN or f >= HAMMER_HAT:
        return HAMMER_HAENGT, 0
    if f < HAEMMERN + 24:
        return (HAMMER_OBEN if (f - HAEMMERN) % 8 < 5 else HAMMER_UNTEN), 0
    if ZUENDEN <= f < DUCKEN:
        return VOR, 0
    if DUCKEN <= f < SCHUSS + 6:
        return DUCKT, 0
    if TREFFER <= f < JUBEL_ENDE:
        return JUBEL, -((f - TREFFER) // 3 % 2)
    if GEKIPPT <= f < GEKIPPT + 12:                                   # schlägt die Hände über dem Kopf zusammen
        return JUBEL, 0
    if HAMMER_HOLEN <= f < HAMMER_HAT:
        return HOCKT, 0
    return STEHT, 0


def zwei(f):
    """Kind 2 (der Lader): Figur, Rückenspalte, Blick nach links, Sprung."""
    gang = SCHRITT if (f // 2) % 2 else SCHRITT2
    if f < GEHT_HIN:
        return STEHT, X2, True, 0
    if f < HOCKT_AB:                                                  # zur Mündung
        return gang, X2 - (f - GEHT_HIN + 1) // 2, True, 0
    if f < FLACH:
        return HOCKT, X2 - 5, True, 0
    if f < HOCH:
        return VOR, X2 - 5, True, 0
    if f < LOSLASSEN:                                                 # hält das Rohr, Kind 1 hämmert
        return VOR_HOCH, X2 - 5, True, 0
    if f < ZUM_SCHNEE:
        return STEHT, X2 - 5, True, 0
    if f < BALL_NEHMEN:                                               # ein paar Schritte zurück …
        return gang, X2 - 5 + (f - ZUM_SCHNEE + 1) // 2, False, 0
    if f < BALL_DA:                                                   # … und formt einen Schneeball
        return HOCKT, X2, False, 0
    if f < ZUR_KANONE:
        return VOR, X2, True, 0
    if f < BALL_HOCH:                                                 # trägt den Ball zur Mündung
        return VOR, X2 - (f - ZUR_KANONE + 2) // 2, True, 0
    if f < BALL_REIN:
        return VOR_HOCH, X2 - 2, True, 0
    if f < BALL_REIN + 6:                                             # schiebt ihn ins Rohr
        return VOR_HOCH, X2 - 2 - (f - BALL_REIN) // 2, True, 0
    if f < ZURUECK:
        return STEHT, X2 - 4, True, 0
    if f < ZURUECK + 8:                                               # tritt zurück
        return gang, X2 - 4 + (f - ZURUECK + 1) // 2, False, 0
    if f < SCHUSS + 12:                                               # duckt sich, bis der Ball vorbei ist
        return DUCKT, X2, True, 0
    if f < TREFFER:
        return STEHT, X2, False, 0
    if f < JUBEL_ENDE:
        return JUBEL, X2, False, -((f - TREFFER + 3) // 3 % 2)
    if f < HOLT_HUT:
        return STEHT, X2, True, 0
    if f < BEIM_HUT:                                                  # läuft zum Hut
        return (SCHRITT if f % 4 < 2 else SCHRITT2), X2 + f - HOLT_HUT + 1, False, 0
    if f < HUT_GENOMMEN:
        return HOCKT, X2 + 21, False, 0
    if f < HUT_SETZEN:                                                # trägt ihn über dem Kopf zum Schneemann
        return HUT_HOCH, X2 + 21 - (f - HUT_GENOMMEN + 1) // 2, True, 0
    if f < HUT_SITZT + 2:                                             # reckt sich und setzt ihn auf
        return HUT_HOCH, X2 + 19, True, -1
    if f < HEIMWEG:
        return STEHT, X2 + 19, True, 0
    if f < DAHEIM:                                                    # läuft zurück
        return (SCHRITT if f % 4 < 2 else SCHRITT2), X2 + 19 - (f - HEIMWEG + 1), True, 0
    return STEHT, X2, True, 0


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, HANG)

        hut_auf = f < TREFFER or f >= HUT_SITZT
        schneemann(bild, hut_auf, {0: 1, 1: 1, 2: 1, 5: -1, 6: -1}.get(f - TREFFER, 0))
        if TREFFER + HUTFLUG <= f < HUT_GENOMMEN:                     # Hut liegt im Schnee
            bild.figur(HUT_LIEGT[0], HUT_LIEGT[1], HUT[0], HUT_FARBEN)

        # Kanone: Lafette, Rohr, Rad; beim Schuss stößt sie zurück
        rueck = {0: -1, 1: -2, 2: -2, 3: -1, 4: -1}.get(f - SCHUSS, 0)
        stand = 0 if f < FLACH or f >= GEKIPPT else 1 if f < HOCH or f >= SACKT else 2
        if HAMMER_ABLEGEN <= f < HAMMER_HAT:                          # Hammer liegt vor Kind 1
            bild.rechteck(X1 + 5, 12, 2, 2, EISEN)
            bild.setze(X1 + 7, 13, STIEL)
        figur2, x2, links2, dy2 = zwei(f)
        if BALL_REIN <= f < BALL_REIN + 6:                            # Ball verschwindet hinter der Mündung
            ball(bild, x2 - 4, 5)
        rohr(bild, stand, rueck)
        bild.figur(RAD_X + rueck - 2, 9, RAD, RAD_FARBEN)
        if GEKIPPT <= f < GEKIPPT + 4:                                # Schnee stiebt, wo die Mündung aufschlägt
            for sx, sy in ((26, 12), (27, 11 - (f - GEKIPPT) // 2), (28, 12)):
                bild.setze(sx, sy, KANTE)

        # Kinder
        figur1, dy1 = eins(f)
        kind(bild, X1, figur1, FARBEN_1, False, dy1)
        if HAEMMERN <= f < HAEMMERN + 24 and (f - HAEMMERN) % 8 == 5:  # Funke beim Schlag
            bild.setze(X1 + 9, 7, GELB)
            bild.setze(X1 + 10, 6, GELB)
        if LUNTE <= f < SCHUSS:                                       # Lunte sprüht am Rohrende
            bild.setze(13, 8, WEISS if f % 2 else GELB)
            bild.setze(12 + f % 3, 7, GELB if f % 2 else MOEHRE)
        kind(bild, x2, figur2, FARBEN_2, links2, dy2)
        if BALL_DA <= f < BALL_HOCH:                                  # Ball in den Händen
            ball(bild, x2 - 3, 9)
        elif BALL_HOCH <= f < BALL_REIN:
            ball(bild, x2 - 4, 5)

        # Schuss: Blitz, Qualm, Ball im Bogen mit Schweif
        t = f - SCHUSS
        if 0 <= t < 3:
            bild.figur(25 + rueck, 3, BLITZ, {"y": GELB, "w": WEISS})
        elif 3 <= t < 11:
            for k in range(3):
                bild.setze(26 + k * 2 + (t - 3) // 3, 6 - k - (t - 3) // 2, dimmen(KANTE, 0.8 if t < 7 else 0.45))
        if 1 <= t < FLUG:
            for k, hell in ((6, 0.3), (4, 0.45), (2, 0.7)):
                if t - k >= 1:
                    sx, sy = bogen(FLUG_VON, FLUG_BIS, FLUG_OBEN, (t - k) / FLUG)
                    bild.setze(sx, sy, dimmen(KANTE, hell))
            ball(bild, *bogen(FLUG_VON, FLUG_BIS, FLUG_OBEN, t / FLUG))

        # Treffer: Schnee spritzt, der Hut trudelt nach rechts in den Schnee
        u = f - TREFFER
        if 0 <= u < 6:
            for sx, sy in ((-1.2, -0.8), (-0.9, 0.5), (-0.2, -1.1), (0.6, -1.0), (-0.5, 1.0)):
                bild.setze(MANN_X - 1 + sx * (u + 1), 3 + sy * (u + 1) + 0.12 * u * u,
                           WEISS if u < 3 else dimmen(KANTE, 0.6))
        if 0 <= u < HUTFLUG:
            hx, hy = bogen((MANN_X, 3), (HUT_LIEGT[0] + 2, HUT_LIEGT[1] + 1), 1, u / HUTFLUG)
            hut(bild, hx, hy, u // 3 if u < HUTFLUG - 3 else 0)
        if HUT_GENOMMEN <= f < HUT_SITZT:
            if f < HUT_SETZEN:                                        # über dem Kopf des Kindes
                bild.figur(x2, 2, HUT[0], HUT_FARBEN)
            else:                                                     # hinüber auf den Schneemann
                bild.figur(x2 - 1 - (f - HUT_SETZEN), 2 + dy2, HUT[0], HUT_FARBEN)
        liste.append(bild)
    return liste
