"""Die Schildkröte rutscht auf dem Eis aus und liegt auf dem Rücken, die Mäuse wollen ihr aufhelfen, da dreht sie sich wie ein Kreisel. Vergnügt springen alle in den Panzer, und sie wird das schönste Karussell."""
import math

from szene import eff, szene
from _buehne import weich
from _stell import stell, zu

NAME = "panzerkarussell"
TITEL = "Das Panzerkarussell"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, EIS_H = (64, 40, 130), (150, 210, 245), (90, 150, 215), (230, 248, 255)
HAUT, PANZER, PANZER_H, BAUCH, AUGE = (120, 215, 90), (170, 95, 40), (225, 150, 70), (250, 225, 140), (12, 16, 24)
MX = 32                                                 # Mitte der Schildkröte
MAEUSE = [((160, 160, 178), (255, 110, 150)), ((250, 250, 250), (255, 130, 160)), ((225, 160, 100), (255, 130, 150))]
RUTSCHT, FAELLT, LIEGT, KOMMEN, SCHUBS, DREHT, SPRUNG, SAUST, LANGSAM, STEHT, ENDE = 26, 34, 46, 58, 84, 90, 104, 128, 190, 208, 238


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS_H)
        b.rechteck(0, 15, 64, 1, EIS)


def kopf(bild, x, y, blick, froh=False, zu_=False):
    """Kopf mit Hals, x = Ansatz am Panzer."""
    s = 1 if blick > 0 else -1
    bild.rechteck(x if s > 0 else x - 2, y + 1, 3, 2, HAUT)
    bild.rechteck(x + 2 if s > 0 else x - 6, y - 1, 5, 4, HAUT)
    bild.rechteck(x + 3 if s > 0 else x - 5, y - 2, 3, 1, HAUT)
    ax = x + 4 if s > 0 else x - 4
    if zu_ or froh:
        bild.rechteck(ax - (0 if s > 0 else 1), y, 2, 1, AUGE)
    else:
        bild.rechteck(ax - (0 if s > 0 else 1), y - 1, 2, 2, (255, 255, 255))
        bild.setze(ax, y, AUGE)
    if froh:
        bild.rechteck(ax + (0 if s > 0 else -1), y + 2, 2, 1, (190, 50, 60))


