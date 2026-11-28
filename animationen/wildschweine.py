"""Wildschweine: Wintertag im kahlen Eichenwald, dunkle Stämme vor dem blauen Himmel, davor das
Schneefeld. Eine Bache trabt von links herein, drei gestreifte Frischlinge hinterdrein. Sie wühlen
im Schnee nach Eicheln: Rüssel in den Schnee, der Schnee stiebt, eine Eichel springt heraus und
wird gefressen, die aufgewühlten Stellen bleiben dunkel zurück. Der letzte Frischling schleudert
seine Eichel im hohen Bogen hinter sich, rennt ihr nach, frisst sie, flitzt zurück – stolpert und
purzelt kopfüber durch den Schnee, bleibt auf dem Rücken liegen und strampelt (sein Geschwister
macht vor Schreck einen Satz), rappelt sich auf und schüttelt sich. Dann kommt von links der Keiler
mit weißen Hauern angetrabt, die Bache hebt den Kopf, und alle traben nach rechts weiter – 255
Bilder, die Runde schließt ohne Sprung (erstes und letztes Bild zeigen denselben leeren Wald).

Das Fell der Großen ist grau-schwarz (kein Braun, das auf den LEDs orange leuchtet) und steht
überall vor dem helleren Schneefeld, nie vor den dunklen Stämmen. Die Frischlinge sind dunkelbraun
mit hellen Längsstreifen.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel und Schnee in waagerechten Streifen; die Bäume
enden über den Tieren und stehen in den Lücken zwischen den wühlenden Tieren (Stämme über ihnen
kosteten 12 KB mehr), die Eiche mit der Astgabel links auf dem freien Platz; einfache Stämme ohne
Wurzel und Ast. Alle Frischlinge aus denselben Figuren (auch der Purzelbaum ist die gedrehte
Figur), Rumpf der Großen mit vielen gleichen Spalten, kein Schneefall.

2–50     die Bache trabt herein (43 am Platz), die drei Frischlinge hüpfen hinterdrein (45, 47, 50)
43–190   alle wühlen: Rüssel schiebt, Schnee stiebt, Eichel springt heraus, wird gefressen, kauen
110      der dritte Frischling schleudert seine Eichel nach hinten, rennt ihr nach (115–120), frisst
134–148  flitzt zurück, stolpert (137), purzelt anderthalbmal und landet auf dem Rücken (147: der
         Nachbar macht einen Satz, die Bache hebt den Kopf), strampelt bis 159
160–170  rappelt sich auf und schüttelt sich, wühlt weiter
190      die Bache horcht auf, 196 trabt sie los, die Frischlinge 199, 202, 205 hinterher
198–251  der Keiler trabt als Letzter quer durchs Bild; ab 242 verwehen die aufgewühlten Stellen
252–1    leerer Wald
"""
import math

from basis import B, WEISS, Bild, mischen

NAME = "wildschweine"
TITEL = "Wildschweine wühlen nach Eicheln"

HIMMEL = [(10, 30, 100)] * 3 + [(30, 65, 140)] * 2       # Zeilen 0–4, zum Horizont heller
STAMM = (33, 11, 0)
SCHNEE_FERN = (150, 162, 210)                  # heller Streifen am Waldrand
SCHNEE = (76, 88, 138)                         # Schneefeld (große Fläche gedämpft)
FELL = (50, 50, 60)                            # grau-schwarz, sehr dunkel
LAUF = (24, 24, 30)
KAMM = (100, 100, 112)                         # Borstenkamm über den Schultern
RUESSEL = (120, 84, 90)
AUGE = (190, 170, 130)
F_FELL = (75, 36, 6)                           # Frischling: auf den LEDs Braun
F_STREIF = (225, 200, 150)                     # helle Längsstreifen
F_LAUF = (40, 18, 4)
EICHEL = (235, 150, 20)
STAUB = (190, 200, 235)                        # stiebender Schnee
ERDE = (40, 20, 6)                             # aufgewühlter Boden

FUSS = 14                                      # hier stehen die Klauen
TEMPO = 1.5                                    # Trab, Spalten je Bild

# Bäume (Zeilen 0–6, die Tiere stehen darunter): Eiche mit Astgabel und Wurzelanlauf links auf dem
# freien Platz, einfache Stämme in den Lücken zwischen den wühlenden Tieren, dünne weiter hinten
EICHE = ["t...ttt..t", ".t..ttt.t.", "..t.tttt..", "...tttt...", "....ttt...", "....ttt...", "...ttttt.."]
STAMM2 = ["tt"] * 7
DUENN = ["t"] * 5
BAEUME = [(0, EICHE), (23, STAMM2), (34, DUENN), (45, STAMM2), (56, DUENN), (62, STAMM2)]    # linke Kante, Figur

