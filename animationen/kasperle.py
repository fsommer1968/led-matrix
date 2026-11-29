"""Puppentheater auf dem Weihnachtsmarkt: Zwischen zwei Marktbuden steht eine kleine Puppenbühne
mit rotem Vorhang, davor die Hinterköpfe von fünf Kindern mit bunten Mützen. Der Vorhang geht auf,
eine Handpuppe mit roter Zipfelmütze taucht auf und schaut sich um. Rechts kommt ein grünes,
freundliches Drächlein hoch und pustet ihr ein Rauchwölkchen entgegen – die Puppe duckt sich weg.
Dann jagt sie das Drächlein hin und her: Es taucht ab und hinter ihrem Rücken wieder auf, pustet,
flieht, bis die Puppe es in der Ecke stellt; es zittert und pustet ihr ins Gesicht. Dann zieht es
mit ihr zur Mitte, pustet ein Herzwölkchen, beide hüpfen zusammen, verbeugen sich zweimal und
tauchen ab, der Vorhang geht zu. Bei den Höhepunkten hüpfen die Kinder hoch und reißen am Schluss
die Arme in die Luft; vor der Vorstellung hüpft mal eins ungeduldig. Die Runde geht ohne Sprung in
sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; teuer ist jede Spalte, die anders ist als ihre Nachbarin.
Darum einfarbiger Nachthimmel ohne Sterne, Bühne und Buden aus lauter gleichen Spalten
(Vorhangfalten senkrecht, keine Fransen; Holz in sehr dunklem Braun, das auf den LEDs sonst orange
leuchtet), Kinder drei gleiche Spalten breit ohne Bommel, Jacken in nur zwei Farben. Gemessen:
sechs bunte Kinder mit Bommel kosteten 32 KB, zwei kleine Tannen statt der Buden 16 KB.
"""
from basis import B, GELB, HAUT, NACHTBLAU, PINK, WEISS, Bild, dimmen

NAME = "kasperle"
TITEL = "Puppentheater am Markt"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = NACHTBLAU
DACH_SCHNEE = (160, 170, 210)
RAHMEN = (49, 19, 0)                           # Bühnenrahmen (wie HELLBRAUN)
LEISTE = (58, 26, 4)                           # Spielleiste, auf der die Puppen spielen
KULISSE = (0, 14, 48)                          # Hintergrund der Bühne, gedämpft
VORHANG = (210, 0, 15)
FALTE = (120, 0, 10)
VOLANT = (170, 0, 12)                          # Vorhangkante oben
TUCH = (70, 0, 12)                             # Stoff unter der Spielleiste (gedämpft)
SCHNEE = (120, 130, 175)                       # Schnee am Boden (gedämpft)
MARKISE = (200, 0, 20)                         # Marktbuden am Rand
STREIFEN = (190, 200, 235)
LICHT = (130, 85, 15)                          # warmes Licht in der Bude (gedämpft)
THEKE = (49, 19, 0)
FRONT = (0, 90, 20)

MUETZE = (225, 0, 20)                          # Zipfelmütze der Puppe
HEMD = (255, 190, 0)
NASE = (255, 60, 60)
AUGE = (40, 20, 10)
DRACHE = (0, 200, 40)
BAUCH = (150, 240, 60)
ZACKEN = (255, 150, 0)
PUPILLE = (0, 0, 0)
RAUCH = (150, 150, 175)
RAUCH_ALT = (80, 80, 100)
HERZ = (255, 90, 150)
HAAR = (49, 19, 0)                             # wie HELLBRAUN

# ── Bühne ──────────────────────────────────────────────────────────
LINKS, RECHTS = 12, 51                         # Bühnenöffnung (Spalten)
OBEN, UNTEN = 3, 9                             # Bühnenöffnung (Zeilen), darunter die Spielleiste
SPIEL_Y = 3                                    # oberste Zeile einer Puppe, wenn sie ganz oben ist
VERSTECKT = 8                                  # so weit abgesenkt ist die Puppe unsichtbar

