"""Keksdieb: Nachts in der Weihnachtsbäckerei, unter der Tannengirlande. Auf dem Küchenstuhl kühlt
das Blech mit drei Plätzchen aus (Herz, Stern, Herz), links schläft der Hund im Körbchen –
scheinbar. Er öffnet ein Auge, schleicht geduckt zum Stuhl (hält zweimal inne und spitzt die
Ohren), stellt sich auf die Hinterbeine, schnuppert und stibitzt das vordere Herz. Da geht rechts
die Tür einen Spalt auf: Der Hund erstarrt, flitzt mit dem Herz im Maul zurück ins Körbchen,
schluckt gerade noch rechtzeitig und sitzt mit Heiligenschein da. Der Bäcker kommt herein, zeigt
auf die Lücke (der Hund schaut weg), mustert den Hund (der klimpert unschuldig mit den Augen, der
Heiligenschein glänzt), zuckt mit den Schultern und wirft ein neues Herz aufs Blech. Kaum ist die
Tür zu, flackert der Heiligenschein und erlischt, der Hund leckt sich das Maul und legt sich
wieder schlafen – das Blech ist wieder voll. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (26.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, die Girlande als durchgehende Zeile
(kostet fast nichts) mit nur zwei Kugeln, der Stuhl von vorn aus waagerechten Leisten und zwei
gleichen Pfosten, zwei gleiche Herzen statt dreier verschiedener Formen (spart 4 KB), die Tür als
einfarbige Fläche, kein Flimmern; es bewegt sich immer nur der Hund oder der Bäcker.
"""
from basis import B, GELB, GOLD, HAUT, PINK, ROT, WEISS, Bild

NAME = "keksdieb"
TITEL = "Der Hund stibitzt ein Plätzchen"

WAND = (10, 6, 26)                             # dunkle Küche (wie katze_baum)
BODEN = (33, 17, 5)
BODEN_HELL = (120, 70, 15)                     # Lichtschein der offenen Tür auf dem Boden
HOLZ = (66, 38, 9)
SITZ = (82, 46, 10)
BLECH = (150, 165, 215)
RAHMEN = (58, 31, 10)
TUER = (33, 15, 3)
LICHT = (240, 160, 40)                         # Licht aus dem Flur
KORB = (150, 0, 20)
FELL = (215, 215, 228)
OHR = (100, 48, 8)
NASE = (20, 10, 5)
ZU = (110, 110, 125)                           # geschlossenes Auge
HOSE = (60, 70, 110)
HALSBAND = (0, 110, 255)
GIRLANDE = (0, 120, 35)                        # Tannengirlande unter der Decke

SX = 30                                        # Stuhl von vorn: Lehnenpfosten x = 30 und 44, Sitz Zeile 9, Blech Zeile 8
# Plätzchen 3×3 auf dem Blech: Herz, Stern, Herz (das linke Herz wird stibitzt; zwei gleiche Formen sind billig)
HERZ = (["r.r", "rrr", ".r."], {"r": ROT})
STERN = ([".y.", "yyy", ".y."], {"y": GELB})
KEKSE = [(SX + 2, HERZ), (SX + 6, STERN), (SX + 10, HERZ)]           # linke Spalte, Form
KEKS_Y = 5
KUGELN = (18, 24)                              # rote Kugeln an der Girlande (2 breit); jede kostet rund 2 KB
TX, TB = 55, 8                                 # Türblatt x = 55…62 (Angel rechts), Rahmen 54 und 63
KX = 1                                         # Körbchen: Hund liegt ab hier
SITZ_X = 4                                     # … und sitzt hier (7 breit)
STAND_X, HOCH_X = 16, 20                       # Hund vor dem Stuhl: auf vier Pfoten, auf den Hinterbeinen
BX_TUER, BX_STUHL = 56, 48                     # Bäcker (5 breit): in der Tür, am Stuhl

