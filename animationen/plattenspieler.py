"""Plattenspieler: In der Weihnachtsstube steht auf einer dunklen Holzkommode ein silberner
Plattenspieler, daneben brennt eine rote Kerze. Der Tonarm hebt sich, schwenkt über die schwarze
Platte mit dem roten Etikett und senkt sich, die Platte läuft an, bunte Noten steigen auf und
schweben zur Katze hin. Die Katze wippt erst im Sitzen mit dem Kopf, dann steht sie auf zwei
Beinen, tanzt, wiegt sich, hüpft und dreht sich zweimal ganz herum (vorn, Seite, Rücken, Seite).
Am Ende hebt sich der Tonarm, schwenkt zurück auf die Stütze, die Platte läuft aus, die Katze
setzt sich wieder. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, Kommode und Plattenspieler aus
gleichen Spalten, die Drehung der Platte nur als zwei Glanzpunkte und ein Lichtpunkt auf dem
Etikett, höchstens drei Noten zugleich, die Kerze statt eines Christbaums (ein Baum kostete
13 KB mehr).
"""
import math

from basis import B, GELB, GOLD, PINK, Bild, dimmen

NAME = "plattenspieler"
TITEL = "Plattenspieler und tanzende Katze"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
WAND = (40, 50, 95)                            # heller als Katze, Kommode und Platte
TEPPICH = (90, 0, 22)
HOLZ = (33, 11, 0)                             # Kommode, sehr dunkel (leuchtet sonst orange)
DECKPLATTE = (49, 19, 0)
KNAUF = (200, 140, 0)
ZARGE = (120, 120, 140)                        # Oberseite des Plattenspielers
KANTE = (175, 175, 195)                        # Vorderkante
PLATTE = (0, 0, 0)
RILLE = (70, 70, 90)                           # Glanz auf der Platte, zeigt die Drehung
ETIKETT = (220, 0, 20)
ARM = (225, 225, 240)
LAGER = (55, 55, 70)
FELL = (49, 19, 0)
BRUST = (200, 200, 210)
AUGE = (60, 255, 60)
NASE = (255, 80, 130)

# Platte: Mitte, Zeilen 7 bis 11 mit halber Breite je Zeile
PX, PY = 15, 9
PLATTE_ZEILEN = [(7, 5), (8, 8), (9, 9), (10, 8), (11, 5)]
ETIKETT_ZEILEN = [(8, 1), (9, 2), (10, 1)]
LAGER_X, LAGER_Y = 26, 7                       # Drehpunkt des Tonarms
# Tonkopf: auf der Stütze, am Plattenrand, innen (am Ende der Platte)
RUHE, AUSSEN, INNEN = (26, 11), (23, 10), (19, 10)

# Ablauf (Bildnummern)
HEBT, SCHWENKT, SENKT, SPIELT = 14, 18, 34, 38
ENDE, HEBT2, ZURUECK, SENKT2, AUS = 212, 216, 232, 236, 240
LAEUFT_AN = 18                                 # Platte läuft an (bis SPIELT volle Fahrt)
STEHT_AUF, SETZT_SICH = 82, 214
DREHUNG = [118, 172]                           # hier dreht sich die Katze einmal herum
DREH_TAKT = 4                                  # Bilder je Ansicht
TAKT = 10                                      # Bilder je Schlag

# Noten
NOTE = [".nn", ".n.", ".n.", "nn.", "nn."]
PAAR = [".nnnn", ".n..n", ".n..n", "nn.nn", "nn.nn"]
NOTEN_FARBEN = [GOLD, (0, 200, 255), PINK, (60, 255, 60), GELB, (190, 60, 255)]
NOTE_TAKT, NOTE_LEBEN = 13, 34
NOTE_X = [9, 11, 10, 8, 11, 9]                 # Startspalten; die ältere Note ist schon weit genug rechts

# Katze: f Fell, w Brust/Pfoten, a Auge, n Nase. Sitzend 8 Zeilen, stehend 10 Zeilen
KX = 42                                        # linke Spalte der Katze
SITZT = [".f...f.", ".fffff.", ".fafaf.", ".ffnff.", "..fwf..", ".ffwff.", "ffwwwff", "ffwwwff",
         ".ww.ww."]
