"""Aus dem großen Paket schauen durch zwei Löcher zwei Augen heraus. Die Maus will wissen, wer das ist, und wirft oben eine Möhre hinein, doch die fliegt gleich wieder heraus. Auch der Käse fliegt wieder heraus. Da wirft sie einen Knochen hinein, und der bleibt drin, das Paket hüpft vor Freude, und heraus springt ein kleiner Hund."""
from szene import szene
from _beiwerk import frage
from _gestalten import huepft, maus, wurf
from _krimskrams import puffchen, wegpunkt
from _naehkaestchen import kistendeckel
from _raffen import gerafft
from _rappelkiste import knochen, splitter, stube
from _requisiten import kaese
from _setzkasten import herzchen, moehre_steil
from _truhe import hund

NAME = "was_frisst_das_paket"
TITEL = "Was frisst das Paket?"
MODELL = "Opus 5.6"

WAND = (70, 92, 176)
ROT, GOLD = (236, 48, 72), (255, 214, 60)
KX, MX, OBEN = 43, 14, 5                                # Paket, Maus, oberste Zeile des Kartons
RUNDEN = ((6, 34), (106, 130), (202, 226))               # sie bringt etwas, sie wirft
FLUG, RUETTELT, RAUS, WEG = 14, 18, 30, 62
FREUT, PLATZT, ENDE = 242, 270, 318


def ding(b, k, x, y):
    """Möhre, Käse oder Knochen um (x, y)."""
    if k == 0:
        moehre_steil(b, x, y + 3)
    elif k == 1:
        kaese(b, x, y + 2)
    else:
        knochen(b, x, y)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    runde_ = 0 if f < RUNDEN[1][0] else 1 if f < RUNDEN[2][0] else 2
    kommt, wirft = RUNDEN[runde_]
    u = f - wirft
    # Möhre, Käse und Knochen
    laeuft = kommt <= f < wirft - 10
    mx = wegpunkt(f, ((kommt, -8), (wirft - 10, MX)))
    if runde_ < 2 and f >= wirft + WEG:
        mx = wegpunkt(f, ((wirft + WEG, MX), (RUNDEN[runde_ + 1][0] - 1, -8)))
        laeuft = True
    if f < PLATZT:
        if u < 0:
            ding(bild, runde_, mx + 1, 5 - (0 if runde_ < 2 else -1))
        elif u < FLUG:
            ding(bild, runde_, *wurf(u / FLUG, MX + 1, 5, KX, OBEN + 3, 3))
        elif runde_ < 2 and RAUS <= u < RAUS + 17:
            ding(bild, runde_, *wurf((u - RAUS) / 16, KX, OBEN + 3, -6, 11, 4))
    # das Paket: rüttelt, wenn es etwas nicht mag, und hüpft beim Knochen
    dx = (1 if (f // 2) % 2 else -1) if runde_ < 2 and RUETTELT <= u < RAUS else 0
    hop = huepft(f - FREUT, 2, 8) if FREUT <= f < PLATZT else 0
    offen = FLUG - 5 <= u < FLUG + 3 or runde_ < 2 and RAUS - 2 <= u < RAUS + 7
    if f < PLATZT:
        x0, oben = KX - 10 + dx, OBEN - hop
        bild.rechteck(x0, oben, 21, 9, ROT)
        bild.rechteck(x0 + 9, oben, 3, 9, GOLD)
        for s in (-1, 1):                               # zwei Löcher, darin zwei Augen
            ex = KX + dx + s * 6
            bild.rechteck(ex - 2, oben + 2, 5, 5, (54, 16, 50))
            if FREUT <= f:
                bild.rechteck(ex - 1, oben + 3, 3, 1, (255, 255, 255))
                bild.setze(ex - 2, oben + 4, (255, 255, 255))
                bild.setze(ex + 2, oben + 4, (255, 255, 255))
            elif dx or f % 60 in (20, 21, 22):
                bild.rechteck(ex - 1, oben + 4, 3, 1, (255, 255, 255))
            else:
                bild.rechteck(ex - 1, oben + 3, 3, 3, (255, 255, 255))
                bild.rechteck(ex - 1, oben + 3 + (0 if 0 <= u < FLUG else 1), 2, 2, (20, 10, 40))
    if f < PLATZT:
        if offen or f < PLATZT:
            if offen:                                   # der Deckel klappt kurz hoch
                bild.rechteck(KX - 10, OBEN - 1, 21, 1, (54, 16, 50))
            hoch = 3 if offen else 1
            if not (offen and 0 <= u < FLUG and u > FLUG - 3):
                kistendeckel(bild, KX + dx, OBEN - hoch + 1 - hop, 20, ROT, GOLD, schleife=not offen)
    links = runde_ < 2 and f >= wirft + WEG
    froh = f >= FREUT
    maus(bild, mx, 13 - (huepft(f, 2, 9) if froh else (f // 3) % 2 if laeuft else 0), f, links=links, schal=(255, 200, 60))
    if runde_ < 2 and RAUS + 17 <= u < WEG - 1:
        frage(bild, 14, 2, GOLD)
    # der Hund springt heraus
    if f >= PLATZT:
        v = f - PLATZT
        hx = KX - 6 * min(1, v / 14)
        hund(bild, hx, 13 - (round(3 * (1 - abs(v / 7 - 1))) if v < 14 else huepft(f, 2, 9)), f, links=True, froh=(f // 18) % 3 == 0)
        knochen(bild, hx - 9, 9 - (round(3 * (1 - abs(v / 7 - 1))) if v < 14 else huepft(f, 2, 9)))
        puffchen(bild, KX, 12, v + 3, (250, 250, 255), 22, 14)
        splitter(bild, f, PLATZT, KX, 8, GOLD, 12, 14)
        if v > 16:
            herzchen(bild, 24, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 222)
