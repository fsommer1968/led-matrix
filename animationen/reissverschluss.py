"""Die Maus findet mitten im Schnee einen Reißverschluss und zieht ihn auf, und unter der weißen Decke liegt schon der grüne Frühling mit bunten Blumen und einem schlafenden Bären. Der blinzelt, und schnell zieht sie wieder zu, nur eine Blume schaut noch heraus."""
from szene import eff, szene
from _buehne import weich
from _figurinen import schlaf
from _form import mal, oval
from _gestalten import huepft
from _stell import zu

NAME = "reissverschluss"
TITEL = "Der Reißverschluss im Schnee"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (26, 40, 120), (206, 216, 244)
WIESE, WIESE_D = (50, 170, 70), (24, 120, 56)
METALL, METALL_D, GRIFF = (255, 205, 70), (150, 110, 50), (240, 60, 70)
NAHT = 11
VON, BIS = 7, 57
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."]
MC = {"a": (255, 110, 150), "b": (112, 104, 150), "k": (250, 250, 255), "s": (250, 190, 40)}
FINDET, ZIEHT, AUF, WACHT, ZU, FERTIG, RIECHT, ENDE = 26, 40, 112, 134, 148, 188, 206, 250


def schieber(f):
    if f < ZIEHT:
        return VON
    if f < ZU:
        return VON + (BIS - VON) * weich(f, ZIEHT, AUF)
    return BIS - (BIS - VON) * weich(f, ZU, FERTIG)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 6, HIMMEL)
        b.rechteck(0, 6, 64, 1, (246, 248, 255))
        b.rechteck(0, 7, 64, 9, SCHNEE)
        for x, y in ((9, 2), (29, 1), (50, 3)):
            b.setze(x, y, (170, 180, 230))
    s = schieber(f)
    offen = []
    for x in range(64):                                 # Spalt links vom Schieber
        h = 0
        if VON <= x < s:
            h = min(4.0, (s - x) * 0.55, (x - VON + 1) * 0.8)
        offen.append(h)
        if h >= 0.6:
            o, u = round(NAHT - h), round(NAHT + h)
            bild.rechteck(x, o + 1, 1, u - o - 1, WIESE if (x // 3) % 2 else WIESE_D)
    # der Bär schläft auf der Wiese
    oben = {x: round(NAHT - h) for x, h in enumerate(offen)}
    unten = {x: round(NAHT + h) for x, h in enumerate(offen)}
    buehne = [list(z) for z in bild.px]
    wach = WACHT <= f < ZU + 20
    oval(bild, 29, 12, 7, 2.6, (186, 110, 52))
    oval(bild, 37, 12, 3, 2.4, (186, 110, 52))
    bild.rechteck(35, 9, 2, 1, (150, 84, 40))
    bild.rechteck(39, 9, 2, 1, (150, 84, 40))
    bild.rechteck(37, 13, 4, 1, (245, 205, 150))
    bild.setze(40, 12, (20, 10, 20))
    if wach:
        bild.rechteck(36, 11, 2, 1, (255, 255, 255))
        bild.setze(37, 11, (20, 10, 20))
    else:
        bild.rechteck(36, 11, 2, 1, (110, 56, 26))
    for n, (x, y) in enumerate(((13, 11), (18, 13), (46, 12), (51, 10), (24, 8))):    # Blumen
        c = ((255, 90, 160), (255, 230, 80), (255, 110, 90), (170, 130, 255), (255, 255, 255))[n]
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            bild.setze(x + dx, y + dy, c)
        bild.setze(x, y, (255, 200, 50) if n != 1 else (240, 110, 40))
    for x in range(64):                                 # alles außerhalb des Spalts bleibt verdeckt
        for y in range(6, 16):
            if not oben[x] < y < unten[x]:
                bild.px[y][x] = buehne[y][x]
        if offen[x] >= 0.6:                             # Zähne an beiden Kanten
            c = METALL if x % 2 else METALL_D
            bild.setze(x, oben[x], c)
            bild.setze(x, unten[x], c)
        elif VON - 1 <= x <= BIS + 1:
            bild.setze(x, NAHT, METALL if x % 2 else METALL_D)


def extra(bild, f, leer):
    s = round(schieber(f))
    bild.rechteck(s - 1, NAHT - 1, 3, 3, GRIFF)         # der Schieber
    bild.setze(s, NAHT, (255, 230, 200))
    if AUF + 4 < f < WACHT:
        schlaf(bild, f, 41, 5, (255, 255, 255))
    z = list(MAUS)
    if zu(f, 48, 14):
        z[2] = z[2].replace("k", "b")
    if f < ZIEHT:
        x, links, y = -4 + 13 * weich(f, 0, FINDET), False, 9
    elif f < WACHT:
        x, links, y = s + 4, False, 9 - (1 if f < AUF and (f // 4) % 2 else 0)
    elif f < ZU:
        x, links, y = s + 1, True, 9 - (2 if f < WACHT + 6 else 0)
    elif f < FERTIG:                                    # schnell, schnell wieder zu
        x, links, y = s + 1, True, 9 - (f // 2) % 2
    else:
        x, links, y = VON + 1 + 9 * weich(f, FERTIG + 4, RIECHT), False, 9 - (1 if FERTIG + 4 < f < RIECHT and (f // 4) % 2 else huepft(f, 1) if f > RIECHT + 14 else 0)
    if ZIEHT <= f < FERTIG:                             # sie hält den Griff fest
        hx = round(x) + (-2 if not links else -3)
        bild.linie(s, NAHT - 1, hx, round(y) - 1, (255, 160, 160))
    mal(bild, x, y, z, MC, links)
    if f > FERTIG - 4:                                  # eine Blume ist draußen geblieben
        q = weich(f, FERTIG - 4, FERTIG + 8)
        bx = 23
        bild.rechteck(bx, round(11 - 3 * q), 1, round(1 + 3 * q), WIESE_D)
        by = round(10 - 4 * q)
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1), (-1, -1), (1, -1), (1, 1), (-1, 1)):
            bild.setze(bx + dx, by + dy, (255, 80, 150))
        bild.setze(bx, by, (255, 220, 70))


bilder = szene("kammer", [], [eff("frage", FINDET - 4, 14, 17, 0), eff("ausruf", WACHT, 14, 47, 0), eff("herz", RIECHT + 6, 26, 16, 3)], ende=ENDE, hinten=hinten, extra=extra)