# Vorhang: Breite jeder Hälfte (geschlossen 20, offen 3)
AUF_VON, AUF_BIS, ZU_VON, ZU_BIS = 10, 22, 214, 226

# ── Figuren ────────────────────────────────────────────────────────
# Handpuppe (Blick nach rechts): o Bommel, m Mütze, h Gesicht, a Auge, n Nase, k Hand, j Hemd
PUPPE = ["o....", "mm...", ".mmm.", ".hha.", ".hhhn", "kjjjk", ".jjj.", ".jjj."]
PUPPE_HOCH = ["o....", "mm...", ".mmm.", "khhak", ".hhhn", ".jjj.", ".jjj.", ".jjj."]
PUPPE_FARBEN = {"o": WEISS, "m": MUETZE, "h": HAUT, "a": AUGE, "n": NASE, "k": HAUT, "j": HEMD}
# Drächlein (Blick nach rechts): z Zacken, g grün, e Auge, p Pupille, b Bauch; Maul in Zeile 2
DRACHE_BILD = ["...z.z..", "...gggg.", "...gepgg", "z..ggggg", "gz.gbg..", ".gggbg..", "..ggbg..",
               "..ggbg.."]
DRACHE_FARBEN = {"z": ZACKEN, "g": DRACHE, "e": WEISS, "p": PUPILLE, "b": BAUCH}

# Wege: (Bild, Mitte x, Absenkung); dazwischen gleitend. Blickrichtung ab dem Bild: +1 rechts, -1 links
PUPPE_WEG = [(0, 24, VERSTECKT), (24, 24, VERSTECKT), (29, 24, 0), (46, 24, 0), (49, 24, VERSTECKT),
             (54, 24, VERSTECKT), (57, 24, 0), (60, 24, 0), (74, 39, 0), (100, 39, 0), (114, 27, 0),
             (134, 27, 0), (150, 36, 0), (164, 36, 0), (172, 26, 0), (186, 26, 0), (189, 26, 2),
             (192, 26, 0), (195, 26, 2), (198, 26, 0), (201, 26, 0), (207, 26, VERSTECKT),
             (RUNDE, 24, VERSTECKT)]
PUPPE_BLICK = [(0, 1), (32, -1), (36, 1), (78, -1), (83, 1), (98, -1), (118, 1), (122, -1),
               (132, 1), (164, -1), (172, 1)]
PUPPE_ARME = [(36, 44), (60, 74), (102, 114), (136, 150), (186, 207)]       # Arme hoch beim Jagen
DRACHE_WEG = [(0, 42, VERSTECKT), (36, 42, VERSTECKT), (40, 42, 0), (60, 42, 0), (70, 45, 0),
              (74, 45, VERSTECKT), (88, 24, VERSTECKT), (92, 24, 0), (100, 24, 0), (110, 18, 0),
              (114, 18, VERSTECKT), (124, 44, VERSTECKT), (128, 44, 0), (164, 44, 0), (172, 38, 0),
              (186, 38, 0), (189, 38, 2), (192, 38, 0), (195, 38, 2), (198, 38, 0), (201, 38, 0),
              (207, 38, VERSTECKT), (RUNDE, 42, VERSTECKT)]
DRACHE_BLICK = [(0, -1), (60, 1), (100, -1), (172, -1)]
WOLKEN = [43, 94, 131, 156]                    # hier pustet das Drächlein ein Rauchwölkchen
WOLKE = 16                                     # so lange schwebt es
HERZ_AB = 174                                  # am Schluss ein Herzwölkchen
ZITTERN = (152, 164)                           # das Drächlein zittert in der Ecke
HUEPFEN = (174, 186)                           # beide hüpfen zusammen

