"""Maus, Kater und Bär sind blau vor Kälte, da geht die rote Wärmflasche von einem zum anderen und drückt jeden, bis er wieder warm ist. Doch jedes Mal wird sie selbst ein Stück blauer, und am Ende steht sie zitternd da, und nun drücken sich alle drei an sie, bis sie wieder glüht."""
from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import huepft, weich
from _form import mal
from _gestalten import MAUS, MF
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import mischen, zimmer, zu
from _truhe import SITZT

NAME = "waermflasche"
TITEL = "Die Wärmflasche"
MODELL = "Opus 5.6"

WAND = (62, 58, 150)
FLASCHE = ["..www..", "..rrr..", ".rrrrr.", "rrkrkrr", "rrrrrrr", "rkrrrkr", "rhkkkrr", "rhrrrrr", ".rrrrr.", ".d...d."]
WARM, KALT, EIS = (255, 56, 70), (96, 150, 255), (110, 160, 255)
M_X, K_X, B_X = 8, 30, 55
ZU_M, AN_M, ZU_K, AN_K, ZU_B, AN_B, LEER, HIN, DA, GLUEHT, ENDE = 10, 26, 52, 62, 90, 106, 136, 162, 178, 208, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (176, 116, 84), (104, 66, 70))


def kalt(farben, p):
    """Farben zur Kälte hin mischen, p = 1 heißt ganz verfroren (vier Stufen)."""
    p = round(p * 4) / 4 * 0.72
    return {k: c if k == "k" else mischen(c, EIS, p) for k, c in farben.items()}


def flasche(b, x, y, f, waerme, froh, traurig):
    z = list(FLASCHE)
    if zu(f, 46, 20) or froh and (f // 11) % 2:
        z[3] = "rrrrrrr"
    if traurig:
        z[5], z[6] = "rrrkrrr", "rhkrkrr"
    p = round(waerme * 6) / 6
    r = mischen(KALT, WARM, p)
    mal(b, x + 0.5, y, z, {"r": r, "w": (255, 255, 255), "h": mischen(r, (255, 255, 255), 0.5), "k": (40, 14, 50), "d": mischen(r, (30, 20, 60), 0.4)})


def extra(bild, f, leer):
    m = 1 - weich(f, AN_M, AN_M + 20)
    k = 1 - weich(f, AN_K, AN_K + 20)
    b = 1 - weich(f, AN_B, AN_B + 20)
    waerme = 1 - 0.33 * weich(f, AN_M, AN_M + 20) - 0.33 * weich(f, AN_K, AN_K + 20) - 0.34 * weich(f, AN_B, AN_B + 20)
    if f >= DA:
        waerme = weich(f, DA, GLUEHT)
    zittern = (f // 2) % 2
    x = -8 + 22 * weich(f, ZU_M, AN_M) + 9 * weich(f, ZU_K, AN_K) + 22 * weich(f, ZU_B, AN_B)
    q = weich(f, HIN, DA)
    kx, mx = K_X + 7 * q, M_X + 21 * q
    laeuft = HIN <= f < DA
    unterwegs = ZU_B <= f < AN_B or ZU_M <= f < AN_M
    y = 13 - ((f // 4) % 2 if any(a <= f < e for a, e in ((ZU_M, AN_M), (ZU_K, AN_K), (ZU_B, AN_B))) else 0)
    friert = LEER - 8 <= f < DA + 8
    if f >= ZU_M and unterwegs:
        flasche(bild, x, y, f, waerme, False, False)
    # Maus, Kater, Bär
    z = list(MAUS)
    if zu(f, 44, 8) or m < 0.2 and (AN_M + 20 <= f < ZU_K + 30 or f > GLUEHT) and (f // 10) % 3:
        z[2] = ".bbbba"
    mal(bild, mx + (zittern if m > 0.3 else 0), 13 - ((f // 3) % 2 if laeuft else 0), z, kalt(MF, m))
    fb = kalt(KATERF, k)
    zk = zittern if k > 0.3 else 0
    ky = 13 - ((f // 3) % 2 if laeuft else 0)
    mal(bild, kx + 0.5 + zk, ky, SITZT, fb)
    kopf = list(KATER)
    if zu(f, 52, 14) or k < 0.2 and (AN_K + 20 <= f < ZU_B + 24 or f > GLUEHT) and (f // 10) % 3:
        kopf[3] = "ooooooo"
    mal(bild, kx + 0.5 + zk, ky - 4, kopf, fb)
    z = list(BAER)
    if zu(f, 50, 26) or b < 0.2 and (AN_B + 20 <= f < LEER + 6 or f > GLUEHT) and (f // 10) % 3:
        z[2] = "bbnbbbbnbb"
    mal(bild, B_X - (zittern if b > 0.3 else 0), 13, z, kalt(BAERF, b))
    if f >= ZU_M and not unterwegs:
        h = huepft(f, 1, 9) if f > GLUEHT + 8 else 0
        flasche(bild, x + (zittern if friert else 0), y - h, f, waerme, not friert, friert)
        for t in (AN_M, AN_K, AN_B):                    # Wärme steigt auf
            if t + 4 <= f < t + 24 or f > GLUEHT:
                u = (f // 5) % 2
                for dx in (-2, 1):
                    bild.setze(x + dx + u, 1, (255, 190, 120))
                    bild.setze(x + dx + 1 - u, 2, (255, 190, 120))
                break


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
