"""Katze im Karton: In der Weihnachtsstube geht das Licht an, vor dem Christbaum steht ein großes
rotes Paket mit goldener Schleife, daneben sitzt die rote Katze. Ein Kind läuft herein, freut sich,
wirft die Schleife hinter sich und reißt das Papier in drei Zügen ab. Aus dem Karton hebt es einen
Kratzbaum mit Spielball, stellt ihn neben sich und zeigt darauf. Die Katze kommt, schnuppert am
Ball, dreht um – und springt in den leeren Karton. Der Karton rumpelt, dann schauen Kopf, Pfoten
und Schwanz heraus, Herzchen steigen auf; das Kind zuckt mit den Schultern. Das Licht geht aus, im
Dunkeln leuchten nur die Baumlichter und kurz die Katzenaugen – 255 Bilder, die Runde schließt im
Dunkeln.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und einfarbiger Teppich, Paket und
Karton als glatte Flächen, drei Fetzen und eine Schleife am Boden, ein schmaler Baum am Rand mit
fünf Lichtern; hell, halb und dunkel in drei deutlichen Stufen.
"""
from basis import B, H, GELB, HAUT, LILA, PINK, SCHWARZ, WEISS, Bild, dimmen

NAME = "katze_im_karton"
TITEL = "Die Katze will lieber den Karton"
MODELL = "Fable xhigh"

WAND = (10, 6, 30)
BODEN = (38, 28, 70)                           # Teppich, Zeilen 14–15, gedämpft
KARTON = (52, 24, 2)                           # dunkles Braun (leuchtet sonst orange)
KARTON_HELL = (90, 46, 8)                      # Oberkante und Klappen
PAPIER = (200, 0, 20)
BAND = (255, 170, 0)
FELL = (255, 105, 0)                           # rote Katze
STREIF = (185, 55, 0)
AUGE = (0, 70, 20)
AUGE_NACHT = (60, 255, 60)
PULLI = (0, 190, 70)
HOSE = (0, 70, 220)
HAAR = (255, 210, 0)
KIND_AUGE = (50, 25, 10)
SISAL = (150, 130, 90)
SCHNUR = (90, 90, 100)
TANNE = (0, 105, 30)
TANNE_NACHT = (0, 40, 12)
STAMM = (49, 19, 0)
LICHTER = [(59, 3, (255, 200, 80), 15, 0), (58, 6, (255, 0, 40), 17, 5), (61, 8, (0, 150, 255), 15, 7),
           (57, 10, (255, 200, 80), 17, 11), (61, 12, (255, 0, 140), 15, 3)]   # x, y, Farbe, Periode, Phase

# ── Zeitplan (Bildnummern) ─────────────────────────────────────────
HALB_AN, HELL = 3, 6                           # Licht geht an
KOMMT, DA = 4, 24                              # Kind läuft herein
SCHLEIFE = 32                                  # greift die Schleife, ab +3 fliegt sie
REISSEN, RISS = 42, 9                          # drei Risse zu je neun Bildern
KLAPPEN = 69                                   # Klappen gehen auf
HEBEN = 79                                     # Kratzbaum steigt aus dem Karton
TRAGEN, SENKEN, STEHT = 89, 101, 108           # nach links tragen, absetzen
ZEIGEN = 113
KATZE_AUF, KATZE_DA = 116, 142                 # Katze steht auf und geht zum Kratzbaum
WENDE, ZURUECK, HOCKE = 154, 156, 164          # dreht um, geht vor den Karton, duckt sich
SPRUNG, DRIN = 168, 176                        # springt hinein
SCHAUT = 184                                   # Kopf taucht auf
HALB_AUS, DUNKEL, AUGEN_ZU = 239, 243, 249

