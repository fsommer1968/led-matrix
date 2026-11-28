"""Futterkrippe: Abenddämmerung am Waldrand, über dem dunklen Fichtensaum glüht das letzte Abendrot,
der Abendstern steht schon am Himmel. Auf dem Schneefeld steht die Futterkrippe mit verschneitem
Dach, voll Heu. Eine Ricke tritt von links heraus, sichert und geht an die Raufe, ihr Kitz trippelt
hinterher; ein drittes Reh schaut von rechts herein und kommt dazu. Die beiden Großen rupfen Heu
heraus und kauen, das Büschel hängt ihnen aus dem Äser; das Kitz scharrt im Schnee und macht einen
Luftsprung. Dann hebt das rechte Reh den Kopf und lauscht, die Lauscher spielen, es äugt zurück –
die Ricke merkt auf, das Kitz auch, alle stehen starr, die Spiegel leuchten. Und fort: alle drei
springen in großen Sätzen nach links davon, das rechte vor der Krippe vorbei, der Schnee stiebt.
Zurück bleibt die stille Krippe – 255 Bilder, die Runde schließt ohne Sprung (erstes und letztes
Bild zeigen dieselbe leere Lichtung).

Das Fell ist auf den LEDs Braun (am Bildschirm fast schwarz) und steht überall vor dem helleren,
bläulichen Schneefeld, nie vor dem dunklen Wald.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Waldsaum und Schnee in waagerechten Streifen
(alle Spalten gleich; Fichtenzacken über die ganze Breite hätten 19 KB gekostet), nur fünf einzelne
Fichten in zwei Formen dort, wo selten ein Reh darunter steht (die erste kostet 7 KB, jede weitere
Kopie unter 1 KB), zwei Sterne, kein Schneefall. Beide großen Rehe aus denselben Figuren (das
rechte ist das Spiegelbild des linken – gleiche Spalten kosten fast nichts), die Krippe
spiegelgleich mit fünf gleichen Spalten in der Mitte.

0–46     die Ricke tritt von links heraus, sichert auf halbem Weg, geht an die Krippe
18–50    das dritte Reh schaut von rechts herein, sichert, kommt an die Krippe
30–52    das Kitz trippelt der Ricke nach
48–180   Ricke und Reh rupfen Heu aus der Raufe und kauen (140 sichert die Ricke kurz);
         das Kitz scharrt und äst, schaut, macht bei 90 einen Luftsprung
180      das rechte Reh lauscht, 188 äugt zurück – 193 merkt die Ricke auf, 197 das Kitz – 200 alle starr
210–240  Flucht in Sätzen nach links: erst das Kitz, dann die Ricke, dann das Reh vor der Krippe vorbei
240–255  stille Krippe wie im ersten Bild
"""
import math

from basis import B, SCHWARZ, WEISS, Bild, dimmen

NAME = "futterkrippe"
TITEL = "Rehe an der Futterkrippe"

# Dämmerung: von oben dunkelblau über violett zum Abendrot am Horizont (deutliche Stufen)
HIMMEL = [(8, 6, 56), (45, 14, 80), (125, 35, 60), (180, 78, 12)]
WALD = (0, 45, 22)                             # Fichtensaum vor dem Abendrot
FICHTEN = [(2, 3), (17, 3), (45, 2), (57, 2), (61, 3)]   # einzelne Fichten über dem Saum: Mitte x, Höhe
HANG = (70, 82, 135)                           # Schneefeld (große Fläche gedämpft)
KANTE = (160, 172, 220)                        # heller Streifen vorn
FELL = (70, 38, 12)                            # auf den LEDs Braun, am Bildschirm fast schwarz
FELL_DUNKEL = (36, 18, 6)                      # die hinteren Läufe
HOLZ = (49, 19, 0)
HEU = (215, 165, 20)
DACHSCHNEE = (215, 225, 250)
STAUB = (178, 186, 215)                        # stiebender Schnee
STERN = (255, 240, 200)
STERNE = [(53, 0, 0, 51), (10, 0, 30, 85)]     # Abendstern und ein zweiter: x, y, Phase, Takt (teilt 255)

SAUM = 4                                       # Zeile des Waldsaums; darunter Schnee
FUSS = 14                                      # hier stehen die Hufe
KRIPPE_X = 33                                  # linke Kante, 11 breit

