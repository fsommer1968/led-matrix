"""Geschenke vertauscht: Heiligabend zu Hause. Links der Christbaum, davor sitzt Opa (weißes Haar,
Bart, grüne Jacke) auf dem Boden, rechts ihm gegenüber der Hund; vor jedem steht ein Paket. Der Hund
stupst den Deckel weg, steckt die Schnauze hinein und zieht eine rote Krawatte heraus, sie baumelt
ihm aus dem Maul. Opa hebt seinen Deckel ab und holt einen großen weißen Knochen heraus, hält ihn
hoch und staunt. Beide schauen sich an, ein Funke blitzt zwischen ihnen auf – dann fliegen Krawatte
(oben) und Knochen (unten) gleichzeitig hinüber. Opa trägt die Krawatte und winkt, der Hund hüpft
mit dem Knochen im Maul und wedelt, ein Herz steigt auf. Die Runde blendet kurz ab und beginnt mit
den verpackten Paketen von vorn – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand ohne Bodenzeile, der Baum ein glatter
Kegel mit Kerzen an den Stufenkanten, Pakete als glatte Kästen mit einem Band, und es bewegt sich
immer nur, wer gerade dran ist.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum ist der Hund gleich
goldorange mit dunklem Ohr (so hebt sich auch der weiße Knochen ab), die Haut blass wie HAUT.
"""
from basis import GELB, GOLD, HAUT, PINK, ROT, WEISS, Bild, dimmen

NAME = "geschenke_vertauscht"
TITEL = "Vertauschte Geschenke"
MODELL = "Fable xhigh"

RUNDE = 255
WAND = (14, 8, 36)

# ── Ablauf ─────────────────────────────────────────────────────────
H_STUPS, H_DECKEL, H_TAUCHT, H_HAT = 30, 36, 48, 58        # Hund: stupst, Deckel fliegt, Schnauze im Paket, Krawatte
O_GREIFT, O_DECKEL, O_TAUCHT, O_HEBT, O_HAT = 72, 78, 90, 97, 106  # Opa: greift, Deckel fliegt, greift hinein, hebt, hält
BLICK, IDEE, WURF, FLUG = 124, 134, 152, 26                 # ansehen, Funke, Tausch im Flug
FANG = WURF + FLUG
HERZ = FANG + 12
BLENDE = [0, 0.12, 0.12, 0.3, 0.3, 0.6, 0.6]                # Helligkeit nach Abstand zur Nahtstelle

# ── Christbaum (links) ─────────────────────────────────────────────
BAUM_X = 4
TANNE = (0, 120, 30)
STUFEN = [0, 0, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4]         # halbe Breite der Zeilen 2 bis 15
KERZEN = [(2, 6, 0, 15), (3, 9, 6, 17), (4, 12, 3, 15)]     # Abstand zur Mitte, Zeile, Phase, Periode

# ── Opa (sitzt, Blick nach rechts) ─────────────────────────────────
OPA_X = 13
JACKE = (0, 150, 60)
HOSE = (70, 70, 110)
SCHUH = (90, 40, 0)
AUGE = (20, 10, 0)
MUND = (70, 0, 10)
OPA = [".www...", "wwwhh..", "wwhah..", "wwwww..", ".ww....", "jjjj...", "jjjj...", "jjjj...",
       "ggggggs", "ggggggs"]                                # ab Zeile 6
SCHULTER = (OPA_X + 4, 11)
TRAEGT = ["r.", "rr", "rr", "r."]                           # Krawatte am Hals, ab (OPA_X + 3, 10)

# ── Hund (sitzt, Blick nach links) ─────────────────────────────────
HUND_X = 51
FELL = (225, 110, 0)
OHR = (110, 40, 0)
NASE = (90, 25, 0)
SITZT = ["..fffe..", ".faffe..", "nffffe..", "..fff...", "...fff..", "...ffff.", "..ffffff", "..ffffff",
         "..ff.fff"]                                        # ab Zeile 7
STAUNT = [".....e..", "..fffe..", ".faff...", "nffff...", "..fff...", "...fff..", "...ffff.", "..ffffff",
          "..ffffff", "..ff.fff"]                           # ab Zeile 6: Ohr gespitzt