# Bache (Blick nach rechts): linke zehn Spalten Rumpf und Läufe, rechte fünf der Kopf
RUMPF = [".....kkkk.", "...fffffff", ".fffffffff", ".fffffffff", ".fffffffff", ".fffffffff"]
RUMPF_KEILER = ["....kkkkk.", "...fffffff", "..ffffffff"] + RUMPF[2:]       # höherer Widerrist
LAEUFE = {"steht": [".dd....dd.", ".dd....dd."],
          "weit": [".dd....dd.", "d..d..d..d"],
          "eng": [".dd....dd.", "..d....d.."]}
KOPF = {"vor": ["e....", "f....", "ff...", "faff.", "ffffs", "ff...", ".....", "....."],
        "kaut": ["e....", "f....", "ff...", "faff.", "ffffs", "fff..", ".....", "....."],
        "hoch": ["e....", "ff...", "faff.", "ffffs", "ff...", "f....", ".....", "....."],
        "unten": [".....", "e....", "f....", "ff...", "fff..", "faff.", ".fff.", "..fss"],
        "schiebt": [".....", "e....", "f....", "ff...", "fff..", "fafff", ".ffss", "....."],
        "keiler": [".....", "e....", "f....", "ff...", "fafw.", "ffwfs", "ff...", ".....", "....."]}
SAU_FARBEN = {"f": FELL, "k": KAMM, "t": FELL, "d": LAUF, "e": LAUF, "a": AUGE, "s": RUESSEL, "w": WEISS}

# Frischling (Blick nach rechts): b Fell, c Streifen, d Läufe
F_LEIB = [".bbbbb..", "bccccbe.", "bbbbbbab", "bcccbbbs"]
F_STEHT = F_LEIB + [".d..d..."]
F_WEIT = F_LEIB + ["d....d.."]
F_ENG = F_LEIB + ["..dd...."]
F_WUEHLT = [".bbbbb..", "bccccb..", "bbbbbbe.", "bcccbbab", ".d..d.bs"]
F_SCHIEBT = [".bbbbb...", "bccccb...", "bbbbbbbe.", "bcccbbbab", ".d..d..bs"]
F_FARBEN = {"b": F_FELL, "c": F_STREIF, "d": F_LAUF, "e": F_LAUF, "a": (0, 0, 0), "s": RUESSEL}

# ── Ablauf ─────────────────────────────────────────────────────────
A_HEIM, A_AN, A_HORCHT, A_AB = 47, 43, 190, 196
FRISCH = [(36, 45, 199, 10), (25, 47, 202, 24)]         # Heim-Spalte, Ankunft, Aufbruch, Takt-Versatz
F3_HEIM, F3_AN, F3_AB = 14, 50, 205
WURF = 110                                     # der dritte Frischling schleudert seine Eichel
PLUMPS = WURF + 37                             # … und landet nach dem Purzelbaum auf dem Rücken
B_KOMMT = 198                                  # der Keiler
FLECKEN = [(60, 50), (43, 54), (32, 58), (21, 62)]       # aufgewühlte Stellen: Spalte, ab Bild
VERWEHT = 242                                  # ab hier verblassen sie


def sau(kopf, laeufe="steht", schwanz=3):
    """Bache aus Rumpf, Läufen und Kopf; schwanz = Zeile des Schwanzes (2 hoch, 3 gerade, 4 hängt)."""
    zeilen = [a + b for a, b in zip(RUMPF + LAEUFE[laeufe], KOPF[kopf])]
    zeilen[schwanz] = "t" + zeilen[schwanz][1:]
    return zeilen


def drehen(zeilen, viertel):
    """Dreht die Figur um viertel × 90° im Uhrzeigersinn."""
    for _ in range(viertel % 4):
        zeilen = ["".join(s) for s in zip(*zeilen[::-1])]
    return zeilen


def zeichne(bild, x, zeilen, farben, links=False, hoch=0):
    """Figur mit den Klauen auf FUSS; x = linke Kante."""
    bild.figur(math.floor(x + 0.5), FUSS + 1 - len(zeilen) - hoch, zeilen, farben, spiegeln=links)


