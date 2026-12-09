"""Das Gedicht: Heiligabend zu Hause. Links sitzt Opa (weißes Haar, Bart, grüne Jacke) im roten Sessel,
rechts steht der Christbaum mit den Geschenken, dazwischen das Kind im blauen Kleid mit Zopf. Es macht
einen Knicks und sagt sein Gedicht auf: In der Sprechblase wächst Zeile um Zeile, Opa nickt den Takt
mit. In der dritten Zeile bleibt es stecken – die Zeilen verschwinden, drei Punkte erscheinen, das
Kind tritt von einem Bein aufs andere und schielt zu den Geschenken, Opa beugt sich vor und hilft mit
der Hand nach. Da streckt es ihm die Zunge heraus, dreht sich um, rennt zu den Geschenken und hüpft mit
dem kleinen Paket über dem Kopf. Opa wirft den Kopf zurück, lacht und klopft sich aufs Knie; dann winkt
er das Kind zurück, es legt das Paket hin und trottet wieder an seinen Platz – 255 Bilder, die Runde
geht ohne Sprung in sich über.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln
und spaltenweise komprimiert. Darum einfarbige Wand ohne Bodenzeile, der Sessel ein glatter Block, der
Baum in drei Etagen, je zwei gleiche Spalten breit gestuft (ein glatter Kegel kostet je Bild 23 Bytes
mehr), Kerzen und Kugeln darum zwei Pixel breit, das kleine Paket mit demselben gelben Band wie das
rote darunter; die Sprechblase gibt es nur, solange das Kind spricht.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange – hier gibt es kein Holz, die Haut
ist blass wie HAUT, Opas Schuhe sind sehr dunkel.
"""
from basis import GELB, GOLD, HAUT, PINK, ROT, WEISS, Bild

NAME = "gedicht_aufsagen"
TITEL = "Das Gedicht"
MODELL = "Fable xhigh"

RUNDE = 255
WAND = (14, 8, 36)

# ── Ablauf ─────────────────────────────────────────────────────────
KNICKS0, KNICKS1 = 6, 14                       # das Kind macht einen Knicks
BLASE_AN = 16                                  # die Sprechblase erscheint
# Wörter des Gedichts: Beginn, Zeile der Blase, Abstand vom linken Innenrand, Länge
WORTE = [(18, 2, 0, 3), (23, 2, 4, 2), (28, 2, 7, 4),
         (38, 4, 0, 2), (43, 4, 3, 4), (48, 4, 8, 3),
         (58, 6, 0, 4), (63, 6, 5, 2)]
STOCKT = 68                                    # bleibt stecken
AEH = [(72, 76), (80, 84)]                     # „äh …“: Mund offen, ein Stummel blinkt
PUNKTE = 90                                    # die Zeilen sind weg, Punkte erscheinen (alle 7 Bilder einer)
SCHIELT0, SCHIELT1 = 110, 122                  # Kopf dreht sich zu den Geschenken
BLASE_WEG = 122
ZUNGE0, ZUNGE1 = 126, 148                      # Zunge heraus
ZUNGE_PAUSE = (135, 137)                       # kurz eingezogen, dann noch einmal
RENNT0, RENNT1 = 150, 166                      # rennt zu den Geschenken
NIMMT = 169                                    # das kleine Paket wandert in zwei Bildern über den Kopf
ZEIGT0, ZEIGT1 = 186, 212                      # dreht sich mit dem Paket zu Opa
LEGT = 214                                     # legt es in zwei Bildern zurück
GEHT0, GEHT1 = 222, 248                        # trottet an seinen Platz zurück
OPA_HILFT0, OPA_HILFT1 = 96, 126               # beugt sich vor, Hand hilft nach
OPA_STUTZT, OPA_LACHT0, OPA_LACHT1 = 128, 142, 208
OPA_WINKT1 = 226                               # winkt das Kind zurück