def aufrecht(bild, x, f, laeuft):
    x = round(x)
    s = (f // 6) % 2 if laeuft else 0
    for dx in (-7, 4):
        bild.rechteck(x + dx + s, 12, 3, 2, HAUT)
    for k, h in enumerate((4, 7, 8, 9, 9)):             # die Kuppel
        bild.rechteck(x - h, 7 + k, 2 * h, 1, PANZER)
    for dx in (-5, 0, 5):
        bild.rechteck(x + dx - 1, 8, 3, 2, PANZER_H)
    bild.rechteck(x - 9, 12, 18, 1, BAUCH)
    kopf(bild, x + 9, 9, 1, zu_=zu(f))


def schale(bild, x, f, w, insassen, froh):
    """Auf dem Rücken: der Panzer als Schüssel, der Kopf wandert mit der Drehung w um sie herum."""
    vorn = [m for m in insassen if m[1] >= 0]
    hint = [m for m in insassen if m[1] < 0]
    kx, kz = math.cos(w), math.sin(w)
    fuesse = [(round(8 * math.cos(w + a)), math.sin(w + a)) for a in (0.7, 2.4, 3.9, 5.6)]
    zappelt = (f // 4) % 2 if f < DREHT else 0
    for fx, fz in fuesse:                               # die Füße ragen nach oben
        if fz < 0:
            bild.rechteck(x + fx - 1, 6 + zappelt, 2, 3, HAUT)
    if kz < 0:
        schalenkopf(bild, x, kx, froh, f, kz)
    for m in hint:
        maus_im_panzer(bild, x, m)
    bild.rechteck(x - 9, 8, 18, 1, BAUCH)
    for k, h in enumerate((9, 9, 8, 7, 4)):
        bild.rechteck(x - h, 9 + k, 2 * h, 1, PANZER)
    for k in range(3):                                  # die Felder wandern mit
        fx = 7 * math.cos(w + 0.5 + k * 2.09)
        if math.sin(w + 0.5 + k * 2.09) >= -0.2:
            bild.rechteck(x + round(fx) - 1, 10, 3, 2, PANZER_H)
    for m in vorn:
        maus_im_panzer(bild, x, m)
    if vorn:
        bild.rechteck(x - 9, 8, 18, 1, BAUCH)
    for n, (fx, fz) in enumerate(fuesse):
        if fz >= 0:
            bild.rechteck(x + fx - 1, 6 + (1 - zappelt), 2, 3, HAUT)
    if kz >= 0:
        schalenkopf(bild, x, kx, froh, f, kz)


def schalenkopf(bild, x, kx, froh, f, kz):
    if abs(kx) > 0.45:
        r = 1 if kx > 0 else -1
        kopf(bild, x + (9 if r > 0 else -10), 9, r, froh, zu(f, 30, 8))
    elif kz > 0:                                        # von vorn
        bild.rechteck(x + round(6 * kx) - 3, 7, 6, 5, HAUT)
        for dx in (-2, 1):
            if froh:
                bild.rechteck(x + round(6 * kx) + dx, 9, 2, 1, AUGE)
            else:
                bild.rechteck(x + round(6 * kx) + dx, 8, 2, 2, (255, 255, 255))
                bild.setze(x + round(6 * kx) + dx + 1, 9, AUGE)


def maus_im_panzer(bild, x, m):
    """Nur der Oberkörper einer Maus schaut heraus."""
    fx, fz, n, huepf = m
    c, ohr = MAEUSE[n]
    px, y = x + round(fx), 2 - huepf
    bild.rechteck(px - 2, y + 1, 5, 6, c)
    bild.rechteck(px - 3, y, 2, 2, ohr)
    bild.rechteck(px + 2, y, 2, 2, ohr)
    bild.setze(px - 1, y + 3, AUGE)
    bild.setze(px + 1, y + 3, AUGE)
    bild.setze(px, y + 4, ohr)


def drehung(f):
    """Winkel der Drehung: läuft an, saust und läuft aus; am Ende zeigt der Kopf wieder nach rechts."""
    if f < DREHT:
        return 0
    ziel = 2 * math.pi * 7
    p = (f - DREHT) / (STEHT - DREHT)
    if p >= 1:
        return ziel
    return ziel * (p - math.sin(2 * math.pi * p) / (2 * math.pi) * 0.8)


def freie_maeuse(bild, f):
    """Drei Mäuse eilen herbei und springen eine nach der anderen hinein."""
    for n, (start, platz) in enumerate(((-6, 14), (70, 51), (78, 59))):
        ab = SPRUNG + 9 * n
        c = {"b": MAEUSE[n][0], "a": MAEUSE[n][1]}
        if f < KOMMEN or f >= ab + 9:
            continue
        links = start > 32
        if f < ab:
            p = weich(f, KOMMEN, KOMMEN + 22)
            x = start + (platz - start) * p
            y = 13
            if n == 0 and SCHUBS <= f < SCHUBS + 6:     # sie schubst kräftig an
                x += 4
            if f >= DREHT + 4:
                y -= (f // 5 + n) % 2 * 2
            stell(bild, "maeuschen", x, y, "geht" if p < 1 else "steht", f // 4, links, c)
        else:
            p = (f - ab) / 9
            stell(bild, "maeuschen", platz + (MX - platz) * p, 13 - 6 * p - 16 * p * (1 - p), "steht", 0, links, c)


def extra(bild, f, leer):
    if f < RUTSCHT:
        aufrecht(bild, -14 + (MX - 6 + 14) * f / RUTSCHT, f, True)
    elif f < FAELLT:                                    # die Füße rutschen weg
        x = MX - 6 + 4 * (f - RUTSCHT) / (FAELLT - RUTSCHT)
        aufrecht(bild, x + (f // 2) % 2, f // 2 * 6, True)
    elif f < LIEGT:                                     # hui, auf den Rücken
        p = (f - FAELLT) / (LIEGT - FAELLT)
        x = round(MX - 2 + 2 * p)
        y = -round(16 * p * (1 - p))
        if p < 0.5:
            for k, h in enumerate((4, 7, 8, 9, 9)):
                bild.rechteck(x - h, 7 + k + y, 2 * h, 1, PANZER)
            bild.rechteck(x - 9, 12 + y, 18, 1, BAUCH)
            kopf(bild, x + 9, 9 + y, 1)
        else:
            bild.rechteck(x - 9, 8 + y, 18, 1, BAUCH)
            for k, h in enumerate((9, 9, 8, 7, 4)):
                bild.rechteck(x - h, 9 + k + y, 2 * h, 1, PANZER)
            kopf(bild, x + 9, 9 + y, 1)
    else:
        w = drehung(f)
        insassen = []
        for n in range(3):
            if f >= SPRUNG + 9 * n + 9:
                a = w + n * 2.09 + 1.2
                insassen.append((5.2 * math.cos(a), math.sin(a), n, (f // 6 + n) % 2))
        insassen.sort(key=lambda m: m[1])
        schale(bild, MX, f, w, insassen, f >= SPRUNG)
        if DREHT + 6 <= f < STEHT - 12:                 # Eis spritzt, Streifen zeigen den Schwung
            for s in (-1, 1):
                k = (f // 2) % 4
                bild.rechteck(MX + s * (13 + 2 * k), 13, 2, 1, EIS_H)
                bild.rechteck(MX + s * (15 + 2 * k) - 1, 11 - k % 2, 3, 1, EIS_D)
        freie_maeuse(bild, f)


bilder = szene("kammer", [], [eff("ausruf", RUTSCHT, 12, 42, 1), eff("frage", LIEGT + 2, 14, 45, 2), eff("note", SAUST, 22, 9, 6), eff("note", SAUST + 26, 22, 55, 6), eff("herz", LANGSAM + 6, 34, 52, 5)], ende=ENDE, hinten=hinten, extra=extra)
