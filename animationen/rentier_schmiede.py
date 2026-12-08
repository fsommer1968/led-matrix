"""Neue Hufeisen beim Weihnachtsmann: In der dunklen Schmiede glüht links die Esse, daneben steht der
Amboss, rechts geht die Tür in die Schneenacht. Der Wichtel-Schmied (rote Zipfelmütze, weißer Bart)
schlägt ein glühendes Hufeisen zurecht, während ein Rentier mit rotem Halsband und stumpfen grauen
Hufen hereintrabt. Es streckt ihm den Vorderhuf hin, der Wichtel setzt das Eisen auf und nagelt es
mit drei Schlägen fest (Funken), dann geht er hinter dem Rentier herum und beschlägt den Hinterhuf.
Die neuen Hufe glänzen silbern. Das Rentier probiert sie erst vorsichtig – Huf heben, absetzen,
klick – und dann steppt es: vorn im Wechsel, alle vier Hufe im schnellen Takt, aufgerichtet auf den
Hinterbeinen mit Schritten und Kicks hin und her, zwei Sprünge mit Drehung, zum Schluss eine
Verbeugung vor dem Wichtel, der im Takt klatscht und hüpft. Jeder Schritt klickt: Der Boden blitzt
unter dem Huf gelb auf. Dann dreht es sich im Sprung um und trabt klickend zur Tür hinaus; der
Wichtel winkt und legt das nächste glühende Eisen auf den Amboss. Die Runde geht ohne Sprung in sich
über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine fast schwarze Wand ohne Schmuck, Boden aus zwei
durchgehenden Zeilen, Esse (das Feuer in vier gleichen Spalten), Amboss und Tür aus gleichen
Nachbarspalten, der Wichtel drei Spalten breit. Die Farbe trägt die Handlung: Das Fell ist dunkel (Braun leuchtet auf den LEDs sonst orange)
und steht vor der schwarzen Wand, hell sind nur Brust, Geweih, Nase, Halsband und die neuen Hufe.

0–26     das Rentier trabt herein (alte Hufe), der Wichtel schlägt dreimal auf das glühende Eisen
26–42    der Wichtel nimmt das Eisen und bringt es zum Vorderhuf, den das Rentier hinstreckt
42–60    drei Schläge vorn, Huf absetzen (erster Klick)
62–78    der Wichtel geht hinter dem Rentier nach hinten, das Rentier besieht den neuen Huf
78–98    Hinterhuf: Eisen auf, drei Schläge, absetzen
100–118  der Wichtel geht an den Amboss zurück, das Rentier probiert dreimal vorsichtig
118–142  Steppen vorn im Wechsel; 142–166 alle vier Hufe im schnellen Takt, dabei nach rechts
166–198  aufgerichtet auf den Hinterbeinen: Schritte und Kicks, hin und her
198–214  zwei Sprünge mit Drehung; 214–226 Verbeugung, der Wichtel jubelt
226–252  im Sprung umdrehen und klickend zur Tür hinaus; 240–254 neues Eisen auf den Amboss
"""
from basis import B, GELB, GOLD, GRUEN, HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "rentier_schmiede"
TITEL = "Neue Hufeisen fürs Rentier"
MODELL = "Fable xhigh"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
BODEN_KANTE = (46, 50, 78)                     # Steinboden: helle Kante, darunter dunkel
BODEN = (22, 24, 42)
STEIN = (66, 66, 88)                           # Esse und Türrahmen
STEIN_DUNKEL = (40, 40, 58)
GLUT_GRUND = (70, 8, 0)
GLUT = (255, 50, 0)
FLAMME = (255, 140, 0)
AMBOSS_HELL = (150, 160, 200)
AMBOSS = (88, 98, 135)
NACHT = (0, 12, 70)                            # draußen vor der Tür
SCHNEE_DRAUSSEN = (150, 160, 200)
STERN = (255, 240, 200)

FELL = (70, 28, 0)                             # dunkel: Braun leuchtet auf den LEDs sonst orange
FELL_FERN = (46, 18, 0)                        # die beiden Beine der abgewandten Seite
HELL = (190, 170, 140)                         # Brust, Maul, Schwanz
GEWEIH = (160, 135, 100)
HUF_ALT = (50, 50, 62)
HUF_NEU = (200, 225, 255)
KLICK = (255, 230, 120)
KLICK_MATT = (150, 120, 40)