# Kinder: Mitte x, Mütze; Höhepunkte, bei denen sie hüpfen (die letzten mit Armen in der Luft)
KINDER = [(6, (0, 150, 255)), (18, GELB), (32, PINK), (46, (0, 210, 120)), (58, (255, 100, 0))]
JACKEN = [(0, 50, 110), (90, 0, 60)]           # abwechselnd
HOEHEPUNKTE = [(AUF_VON, AUF_BIS, False), (44, 54, False), (94, 106, False), (164, 174, False),
               (174, 204, True)]
UNGEDULDIG = [(1, 234, 240), (3, 242, 248), (2, 0, 6)]   # vor der Vorstellung hüpft mal eins (Kind, von, bis)


def weich(t):
    return t * t * (3 - 2 * t)


def auf_weg(weg, f):
    for (f0, x0, s0), (f1, x1, s1) in zip(weg, weg[1:]):
        if f0 <= f < f1:
            t = weich((f - f0) / (f1 - f0))
            return x0 + (x1 - x0) * t, s0 + (s1 - s0) * t, x1 != x0
    return weg[-1][1], weg[-1][2], False


def blick(liste, f):
    d = liste[0][1]
    for f0, r in liste:
        if f >= f0:
            d = r
    return d


def vorhang_breite(f):
    zu = (RECHTS - LINKS + 1) // 2
    if f < AUF_VON or f >= ZU_BIS:
        return zu
    if f < AUF_BIS:
        return round(zu - (zu - 3) * weich((f - AUF_VON) / (AUF_BIS - AUF_VON)))
    if f < ZU_VON:
        return 3
    return round(3 + (zu - 3) * weich((f - ZU_VON) / (ZU_BIS - ZU_VON)))


def bude(bild, x0, breit):
    """Marktbude am Rand: Schnee auf dem Dach, rot-weiße Markise, warmes Licht, Theke, grüne Front."""
    bild.rechteck(x0, 2, breit, 1, DACH_SCHNEE)
    bild.rechteck(x0, 3, breit, 3, MARKISE)
    bild.rechteck(x0, 4, breit, 1, STREIFEN)
    bild.rechteck(x0, 6, breit, 4, LICHT)
    bild.rechteck(x0, 10, breit, 1, THEKE)
    bild.rechteck(x0, 11, breit, 2, FRONT)


def buehne(bild, f):
    bild.rechteck(LINKS - 3, 0, RECHTS - LINKS + 7, 1, DACH_SCHNEE)
    bild.rechteck(LINKS - 2, 1, RECHTS - LINKS + 5, 1, RAHMEN)
    bild.rechteck(LINKS - 2, 2, 2, 14, RAHMEN)                       # Pfosten
    bild.rechteck(RECHTS + 1, 2, 2, 14, RAHMEN)
    bild.rechteck(LINKS, OBEN, RECHTS - LINKS + 1, UNTEN - OBEN + 1, KULISSE)


def vorhang(bild, f):
    w = vorhang_breite(f)
    for i in range(w):
        for x in (LINKS + i, RECHTS - i):
            farbe = FALTE if (w - i) % 3 == 0 else VORHANG          # Falten wandern mit dem Saum
            bild.rechteck(x, OBEN, 1, UNTEN - OBEN + 1, farbe)
    bild.rechteck(LINKS, 2, RECHTS - LINKS + 1, 1, VOLANT)          # Volant oben


def in_zeit(liste, f):
    return any(von <= f < bis for von, bis in liste)


