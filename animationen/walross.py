"""Walross: Drei dicke Walrosse im hohen Norden, von der Seite gesehen. Auf einer Eisscholle im
dunklen Meer liegen sie eng nebeneinander; das hinterste am Rand wird hinausgedrückt und rutscht
rückwärts ins Wasser (Platsch). Das mittlere macht sich breit. Das nasse taucht wieder auf,
schwimmt vor der Scholle zur Lücke zwischen ihnen, hakt die weißen Stoßzähne über die Kante und
zieht sich mühsam hoch – und rutscht zurück ins Wasser (Platsch). Die anderen schauen nur und
rücken nicht. Beim zweiten Versuch kommt es hinauf, dreht sich und quetscht sich dazwischen, bis
alle drei wieder eng liegen. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Himmel, Scholle, Meer – alle
Spalten gleich), drei Sterne, Wellen nur links im offenen Wasser. Die Walrosshaut ist sehr dunkles
Rotbraun (Braun leuchtet auf den LEDs orange) und liegt vor einem helleren Dämmerband und der hellen
Scholle; blasse Schnauze und weiße Stoßzähne sind der Blickfang. Anders als Eisbär (Mond, Bären
tapsen über die Scholle), Robbe (violette Dämmerung, Eisloch) und Pinguine (Eis, Lichterkette):
Gedränge auf zu wenig Platz, gesehen vor der Kante der Scholle. Alles, was sich wiederholt
(Sterne, Wellen, Atem), hat eine Periode, die in 255 aufgeht.
"""
import math

from basis import B, WEISS, Bild, dimmen

NAME = "walross"
TITEL = "Gedränge auf der Scholle"
MODELL = "Opus 5.5 hoch"

HIMMEL = (0, 4, 30)                            # oben: Nacht
DAEMMER = (4, 18, 58)                          # darunter heller …
HORIZONT = (14, 38, 88)                        # … und am Horizont am hellsten (dahinter die Walrosse)
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (27, 0, 20, 85), (55, 2, 40, 51)]          # x, y, Phase, Periode (teilt 255)
EIS_KANTE = (150, 190, 240)                    # Oberkante der Scholle: hell
EIS = (52, 92, 165)                            # Vorderseite der Scholle
MEER = (0, 16, 52)                             # große Fläche: gedämpft
WELLE = (0, 70, 140)
TROPFEN = (170, 215, 255)
HAUT = (60, 20, 12)                            # Walross: sehr dunkles Rotbraun (Stufe 7 von 31)
FLOSSE = (34, 10, 6)                           # Flossen noch dunkler
SCHNAUZE = (130, 100, 88)                      # blasse Schnauze mit Barthaaren
ZAHN = (255, 255, 235)                         # Stoßzähne: weiß
AUGE = (0, 0, 0)

EIS_Y, WASSER_Y = 10, 13                       # Oberkante der Scholle, oberste Zeile des Meers
LINKS = 14                                     # linke Kante der Scholle (rechts läuft sie aus dem Bild)
ENG = (15, 30, 45)                             # drei liegen eng (linke Spalte der Figur)
BREIT = 22                                     # das mittlere macht sich breit, wenn nur zwei da sind
LUECKE = 41                                    # Mitte der Lücke zwischen den beiden

FARBEN = {"r": HAUT, "d": FLOSSE, "m": SCHNAUZE, "w": ZAHN, "a": AUGE}

# liegt auf dem Bauch (Blick nach rechts), 15 breit: r Haut, d Flosse, m Schnauze, w Zahn, a Auge
LIEGT = ["......rrrrr....", "...rrrrrrrrrr..", ".rrrrrrrrrrrrar", "rrrrrrrrrrrrmmm",
         "drrrrrrrrrrrwmw", "dd.rrrrddrr.w.w"]
SCHAUT = ["...........rrr.", "......rrrrrrrar", "...rrrrrrrrrmmm", ".rrrrrrrrrrrwmw",
          "rrrrrrrrrrrrw.w", "drrrrrrrrrrr...", "dd.rrrrddrr...."]           # Kopf gehoben
# schwimmt (nur der Kopf über Wasser, Blick nach rechts)
SCHWIMMT = ["..rrr..", ".rrrrar", "rrrrmmm", "rrrrwmw", "rrrrw.w"]

# Ablauf (Bildnummern)
KIPPT, PLATSCH1 = 16, 30                       # das am Rand rutscht rückwärts hinunter
RUECKT, BREIT_DA = 40, 64                      # das mittlere macht sich breit
TAUCHT_AUF, AN_DER_LUECKE = 58, 98             # schwimmt vor der Scholle zur Lücke
HAKT1, ZIEHT1, RUTSCHT, PLATSCH2 = 104, 112, 140, 144
AUF2, HAKT2, ZIEHT2, OBEN = 160, 170, 178, 204
DREHT, QUETSCHT, ENG_DA = 212, 214, 236