BART = (230, 230, 230)
AUGE = (50, 25, 10)
STIEFEL = (41, 27, 15)
STIEL = (66, 38, 9)
HAMMER = (170, 180, 210)
EISEN_HEISS = (255, 110, 0)
EISEN_SCHLAG = (255, 225, 90)
EISEN_ROT = (190, 40, 0)

# ── Zeiten ─────────────────────────────────────────────────────────
HEREIN = 26                                    # bis hierhin trabt das Rentier herein
VORN_HEBEN, VORN_EISEN, VORN_AB = 38, 42, 60
HINTEN_HEBEN, HINTEN_EISEN, HINTEN_AB = 78, 80, 98
PROBE = 100
STEP1, STEP2, AUFRICHTEN, HOCH, HOCH_ENDE, DREHEN = 118, 142, 166, 168, 196, 198
VERBEUGUNG, ABGANG, TRAB_RAUS = 214, 226, 230
NEUES_EISEN = 244
SCHLAEGE_AMBOSS = (3, 11, 19)
SCHLAEGE_VORN = (44, 50, 56)
SCHLAEGE_HINTEN = (82, 88, 94)
X_SCHMIED = 29                                 # hier steht das Rentier beim Beschlagen
X_TANZ = 35                                    # hier tanzt es
W_AMBOSS, W_VORN, W_HINTEN = 19, 26, 48        # Plätze des Wichtels

# ── Rentier (Blick nach links, 15 Spalten breit) ───────────────────
# Kopf mit Geweih: g Geweih, f Fell, w Auge, c Maul, n Nase
KOPF = [".g.g.g.", "..gg.g.", "..ffff.", ".fwfff.", "nccfff."]
BEIN_SPALTEN = (5, 7, 10, 13)                  # Vorderbein nah, fern, Hinterbein fern, nah
SPRUNG = (-1, -2, -2, -1)                      # Höhe in den vier Bildern eines Sprungs
AM_BODEN = "sazb"


def _bein(c, art, nah, vorn):
    """Fell- und Hufpunkte eines Beins an Spalte c (Zeilen 9–12 des Sprites).
    s steht, a/z Schritt vor/zurück, h angehoben, v nach vorn gestreckt, r nach hinten gestreckt,
    b weit nach vorn auf den Boden gestellt (Verbeugung)."""
    knick = -1 if vorn else 1
    if art == "s":
        fell, huf = [(c, 9), (c, 10), (c, 11)], (c, 12)
    elif art == "a":
        fell, huf = [(c, 9), (c, 10), (c - 1, 11)], (c - 1, 12)
    elif art == "z":
        fell, huf = [(c, 9), (c, 10), (c + 1, 11)], (c + 1, 12)
    elif art == "h":
        fell, huf = [(c, 9), (c + knick, 10)], (c + knick, 11)
    elif art == "v":
        fell, huf = [(c - 1, 9), (c - 2, 10)], (c - 3, 10)
    elif art == "r":
        fell, huf = [(c + 1, 9), (c + 2, 10)], (c + 4, 10)
    else:                                                            # b
        fell, huf = [(c, 9), (c - 1, 10), (c - 2, 11)], (c - 3, 12)
    hufe = [huf] + ([(huf[0] - 1, huf[1])] if nah else [])           # der nahe Huf ist zwei Pixel breit
    return fell, hufe


