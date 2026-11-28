"""Engelchor: Heilige Nacht auf der Schafweide. Unter fünf Sternen steht der Hirte am Stab bei
seinen drei grasenden Schafen, da sinkt eine Wolke mit drei Engeln vom Himmel herab; ihr Licht
fällt auf die Wiese und überstrahlt die beiden Sterne am Rand. Die Engel singen: erst reihum im
Kanon, dann gemeinsam, wieder im Kanon, und nach einem Atemzug ein langer Schlussakkord mit hellen
Heiligenscheinen – wer singt, wippt hoch, der Mund geht auf, die Flügel heben sich. Goldene Noten
steigen links und rechts am Wolkenrand auf und ziehen in zwei Bögen nach außen über den Himmel, von
der Wolke rieselt funkelnder Sternenstaub und glimmt auf der Wiese nach. Die Schafe heben eins nach
dem anderen den Kopf, der Hirte zeigt hinauf und sinkt aufs Knie. Dann steigt die Wolke wieder auf,
die letzten Noten ziehen aus dem Bild, der Hirte steht auf und schaut ihr nach, die Sterne kommen
zurück, die Schafe grasen weiter – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum drei gleiche, spiegelgleiche Engel im festen Abstand von neun Spalten
(die Wolke darunter wiederholt sich im selben Abstand), drei gleiche Schafe, die drei mittleren
Sterne dort, wo später die Engel sitzen (hinter ihnen kosten sie nichts), die Randsterne nur ohne
Wolke. Eine Note kostet je Bild etwa 12 Bytes, darum nur zwei Spalten breit und höchstens drei je
Bogen; ein Korn Sternenstaub kostet etwa 6 Bytes, darum höchstens sieben in der Luft und vier auf
der Wiese. Wippen, Flügelschlag und Farbwechsel kosten fast nichts. Kein Text.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum sind Hirtenmantel und
Stab sehr dunkel (Helligkeitsstufe 8 und 10 von 31), die Haut ist blass wie HAUT; Kopf und Beine der
Schafe sind grau, weil dunkles Braun mit dem Nachthimmel verschmölze.
"""
import math
import random

from basis import B, GELB, GOLD, HAUT, NACHTBLAU, WEISS, Bild, dimmen

NAME = "engelchor"
TITEL = "Engelchor in der Heiligen Nacht"

RUNDE = 255
KOMMT, DA, GEHT, FORT = 24, 60, 196, 232       # Wolke sinkt herab, ist da, steigt auf, ist fort
SINGT_AB, SINGT_BIS = DA + 4, GEHT - 4         # 128 Bilder Gesang
SCHLUSS = SINGT_BIS - 10                       # Schlussakkord: alle drei zusammen
KNIET_AB, KNIET_BIS = DA + 16, FORT - 4        # der Hirte sinkt aufs Knie und steht wieder auf
LICHT_AN = 38                                  # ab hier ist die Wolke so tief, dass ihr Licht die Wiese trifft

WOLKE_OBEN = (200, 210, 240)
WOLKE = (120, 130, 175)
FLUEGEL = (110, 185, 255)
MUND = (150, 0, 20)
SCHEIN_HELL = (255, 245, 150)                  # Heiligenschein beim Schlussakkord
STERN = (255, 240, 200)
STAUB = [(255, 235, 150), (255, 235, 150), (190, 220, 255)]         # zwei warme Körner, ein kühles
WIESE_KANTE = (20, 95, 30)
WIESE_LICHT = (50, 150, 45)                    # unter der Wolke fällt Licht auf die Wiese
WIESE = (6, 48, 14)
WOLLE = (235, 235, 225)
SCHAF_KOPF = (90, 90, 100)                     # grau: Braun verschmölze mit der Nacht
SCHAF_BEIN = (70, 70, 80)
MANTEL = (66, 26, 2)                           # sehr dunkles Braun (Stufe 8 von 31)
STAB = (82, 38, 6)                             # Stufe 10
HUT = (0, 150, 60)                             # grüner Filzhut
SCHUH = (70, 70, 80)

# Engel, 7 breit und spiegelgleich: g Heiligenschein, h Haut, m Mund, w Kleid, f Flügel.
# Die unterste Zeile steckt in der Wolke.
ENGEL_STILL = ["..ggg..", "..hhh..", "..hhh..", "ffwwwff", ".fwwwf."]              # ab Zeile 1
ENGEL_SINGT = ["..ggg..", "f.hhh.f", "ffhmhff", ".fwwwf.", "..www..", "..www.."]   # ab Zeile 0
ENGEL_FARBEN = {"g": GELB, "h": HAUT, "m": MUND, "w": WEISS, "f": FLUEGEL}
ENGEL_X = (20, 29, 38)
# Wolke: Zeile, Stücke (von, bis), Farbe; unten drei Bäusche, je einer unter jedem Engel
WOLKENFORM = [(5, [(18, 46)], WOLKE_OBEN), (6, [(17, 47)], WOLKE_OBEN), (7, [(17, 47)], WOLKE),
              (8, [(19, 26), (29, 35), (38, 45)], WOLKE)]
