"""Tauwetter: An einem grauen Tauwetter-Tag fängt es an zu regnen. Der Schneemann mit Hut und
Karottennase sackt im Regen langsam in sich zusammen, der Hut rutscht ihm über ein Auge, die Äste
hängen, er schaut traurig, unter ihm wächst eine Pfütze. Zwei Kinder kommen mit einem roten Schirm
angerannt und halten ihn über ihn, der Regen prallt am Schirm ab; eines rückt ihm den Hut gerade,
und der Schneemann lächelt wieder. Als der Regen aufhört, klappen sie den Schirm zu, klopfen ihm
frischen Schnee an, bis er wieder groß ist, und laufen davon – die Runde geht ohne Sprung in sich
über. Kein Text – 255 Bilder.

0–8     trüber Tag, der Schneemann lächelt
8–196   es regnet (wenige schräge Striche); 36–90 sackt er in drei Stufen zusammen, ab 70 traurig
100–130 die Kinder rennen herein, ab 128 hält eins den Schirm schräg über ihn, ab 140 lächelt er
148–160 das andere Kind springt hoch und rückt den Hut gerade
206–214 der Schirm wird zugeklappt; 216–236 die Kinder klopfen Schnee an, er wächst wieder
238–254 die Kinder laufen hinaus, die Pfütze ist versickert

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Wiese und Matsch als waagerechte Bänder (alle Spalten
gleich), Regen nur aus wenigen kurzen Strichen in einer Farbe, vier kleine Schneereste,
Kinder drei Spalten breit.
"""
import random

from basis import B, BLAU, BRAUN, GELB, HAUT, ORANGE, PINK, Bild

NAME = "tauwetter"
TITEL = "Schirm für den Schneemann"
MODELL = "Opus 5.5 hoch"

HIMMEL = (52, 58, 72)                          # trüber, grauer Himmel (große Fläche, gedämpft)
WIESE = (26, 50, 24)                           # Gras schaut aus dem Schnee (Tauwetter)
MATSCH = (78, 86, 108)                         # nasser Schnee vorn
PFUETZE = (20, 50, 135)
REGEN = (40, 105, 235)
SPRITZER = (150, 195, 255)                     # Tropfen prallen ab
SCHNEE = (230, 235, 250)
SCHATTEN = (140, 150, 195)
KOHLE = (0, 0, 0)
HUT = BRAUN                                    # sehr dunkel, sonst leuchtet es orange
AST = BRAUN
SCHIRM = (230, 0, 20)
STOCK = (130, 130, 140)
HOSE = (20, 30, 110)
AUGE = (50, 25, 10)

WIESE_OBEN, BODEN = 10, 13                     # Zeilen: Wiese ab 10, Matsch ab 13
FUSS = 12                                      # unterste Zeile von Schneemann und Kindern
CX = 32                                        # Mitte des Schneemanns

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
REGEN_AN, REGEN_AUS = 8, 196                   # in diesem Fenster fallen neue Tropfen los
STUFEN = (36, 62, 90)                          # hier sackt er jeweils eine Stufe zusammen
TRAURIG, LAECHELT = 70, 140
PFUETZE_VON, PFUETZE_BIS = 24, 120             # die Pfütze wächst …
VERSICKERT_VON, VERSICKERT_BIS = 204, 246      # … und versickert wieder
R_KOMMT, R_DA, SCHRAEG = 100, 124, 128         # Kind mit Schirm von rechts
L_KOMMT, L_DA = 108, 130                       # zweites Kind von links
HUT_SPRUNG, HUT_GERADE = 148, 154
ZU_VON, ZU_BIS = 206, 214                      # Schirm zuklappen
KLOPFEN, WIEDER_GROSS = 216, (222, 229, 236)   # beim Klopfen wächst er Stufe um Stufe
WEG_VON, WEG_BIS = 238, 254

