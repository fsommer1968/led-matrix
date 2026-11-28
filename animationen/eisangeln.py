"""Eisangeln im hohen Norden: Unter dem Polarlicht sitzt ein Angler in gelber Öljacke und roter
Pudelmütze auf seinem Eimer am Eisloch und döst (Schlafblase an der Nase), hinten ein ferner
Eisberg; rechts hockt eine Möwe auf einem Eisblock, hüpft ungeduldig und lässt die Pose nicht aus
den Augen. Die Pose zuckt – die Möwe reckt den Hals, der Angler schreckt erst beim zweiten Mal
hoch –, dann taucht sie ab, er reißt die Rute hoch, und ein dicker Rotbarsch zappelt an der Schnur.
Während er noch jubelt, schnappt sich die Möwe den Fisch: Tauziehen, sie zerrt ihn Ruck um Ruck
bis ans Loch, die Schnur reißt, der Angler plumpst zurück auf den Eimer (Beine in der Luft), die
Möwe fliegt mit der Beute davon. Er springt auf und droht ihr mit der Faust hinterher – hinter
seinem Rücken springt derweil ein Fisch aus dem Loch und taucht wieder ab. Er setzt sich, hängt
eine neue Pose an und lässt sie ins Loch. Da landet die Möwe schon wieder auf ihrem Block, schaut
erst unschuldig weg und dann wieder aufs Loch – die Runde beginnt ohne Sprung von vorn, 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiges Eis, das Loch und der Eisblock aus gleichen
Spalten, zwei Sterne, kein Schneefall; das Polarlicht ist ein Band aus vier breiten Stufen (gleiche
Spalten wiederholen sich, es wandert in 255 Bildern genau eine Wellenlänge weiter), der Eisberg hat
nur zwei Stufen, die Rute liegt nach dem Riss waagerecht auf dem Eis.
"""
import math

from basis import B, BLAU, GELB, GOLD, HAUT, NACHTBLAU, ORANGE, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "eisangeln"
TITEL = "Eisangler und die diebische Möwe"

EIS_Y = 12                                     # Oberkante des Eises; darunter drei Zeilen Eis
KANTE = (215, 225, 250)
EIS = (78, 90, 140)                            # große Fläche gedämpft
WASSER = (0, 30, 95)                           # im Loch
RING = (90, 150, 230)                          # Wellenringe und Spritzer
BLASE = RING                                   # Schlafblase an der Nase
STERN = (255, 240, 200)
STERNE = [(11, 6, 0, 51), (59, 7, 40, 85)]     # x, y, Phase, Periode (teilt 255)
LICHT = (0, 150, 70)                           # Polarlicht: heller Saum unten …
SCHLEIER = (0, 60, 35)                         # … und der Schleier darüber
LICHT_STUFEN = [(13, 1), (13, 2), (12, 3), (13, 2)]   # (Spalten, Zeile des Saums); zusammen 51 Spalten
SAUM = [zeile for spalten, zeile in LICHT_STUFEN for _ in range(spalten)]        # Zeile des Saums je Spalte
BERG = (30, 42, 85)                            # ferner Eisberg am Horizont
RUTE = (150, 150, 175)
SCHNUR = (95, 95, 120)
EIMER = (0, 130, 110)
STIEFEL = (90, 90, 100)
AUGE = (50, 25, 10)
FLUEGEL = (130, 135, 160)

AX = 16                                        # linke Spalte des Anglers (sitzend)
LOCH_X0, LOCH_X1 = 28, 34                      # Eisloch (Spalten)
POSE_X = 31                                    # Mitte der Pose = Schnur
SPRUNG_X = 32                                  # hier springt später der Fisch
BLOCK_X0, BLOCK_X1, BLOCK_Y = 47, 54, 9        # Eisblock der Möwe
SPITZE_TIEF, SPITZE_HOCH = (POSE_X, 4), (28, 1)                      # Rutenspitze: überm Loch, hochgerissen