def gleiten(f, f0, f1, a, b):
    """Wert zwischen a (bei f0) und b (bei f1), davor und danach fest."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return a + (b - a) * t


def hintergrund(bild, f):
    bild.rechteck(0, 3, B, 4, DAEMMER)
    bild.rechteck(0, 7, B, 6, HORIZONT)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(LINKS + 1, EIS_Y, B, 1, EIS_KANTE)
    bild.rechteck(LINKS, EIS_Y + 1, B, 2, EIS)
    bild.rechteck(0, WASSER_Y, B, 16 - WASSER_Y, MEER)
    schub = f * 17 // 255                                            # Wellen links im offenen Wasser
    for x in range(LINKS):
        ort = (x - schub) % 17
        if ort < 3:
            bild.setze(x, WASSER_Y, WELLE)
        if 8 <= ort < 10:
            bild.setze(x, WASSER_Y + 2, WELLE)


def atem(f, x):
    """Liegend hebt und senkt sich der Rücken (je Liegeplatz eine eigene Phase)."""
    return (f + x * 5) % 51 < 26


def liegt(bild, f, x, schaut=False):
    if schaut:
        bild.figur(round(x), EIS_Y - len(SCHAUT), SCHAUT, FARBEN)
    else:
        figur = LIEGT if atem(f, round(x)) else ["." * 15] + LIEGT[1:]
        bild.figur(round(x), EIS_Y - len(LIEGT), figur, FARBEN)


def kippt(bild, x0, absacken):
    """Liegendes Walross rutscht rückwärts über die Kante: was links der Kante ist, hängt schräg
    hinunter (das Hinterteil zuerst) und sackt ab, was noch auf dem Eis liegt, bleibt oben; unter
    Wasser verschwindet es."""
    for dx in range(15):
        x = x0 + dx
        tief = 0 if x >= LINKS else round((LINKS - x) * 0.8 + absacken)
        for dy, c in enumerate(LIEGT):
            y = EIS_Y - 6 + dy + tief
            if c[dx] != "." and y < WASSER_Y:
                bild.setze(x, y, FARBEN[c[dx]])


def bis_wasser(bild, x, y, zeilen):
    """Zeichnet nur, was über dem Wasser ist."""
    for dy, zeile in enumerate(zeilen):
        if y + dy < WASSER_Y:
            bild.figur(round(x), y + dy, [zeile], FARBEN)


def von_vorn(bild, cx, kopf, bis, flossen=None):
    """Das kletternde Walross von vorn: Kopf ab Zeile kopf, Leib bis Zeile bis (Wasser verdeckt den
    Rest), Stoßzähne drei Pixel lang über Leib oder Eiskante, Vorderflossen auf Zeile flossen."""
    for y in range(kopf + 3, min(bis, WASSER_Y - 1) + 1):
        breit = 3 if y == kopf + 3 else 4
        bild.rechteck(cx - breit, y, 2 * breit + 1, 1, HAUT)
    for k, halb in enumerate((1, 2, 3)):                              # runder Kopf, drei Zeilen
        if kopf + k < WASSER_Y:
            bild.rechteck(cx - halb, kopf + k, 2 * halb + 1, 1, HAUT)
    if kopf + 2 < WASSER_Y:
        bild.setze(cx - 2, kopf + 2, AUGE)
        bild.setze(cx + 2, kopf + 2, AUGE)
    if kopf + 3 < WASSER_Y:
        bild.rechteck(cx - 2, kopf + 3, 5, 1, SCHNAUZE)
    for y in range(kopf + 4, kopf + 7):                              # Stoßzähne
        if y < WASSER_Y:
            bild.setze(cx - 1, y, ZAHN)
            bild.setze(cx + 1, y, ZAHN)
    if kopf + 4 < WASSER_Y:
        bild.setze(cx, kopf + 4, SCHNAUZE)
    if flossen is not None:
        bild.rechteck(cx - 5, flossen, 1, 2, FLOSSE)
        bild.rechteck(cx + 5, flossen, 1, 2, FLOSSE)


def platsch(bild, f, start, x0):
    """Fontäne und Tropfen, dann zwei Wellenringe."""
    t = f - start
    if 0 <= t < 4:                                                   # Fontäne: Mitte hoch, Seiten niedrig
        mitte, seite = (2, 0, 4, 2, 6, 3, 3, 1)[2 * t:2 * t + 2]
        bild.rechteck(x0 - 1, WASSER_Y - seite, 3, seite, TROPFEN)
        bild.rechteck(x0, WASSER_Y - mitte, 1, mitte, TROPFEN)
        bild.setze(x0, WASSER_Y - mitte, WEISS)
    if 2 <= t < 14:
        for k in range(4):
            w = math.pi * (0.2 + 0.6 * k / 3)
            x = x0 + math.cos(w) * t * 0.8
            y = WASSER_Y - 5 - math.sin(w) * t * 1.1 + 0.13 * t * t
            if y < WASSER_Y:
                bild.setze(x, y, dimmen(TROPFEN, 1 - max(0, t - 6) / 12))
    if 2 <= t < 12:
        for richtung in (-1, 1):
            bild.rechteck(round(x0 + richtung * (1 + t * 0.7)), WASSER_Y, 2, 1, TROPFEN if t < 6 else WELLE)


def kletterer(bild, f):
    """Walross A: liegt am Rand, rutscht ab, schwimmt zur Lücke, klettert zweimal, quetscht sich."""
    if f < KIPPT:
        liegt(bild, f, ENG[0])
    elif f < PLATSCH1 + 2:                                           # rückwärts über die Kante
        t = f - KIPPT
        if t < 12:                                                   # langsam, bis es kippt
            kippt(bild, round(ENG[0] - 0.75 * t), 0)
        else:                                                        # dann schnell hinein
            kippt(bild, round(ENG[0] - 9 - 2.5 * (t - 12)), 1.5 * (t - 12))
    elif f < TAUCHT_AUF:
        pass                                                         # unter Wasser
    elif f < AN_DER_LUECKE:                                          # schwimmt zur Lücke
        x = gleiten(f, TAUCHT_AUF + 4, AN_DER_LUECKE, 1, LUECKE - 4)
        tief = max(0, 3 - (f - TAUCHT_AUF))
        nickt = (f // 5) % 2
        bis_wasser(bild, x, WASSER_Y - 4 + tief + nickt, SCHWIMMT)
    elif f < HAKT1:                                                  # von vorn, reckt den Kopf zur Kante
        von_vorn(bild, LUECKE, round(gleiten(f, AN_DER_LUECKE + 2, HAKT1, WASSER_Y - 4, EIS_Y - 4)), 20)
    elif f < ZIEHT1:                                                 # Zähne über die Kante
        von_vorn(bild, LUECKE, EIS_Y - 4, 20, flossen=EIS_Y if f >= HAKT1 + 4 else None)
    elif f < RUTSCHT:                                                # zieht sich mühsam hoch
        t = f - ZIEHT1
        stufe = min(3, t // 7)
        ruck = 1 if t % 7 >= 5 and stufe < 3 else 0                 # rutscht jedes Mal ein Stück zurück
        von_vorn(bild, LUECKE, EIS_Y - 4 - stufe + ruck, 20, flossen=EIS_Y)
    elif f < PLATSCH2:                                               # rutscht ab
        t = f - RUTSCHT
        von_vorn(bild, LUECKE, EIS_Y - 7 + t * 2, 20, flossen=EIS_Y + t if t < 2 else None)
    elif f < AUF2:
        pass
    elif f < HAKT2:                                                  # taucht auf und schüttelt sich
        t = f - AUF2
        kopf = WASSER_Y - 4 + max(0, 3 - t) if t < 8 else round(gleiten(t, 7, 10, WASSER_Y - 4, EIS_Y - 4))
        von_vorn(bild, LUECKE + (3 <= t < 8 and (t // 2) % 2 * 2 - 1), kopf, 20)
    elif f < ZIEHT2:
        von_vorn(bild, LUECKE, EIS_Y - 4, 20, flossen=EIS_Y if f >= HAKT2 + 3 else None)
    elif f < OBEN:                                                   # zweiter Versuch: hinauf
        t = f - ZIEHT2
        stufe = min(5, t // 5)
        if stufe < 4:
            von_vorn(bild, LUECKE, EIS_Y - 4 - stufe, 20, flossen=EIS_Y)
        else:                                                        # Bauch über die Kante
            von_vorn(bild, LUECKE, EIS_Y - 8 + (stufe - 4), EIS_Y + 1 - (stufe - 4) * 2)
    elif f < DREHT:                                                  # sitzt oben in der Lücke
        von_vorn(bild, LUECKE, EIS_Y - 7, EIS_Y - 1)
    elif f < ENG_DA:                                                 # dreht sich und quetscht sich
        x = round(gleiten(f, QUETSCHT, ENG_DA - 4, LUECKE - 7, ENG[1]))
        liegt(bild, f, x - ((f // 2) % 2 if f < ENG_DA - 4 else 0))
    else:
        liegt(bild, f, ENG[1])


def mittleres_x(f):
    """Walross B: liegt in der Mitte, macht sich breit, wird an den Rand gedrückt."""
    if f < RUECKT:
        return ENG[1]
    if f < QUETSCHT:
        return round(gleiten(f, RUECKT, BREIT_DA, ENG[1], BREIT))
    return round(gleiten(f, QUETSCHT, ENG_DA - 4, BREIT, ENG[0]))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        hintergrund(bild, f)
        # C: rechts, rührt sich nicht, hebt nur den Kopf
        liegt(bild, f, ENG[2], schaut=ZIEHT1 + 10 <= f < PLATSCH2 + 12)
        if f >= DREHT:                                               # quetscht sich unter B hinein
            kletterer(bild, f)
            liegt(bild, f, mittleres_x(f), schaut=DREHT <= f < ENG_DA)
        else:
            liegt(bild, f, mittleres_x(f), schaut=PLATSCH1 - 4 <= f < PLATSCH1 + 6 or HAKT1 <= f < ZIEHT1 + 6)
            kletterer(bild, f)
        platsch(bild, f, PLATSCH1, 7)
        platsch(bild, f, PLATSCH2, LUECKE)
        liste.append(bild)
    return liste