# Reh (Blick nach rechts, Spalte 0 = Spiegel): f Fell, d hintere Läufe, w Spiegel, e Lauscher,
# a Auge, k Nase, h Heu
RUMPF = ["wffffffff", "wffffffff"]
LAEUFE = [".f.d..d.f", ".f.d..d.f", ".f.d..d.f"]
SCHRITT = [".f.d..d.f", "..fd..df.", "..df..fd."]
KOPF = {                                       # Zeilen über dem Rumpf (von oben)
    "steht": ["........e.e.", "........fff.", "........fafk", "........ff.."],
    "vor": [".........e.e.", ".........fff.", ".........fafk", "........ff..."],
    "vor2": ["..........e.e.", "..........fff.", "..........fafk", "........fff..."],
    "kaut_lang": ["........e.e.", "........fff.", "........fafk", "........fffh"],      # Büschel zwei Pixel lang
    "kaut_lang2": ["........e.e.", "........fff.", "........fafk", "........ff.h"],
    "kaut_kurz": ["........e.e.", "........fff.", "........fafk", "........fffh"],
    "kaut_kurz2": ["........e.e.", "........fff.", "........fafk", "........ff.h"],
    "kaut": ["........e.e.", "........fff.", "........fafk", "........fff."],
    "lauscht": ["........e.e.", "........fff.", "........fafk", "........ff..", "........ff.."],
    "lauscht2": ["..........e.", "........fff.", "........fafk", "........ff..", "........ff.."],
    "lauscht3": ["........e...", "........fff.", "........fafk", "........ff..", "........ff.."],
    "lauscht_heu": ["........e.e.", "........fff.", "........fafk", "........ff.h", "........ff.."],
    "zurueck": [".......e.e..", ".......fff..", "......kfaf..", "........ff..", "........ff.."],
    "zurueck2": [".......e....", ".......fff..", "......kfaf..", "........ff..", "........ff.."],
}
AEST = ["wffffffff.....", "wfffffffffe...", ".f.d..d.f.ffe.", ".f.d..d.f..faf", ".f.d..d.f...fk"]
SATZ = [".........e.e.", ".........fff.", ".........fafk", ".w.......ff..", ".wffffffff...", "..ffffffff...",
        ".fd......df..", "f..........f."]
LANDET = [".........e.e.", ".........fff.", ".........fafk", ".w.......ff..", ".wffffffff...", "..ffffffff...",
          "...fd..df....", "....fd.df...."]
# Kitz: kleiner, kurze Läufe
K_KOPF = ["......e.e.", "......fff.", "......fafk"]
K_RUMPF = ["wfffffff..", "wffffff..."]
K_STEHT = K_KOPF + K_RUMPF + [".fd..df...", ".fd..df..."]
K_SCHRITT = K_KOPF + K_RUMPF + [".fd..df...", "f..dd..f.."]
K_LAUSCHT = K_KOPF + ["......ff.."] + K_RUMPF + [".fd..df...", ".fd..df..."]
K_LAUSCHT2 = ["........e."] + K_KOPF[1:] + ["......ff.."] + K_RUMPF + [".fd..df...", ".fd..df..."]
K_AEST = ["wffffff....", "wffffffffe.", ".fd..df.faf", ".fd..df..fk"]
K_SATZ = [".......e.e.", ".......fff.", ".w.....fafk", ".wfffffff..", "..ffffff...", ".fd....df..", "f........f."]
K_LANDET = [".......e.e.", ".......fff.", ".w.....fafk", ".wfffffff..", "..ffffff...", "...fd.df...", "....fdf...."]
FARBEN = {"f": FELL, "d": FELL_DUNKEL, "w": WEISS, "e": FELL, "a": SCHWARZ, "k": SCHWARZ, "h": HEU}

# Krippe: s Schnee auf dem Dach, d Dach und Trog, p Pfosten, h Heu
KRIPPE = ["...sssss...",
          ".sssssssss.",
          "ddddddddddd",
          ".p.......p.",
          "hhhhhhhhhhh",
          "hhhhhhhhhhh",
          ".phhhhhhhp.",
          ".p.hhhhh.p.",
          ".pdddddddp.",
          ".p.......p.",
          ".p.......p.",
          ".p.......p."]
KRIPPE_FARBEN = {"s": DACHSCHNEE, "d": HOLZ, "p": HOLZ, "h": HEU}

