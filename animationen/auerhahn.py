"""Auerhahn: Morgenrot über dem Wald, rechts ein verschneiter Stamm, von dem ein langer Ast mit Schnee
ins Bild reicht. Darauf steht ein Auerhahn (schwarz, grüne Brust, rote Rose über dem Auge, heller
Schnabel), links am Astende pickt eine braune Henne im Schnee. Der Hahn reckt den Hals und stellt
den Schwanz Feder um Feder zum Rad auf. Er balzt: knappt mit dem Schnabel (Atemwölkchen), immer
schneller bis zum Hauptschlag, und wetzt mit zitterndem Rad. Die Henne hebt den Kopf, dreht sich um,
schaut mit gerecktem Hals zu und hüpft näher; nach seinem Flattersprung (Schnee stiebt vom Ast)
kommt sie noch einen Hüpfer heran, er trippelt ihr entgegen. Nach der zweiten Strophe wendet sie
sich ab und hüpft an ihren Platz zurück, der Hahn schaut ihr nach und legt das Rad zusammen – 255
Bilder, das letzte gleicht dem ersten.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln
und spaltenweise komprimiert. Darum besteht der Himmel aus waagerechten Streifen (jede Spalte
gleich), Ast und Stamm sind gerade, es gibt weder Sterne noch Schneefall; jedes Schneepolster auf
dem Ast kostet in jedem Bild Bytes, darum nur eines in der Astgabel. Die Bytes gehen an den Hahn:
Das Rad ist gestreift (blaugraue Federn, dazwischen schwarz), erst so liest man es als Fächer; eine
glatte schwarze Scheibe sah wie ein Buckel aus. Der Hahn steht als schwarze Gestalt vor dem hellen
Himmel (auf den LEDs dunkel), Farbe tragen Rad, Hals, Brust, Rose und Schnabel. Die Henne ist sehr
dunkel braun mit rostroter Brust (helleres Braun leuchtet auf den LEDs orange).
"""
import math

from basis import B, BRAUN, H, HELLBRAUN, ROT, SCHWARZ, WEISS, Bild

NAME = "auerhahn"
TITEL = "Auerhahnbalz im Morgenrot"
MODELL = "Fable xhigh"

# Himmel von oben nach unten, je Zeile eine Farbe (deutliche Stufen); unten der Wald am Horizont
HIMMEL = ([(24, 12, 60)] * 3 + [(60, 14, 70)] * 3 + [(96, 18, 60)] * 3 + [(130, 30, 36)] * 5
          + [(180, 100, 16)] + [(0, 40, 18)])
AST_Y = 11                                     # Schneezeile auf dem Ast, darunter zwei Zeilen Holz
AST_VON, STAMM_X = 4, 58
SCHNEE = (170, 178, 225)
SCHNEE_STAMM = (84, 90, 130)                   # am Stamm im Schatten
HAUCH = [(150, 150, 190), (90, 80, 130)]       # Atemwölkchen: frisch, verweht

# Hahn (Blick nach links): K schwarz, D Federn im Rad, N Hals graublau, G Brust grün, R Rose,
# S Schnabel, B Flügel braun, F Flügelunterseite hell, W Schulterfleck, L Läufe
HAHN_FARBEN = {"K": SCHWARZ, "D": (40, 92, 124), "N": (60, 80, 130), "G": (0, 150, 80), "g": (0, 230, 120),
               "R": ROT, "S": (255, 225, 140), "B": HELLBRAUN, "F": (130, 130, 150), "W": WEISS, "L": (120, 120, 135)}
HALS_RUHE = [".....", ".....", "..RN.", "SSNN.", "..NNN"]
HALS_HOCH = ["S....", ".SRN.", ".KNN.", "..NNN", "..NNN"]
HALS_RUF = [".S...", "SSRN.", ".KNN.", "..NNN", "..NNN"]
RUMPF = ["..GGKKKKK....", ".GGGKWBBBKK..", ".GGGKBBBBKKKK", ".GGGKKKKKKKK.", "..KKKKKKKKK.."]
RUMPF_BALZ = ["..GGKKKKK....", ".GGGKKKKKKK..", ".GGGKWBBBKKKK", ".GGGKBBBBKKK.", "..KKKKKKKKK.."]          # Flügel hängen
# Flattersprung: Flügel oben (helle Unterseite an der Schulter) und Flügel unten (Spitze unter dem Bauch)
RUMPF_AUF = [".......FF....", "......FF.....", ".....FF......", "..GGWFKKK....", ".GGGKKKKKKK..", ".GGGKKKKKKKKK",
             ".GGGKKKKKKKK.", "..KKKKKKKKK..", "....L...L...."]