KX, KY, KB, KH = 27, 7, 16, 8                  # Karton: links, oben, Breite, Höhe
GRENZEN = [KX, KX + 5, KX + 11, KX + KB]       # so weit ist das Papier nach jedem Riss ab
FETZEN_ZIEL = [(13, 15), (0, 15), (9, 15)]     # dort bleiben die Fetzen liegen (x, Zeile)
BAUM_KARTON, BAUM_ENDE = 28, 16                # Kratzbaum: x im Karton und am Platz
KIND_KARTON, KIND_ENDE = 20, 8
KATZE_SITZ, KATZE_START, KATZE_NASE, KATZE_VOR = 44, 43, 24, 29
KOPF_X, SCHWANZ_X = 31, 40                     # Katze im Karton

# ── Figuren ────────────────────────────────────────────────────────
# Katze sitzt (von vorn): o Fell, a Auge, w weiß
SITZT = ["o.....o.", "oo...oo.", "ooooooo.", "ooaoaoo.", "ooowooo.", ".ooooo..", ".oowoo.o", ".ooooooo"]
# Katze geht (Blick nach links), Schwanz steil nach oben; d Streifen
GEHT = [["o.o.......w", "ooo.......o", "oao.......o", "ooodododoo.", ".ooooooooo.", ".o.o...o.o.", ".w.w...w.w."],
        ["o.o.......w", "ooo.......o", "oao.......o", "ooodododoo.", ".ooooooooo.", "..o.....o..", "..w.....w.."]]
KOPF = SITZT[:5]                               # schaut aus dem Karton
KOPF_ZU = SITZT[:3] + ["oodoodo.", "ooowooo."]  # blinzelt
KOPF_OHR = ["o......."] + SITZT[1:5]             # ein Ohr zuckt
KATZE_FARBEN = {"o": FELL, "a": AUGE, "w": WEISS, "d": STREIF}
HERZ = ["p.p", "ppp", ".p."]

# Kind (Blick nach rechts), 10 hoch: y Haar, s Haut, a Auge, j Pulli, b Hose
RUMPF = [".yyy.", ".yyy.", ".ssa.", ".sss.", ".jjj.", ".jjj.", ".jjj.", ".bbb."]
BEINE = [[".b.b.", ".b.b."], [".bbb.", "..b.."]]
ARME = {                                       # (dx, dy, Zeichen), dx 0–4 ist die Figur
    "unten": [(0, 4, "j"), (0, 5, "j"), (0, 6, "s"), (4, 4, "j"), (4, 5, "j"), (4, 6, "s")],
    "hoch": [(0, 4, "j"), (0, 3, "j"), (0, 2, "j"), (0, 1, "s"), (4, 4, "j"), (4, 3, "j"), (4, 2, "j"), (4, 1, "s")],
    "vor": [(0, 4, "j"), (0, 5, "j"), (4, 5, "j"), (5, 5, "j"), (6, 5, "s")],
    "vor_hoch": [(0, 4, "j"), (4, 4, "j"), (5, 3, "j"), (6, 2, "s")],
    "schulter": [(0, 4, "j"), (-1, 4, "j"), (-1, 3, "s"), (4, 4, "j"), (5, 4, "j"), (5, 3, "s")],
}
KIND_FARBEN = {"y": HAAR, "s": HAUT, "a": KIND_AUGE, "j": PULLI, "b": HOSE}


def lichtstufe(f):
    if f < HALB_AN or f >= DUNKEL:
        return 0
    return 0.4 if f < HELL or f >= HALB_AUS else 1


def bogen(x0, y0, x1, y1, hoch, a):
    """Punkt auf einem Wurfbogen von (x0, y0) nach (x1, y1), a von 0 bis 1."""
    return round(x0 + (x1 - x0) * a), round(y0 + (y1 - y0) * a - hoch * 4 * a * (1 - a))