VORN_HOCH = ["..f...f..", "w.fffff.w", "f.fafaf.f", "f.ffnff.f", ".fffwfff.", "..fwwwf..",
             "..fwwwf..", "..fwwwf..", "..ff.ff..", "..ww.ww.."]
VORN_SEITE = ["..f...f..", "..fffff..", "..fafaf..", "..ffnff..", "...fwf...", "wfffwfffw",
              "..fwwwf..", "..fwwwf..", "..ff.ff..", "..ww.ww.."]
SEITE = ["....f.f..", "....ffff.", "....fffa.", "....ffffn", ".....ffw.", "f...fffww",
         "f...fwf..", ".f..fwf..", "..ffff...", "...ww.ww."]
RUECKEN = ["..f...f..", "w.fffff.w", "f.fffff.f", "f.fffff.f", ".fffffff.", "..fffff..",
           "..fffff.f", "..fffff.f", "..ff.fff.", "..ww.ww.."]
# Schwanz der sitzenden Katze, schwingt im Takt (x − KX, y)
SCHWANZ = [[(KX + 8, 13), (KX + 9, 12), (KX + 9, 11), (KX + 9, 10)],
           [(KX + 8, 13), (KX + 9, 13), (KX + 10, 12), (KX + 10, 11)]]
FARBEN = {"f": FELL, "w": BRUST, "a": AUGE, "n": NASE}


def _tempo(f):
    if f < LAEUFT_AN or f >= AUS:
        return 0.0
    if f < SPIELT:
        return (f - LAEUFT_AN + 1) / (SPIELT - LAEUFT_AN + 1)
    if f < ENDE:
        return 1.0
    return 1 - (f - ENDE + 1) / (AUS - ENDE + 1)


_SUMME = sum(_tempo(f) for f in range(RUNDE))
_UMDREHUNGEN = round(_SUMME / 14)              # etwa 14 Bilder je Umdrehung, ganze Zahl
WINKEL = [2 * math.pi * _UMDREHUNGEN * sum(_tempo(g) for g in range(f)) / _SUMME for f in range(RUNDE)]


def _weg(a, b, t):
    t = max(0.0, min(1.0, t))
    t = t * t * (3 - 2 * t)
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def tonkopf(f):
    """Lage des Tonkopfs und ob er angehoben ist."""
    if f < HEBT or f >= SENKT2 + 4:
        return RUHE, 0
    if f < SCHWENKT:
        return RUHE, (f - HEBT + 1) / (SCHWENKT - HEBT)
    if f < SENKT:
        return _weg(RUHE, AUSSEN, (f - SCHWENKT + 1) / (SENKT - SCHWENKT)), 1
    if f < SPIELT:
        return AUSSEN, 1 - (f - SENKT + 1) / (SPIELT - SENKT)
    if f < ENDE:
        return _weg(AUSSEN, INNEN, (f - SPIELT) / (ENDE - SPIELT)), 0
    if f < HEBT2:
        return INNEN, (f - ENDE + 1) / (HEBT2 - ENDE)
    if f < ZURUECK:
        return _weg(INNEN, RUHE, (f - HEBT2 + 1) / (ZURUECK - HEBT2)), 1
    return RUHE, 1 - (f - ZURUECK + 1) / (SENKT2 + 4 - ZURUECK)


KERZE, FLAMME = (200, 0, 20), [(255, 200, 40), (255, 150, 0)]
KERZE_X = 31                                   # Kerze auf der Kommode rechts vom Plattenspieler


def stube(bild):
    bild.rechteck(0, 15, B, 1, TEPPICH)
    bild.rechteck(1, 13, 33, 3, HOLZ)
    bild.rechteck(1, 13, 33, 1, DECKPLATTE)
    for x in (9, 25):
        bild.setze(x, 14, KNAUF)
    bild.rechteck(4, 7, 25, 5, ZARGE)
    bild.rechteck(4, 12, 25, 1, KANTE)
    bild.rechteck(KERZE_X, 10, 2, 3, KERZE)