RUMPF_AB = ["..GGKKKKK....", ".GGGKWKKKKK..", ".GGGKBBKKKKKK", ".GGGKKBBKKKK.", "..KKKKKBBKK..", "....L...BB..."]
BEINE = ["....L...L", "...L.....L", "........."]
# Rad: Ausschnitt einer Scheibe um den Bürzel, blaugraue Federn strahlen von dort aus; RAD_B ist um
# eine Winzigkeit verdreht (beim Wetzen wechseln beide, das Rad zittert)
RAD_A = [".KKKDD.....", "DDKKDDKK...", "DDKKDKKKD..", "KDKKDKKDDD.", ".DDKDKDDKK.", "..DKKDDKKKK", "...KKKKKDDD",
         "...KKKDDDDD"]
RAD_B = [".DKKDD.....", "DDKKDDKK...", "DDKKDDKKD..", "KDDKDKKDDD.", ".KDKDKDDDK.", "..DKKDDKKKK", "...KKKKKKDD",
         "...KKKDDDDD"]
RAD_XY, BUERZEL = (8, 1), (3, 7)               # linke obere Ecke des Rads in der Figur, Drehpunkt im Rad
HAHN_X = 30

# Henne (Blick nach rechts): h braun, d dunkler Rücken, r rostrote Brust, w helle Kehle, a Auge, S Schnabel
HENNE_FARBEN = {"h": (64, 26, 0), "d": BRAUN, "r": (180, 62, 0), "w": (150, 120, 90), "a": SCHWARZ,
                "S": (200, 180, 110), "l": (120, 120, 135)}
HENNE_STEHT = ["........", ".....hh.", "d....haS", "dddddhw.", ".hhhhrr.", ".hhhhhr.", "..hhhh..", "..l.l..."]
HENNE_GUCKT = [".....hh.", ".....haS", "d....hw.", "dddddh..", ".hhhhrr.", ".hhhhhr.", "..hhhh..", "..l.l..."]
HENNE_PICKT = ["........", "d.......", "dd......", ".dddd...", ".hhhhhh.", ".hhhhhhh", "..hhhrha", "..l.l..S"]
HENNE_HUPFT = HENNE_STEHT[:7] + ["........"]
HENNE_X = (10, 14, 18)                         # Platz am Astende, nach dem ersten und dem zweiten Hüpfer

# Ablauf
AUF_VON, AUF_BIS = 18, 48                      # Rad geht auf
ZU_VON, ZU_BIS = 214, 240                      # Rad geht zu
KNAPPEN = [50, 62, 72, 80, 86, 91, 95, 98, 146, 156, 164, 170, 175, 179, 182]
HAUPTSCHLAG = [102, 186]                       # je vier Bilder, danach das Wetzen
WETZEN = [(106, 122), (190, 204)]
SPRUNG = 124                                   # Flattersprung: ducken, zwei Pixel hoch, landen
SPRUNG_Y = [1, 1, -1, -2, -2, -2, -2, -1, 0, 1, 1, 0]
SCHRITTE = [(146, -1), (164, -1), (222, 1), (232, 1)]                # trippelt zur Henne hin und zurück
PICKEN = [6, 18, 30, 42, 232, 244]             # die Henne pickt je vier Bilder lang
HORCHT, DREHT_HIN, DREHT_WEG = 52, 60, 204     # Henne hebt den Kopf, dreht sich zum Hahn, wendet sich ab
SCHAUT_NACH = 206                              # der Hahn senkt den Kopf und schaut ihr nach
HUEPFER = [(100, 0, 1), (138, 1, 2), (208, 2, 1), (219, 1, 0)]       # Beginn, von Platz, nach Platz (je acht Bilder)


def weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def kulisse(bild):
    """Himmelsstreifen mit dem Wald am Horizont, Stamm und verschneiter Ast."""
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    bild.rechteck(AST_VON, AST_Y, STAMM_X - AST_VON, 1, SCHNEE)
    bild.rechteck(AST_VON, AST_Y + 1, STAMM_X - AST_VON, 1, HELLBRAUN)
    bild.rechteck(AST_VON + 2, AST_Y + 2, STAMM_X - AST_VON - 2, 1, BRAUN)      # zur Spitze hin dünner
    bild.rechteck(STAMM_X, 0, B - STAMM_X, H, BRAUN)
    bild.rechteck(STAMM_X, 0, 1, AST_Y, SCHNEE_STAMM)                # Schnee klebt an der Wetterseite …
    bild.rechteck(STAMM_X - 4, AST_Y - 1, 4, 1, SCHNEE)              # … und liegt in der Astgabel


def rad(bild, x0, y0, offen, zittern):
    """Schwanz: Vom Rad ist zu sehen, was vom Bürzel aus unter dem Winkel `grenze` liegt (0° = nach
    hinten, 90° = nach oben). offen 0 = zusammengelegt (schmaler Keil nach hinten), 1 = ganzes Rad."""
    grenze = 22 + 108 * offen
    for dy, zeile in enumerate(RAD_B if zittern else RAD_A):
        for dx, c in enumerate(zeile):
            if c != "." and math.degrees(math.atan2(BUERZEL[1] - dy, dx - BUERZEL[0])) <= grenze + 0.5:
                bild.setze(x0 + dx, y0 + dy, HAHN_FARBEN[c])


