"""Das Glöckchen klingelt: Heiligabend im dunklen Flur. Drei Kinder schleichen vor die geschlossene
Wohnzimmertür (unter der Tür und im Spalt schimmert Licht) und zappeln vor Ungeduld. Dann schwingt
das goldene Glöckchen am Türrahmen, die Flügeltür geht auf, warmes Licht fällt in den Flur, und der
Christbaum mit Kerzen und Geschenken steht da. Die Kinder reißen staunend die Arme hoch, stürmen
hinein und hüpfen links und rechts vom Baum; die Tür schließt sich hinter ihnen, der Flur ist wieder
leer – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Wand, Türflügel und Zimmerwand sind einfarbige Flächen mit gleichen
Nachbarspalten; Farbe tragen nur Glöckchen, Kinder, Baum und Geschenke. Das Türholz ist sehr dunkel
(leuchtet sonst orange), die Kinder sind im Flur gedämpft und werden erst im Lichtschein kräftig.
"""
from basis import GELB, GOLD, HAUT, PINK, ROT, Bild, dimmen

NAME = "glocke_bescherung"
TITEL = "Das Glöckchen klingelt"
MODELL = "Fable xhigh"

WAND = (10, 8, 36)                             # Flurwand, dunkel
BODEN = (16, 14, 30)                           # Flurboden
SCHEIN = (150, 100, 20)                        # Lichtschein auf dem Flurboden
RAHMEN = (80, 72, 56)                          # Türrahmen, gedämpft hell
TUER = (49, 19, 0)                             # Türholz (an der Matrix geprüftes Hellbraun)
FELD = (33, 11, 0)                             # Füllungen der Tür
KLINKE = (200, 130, 0)
SPALT = (150, 100, 12)                         # Licht im Spalt zwischen den Flügeln
ZIMMER = (90, 54, 8)                           # Zimmerwand im Kerzenlicht, deutlich heller als die Tür
ZBODEN = (130, 84, 14)                         # Zimmerboden (schimmert auch unter der Tür durch)
TANNE = (0, 110, 30)
FLAMME = [(255, 230, 120), (255, 170, 30)]
KERZE = (230, 230, 240)
BLAU = (0, 70, 255)
LILA = (170, 0, 255)
BAND = (235, 235, 245)
AUGE = (50, 25, 10)
GLANZ = (255, 235, 130)                        # Glanzlicht auf der Glocke
KLANG = (200, 170, 90)                         # Klangbögen

# Tür: Rahmen in Spalte 33 und 63 und Zeile 0, zwei Flügel je 14 breit, Spalt in Spalte 48
TUER_L, TUER_R, MITTE, FLUEGEL = 34, 62, 48, 14

# Ablauf
GLOCKE0, GLOCKE1 = 72, 118                     # das Glöckchen schwingt
AUF0, AUF1 = 98, 124                          # die Tür geht auf
STAUN0 = 104                                   # Arme hoch
ZU0, ZU1 = 210, 234                            # die Tür schließt sich

# Kinder (von links nach rechts im Flur): C klein im rosa Schlafanzug, B Junge, A großes Mädchen
KINDER = [
    dict(nr=0, haar=GELB, zopf=True, oben=ROT, bein=(200, 200, 225), rumpf=3, rock=True,
         flur=14, ziel=56, kommt=8, los=134, tempo=1.5, wenden=True, jubel=True),
    dict(nr=1, haar=(255, 90, 0), zopf=False, oben=(0, 200, 60), bein=(0, 70, 255), rumpf=3, rock=False,
         flur=8, ziel=35, kommt=20, los=138, tempo=1.5, wenden=False, jubel=True),
    dict(nr=2, haar=(255, 235, 150), zopf=False, oben=PINK, bein=PINK, rumpf=2, rock=False,
         flur=2, ziel=40, kommt=34, los=142, tempo=1.25, wenden=False, jubel=False),
]

STEH = [".b.b.", ".b.b."]
GEH = [[".b.b.", ".b.b."], ["..b..", "..b.."]]
LAUF = [[".b.b.", "b...b"], ["..bb.", "..b.."]]

