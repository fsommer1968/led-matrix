"""Schneefrau: Ein fertiger Schneemann mit dunklem Hut und Ästen steht links allein im Abendschnee
und schaut ernst. Zwei Kinder rollen rechts daneben Schneekugeln und bauen ihm eine Schneefrau mit
rotem Hütchen und Blume, langen Wimpern, Karottennase und rotem Mund. Beide bekommen bunte Schals
(er rot, sie pink), die Kinder drehen ihnen die Köpfe zueinander, beide lächeln, ein rotes Herz
steigt zwischen ihnen auf und pocht, die Kinder hüpfen und laufen davon. Zum Schluss wird es dunkel,
und die Runde beginnt wieder mit dem Schneemann allein – ohne Sprung. Kein Text – 255 Bilder.

0–8     es wird hell, der Schneemann steht allein
4–42    Kind A rollt von rechts die große Kugel (den Rock) herein, läuft dann vorn nach links
        neben den Schneemann (46–84)
18–66   Kind B rollt hinter A die mittlere Kugel herein und hebt sie 56–66 hinauf
68–116  B holt den Kopf (rollt ihn 84–106 herein) und hebt ihn hinauf
124–148 B setzt Augen mit Wimpern, Nase und Mund und wirft das rote Hütchen mit Blume hinauf
152–172 A wirft dem Schneemann den roten, B der Schneefrau den pinken Schal zu
178–188 die Kinder springen hoch und drehen den beiden die Köpfe zueinander, beide lächeln
190–254 ein Herz steigt zwischen ihnen auf und pocht; 192–220 hüpfen die Kinder, dann laufen sie
        davon; ab 240 wird es dunkel

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel und Schnee als waagerechte Bänder, ein Mond statt Sternen,
keine Tanne, Schneekugeln ohne Schattenseite, kurze Äste, Kinder drei Spalten breit, kein
Schneefall; die Kinder strecken die Arme nur im Sprung hoch.
"""
import math

from basis import GELB, HAUT, HELLGRUEN, ORANGE, PINK, ROT, Bild, dimmen

NAME = "schneefrau"
TITEL = "Schneemann bekommt eine Schneefrau"
MODELL = "Opus 5.5 hoch"

HIMMEL = (6, 22, 70)                           # Abendhimmel, gedämpft (große Fläche)
KANTE = (125, 140, 195)                        # Schneekante am Horizont
WIESE = (70, 82, 130)                          # verschneite Wiese, gedämpft
KUGEL = (235, 240, 255)
FLECK = (150, 165, 215)                        # wandernder Fleck auf der rollenden Kugel
KOHLE = (0, 0, 0)
HUT = (49, 19, 0)                              # Hut und Äste: Braun sehr dunkel (leuchtet sonst orange)
HUTBAND = (0, 110, 40)
MOND = (240, 230, 175)
HOSE = (41, 27, 15)
AUGE = (50, 25, 10)

HORIZONT = 10                                  # Schneekante; darunter Wiese
FUSS = 14                                      # unterste Zeile der Schneefiguren
FUSS_KIND = 15                                 # die Kinder stehen etwas weiter vorn
X1, X2 = 17, 37                                # Mitte von Schneemann und Schneefrau
HERZ_X = 27
MOND_X = 59                                    # Mond oben rechts (5 × 5)

KIND_A = {"m": (0, 200, 255), "j": (170, 0, 255), "g": GELB, "h": HAUT, "a": AUGE, "b": HOSE}
KIND_B = {"m": GELB, "j": ORANGE, "g": HELLGRUEN, "h": HAUT, "a": AUGE, "b": HOSE}

# Kinder (Blick nach rechts), 7 breit, Rumpf in den Spalten 2–4; m Mütze, h Gesicht, a Auge,
# j Jacke, g Handschuh. Darunter zwei Zeilen Beine (b).
_KOPF = ["..mmm..", "..mmm..", "..hha..", "..hhh.."]
_VOR = ["...mmm.", "...mmm.", "...hha.", "...hhh."]                    # vorgebeugt beim Schieben
POSEN = {
    "steht": _KOPF + ["..jjj..", "..jjj..", "..jjj.."],
    "schiebt": _VOR + ["...jjjg", "..jjj..", "..jjj.."],
    "schiebt_tief": _VOR + ["...jjj.", "..jjjjg", "..jjj.."],
    "jubel": ["g.mmm.g", ".jmmmj.", "..hha..", "..hhh..", "..jjj..", "..jjj..", "..jjj.."],
    "reicht": ["..mmm.g", "..mmmj.", "..hha..", "..hhh..", "..jjj..", "..jjj..", "..jjj.."],
}
BEINE = [["..bbb..", "..b.b.."], ["..bbb..", "...b..."]]