def flamme(bild, f):
    bild.rechteck(KERZE_X, 9, 2, 1, FLAMME[1])
    bild.setze(KERZE_X + (f // 17) % 2, 8, FLAMME[0])               # die Spitze flackert langsam


def platte(bild, f):
    for y, halb in PLATTE_ZEILEN:
        bild.rechteck(PX - halb, y, 2 * halb + 1, 1, PLATTE)
    for y, halb in ETIKETT_ZEILEN:
        bild.rechteck(PX - halb, y, 2 * halb + 1, 1, ETIKETT)
    w = WINKEL[f]
    for k in (0, math.pi):                                           # zwei Glanzpunkte gegenüber
        bild.setze(PX + round(6 * math.cos(w + k)), PY + round(1.6 * math.sin(w + k)), RILLE)
    bild.setze(PX + round(1.6 * math.cos(w)), PY + round(1.2 * math.sin(w)), (255, 200, 200))


def tonarm(bild, f):
    (hx, hy), hub = tonkopf(f)
    hx, hy = round(hx), round(hy - (1 if hub >= 0.5 else 0))
    bild.rechteck(LAGER_X, LAGER_Y - 1, 2, 1, LAGER)                 # Gegengewicht
    bild.linie(LAGER_X, LAGER_Y, hx, hy, ARM)
    bild.setze(hx - 1, hy, ARM)                                      # Tonkopf
    bild.setze(LAGER_X, LAGER_Y, LAGER)


def noten(bild, f):
    for k in range(RUNDE // NOTE_TAKT + 1):
        geburt = SPIELT + 4 + k * NOTE_TAKT
        if geburt > ENDE - 6:
            break
        alter = f - geburt
        if not 0 <= alter < NOTE_LEBEN:
            continue
        a = alter / NOTE_LEBEN
        form = PAAR if k % 3 == 1 else NOTE
        x = NOTE_X[k % len(NOTE_X)] + round(a * 30 + math.sin(a * 6 + k))
        y = 2 - round(a * 8)
        hell = 0.5 if alter < 3 or a > 0.82 else 1.0
        bild.figur(x, y, form, {"n": dimmen(NOTEN_FARBEN[k % len(NOTEN_FARBEN)], hell)})


BLINZELN = [6, 7, 140, 141, 196, 197, 246, 247]        # hier hat die Katze die Augen zu


def katze(bild, f):
    farben = {**FARBEN, "a": FELL} if f in BLINZELN else FARBEN
    spielt = SPIELT <= f < ENDE + 2
    schlag = (f - SPIELT) // (TAKT // 2) % 2 if spielt else 0
    if not STEHT_AUF <= f < SETZT_SICH:
        dy = schlag                                                  # wippt mit dem Kopf
        bild.figur(KX + 1, 10, SITZT[4:], farben)
        bild.figur(KX + 1, 6 + dy, SITZT[:4], farben)
        for x, y in SCHWANZ[schlag]:
            bild.setze(x, y, FELL)
        return
    # steht und tanzt
    zeilen, spiegeln = (VORN_HOCH if schlag else VORN_SEITE), False
    for start in DREHUNG:
        t = f - start
        if 0 <= t < 4 * DREH_TAKT:
            zeilen, spiegeln = [(SEITE, False), (RUECKEN, False), (SEITE, True), (VORN_HOCH, False)][t // DREH_TAKT]
    wiegen = round(math.sin((f - STEHT_AUF) * math.pi / TAKT))
    hupf = 1 if (f - STEHT_AUF) // TAKT % 4 == 3 and (f - STEHT_AUF) % TAKT < 4 else 0
    bild.figur(KX + wiegen, 5 - hupf, zeilen, farben, spiegeln)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        stube(bild)
        flamme(bild, f)
        platte(bild, f)
        tonarm(bild, f)
        katze(bild, f)
        noten(bild, f)
        liste.append(bild)
    return liste
