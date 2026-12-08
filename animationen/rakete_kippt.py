"""Rakete kippt: Silvesternacht im Schnee. Groß im Vordergrund steht eine grüne Sektflasche mit
einer roten Rakete, die Lunte glimmt schon. Rechts warten zwei Leute, einer hält sich die Ohren zu.
Da wackelt die Flasche und kippt um – die Rakete zeigt jetzt genau auf die beiden. Sie zündet,
faucht waagerecht knapp über den Schnee davon, und die zwei springen mit hochgerissenen Armen
auseinander, die Rakete saust unter ihnen durch und platzt rechts außerhalb des Bildes (bunte
Funken fliegen herein). Aus der Flasche steigt Rauch. Dann geht der eine hin, stellt die Flasche
wieder auf, holt eine neue Rakete aus der Tasche, steckt sie von oben hinein, zündet sie an und
läuft zurück auf seinen Platz – Anfang und Ende zeigen dasselbe Bild, 255 Bilder.

0–18     die Lunte glimmt, 18–30 wackelt die Flasche, 30–44 kippt sie nach rechts (Schneestaub)
44–58    sie liegt, die Lunte glimmt weiter; 58–66 zündet die Rakete und schiebt sich heraus
66–86    Flug nach rechts; der Linke springt 58–82, die Rechte 68–90
90–108   Knall hinter dem rechten Rand, beide schauen hin; 88–135 Rauch aus der Flasche
126–166  der Linke geht zur Flasche und stellt sie auf
166–190  neue Rakete aus der Tasche, hochgehoben und von oben in die Flasche gesteckt
196–206  Streichholz an die Lunte, 208–248 zurück auf den Platz

Flasche und Rakete sind ein aufrechtes Bild, das um die rechte untere Ecke der Flasche gedreht wird;
so sind Kippen, Liegen, Herausrutschen, Flug und Aufstellen dieselbe Zeichnung.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum dunkler Himmel mit vier Sternen, eine stille Tanne, ein
Schneeboden aus zwei Bändern, Leute aus fast gleichen Spalten, Funken nur dort, wo etwas geschieht.
"""
import math

from basis import B, GELB, GOLD, H, HAUT, HELLBRAUN, NACHTBLAU, ORANGE, PINK, TUERKIS, WEISS, Bild, dimmen

NAME = "rakete_kippt"
TITEL = "Rakete geht daneben"
MODELL = "Fable xhigh"

KANTE = (170, 180, 220)                        # Schneeboden: helle Oberkante, darunter gedämpft
HANG = (70, 80, 125)
TANNE = (0, 70, 25)
STERN = (255, 240, 200)
STERNE = [(8, 1, 0), (24, 2, 30), (43, 1, 55), (60, 3, 15)]          # x, y, Phase
RAUCH = (80, 80, 95)
GLUT = (255, 240, 160)                         # weißgelb: Lunte, Flammenkern, Blitz
FEUERROT = (200, 40, 0)
AUGE = (50, 25, 10)

# Flasche (Zeilen 6–13) und Rakete (Kopf 5, Stab 7 Zeilen) im aufrechten Bild, 7 Spalten breit.
FLASCHE = ["......."] * 6 + ["..kkk..", "..ggg..", ".ggggg.", ".lgggg.", ".leeeg.", ".leeeg.",
                              ".lgggg.", ".ggggg."]
RAKETE = ["...y...", "..rrr..", "..rrr..", "..www..", "..rrr.."] + ["...s..."] * 7
FARBEN = {"k": (170, 170, 195), "g": (0, 150, 30), "l": (90, 255, 90), "e": (235, 225, 190),
          "y": GELB, "r": (255, 0, 0), "w": WEISS, "s": (150, 130, 90)}
PX, PY = 15, 14                                # Drehpunkt: rechte untere Ecke der Flasche