# Ablauf (Bildnummern)
LUGT, KOPF_HOCH_AB, AUF, AM_STUHL, HOCH, SCHNAPPT, HAT, RUNTER = 8, 13, 18, 56, 62, 80, 84, 90
TUER_AUF, STARR, FLIEHT, SITZT, SCHLUCKT, HEILIG = 92, 96, 102, 111, 116, 119
B_DA, B_STUTZT, B_SCHAUT, B_ZUCKT, B_HOLT, WURF, LANDET = 112, 134, 148, 164, 170, 176, 188
B_ZURUECK, B_IM_FLUR, TUER_ZU, HEILIG_AUS, LECKT, LEGT_SICH, SCHLAEFT = 194, 210, 214, 236, 236, 246, 250
FLUCHT = [14, 13, 11, 9, 7, 5, 3, 2, 1]        # Spalte des Hundes je Bild auf dem Rückweg ins Körbchen
SCHLEICHWEG = [(AUF, KX), (30, 6), (36, 6), (46, 11), (50, 11), (AM_STUHL, STAND_X)]   # hält zweimal inne
SPALT = [1, 1, 1, 1, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7]                   # Türöffnung in Spalten je Bild

HUND = {"b": FELL, "h": FELL, "t": FELL, "p": FELL, "s": FELL, "e": OHR, "a": NASE, "n": NASE, "c": HALSBAND,
        "z": ZU, "l": PINK}
# Hund von der Seite (Blick nach rechts): Rumpf und Kopf getrennt, der Kopf wird versetzt aufgesetzt
RUMPF_STEHT = ["t........", "tbbbbbbcc", ".bbbbbbbb", ".b.b..b.b", ".b.b..b.b"]             # Zeilen 10…14
RUMPF_TRAB = ["t........", "tbbbbbbcc", ".bbbbbbbb", ".b.b..b.b", "b...bb..b"]
RUMPF_DUCKT = [["ttbbbbbcc", ".bbbbbbbb", ".b.b..b.b"], ["ttbbbbbcc", ".bbbbbbbb", "..bb...bb"]]   # Zeilen 12…14
RUMPF_HOCH = ["......bcc..", ".....bbbb..", "....bbbbbpp", "....bbb....", "...bbbb....", "..bbbb.....",
              "..bbb......", "..bb.......", "..b.b......"]                                 # Zeilen 6…14
# Kopf: e Ohr, a Auge, s Schnauze (hell – eine dunkle Nasenspitze verschwände vor der dunklen Wand)
KOPF = ["ehah.", "ehhhs"]
KOPF_WACH = ["e....", "ehah.", "ehhhs"]        # Ohr gespitzt (eine Zeile höher)
KOPF_HINAUF = ["ehah.", "ehhhs", ".h..."]      # gereckt, mit Hals
LIEGT = ["..bbbbb.....", ".bbbbbcehzh.", "tbbbbbcehhhs"]                                   # Zeilen 10…12
LIEGT_WACH = ["..bbbbb.....", ".bbbbbcehah.", "tbbbbbcehhhs"]
LUGT_HOCH = [".......ehah.", "..bbbbbehhhs", ".bbbbbbcc...", "tbbbbbbbb..."]                 # Zeilen 9…12
# Hund von vorn, sitzend (Zeilen 5…12)
VORN = [".hhhhh.", "ehahahe", "ehhnhhe", ".hhhhh.", "..ccc..", ".bbbbb.", ".bbbbb.", "tbb.bb."]
VORN_ZU = VORN[:1] + ["ehzhzhe"] + VORN[2:]
VORN_ZUNGE = VORN[:3] + [".hhlhh."] + VORN[4:]
VORN_WEG = VORN[:1] + ["eahahhe", "ehnhhhe"] + VORN[3:]      # schaut weg (Gesicht eine Spalte nach links)
SCHEIN = [(1, 0), (2, 0), (3, 0), (4, 1), (3, 2), (2, 2), (1, 2), (0, 1)]                  # Ring 5×3, reihum

BAECKER = {"w": WEISS, "s": HAUT, "a": NASE, "r": ROT, "p": WEISS, "b": HOSE}
B_KOPF = [".www.", "wwwww", ".www.", ".ass.", ".sss."]                                    # Zeilen 1…5
B_LEIB = ["rrrrr", "rrrrr", "rpppr", "sppps", ".ppp.", ".ppp."]                            # Zeilen 6…11
B_BEINE = [[".b.b.", ".b.b.", ".b.b."], [".bbb.", "..b..", "..b.."]]                       # Zeilen 12…14