def hahn(bild, f):
    """Hahn mit Rad, Atemwölkchen und dem Schnee, der bei der Landung vom Ast stiebt."""
    offen = weich((f - AUF_VON) / (AUF_BIS - AUF_VON)) if f < ZU_VON else 1 - weich((f - ZU_VON) / (ZU_BIS - ZU_VON))
    wetzt = any(a <= f < b for a, b in WETZEN)
    schlag = any(a <= f < a + 4 for a in HAUPTSCHLAG)
    knappt = any(a <= f < a + 2 for a in KNAPPEN)
    ruft = knappt or schlag or (wetzt and f % 4 < 2)
    springt = SPRUNG <= f < SPRUNG + len(SPRUNG_Y)
    dy = SPRUNG_Y[f - SPRUNG] if springt else 0
    x0 = HAHN_X + sum(d for a, d in SCHRITTE if f >= a)
    schritt = any(a <= f < a + 3 for a, _ in SCHRITTE)

    if f < AUF_VON + 6 or springt or f >= SCHAUT_NACH:
        hals = HALS_RUHE
    else:
        hals = HALS_RUF if ruft else HALS_HOCH
    rad(bild, x0 + RAD_XY[0], RAD_XY[1] + dy, offen, wetzt and f % 4 >= 2)
    if dy < 0 and (f - SPRUNG) % 2:                                  # in der Luft: Flügel oben …
        bild.figur(x0, dy + 2, RUMPF_AUF, HAHN_FARBEN)
    elif dy < 0:                                                     # … und unten im Wechsel
        bild.figur(x0, dy + 5, RUMPF_AB, HAHN_FARBEN)
    else:
        beine = BEINE[2] if dy > 0 else BEINE[1 if schritt else 0]
        bild.figur(x0, dy + 5, (RUMPF_BALZ if offen > 0.5 else RUMPF) + [beine], HAHN_FARBEN)
    bild.figur(x0, dy, hals, HAHN_FARBEN)
    if wetzt and f % 4 >= 2:                                         # die Brust schimmert
        bild.setze(x0 + 2, 7 + dy, HAHN_FARBEN["g"])

    # Atemwölkchen vor dem Schnabel
    for a in KNAPPEN:
        if 0 <= f - a < 4:
            bild.setze(x0 - 1 - (f - a) // 2, 0, HAUCH[(f - a) // 2])
    for a in HAUPTSCHLAG:
        t = f - a
        if 0 <= t < 8:
            bild.setze(x0 - 1 - t // 2, 0, HAUCH[t // 4])
            bild.setze(x0 - 2 - t // 2, 1, HAUCH[t // 4])
    # Landung: Schnee stiebt und zwei Brocken fallen vom Ast
    t = f - (SPRUNG + 8)
    if 0 <= t < 5:
        bild.setze(x0 + 1 - t, AST_Y - 1 - (0 < t < 4), SCHNEE)
        bild.setze(x0 + 11 + t, AST_Y - 1 - (0 < t < 4), SCHNEE)
    if 0 <= t < 10:
        bild.setze(x0 + 2, AST_Y + 1 + t // 2, WEISS)
        bild.setze(x0 + 13, AST_Y + (t + 1) // 2, WEISS)


def henne(bild, f):
    """Henne: pickt, horcht auf, schaut zu, hüpft in zwei Sätzen heran und später wieder zurück."""
    links = f < DREHT_HIN or f >= DREHT_WEG                          # schaut vom Hahn weg
    versatz = -2 if links else 0                                     # gespiegelt bleibt der Rumpf an seinem Platz
    for start, von, nach in HUEPFER:                                 # hüpft in flachem Bogen
        if start <= f < start + 8:
            t = (f - start + 1) / 9
            x = round(HENNE_X[von] + (HENNE_X[nach] - HENNE_X[von]) * t)
            bild.figur(x + versatz, 3 - round(2 * math.sin(math.pi * t)), HENNE_HUPFT, HENNE_FARBEN, spiegeln=links)
            return
    platz = sum(nach - von for start, von, nach in HUEPFER if f >= start)
    if any(a <= f < a + 4 for a in PICKEN):
        figur = HENNE_PICKT
    elif HORCHT <= f < DREHT_WEG and not SPRUNG <= f < SPRUNG + 12 and not any(a + 2 <= f < a + 5 for a in KNAPPEN):
        figur = HENNE_GUCKT                                          # reckt den Hals, nickt nach jedem Knappen
    else:
        figur = HENNE_STEHT
    bild.figur(HENNE_X[platz] + versatz, 3, figur, HENNE_FARBEN, spiegeln=links)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        kulisse(bild)
        hahn(bild, f)
        henne(bild, f)
        liste.append(bild)
    return liste