# Leute, 7 Spalten breit, Blick nach links; p Bommel, m Mütze, a Auge, h Haut, j Jacke, b Hose
STEHT = ["...p...", "..mmm..", "..mmm..", "..ahh..", ".jjjjj.", ".jjjjj.", ".hjjjh.", "..jjj.."]
OHREN = ["...p...", "..mmm..", "..mmm..", ".jahhj.", ".jjjjj.", "..jjj..", "..jjj..", "..jjj.."]
SCHRECK = ["...p...", "h.mmm.h", "j.mmm.j", ".jahhj.", "..jjj..", "..jjj..", "..jjj..", "..jjj.."]
GREIFT_TIEF = ["...p...", "..mmm..", "..mmm..", "..ahh..", "..jjjj.", ".jjjjj.", "hjjjjh.", "..jjj.."]
GREIFT = ["...p...", "..mmm..", "..mmm..", "..ahh..", "hjjjjj.", "..jjjj.", "..jjjh.", "..jjj.."]
HEBT = ["...p...", "h.mmm..", "j.mmm..", ".jahh..", "..jjjj.", "..jjjj.", "..jjjh.", "..jjj.."]
ZUENDET = ["...p...", "..mmm..", "h.mmm..", ".jahh..", "..jjjj.", "..jjjj.", "..jjjh.", "..jjj.."]
BEINE = [["..b.b..", "..b.b..", "..b.b.."], ["..bbb..", "...b...", "...b..."]]
SPRUNG = SCHRECK[:7] + [".bb.bb.", ".b...b."]                        # Beine angezogen
LINKER = {"p": WEISS, "m": PINK, "a": AUGE, "h": HAUT, "j": (0, 110, 255), "b": (70, 80, 120)}
RECHTE = {"p": WEISS, "m": GELB, "a": AUGE, "h": HAUT, "j": (170, 0, 255), "b": (95, 95, 105)}
X_LINKER, X_RECHTE = 34, 47


def zufall(f, k):
    return ((f * 7919 + k * 104729) ^ (f * k * 31 + 12345)) % 1000


def punkt(spalte, zeile, winkel):
    """Mitte eines Feldes im aufrechten Flaschenbild → Bildpunkt nach der Drehung."""
    w = math.radians(winkel)
    dx, dy = spalte + 0.5 - 6, zeile + 0.5 - 14
    return (math.floor(PX + dx * math.cos(w) - dy * math.sin(w)),
            math.floor(PY + dx * math.sin(w) + dy * math.cos(w)))


def flasche(bild, winkel, rakete, schub=0):
    """Flasche, um `winkel` Grad nach rechts gekippt; mit Rakete, die `schub` Punkte herausgerutscht ist."""
    c, s = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))
    for y in range(H - 2):
        for x in range(B):
            xs, ys = x + 0.5 - PX, y + 0.5 - PY
            spalte, zeile = math.floor(xs * c + ys * s + 6), math.floor(-xs * s + ys * c + 14)
            if not 0 <= spalte < 7 or zeile >= 14:
                continue
            if zeile >= 6 and FLASCHE[zeile][spalte] != ".":
                bild.setze(x, y, FARBEN[FLASCHE[zeile][spalte]])
            elif rakete and 0 <= zeile + schub < len(RAKETE) and RAKETE[zeile + schub][spalte] != ".":
                bild.setze(x, y, FARBEN[RAKETE[zeile + schub][spalte]])