BEUGT = ["..fffe.....", ".faffef....", "nffffeff...", "..fff.ffff.", ".....ffffff", ".....ffffff",
         ".....ff.fff"]                                     # ab Zeile 9, drei Spalten weiter links

# ── Pakete, Krawatte, Knochen ──────────────────────────────────────
KISTE_O, KISTE_H = 21, 40                                   # linke Kante; 8 breit, Zeilen 12 bis 15, Deckel Zeile 11
PAPIER_O, DECKEL_O = (0, 60, 255), (0, 140, 255)
PAPIER_H, DECKEL_H = (170, 0, 255), (230, 70, 255)
KRAWATTE = ["rrr", ".r.", ".r.", "rrr", "rrr", ".r."]      # Knoten, schmal, breites Ende, Spitze
KNOCHEN = ["ww...ww", "wwwwwww", "ww...ww"]
HERZFORM = [".x.x.", "xxxxx", ".xxx.", "..x.."]


def flug(von, nach, hoch, u):
    """Wurfbogen von → nach, in der Mitte um `hoch` Zeilen über der Geraden."""
    return (round(von[0] + (nach[0] - von[0]) * u),
            round(von[1] + (nach[1] - von[1]) * u - 4 * hoch * u * (1 - u)))


def baum(bild, f):
    for k, halb in enumerate(STUFEN):
        bild.rechteck(BAUM_X - halb, 2 + k, 2 * halb + 1, 1, TANNE)
    bild.rechteck(BAUM_X, 0, 1, 2, GELB)
    for dx, y, phase, periode in KERZEN:
        farbe = GELB if (f + phase) % periode < periode * 0.6 else GOLD
        bild.setze(BAUM_X - dx, y, farbe)
        bild.setze(BAUM_X + dx, y, farbe)


def kiste(bild, x, papier):
    bild.rechteck(x, 12, 8, 4, papier)
    bild.rechteck(x + 3, 12, 2, 4, GELB)


def deckel(bild, x, y, farbe):
    """Deckel mit Schleife; y ist die Zeile des Deckels."""
    bild.rechteck(x, y, 8, 1, farbe)
    bild.rechteck(x + 3, y, 2, 1, GELB)
    bild.rechteck(x + 3, y - 1, 2, 1, GELB)
    bild.setze(x + 2, y - 2, GELB)
    bild.setze(x + 5, y - 2, GELB)


def knochen(bild, x, y, bis=16):
    for dy, zeile in enumerate(KNOCHEN):
        if y + dy < bis:
            bild.figur(x, y + dy, [zeile], {"w": WEISS})


def krawatte(bild, x, y, schwung=0):
    bild.figur(x, y, KRAWATTE[:3], {"r": ROT})
    bild.figur(x + schwung, y + 3, KRAWATTE[3:], {"r": ROT})


def arm(bild, hx, hy):
    """Opas Arm von der Schulter zur Hand bei (hx, hy)."""
    bild.linie(SCHULTER[0], SCHULTER[1], hx - 1, min(11, hy + 1), JACKE)
    bild.setze(hx, hy, HAUT)