# ── Ablauf ─────────────────────────────────────────────────────────
A_X, K_X, C_X = 20, 6, 56                      # Spalte des Spiegels (Ricke und Kitz blicken nach rechts, C nach links)
A_WEG = [(2, -12), (20, 4), (28, 4), (46, 20)]             # (Bild, Spiegel-Spalte): gehen, sichern, gehen
C_WEG = [(18, 75), (28, 66), (38, 66), (50, 56)]
K_WEG = [(30, -10), (52, 6)]
A_FRISST, A_BISS = 48, 24                      # Beginn des ersten Bissens, Bilder je Bissen
C_FRISST, C_BISS = 56, 29                      # … so gelegt, dass beim Lauschen das Büschel noch hängt
A_SCHAUT = 140                                 # die Ricke sichert zwischendurch (8 Bilder)
K_AEST_ZEIT = [(60, 86), (100, 128), (138, 166), (174, 197)]         # das Kitz hat den Kopf unten
K_HUPF = 90                                    # Luftsprung des Kitzes (6 Bilder)
C_LAUSCHT, C_ZURUECK, C_VORN = 180, 188, 200
A_MERKT, K_MERKT = 193, 197
K_FLUCHT, A_FLUCHT, C_FLUCHT = 210, 212, 213


def figur(bild, x, zeilen, links=False, hoch=0):
    """Figur mit den Hufen auf FUSS; x = Spalte 0 der Figur (bei links: gespiegelt, x = rechte Kante)."""
    breit = max(len(z) for z in zeilen)
    bild.figur(x - (breit - 1) if links else x, FUSS + 1 - len(zeilen) - hoch, zeilen, FARBEN, spiegeln=links)


def reh(bild, x, kopf, laeufe=LAEUFE, links=False, spiegel=False):
    """Großes Reh: x = Spalte des Spiegels (hinten)."""
    figur(bild, x, KOPF[kopf] + RUMPF + laeufe, links)
    if kopf.startswith("kaut_lang"):                                 # das Heubüschel hängt bis vor die Brust
        bild.setze(x + (-11 if links else 11), FUSS - 4, HEU)
    if spiegel:                                                      # gespreizter Spiegel
        bild.setze(x, FUSS - 5, WEISS)


def weg(f, punkte):
    """Spalte auf dem Weg (stückweise gleichmäßig) und ob das Reh gerade geht."""
    for (f0, x0), (f1, x1) in zip(punkte, punkte[1:]):
        if f0 <= f < f1:
            return round(x0 + (x1 - x0) * (f - f0) / (f1 - f0)), x0 != x1
    return punkte[-1][1], False