def rentier_punkte(z):
    """Punkte (x, y, farbe) des Rentiers am Schirm und die Orte der vier Hufe am Boden (sonst None)."""
    huf_farbe = [HUF_NEU if z["neu"][0] else HUF_ALT] * 2 + [HUF_NEU if z["neu"][1] else HUF_ALT] * 2
    p, hufe = [], [None] * 4
    kopf_farben = {"g": GEWEIH, "f": FELL, "w": WEISS, "c": HELL, "n": ROT}

    def kopf(kx, ky):
        for dy, zeile in enumerate(KOPF):
            for dx, c in enumerate(zeile):
                if c != ".":
                    p.append((kx + dx, ky + dy, kopf_farben[c]))

    if z["pose"] == "vier":
        oy = 1 + z["sprung"]
        teile = [_bein(BEIN_SPALTEN[i], z["beine"][i], i in (0, 3), i < 2) for i in range(4)]
        for i in (1, 2):                                             # ferne Beine zuerst
            p += [(x, y + oy, FELL_FERN) for x, y in teile[i][0]]
            p += [(x, y + oy, huf_farbe[i]) for x, y in teile[i][1]]
        for y, von, bis in ((5, 6, 13), (6, 5, 13), (7, 5, 13), (8, 4, 13)):
            p += [(x, y + oy, FELL) for x in range(von, bis + 1)]
        p += [(x, 4 + oy, FELL) for x in (3, 4, 5)]                  # Hals
        p += [(x, 5 + oy, ROT) for x in (3, 4, 5)]                   # Halsband mit Glöckchen
        p += [(3, 6 + oy, GOLD), (4, 6 + oy, HELL), (4, 7 + oy, HELL)]
        p.append((14, (5 if z["wedeln"] else 6) + oy, HELL))         # Schwanz
        for i in (0, 3):
            p += [(x, y + oy, FELL) for x, y in teile[i][0]]
            p += [(x, y + oy, huf_farbe[i]) for x, y in teile[i][1]]
        kopf(z["kopf"][0], z["kopf"][1] + oy)
        for i in range(4):
            if z["beine"][i] in AM_BODEN and z["sprung"] == 0:
                hufe[i] = teile[i][1][0]
                hufe[i] = (hufe[i][0], hufe[i][1] + oy)
    else:                                                            # aufgerichtet auf den Hinterbeinen
        ox = 7
        arm_nah, arm_fern, bein_fern, bein_nah = z["beine"]
        # ferner Arm und fernes Bein zuerst
        if arm_fern == "o":
            p += [(ox + 2, 6, FELL_FERN), (ox + 1, 6, FELL_FERN), (ox, 6, huf_farbe[1])]
        else:
            p += [(ox + 2, 7, FELL_FERN), (ox + 2, 8, FELL_FERN), (ox + 2, 9, huf_farbe[1])]
        if bein_fern == "s":
            p += [(ox + 6, 11, FELL_FERN), (ox + 6, 12, FELL_FERN), (ox + 6, 13, huf_farbe[2])]
            hufe[2] = (ox + 6, 13)
        else:
            p += [(ox + 6, 11, FELL_FERN), (ox + 6, 12, huf_farbe[2])]
        for y in range(6, 11):
            p += [(ox + x, y, FELL) for x in range(3, 7)]
        p += [(ox + x, 5, ROT) for x in (3, 4, 5)]
        p += [(ox + 3, 6, GOLD), (ox + 3, 7, HELL), (ox + 7, 9, HELL)]
        if arm_nah == "o":
            p += [(ox + 2, 6, FELL), (ox + 1, 6, FELL), (ox, 6, huf_farbe[0])]
        else:
            p += [(ox + 2, 7, FELL), (ox + 2, 8, FELL), (ox + 2, 9, huf_farbe[0])]
        if bein_nah == "s":
            p += [(ox + 4, 11, FELL), (ox + 4, 12, FELL), (ox + 4, 13, huf_farbe[3]), (ox + 3, 13, huf_farbe[3])]
            hufe[3] = (ox + 4, 13)
        elif bein_nah == "h":
            p += [(ox + 4, 11, FELL), (ox + 4, 12, huf_farbe[3]), (ox + 3, 12, huf_farbe[3])]
        else:                                                        # k: Kick nach vorn
            p += [(ox + 3, 11, FELL), (ox + 2, 11, FELL), (ox + 1, 11, huf_farbe[3]), (ox, 11, huf_farbe[3])]
        kopf(ox, 0)

    def schirm(dx):
        return z["x"] + (14 - dx if z["rechts"] else dx)

    return [(schirm(x), y, farbe) for x, y, farbe in p], [h and (schirm(h[0]), h[1]) for h in hufe]