def trab(f):
    return "weit" if (f // 2) % 2 else "eng"


def f_trab(f):
    return F_WEIT if (f // 2) % 2 else F_ENG


def schneestaub(bild, x, f):
    """Schnee stiebt hinter den Hinterläufen der trabenden Großen."""
    bild.setze(math.floor(x + 0.5) - 1 - f % 2, FUSS - f % 2, STAUB)


def landschaft(bild, f):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    bild.rechteck(0, 5, B, 2, SCHNEE_FERN)
    bild.rechteck(0, 7, B, 9, SCHNEE)
    for x, zeilen in BAEUME:
        bild.figur(x, 0, zeilen, {"t": STAMM})
    for x, ab in FLECKEN:                                            # aufgewühlte Stellen bleiben liegen
        if ab <= f < VERWEHT + 8:
            farbe = ERDE if f < VERWEHT else mischen(ERDE, SCHNEE, 0.4 if f < VERWEHT + 4 else 0.75)
            bild.rechteck(x, 15, 3, 1, farbe)


def bache(bild, f):
    x = A_HEIM
    if f < A_AN:                                                     # trabt herein
        x = A_HEIM - TEMPO * (A_AN - f)
        zeichne(bild, x, sau("vor", trab(f), 2), SAU_FARBEN)
        schneestaub(bild, x, f)
    elif PLUMPS <= f < PLUMPS + 8:                                   # horcht auf, als der Kleine purzelt
        zeichne(bild, x, sau("hoch"), SAU_FARBEN)
    elif f < A_HORCHT:
        u = (f - A_AN) % 40
        schwanz = 3 + (f // 3) % 2                                   # wedelt beim Wühlen
        if u < 18:                                                   # schiebt den Rüssel durch den Schnee
            schiebt = (u // 3) % 2
            zeichne(bild, x, sau("schiebt" if schiebt else "unten", schwanz=schwanz), SAU_FARBEN)
            if schiebt:                                              # Schnee stiebt vom Rüssel
                bild.setze(x + 15, FUSS - 2 - u % 2, STAUB)
                bild.setze(x + 16, FUSS - 4 + u % 3, STAUB)
        elif u < 22:                                                 # nimmt die Eichel auf
            zeichne(bild, x, sau("unten", schwanz=schwanz), SAU_FARBEN)
        elif u < 34:                                                 # kaut
            zeichne(bild, x, sau("kaut" if (u // 2) % 2 else "vor"), SAU_FARBEN)
        else:
            zeichne(bild, x, sau("vor"), SAU_FARBEN)
        if 12 <= u < 20:                                             # die Eichel springt heraus
            bild.setze(x + 15, FUSS - (0, 2, 3, 2, 0, 0, 0, 0)[u - 12], EICHEL)
    elif f < A_AB:                                                   # der Keiler kommt: Kopf hoch
        zeichne(bild, x, sau("hoch", schwanz=2), SAU_FARBEN)
    else:                                                            # … und weiter
        x = A_HEIM + TEMPO * (f - A_AB)
        zeichne(bild, x, sau("vor", trab(f), 2), SAU_FARBEN)
        schneestaub(bild, x, f)


def wuehlt(bild, x, u):
    """Frischling wühlt (Takt 30 Bilder): Rüssel im Schnee, Eichel springt heraus, frisst, schaut."""
    if u < 20:
        schiebt = (u // 3) % 2
        zeichne(bild, x, F_SCHIEBT if schiebt else F_WUEHLT, F_FARBEN)
        if schiebt and u < 14:
            bild.setze(x + 9, FUSS - 1 - u % 2, STAUB)
    elif u < 23:
        zeichne(bild, x, F_SCHIEBT, F_FARBEN)
    else:
        zeichne(bild, x, F_STEHT, F_FARBEN)
    if 14 <= u < 22:                                                 # die Eichel springt heraus
        bild.setze(x + 9, FUSS - (0, 1, 2, 1, 0, 0, 0, 0)[u - 14], EICHEL)


def trippelt(bild, x, f, links=False):
    """Frischling im Trab: bei geschlossenen Läufen einen Pixel in der Luft."""
    zeichne(bild, x, f_trab(f), F_FARBEN, links, hoch=1 - (f // 2) % 2)


def frischling(bild, f, heim, an, ab, versatz):
    if f < an:
        trippelt(bild, heim - TEMPO * (an - f), f)
    elif PLUMPS <= f < PLUMPS + 10 and heim > F3_HEIM:               # schaut auf, als der Kleine purzelt
        satz = (1, 2, 1)[f - PLUMPS] if f < PLUMPS + 3 and heim < 30 else 0     # der Nachbar erschrickt
        zeichne(bild, heim, F_STEHT, F_FARBEN, hoch=satz)
    elif f < ab:
        wuehlt(bild, heim, (f - an + versatz) % 30)
    else:
        trippelt(bild, heim + TEMPO * (f - ab), f)


def purzler(bild, f):
    """Der dritte Frischling: wühlt, schleudert die Eichel, rennt ihr nach und purzelt."""
    t = f - WURF
    if t < -8 or t >= 62:
        frischling(bild, f, F3_HEIM, F3_AN, F3_AB, 8)
        return
    if 0 <= t < 8:                                                   # die Eichel fliegt im Bogen nach hinten
        a = t / 8
        bild.setze(22 - 21 * a, 13 - 32 * a * (1 - a), EICHEL)
    elif 8 <= t < 13:
        bild.setze(1, FUSS, EICHEL)
    if t < 0:                                                        # wühlt besonders eifrig
        zeichne(bild, F3_HEIM, F_SCHIEBT if t % 2 else F_WUEHLT, F_FARBEN)
        bild.setze(F3_HEIM + 9, FUSS - 1 - t % 3, STAUB)
    elif t < 3:                                                      # wirft den Kopf hoch
        zeichne(bild, F3_HEIM, F_STEHT, F_FARBEN)
    elif t < 5:                                                      # dreht sich um
        zeichne(bild, F3_HEIM, F_STEHT, F_FARBEN, links=True)
    elif t < 11:                                                     # rennt der Eichel nach
        trippelt(bild, F3_HEIM - 2 * (t - 4), t, links=True)
    elif t < 16:                                                     # frisst sie
        zeichne(bild, 2, F_WUEHLT, F_FARBEN, links=True)
    elif t < 22:
        zeichne(bild, 2, F_STEHT, F_FARBEN, links=True)
    elif t < 24:
        zeichne(bild, 2, F_STEHT, F_FARBEN)
    elif t < 27:                                                     # flitzt zurück
        trippelt(bild, 2 + 2 * (t - 24), t)
    elif t < 28:                                                     # stolpert
        zeichne(bild, 7, F_WUEHLT, F_FARBEN)
        bild.setze(15, FUSS - 1, STAUB)
    elif t < 39:                                                     # … und purzelt kopfüber
        k = t - 28
        zeilen = drehen(F_STEHT, (1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6)[k])
        mitte = 11 + round(k * 0.7)
        hoch = (1, 2, 3, 3, 2, 1, 0, 1, 1, 0, 0)[k]
        zeichne(bild, mitte - len(zeilen[0]) // 2, zeilen, F_FARBEN, hoch=hoch)
        if hoch == 0:                                                # Schnee stiebt beim Aufschlagen
            bild.setze(mitte + 5, FUSS - 1, STAUB)
            bild.setze(mitte - 5, FUSS - 2, STAUB)
    elif t < 50:                                                     # liegt auf dem Rücken und strampelt
        zeichne(bild, F3_HEIM, drehen(F_WEIT if (t // 2) % 2 else F_ENG, 2), F_FARBEN)
    elif t < 53:                                                     # rappelt sich auf
        zeichne(bild, F3_HEIM + 2, drehen(F_STEHT, 3), F_FARBEN)
    else:                                                            # schüttelt sich, Schnee fliegt
        zeichne(bild, F3_HEIM + (t % 2 if t < 60 else 0), F_STEHT, F_FARBEN)
        if t < 60:
            bild.setze(F3_HEIM + (-1 if t % 2 else 9), FUSS - 3 - t % 3, STAUB)


def keiler(bild, f):
    """Der Keiler trabt als Letzter quer durchs Bild (höher als die Bache, weiße Hauer)."""
    if f >= B_KOMMT:
        x = -15 + TEMPO * (f - B_KOMMT)
        zeilen = [a + b for a, b in zip(RUMPF_KEILER + LAEUFE[trab(f)], KOPF["keiler"])]
        zeilen[3] = "t" + zeilen[3][1:]
        zeichne(bild, x, zeilen, SAU_FARBEN)
        schneestaub(bild, x, f)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        landschaft(bild, f)
        keiler(bild, f)
        bache(bild, f)
        for heim, an, ab, versatz in FRISCH:
            frischling(bild, f, heim, an, ab, versatz)
        purzler(bild, f)
        liste.append(bild)
    return liste