def glut(bild, f, winkel):
    """Glimmende Lunte unter dem Raketenkopf: zwei Punkte flackern im Wechsel, ab und zu springt ein Funke."""
    a, b = punkt(4, 5, winkel), punkt(2, 5, winkel)
    if (f // 2) % 2:
        a, b = b, a
    bild.setze(a[0], a[1], GLUT)
    bild.setze(b[0], b[1], ORANGE)
    takt = (f // 2) % 6
    if takt == 0:
        bild.setze(*punkt(5, 4, winkel), GOLD)
    elif takt == 3:
        bild.setze(*punkt(1, 6, winkel), GOLD)


def schweif(bild, f, heck, t):
    """Flammen und Funken hinter dem liegenden Raketenkopf (heck = erste Spalte dahinter, t = Bilder
    seit der Zündung); über der liegenden Flasche bleibt nur, was darüber hinwegsprüht."""
    def setze(x, y, farbe):
        if not (x <= 22 and y >= 9) and y < 14:
            bild.setze(x, y, farbe)
    n = min(12, 2 + t)
    for k in range(n):
        x = heck - k
        if k < 2:
            setze(x, 11, GLUT)
            setze(x, 10, GELB if (f + k) % 2 else ORANGE)
            setze(x, 12, ORANGE if (f + k) % 2 else GELB)
        elif k < 5:
            setze(x, 11, GELB)
            setze(x, 10 if (f + k) % 2 else 12, ORANGE)
        elif k < 8:
            setze(x, 11, ORANGE)
        elif zufall(f, k) % 3:
            setze(x, 11, FEUERROT)
    for i in range(3):                                               # sprühende Funken
        z = zufall(f, 20 + i)
        setze(heck - 2 - z % (n + 3), 8 + (z // 7) % 6, GOLD if i == 0 else FEUERROT)


def knall(bild, f):
    """Die Rakete platzt hinter dem rechten Rand: ein Blitz am Rand, bunte Funken fliegen herein."""
    t = f - 90
    if not 0 <= t < 18:
        return
    if t < 3:
        bild.rechteck(63 - (t < 2), 4, 1 + (t < 2), 7, GLUT)
    hell = 1.0 if t < 9 else (0.6 if t < 14 else 0.3)
    for i, grad in enumerate((100, 120, 140, 160, 180, 200, 220, 240, 260)):
        farbe = (GOLD, PINK, TUERKIS)[i % 3]
        for k, h in ((0, hell), (2, hell * 0.45)):
            if t - k < 0:
                continue
            r = 1 + 0.9 * (t - k)
            x = 64 + r * math.cos(math.radians(grad))
            y = 6 + r * math.sin(math.radians(grad)) + 0.015 * (t - k) ** 2
            if y < 13.5:
                bild.setze(x, y, dimmen(farbe, h))


def rauch(bild, f):
    """Nach dem Start steigt Rauch aus der liegenden Flasche."""
    for start in range(88, 120, 7):
        t = f - start
        if 0 <= t < 18:
            bild.setze(23 + t // 6, 9 - t // 3, RAUCH if t < 10 else dimmen(RAUCH, 0.6))


def neue_rakete(bild, f, achse):
    """Die neue Rakete: wächst aus der Hand (aus der Tasche gezogen), wird hochgehoben und von oben
    in die Flasche gesenkt (die Flasche wird danach gezeichnet und verdeckt den Stab)."""
    if f < 176:
        spitze = 175 - f
    elif f < 180:
        spitze = 175 - f
    elif f < 186:
        spitze = -4
    else:
        spitze = f - 189
    for i, zeile in enumerate(RAKETE[:9]):
        y = spitze + i
        if y < 9:
            for c, z in enumerate(zeile):
                if z != ".":
                    bild.setze(achse - 3 + c, y, FARBEN[z])


def mensch(bild, x, oben, farben, beine=0, heben=0, rechts=False):
    zeilen = oben if oben is SPRUNG else oben + BEINE[beine]
    bild.figur(x, 14 - len(zeilen) - heben, zeilen, farben, spiegeln=rechts)


def sprung(f, gipfel, halb):
    d = abs(f - gipfel) / halb
    return round(5 * (1 - d ** 2.5)) if d < 1 else 0


def winkel_bei(f):
    """Neigung der Flasche in Grad."""
    if f < 18 or f >= 166:
        return 0
    if f < 30:
        return (6, 6, 0, 0, 9, 9)[(f - 18) // 2]                     # wackelt
    if f < 44:
        return 9 + 81 * ((f - 30) / 14) ** 2                         # kippt, immer schneller
    if f < 47:
        return 84                                                    # federt kurz nach
    if f < 146:
        return 90
    return 90 - 90 * (f - 146) / 20                                  # wird aufgestellt


def linker(bild, f):
    """Der Linke: erschrickt, springt, stellt die Flasche auf, steckt die neue Rakete hinein, zündet."""
    w = winkel_bei(f)
    if f < 30:
        mensch(bild, X_LINKER, STEHT, LINKER)
    elif f < 58:
        mensch(bild, X_LINKER, SCHRECK, LINKER)
    elif f < 82:
        x = X_LINKER - round(3 * (f - 58) / 24)
        mensch(bild, x, SPRUNG, LINKER, heben=sprung(f, 70, 12), rechts=f >= 76)
    elif f < 126:
        mensch(bild, 31, SCHRECK if f < 96 else STEHT, LINKER, rechts=f < 116)
    elif f < 146:
        mensch(bild, 31 - round(7 * (f - 126) / 20), STEHT, LINKER, beine=(f // 3) % 2)
    elif f < 166:                                                    # Hand an der Flaschenmündung
        mund = 15 - 2.5 * math.cos(math.radians(w)) + 7.5 * math.sin(math.radians(w))
        mensch(bild, max(16, round(mund + 1.5)), GREIFT_TIEF if w > 55 else GREIFT, LINKER,
               beine=(f // 3) % 2)
    elif f < 176:
        mensch(bild, 16, GREIFT_TIEF, LINKER)
    elif f < 190:
        mensch(bild, 16 - min(3, max(0, (f - 180) // 2)), HEBT if f < 188 else ZUENDET, LINKER)
    elif f < 196:
        mensch(bild, 13 + min(2, (f - 190) // 2), STEHT, LINKER)
    elif f < 206:
        mensch(bild, 15, ZUENDET, LINKER)
        if 198 <= f < 204:                                           # Streichholz
            bild.setze(14, 5, GLUT if f % 2 else GELB)
            bild.setze(14, 4, ORANGE if f % 2 else None)
    elif f < 208:
        mensch(bild, 15, STEHT, LINKER)
    elif f < 248:
        mensch(bild, 15 + round(19 * (f - 208) / 40), STEHT, LINKER, beine=(f // 3) % 2, rechts=True)
    else:
        mensch(bild, X_LINKER, STEHT, LINKER)


def rechte(bild, f):
    """Die Rechte: hält sich die Ohren zu, erschrickt, springt nach rechts, lacht, geht zurück."""
    if f < 33 or f >= 206:
        mensch(bild, X_RECHTE, OHREN, RECHTE)
    elif f < 68:
        mensch(bild, X_RECHTE, SCHRECK, RECHTE)
    elif f < 90:
        x = X_RECHTE + round(4 * (f - 68) / 22)
        mensch(bild, x, SPRUNG, RECHTE, heben=sprung(f, 79, 11), rechts=f >= 82)
    elif f < 108:
        mensch(bild, 51, SCHRECK if f < 100 else STEHT, RECHTE, rechts=True)
    elif f < 126:                                                    # lacht: hüpft auf der Stelle
        mensch(bild, 51, STEHT, RECHTE, heben=(f // 3) % 2)
    elif f < 138:
        mensch(bild, 51 - (f - 126) // 3, STEHT, RECHTE, beine=(f // 3) % 2)
    else:
        mensch(bild, X_RECHTE, STEHT, RECHTE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase in STERNE:                                   # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % 85 < 55 else 0.5))
        for k, halb in enumerate((0, 0, 1, 1, 1, 2, 2, 2, 2)):       # stille Tanne am linken Rand
            bild.rechteck(2 - halb, 4 + k, 2 * halb + 1, 1, TANNE)
        bild.setze(2, 13, HELLBRAUN)
        bild.setze(2, 3, KANTE)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, HANG)
        knall(bild, f)

        w = winkel_bei(f)
        if 166 <= f < 190:                                           # neue Rakete in der Hand
            neue_rakete(bild, f, 15 - min(3, max(0, (f - 180) // 2)))
        if f < 58:
            schub = 0
        elif f < 66:
            schub = (f - 58) * 3 // 8                                # schiebt sich fauchend heraus
        else:
            schub = round(3 + 1.2 * (f - 66) + 0.07 * (f - 66) ** 2)
        flasche(bild, w, f < 90 or f >= 190, schub if f < 90 else 0)
        if f < 58 or f >= 204:
            glut(bild, f, w)
        elif f < 90:
            schweif(bild, f, 23 + schub, f - 58)
        if 44 <= f < 49:                                             # Schneestaub beim Aufschlag
            bild.setze(29 + (f - 44) // 2, 13 - (f - 44), KANTE)
            bild.setze(31 + (f - 44), 13 - (f - 44) // 2, KANTE)
        rauch(bild, f)
        linker(bild, f)
        rechte(bild, f)
        liste.append(bild)
    return liste
