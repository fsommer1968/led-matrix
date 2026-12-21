"""Die Katze schläft oben auf dem Geschenkestapel, und das Kind zieht ein Paket nach dem anderen unten heraus und packt es aus. Die Katze sinkt Stück für Stück tiefer und schläft am Ende seelenruhig auf dem Boden weiter."""
from szene import eff, gestalt, schnarchen, szene

NAME = "geschenkstapel_katze"
TITEL = "Die Katze auf dem Gabentisch"
MODELL = "Opus 5.5"

WAND, LEISTE, BODEN = (45, 20, 55), (80, 40, 90), (33, 11, 0)
PAKETE = (((0, 90, 255), (255, 210, 0)), ((0, 170, 50), (255, 0, 60)), ((230, 0, 40), (255, 255, 255)))
SX, BB, BH = 18, 12, 3                              # Stapel: linke Kante, Paketbreite, Pakethöhe
# schlafende Katze, zusammengerollt (Augen zu)
KATZE = ["..c.c....", ".ccccc...", "cdcdcccct", ".cccccctt"]
KF = {"c": (215, 215, 230), "d": (130, 130, 155), "t": (130, 130, 155)}
KIND, KIF = gestalt("kind_rot", "steht")
JUBEL, _ = gestalt("kind_rot", "jubelt")
KX = 46
ZIEHT = (34, 98, 162)                               # wann das unterste Paket herausgezogen wird
ZIEH, FALL, AUF = 14, 6, 16                         # Dauer: ziehen, nachrutschen, auspacken


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 11, 64, 2, LEISTE)
        b.rechteck(0, 13, 64, 3, BODEN)


def paket(bild, x, y, farben):
    grund, band = farben
    bild.rechteck(x, y, BB, BH, grund)
    bild.rechteck(x + BB // 2 - 1, y, 2, BH, band)


def extra(bild, f, leer):
    gezogen = sum(1 for t in ZIEHT if f >= t)       # so viele Pakete sind schon unten heraus
    stapel = list(range(gezogen, 3))                # Pakete, die noch im Stapel liegen (unten zuerst)
    u = f - ZIEHT[gezogen - 1] if gezogen else 999
    rutscht = gezogen and u < ZIEH + FALL
    # das gerade gezogene Paket: gleitet nach rechts, wird dann ausgepackt
    if gezogen and u < ZIEH + FALL + AUF:
        p = min(1, u / ZIEH)
        x = round(SX + (KX - BB - 2 - SX) * p)
        if u < ZIEH + FALL + AUF - 4 or (f // 2) % 2:
            paket(bild, x, 13 - BH, PAKETE[gezogen - 1])
    # der Stapel darüber rutscht nach, sobald das Paket draußen ist
    nach = 0
    if rutscht:
        nach = BH - min(BH, max(0, u - ZIEH) * BH // FALL)
    oben = 13
    for k, i in enumerate(stapel):
        y = 13 - BH * (k + 1) - nach
        paket(bild, SX, y, PAKETE[i])
        oben = y
    if not stapel:
        oben = 13 - nach
    bild.figur(SX + 2, oben - 4, KATZE, KF)
    schnarchen(bild, f, SX + 9, max(0, oben - 8))
    # das Kind zieht und jubelt beim Auspacken
    jubelt = gezogen and ZIEH + FALL <= u < ZIEH + FALL + AUF and (f // 4) % 2
    bild.figur(KX, 5, JUBEL if jubelt else KIND, KIF, spiegeln=not jubelt)


bilder = szene("kammer", [],
    [eff("konfetti", t + ZIEH + FALL, AUF, KX - 6, 6) for t in ZIEHT] + [eff("herz", 200, 30, KX + 3, 2)],
    ende=240, hinten=hinten, extra=extra)