def puppe(bild, f):
    x, s, laeuft = auf_weg(PUPPE_WEG, f)
    d = blick(PUPPE_BLICK, f)
    hopp = 1 if laeuft and s < 1 and (f // 3) % 2 else 0                # Handpuppen wippen beim Laufen
    hoch = in_zeit(PUPPE_ARME, f) or (in_zeit([HUEPFEN], f) and (f // 3) % 2)
    figur = PUPPE_HOCH if hoch else PUPPE
    bild.figur(round(x) - 2, SPIEL_Y + round(s) + hopp, figur, PUPPE_FARBEN, spiegeln=d < 0)


def drache_ort(f):
    """Mitte, oberste Zeile und Blickrichtung des Drächleins."""
    x, s, laeuft = auf_weg(DRACHE_WEG, f)
    hopp = 1 if laeuft and s < 1 and (f // 2) % 2 else 0
    if in_zeit([ZITTERN], f):
        x += (f % 2) * 2 - 1 if f % 4 < 2 else 0
    if in_zeit([HUEPFEN], f) and (f // 3) % 2:
        hopp = -1
    return round(x), SPIEL_Y + 1 + round(s) + hopp, blick(DRACHE_BLICK, f)


def drache(bild, f):
    x, y, d = drache_ort(f)
    pustet = any(0 <= f - w < 4 for w in WOLKEN)                      # beim Pusten hebt es den Kopf
    bild.figur(x - 4, y - pustet, DRACHE_BILD, DRACHE_FARBEN, spiegeln=d < 0)


def rauch(bild, f):
    """Rauchwölkchen aus dem Maul: erst ein Punkt, dann ein Wölkchen, das wegschwebt und verblasst."""
    for start in WOLKEN:
        u = f - start
        if 0 <= u < WOLKE:
            x0, y0, d = drache_ort(start)
            x = x0 + (4 if d > 0 else -5) + d * u * 0.5
            y = y0 + 2 - u // 8                                        # steigt kaum, bleibt in der Bühne
            farbe = RAUCH if u < 11 else RAUCH_ALT
            if u < 2:
                punkte = [(0, 0)]
            elif u < 5:
                punkte = [(0, 0), (d, 0), (0, -1)]
            else:
                punkte = [(0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (2, 0)]
            for dx, dy in punkte:
                px, py = round(x) + dx, y + dy
                if LINKS <= px <= RECHTS and OBEN <= py <= UNTEN:
                    bild.setze(px, py, farbe)
    u = f - HERZ_AB                                                    # Herzwölkchen steigt auf
    if 0 <= u < 20:
        y = 6 - min(3, u // 4)
        farbe = HERZ if u < 15 else dimmen(HERZ, 0.5)
        bild.figur(30, y, ["x.x", "xxx", ".x."], {"x": farbe})


def kinder(bild, f):
    """Hinterköpfe: Mütze, Haar, Jacke, drei gleiche Spalten; bei Höhepunkten hüpfen sie."""
    for i, (x, muetze) in enumerate(KINDER):
        dy, arme = 0, False
        for von, bis, jubel in HOEHEPUNKTE:
            if von <= f < bis:
                dy = [0, 1, 2, 2, 1, 0][(f - von + i * 2) % 6]
                arme = jubel
        for k, von, bis in UNGEDULDIG:
            if k == i and von <= f < bis:
                dy = [0, 1, 2, 2, 1, 0][f - von]
        y0 = 11 - dy
        bild.rechteck(x - 1, y0, 3, 2, muetze)
        bild.rechteck(x - 1, y0 + 2, 3, 1, HAAR)
        bild.rechteck(x - 1, y0 + 3, 3, 16 - y0 - 3, JACKEN[i % 2])
        if arme:                                                       # Arme in die Luft
            for ax in (x - 2, x + 2):
                bild.rechteck(ax, y0, 1, 16 - y0, JACKEN[i % 2])
                bild.setze(ax, y0 - 1, HAUT)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        bude(bild, 0, 8)
        bude(bild, B - 8, 8)
        bild.rechteck(0, 13, B, 3, SCHNEE)
        buehne(bild, f)
        if AUF_VON <= f < ZU_BIS:
            drache(bild, f)
            puppe(bild, f)
            rauch(bild, f)
        vorhang(bild, f)
        bild.rechteck(LINKS, UNTEN + 1, RECHTS - LINKS + 1, 1, LEISTE)       # Spielleiste
        bild.rechteck(LINKS, UNTEN + 2, RECHTS - LINKS + 1, 16 - UNTEN - 2, TUCH)
        kinder(bild, f)
        liste.append(bild)
    return liste
