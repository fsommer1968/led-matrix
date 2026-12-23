"""Der kleine Bär will mit seinem Päckchen über das kalte Wasser und hat nur drei Bretter. Immer wenn er am Ende steht, taucht der Otter mit dem hintersten Brett unter ihm hindurch und legt es vorn wieder an, bis er drüben ist, da überreicht er ihm das Päckchen, denn es war für den Otter."""
from szene import szene
from _beiwerk import frage, herz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _sammelkiste import OTTER, OTTERF
from _sammelsurium import baerchen

NAME = "holzweg"
TITEL = "Der Holzweg"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WELLE, SCHNEE, UFER = (74, 146, 230), (16, 70, 176), (130, 200, 255), (246, 250, 255), (150, 172, 224)
BRETT, BRETT_D = (240, 176, 104), (170, 104, 64)
X0, BREIT, RECHTS = 11, 8, 51                           # linkes Ufer bis X0, Bretter je 8 Spalten, rechtes Ufer ab RECHTS
LOS, WARTET, HOLT1, DA1, LAUF2, HOLT2, DA2, LAUF3, DRUEBEN, KLETTERT, GIBT, HAT, ENDE = 10, 40, 52, 86, 90, 108, 142, 146, 172, 182, 198, 212, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 7, WASSER)
        for x0, breit in ((0, X0), (RECHTS, 64 - RECHTS)):
            b.rechteck(x0, 9, breit, 7, UFER)
            b.rechteck(x0, 9, breit, 1, SCHNEE)
    for x in range(X0, RECHTS):
        if (x + f // 6) % 13 < 3:
            bild.setze(x, 12 if (x + f // 6) // 13 % 2 else 14, (50, 116, 220))


def brett(b, x, y):
    b.rechteck(round(x), round(y), BREIT - 1, 1, BRETT)
    b.rechteck(round(x), round(y) + 1, BREIT - 1, 1, BRETT_D)


def paket(b, x, y):
    """Päckchen 4×4 mit Band und Schleife; unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x, y - 3, 4, 4, (240, 60, 90))
    b.rechteck(x + 1, y - 3, 1, 4, (255, 226, 110))
    b.rechteck(x, y - 2, 4, 1, (255, 226, 110))
    b.setze(x, y - 4, (255, 226, 110))
    b.setze(x + 2, y - 4, (255, 226, 110))


def ort(k):
    return X0 + BREIT * k


def otter(b, x, y, f, links=False, schwimmt=True, froh=False):
    z = list(OTTER)
    if schwimmt and (f // 4) % 2:
        z[3], z[4] = "d.aaaaaaaaaaccc..", "dd.cccccccc......"
    if f % 48 < 3 or froh and (f // 9) % 2:
        z[1] = z[1].replace("k", "a")
    mal(b, x + 0.5, y, z, OTTERF, links)


def extra(bild, f, leer):
    # welches Brett liegt wo? der Otter trägt eins unter dem Bären hindurch nach vorn
    orte = {0: ort(0), 1: ort(1), 2: ort(2)}
    traegt = None
    for k, t0, t1 in ((0, HOLT1, DA1), (1, HOLT2, DA2)):
        if f >= t1:
            orte[k] = ort(k + 3)
        elif f >= t0:
            traegt = (k, weich(f, t0 + 6, t1 - 4))
    for k, x in orte.items():
        if traegt and traegt[0] == k:
            continue
        brett(bild, x, 9)
    # der Otter
    if f < KLETTERT:
        ox = links = None
        if traegt:
            k, p = traegt
            bx0 = ort(k) + 24 * p                       # das Brett liegt auf seinem Rücken
            ox, links = min(42, max(20, bx0 + 3)), False
            tief = min(1, 6 * p, 6 * (1 - p))
            otter(bild, ox, 15, f)
            brett(bild, bx0, 9 + 2 * (tief > 0.5))
        else:
            if f < HOLT1:
                q = weich(f, WARTET - 26, HOLT1 - 2)
                ox, links = 42 - 22 * q, q < 1
            elif DA1 <= f < HOLT2:
                q = weich(f, DA1 + 2, HOLT2 - 2)
                ox, links = ort(3) + 3 - 16 * q, q < 1      # zurück zum nächsten Brett
            else:
                ox, links = 42 - 6 * weich(f, DA2 + 2, KLETTERT), True
            otter(bild, ox, 15, f, links=links)
        for j in range(2):                              # Luftblasen
            u = (f + 9 * j) % 18
            bild.setze(ox + (-7 if not links else 7), 12 - u // 9, WELLE) if not traegt else None
    else:                                               # er klettert auf die Bretter
        q = weich(f, KLETTERT, KLETTERT + 10)
        otter(bild, 36, 15 - 7 * q - (huepft(f, 2, 8) if f >= HAT + 6 else 0), f, schwimmt=False, froh=f >= HAT + 6)
    # der kleine Bär mit dem Päckchen
    bx = 8 + 23 * weich(f, LOS, WARTET) + 8 * weich(f, LAUF2, HOLT2 - 2) + 20 * weich(f, LAUF3, DRUEBEN)
    geht = LOS <= f < WARTET or LAUF2 <= f < HOLT2 - 2 or LAUF3 <= f < DRUEBEN
    froh = f >= HAT + 6
    baerchen(bild, bx, 8 - (huepft(f + 5, 1, 8) if froh else 0), f, geht=geht, froh=froh)
    if f < GIBT:
        paket(bild, bx - 8, 8)                          # das Päckchen zieht er hinter sich her
    else:
        x, y = bogen((f - GIBT) / (HAT - GIBT), bx - 8, 8, 47, 8, 0.8)
        paket(bild, x, y)
    if WARTET + 2 <= f < HOLT1 + 14:
        frage(bild, 42, 1)
    if HAT + 4 <= f:
        herz(bild, 25, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