# ── Sessel und Opa (links, Blick nach rechts) ──────────────────────
SESSEL = (110, 0, 24)
JACKE = (0, 150, 60)
HOSE = (70, 70, 110)
SCHUH = (90, 40, 0)
AUGE = (20, 10, 0)
MUND = (230, 0, 40)
OPA_KOPF = [".www.", "wwwhh", "wwhah", "wwwww", ".www."]        # ab (3, 3): Haar, Gesicht, Bart
LACHER = [[(9, 2), (10, 1), (11, 4), (12, 4)], [(10, 3), (11, 2), (12, 6), (13, 6)]]   # Lachstriche, zwei Lagen

# ── Kind ───────────────────────────────────────────────────────────
PLATZ, BEI_PAKETEN = 28, 42                    # Mitte des Kindes beim Aufsagen und bei den Geschenken
HAAR = GELB
KLEID = (0, 150, 255)
STRUMPF = (200, 200, 225)
MUND_KIND = (150, 0, 30)

# ── Sprechblase ────────────────────────────────────────────────────
BLASE_X, BLASE_B, BLASE_H = 11, 13, 9          # linke Kante, Breite, Höhe (Zeilen 0 bis 8)
RAND = (110, 110, 150)
SCHRIFT = (255, 240, 200)

# ── Christbaum und Geschenke (rechts) ──────────────────────────────
BAUM_X = 57
TANNE = (0, 120, 30)
STUFEN = [0, 2, 2, 2, 2, 4, 4, 4, 4, 6, 6, 6, 6, 6]              # halbe Breite der Zeilen 2 bis 15: Etagen
KERZEN = [(1, 2, 0, 15), (3, 6, 6, 17), (5, 10, 3, 15)]          # Abstand zur Mitte (zwei breit), Zeile, Phase, Periode
KUGELN = [(1, 5), (3, 9)]
PAKET_X, PAKET_Y = 46, 10                      # das kleine Paket liegt oben auf dem roten


def sessel(bild):
    bild.rechteck(0, 3, 3, 13, SESSEL)                               # hohe Lehne
    bild.rechteck(3, 13, 6, 3, SESSEL)                               # Sitz


