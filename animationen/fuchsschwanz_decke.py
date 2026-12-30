"""Der große Fuchs schläft im Schnee und hat sich mit seinem buschigen Schwanz zugedeckt, da schlüpfen die frierende Maus und der Hase mit darunter. Als aber auch der Igel dazukommt, pikst es, und der Fuchs fährt in die Höhe, und traurig rollt der Igel davon, da wirft ihm der Fuchs seine dicke Mütze über die Stacheln, und nun passen alle unter eine Decke."""
import math

from szene import szene
from _buehne import scheibe
from _form import mal
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "fuchsschwanz_decke"
TITEL = "Unter dem Fuchsschwanz"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (20, 40, 118), (232, 238, 255)
LEIB, FELL, SCHWANZ = (206, 84, 20), (255, 132, 40), (255, 158, 66)
KOPF = ["ff...........ff", "fff.........fff", "fffffffffffffff", "fffffffffffffff", "ffkkkfffffkkkff", "wwfffffffffffww", "wwwwfffffffwwww", ".wwwwwkkkwwwww.", "...wwwwkwwww..."]
MUETZE = ["...www...", "..bbbbb..", ".bbbbbbb.", "bbbbbbbbb", "wwwwwwwww"]
MUF = {"w": WEISS, "b": (60, 140, 255)}
MAUS = ["...aa......", "..aaaa.b...", "..aaaabbb..", "...aabbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "a.bbbbbb...", ".aabb.bb..."]
MF = {"a": (255, 130, 170), "b": (206, 210, 236), "k": DUNKEL, "d": (100, 90, 150), "w": WEISS}
HASE = ["....w.w...", "....p.p...", "....p.p...", "...wwwww..", "...wwkwww.", "...wwwwwp.", "..wwwwww..", ".wwwwwwww.", "wwwwwww...", ".www.www.."]
HF = {"w": (250, 250, 255), "p": (255, 140, 176), "k": DUNKEL, "d": (110, 100, 150)}
IGEL = ["..s.s.s....", ".sssssss...", "sSssSssgg..", "sssssssgkg.", "sSssSsggggn", ".ssssggggg.", "..gg..gg..."]
IF = {"s": (112, 74, 120), "S": (244, 222, 190), "g": (252, 206, 160), "k": DUNKEL, "n": (40, 20, 50), "d": (150, 90, 90)}
KUGEL = (["..s.s.s..", ".sssssss.", "ssSsssSss", ".sssssss.", "ssSsssSss", ".sssssss.", "..s.s.s.."], [".s..s..s.", "ssssSssss", ".sssssss.", "sSssssssS", ".sssssss.", "ssssSssss", ".s..s..s."])
FX = 9                                                   # Mitte des Fuchskopfes
PLATZ = {"m": 30, "h": 39, "i": 48}                      # hier liegen sie unter dem Schwanz
MAUS_K, MAUS_D, HASE_K, HASE_D, IGEL_K, IGEL_D, PIKS = 12, 44, 58, 84, 98, 120, 130
AB, ROLLT, SITZT, WIRFT, HAT, KOMMT, DRIN, ENDE = 149, 157, 171, 194, 212, 224, 246, 288
VOR = 34                                                 # so viele Bilder, bis er zugedeckt schläft
SPRUNG = 10                                              # so lange dauert der Hüpfer unter die Decke


def muetze(b, x, oben):
    b.figur(round(x) - 4, round(oben), MUETZE, MUF)


def fuchskopf(b, f, oben, augen, mund, muetz, blick=0):
    """Kopf des Fuchses von vorn, 15 breit und 9 hoch, die Mütze sitzt zwischen den Ohren; oben = Zeile der Ohrspitzen."""
    z = list(KOPF)
    if augen != "zu":
        z[4] = z[3]
    if mund == "o":
        z[6], z[7], z[8] = "wwwwffkkkffwwww", ".wwwwwmmmwwwww.", "...wwwmmmwww..."
    y = round(oben)
    b.rechteck(FX - 4, y + 7, 12, 7 - y, FELL)           # der Hals, wenn er hochfährt, geht in den Leib über
    b.figur(FX - 7, y, z, {"f": FELL, "w": (255, 248, 236), "k": DUNKEL, "m": (150, 20, 50)})
    if augen == "auf":                                   # runde dunkle Knopfaugen
        for x in (FX - 5, FX + 4):
            b.rechteck(x + blick, y + 4, 2, 2, DUNKEL)
            b.setze(x + blick + 1, y + 4, WEISS)
    elif augen == "weit":
        for x in (FX - 6, FX + 4):
            b.rechteck(x, y + 2, 3, 3, WEISS)
            b.setze(x + 1, y + 3, DUNKEL)
    if mund == "lacht":
        b.rechteck(FX - 2, y + 8, 5, 1, (150, 20, 50))
    if muetz:
        muetze(b, FX, y - 2)


# Oberkante des Schwanzes je Spalte: links die spitze weiße Quaste, in der Mitte dick und buschig, rechts schlank am Leib
KANTE = [12, 11, 10, 10] + [9] * 30 + [10] + [11]


LAGEN = (((55, 11), (59, 6), (55, 3)), ((54, 11), (58, 1), (44, 4)), ((53, 11), (46, 1), (31, 8)), ((53, 12), (36, 8), (22, 11)))


def schwanz(b, p=1.0, wedelt=0):
    """Der buschige Schwanz: p = 0 steht er steil hinter ihm, p = 1 liegt er wie eine Decke vor dem Leib; die Spitze ist weiß."""
    if p >= 1:
        for k, o in enumerate(KANTE):
            b.rechteck(19 + k, o, 1, 14 - o, (255, 250, 240) if k < 7 else SCHWANZ)
        return
    q = p * (len(LAGEN) - 1)
    k = min(len(LAGEN) - 2, int(q))
    p0, p1, p2 = [tuple(a + (c - a) * (q - k) for a, c in zip(u, v)) for u, v in zip(LAGEN[k], LAGEN[k + 1])]
    for n in range(25):
        t = n / 24
        x = (1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0] + wedelt * t * 2
        y = (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1]
        scheibe(b, x, min(y, 13), 1.2 + 2.6 * math.sin(math.pi * min(1, 0.12 + t * 0.8)), (255, 250, 240) if t > 0.72 else SCHWANZ)
    b.rechteck(0, 14, 64, 2, SCHNEE)


def maus(b, x, y, f, augen="auf", geht=False, links=True):
    z = list(MAUS)
    if augen == "zu" or augen == "auf" and zu(f, 46, 12):
        z[3] = "...aabddbb."
    elif augen == "weit":
        z[3] = "...aabwkbb."
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    mal(b, x + 0.5, y, z, MF, links)


def hase(b, x, y, f, augen="auf", geht=False, links=True):
    z = list(HASE)
    if augen == "zu" or augen == "auf" and zu(f, 50, 30):
        z[4] = "...wddwww."
    if geht and (f // 3) % 2:
        z[-1] = "..wwwww..."
    mal(b, x, y, z, HF, links)


def igel(b, x, y, f, augen="auf", geht=False, links=True, muetz=False):
    """Igel von der Seite, 11 breit und 7 hoch, mit hellen Stachelspitzen; mit Mütze piekst nichts mehr."""
    z = list(IGEL)
    if augen == "zu" or augen == "auf" and zu(f, 48, 20):
        z[3] = "sssssssddg."
    if geht and (f // 3) % 2:
        z[-1] = "...gggg...."
    mal(b, x + 0.5, y, z, IF, links)
    if muetz:
        muetze(b, x + (1 if links else -1), y - 9)


def hinein(f, t, x0, x1, unten, sprung=4.2):
    """Der Hüpfer unter die Decke: liefert x, y und ob die Figur schon hinter dem Schwanz ist."""
    p = min(1, max(0, (f - t) / SPRUNG))
    y = 13 + (unten - 13) * p - 4 * sprung * p * (1 - p)
    return x0 + (x1 - x0) * p, y, p >= 0.5


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 2, SCHNEE)
    b = bild
    f -= VOR                                             # am Anfang deckt sich der Fuchs erst einmal zu
    schreck = PIKS <= f < AB + 8
    wach = PIKS <= f < DRIN + 12
    hebt = round(wegpunkt(f, ((PIKS, 0), (PIKS + 3, 3), (AB - 2, 3), (AB + 4, 0)))) if schreck or f < AB + 10 else 0
    # der Leib
    for k, (x0, x1) in enumerate(((26, 46), (22, 50), (19, 53), (17, 55), (17, 56), (17, 56), (17, 56), (17, 56), (17, 56))):
        b.rechteck(x0, 5 + k - min(1, hebt), x1 - x0 + 1, 1, LEIB)
    b.rechteck(17, 13, 40, 1, LEIB)
    # wer kommt gerade, wer liegt schon darunter
    vorn, hinten = [], []
    zitter = (f // 2) % 2
    for wer, fn, t0, t1, unten in (("m", maus, MAUS_K, MAUS_D, 12), ("h", hase, HASE_K, HASE_D, 12)):
        if f < t0:
            continue
        x1 = PLATZ[wer]
        if f < t1:
            x = wegpunkt(f, ((t0, 71), (t1 - 6, x1 + 8)))
            vorn.append((fn, x + (zitter if f > t1 - 8 else 0), 13, dict(geht=f < t1 - 6)))
        else:
            x, y, drin = hinein(f, t1, x1 + 8, x1, unten, 3.7)
            schlaeft = f >= t1 + SPRUNG + 4 and not wach
            augen = "weit" if PIKS + 1 <= f < AB + 10 else "zu" if schlaeft else "auf"
            (hinten if drin else vorn).append((fn, x, y - (1 if PIKS + 1 <= f < PIKS + 5 else 0), dict(augen=augen)))
    ix = PLATZ["i"]
    if IGEL_K <= f < IGEL_D:
        vorn.append((igel, wegpunkt(f, ((IGEL_K, 71), (IGEL_D - 4, ix + 8))) + (zitter if f > IGEL_D - 6 else 0), 13, dict(geht=f < IGEL_D - 4)))
    elif IGEL_D <= f < AB:
        x, y, drin = hinein(f, IGEL_D, ix + 8, ix, 10)
        (hinten if drin else vorn).append((igel, x, y, dict()))
    elif AB <= f < ROLLT:                                # erschrocken hüpft er wieder herunter
        p = (f - AB) / (ROLLT - AB)
        vorn.append((igel, ix + 7 * p, 10 + 3 * p - 8 * p * (1 - p), dict(links=False)))
    elif SITZT <= f < KOMMT:
        muetz = f >= HAT
        hop = (f // 4) % 2 if HAT + 4 <= f < KOMMT - 2 else 0
        vorn.append((igel, 57, 13 - hop, dict(links=muetz or f >= WIRFT, augen="zu" if f < WIRFT and (f // 12) % 2 else "auf", muetz=muetz)))
    elif KOMMT <= f:
        if f < DRIN - SPRUNG:
            vorn.append((igel, 57 - 2 * (f - KOMMT) / (DRIN - SPRUNG - KOMMT), 13, dict(geht=True, muetz=True)))
        else:
            x, y, drin = hinein(f, DRIN - SPRUNG, 55, ix, 10, 2.5)
            (hinten if drin else vorn).append((igel, x, y, dict(muetz=True, augen="zu" if f >= DRIN + 12 else "auf")))
    liegt = min(1, max(0, (f + VOR - 14) / 12)) if f < 0 else 1 if f < PIKS else wegpunkt(f, ((PIKS, 1), (PIKS + 4, 0), (AB - 9, 0), (AB, 1)))
    steil = liegt < 1
    if steil:
        schwanz(b, liegt, (0, 1, 0, -1)[f // 3 % 4] if f < 0 else 0)
    for fn, x, y, k in hinten:
        fn(b, x, y, f, **k)
    if not steil:
        schwanz(b)
    for fn, x, y, k in vorn:
        fn(b, x, y, f, **k)
    if ROLLT <= f < SITZT:                               # eingerollt kugelt er davon
        p = (f - ROLLT) / (SITZT - ROLLT)
        z = KUGEL[(f // 2) % 2]
        mal(b, 53 + 4 * p + 0.5, 13, z, IF)
    if SITZT + 2 <= f < WIRFT:                           # dicke Tränen, solange er abgewandt sitzt
        b.rechteck(62, 9 + (f // 3) % 4, 1, 2, (150, 220, 255))
    # der Kopf des Fuchses
    lieb = MAUS_D + SPRUNG <= f < MAUS_D + SPRUNG + 9 or HASE_D + SPRUNG <= f < HASE_D + SPRUNG + 9
    augen, mund, blick = "zu", "zu", 0
    if f < -10:
        augen, blick, mund = "auf", 1, "zu" if f % 34 < 12 else "o"
        if mund == "o":
            augen = "zu"                                 # er gähnt
    elif PIKS <= f < AB + 6:
        augen, mund = "weit", "o"
    elif AB + 6 <= f < DRIN + 12:
        augen, blick, mund = "auf", 1, "lacht" if f >= HAT else "zu"
    elif lieb:
        augen, blick, mund = "auf", 1, "lacht"
    elif f >= DRIN + 12:
        mund = "lacht"
    nickt = 1 if WIRFT - 6 <= f < WIRFT else -1 if WIRFT <= f < WIRFT + 4 else 0
    fuchskopf(b, f, 5 - hebt + nickt, augen, mund, f < WIRFT, blick)
    if WIRFT <= f < HAT:                                 # die Mütze fliegt über alle hinweg
        p = (f - WIRFT) / (HAT - WIRFT)
        muetze(b, FX + (58 - FX) * p, 3 + 1 * p - 4 * 3.4 * p * (1 - p) if p > 0 else 3)
    if PIKS <= f < PIKS + 12:                            # es pikst
        for x, y in ((-5, 2), (-1, 0), (3, 1), (7, 3)):  # Funken nur über den Stacheln
            b.setze(ix + x, max(0, y - (f - PIKS) // 6), (255, 230, 60))
    if PIKS + 2 <= f < AB - 2:
        b.rechteck(19, 0, 2, 3, (255, 60, 60))
        b.rechteck(19, 4, 2, 1, (255, 60, 60))
    if 0 <= f < PIKS - 6 and not lieb or f >= DRIN + 16:      # z z z
        u = f % 36
        if u < 28:
            k = u // 10
            b.figur(18 + k, 2 - k, ["zzzz", "..z.", ".z..", "zzzz"], {"z": (190, 210, 255)})
    if f >= DRIN + 8:
        herzchen(b, 57, 3 + (f // 9) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE + VOR, extra=extra)), 200)