R_X, L_X = CX + 6, CX - 9                      # linke Spalte der Kinder, wenn sie stehen
PFUETZE_MAX = 22
RESTE = [(3, 11, 3), (14, 12, 2), (50, 12, 3), (58, 11, 2)]          # Schneereste auf der Wiese: x, y, Breite
RINNSAL = range(30, 124, 8)                    # hier rinnt ein Tropfen Schmelzwasser herab

# ── Figuren ────────────────────────────────────────────────────────
# Schneemann-Teile (w Schnee, s Schatten, k Kohle, n Nase, m Mund), jede Zeile um CX zentriert.
BASIS = {0: [".wwwwwww.", "wwwwwwwws", ".wwwwwss."],
         2: [".wwwwwww.", "wwwwwwwws", "wwwwwwwwwss"],
         3: [".wwwwwwwww.", "wwwwwwwwsss"]}
MITTE = {0: [".wwwww.", "wwwkwws", ".wwwss."],
         1: [".wwwww.", "wwwkwss"]}


def kopf(hoch, froh):
    """Kopf fünf breit; der Mund ist ein kleiner Bogen (froh nach oben, traurig nach unten)."""
    mund = ["wmwmw", ".wmw."] if froh else ["wwmww", ".mwm."]
    zeilen = ["wkwkw", "wwnnn"] + mund
    return ([".www."] + zeilen) if hoch else zeilen


HUT_GERADE_SPRITE = [".hhh.", "hhhhh"]
HUT_SCHIEF = ["..hhh", "hhh.."]
SCHNEEMANN_FARBEN = {"w": SCHNEE, "s": SCHATTEN, "k": KOHLE, "n": ORANGE, "m": KOHLE, "h": HUT}

KIND_R = {"m": GELB, "h": HAUT, "a": AUGE, "j": BLAU, "b": HOSE}
KIND_L = {"m": PINK, "h": HAUT, "a": AUGE, "j": (0, 190, 70), "b": HOSE}
KIND = ["mmm", "hha", "jjj", "jjj"]            # Blick nach rechts
BEINE = [["bbb", "b.b"], ["bbb", ".b."]]

# Regentropfen: feste Plätze, jeder fällt alle 17 Bilder neu (Spalte je Fall neu ausgelost)
TROPFEN, TAKT = 16, 17
_z = random.Random(123)
PHASEN = [_z.randrange(TAKT) for _ in range(TROPFEN)]


def stufe(f):
    """Wie weit der Schneemann zusammengesackt ist (0 groß … 3)."""
    if f >= KLOPFEN:
        return 3 - sum(f >= g for g in WIEDER_GROSS)
    return sum(f >= s for s in STUFEN)


def pfuetze_breite(f):
    if f < PFUETZE_VON or f >= VERSICKERT_BIS:
        return 0
    if f < VERSICKERT_VON:
        return round(PFUETZE_MAX * min(1, (f - PFUETZE_VON) / (PFUETZE_BIS - PFUETZE_VON)) / 2) * 2
    return round(PFUETZE_MAX * (VERSICKERT_BIS - f) / (VERSICKERT_BIS - VERSICKERT_VON) / 2) * 2


