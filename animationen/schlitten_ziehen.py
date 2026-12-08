"""Schlitten ziehen: In der Abenddämmerung zieht Papa seine beiden Kinder auf dem Holzschlitten am
Waldrand entlang. Die Kinder winken ihn voran, er wird langsamer, beugt sich immer tiefer und bleibt
schließlich schnaufend stehen, die Hände auf den Knien. Die Kinder springen ab und winken ihn her,
Papa schlurft zurück und lässt sich auf den Schlitten plumpsen – jetzt schieben die Kinder, erst
mühsam, dann immer schneller, und Papa reißt die Arme hoch. Kein Text – 255 Bilder.

0–103    Papa zieht von links herein, die Schritte werden langsamer, Atemwolken
104–131  er steht gebückt und schnauft; die Kinder springen nach hinten ab
132–157  Papa schlurft zurück und plumpst auf den Schlitten
158–167  die Kinder jubeln
168–247  sie schieben, der Schlitten fährt schneller werdend rechts hinaus
248–254  der Weg ist leer

Die Runde schließt ohne Sprung: In Bild 0 ist der Zug noch links außerhalb, am Schluss rechts
hinaus; der Hintergrund ändert sich nie.

Neu gezeichnet (08.12.2026): größere Figuren (Papa elf, die Kinder acht und sieben Zeilen hoch),
dunkler Abendhimmel statt hellem Tag, damit die Figuren die Farbe tragen. Sparsam: Himmel, Waldsaum
und Schnee sind waagerechte Bänder, drei gleiche Fichten im gleichen Abstand, waagerechtes Seil,
zwei Sterne, kein Schneefall. Die Beine stehen vor dem Schnee (dunkel auf hell), die Oberkörper vor
dem Himmel; das Holz des Schlittens ist nach der Braun-Regel sehr dunkel und liegt ganz vor dem Schnee.
"""
from basis import B, BRAUN, GELB, HAUT, PINK, ROT, WEISS, Bild

NAME = "schlitten_ziehen"
TITEL = "Papa zieht den Schlitten"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (0, 6, 40)                            # Abenddämmerung, dunkel (große Fläche)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
WALD = (0, 52, 26)                             # Waldsaum und Fichten hinten
KANTE = (190, 200, 235)                        # Oberkante des Schnees
SCHNEE = (78, 90, 140)                         # Schneefläche gedämpft
HOLZ = (66, 38, 9)                             # Sitz des Schlittens
SEIL = (255, 90, 0)
AUGE = (40, 20, 10)
STIEFEL = (0, 0, 0)
HAUCH = [(210, 220, 240), (130, 140, 170), (70, 78, 105)]            # Atemwolke: hell, mittel, fast weg

STERNE = [(12, 1), (45, 1)]                    # zwei, in einer Zeile (billig)
FICHTEN = (5, 19, 33)                          # gleiche Form, gleicher Abstand
MOND_X = 57
BODEN = 14                                     # Zeile der Füße und der Kufe
SITZ = 11                                      # Zeile, auf der man auf dem Schlitten sitzt

# ── Ablauf ─────────────────────────────────────────────────────────
ZIEHEN_BIS = 104                               # bis hierhin zieht Papa
ZURUECK_AB, ZURUECK_BIS = 132, 156             # schlurft zum Schlitten
SITZT_AB = 158                                 # ist auf den Schlitten geplumpst
SCHIEBEN_AB = 168
JUBEL_AB = 198                                 # Papa reißt die Arme hoch
SX_START, SX_HALT, SX_ENDE = -26, 20, 80       # linke Kante des Schlittens
ABSPRUNG = (108, 114)                          # hinteres, vorderes Kind
SPRUNG = 11                                    # Bilder je Sprung

PAPA = {"m": ROT, "o": WEISS, "h": HAUT, "a": AUGE, "s": (255, 120, 0), "j": (0, 110, 255),
        "g": ROT, "b": (25, 30, 90), "f": STIEFEL}
