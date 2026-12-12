"""Der Paketbote wirft dem Nachbarn ein Paket nach dem anderen zu, bis der hinter dem Stapel verschwindet. Dann kippt der Berg um."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "paketnachbar"
TITEL = "Der Paketnachbar"
MODELL = "Opus 5.5"

ERST, ABSTAND, ANZAHL, KIPP = 26, 11, 12, 186
BOTE = [".yyy.", ".hhh.", ".hah.", "yyyyy", "hyyyh", ".yyy.", ".b.b.", ".k.k."]
FB = {"y": (255, 200, 0), "h": (214, 173, 143), "a": (0, 0, 0), "b": (20, 40, 120), "k": (40, 40, 50)}
OPA = [".ww", "www", "hah", "hhh", "ccc", "ccc", "ccc", "ccc", "bb.", "kk."]
FO = {"w": (230, 230, 240), "h": (214, 173, 143), "a": (0, 0, 0), "c": (40, 130, 220), "b": (60, 60, 80), "k": (40, 40, 50)}
FARBEN = [(200, 140, 70), (220, 30, 40), (40, 90, 255), (0, 170, 60), (255, 200, 0), (180, 0, 200)]
# Paket: (x, y, Breite, Höhe) im fertigen Stapel, von unten nach oben
STAPEL = [(41, 11, 5, 3), (46, 11, 5, 3), (51, 11, 5, 3), (43, 8, 4, 3), (47, 8, 5, 3), (52, 9, 4, 2), (42, 6, 5, 2), (47, 5, 4, 3), (51, 6, 5, 3), (44, 3, 4, 3), (48, 2, 4, 3), (46, 0, 4, 2)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(38, 0, 26, 14, (70, 60, 90))         # das Haus des Nachbarn
        b.rechteck(46, 3, 7, 11, (110, 60, 30))
        b.setze(51, 8, (255, 210, 0))
        b.rechteck(56, 3, 5, 4, (255, 200, 90))


def extra(bild, f, leer):
    # der Nachbar in der Tür
    if f < KIPP + 12:
        bild.figur(48, 4, OPA, FO)
    # der Bote
    bx = round(zwischen(f, 0, 20, -6, 16)) if f < 170 else round(zwischen(f, 170, 190, 16, -8))
    hopp = (f // 3) % 2 if f < 20 or 170 <= f < 190 else 0
    wurf = any(0 <= f - (ERST + i * ABSTAND) < 3 for i in range(ANZAHL))
    bild.figur(bx - 2, 6 - hopp, BOTE, FB, spiegeln=170 <= f)
    if wurf:
        bild.setze(bx + 3, 8, (214, 173, 143))
    if 20 <= f < 170:                                   # sein Wagen voller Pakete
        bild.rechteck(6, 9, 7, 4, (150, 150, 165))
        bild.rechteck(7, 13, 2, 1, (40, 40, 50))
        bild.rechteck(11, 13, 2, 1, (40, 40, 50))
        for k in range(max(0, (ANZAHL - sum(1 for i in range(ANZAHL) if f >= ERST + i * ABSTAND)) // 3)):
            bild.rechteck(7, 8 - 2 * k, 5, 2, FARBEN[k % len(FARBEN)])
    # die Pakete
    for i, (x, y, b, h) in enumerate(STAPEL):
        t = ERST + i * ABSTAND
        u = f - t
        farbe = FARBEN[i % len(FARBEN)]
        if u < 0:
            continue
        if f >= KIPP:                                   # der Berg kippt nach links
            v = f - KIPP
            fall = min(1.0, v / 14)
            nx = round(x - fall * (14 + (12 - y)))
            ny = round(y + fall * (11 - y - h + 3))
            if v < 40 or i < 6:
                bild.rechteck(nx, min(13 - h + 1, ny), b, h, farbe)
                bild.rechteck(nx + b // 2, min(13 - h + 1, ny), 1, h, (255, 230, 120))
            continue
        if u < 8:                                       # im Bogen vom Boten zum Stapel
            p = u / 8
            px = round(19 + (x - 19) * p)
            py = round(7 + (y - 7) * p - 6 * p * (1 - p) * 2)
        else:
            px, py = x, y
        bild.rechteck(px, py, b, h, farbe)
        bild.rechteck(px + b // 2, py, 1, h, (255, 230, 120))
    if f >= KIPP + 12:                                  # der Nachbar steht wieder
        bild.figur(48, 4, OPA, FO)


bilder = szene("kammer", [], [eff("ausruf", ERST + 6 * ABSTAND, 14, 49, 0), eff("frage", 160, 24, 46, 0), eff("ausruf", KIPP + 2, 14, 30, 0), eff("stern", KIPP + 16, 22, 49, 2), eff("herz", KIPP + 30, 24, 49, 1)], ende=250, hinten=hinten, extra=extra)