def opa(bild, f):
    kx = ky = 0
    mund = False
    arm = "schoss"
    if any(start <= f < start + 2 for start, *_ in WORTE):           # nickt den Takt mit
        ky = 1
    if OPA_HILFT0 <= f < OPA_HILFT1:
        kx, arm = 1, "vor"
    elif OPA_STUTZT <= f < OPA_LACHT0:
        ky, mund = -1, True
    elif OPA_LACHT0 <= f < OPA_LACHT1:
        mund = True
        if ((f - OPA_LACHT0) // 3) % 2 == 0:                         # Kopf zurück, Hand hoch
            kx, ky, arm = -1, -1, "hoch"
        else:                                                        # … und aufs Knie
            arm = "knie"
        for x, y in LACHER[((f - OPA_LACHT0) // 3) % 2]:
            bild.setze(x, y, GELB)
    elif OPA_LACHT1 <= f < OPA_WINKT1:
        arm = "winkt"
    bild.rechteck(4, 7, 3, 2, JACKE)                                 # Kragen und Schultern
    bild.rechteck(4, 9, 4, 3, JACKE)
    bild.rechteck(4, 12, 7, 1, HOSE)                                 # Oberschenkel
    bild.rechteck(9, 13, 2, 2, HOSE)
    bild.rechteck(9, 15, 2, 1, SCHUH)
    bild.figur(3 + kx, 3 + ky, OPA_KOPF, {"w": WEISS, "h": HAUT, "a": AUGE})
    if mund:
        bild.rechteck(6 + kx, 6 + ky, 2, 1, MUND)
    if arm == "vor":
        bild.setze(8, 10, JACKE)
        bild.setze(9, 9, HAUT)
    elif arm == "knie":
        bild.setze(8, 11, JACKE)
        bild.setze(9, 11, HAUT)
    elif arm != "schoss":                                            # hoch oder winkt
        bild.setze(8, 8, JACKE)
        bild.setze(9, 7, JACKE if arm == "winkt" else HAUT)
        if arm == "winkt":
            bild.setze(8 if (f // 3) % 2 else 9, 6, HAUT)


def baum(bild, f):
    for k, halb in enumerate(STUFEN):
        bild.rechteck(BAUM_X - halb, 2 + k, 2 * halb + 1, 1, TANNE)
    bild.rechteck(BAUM_X, 0, 1, 2, GELB)
    for dx, y, phase, periode in KERZEN:
        farbe = GELB if (f + phase) % periode < periode * 0.6 else GOLD
        bild.rechteck(BAUM_X - dx - 1, y, 2, 1, farbe)
        bild.rechteck(BAUM_X + dx, y, 2, 1, farbe)
    for dx, y in KUGELN:
        bild.rechteck(BAUM_X - dx - 1, y, 2, 1, ROT)
        bild.rechteck(BAUM_X + dx, y, 2, 1, ROT)


def geschenke(bild):
    bild.rechteck(45, 12, 5, 4, ROT)
    bild.rechteck(47, 12, 1, 4, GELB)


def paket(bild, x, y):
    """Das kleine Paket, drei breit und zwei hoch; (x, y) ist die linke obere Ecke."""
    bild.rechteck(x, y, 3, 2, PINK)
    bild.rechteck(x + 1, y, 1, 2, GELB)


def blase(bild, f):
    if not BLASE_AN <= f < BLASE_WEG:
        return
    x0, x1, y1 = BLASE_X, BLASE_X + BLASE_B - 1, BLASE_H - 1
    bild.rechteck(x0 + 1, 0, BLASE_B - 2, 1, RAND)
    bild.rechteck(x0 + 1, y1, BLASE_B - 2, 1, RAND)
    bild.rechteck(x0, 1, 1, BLASE_H - 2, RAND)
    bild.rechteck(x1, 1, 1, BLASE_H - 2, RAND)
    bild.setze(x1 + 1, y1 + 1, RAND)                                 # Zipfel zum Mund
    if f < PUNKTE:                                                   # Zeilen wachsen Wort für Wort
        for start, zeile, ab, lang in WORTE:
            if f >= start:
                bild.rechteck(x0 + 1 + ab, zeile, min(lang, f - start + 1), 1, SCHRIFT)
        if any(a <= f < b for a, b in AEH):
            bild.setze(x0 + 9, 6, SCHRIFT)
    else:                                                            # … dann nur noch drei Punkte
        for k in range(3):
            if f >= PUNKTE + 2 + 7 * k:
                bild.rechteck(x0 + 2 + 3 * k, 4, 2, 2, SCHRIFT)


def spricht(f):
    if any(a <= f < b for a, b in AEH):
        return True
    return any(start <= f < start + 5 for start, *_ in WORTE) and f % 4 < 2


def kind(bild, cx, d, oy=0, kopf_d=None, vor=0, beine="steh", arme="ruecken", mund=False, zunge=False,
         zopf="haengt"):
    """Das Kind, fünf Spalten um die Mitte cx, Blick nach d (+1 rechts, −1 links); der Kopf kann sich
    für sich drehen (kopf_d) und vorrecken (vor)."""
    kd = kopf_d or d
    kx = cx + kd * vor

    def k(dx, y, farbe):                                             # Kopf
        bild.setze(kx + kd * dx, y + oy, farbe)

    def p(dx, y, farbe):                                             # Rumpf, Arme, Beine
        bild.setze(cx + d * dx, y + oy, farbe)

    for dx in (-1, 0, 1):                                            # Kleid
        for y in (10, 11, 12):
            p(dx, y, KLEID)
    for dx in range(-2, 3):
        p(dx, 13, KLEID)
    if beine == "steh":
        for dx in (-1, 1):
            p(dx, 14, STRUMPF)
            p(dx, 15, STRUMPF)
    elif beine == "weit":                                            # Laufschritt, Beine gespreizt
        p(-1, 14, STRUMPF)
        p(1, 14, STRUMPF)
        p(-2, 15, STRUMPF)
        p(2, 15, STRUMPF)
    else:                                                            # Beine beisammen
        p(0, 14, STRUMPF)
        p(0, 15, STRUMPF)
    if arme == "vor":
        p(2, 11, KLEID)
        p(3, 11, HAUT)
    elif arme == "schwung":
        p(2 if beine == "weit" else -2, 11, HAUT)
    elif arme == "hoch":                                             # hält das Paket über den Kopf
        for dx in (-2, 2):
            p(dx, 6, KLEID)
            p(dx, 5, HAUT)
    for dx in (-1, 0, 1):                                            # Haar
        k(dx, 6, HAAR)
    for dx in range(-2, 3):
        k(dx, 7, HAAR)
    for y in (8, 9):
        k(-2, y, HAAR)
        k(-1, y, HAAR)
        k(0, y, HAUT)
        k(1, y, HAUT)
        k(2, y, HAUT)
    k(1, 8, AUGE)
    if mund:
        k(2, 9, MUND_KIND)
    if zunge:
        k(3, 9, ROT)
        k(4, 9, ROT)
    if zopf == "haengt":
        k(-3, 8, HAAR)
        k(-4, 9, HAAR)
        k(-4, 10, HAAR)
    else:                                                            # fliegt beim Rennen
        k(-3, 8, HAAR)
        k(-4, 8, HAAR)
        k(-5, 7, HAAR)


def kind_im_bild(bild, f):
    """Stellt das Kind je nach Abschnitt; liefert die Lage des kleinen Pakets (linke obere Ecke)."""
    liegt = (PAKET_X, PAKET_Y)
    if f < KNICKS0 or f >= GEHT1:
        kind(bild, PLATZ, -1)
    elif f < KNICKS1:
        kind(bild, PLATZ, -1, oy=1)
    elif f < PUNKTE:
        kind(bild, PLATZ, -1, mund=spricht(f))
    elif f < SCHIELT0:                                               # tritt von einem Bein aufs andere
        kind(bild, PLATZ + ((f - PUNKTE) // 6) % 2, -1)
    elif f < SCHIELT1:
        kind(bild, PLATZ, -1, kopf_d=1)
    elif f < ZUNGE0:
        kind(bild, PLATZ, -1)
    elif f < ZUNGE1:
        t = f - ZUNGE0
        raus = not ZUNGE_PAUSE[0] <= f < ZUNGE_PAUSE[1]
        kind(bild, PLATZ, -1, oy=-1 if t < 3 or 11 <= t < 14 else 0, vor=1, zunge=raus, mund=not raus)
    elif f < RENNT0:
        kind(bild, PLATZ, 1)
    elif f < RENNT1:
        cx = PLATZ + round((f - RENNT0 + 1) * (BEI_PAKETEN - PLATZ) / (RENNT1 - RENNT0))
        kind(bild, cx, 1, beine="weit" if (f // 2) % 2 else "eng", arme="schwung", zopf="fliegt")
    elif f < NIMMT:
        kind(bild, BEI_PAKETEN, 1, arme="vor")
    elif f < NIMMT + 2:
        kind(bild, BEI_PAKETEN, 1, arme="vor")
        return [(BEI_PAKETEN + 2, 8), (BEI_PAKETEN, 6)][f - NIMMT]
    elif f < LEGT:                                                   # hüpft mit dem Paket über dem Kopf
        oy = -1 if (f - NIMMT) % 8 < 3 else 0
        kind(bild, BEI_PAKETEN, -1 if ZEIGT0 <= f < ZEIGT1 else 1, oy=oy, arme="hoch")
        return (BEI_PAKETEN - 1, 4 + oy)
    elif f < LEGT + 2:
        kind(bild, BEI_PAKETEN, 1, arme="vor")
        return [(BEI_PAKETEN, 6), (BEI_PAKETEN + 2, 8)][f - LEGT]
    elif f < LEGT + 6:
        kind(bild, BEI_PAKETEN, 1, arme="vor")
    elif f < GEHT0:
        kind(bild, BEI_PAKETEN, -1)
    else:
        cx = BEI_PAKETEN - round((f - GEHT0 + 1) * (BEI_PAKETEN - PLATZ) / (GEHT1 - GEHT0))
        kind(bild, cx, -1, beine="steh" if (f // 3) % 2 else "eng")
    return liegt


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        sessel(bild)
        opa(bild, f)
        baum(bild, f)
        geschenke(bild)
        blase(bild, f)
        lage = kind_im_bild(bild, f)
        paket(bild, *lage)
        liste.append(bild)
    return liste