# Angler (Blick nach rechts), Füße auf Zeile 11: p Bommel, m Mütze, h Haut, a Auge, j Jacke, b Hose,
# s Stiefel, e Eimer
SITZT = ["..p.....", ".mmm....", ".mmm....", ".hha....", ".jjj....", ".jjjjh..", ".jjj....",
         ".jjbbbb.", ".eee.bb.", ".eee.sss"]
DOEST = ["........", "........", "..mmmp..", "..mmm...", ".jhha...", ".jjjjh..", ".jjj....",
         ".jjbbbb.", ".eee.bb.", ".eee.sss"]
JUBEL = ["..p.h...", ".mmmj...", ".mmmj...", ".hhaj...", ".jjj....", ".jjjjh..", ".jjj....",
         ".jjbbbb.", ".eee.bb.", ".eee.sss"]
# stehend, zurückgelehnt beim Tauziehen (der Eimer dahinter wird extra gezeichnet), 8 breit
ZIEHT = [".p......", "mmm.....", "mmm.....", "hha.....", ".jjj....", ".jjjjh..", "..jjj...",
         "..bbb...", "...bbb..", "...ss.ss"]
# zurück auf den Eimer geplumpst, Beine in der Luft
PLUMPS_A = ["..........", "........ss", ".......bb.", ".p....bb..", "mmm..bb...", "mmmjjb....",
            "hhajjj....", "..jjjj....", ".eee......", ".eee......"]
PLUMPS_B = ["..........", "..........", ".......bss", ".p....bb..", "mmm..bb...", "mmmjjb....",
            "hhajjj....", "..jjjj....", ".eee......", ".eee......"]
# stehend, droht mit der Faust
FAUST_A = ["..p...", ".mmm.h", ".mmm.j", ".hhaj.", ".jjj..", ".jjj..", ".jjj..", ".bbb..", ".b.b..", ".s.ss."]
FAUST_B = ["..p...", ".mmm..", ".mmm..", ".hha..", ".jjjjh", ".jjj..", ".jjj..", ".bbb..", ".b.b..", ".s.ss."]
EIMER_BILD = ["eee", "eee"]
ANGLER_FARBEN = {"p": WEISS, "m": ROT, "h": HAUT, "a": AUGE, "j": GELB, "b": BLAU, "s": STIEFEL, "e": EIMER}

# Möwe (Blick nach links): w weiß, g Flügel, y Schnabel, a Auge, o Beine
M_SITZT = [".www....", "ywawww..", ".wwwgggg", ".wwwwgg.", "..o.o..."]
M_RECKT = [".www....", "ywaw....", ".www....", ".wwwww..", ".wwwgggg", ".wwwwgg.", "..o.o..."]
M_AUF = ["......gg.", ".....ggg.", ".ww.ggg..", "ywawwwwww", "..wwwww..", ".........", "........."]   # Flügel oben
M_AB = [".........", ".........", ".ww......", "ywawwwwww", "..wwwww..", "....ggg..", ".....gg.."]    # Flügel unten
MOEWE_FARBEN = {"w": WEISS, "g": FLUEGEL, "y": GOLD, "a": SCHWARZ, "o": ORANGE}

# Fisch: f Leib, t Flosse, a Auge
FISCH_HAENGT = [[".f.", "faf", "fff", "fff", ".f.", "t.t"], [".f.", "faf", "fff", "fff", ".f.", ".tt"]]
FISCH_QUER = [".fff.t", "faffft", ".fff.t"]                               # Kopf links, Schwanzflosse im Schnabel
FISCH_FARBEN = {"f": ORANGE, "t": GELB, "a": SCHWARZ}