def kommt(bild, f, punkte, links):
    x, geht = weg(f, punkte)
    if geht:
        reh(bild, x, "steht", SCHRITT if (f // 3) % 2 else LAEUFE, links)
    else:                                                            # sichert: Kopf hoch, Lauscher spielen
        reh(bild, x, ("lauscht", "lauscht", "lauscht2", "lauscht")[(f // 2) % 4], LAEUFE, links)


def frisst(u, biss):
    """Kopfhaltung beim Fressen an der Raufe, u = Bilder seit Beginn des ersten Bissens."""
    if u < 0:
        return "steht"
    u %= biss
    if u < 2:
        return "vor"
    if u < 5:
        return "vor2"
    if u < 6:
        return "vor"
    if u < 10:
        return "kaut_lang" if (u // 2) % 2 else "kaut_lang2"
    if u < 14:
        return "kaut_kurz" if (u // 2) % 2 else "kaut_kurz2"
    if u < 20:
        return "kaut" if (u // 2) % 2 else "steht"
    return "steht"


def flucht(bild, f, start, x, satz, landet, tempo, takt, hoehe):
    """Flucht in Sätzen nach links: x = linke Kante der Figur beim Absprung."""
    t = f - start
    if t < 3:                                                        # Schnee stiebt beim Absprung
        bild.setze(x + len(satz[0]) - 1 + t * 2, FUSS - t, STAUB)
        bild.setze(x + len(satz[0]) - 3 + t, FUSS, STAUB)
    x = round(x - t * tempo)
    if x < -len(satz[0]):
        return
    hoch = hoehe * abs(math.sin((t + 1) / takt * math.pi))
    if hoch > 1.2:
        bild.figur(x, FUSS + 1 - len(satz) - round(hoch), satz, FARBEN, spiegeln=True)
    else:
        bild.figur(x, FUSS + 1 - len(landet) - round(hoch), landet, FARBEN, spiegeln=True)
        for k in range(2):                                           # Schnee stiebt beim Aufsetzen
            bild.setze(x + len(satz[0]) - 2 + k * 2, FUSS - (k + f) % 2, STAUB)


def landschaft(bild, f):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    for x, y, phase, takt in STERNE:                                 # funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % takt < takt * 0.6 else 0.5))
    bild.rechteck(0, SAUM, B, 1, WALD)
    for x, h in FICHTEN:                                             # Fichten ragen aus dem Saum
        for k in range(h):
            bild.rechteck(x - k, SAUM - h + k, 2 * k + 1, 1, WALD)
    bild.rechteck(0, SAUM + 1, B, 15 - SAUM - 1, HANG)
    bild.rechteck(0, 15, B, 1, KANTE)


def ricke(bild, f):
    if A_WEG[0][0] <= f < A_WEG[-1][0]:
        kommt(bild, f, A_WEG, False)
    elif A_SCHAUT <= f < A_SCHAUT + 8:                               # sichert kurz, frisst weiter
        reh(bild, A_X, "lauscht2" if 2 <= f - A_SCHAUT < 4 else "lauscht")
    elif A_WEG[-1][0] <= f < A_MERKT:
        reh(bild, A_X, frisst(f - (A_FRISST if f < A_SCHAUT else A_SCHAUT + 8), A_BISS))
    elif A_MERKT <= f < A_FLUCHT:                                    # merkt auf
        reh(bild, A_X, "lauscht" if f < A_MERKT + 4 or f % 4 < 2 else "lauscht3", spiegel=f >= A_FLUCHT - 4)
    elif f >= A_FLUCHT:
        flucht(bild, f, A_FLUCHT, A_X - 1, SATZ, LANDET, 2.2, 8, 3.0)


def reh_rechts(bild, f):
    if C_WEG[0][0] <= f < C_WEG[-1][0]:
        kommt(bild, f, C_WEG, True)
    elif C_WEG[-1][0] <= f < C_LAUSCHT:
        reh(bild, C_X, frisst(f - C_FRISST, C_BISS), links=True)
    elif C_LAUSCHT <= f < C_ZURUECK:                                 # lauscht, das Heu hängt noch im Äser
        u = f - C_LAUSCHT
        reh(bild, C_X, "lauscht_heu" if u < 4 else ("lauscht", "lauscht2")[(u // 2) % 2], links=True)
    elif C_ZURUECK <= f < C_VORN:                                    # äugt zurück
        reh(bild, C_X, "zurueck" if f % 4 < 2 else "zurueck2", links=True)
    elif C_VORN <= f < C_FLUCHT:
        reh(bild, C_X, "lauscht", links=True, spiegel=True)
    elif f >= C_FLUCHT:
        flucht(bild, f, C_FLUCHT, C_X - 11, SATZ, LANDET, 2.2, 8, 3.0)


def kitz(bild, f):
    if K_WEG[0][0] <= f < K_WEG[-1][0]:
        x, _ = weg(f, K_WEG)
        figur(bild, x, K_SCHRITT if (f // 2) % 2 else K_STEHT)
    elif K_WEG[-1][0] <= f < K_MERKT:
        if any(a <= f < e for a, e in K_AEST_ZEIT):                  # scharrt und äst, Schnee stiebt
            figur(bild, K_X, K_AEST)
            if (f // 3) % 2:
                bild.setze(K_X + 11, FUSS - (f // 6) % 2, STAUB)
        elif K_HUPF <= f < K_HUPF + 6:                               # Luftsprung
            figur(bild, K_X, K_SCHRITT, hoch=(1, 2, 3, 3, 2, 1)[f - K_HUPF])
        else:
            figur(bild, K_X, K_STEHT)
    elif K_MERKT <= f < K_FLUCHT:
        figur(bild, K_X, K_LAUSCHT if f % 4 < 2 else K_LAUSCHT2)
    elif f >= K_FLUCHT:
        flucht(bild, f, K_FLUCHT, K_X - 1, K_SATZ, K_LANDET, 1.9, 6, 2.0)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(SCHWARZ)
        landschaft(bild, f)
        kitz(bild, f)
        ricke(bild, f)
        if f < C_FLUCHT:                                             # steckt den Äser ins Heu …
            reh_rechts(bild, f)
        bild.figur(KRIPPE_X, FUSS + 1 - len(KRIPPE), KRIPPE, KRIPPE_FARBEN)
        if f >= C_FLUCHT:                                            # … und flieht vor der Krippe vorbei
            reh_rechts(bild, f)
        liste.append(bild)
    return liste