WOLKE_HOCH = 9                                 # so viele Zeilen über dem Bildrand ist sie verschwunden
STERNE = [(23, 3, 0, 51), (41, 2, 20, 85), (32, 4, 40, 51)]          # x, y, Phase, Periode (teilen 255)
RANDSTERNE = [(7, 2, 10, 85), (55, 1, 30, 51)]

# Schaf 7×5 (Blick nach rechts): w Wolle, k Kopf, l Beine
SCHAF_STEHT = [".wwww..", "wwwwwkk", "wwwwwk.", ".wwww..", ".l..l.."]
SCHAF_GRAST = [".wwww..", "wwwww..", "wwwwwk.", ".wwwwkk", ".l..l.."]
SCHAF_HOCH = [".wwww.k", "wwwwwkk", "wwwww..", ".wwww..", ".l..l.."]
SCHAF_FARBEN = {"w": WOLLE, "k": SCHAF_KOPF, "l": SCHAF_BEIN}
SCHAFE = [(10, True), (48, False), (57, False)]                      # x, Blick nach rechts

# Hirte (Blick nach rechts), Zeilen 6 bis 13: c Stab, t Hut, h Haut, u Mantel, b Schuhe
HIRTE_STEHT = ["cc.ttt.", ".c.hhh.", ".chuuu.", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.bbb."]
HIRTE_ZEIGT = ["cc.ttt.h", ".c.hhhu.", ".chuuu..", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.bbb."]
HIRTE_SINKT = ["cc.....", ".c.ttt.", ".c.hhh.", ".chuuu.", ".c.uuu.", ".c.uuu.", ".c.uuuu", ".c.bbb."]
HIRTE_KNIET = ["cc.....", ".c.....", ".c.ttt.", ".c.hhh.", ".chuuuh", ".c.uuu.", ".c.uuuu", ".c.uuuu"]
HIRTE_FARBEN = {"c": STAB, "t": HUT, "h": HAUT, "u": MANTEL, "b": SCHUH}
HIRTE_X = 1

NOTE = [".n", ".n", "nn", "nn"]
NOTEN_TAKT = 12                                # Bilder zwischen zwei Noten einer Seite
NOTEN_WEG = 18                                 # Spalten vom Wolkenrand bis aus dem Bild
NOTEN_GIPFEL = 7                               # nach so vielen Spalten ist der Bogen ganz oben
STAUB_TAKT = 3                                 # alle drei Bilder ein neues Korn
STAUB_FALL = 20                                # Bilder von der Wolke bis zur Wiese (fünf Zeilen)
STAUB_GLIMMT = 12                              # so lange glimmt ein Korn auf der Wiese nach


def wolke_ab(f):
    """Versatz der Wolke nach oben: 0 = unten, -WOLKE_HOCH = über dem Bildrand. Sie bremst beim
    Herabsinken sanft ab und steigt ebenso an."""
    if f < KOMMT or f >= FORT:
        return -WOLKE_HOCH
    if f < DA:
        return -round(WOLKE_HOCH * ((DA - f) / (DA - KOMMT)) ** 1.5)
    if f < GEHT:
        return 0
    return -round(WOLKE_HOCH * ((f - GEHT) / (FORT - GEHT)) ** 1.5)


def singt(f, i):
    """Engel i wippt hoch und singt: Kanon von links nach rechts, gemeinsam, wieder Kanon,
    Atemholen, Schlussakkord."""
    u = f - SINGT_AB
    if not 0 <= u < SINGT_BIS - SINGT_AB:
        return False
    if 32 <= u < 64:                                                 # gemeinsam
        return (u // 8) % 2 == 0
    if u >= 112:                                                     # Atemholen, dann Schlussakkord
        return f >= SCHLUSS
    return ((u - 4 * i) // 8) % 2 == 0                               # Kanon: jeder vier Bilder später


def bogen_y(weg):
    """Oberste Zeile einer Note auf dem Notenbogen: am Wolkenrand steil hinauf (von Zeile 4 auf 0),
    dann sanft nach außen wieder hinab (bis Zeile 2; über dem Hirtenstab bleibt eine Zeile frei)."""
    if weg < NOTEN_GIPFEL:
        return round(4 * (1 - math.sin(math.pi / 2 * weg / NOTEN_GIPFEL)))
    return round(2 * (1 - math.cos(math.pi / 2 * (weg - NOTEN_GIPFEL) / (NOTEN_WEG - 1 - NOTEN_GIPFEL))))


def noten(bild, f):
    """Notenbögen: Links und rechts der Wolke steigen im Wechsel Noten auf und ziehen im Bogen
    nach außen aus dem Bild; die letzten sind fort, bevor der Hirte wieder aufsteht."""
    for seite in (-1, 1):
        beginn = SINGT_AB + 2 + (NOTEN_TAKT // 2 if seite > 0 else 0)
        for n, start in enumerate(range(beginn, SINGT_BIS, NOTEN_TAKT)):
            weg = (f - start) // 2                                   # Spalten vom Wolkenrand nach außen
            if 0 <= weg < NOTEN_WEG:
                x = 15 - weg if seite < 0 else 48 + weg
                bild.figur(x, bogen_y(weg), NOTE, {"n": GELB if n % 2 else GOLD})


def koerner():
    """Sternenstaub: (Beginn, Spalte, Farbe) je Korn; jedes fällt mindestens drei Spalten neben
    den vier vorigen, damit es gleichmäßig rieselt."""
    z = random.Random(68)
    liste, letzte = [], []
    for n, beginn in enumerate(range(DA - 4, GEHT + 4, STAUB_TAKT)):
        x = z.randrange(20, 45)
        while any(abs(x - v) < 3 for v in letzte):
            x = z.randrange(20, 45)
        letzte = letzte[-3:] + [x]
        liste.append((beginn, x, STAUB[n % 3]))
    return liste


KOERNER = koerner()


def staub(bild, f):
    """Sternenstaub rieselt von der Wolke (fünf Zeilen in 20 Bildern), funkelt dabei und glimmt
    auf der Wiese kurz nach."""
    for beginn, x, farbe in KOERNER:
        t = f - beginn
        if 0 <= t < STAUB_FALL:
            y = 9 + max(wolke_ab(beginn) + t // 4, wolke_ab(f))      # nie in der noch sinkenden Wolke
            bild.setze(x, y, farbe if (t // 3) % 2 == 0 else dimmen(farbe, 0.5))
        elif t < STAUB_FALL + STAUB_GLIMMT and t >= STAUB_FALL:
            bild.setze(x, 14, farbe if t < STAUB_FALL + STAUB_GLIMMT // 2 else dimmen(farbe, 0.5))


def sterne(bild, f):
    """Drei Sterne in der Mitte (dort sitzen später die Engel) und zwei am Rand; die am Rand
    verblassen, solange das Himmelslicht da ist. Alle funkeln langsam."""
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    if f < LICHT_AN + 4 or f >= FORT:
        blass = f >= LICHT_AN and f < FORT + 4                       # vier Bilder halbhell, dann aus (und zurück)
        for x, y, phase, periode in RANDSTERNE:
            hell = (f + phase) % periode < periode * 0.6 and not blass
            bild.setze(x, y, dimmen(STERN, 1.0 if hell else 0.5))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        sterne(bild, f)
        bild.rechteck(0, 14, B, 1, WIESE_KANTE)
        bild.rechteck(0, 15, B, 1, WIESE)
        ab = wolke_ab(f)
        if ab > -WOLKE_HOCH:                                         # Wolke mit den drei Engeln
            if LICHT_AN <= f and ab > -5:
                bild.rechteck(19, 14, 27, 1, WIESE_LICHT)
            for zeile, stuecke, farbe in WOLKENFORM:
                for von, bis in stuecke:
                    bild.rechteck(von, zeile + ab, bis - von + 1, 1, farbe)
            farben = ENGEL_FARBEN
            if SCHLUSS <= f < SINGT_BIS:                             # Schlussakkord: die Heiligenscheine strahlen
                farben = {**ENGEL_FARBEN, "g": SCHEIN_HELL}
            for i, x in enumerate(ENGEL_X):
                if singt(f, i):
                    bild.figur(x, ab, ENGEL_SINGT, farben)
                else:
                    bild.figur(x, 1 + ab, ENGEL_STILL, farben)
        noten(bild, f)
        staub(bild, f)
        # Schafe: grasen und kauen; solange die Wolke da ist, schauen sie hinauf
        for i, (x, rechts) in enumerate(SCHAFE):
            hoch_ab, hoch_bis = KOMMT + 6 + 4 * i, FORT + 4 + 3 * i   # eins nach dem anderen
            u = (f - FORT - 15) % RUNDE                              # läuft über den Rundenwechsel weiter
            if hoch_ab <= f < hoch_bis:
                figur = SCHAF_HOCH
            elif hoch_ab - 3 <= f < hoch_bis + 5 or 6 + 8 * i <= u < 13 + 8 * i:
                figur = SCHAF_STEHT                                  # merkt auf, senkt den Kopf wieder, kaut
            else:
                figur = SCHAF_GRAST
            bild.figur(x, 9, figur, SCHAF_FARBEN, spiegeln=not rechts)
        # Hirte: steht am Stab, zeigt hinauf, kniet beim Gesang, schaut der Wolke nach
        if KNIET_AB + 3 <= f < KNIET_BIS - 3:
            figur = HIRTE_KNIET
        elif KNIET_AB <= f < KNIET_BIS:
            figur = HIRTE_SINKT
        elif KOMMT + 10 <= f < FORT + 10:
            figur = HIRTE_ZEIGT
        else:
            figur = HIRTE_STEHT
        bild.figur(HIRTE_X, 6, figur, HIRTE_FARBEN)
        liste.append(bild)
    return liste
