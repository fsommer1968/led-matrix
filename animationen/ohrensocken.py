"""Dem Hasen frieren die langen Ohren, da zieht ihm das Kind zwei bunte Socken darüber, und er hüpft vor Freude. Sofort kommen zwei weitere Hasen angehoppelt und halten ihm die Ohren hin, und der zweite hilft gleich dem dritten."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "ohrensocken"
TITEL = "Socken für die Ohren"
MODELL = "Opus 5.6"

HIMMEL, HUEGEL, SCHNEE, SCHATTEN, STERN = (10, 26, 84), (22, 44, 116), (225, 232, 250), (120, 136, 192), (150, 150, 190)
KF = {"a": (255, 255, 255), "b": (255, 40, 130), "c": (222, 180, 148), "d": (30, 14, 10), "e": (255, 150, 0), "g": (70, 90, 190), "s": (110, 60, 24), "m": (170, 0, 30)}
KIND = ["...aa...", "..bbbb..", ".bbbbbb.", ".accdcd.", "..cccc..", "..cmmc..", "..eeee..", "..eeee..", "..eeee..", "..g..g..", "..s..s.."]
SCHRITT = KIND[:-2] + ["...gg...", "...ss..."]
HF = {"w": (250, 250, 255), "s": (170, 180, 215), "k": (12, 10, 20), "r": (255, 130, 165), "n": (255, 80, 130), "z": (150, 0, 40)}
# der Hase sitzt von vorn; die Ohren (je 2 breit, 5 hoch) kommen einzeln dazu
HASE = [".wwwwww.", "wwkwwkww", "wwwnnwww", ".wwzzww.", "wwwsswww", "wwwsswww", "sw.ww.ws"]
FROH = [".wwwwww.", "wwkwwkww", "rwwnnwwr", ".wzzzzw.", "wwwsswww", "wwwsswww", "sw.ww.ws"]
SOCKEN = (((255, 30, 50), (255, 235, 220)), ((0, 205, 90), (255, 220, 0)), ((60, 130, 255), (255, 255, 255)))
PLATZ = (4, 31, 44)                                     # linke Kante der drei Hasen
KOMMT, DA, NIMMT, ZIEHT_AN, NEUE, HALTEN, HIN, GIBT, WIRFT, ENDE = 14, 40, 48, 60, 92, 120, 134, 160, 176, 250
AN = (ZIEHT_AN + 9, 153, WIRFT + 14)                    # dann sitzen die Socken
WEG = [(KOMMT, 66, 0), (DA, 14, 0), (HIN, 14, 0), (HIN + 8, 21, 0), (GIBT + 20, 21, 0), (GIBT + 28, 18, 0), (ENDE, 18, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((21, 1), (41, 2), (59, 1)):
            b.setze(x, y, STERN)
        b.rechteck(46, 11, 18, 2, HUEGEL)
        b.rechteck(0, 12, 20, 1, HUEGEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


def paar(bild, x, y, n, weit=0):
    """Ein Sockenpaar, vier hoch; die beiden Socken liegen weit Pixel auseinander."""
    for i in range(4):
        bild.rechteck(x, y + i, 2, 1, SOCKEN[n][i % 2])
        if weit:
            bild.rechteck(x + weit, y + i, 2, 1, SOCKEN[n][i % 2])


def hase(bild, x, y, f, k, an, froh, zittert, neigt=0):
    """Hase k mit linker Kante x, unterste Zeile y; an = 0..1, so weit sind die Socken übergezogen."""
    if zittert:
        x += (f // 2) % 2
    bild.figur(x, y - 6, FROH if froh else HASE, HF)
    for seite, ox in ((0, x + 1), (1, x + 5)):
        for i in range(5):
            yy = y - 11 + i
            kipp = neigt if i < 3 else 0                # die Ohren hinhalten: zum Kind geneigt
            if an >= (i + 1) / 5:
                bild.rechteck(ox - kipp, yy, 2, 1, SOCKEN[k][i % 2])
            else:
                kalt = zittert and i < 3
                bild.rechteck(ox - kipp, yy, 2, 1, (110, 150, 255) if kalt else HF["w"])
                if 0 < i < 4 and not kalt:
                    bild.rechteck(ox - kipp + 1 - seite, yy, 1, 1, HF["r"])


def hasen(bild, f):
    for k in range(3):
        an = pfad(f, [(AN[k] - 8, 0, 0), (AN[k], 1, 0)])[0]
        froh = f >= AN[k] + 4
        hopp = round(1.3 * abs(math.sin((f - AN[k]) * 0.24))) if froh and (f < HALTEN or f >= AN[2]) else 0
        if k == 0:
            hase(bild, PLATZ[0], 12 - hopp, f, k, an, froh, f < ZIEHT_AN)
            continue
        t0, t1 = NEUE + (k - 1) * 7, HALTEN + (k - 1) * 5
        if f < t0:
            continue
        x = round(pfad(f, [(t0, 66, 0), (t1, PLATZ[k], 0)])[0])
        if f < t1:
            hopp = round(1.4 * abs(math.sin((f - t0) * 0.4)))
        neigt = 1 if f >= t1 and an == 0 and (f // 7) % 2 else 0
        hase(bild, x, 12 - hopp, f, k, an, froh, False, neigt)


def extra(bild, f, leer):
    hasen(bild, f)
    if f < KOMMT:
        return
    x = pfad(f, WEG)[0]
    laeuft = abs(pfad(f + 1, WEG)[0] - pfad(f - 1, WEG)[0]) > 0.15
    links = f < HIN + 3 or GIBT + 18 <= f < GIBT + 28
    froh = f >= AN[2] + 6
    hopp = round(1.4 * abs(math.sin(f * 0.3))) if AN[0] + 6 <= f < NEUE or froh else 0
    kx, ky = round(x), 2 - hopp
    bild.figur(kx, ky, SCHRITT if laeuft and (f // 3) % 2 else KIND, KF, spiegeln=links)
    vorn, hinter = (kx - 2, kx + 7) if links else (kx + 8, kx - 1)      # Spalte der Hand vorn und hinten
    # die übrigen Socken hängen über dem hinteren Arm
    rest = [n for n, t in enumerate((NIMMT, HIN + 6, GIBT)) if f < t]
    ax = hinter + 1 if links else hinter - 2 * len(rest) + 1
    if rest:
        for i, n in enumerate(rest):
            paar(bild, ax + 2 * i, 8 - hopp, n)
        bild.rechteck(ax, 7 - hopp, 2 * len(rest), 1, KF["e"])
    # das Paar in der vorderen Hand, dann über die Ohren damit
    for n, (a, b) in enumerate(((NIMMT, AN[0] - 8), (HIN + 6, AN[1] - 8))):
        if a <= f < b:
            bild.setze(vorn + (1 if links else -1), 8 - hopp, KF["e"])
            paar(bild, vorn - (1 if links else 0), 8 - hopp, n)
        if b <= f < AN[n] + 3:
            hy = 1 + min(4, max(0, f - b) // 2)
            sx = vorn + 2 if links else vorn - 2
            bild.linie(sx, 8, vorn, hy + 2, KF["e"])
            bild.setze(vorn, hy + 1, KF["c"])
            bild.setze(vorn, hy, KF["c"])
    if GIBT <= f < WIRFT + 6:                           # das letzte Paar reicht es dem zweiten Hasen, der wirft es weiter
        if f < WIRFT:
            p = min(1, (f - GIBT) / 10)
            paar(bild, round(29 + 9 * p), 8, 2)
            if p < 1:
                bild.rechteck(kx + 7, 8, max(1, round(29 + 9 * p) - kx - 7), 1, KF["e"])
        else:
            p = (f - WIRFT) / 6
            paar(bild, round(38 + 7 * p), round(7 - 8 * p - 4 * p * (1 - p)), 2, 2 + round(2 * p))
    if froh:
        for s, axx in ((-1, kx + 1), (1, kx + 6)):      # Arme hoch
            bild.setze(axx, 7 - hopp, KF["e"])
            bild.rechteck(axx + s, 5 - hopp, 1, 2, KF["c"])


bilder = szene("kammer", [], [eff("frage", 4, 16, 17, 2), eff("herz", AN[0] + 6, 22, 27, 3), eff("ausruf", HALTEN + 6, 14, 26, 0), eff("herz", AN[2] + 12, 30, 57, 3)], ende=ENDE, hinten=hinten, extra=extra)