GLOCKE = ["..rrr..", "..ggg..", ".glggg.", ".glggg.", ".ggggg.", "ggggggg"]
GLOCKE_X = 22                                  # linke Spalte der Glocke in Ruhe

# Baum: halbe Breite je Zeile ab Zeile 2 (Spitze), darüber der Stern
BAUM = [0, 1, 1, 2, 1, 2, 3, 2, 3, 4, 5]
KERZEN = [(46, 5), (50, 5), (45, 8), (51, 8), (44, 11), (52, 11)]      # Kerze; Flamme eine Zeile höher
KUGELN = [(48, 6, ROT), (47, 9, BLAU), (49, 10, GELB), (46, 11, ROT)]


def weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def offen(f):
    """Öffnung der Tür: 0 zu, 1 ganz offen."""
    if f < AUF1:
        return weich((f - AUF0) / (AUF1 - AUF0))
    return 1 - weich((f - ZU0) / (ZU1 - ZU0))


def kind_zeilen(k, pose, schritt):
    """Figur im Profil (Blick nach rechts), fünf Spalten: Haar, Gesicht, Rumpf, Beine."""
    if pose == "staun":                                              # Arme hoch neben dem Kopf
        kopf = ["h...h", "jgggj", "jgggj", ".hha."]
    else:
        kopf = [".ggg.", "gggg." if k["zopf"] else ".ggg.", ".hha."]
    rumpf = [".jjj."] * k["rumpf"]
    if pose == "lauf":
        rumpf[1] = ".jjjh"                                           # Hand voraus
    if k["rock"]:
        rumpf.append("jjjjj")
    beine = GEH[schritt] if pose == "geh" else LAUF[schritt] if pose == "lauf" else STEH
    return kopf + rumpf + beine


