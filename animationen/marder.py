"""Der Marder klaut nachts die Christbaumkugeln aus der Schachtel. Damit schmückt er sein eigenes Bäumchen auf dem Dachboden."""
import baukasten as bk
from basis import GELB, ROT, WEISS
from szene import eff, szene, zwischen

NAME = "marder"
TITEL = "Der Marder"
MODELL = "Opus 5.5"

MARDER = [["........b.b..", "........bbbb.", "bb......bbkbn", "bbbbbbbbbww..", ".bbbbbbbbbw..", "..b.b...b.b.."], ["........b.b..", "........bbbb.", "bb......bbkbn", "bbbbbbbbbww..", ".bbbbbbbbbw..", ".b...b.b...b."]]
FARBEN = {"b": (150, 80, 30), "w": (255, 235, 190), "k": (0, 0, 0), "n": (255, 130, 130)}
KUGELN = [ROT, (0, 130, 255), GELB]
# (Start, Farbe): je Runde holt er eine Kugel
RUNDEN = [10, 78, 146]
DAUER = 64
PLATZ = [(55, 10), (59, 9), (57, 6)]


def kugel(bild, x, y, farbe):
    bild.rechteck(x, y, 3, 2, farbe)
    bild.setze(x + 1, y - 1, (200, 200, 210))
    bild.setze(x, y, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for k in range(64):                     # die Dachschräge
            b.rechteck(k, 0, 1, max(0, abs(k - 32) // 9), (90, 44, 14))
        bk._tanne(b, 57, 10)
        b.rechteck(2, 10, 12, 4, (190, 140, 80))  # Schachtel
        b.rechteck(2, 10, 12, 1, (235, 190, 120))
    for n, t in enumerate(RUNDEN):
        if f < t + 20:                          # noch in der Schachtel
            bild.rechteck(3 + n * 4, 8, 2, 2, KUGELN[n])
        elif f >= t + DAUER:                    # schon am Baum
            x, y = PLATZ[n]
            bild.rechteck(x - 1, y, 2, 2, KUGELN[n])
            bild.setze(x - 1, y, WEISS)
    if f >= RUNDEN[-1] + DAUER + 6:
        bild.rechteck(56, 2, 3, 1, GELB)
        bild.rechteck(57, 1, 1, 3, GELB)


def extra(bild, f, leer):
    for n, t in enumerate(RUNDEN):
        u = f - t
        if not 0 <= u < DAUER + (0 if n < 2 else 60):
            continue
        if u < 18:                              # er kommt
            x, links = (zwischen(u, 0, 16, 36, 12), True)
        elif u < DAUER:
            x, links = zwischen(u, 22, DAUER - 4, 12, 42), False
        else:
            x, links = 40, False
        laeuft = u < 16 or 22 <= u < DAUER - 4
        hopp = 1 if laeuft and f // 4 % 2 else 0
        freut = f // 6 % 2 if u >= DAUER + 8 else 0
        bild.figur(round(x), 8 - hopp - freut, MARDER[f // 4 % 2 if laeuft else 0], FARBEN, spiegeln=links)
        if 20 <= u < DAUER:                     # die Kugel im Maul
            kugel(bild, round(x) + 12, 10 - hopp, KUGELN[n])


bilder = szene("kammer", [], [eff("stern", RUNDEN[0] + DAUER, 14, 48, 2), eff("stern", RUNDEN[1] + DAUER, 14, 48, 2), eff("stern", RUNDEN[2] + DAUER, 16, 48, 1), eff("herz", 220, 26, 44, 1)], ende=250, hinten=hinten, extra=extra)