# Kinder: hinten das große (sitzt hinten, schiebt später das kleine), vorn das kleine
KINDER = [{"m": PINK, "h": HAUT, "a": AUGE, "s": GELB, "j": (0, 190, 70), "g": GELB, "b": (0, 50, 170)},
          {"m": GELB, "h": HAUT, "a": AUGE, "s": (0, 220, 220), "j": (200, 40, 255), "g": (0, 220, 220),
           "b": (150, 0, 60)}]

# ── Papa (Blick nach rechts), 8 breit, 11 hoch; g Handschuh, o Bommel ───
# zieht: die Hand hinten (Spalte 0) hält das Seil
ZIEHT = [["...ommm.", "....mmm.", "....hha.", "....hhh.", "...sss..", "...jjj..", "..jjjj..", "gjj.jj..",
          "...bbb..", "..bb.bb.", ".ff...ff"],
         ["...ommm.", "....mmm.", "....hha.", "....hhh.", "...sss..", "...jjj..", "..jjjj..", "gjj.jj..",
          "...bbb..", "...bbb..", "...fff.."]]
# müde: Kopf tiefer und weiter vorn
MUEDE = [["........", "....ommm", ".....mmm", ".....hha", "....shhh", "...jjjs.", "..jjjj..", "gjj.jj..",
          "...bbb..", "..bb.bb.", ".ff...ff"],
         ["........", "....ommm", ".....mmm", ".....hha", "....shhh", "...jjjs.", "..jjjj..", "gjj.jj..",
          "...bbb..", "...bbb..", "...fff.."]]
# steht gebückt, Hände auf den Knien; atmet (Kopf eine Zeile auf und ab)
SCHNAUFT = [["........", "........", "....ommm", ".....mmm", "..jjjhha", ".jjjjhhh", ".jjj.js.", ".bbb.j..",
             ".bbb.g..", ".bb.bb..", ".ff.ff.."],
            ["........", "....ommm", ".....mmm", "..jjjhha", ".jjjjhhh", ".jjjjjs.", ".jjj.j..", ".bbb.j..",
             ".bbb.g..", ".bb.bb..", ".ff.ff.."]]
# schlurft (wird gespiegelt gezeichnet: Blick nach links), ein Arm hängt
SCHLURFT = [["........", "....ommm", ".....mmm", ".....hha", "....shhh", "...jjjs.", "...jjjj.", "...jj.g.",
             "...bbb..", "..bb.bb.", ".ff...ff"],
            ["........", "....ommm", ".....mmm", ".....hha", "....shhh", "...jjjs.", "...jjjj.", "...jj.g.",
             "...bbb..", "...bbb..", "...fff.."]]
# auf dem Schlitten, 8 hoch: erschöpft zusammengesunken, dann jubelnd mit beiden Armen
ERSCHOEPFT = ["........", "..ommm..", "...mmm..", "...hha..", "..shhh..", ".jjjs...", ".jjjjg.f", ".bbbbbbf"]
JUBELT = [[".ommm...", "g.mmm.g.", ".jhhaj..", "..hhh...", "..sss...", "..jjj...", "..jjj..f", ".bbbbbbf"],
          [".ommm...", "..mmm...", "g.hha.g.", ".jhhhj..", "..sss...", "..jjj...", "..jjj..f", ".bbbbbbf"]]