def keks(bild, x, y, form=HERZ):
    bild.figur(x, y, *form)


def tuer(bild, k):
    """Tür rechts; k Spalten weit offen (0 = zu, 7 = ganz auf: das Blatt steht quer)."""
    bild.rechteck(TX - 1, 1, TB + 2, 14, RAHMEN)
    bild.rechteck(TX, 2, TB, 13, TUER)
    if k:
        bild.rechteck(TX, 2, k, 13, LICHT)
        bild.rechteck(TX - 1 - k, 15, B, 1, BODEN_HELL)              # Lichtschein auf dem Boden
    if k < TB - 2:
        bild.setze(TX + 1 + k, 8, GOLD)                              # Knauf


def stuhl(bild, herz_da):
    bild.rechteck(SX, 1, 15, 2, HOLZ)                                # Lehne oben
    bild.rechteck(SX, 3, 1, 6, HOLZ)                                 # Lehnenpfosten
    bild.rechteck(SX + 14, 3, 1, 6, HOLZ)
    bild.rechteck(SX - 2, 9, 19, 1, SITZ)                            # Sitz steht über
    bild.rechteck(SX - 1, 10, 1, 5, HOLZ)                            # Beine
    bild.rechteck(SX + 15, 10, 1, 5, HOLZ)
    bild.rechteck(SX + 1, 8, 13, 1, BLECH)
    for n, (x, form) in enumerate(KEKSE):
        if n or herz_da:
            keks(bild, x, KEKS_Y, form)


def seite(bild, x0, rumpf, y_rumpf, kopf, kx, ky, links=False, breite=13):
    """Hund von der Seite: Rumpf ab (x0, y_rumpf), Kopf ab (x0 + kx, ky); links = gespiegelt.
    Liefert die Schnauzenspitze (x, y)."""
    def spalte(dx):
        return x0 + (breite - 1 - dx if links else dx)
    for dy, zeile in enumerate(rumpf):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(spalte(dx), y_rumpf + dy, HUND[c])
    for dy, zeile in enumerate(kopf):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(spalte(kx + dx), ky + dy, HUND[c])
    return spalte(kx + 4), ky + len(kopf) - 1 - (kopf is KOPF_HINAUF)


def maul_keks(bild, nase, links=False):
    """Das Herz im Maul: vor der Schnauzenspitze."""
    x, y = nase
    keks(bild, x - 2 if links else x, y - 1)


def weg(f, punkte):
    """Stückweise gleichmäßig zwischen (Bild, Wert)-Punkten."""
    for (f0, a), (f1, b) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            return round(a + (b - a) * (f - f0) / max(1, f1 - f0))
    return punkte[-1][1]