def zeilen_zentriert(bild, zeilen, unten, dx=0):
    """Zeichnet Zeilen um CX zentriert, unterste Zeile auf `unten`; liefert die oberste Zeile."""
    oben = unten - len(zeilen) + 1
    for k, z in enumerate(zeilen):
        bild.figur(CX - len(z) // 2 + dx, oben + k, [z], SCHNEEMANN_FARBEN)
    return oben


def schneemann(bild, f):
    k = stufe(f)
    froh = f < TRAURIG or f >= LAECHELT
    basis = BASIS[0 if k < 2 else k]
    mitte = MITTE[0 if k == 0 else 1]
    oben = zeilen_zentriert(bild, basis, FUSS)
    mitte_oben = zeilen_zentriert(bild, mitte, oben - 1)
    kopf_oben = zeilen_zentriert(bild, kopf(k < 2, froh), mitte_oben - 1)
    for s in (-1, 1):                                                # Äste: froh nach oben, sonst hängend
        y = mitte_oben + (1 if k == 0 else 0)
        if froh:
            pkt = [(4, y), (5, y - 1), (6, y - 2)]
        else:
            pkt = [(4, y), (5, y + 1), (6, y + 1)]
        for dx, yy in pkt:
            bild.setze(CX + s * dx, yy, AST)
    # Hut: rutscht beim Zusammensacken zur Seite, bis er schief über einem Auge hängt
    if k == 0 or f >= HUT_GERADE:
        dx, dy, form = 0, 0, HUT_GERADE_SPRITE
    elif k == 1:
        dx, dy, form = 1, 0, HUT_GERADE_SPRITE
    elif k == 2:
        dx, dy, form = 1, 0, HUT_SCHIEF
    else:
        dx, dy, form = 2, 1, HUT_SCHIEF
    bild.figur(CX - 2 + dx, kopf_oben - 2 + dy, form, SCHNEEMANN_FARBEN)


def schmelzwasser(bild, f):
    """Ein heller Tropfen rinnt am Rand des Schneemanns hinunter (abwechselnd links und rechts)."""
    for n, start in enumerate(RINNSAL):
        t = f - start
        if not 0 <= t < 5:
            continue
        seite = 1 if n % 2 else -1
        y = FUSS - 4 + t
        rand = None
        for dx in range(7):                                          # äußerster Schnee in dieser Zeile
            if bild.hole(CX + seite * dx, y) in (SCHNEE, SCHATTEN):
                rand = CX + seite * dx
        if rand is not None:
            bild.setze(rand, y, SPRITZER)


def kind(bild, x, farben, schritt=0, links=False, dy=0):
    bild.figur(x, FUSS - 5 + dy, KIND + BEINE[schritt], farben, spiegeln=links)


def schirm_offen(bild, mitte, breite):
    """Aufgespannter Schirm: Dach in Zeile 1–2, oben eine kleine Spitze."""
    halb = breite // 2
    bild.rechteck(mitte - halb + 1, 1, breite - 2, 1, SCHIRM)
    bild.rechteck(mitte - halb, 2, breite, 1, SCHIRM)
    bild.setze(mitte, 0, STOCK)


def schirm(f):
    """(Mitte des Dachs, Breite) oder None, wenn der Schirm zu ist bzw. fehlt."""
    if f < R_KOMMT or f >= ZU_BIS:
        return None
    x = kind_r_x(f) - 1                                              # Hand über dem Kind
    if f >= R_DA:
        x -= min(2, (f - R_DA) * 2 // (SCHRAEG - R_DA))              # schräg über den Schneemann
    breite = 15
    if f >= ZU_VON:
        breite = 15 - 4 * ((f - ZU_VON) * 3 // (ZU_BIS - ZU_VON) + 1)
        x = R_X - 1 - (R_X - 1 - x) * (ZU_BIS - f) // (ZU_BIS - ZU_VON)
    return x, breite


def kind_r_x(f):
    if f < R_DA:
        return round(B + 1 + (R_X - B - 1) * (f - R_KOMMT) / (R_DA - R_KOMMT))
    if f >= WEG_VON:
        return round(R_X + (B + 1 - R_X) * (f - WEG_VON) / (WEG_BIS - WEG_VON))
    return R_X


def kind_l_x(f):
    if f < L_DA:
        return round(-4 + (L_X + 4) * (f - L_KOMMT) / (L_DA - L_KOMMT))
    if f >= WEG_VON:
        return round(L_X + (-4 - L_X) * (f - WEG_VON) / (WEG_BIS - WEG_VON))
    return L_X


def kinder(bild, f):
    klopft = KLOPFEN <= f < WEG_VON and (f - KLOPFEN) % 4 < 2       # Arm hoch beim Schneeklopfen
    # Kind mit dem Schirm (von rechts, Blick nach links)
    if R_KOMMT <= f < WEG_BIS:
        x = kind_r_x(f)
        rennt = f < R_DA or f >= WEG_VON
        kind(bild, x, KIND_R, (f // 2) % 2 if rennt else 0, links=True)
        s = schirm(f)
        if s:                                                        # Arm hoch, Stock zum Dach
            bild.setze(x - 1, 7, BLAU)
            bild.setze(x - 1, 6, HAUT)
            bild.linie(s[0], 3, x - 1, 5, STOCK)
            schirm_offen(bild, *s)
        elif f < ZU_BIS + 2:                                         # zugeklappt, noch erhoben
            bild.setze(x - 1, 7, BLAU)
            bild.setze(x - 1, 6, HAUT)
            bild.rechteck(x - 1, 2, 1, 4, SCHIRM)
        else:                                                        # zugeklappt am Rücken
            bild.rechteck(x + 3, 7, 1, 4, SCHIRM)
            bild.setze(x + 3, 11, STOCK)
            if klopft:
                bild.setze(x - 1, 9, HAUT)
    # zweites Kind (von links, Blick nach rechts)
    if L_KOMMT <= f < WEG_BIS:
        x = kind_l_x(f)
        rennt = f < L_DA or f >= WEG_VON
        dy = 0
        if HUT_SPRUNG <= f < HUT_GERADE + 4:                         # springt hoch zum Hut
            dy = -2 if f < HUT_GERADE + 1 else -1
            bild.setze(x + 3, FUSS - 5 + dy - 1, HAUT)
            bild.setze(x + 3, FUSS - 5 + dy, (0, 190, 70))
        kind(bild, x, KIND_L, (f // 2) % 2 if rennt else 0, dy=dy)
        if klopft:
            bild.setze(x + 3, 9, HAUT)


def regen(bild, f):
    """Schräge Striche (zwei Pixel), fallen zwei Zeilen je Bild und treiben nach links; auf dem
    Schirm prallen sie ab, in der Pfütze ziehen sie einen kleinen Ring."""
    s = schirm(f)
    pf = pfuetze_breite(f) // 2
    for i, phase in enumerate(PHASEN):
        t = (f - phase) % TAKT
        geburt = f - t
        if not REGEN_AN <= geburt <= REGEN_AUS:
            continue
        x0 = random.Random(geburt * 31 + i).randrange(4, B + 6)
        for tt in range(t + 1):                                      # Weg bis jetzt verfolgen
            x, y = x0 - tt, 2 * tt - 1
            dach = s and abs(x - s[0]) <= s[1] // 2
            if dach and y >= 1:                                      # prallt vom Schirm ab
                if tt >= t - 1:                                      # zwei Bilder lang, nach außen
                    weit = 1 + t - tt
                    bild.setze(x - weit, 0, SPRITZER)
                    bild.setze(x + weit, 0, SPRITZER)
                break
            if y >= BODEN:
                if tt == t and abs(x - CX) <= pf:
                    bild.setze(x - 1, BODEN, SPRITZER)
                    bild.setze(x + 1, BODEN, SPRITZER)
                break
            if tt == t:
                bild.setze(x, y, REGEN)
                bild.setze(x + 1, y - 1, REGEN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        bild.rechteck(0, WIESE_OBEN, B, BODEN - WIESE_OBEN, WIESE)
        bild.rechteck(0, BODEN, B, 16 - BODEN, MATSCH)
        for x, y, b in RESTE:
            bild.rechteck(x, y, b, 1, SCHATTEN)
        w = pfuetze_breite(f)
        if w:
            bild.rechteck(CX - w // 2, BODEN, w + 1, 1, PFUETZE)
            if w > 6:
                bild.rechteck(CX - w // 2 + 3, BODEN + 1, w - 5, 1, PFUETZE)
        regen(bild, f)
        schneemann(bild, f)
        schmelzwasser(bild, f)
        kinder(bild, f)
        liste.append(bild)
    return liste