def christbaum(bild, f, stufe):
    """Schmaler Baum am rechten Rand; im Dunkeln bleibt er als Schatten, die Lichter leuchten voll."""
    gruen = TANNE if stufe == 1 else TANNE_NACHT
    for y in range(1, 14):
        halb = min(4, (y - 1) // 3)
        bild.rechteck(59 - halb, y, 2 * halb + 1, 1, gruen)
    bild.setze(59, 14, STAMM if stufe == 1 else SCHWARZ)
    bild.setze(59, 0, GELB)
    for x, y, farbe, periode, phase in LICHTER:
        bild.setze(x, y, farbe if (f + phase) % periode < periode - 4 else dimmen(farbe, 0.4))


def schleife(bild, x, y):
    bild.figur(x, y, ["gg..gg", ".gggg."], {"g": BAND})


def reste(bild, f):
    """Was auf dem Teppich liegen bleibt: Schleife und Papierfetzen."""
    if f >= SCHLEIFE + 10:
        bild.rechteck(4, 15, 4, 1, BAND)
    for k, (x, y) in enumerate(FETZEN_ZIEL):
        if f >= REISSEN + k * RISS + 10:
            bild.rechteck(x, y, 3, 1, PAPIER)


def fliegendes(bild, f):
    """Schleife und Fetzen im Flug (über die Schulter des Kindes nach links)."""
    if SCHLEIFE + 3 <= f < SCHLEIFE + 10:
        x, y = bogen(KX + 5, KY - 2, 3, 13, 5, (f - SCHLEIFE - 3) / 7)
        schleife(bild, x, y)
    elif f < SCHLEIFE + 3:
        schleife(bild, KX + 5, KY - 2)
    for k, (zx, zy) in enumerate(FETZEN_ZIEL):
        t = f - (REISSEN + k * RISS + 3)
        if 0 <= t < 7:
            x, y = bogen(GRENZEN[k], KY + 2, zx, zy - 1, 7, t / 7)
            bild.rechteck(x, y, 3, 2, PAPIER)
            if k == 1:
                bild.setze(x + 1, y, BAND)


def karton(bild, f, dx):
    """Paket, je nach Stand eingepackt, halb ausgepackt oder offener Karton mit Klappen."""
    x0 = KX + dx
    bild.rechteck(x0, KY, KB, KH, KARTON)
    bild.rechteck(x0, KY, KB, 1, KARTON_HELL)
    risse = sum(1 for k in range(3) if f >= REISSEN + k * RISS + 3)
    for y in range(KY, KY + KH):
        ab = GRENZEN[risse] + (y % 2 if 0 < risse < 3 else 0)        # gezackte Risskante
        for x in range(ab, KX + KB):
            band = x in (KX + 7, KX + 8) or y == KY + 3
            bild.setze(x, y, BAND if band else PAPIER)
    if KLAPPEN <= f < KLAPPEN + 5:                                   # Klappen stehen hoch
        bild.rechteck(x0, KY - 2, 1, 2, KARTON_HELL)
        bild.rechteck(x0 + KB - 1, KY - 2, 1, 2, KARTON_HELL)
    elif f >= KLAPPEN + 5:                                           # Klappen nach außen
        for k in (1, 2):
            bild.setze(x0 - k, KY - k, KARTON_HELL)
            bild.setze(x0 + KB - 1 + k, KY - k, KARTON_HELL)


def baum_ort(f):
    """Kratzbaum: (x, unterste Zeile) oder None, solange er noch im Karton liegt."""
    if f <= HEBEN + 2:
        return None
    if f <= TRAGEN:
        return BAUM_KARTON, max(KY, 14 - (f - HEBEN - 2))
    if f <= SENKEN:
        return BAUM_KARTON - round((f - TRAGEN) * 8 / (SENKEN - TRAGEN)), KY
    if f <= STEHT:
        t = f - SENKEN
        return BAUM_KARTON - 8 - round(t * 4 / 7), KY + t
    return BAUM_ENDE, 14


def kratzbaum(bild, x, unten, ball_dx):
    oben = unten - 7
    bild.rechteck(x + 2, oben + 2, 2, 5, SISAL)
    bild.rechteck(x, oben, 7, 2, LILA)
    bild.rechteck(x, unten, 7, 1, LILA)
    bild.setze(x + 6, oben + 2, SCHNUR)
    bild.rechteck(x + 5 + ball_dx, oben + 3, 2, 2, GELB)


def ball_pendel(f):
    """Der Ball schwingt, wenn die Katze ihn mit der Nase anstupst."""
    return {3: -1, 4: -1, 6: 1, 8: -1, 9: -1}.get(f - KATZE_DA, 0)


def kind(bild, x, y, arme="unten", schritt=0):
    bild.figur(x, y, RUMPF + BEINE[schritt], KIND_FARBEN)
    for dx, dy, c in ARME[arme]:
        bild.setze(x + dx, y + dy, KIND_FARBEN[c])


def kind_zeichnen(bild, f):
    if f < KOMMT or f >= DUNKEL:
        return
    x, y, arme, schritt = KIND_KARTON, 5, "unten", 0
    if f < DA:                                                       # läuft herein
        x = -5 + round((f - KOMMT) * (KIND_KARTON + 5) / (DA - KOMMT - 1))
        schritt = (f // 3) % 2
    elif f < SCHLEIFE:                                               # freut sich
        arme, y = "hoch", 5 - (1 if (f - DA) % 4 in (1, 2) else 0)
    elif f < REISSEN:                                                # Schleife ab und hinter sich
        arme = "vor_hoch" if f < SCHLEIFE + 3 else "hoch"
    elif f < KLAPPEN:                                                # reißt das Papier ab
        t = (f - REISSEN) % RISS
        arme = "vor" if t < 3 else ("hoch" if t < 7 else "unten")
    elif f < HEBEN:                                                  # klappt den Karton auf
        arme = "vor" if f < KLAPPEN + 5 else "unten"
    elif f <= STEHT:                                                 # hebt den Kratzbaum heraus und trägt ihn
        ort = baum_ort(f)
        if ort is None:
            x, arme = min(KIND_KARTON + 2, KIND_KARTON + f - HEBEN + 1), "vor"
        else:
            x, arme = ort[0] - 6, ("vor_hoch" if ort[1] <= 10 else "vor")
            schritt = (f // 3) % 2 if TRAGEN < f else 0
    elif f < ZEIGEN:                                                 # tritt zurück
        x = max(KIND_ENDE, BAUM_ENDE - 6 - (f - STEHT + 1) // 2)
        schritt = f % 2
    else:
        x = KIND_ENDE
        if f < KATZE_DA:                                             # zeigt auf den Kratzbaum, hüpft
            arme, y = "vor", 5 - (1 if (f - ZEIGEN) % 8 in (2, 3) and f < ZEIGEN + 16 else 0)
        elif SPRUNG + 2 <= f < SCHAUT - 3:                           # staunt
            arme = "hoch"
        elif SCHAUT + 4 <= f < SCHAUT + 20 and (f - SCHAUT - 4) % 10 < 6:   # zuckt mit den Schultern
            arme = "schulter"
        elif SCHAUT + 26 <= f < SCHAUT + 42:                         # lacht
            y = 5 - (1 if (f - SCHAUT - 26) % 6 in (0, 1) else 0)
    kind(bild, x, y, arme, schritt)


def katze_hinten(bild, f):
    """Alles von der Katze, das hinter der Kartonwand liegt (vor dem Karton zeichnen)."""
    if SPRUNG + 5 <= f < DRIN:                                       # fällt hinter die Wand
        dy = (-6, -3, 0)[f - SPRUNG - 5]
        bild.figur(KATZE_VOR, 8 + dy, GEHT[0], KATZE_FARBEN, spiegeln=True)
    if SCHAUT <= f < DUNKEL:
        tief = max(0, 4 - (f - SCHAUT))                              # taucht in vier Bildern auf
        zu = (f - SCHAUT) % 26 in (22, 23)                           # blinzelt
        ohr = (f - SCHAUT) % 26 in (9, 10)                           # ein Ohr zuckt
        bild.figur(KOPF_X, KY - 5 + tief, KOPF_ZU if zu else (KOPF_OHR if ohr else KOPF), KATZE_FARBEN)
        if f >= SCHAUT + 8:                                          # Schwanz, die Spitze pendelt
            hoehe = min(3, f - SCHAUT - 7)
            bild.rechteck(SCHWANZ_X, KY - hoehe, 1, hoehe, FELL)
            if hoehe == 3:
                bild.setze(SCHWANZ_X + (0, 1, 1, 0, -1, -1)[(f // 3) % 6], KY - 4, WEISS)


def katze_vorn(bild, f):
    """Katze vor dem Karton: sitzt, geht zum Kratzbaum, schnuppert, dreht um, springt."""
    if f < HALB_AN or f >= SPRUNG + 5:
        return
    if f < KATZE_AUF:                                                # sitzt, die Schwanzspitze zuckt
        bild.figur(KATZE_SITZ, 7, SITZT, KATZE_FARBEN)
        if f % 24 < 4:
            bild.setze(KATZE_SITZ + 7, 13, WAND)
            bild.setze(KATZE_SITZ + 8, 13, FELL)
    elif f < KATZE_DA:                                               # geht nach links
        a = max(0, f - KATZE_AUF - 2) / (KATZE_DA - KATZE_AUF - 3)
        x = KATZE_START + round((KATZE_NASE - KATZE_START) * min(1, a))
        bild.figur(x, 8, GEHT[(f // 3) % 2 if 0 < a < 1 else 0], KATZE_FARBEN)
    elif f < WENDE:                                                  # schnuppert am Ball
        vor = 1 if f - KATZE_DA in (2, 3, 7, 8) else 0
        bild.figur(KATZE_NASE - vor, 8, GEHT[0], KATZE_FARBEN)
    elif f < HOCKE:                                                  # dreht um, geht vor den Karton
        x = KATZE_NASE + min(KATZE_VOR - KATZE_NASE, max(0, round((f - ZURUECK) * 5 / 7)))
        bild.figur(x, 8, GEHT[(f // 3) % 2 if f >= ZURUECK else 0], KATZE_FARBEN, spiegeln=True)
    elif f < SPRUNG:                                                 # duckt sich
        bild.figur(KATZE_VOR, 9, GEHT[0][:5] + [GEHT[0][6]], KATZE_FARBEN, spiegeln=True)
    else:                                                            # springt hoch
        dy = (-2, -4, -6, -7, -8)[f - SPRUNG]
        bild.figur(KATZE_VOR, 8 + dy, GEHT[0], KATZE_FARBEN, spiegeln=True)


def herzen(bild, f):
    for start in (SCHAUT + 12, SCHAUT + 26, SCHAUT + 40):
        t = f - start
        if 0 <= t < 12:
            bild.figur(KX - 1 - t // 4, KY - 5 - t // 2, HERZ, {"p": PINK})


def bilder():
    liste = []
    for f in range(255):
        stufe = lichtstufe(f)
        bild = Bild(WAND)
        bild.rechteck(0, 14, B, 2, BODEN)
        reste(bild, f)
        ort = baum_ort(f)
        if ort and f < DUNKEL:
            kratzbaum(bild, ort[0], ort[1], ball_pendel(f))
        katze_hinten(bild, f)
        dx = (1, 1, 0, -1, -1, 0, 1, 0)[f - DRIN] if DRIN <= f < SCHAUT else 0     # Karton rumpelt
        karton(bild, f, dx)
        fliegendes(bild, f)
        kind_zeichnen(bild, f)
        katze_vorn(bild, f)
        if SCHAUT + 6 <= f < DUNKEL:                                 # Pfoten auf dem Kartonrand
            bild.rechteck(KOPF_X, KY, 2, 1, WEISS)
            bild.rechteck(KOPF_X + 5, KY, 2, 1, WEISS)
        herzen(bild, f)
        if stufe < 1:                                                # Licht halb oder aus
            for y in range(H):
                for x in range(B):
                    bild.px[y][x] = dimmen(bild.px[y][x], stufe)
        christbaum(bild, f, stufe)
        if DUNKEL <= f < AUGEN_ZU:                                   # Katzenaugen im Dunkeln
            bild.setze(KOPF_X + 2, KY - 2, AUGE_NACHT)
            bild.setze(KOPF_X + 4, KY - 2, AUGE_NACHT)
        liste.append(bild)
    return liste