# Kugeln wachsen beim Rollen: (Breite, Höhe) in Stufen bis zur fertigen Größe
ROCK_WACHSEN = [(2, 2), (3, 2), (4, 3), (5, 3), (6, 3), (7, 4), (8, 4), (9, 4)]
MITTE_WACHSEN = [(2, 2), (3, 2), (4, 2), (5, 3), (6, 3), (7, 3)]
KOPF_WACHSEN = [(2, 2), (3, 2), (4, 3), (5, 4), (5, 5)]

# fertige Teile (w Schnee), mittig gezeichnet
SM_BASIS = [".wwwwwww.", "wwwwwwwww", "wwwwwwwww", ".wwwwwww."]           # Zeilen 11–14
SM_MITTE = [".wwwww.", "wwwwwww", ".wwwww."]                             # Zeilen 8–10
SM_KOPF = [".www.", "wwwww", "wwwww", "wwwww", ".www."]                  # Zeilen 3–7
SF_ROCK = ["..wwwww..", ".wwwwwww.", "wwwwwwwww", "wwwwwwwww"]            # Zeilen 11–14, Glocke
SF_MITTE = SM_MITTE                                                      # Zeilen 8–10
SF_KOPF = ["wwwww", "wwwww", "wwwww", "wwwww", ".www."]                  # Zeilen 3–7 (oben unterm Hut)
SCHNEE = {"w": KUGEL}