# Ablauf (Bildnummern)
DOEST_AB, WACH = 8, 46
HUEPFT = [(14, 17), (27, 30)]                  # die Möwe wird ungeduldig
ZUCKT = [(36, 39), (45, 48), (54, 58)]         # die Pose taucht kurz ein
RECKT = 37                                     # die Möwe merkt es zuerst
BISS, RUCK, OBEN = 62, 66, 74                  # Pose weg, Rute hoch, Fisch hängt
MOEWE_AB, PACKT, QUER, STEHT = 92, 104, 106, 108
ZUG = [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 2, 2, 1, 1, 2, 2, 3, 3, 2, 2, 3, 3]    # Ruck um Ruck zum Loch
REISST = STEHT + len(ZUG)                      # 132
GEWENDET = REISST + 4                          # die Möwe taumelt zurück, dreht ab
MOEWE_ZULETZT = 30 + ZUG[-1] + 5               # ihre linke Spalte beim Riss
BEINE_RUNTER, STEHT_AUF, SETZT_SICH = 146, 150, 172
SPRINGT, TAUCHT_EIN = 156, 169                 # ein Fisch springt aus dem Loch, keiner sieht hin
RUTE_NIMMT, LAESST_AB, PLOPP = 178, 186, 196
MOEWE_KOMMT, LANDET, SCHAUT_WEG, SCHAUT_HER = 206, 226, 231, 246