def kind(k, f):
    """Liefert (x, Zeilen, gespiegelt, im Zimmer) oder None, solange das Kind nicht zu sehen ist."""
    t = f - k["kommt"]
    if t < 0 or f >= ZU1:
        return None
    if f < k["los"]:
        x = min(k["flur"], -5 + t * 0.5)
        hub = 0
        if x < k["flur"]:                                            # schleicht herein
            pose, schritt = "geh", (f // 3) % 2
        elif f >= STAUN0 + k["nr"] * 2:                              # staunt mit erhobenen Armen
            pose, schritt = "staun", 0
        else:                                                        # wartet und zappelt
            pose, schritt = "steh", 0
            takt = 8 if f >= GLOCKE0 + 2 else 16
            hub = 1 if f > 50 and (f + k["nr"] * 5) % takt < 2 else 0
        return round(x), kind_zeilen(k, pose, schritt), False, False, hub
    x = k["flur"] + (f - k["los"]) * k["tempo"]
    if x < k["ziel"]:                                                # stürmt hinein
        return round(x), kind_zeilen(k, "lauf", (f // 2) % 2), False, False, 0
    hub = 1 if (f + k["nr"] * 3) % 8 < 3 else 0                      # hüpft am Baum
    pose = "staun" if k["jubel"] else "steh"
    return k["ziel"], kind_zeilen(k, pose, 0), k["wenden"], True, hub


def kind_zeichnen(bild, k, x, zeilen, spiegeln, hub, hell):
    farben = {"g": k["haar"], "h": HAUT, "a": AUGE, "j": k["oben"], "b": k["bein"]}
    farben = {z: dimmen(c, hell) for z, c in farben.items()}
    bild.figur(x, 15 - len(zeilen) - hub, zeilen, farben, spiegeln)


def zimmer(bild, f):
    """Wohnzimmer hinter der Tür: warme Wand, Christbaum mit Stern, Kerzen, Kugeln, Geschenke."""
    bild.rechteck(TUER_L, 1, TUER_R - TUER_L + 1, 14, ZIMMER)
    bild.setze(MITTE, 0, GOLD)                                       # Stern ragt bis unter den Rahmen
    bild.rechteck(MITTE - 1, 1, 3, 1, GOLD)
    for i, halb in enumerate(BAUM):
        bild.rechteck(MITTE - halb, 2 + i, 2 * halb + 1, 1, TANNE)
    for x, y, farbe in KUGELN:
        bild.setze(x, y, farbe)
    for i, (x, y) in enumerate(KERZEN):
        bild.setze(x, y, KERZE)
        bild.setze(x, y - 1, FLAMME[1 if (f // 5 + i) % 3 == 0 else 0])
    # Geschenke unter dem Baum
    bild.rechteck(43, 12, 4, 3, ROT)
    bild.rechteck(44, 12, 1, 3, BAND)
    bild.rechteck(47, 13, 3, 2, LILA)
    bild.rechteck(50, 12, 4, 3, BLAU)
    bild.rechteck(52, 12, 1, 3, GELB)


def fluegel(bild, scharnier, richtung, breite):
    """Türflügel, vom Scharnier aus `breite` Spalten; aufgeschwenkt wird er schmal."""
    for i in range(breite):
        bild.rechteck(scharnier + richtung * i, 1, 1, 14, TUER)
    if breite >= 6:
        for i in range(2, breite - 2):
            bild.rechteck(scharnier + richtung * i, 2, 1, 5, FELD)
            bild.rechteck(scharnier + richtung * i, 9, 1, 5, FELD)
    if breite >= 4:
        bild.rechteck(scharnier + richtung * (breite - 2), 7, 1, 2, KLINKE)


def glocke(bild, f):
    """Glöckchen mit roter Schleife am Türrahmen; beim Läuten kippt es, Klangbögen auf der freien Seite."""
    s = [-1, -1, 0, 1, 1, 0][(f - GLOCKE0) % 6] if GLOCKE0 <= f < GLOCKE1 else 0
    farben = {"r": ROT, "g": GOLD, "l": GLANZ}
    for dy, zeile in enumerate(GLOCKE):
        schub = s * (0, 0, 1, 1, 2, 2)[dy]
        bild.figur(GLOCKE_X + schub, dy, [zeile], farben)
    bild.setze(GLOCKE_X + 3 - s, 6, GLANZ)                           # Klöppel
    if s:
        x, d = (GLOCKE_X - 2, -1) if s > 0 else (GLOCKE_X + 8, 1)    # Bogen auf der freien Seite
        for dx, y in ((0, 1), (d, 2), (d, 3), (d, 4), (0, 5)):
            bild.setze(x + dx, y, KLANG)


def bilder():
    liste = []
    for f in range(255):
        o = offen(f)
        stufe = round(o * 3) / 3
        bild = Bild(WAND)
        bild.rechteck(0, 15, 33, 1, BODEN)
        if stufe:                                                    # Licht fällt in den Flur
            bild.rechteck(13, 15, 10, 1, dimmen(SCHEIN, stufe * 0.45))
            bild.rechteck(23, 15, 10, 1, dimmen(SCHEIN, stufe))
        bild.rechteck(33, 0, 31, 1, RAHMEN)
        bild.rechteck(33, 0, 1, 15, RAHMEN)
        bild.rechteck(63, 0, 1, 15, RAHMEN)
        bild.rechteck(33, 15, 31, 1, ZBODEN)
        zimmer(bild, f)
        figuren = [(k, kind(k, f)) for k in KINDER]
        for k, zustand in figuren:                                   # im Zimmer: hinter den Türflügeln
            if zustand and zustand[3]:
                x, zeilen, spiegeln, _, hub = zustand
                kind_zeichnen(bild, k, x, zeilen, spiegeln, hub, 1.0)
        breite = round(FLUEGEL - (FLUEGEL - 1) * o)
        fluegel(bild, TUER_L, 1, breite)
        fluegel(bild, TUER_R, -1, breite)
        if o == 0:
            bild.rechteck(MITTE, 1, 1, 14, SPALT)
        glocke(bild, f)
        for k, zustand in figuren:                                   # im Flur und auf dem Weg hinein
            if zustand and not zustand[3]:
                x, zeilen, spiegeln, _, hub = zustand
                kind_zeichnen(bild, k, x, zeilen, spiegeln, hub, 0.75 + 0.25 * stufe)
        liste.append(bild)
    return liste