def hund(bild, f):
    if f < LUGT or f >= SCHLAEFT:                                    # schläft im Körbchen
        bild.figur(KX, 10, LIEGT, HUND)
    elif f < KOPF_HOCH_AB or f >= LEGT_SICH:                         # ein Auge auf
        bild.figur(KX, 10, LIEGT_WACH, HUND)
    elif f < AUF:                                                    # hebt den Kopf
        bild.figur(KX, 9, LUGT_HOCH, HUND)
    elif f < AM_STUHL:                                               # schleicht geduckt, hält zweimal inne
        x = weg(f, SCHLEICHWEG)
        haelt = any(a == b and f0 <= f < f1 for (f0, a), (f1, b) in zip(SCHLEICHWEG, SCHLEICHWEG[1:]))
        seite(bild, x, RUMPF_DUCKT[0 if haelt else (f // 3) % 2], 12, KOPF_WACH if haelt else KOPF, 7,
              9 if haelt else 10)
    elif f < HOCH:                                                   # steht vor dem Stuhl, schaut hinauf
        seite(bild, STAND_X, RUMPF_STEHT, 10, KOPF_HINAUF, 7, 8)
    elif f < RUNTER:                                                 # auf den Hinterbeinen am Stuhl
        if f < SCHNAPPT:                                             # schnuppert
            nase = seite(bild, HOCH_X, RUMPF_HOCH, 6, KOPF, 7 + (1 if (f // 4) % 3 == 0 else 0), 4)
        elif f < HAT:                                                # schnappt zu
            nase = seite(bild, HOCH_X, RUMPF_HOCH, 6, KOPF, 8, 5)
        else:
            nase = seite(bild, HOCH_X, RUMPF_HOCH, 6, KOPF, 7, 4)
        wedel = (f // 2) % 2 if f < SCHNAPPT else 0                  # Rute wedelt vor Aufregung
        bild.setze(HOCH_X + 1, 12, FELL)
        bild.setze(HOCH_X, 12 if wedel else 13, FELL)
        if f >= SCHNAPPT + 2:
            maul_keks(bild, nase)
    elif f < FLIEHT:                                                 # wieder unten; erstarrt, als die Tür aufgeht
        starr = f >= STARR
        hopst = f in (STARR, STARR + 1)
        nase = seite(bild, STAND_X, RUMPF_STEHT, 10 - hopst, KOPF_WACH if starr else KOPF, 7,
                     (8 if starr else 9) - hopst)
        maul_keks(bild, nase)
    elif f < SITZT:                                                  # flitzt zurück ins Körbchen
        t = f - FLIEHT
        satz = max(0, t - len(FLUCHT) + 3)                           # die letzten beiden Bilder: Satz ins Körbchen
        nase = seite(bild, FLUCHT[t], RUMPF_TRAB if f % 2 else RUMPF_STEHT, 10 - satz, KOPF_WACH, 7, 8 - satz,
                     links=True)
        maul_keks(bild, nase, links=True)
    else:                                                            # sitzt brav im Körbchen
        beaeugt = B_SCHAUT <= f < B_ZUCKT or B_IM_FLUR <= f < TUER_ZU + 8      # der Bäcker schaut her
        figur = VORN
        if HEILIG <= f < HEILIG_AUS and (f % 6 in (4, 5) if beaeugt else (f - HEILIG) % 24 in (18, 19)):
            figur = VORN_ZU                                          # Unschuldsblick: blinzelt, klimpert unter Aufsicht
        if B_STUTZT + 3 <= f < B_SCHAUT - 2:                         # der Bäcker zeigt auf die Lücke: schaut weg
            figur = VORN_WEG
        if WURF + 3 <= f < LANDET + 4 or (LECKT <= f < LEGT_SICH and (f - LECKT) % 5 < 3):
            figur = VORN_ZUNGE
        bild.figur(SITZ_X, 5, figur, HUND)
        takt = 2 if WURF <= f < LANDET + 4 else 4                    # wedelt; hält still, wenn der Bäcker schaut
        hoch = (f // takt) % 2 and not beaeugt and f >= SCHLUCKT
        bild.setze(SITZ_X - 1, 11 if hoch else 12, FELL)
        if f < SCHLUCKT:
            keks(bild, SITZ_X + 2, 7)
        elif f < SCHLUCKT + 4:                                       # Krümel
            t = f - SCHLUCKT
            bild.setze(SITZ_X + 1 - t // 2, 9 + t, ROT)
            bild.setze(SITZ_X + 5 + t // 2, 9 + t, ROT)
        flackert = HEILIG_AUS - 8 <= f < HEILIG_AUS and (HEILIG_AUS - f) in (8, 7, 4, 3)
        if HEILIG <= f < HEILIG_AUS and not flackert:                # Heiligenschein
            for dx, dy in SCHEIN:
                bild.setze(SITZ_X + 1 + dx, 1 + dy, GELB)
            if beaeugt:                                              # … glänzt, solange der Bäcker schaut
                dx, dy = SCHEIN[(f // 2) % len(SCHEIN)]
                bild.setze(SITZ_X + 1 + dx, 1 + dy, WEISS)


def baecker(bild, f, k):
    """Der Bäcker kommt durch die Tür zum Stuhl und geht wieder; solange er im Flur steht, ist nur zu
    sehen, was die k Spalten weit offene Tür freigibt (beim Schließen deckt ihn das Türblatt zu)."""
    if not B_DA <= f < TUER_ZU + 14:
        return
    x = weg(f, [(B_DA, BX_TUER + 5), (B_STUTZT - 1, BX_STUHL), (B_ZURUECK, BX_STUHL), (B_IM_FLUR - 1, BX_TUER)])
    grenze = TX + k if x >= BX_TUER else B
    geht = f < B_STUTZT or B_ZURUECK <= f < B_IM_FLUR
    zeigt = B_STUTZT + 3 <= f < B_SCHAUT - 2
    vor = -1 if zeigt or B_SCHAUT + 2 <= f < B_ZUCKT - 2 else 0      # beugt sich vor
    teile = ((x + vor, 1, B_KOPF, B_ZURUECK <= f < B_IM_FLUR),       # in der Tür dreht er sich noch einmal um
             (x, 6, B_LEIB, False), (x, 12, B_BEINE[(f // 3) % 2 if geht else 0], False))
    for x0, y0, zeilen, spiegeln in teile:
        for dy, zeile in enumerate(zeilen):
            for dx, c in enumerate(zeile):
                xx = x0 + (len(zeile) - 1 - dx if spiegeln else dx)
                if c != "." and xx < grenze:
                    bild.setze(xx, y0 + dy, BAECKER[c])
    if zeigt:                                                        # zeigt auf die Lücke
        bild.setze(x, 8, WAND)
        bild.setze(x, 9, WAND)
        bild.setze(x - 1, 7, ROT)
        bild.setze(x - 2, 7, HAUT)
    elif B_SCHAUT <= f < B_ZUCKT:                                    # Hände in die Hüften, mustert den Hund
        bild.setze(x - 1, 8, ROT)
        bild.setze(x + 5, 8, ROT)
    elif B_ZUCKT <= f < B_HOLT:                                      # zuckt mit den Schultern
        for dx, aussen in ((0, -1), (4, 5)):
            bild.setze(x + dx, 9, WAND)
            bild.setze(x + dx, 8, WAND)
            bild.setze(x + aussen, 6, ROT)
            bild.setze(x + aussen, 5, HAUT)
    elif B_HOLT <= f < WURF + 3:                                     # Arm nach vorn: neues Herz in der Hand, Wurf
        bild.setze(x, 9, WAND)
        bild.setze(x, 8, WAND)
        bild.setze(x - 1, 6, ROT)
        bild.setze(x - 2, 5 if f < WURF else 6, HAUT)
        if f < WURF:
            keks(bild, x - 4, 2)


def flug(bild, f):
    """Das neue Herz fliegt im Bogen aufs Blech."""
    if WURF <= f < LANDET:
        u = (f - WURF + 1) / (LANDET - WURF)
        x0, y0, x1, y1 = BX_STUHL - 4, 2, KEKSE[0][0], KEKS_Y
        keks(bild, round(x0 + (x1 - x0) * u), round(y0 + (y1 - y0) * u - 12 * u * (1 - u)))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, BODEN)
        bild.rechteck(0, 0, B, 1, GIRLANDE)                          # durchgehende Zeile: kostet fast nichts
        for x in KUGELN:
            bild.rechteck(x, 1, 2, 1, ROT)
        if TUER_AUF <= f < TUER_ZU:
            k = SPALT[min(f - TUER_AUF, len(SPALT) - 1)]
        elif TUER_ZU <= f < TUER_ZU + 14:
            k = 7 - (f - TUER_ZU) // 2
        else:
            k = 0
        tuer(bild, k)
        stuhl(bild, f < SCHNAPPT + 2 or f >= LANDET)
        bild.rechteck(0, 13, 14, 2, KORB)                            # Körbchen
        bild.setze(0, 12, KORB)
        bild.setze(13, 12, KORB)
        baecker(bild, f, k)
        hund(bild, f)
        flug(bild, f)
        liste.append(bild)
    return liste