def opa(bild, f):
    farben = {"w": WEISS, "h": HAUT, "a": AUGE, "j": JACKE, "g": HOSE, "s": SCHUH}
    bild.figur(OPA_X, 6, OPA, farben)
    if O_HAT <= f < BLICK:                                  # staunt: Mund offen
        bild.setze(OPA_X + 3, 9, MUND)
    x = KISTE_O
    if f < O_GREIFT or O_DECKEL + 3 <= f < O_TAUCHT or WURF + 6 <= f < FANG:
        bild.setze(OPA_X + 4, 13, HAUT)                     # Hand im Schoß
    elif f < O_DECKEL + 3:                                  # fasst den Deckel
        arm(bild, x - 1, 11 if f < O_DECKEL else 9)
    elif f < O_HEBT:                                        # greift ins Paket
        bild.linie(SCHULTER[0], SCHULTER[1], x - 1, 10, JACKE)
        bild.setze(x, 11, HAUT)
    elif f < WURF:                                          # hebt den Knochen, hält ihn hoch, senkt ihn
        if f < O_HAT:
            y = 11 - round(6 * (f - O_HEBT) / (O_HAT - O_HEBT))
        else:
            y = 5 + min(3, max(0, f - BLICK) // 2)
        arm(bild, x - 1, min(11, y + 2))
    elif f < WURF + 6:                                      # wirft
        arm(bild, x, 8)
    else:                                                   # trägt die Krawatte und winkt
        arm(bild, x - 1, 7 if (f // 4) % 2 else 9)
        bild.figur(OPA_X + 3, 10, TRAEGT, {"r": ROT})


def knochen_bei_opa(bild, f):
    """Der Knochen, solange Opa ihn hat (beim Heben noch halb im Paket: vor der Kiste zeichnen)."""
    if O_HEBT <= f < O_HAT:
        knochen(bild, KISTE_O, 11 - round(6 * (f - O_HEBT) / (O_HAT - O_HEBT)), bis=12)
    elif O_HAT <= f < WURF:
        knochen(bild, KISTE_O, 5 + min(3, max(0, f - BLICK) // 2))


def hund(bild, f):
    farben = {"f": FELL, "e": OHR, "n": NASE, "a": AUGE}
    x = HUND_X
    rute, rute_x = 14, x + 8
    if H_STUPS <= f < H_DECKEL or H_TAUCHT <= f < H_HAT:    # Schnauze am und im Paket
        rute_x -= f >= H_TAUCHT and (f // 2) % 2            # wühlt: ruckt vor und zurück
        bild.figur(rute_x - 11, 9, BEUGT, farben)
    elif H_DECKEL <= f < H_TAUCHT or H_HAT <= f < H_HAT + 14 or BLICK <= f < WURF:
        bild.figur(x, 6, STAUNT, farben)                    # schaut auf: Ohr gespitzt
    elif WURF <= f < WURF + 6 or (f >= FANG and (f // 4) % 2):
        bild.figur(x, 6, SITZT, farben)                     # reckt sich (Wurf) bzw. hüpft
        bild.figur(x, 15, SITZT[-1:], farben)
        rute = 13
    else:
        bild.figur(x, 7, SITZT, farben)
        if f < H_STUPS or f >= WURF:                        # wedelt, wenn er sich freut
            rute = 14 - (f % 5 < 2)
    if BLICK + 6 <= f < WURF:                               # sieht den Knochen: wedelt
        rute = 14 - (f % 5 < 2)
    bild.setze(rute_x, rute, FELL)
    if H_HAT <= f < WURF:                                   # Krawatte baumelt aus dem Maul
        t = f - H_HAT
        krawatte(bild, x - 2, 10, (-1 if (t // 3) % 2 else 1) if t < 12 else 0)
    elif f >= FANG:                                         # Knochen im Maul
        knochen(bild, x - 6, 7 if (f // 4) % 2 else 8)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        baum(bild, f)
        knochen_bei_opa(bild, f)
        kiste(bild, KISTE_O, PAPIER_O)
        kiste(bild, KISTE_H, PAPIER_H)
        opa(bild, f)
        hund(bild, f)
        for x, start, farbe in ((KISTE_H, H_DECKEL, DECKEL_H), (KISTE_O, O_DECKEL, DECKEL_O)):
            deckel(bild, x, 11 - 2 * max(0, f - start), farbe)        # Deckel fliegt nach oben weg
        if IDEE <= f < IDEE + 14:                           # Funke zwischen beiden
            bild.setze(34, 3, GELB)
            if 3 <= f - IDEE < 11:
                bild.rechteck(33, 3, 3, 1, GELB)
                bild.rechteck(34, 2, 1, 3, GELB)
        if WURF <= f < FANG:                                # Tausch: Krawatte oben, Knochen unten
            u = (f - WURF) / FLUG
            krawatte(bild, *flug((HUND_X - 2, 10), (OPA_X + 2, 10), 11, u))
            knochen(bild, *flug((KISTE_O, 8), (HUND_X - 6, 8), 1.5, u))
        if f >= HERZ:                                       # Herz steigt auf
            bild.figur(32, max(2, 9 - (f - HERZ) // 6), HERZFORM, {"x": PINK})
        h = BLENDE[min(f, RUNDE - 1 - f)] if min(f, RUNDE - 1 - f) < len(BLENDE) else 1
        if h < 1:                                           # an der Nahtstelle ab- und aufblenden
            bild.px = [[dimmen(p, h) for p in zeile] for zeile in bild.px]
        liste.append(bild)
    return liste