def rentier_zustand(f):
    """Wo und wie das Rentier im Bild f steht."""
    z = {"sicht": True, "x": X_SCHMIED, "sprung": 0, "rechts": False, "pose": "vier", "beine": "ssss",
         "kopf": (0, 0), "wedeln": False, "neu": (VORN_EISEN <= f, HINTEN_EISEN <= f)}

    def sprung(start, rechts_danach):
        """Sprung mit Drehung in der Luft (vier Bilder ab start)."""
        z["sprung"] = SPRUNG[f - start]
        z["beine"] = "hhhh"
        z["rechts"] = rechts_danach if f - start >= 1 else not rechts_danach

    if f < HEREIN:                                                   # trabt herein
        z["x"] = 66 - round(f * (66 - X_SCHMIED) / HEREIN)
        z["beine"] = ("azaz", "zaza")[(f // 2) % 2]
    elif f < VORN_HEBEN:
        pass
    elif f < VORN_AB:                                                # streckt den Vorderhuf hin
        z["beine"] = "vsss"
    elif f < HINTEN_HEBEN:                                           # besieht den neuen Huf
        if 67 <= f < 72:
            z["beine"] = "hsss"
    elif f < HINTEN_AB:
        z["beine"] = "sssr"
    elif f < STEP1:                                                  # probiert vorsichtig
        k = f - PROBE
        if 2 <= k < 5 or 8 <= k < 11:
            z["beine"] = "hsss"
        elif 14 <= k < 17:
            z["beine"] = "sssh"
    elif f < STEP2:                                                  # vorn im Wechsel
        k = (f - STEP1) % 8
        z["beine"] = "hsss" if k < 2 else "shss" if 4 <= k < 6 else "ssss"
        z["wedeln"] = (f // 4) % 2 == 1
    elif f < AUFRICHTEN:                                             # alle vier, schneller Takt, nach rechts
        z["beine"] = ("hsss", "sssh", "shss", "sshs")[(f - STEP2) % 8 // 2]
        z["x"] = X_SCHMIED + (f - STEP2) // 4
        z["wedeln"] = (f // 4) % 2 == 1
    elif f < HOCH or HOCH_ENDE <= f < DREHEN:                        # hebt vorn ab / kommt wieder herunter
        z["x"] = X_TANZ
        z["beine"] = "hhss"
        z["kopf"] = (0, -1)                                          # reckt sich, der Hals wird länger
    elif f < HOCH_ENDE:                                              # aufgerichtet: Schritte und Kicks
        k = f - HOCH
        z["pose"] = "hoch"
        z["x"] = X_TANZ + (0, -1, -2, -3, -2, -1, 0, 1, 2, 3, 2, 1, 0, 0)[k // 2]
        takt = k % 8
        arme = "ou" if (k // 2) % 2 == 0 else "uo"
        nah = ("k" if k % 16 >= 8 else "h") if takt < 2 else "s"
        fern = "h" if 4 <= takt < 6 else "s"
        z["beine"] = arme + fern + nah
    elif f < VERBEUGUNG:                                             # zwei Sprünge mit Drehung
        k = f - DREHEN
        z["x"] = X_TANZ
        if 2 <= k < 6:
            sprung(DREHEN + 2, True)
        elif k < 10:
            z["rechts"] = 6 <= k
            if k in (7, 8):
                z["beine"] = "hsss"
        elif k < 14:
            sprung(DREHEN + 10, False)
    elif f < ABGANG:                                                 # Verbeugung
        z["x"] = X_TANZ
        if VERBEUGUNG + 2 <= f < ABGANG - 2:
            z["beine"] = "bsss"
            z["kopf"] = (-1, 3)
        else:
            z["kopf"] = (0, 1)
    elif f < TRAB_RAUS:                                              # im Sprung umdrehen
        z["x"] = X_TANZ
        sprung(ABGANG, True)
    else:                                                            # klickend hinaus
        z["rechts"] = True
        z["x"] = X_TANZ + round((f - TRAB_RAUS) * 1.5)
        z["beine"] = ("azaz", "zaza")[(f // 2) % 2]
        z["sicht"] = z["x"] < B
    return z


def klicks(f):
    """Hufe, die im Bild f aufsetzen (nur neue Eisen klicken): Liste der Orte am Schirm."""
    jetzt, vorher = rentier_zustand(f), rentier_zustand((f - 1) % RUNDE)
    if not jetzt["sicht"]:
        return []
    orte, alt = rentier_punkte(jetzt)[1], rentier_punkte(vorher)[1]
    treffer = []
    for i in range(4):
        if orte[i] is None or not jetzt["neu"][i // 2]:
            continue
        schritt = jetzt["pose"] == vorher["pose"] == "vier" and vorher["beine"][i] == "z" and jetzt["beine"][i] == "a"
        if alt[i] is None or schritt:
            if 0 <= orte[i][0] < B:
                treffer.append(orte[i])
    return treffer


def klicks_zeichnen(bild, f):
    """Der Boden blitzt unter dem aufsetzenden Huf auf, kleine Klickstriche links und rechts; ein
    Bild später nur noch ein matter Rest."""
    for x, y in klicks((f - 1) % RUNDE):
        bild.setze(x, 14, KLICK_MATT)
    for x, y in klicks(f):
        bild.rechteck(x - 1, 14, 3, 1, KLICK)
        for sx in (x - 2, x + 2):
            if bild.hole(sx, 13) == NACHTBLAU:
                bild.setze(sx, 13, KLICK)


# ── Wichtel (Blick nach rechts, drei Spalten breit) ────────────────
WICHTEL = [".m.", "mmm", "hha", "www", "jjj", "jjj", "jjj"]
WICHTEL_FARBEN = {"m": ROT, "h": HAUT, "a": AUGE, "w": BART, "j": GRUEN}
HUFEISEN = ["o.o", "o.o", "ooo"]


def hufeisen(bild, x, y, farbe):
    bild.figur(x, y, HUFEISEN, {"o": farbe})


def wichtel_zustand(f):
    """Platz, Blickrichtung und Tun des Wichtels im Bild f."""
    w = {"x": W_AMBOSS, "rechts": False, "arm": None, "eisen": HUF_NEU, "schritt": 0, "huepf": 0,
         "hinten": False, "funke": None}

    def haemmern(schlaege):
        w["arm"] = "hoch"
        for s in schlaege:
            if s <= f < s + 2:
                w["arm"] = "schlag"
                w["funke"] = f - s

    def gehen(von, bis, a, b):
        w["x"] = a + round((b - a) * (f - von) / (bis - von))
        w["schritt"] = (f // 2) % 2

    if f < HEREIN:                                                   # am Amboss
        haemmern(SCHLAEGE_AMBOSS)
    elif f < 28:
        pass
    elif f < 32:                                                     # nimmt das Eisen, dreht sich um
        w["arm"] = "trag"
        w["rechts"] = f >= 30
    elif f < 40:                                                     # zum Vorderhuf
        gehen(32, 40, W_AMBOSS, W_VORN)
        w["arm"], w["rechts"] = "trag", True
    elif f < VORN_EISEN:
        w["x"], w["arm"], w["rechts"] = W_VORN, "trag", True
    elif f < VORN_AB:
        w["x"], w["rechts"] = W_VORN, True
        haemmern(SCHLAEGE_VORN)
    elif f < 62:
        w["x"], w["rechts"] = W_VORN, True
    elif f < HINTEN_HEBEN:                                           # hinter dem Rentier nach hinten
        gehen(62, HINTEN_HEBEN, W_VORN, W_HINTEN)
        w["arm"], w["rechts"], w["hinten"] = "trag", True, True
    elif f < HINTEN_EISEN:
        w["x"], w["arm"] = W_HINTEN, "trag"
    elif f < HINTEN_AB:
        w["x"] = W_HINTEN
        haemmern(SCHLAEGE_HINTEN)
    elif f < PROBE:
        w["x"] = W_HINTEN
    elif f < STEP1:                                                  # zurück an den Amboss
        gehen(PROBE, STEP1, W_HINTEN, W_AMBOSS)
        w["hinten"] = True
    elif f < ABGANG:                                                 # schaut zu, klatscht und hüpft im Takt
        w["rechts"] = True
        if VERBEUGUNG + 2 <= f:
            w["arm"] = "jubel"
        else:
            w["arm"] = "klatsch" + str((f - STEP1) // 2 % 2)
            w["huepf"] = -1 if (f - STEP1) % 8 < 2 else 0
    elif f < 240:                                                    # winkt hinterher
        w["rechts"] = True
        w["arm"] = "wink" + str((f // 3) % 2)
    elif f < NEUES_EISEN:                                            # das nächste glühende Eisen
        w["arm"], w["eisen"] = "trag", EISEN_HEISS
    else:
        w["arm"] = "hoch"
    return w


def wichtel(bild, w):
    def s(dx, dy, farbe):
        bild.setze(w["x"] + (dx if w["rechts"] else 2 - dx), 6 + w["huepf"] + dy, farbe)

    for dy, zeile in enumerate(WICHTEL):
        for dx, c in enumerate(zeile):
            if c != ".":
                s(dx, dy, WICHTEL_FARBEN[c])
    for dx in ((1,) if w["schritt"] else (0, 2)):
        s(dx, 7, STIEFEL)
    arm = w["arm"]
    if arm == "hoch":                                                # Hammer über dem Kopf
        s(3, 4, GRUEN)
        s(4, 3, STIEL)
        s(4, 2, STIEL)
        for dx in (3, 4, 5):
            s(dx, 1, HAMMER)
    elif arm == "schlag":                                            # Hammer unten, Funken
        s(3, 4, GRUEN)
        s(4, 4, STIEL)
        s(5, 3, HAMMER)
        s(5, 4, HAMMER)
        if w["funke"] == 0:
            s(6, 2, GELB)
            s(4, 2, GELB)
        else:
            s(6, 1, GOLD)
            s(3, 1, GOLD)
    elif arm == "trag":                                              # trägt das Hufeisen vor sich
        s(3, 4, GRUEN)
        for dy, zeile in enumerate(HUFEISEN):
            for dx, c in enumerate(zeile):
                if c != ".":
                    s(4 + dx, 2 + dy, w["eisen"])
    elif arm == "klatsch0":
        s(3, 3, HAUT)
        s(3, 5, HAUT)
    elif arm == "klatsch1":
        s(3, 4, HAUT)
    elif arm == "wink0":
        s(3, 3, GRUEN)
        s(3, 2, HAUT)
    elif arm == "wink1":
        s(3, 3, GRUEN)
        s(4, 2, HAUT)
    elif arm == "jubel":
        for dx in (-1, 3):
            s(dx, 3, GRUEN)
            s(dx, 2, HAUT)


# ── Schmiede ───────────────────────────────────────────────────────
FLAMMEN = [(1, 3), (2, 3), (1, 2)]             # Flammenhöhe außen und in den vier gleichen Spalten der Mitte


def schmiede(bild, f):
    bild.rechteck(0, 14, B, 1, BODEN_KANTE)
    bild.rechteck(0, 15, B, 1, BODEN)
    # Esse: Abzug, Haube, Steinblock mit Feuerraum
    bild.rechteck(2, 0, 4, 5, STEIN_DUNKEL)
    bild.rechteck(1, 5, 6, 1, STEIN)
    bild.rechteck(0, 6, 8, 8, STEIN)
    bild.rechteck(1, 7, 6, 4, GLUT_GRUND)
    bild.rechteck(1, 10, 6, 1, GLUT)
    aussen, mitte = FLAMMEN[(f // 5) % 3]
    for x, h in enumerate((aussen, mitte, mitte, mitte, mitte, aussen), 1):
        bild.rechteck(x, 10 - h, 1, h, FLAMME)
        bild.setze(x, 10 - h, GELB)
    # Amboss
    bild.rechteck(10, 11, 8, 1, AMBOSS_HELL)
    bild.rechteck(13, 12, 4, 1, AMBOSS)
    bild.rechteck(12, 13, 6, 1, AMBOSS)
    # Tür in die Schneenacht
    bild.rechteck(57, 2, 7, 12, STEIN_DUNKEL)
    bild.rechteck(58, 3, 6, 9, NACHT)
    bild.rechteck(58, 12, 6, 2, SCHNEE_DRAUSSEN)
    bild.setze(61, 5, STERN)
    # Hufeisen auf dem Amboss: glüht, wird unter den Schlägen hell und kühlt dann ab
    if f < 28 or f >= NEUES_EISEN:
        farbe = EISEN_HEISS
        if any(s <= f < s + 2 for s in SCHLAEGE_AMBOSS):
            farbe = EISEN_SCHLAG
        elif 21 <= f < 25:
            farbe = EISEN_ROT
        elif 25 <= f < 28:
            farbe = HUF_NEU
        hufeisen(bild, 12, 8, farbe)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        schmiede(bild, f)
        w, z = wichtel_zustand(f), rentier_zustand(f)
        if w["hinten"]:
            wichtel(bild, w)
        if z["sicht"]:
            for x, y, farbe in rentier_punkte(z)[0]:
                bild.setze(x, y, farbe)
        if not w["hinten"]:
            wichtel(bild, w)
        klicks_zeichnen(bild, f)
        liste.append(bild)
    return liste