# ── Kinder (Blick nach rechts); dem kleinen fehlt eine Jackenzeile ─
K_SITZT = [".mmm..", ".mmm..", ".hha..", ".sss..", ".jjj..", ".jjjbb"]            # Zeile 4 fehlt beim kleinen
K_HUE = [".mmm..", ".mmm..", ".hha.g", ".sssj.", ".jjj..", ".jjjbb"]              # Arm nach vorn: voran!
K_STEHT = [".mmm.", ".mmm.", ".hha.", ".sss.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]  # Zeile 5 fehlt beim kleinen
K_WINKT = [".mmm.", ".mmmg", ".hhaj", ".sssj", ".jjj.", ".jjj.", ".bbb.", ".b.b."]
K_JUBELT = ["gmmmg", "jmmmj", ".hha.", ".sss.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]
K_SCHIEBT = [["..mmm.", "..mmm.", "..hha.", "..sss.", ".jjjjg", ".jjj..", ".bbb..", "b..b.."],
             ["..mmm.", "..mmm.", "..hha.", "..sss.", ".jjjjg", ".jjj..", ".bbb..", ".b.b.."]]


def stelle(bild, x0, unten, zeilen, farben, spiegeln=False, ohne=None):
    """Zeichnet die Figur so, dass ihre unterste Zeile auf `unten` liegt; `ohne` lässt eine Zeile weg."""
    if ohne is not None:
        zeilen = zeilen[:ohne] + zeilen[ohne + 1:]
    bild.figur(x0, unten - len(zeilen) + 1, zeilen, farben, spiegeln)


def hintergrund(bild):
    for x, y in STERNE:
        bild.setze(x, y, STERN)
    bild.kreis(MOND_X, 3, 2, MOND)
    bild.rechteck(0, 8, B, 2, WALD)                                  # Waldsaum
    for x in FICHTEN:                                                # Fichten: alle zwei Zeilen breiter
        for k in range(5):
            halb = (k + 1) // 2
            bild.rechteck(x - halb, 3 + k, 2 * halb + 1, 1, WALD)
    bild.rechteck(0, 10, B, 1, KANTE)
    bild.rechteck(0, 11, B, 5, SCHNEE)


def schlitten(bild, sx):
    bild.rechteck(sx, 12, 11, 1, HOLZ)                               # Sitz
    bild.setze(sx + 1, 13, BRAUN)                                    # Streben
    bild.setze(sx + 9, 13, BRAUN)
    bild.rechteck(sx, BODEN, 11, 1, BRAUN)                           # Kufe, vorn zum Horn hochgebogen
    bild.setze(sx + 11, 13, BRAUN)
    bild.rechteck(sx + 12, 11, 1, 2, BRAUN)


def hauch(bild, x, y, alter, richtung=1, gross=False):
    """Atemwolke vor dem Mund (x, y): steigt schräg auf und verblasst in drei Stufen."""
    stufe = alter // 3
    if not 0 <= stufe <= 2:
        return
    farbe = HAUCH[stufe]
    bild.setze(x + richtung * (1 + stufe), y - stufe, farbe)
    if stufe or gross:
        bild.setze(x + richtung * (2 + stufe), y - stufe, farbe)
    if gross and stufe == 1:
        bild.setze(x + richtung * 3, y - 2, farbe)


def schlitten_x(f):
    """Linke Kante des Schlittens und zurückgelegter Weg (für den Schritt)."""
    if f < ZIEHEN_BIS:                                               # gezogen: immer langsamer
        weg = (SX_HALT - SX_START) * (1 - (1 - f / ZIEHEN_BIS) ** 1.8)
        return SX_START + round(weg), weg
    if f < SCHIEBEN_AB:
        return SX_HALT, 0
    weg = (SX_ENDE - SX_HALT) * ((f - SCHIEBEN_AB) / (250 - SCHIEBEN_AB)) ** 1.8   # geschoben: immer schneller
    return SX_HALT + round(weg), weg


def kinder(bild, f, sx):
    for i, farben in enumerate(KINDER):
        klein = i == 1
        sitz_x, steh_x, ab = sx + (0, 5)[i], sx + (-11, -6)[i], ABSPRUNG[i]
        if f < ab:                                                   # auf dem Schlitten
            hue = f < ZIEHEN_BIS and (f // 6 + i) % 2 == 0           # abwechselnd: voran!
            stelle(bild, sitz_x, SITZ, K_HUE if hue else K_SITZT, farben, ohne=4 if klein else None)
            continue
        ohne = 5 if klein else None
        if f < ab + SPRUNG:                                          # Sprung nach hinten hinunter
            t = (f - ab + 1) / SPRUNG
            x = round(sitz_x + (steh_x - sitz_x) * t)
            y = round(SITZ - 12 * t * (1 - t) + (BODEN - SITZ) * t)
            stelle(bild, x, y, K_JUBELT, farben, spiegeln=True, ohne=ohne)
        elif f < SITZT_AB:                                           # wartet, winkt Papa her
            winkt = f >= 126 and (f // 5 + i) % 2 == 0
            stelle(bild, steh_x, BODEN, K_WINKT if winkt else K_STEHT, farben, ohne=ohne)
        elif f < SCHIEBEN_AB:                                        # jubelt
            jubel = (f // 3 + i) % 2 == 0
            stelle(bild, steh_x, BODEN, K_JUBELT if jubel else K_STEHT, farben, ohne=ohne)
        else:                                                        # schiebt: das große das kleine
            stelle(bild, steh_x + (1 - i), BODEN, K_SCHIEBT[(f // 3 + i) % 2], farben, ohne=ohne)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        hintergrund(bild)
        sx, weg = schlitten_x(f)
        if f < ZIEHEN_BIS:                                           # ── Papa zieht ──
            px = sx + 18
            muede = f >= 52
            stelle(bild, px, BODEN, (MUEDE if muede else ZIEHT)[int(weg / 2.5) % 2], PAPA)
            bild.rechteck(sx + 13, 11, 5, 1, SEIL)
            if f >= 40:                                              # Atemwolken, sobald er langsamer wird
                hauch(bild, px + (7 if muede else 6), 8 if muede else 7, (f - 40) % 14)
            schlitten(bild, sx)
        elif f < ZURUECK_AB:                                         # ── steht und schnauft ──
            px = sx + 18
            hoch = (f - ZIEHEN_BIS) // 5 % 2
            stelle(bild, px, BODEN, SCHNAUFT[hoch], PAPA)
            hauch(bild, px + 7, 9 - hoch, (f - ZIEHEN_BIS) % 10, gross=True)
            schlitten(bild, sx)
        elif f < ZURUECK_BIS:                                        # ── schlurft zurück ──
            t = (f - ZURUECK_AB) / (ZURUECK_BIS - ZURUECK_AB - 1)
            px = round(sx + 19 - 15 * t)
            stelle(bild, px, BODEN, SCHLURFT[(f // 4) % 2], PAPA, spiegeln=True)
            hauch(bild, px, 8, (f - ZURUECK_AB) % 12, richtung=-1)
            schlitten(bild, sx)                                      # steigt hinter dem Schlitten hinüber
        else:                                                        # ── sitzt auf dem Schlitten ──
            schlitten(bild, sx)
            px = sx + 1
            if f < JUBEL_AB:
                stelle(bild, px, SITZ - (f < SITZT_AB), ERSCHOEPFT, PAPA)
                if f >= SITZT_AB:
                    hauch(bild, px + 5, 8, (f - SITZT_AB) % 13)
            else:
                stelle(bild, px, SITZ, JUBELT[(f // 5) % 2], PAPA)
            if SITZT_AB <= f < SITZT_AB + 4:                         # Schnee stäubt beim Plumpsen
                bild.setze(sx + 13, 13, KANTE)
                bild.setze(sx + 14, 14 - (f - SITZT_AB) // 2, KANTE)
        if ZIEHEN_BIS <= f < ZURUECK_BIS:                            # Seil liegt im Schnee
            bild.setze(sx + 13, 12, SEIL)
            bild.setze(sx + 14, 13, SEIL)
            bild.rechteck(sx + 15, BODEN, 4, 1, SEIL)
        elif f >= ZURUECK_BIS:                                       # Papa hält es wie Zügel
            bild.rechteck(sx + 9, 11, 3, 1, SEIL)
        kinder(bild, f, sx)
        liste.append(bild)
    return liste