def gleiten(f, f0, f1, a, b):
    """Wert zwischen a (bei f0) und b (bei f1), davor und danach fest."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return a + (b - a) * t


def figur_bis(bild, x, y, zeilen, farben, y_ende):
    """Zeichnet nur die Zeilen oberhalb von y_ende (der Rest steckt im Wasser)."""
    if y < y_ende:
        bild.figur(x, y, zeilen[:y_ende - y], farben)


def hintergrund(bild, f):
    schub = f // 5                                                   # Polarlicht wandert: 51 Spalten je Runde (nahtlos)
    for x in range(B):
        saum = SAUM[(x - schub) % len(SAUM)]
        bild.rechteck(x, 0, 1, saum, SCHLEIER)
        bild.setze(x, saum, LICHT)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(2, EIS_Y - 2, 9, 2, BERG)                          # ferner Eisberg: zwei Stufen
    bild.rechteck(2, EIS_Y - 3, 4, 1, BERG)
    bild.rechteck(0, EIS_Y, B, 1, KANTE)
    bild.rechteck(0, EIS_Y + 1, B, 3, EIS)
    bild.rechteck(LOCH_X0, EIS_Y, LOCH_X1 - LOCH_X0 + 1, 4, WASSER)
    bild.rechteck(BLOCK_X0, BLOCK_Y, BLOCK_X1 - BLOCK_X0 + 1, 1, KANTE)
    bild.rechteck(BLOCK_X0, BLOCK_Y + 1, BLOCK_X1 - BLOCK_X0 + 1, EIS_Y - BLOCK_Y - 1, EIS)


def ringe(bild, k, mitte=POSE_X):
    """Wellenringe um die Pose (oder den Fisch), k = 0 eng, 1 weit; nur im Loch."""
    for x in (mitte - 2 - k, mitte + 2 + k):
        if LOCH_X0 <= x <= LOCH_X1:
            bild.setze(x, EIS_Y, RING)


def pose(bild, y):
    """Pose mit der roten Kappe auf Zeile y; was unter Wasser ist, sieht man nicht."""
    if y < EIS_Y:
        bild.rechteck(POSE_X - 1, y, 3, 1, ROT)
    if y + 1 < EIS_Y:
        bild.rechteck(POSE_X - 1, y + 1, 3, 1, WEISS)


def moewe_fliegt(bild, takt, x, y, rechts=False):
    """Fliegende Möwe, Schnabel auf Zeile y; x = linke Spalte."""
    bild.figur(round(x), round(y) - 3, M_AUF if takt % 2 else M_AB, MOEWE_FARBEN, spiegeln=rechts)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)

        # ── Tauziehen: Fisch, Möwe und Angler rucken gemeinsam ──
        zug = ZUG[f - STEHT] if STEHT <= f < REISST else 0
        hx = round(gleiten(f, QUER, STEHT, 28, 30)) + zug               # Kopf des quer hängenden Fischs

        # ── Angler ──
        hand = (AX + 5, 7)
        if f < DOEST_AB:
            figur, x = SITZT, AX
        elif f < WACH:
            figur, x = (SITZT if 22 <= f < 25 else DOEST), AX        # schreckt kurz hoch, nickt wieder ein
        elif f < OBEN:
            figur, x = SITZT, AX
        elif f < PACKT:
            figur, x = (JUBEL if ((f - OBEN) // 4) % 2 == 0 else SITZT), AX
        elif f < STEHT:
            figur, x = SITZT, AX
        elif f < REISST:
            figur, x = ZIEHT, AX + 2 + zug
            hand = (x + 5, 7)
        elif f < BEINE_RUNTER:
            figur, x = (PLUMPS_A if ((f - REISST) // 3) % 2 == 0 else PLUMPS_B), AX
        elif f < STEHT_AUF:
            figur, x = SITZT, AX
        elif f < SETZT_SICH:
            figur, x = (FAUST_A if ((f - STEHT_AUF) // 3) % 2 == 0 else FAUST_B), AX + 4
        elif LANDET + 2 <= f < LANDET + 14:                          # droht der Möwe noch einmal
            figur, x = (JUBEL if ((f - LANDET) // 3) % 2 == 0 else SITZT), AX
        else:
            figur, x = SITZT, AX
        if figur in (ZIEHT, FAUST_A, FAUST_B):
            bild.figur(AX + 1, 10, EIMER_BILD, ANGLER_FARBEN)
        hopst = 1 if figur is FAUST_A else 0                         # hüpft vor Wut
        bild.figur(x, 2 - hopst, figur, ANGLER_FARBEN)
        if figur is DOEST:                                           # schläft: Blase an der Nase, im Atemtakt
            blase = (f - DOEST_AB) % 12 // 4                         # 0 keine, 1 klein, 2 groß
            bild.rechteck(AX + 5, 7 - blase, blase, blase, BLASE)

        # ── Rute, Schnur, Pose, Fisch ──
        if f < RUCK or f >= RUTE_NIMMT:                              # Rute tief über dem Loch
            taucht = any(a <= f < b for a, b in ZUCKT)
            weg = BISS <= f < RUCK
            tx, ty = SPITZE_TIEF[0], SPITZE_TIEF[1] + (1 if taucht or weg else 0)
            bild.linie(hand[0] + 1, hand[1], tx, ty, RUTE)
            if RUTE_NIMMT <= f < PLOPP:                              # neue Pose wird abgelassen
                py = round(gleiten(f, LAESST_AB, PLOPP, 6, 10))
            else:
                py = 12 if weg else (11 if taucht else 10)
            bild.linie(tx, ty + 1, tx, min(py, EIS_Y) - 1, SCHNUR)
            pose(bild, py)
            for a, b in ZUCKT + [(BISS, RUCK), (PLOPP, PLOPP + 4)]:
                if a <= f < b + 3:
                    ringe(bild, 0 if f < a + 2 else 1)
        elif f < QUER:                                               # hochreißen, Fisch hängt und zappelt
            t = gleiten(f, RUCK, OBEN, 0, 1)
            tx = round(gleiten(f, RUCK, OBEN, SPITZE_TIEF[0], SPITZE_HOCH[0]))
            ty = round(gleiten(f, RUCK, OBEN, SPITZE_TIEF[1] + 1, SPITZE_HOCH[1]))
            lang = round(7 - 5 * t)
            bild.linie(hand[0] + 1, hand[1], tx, ty, RUTE)
            pendel = round(math.sin((f - OBEN) / 5)) if OBEN <= f < PACKT else 0
            bild.linie(tx, ty + 1, tx + pendel, ty + lang - 1, SCHNUR)
            figur_bis(bild, tx - 1 + pendel, ty + lang, FISCH_HAENGT[(f // 3) % 2], FISCH_FARBEN, EIS_Y)
            if RUCK < f < RUCK + 6:                                  # Wasser spritzt
                k = f - RUCK
                bild.setze(LOCH_X0 + 1 - k // 2, EIS_Y - 1 - k % 3, RING)
                bild.setze(LOCH_X1 - 1 + k // 2, EIS_Y - 1 - (k + 1) % 3, RING)
        elif f < REISST:                                             # Tauziehen: Fisch zwischen Schnur und Schnabel
            bild.linie(hand[0] + 1, hand[1], hx - 2, 4, RUTE)
            bild.setze(hx - 1, 5, SCHNUR)
        else:                                                        # Rute liegt auf dem Eis
            bild.rechteck(AX + 9, EIS_Y - 1, 6, 1, RUTE)
            if SPRINGT <= f < TAUCHT_EIN:                            # im Loch springt derweil ein Fisch
                t = (f - SPRINGT) / (TAUCHT_EIN - 1 - SPRINGT)
                y = round(EIS_Y - 1 - 7 * math.sin(math.pi * t))
                if 0.4 < t < 0.6:                                    # oben liegt er quer
                    bild.figur(SPRUNG_X - 2, y + 1, FISCH_QUER, FISCH_FARBEN)
                else:                                                # hinauf Kopf voran, hinunter auch
                    zeilen = FISCH_HAENGT[0] if t < 0.5 else FISCH_HAENGT[0][::-1]
                    figur_bis(bild, SPRUNG_X - 1, y, zeilen, FISCH_FARBEN, EIS_Y)
            if SPRINGT <= f < SPRINGT + 3 or TAUCHT_EIN - 1 <= f < TAUCHT_EIN + 3:
                ringe(bild, 0 if f in (SPRINGT, TAUCHT_EIN - 1) else 1, SPRUNG_X)

        # ── Möwe ──
        if f < MOEWE_AB or f >= LANDET:
            if RECKT <= f < MOEWE_AB:
                bild.figur(BLOCK_X0, BLOCK_Y - 7, M_RECKT, MOEWE_FARBEN)
            else:
                hoch = 1 if any(a <= f < b for a, b in HUEPFT) else 0
                bild.figur(BLOCK_X0, BLOCK_Y - 5 - hoch, M_SITZT, MOEWE_FARBEN,
                           spiegeln=SCHAUT_WEG <= f < SCHAUT_HER)
        elif f < QUER:                                               # fliegt zum Fisch
            t = gleiten(f, MOEWE_AB, PACKT, 0, 1)
            moewe_fliegt(bild, f // 3, BLOCK_X0 - 1 + (30 - BLOCK_X0 + 1) * t, 5 - 2 * math.sin(math.pi * t))
        elif f < REISST:                                             # zerrt am Fisch
            moewe_fliegt(bild, f // 2, hx + 5, 5)
            bild.figur(hx, 4, FISCH_QUER, FISCH_FARBEN)
        elif f < GEWENDET:                                           # Schnur gerissen: taumelt mit dem Fisch zurück
            k = f - REISST + 1
            x, y = MOEWE_ZULETZT + 2 * k, 5 - min(3, k)
            moewe_fliegt(bild, f // 2, x, y)
            bild.figur(x - 5, y - 1, FISCH_QUER, FISCH_FARBEN)
        elif f < MOEWE_KOMMT:                                        # mit der Beute nach rechts davon
            x = MOEWE_ZULETZT + 8 + round((f - GEWENDET) * 1.5)
            if x < B:
                moewe_fliegt(bild, f // 3, x, 2, rechts=True)
                bild.figur(x + 7, 3, FISCH_HAENGT[(f // 3) % 2], FISCH_FARBEN)
        else:                                                        # kommt zurück auf ihren Block
            t = gleiten(f, MOEWE_KOMMT, LANDET, 0, 1)
            moewe_fliegt(bild, f // 3, B + (BLOCK_X0 - 1 - B) * t, 2 + 3 * t)
        liste.append(bild)
    return liste