# Herz (r), klein und groß zum Pochen
HERZ_KLEIN = ["rr.rr", "rrrrr", ".rrr.", "..r.."]
HERZ_GROSS = [".rr.rr.", "rrrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
HELL, DUNKEL = 9, 240                          # Einblenden 0–8, Abblenden 240–254
A_START, ROCK_DA = 4, 42                       # A rollt den Rock herein
A_LINKS, A_DORT = 46, 84                       # A läuft vorn nach links neben den Schneemann
B_START, B_DA, MITTE_HOCH, MITTE_DA = 18, 54, 56, 66     # B rollt die Mitte und hebt sie hinauf
B_WEG, B_ROLLT, B_KOPF, KOPF_DA = 68, 84, 106, 116       # B holt und rollt den Kopf, hebt ihn
AUGEN, NASE, MUND = 124, 130, 136
HUT_WURF, HUT_DA = 140, 148
SCHAL1_WURF, SCHAL1_DA = 152, 160             # A: roter Schal für den Schneemann
SCHAL2_WURF, SCHAL2_DA = 164, 172             # B: pinker Schal für die Schneefrau
DREH1, DREH2 = 178, 184                        # die Köpfe drehen sich zueinander
LAECHELN = 188
HERZ_START, HERZ_OBEN = 190, 210               # Herz steigt auf, dann pocht es
JUBEL, ABGANG = 192, 220                       # hüpfen, dann laufen die Kinder davon

A_STEHT_X, B_STEHT_X = 7, 46                   # hier stehen die Kinder beim Schmücken
MITTE_X, KOPF_X = 44, 43                       # linke Spalte der abgelegten Mitte bzw. des Kopfs


def kind(bild, x, pose, farben, schritt=0, links=False, dy=0):
    """Kind mit Rumpfmitte in Spalte x; links = Blick nach links; dy < 0 hüpft."""
    bild.figur(x - 3, FUSS_KIND - 8 + dy, POSEN[pose] + BEINE[schritt], farben, spiegeln=links)


def kugel(bild, x, b, h, weg):
    """Rollende Schneekugel: linke Spalte x, b breit, h hoch; ein Fleck kreist (sie rollt)."""
    for k in range(h):
        rund = 1 if (h >= 3 and k in (0, h - 1)) or (b >= 4 and k == 0) else 0
        bild.rechteck(x + rund, FUSS - h + 1 + k, b - 2 * rund, 1, KUGEL)
    if b >= 4:
        w = weg / (b / 2)
        bild.setze(x + (b - 1) / 2 + (b / 2 - 1.5) * math.cos(w),
                   FUSS - (h - 1) / 2 + (h / 2 - 1.2) * math.sin(w), FLECK)


def rollen(bild, f, start, ende, von, bis, wachsen, farben):
    """Kind schiebt eine wachsende Kugel von Spalte `von` nach `bis` (linke Spalte) nach links."""
    a = (f - start) / (ende - start)
    b, h = wachsen[min(len(wachsen) - 1, int(a * len(wachsen)))]
    x = round(von - (von - bis) * a)
    kugel(bild, x, b, h, x)
    kind(bild, x + b + 3, "schiebt" if h > 3 else "schiebt_tief", farben, (f // 3) % 2, links=True)


def teil(bild, zeilen, cx, oben):
    """Fertiges Teil mittig über Spalte cx, oberste Zeile `oben`."""
    bild.figur(cx - len(zeilen[0]) // 2, oben, zeilen, SCHNEE)


def bogen(t, von, nach, hoch):
    """Wurf im Bogen: Punkt zum Anteil t (0 … 1) zwischen von und nach, um `hoch` überhöht."""
    t = max(0.0, min(1.0, t))
    return (round(von[0] + (nach[0] - von[0]) * t),
            round(von[1] + (nach[1] - von[1]) * t - hoch * math.sin(math.pi * t)))


def huepfer(t):
    """Höhe beim Hüpfen: 0, 1, 2, 1 im Achtertakt."""
    return (0, 0, 1, 2, 2, 1, 0, 0)[t % 8]


def hintergrund():
    bild = Bild(HIMMEL)
    bild.figur(MOND_X, 1, [".mmm.", "mmmmm", "mmmmm", "mmmmm", ".mmm."], {"m": MOND})
    bild.rechteck(0, HORIZONT, 64, 1, KANTE)
    bild.rechteck(0, HORIZONT + 1, 64, 16 - HORIZONT - 1, WIESE)
    return bild


def schneemann(bild, f):
    """Der Schneemann: Hut, Äste, Kohleaugen, Karottennase; ernst, bis er sie anschaut."""
    teil(bild, SM_BASIS, X1, 11)
    teil(bild, SM_MITTE, X1, 8)
    teil(bild, SM_KOPF, X1, 3)
    bild.setze(X1, 9, KOHLE)                                         # Knöpfe
    bild.setze(X1, 12, KOHLE)
    bild.linie(X1 - 4, 9, X1 - 6, 7, HUT)                            # kurze Äste mit Spitze
    bild.setze(X1 - 6, 6, HUT)
    bild.linie(X1 + 4, 9, X1 + 6, 7, HUT)
    bild.setze(X1 + 6, 6, HUT)
    bild.rechteck(X1 - 1, 0, 3, 1, HUT)                              # Hut mit grünem Band
    bild.rechteck(X1 - 1, 1, 3, 1, HUTBAND)
    bild.rechteck(X1 - 2, 2, 5, 1, HUT)
    d = 1 if f >= DREH1 else 0                                       # Kopf zu ihr gedreht
    blick = 1 if f >= KOPF_DA else 0                                 # schielt schon zu ihr hinüber
    bild.setze(X1 - 1 + blick, 4, KOHLE)
    bild.setze(X1 + 1 + blick, 4, KOHLE)
    if d:                                                            # Nase zeigt zu ihr
        bild.rechteck(X1 + 2, 5, 2, 1, ORANGE)
    else:
        bild.setze(X1, 5, ORANGE)
    if f >= LAECHELN:                                                # lächelt
        punkte = ((-1, 6), (0, 7), (1, 7), (2, 6)) if d else ((-2, 6), (-1, 7), (0, 7), (1, 7), (2, 6))
        for x, y in punkte:
            bild.setze(X1 + x, y, KOHLE)
    else:                                                            # allein: ernster Strich
        bild.rechteck(X1 - 1, 6, 3, 1, KOHLE)
    if f >= SCHAL1_DA:                                               # roter Schal, Ende hängt links
        bild.rechteck(X1 - 2, 8, 5, 1, ROT)
        bild.rechteck(X1 - 2, 9, 1, 2, ROT)


def hut_frau(bild, x, y):
    """Rotes Hütchen mit Blume; x = Mitte, y = Zeile der Blüte."""
    bild.setze(x + 1, y, GELB)                                       # Blüte
    bild.setze(x + 2, y + 1, HELLGRUEN)                              # Blatt
    bild.rechteck(x - 1, y + 1, 3, 1, ROT)
    bild.rechteck(x - 2, y + 2, 5, 1, ROT)


def schneefrau(bild, f):
    """Die Schneefrau, so weit sie im Bild f gebaut ist."""
    if f < ROCK_DA:
        return
    teil(bild, SF_ROCK, X2, 11)
    if f >= MITTE_DA:
        teil(bild, SF_MITTE, X2, 8)
    if f < KOPF_DA:
        return
    teil(bild, SF_KOPF, X2, 3)
    d = -1 if f >= DREH2 else 0                                      # Kopf zu ihm gedreht
    if f >= AUGEN:                                                   # Augen mit langen Wimpern (außen)
        for s in (-1, 1):
            bild.setze(X2 + s + d, 4, KOHLE)
            if abs(2 * s + d) <= 2:                                  # nur auf dem Kopf
                bild.setze(X2 + 2 * s + d, 5, KOHLE)
    if f >= NASE:
        if d:
            bild.rechteck(X2 - 3, 6, 2, 1, ORANGE)
        else:
            bild.setze(X2, 6, ORANGE)
    if f >= LAECHELN:                                                # roter Mund, lächelt breiter
        bild.rechteck(X2 - 1, 7, 2 if d else 3, 1, ROT)
    elif f >= MUND:
        bild.setze(X2, 7, ROT)
    if f >= HUT_DA:
        hut_frau(bild, X2, 0)
    if f >= SCHAL2_DA:                                               # pinker Schal, Ende hängt rechts
        bild.rechteck(X2 - 2, 8, 5, 1, PINK)
        bild.rechteck(X2 + 2, 9, 1, 2, PINK)


def herz(bild, f):
    if f < HERZ_START:
        return
    if f < HERZ_OBEN:                                                # steigt klein auf
        y = round(9 - 6 * (f - HERZ_START) / (HERZ_OBEN - HERZ_START))
        bild.figur(HERZ_X - 2, y, HERZ_KLEIN, {"r": ROT})
    elif (f - HERZ_OBEN) % 12 < 6:                                   # pocht
        bild.figur(HERZ_X - 3, 2, HERZ_GROSS, {"r": ROT})
    else:
        bild.figur(HERZ_X - 2, 3, HERZ_KLEIN, {"r": ROT})


def reicht(f, zeiten):
    return any(t - 3 <= f < t + 2 for t in zeiten)


def kind_a(bild, f):
    """Kind A: rollt den Rock, steht dann links neben dem Schneemann: roter Schal, Kopf drehen."""
    lauf = (f // 2) % 2
    if f < A_START:
        return
    if f < ROCK_DA:
        rollen(bild, f, A_START, ROCK_DA, 66, X2 - 4, ROCK_WACHSEN, KIND_A)
    elif f < A_LINKS:
        kind(bild, X2 + 8, "jubel", KIND_A, links=True)
    elif f < A_DORT:                                                 # läuft vorn nach links hinüber
        x = round(X2 + 8 - (X2 + 8 - A_STEHT_X) * (f - A_LINKS) / (A_DORT - A_LINKS))
        kind(bild, x, "steht", KIND_A, lauf, links=True)
    elif f < JUBEL:
        dreht = DREH1 - 3 <= f < DREH1 + 2                           # springt hoch an den Kopf
        kind(bild, A_STEHT_X + (2 if DREH1 - 6 <= f < DREH1 + 4 else 0),
             "reicht" if reicht(f, (SCHAL1_WURF, DREH1)) else "steht", KIND_A, dy=-2 if dreht else 0)
        if SCHAL1_WURF <= f < SCHAL1_DA:
            x, y = bogen((f - SCHAL1_WURF) / (SCHAL1_DA - SCHAL1_WURF), (A_STEHT_X + 3, 7), (X1 - 2, 8), 3)
            bild.rechteck(x, y, 4, 1, ROT)
    elif f < ABGANG:
        dy = huepfer(f - JUBEL + 4)                                  # Arme hoch, wenn es in der Luft ist
        kind(bild, A_STEHT_X, "jubel" if dy else "steht", KIND_A, dy=-dy)
    else:                                                            # läuft nach links davon
        kind(bild, A_STEHT_X - (f - ABGANG), "steht", KIND_A, lauf, links=True)


def kind_b(bild, f):
    """Kind B: rollt die Mitte und den Kopf, schmückt die Schneefrau: Gesicht, Hut, pinker Schal."""
    lauf = (f // 2) % 2
    if f < B_START:
        return
    if f < B_DA:
        rollen(bild, f, B_START, B_DA, 70, MITTE_X, MITTE_WACHSEN, KIND_B)
    elif f < MITTE_HOCH:
        bild.figur(MITTE_X, 12, SF_MITTE, SCHNEE)
        kind(bild, MITTE_X + 10, "steht", KIND_B, links=True)
    elif f < MITTE_DA:                                               # hebt sie hinauf
        x, y = bogen((f - MITTE_HOCH) / (MITTE_DA - MITTE_HOCH), (MITTE_X, 12), (X2 - 3, 8), 3)
        bild.figur(x, y, SF_MITTE, SCHNEE)
        kind(bild, MITTE_X + 10, "jubel", KIND_B, links=True)
    elif f < B_WEG:
        kind(bild, MITTE_X + 10, "steht", KIND_B, links=True)
    elif f < B_ROLLT:                                                # läuft hinaus, den Kopf holen
        kind(bild, MITTE_X + 10 + (f - B_WEG), "steht", KIND_B, lauf)
    elif f < B_KOPF:
        rollen(bild, f, B_ROLLT, B_KOPF, 66, KOPF_X, KOPF_WACHSEN, KIND_B)
    elif f < KOPF_DA:                                                # hebt ihn hinauf
        x, y = bogen((f - B_KOPF) / (KOPF_DA - B_KOPF), (KOPF_X, 10), (X2 - 2, 3), 3)
        bild.figur(x, y, SF_KOPF, SCHNEE)
        kind(bild, KOPF_X + 8, "jubel", KIND_B, links=True)
    elif f < JUBEL:
        x = max(B_STEHT_X, KOPF_X + 8 - (f - KOPF_DA) // 2)           # tritt heran
        dreht = DREH2 - 3 <= f < DREH2 + 2                           # springt hoch an den Kopf
        if DREH2 - 6 <= f < DREH2 + 4:
            x -= 2
        kind(bild, x, "reicht" if reicht(f, (AUGEN, NASE, MUND, HUT_WURF, SCHAL2_WURF, DREH2)) else "steht",
             KIND_B, lauf if x > B_STEHT_X and f < KOPF_DA + 12 else 0, links=True, dy=-2 if dreht else 0)
        if HUT_WURF <= f < HUT_DA:
            x, y = bogen((f - HUT_WURF) / (HUT_DA - HUT_WURF), (B_STEHT_X - 3, 6), (X2, 0), 3)
            hut_frau(bild, x, y)
        if SCHAL2_WURF <= f < SCHAL2_DA:
            x, y = bogen((f - SCHAL2_WURF) / (SCHAL2_DA - SCHAL2_WURF), (B_STEHT_X - 3, 7), (X2 - 2, 8), 3)
            bild.rechteck(x, y, 4, 1, PINK)
    elif f < ABGANG:
        dy = huepfer(f - JUBEL)                                      # Arme hoch, wenn es in der Luft ist
        kind(bild, B_STEHT_X, "jubel" if dy else "steht", KIND_B, links=True, dy=-dy)
    else:                                                            # läuft nach rechts davon
        kind(bild, B_STEHT_X + (f - ABGANG), "steht", KIND_B, lauf)


def bilder():
    grund = hintergrund()
    liste = []
    for f in range(255):
        bild = Bild()
        bild.px = [zeile[:] for zeile in grund.px]
        schneemann(bild, f)
        schneefrau(bild, f)
        herz(bild, f)
        kind_a(bild, f)
        kind_b(bild, f)
        hell = min(1.0, (f + 1) / HELL, (254 - f) / (254 - DUNKEL))   # ein- und abblenden, 254 schwarz
        if hell < 1:
            hell = round(hell * 8) / 8                               # deutliche Stufen
            bild.px = [[dimmen(p, hell) for p in zeile] for zeile in bild.px]
        liste.append(bild)
    return liste
