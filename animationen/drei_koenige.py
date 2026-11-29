"""Sternsinger: Nacht in der Wüste. Oben rechts zieht ein großer heller Stern mit langem Schweif
voran (seine Strahlen pulsieren, das Schweifende flackert), darunter reiten die drei Könige in
roten, grünen und blauen Gewändern mit goldenen Kronen auf ihren Kamelen im Gänsemarsch hinterher,
als Silhouetten vor dem Sternenhimmel. Die Kamele gehen im wiegenden Passgang: die Beine greifen
aus, der Rumpf sinkt und hebt sich, der Kopf nickt, die Könige beugen sich im Takt nach vorn. Die
Dünen ziehen unter ihnen durch – hinten dunkelviolett und langsam, vorn nachtblau und schneller –,
und wo die vordere Düne sich aufwölbt, heben sich die Kamele mit dem Sand und senken sich wieder.

Die Kamera reist mit der Karawane: Die vordere Düne zieht in einer Runde um 128 Spalten nach
links (ihr Muster wiederholt sich alle 128 Spalten), die hinteren um 64 (Muster alle 64 Spalten),
der Gang hat 68 Schritte je Runde, alles Blinken hat Perioden, die 255 teilen – darum schließt
die Runde ohne Sprung – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel, zwei Dünen aus je einer Farbe in
langen, flachen Wellen (viele gleiche Nachbarspalten), vier Sterne, die nur zeitweise leuchten,
der Schweif waagerecht in drei Stufen, die Kamele blockig (je zwei gleiche Spalten für Höcker und
Beine, drei für den König) und im Gleichschritt, nur der mittlere ist einen halben Takt versetzt.
Die sandbraunen Kamele sind sehr dunkel gehalten (Braun leuchtet auf den LEDs sonst orange) und
stehen vor dem schwarzblauen Himmel; die Dünen sind nachtblau und violett, nicht sandfarben.
"""
import math

from basis import B, HAUT, HELLBRAUN, Bild, dimmen

NAME = "drei_koenige"
TITEL = "Drei Könige folgen dem Stern"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
VERSATZ = [0, 2, 0]                            # Schrittversatz der drei Kamele im Passgang

HIMMEL = (0, 0, 22)                            # Nachthimmel, einfarbig
FERN = (40, 20, 70)                            # ferne Dünen: dunkles Violett
NAH = (10, 26, 90)                             # nahe Düne: Nachtblau, eine Stufe heller

KAMEL = HELLBRAUN                              # sandbraun, auf den LEDs sehr dunkel halten
KRONE = (255, 185, 0)
GEWAENDER = [(230, 0, 0), (0, 175, 40), (0, 70, 255)]

STERN = (255, 245, 210)
SCHWEIF = [(255, 225, 140), (150, 120, 60), (70, 55, 30)]
STERNE = [(9, 1, 0, 17), (27, 0, 6, 15), (40, 1, 20, 51),
          (62, 6, 9, 17)]                       # x, y, Phase, Periode (teilt 255)

# Kamel mit König (Blick nach rechts), 12 breit; k Kamel, m Gewand. Blockig gezeichnet, damit
# viele Nachbarspalten gleich sind (Höcker und Hinterbeine je zwei gleiche Spalten, der König drei).
RUMPF = ["...mmm....",
         ".kkmmmkk..",
         ".kkmmmkk.k",
         "kkkkkkkkkk",
         ".kkkkkkkk."]
KOPF = ["kk.", "kkk"]                          # Kopf am Hals (Spalten 9–11)
OBEN = ["ccc", "hhh"]                          # Krone und Gesicht des Königs
GERADE = ".kk...kk...."                        # Beine im Stand
WEIT = "kk.....kk..."                          # Beine ausgreifend (Passgang)


def fern_y(x):
    """Ferne Dünen: eine lange Welle je 64 Spalten, Zeilen 9 bis 11."""
    return 10 + round(1.2 * math.sin(2 * math.pi * x / 64))


def nah_y(x):
    """Nahe Düne, auf der die Karawane reitet: ein flacher Buckel je 128 Spalten, Zeilen 12 bis 14."""
    return 13 + round(0.7 * math.sin(2 * math.pi * x / 128))


def stern(bild, f):
    """Großer Stern oben rechts mit Schweif nach hinten (links); er wiegt sich leicht. Der Schweif
    liegt in einer Zeile (gleiche Nachbarspalten), drei Stufen, sein Ende flackert in der Länge."""
    sx = 56 + round(math.sin(2 * math.pi * f / RUNDE))
    sy = 2
    lang = 10 + (0, 1, 0, -1, 0)[(f // 3) % 5]                      # 85 Takte je Runde
    for k in range(lang):
        bild.setze(sx - 2 - k, sy, SCHWEIF[0 if k < 4 else (1 if k < 8 else 2)])
    strahl = (1, 2, 2)[(f // 5) % 3]                                # Strahlen pulsieren (51 Takte)
    for d in range(1, strahl + 1):
        for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
            bild.setze(sx + dx, sy + dy, STERN if d == 1 else SCHWEIF[1])
    bild.setze(sx, sy, (255, 255, 255))


def kamel(bild, x0, boden, schritt, gewand):
    """Kamel mit König; boden = oberste Sandzeile unter den Füßen, schritt 0–3 (Passgang).
    In den Schritten 1 und 3 greifen die Beine aus und der Rumpf sinkt eine Zeile; in Schritt 1
    beugt sich der König nach vorn und das Kamel nickt, in Schritt 3 hebt es den Kopf wieder."""
    tief = schritt % 2
    y0 = boden - 9 + tief                                           # Zeile der Krone
    bild.figur(x0, y0 + 2, RUMPF, {"k": KAMEL, "m": gewand})
    kopf = y0 + 2 - (schritt == 3)                                  # nach dem Nicken hebt er den Kopf
    bild.figur(x0 + 9, kopf, KOPF, {"k": KAMEL})
    bild.rechteck(x0 + 9, kopf + 2, 1, y0 + 4 - kopf - 2, KAMEL)    # Hals
    vor = schritt == 1
    bild.figur(x0 + 3 + vor, y0, OBEN, {"c": KRONE, "h": HAUT})
    if vor:                                                         # Gewand folgt der Beuge
        bild.setze(x0 + 6, y0 + 2, gewand)
    beine = [GERADE, GERADE, GERADE] if not tief else [GERADE, WEIT]
    bild.figur(x0, y0 + 7, beine, {"k": KAMEL})


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                         # Sterne blinken auf und verlöschen
            t = (f + phase) % periode / periode
            if t < 0.55:
                bild.setze(x, y, dimmen(STERN, 0.9 if 0.15 < t < 0.4 else 0.4))
        stern(bild, f)
        # ferne Dünen: in einer Runde um 64 Spalten weiter
        s_fern = round(f * 64 / RUNDE)
        for x in range(B):
            y0 = fern_y(x + s_fern)
            bild.rechteck(x, y0, 1, 16 - y0, FERN)
        # nahe Dünen: in einer Runde um 128 Spalten weiter
        s_nah = round(f * 128 / RUNDE)
        for x in range(B):
            y0 = nah_y(x + s_nah)
            bild.rechteck(x, y0, 1, 16 - y0, NAH)
        # Karawane im Gänsemarsch: 68 Schritte je Runde
        for i, gewand in enumerate(GEWAENDER):
            x0 = 7 + i * 14
            schritt = (f * 68 // RUNDE + VERSATZ[i]) % 4
            boden = nah_y(x0 + 5 + s_nah)
            kamel(bild, x0, boden, schritt, gewand)
        liste.append(bild)
    return liste
