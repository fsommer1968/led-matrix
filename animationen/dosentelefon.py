"""Das Kind spricht seinen Wunsch in eine Dose, das kleine Bild einer Eisenbahn wandert an der langen Schnur entlang bis zum Weihnachtsmann. Der horcht und nickt, und an derselben Schnur kommt ein Päckchen zurückgerutscht."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import kind, paket
from _form import mal
from _raffen import gerafft
from _stell import stell

NAME = "dosentelefon"
TITEL = "Das Dosentelefon"
MODELL = "Opus 5.6"

NACHT = (16, 26, 98)
DOSE, DOSE_D, SCHNUR = (225, 232, 250), (140, 150, 200), (230, 215, 170)
ZUG = [".....k.", "rrr..k.", "rwrgggg", "rrrgggg", ".o..o.o"]
ZF = {"r": (255, 60, 70), "k": (190, 200, 240), "w": (255, 230, 90), "g": (70, 220, 110), "o": (255, 255, 255)}
KX, WX = 5, 58
A, B = (12, 9), (50, 8)                                 # Dose des Kindes, Dose des Weihnachtsmanns
SPRICHT, WANDERT, DORT, NICKT, HOLT, RUTSCHT, DA, AUF, FAHRT, ENDE = 20, 30, 92, 98, 124, 136, 176, 186, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((20, 2), (41, 1)):
            b.setze(x, y, (170, 180, 235))


def schnur(q, last=0.0, lq=0.5):
    """Ort auf der Schnur (q von 0 bis 1), hängt in der Mitte und unter der Last durch."""
    x = A[0] + (B[0] - A[0]) * q
    y = A[1] + (B[1] - A[1]) * q + 2.2 * 4 * q * (1 - q) * 0.5
    if last:
        y += last * max(0, 1 - abs(q - lq) * 3.2)
    return x, y


def dose(bild, x, y, links):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, DOSE)
    bild.rechteck(x + (1 if links else -1), y - 1, 1, 3, DOSE_D)


def extra(bild, f, leer):
    # Berge als Trennung: weit ist der Weg
    for cx, h in ((31, 4),):
        for k in range(h):
            bild.rechteck(cx - k * 4, 14 - h + k, 8 * k + 1, 1, (54, 70, 160) if k else (225, 232, 250))
    last, lq = 0, 0.5
    if RUTSCHT <= f < DA:
        lq = 1 - weich(f, RUTSCHT, DA - 2)
        last = 1.2
    haengt = f < AUF
    if haengt:
        for k in range(0, 77):
            q = k / 76
            x, y = schnur(q, last, lq)
            bild.setze(x, y, SCHNUR)
    # der Weihnachtsmann mit der Dose am Ohr
    nickt = NICKT <= f < HOLT and (f // 6) % 2
    jubelt = f >= DA + 6
    stell(bild, "weihnachtsmann", WX, 13 + (1 if nickt else 0), "jubelt" if jubelt else "steht", k=(f // 8) % 2 if jubelt else 0, links=True)
    if nickt:
        bild.rechteck(WX - 5, 14, 10, 1, (225, 232, 250))
    if not jubelt:
        dose(bild, B[0] + 2, B[1], True)
    # das Kind spricht hinein
    spricht = SPRICHT <= f < WANDERT + 6
    froh = f >= DA
    kind(bild, KX, 13 - (huepft(f, 2, 7) if froh and f < AUF or f > FAHRT + 30 else 0), f, froh=f >= AUF)
    if spricht and (f // 4) % 2:
        bild.rechteck(KX, 10, 2, 1, (190, 50, 70))
    if f < DA:
        dose(bild, A[0] - 2, A[1], False)
    if spricht:                                         # Schallwellen an der Dose
        for k in range(2):
            bild.setze(A[0] + 2 + 2 * k, A[1] - 3 - k + (f // 4) % 2, (255, 240, 150))
    # der Wunsch wandert als Bild an der Schnur entlang
    if WANDERT <= f < NICKT + 18:
        q = weich(f, WANDERT, DORT)
        x, y = schnur(min(1, q))
        gross = min(1, (f - WANDERT) / 6)
        if f < DORT:
            z = ZUG if gross >= 1 else [r[:4] for r in ZUG[1:]]
            zx = A[0] + 3 + (B[0] - 4 - A[0] - 3) * q
            mal(bild, zx, y - 2 - (f // 5) % 2, z, ZF)
        else:                                           # er hört es: das Bild steht über der Dose
            mal(bild, WX - 13, 5 - (f // 6) % 2, ZUG, ZF)
    # er hängt ein Päckchen an die Schnur
    if HOLT <= f < DA:
        if f < RUTSCHT:
            p = weich(f, HOLT, RUTSCHT)
            x, y = B[0] - 3 * p, 4 + 5 * p
            paket(bild, x, y + 3, 7, 5, (255, 80, 190), (255, 235, 110))
        else:
            x, y = schnur(lq, last, lq)
            x = max(A[0] + 4, min(B[0] - 3, x))
            bild.rechteck(round(x) - 1, round(y) - 1, 3, 2, (255, 235, 110))
            paket(bild, x, min(13, y + 6), 7, 5, (255, 80, 190), (255, 235, 110))
    elif DA <= f < AUF:
        p = weich(f, DA, DA + 6)
        paket(bild, A[0] + 4, 12.6 + p * 0.4, 7, 5, (255, 80, 190), (255, 235, 110))
    elif f >= AUF:                                      # es springt auf: die Eisenbahn fährt im Schnee
        u = f - AUF
        if u < 10:
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(A[0] + 4 + (2 + u * 0.6) * math.cos(w), 9 + (2 + u * 0.6) * math.sin(w), ((255, 80, 190), (255, 235, 110))[k % 2])
        weit = 26 * abs(math.sin(max(0, f - FAHRT) * math.pi / 58)) if f > FAHRT else 0
        links = f > FAHRT and ((f - FAHRT) // 29) % 2 == 1
        mal(bild, A[0] + 5 + weit, 13, ZUG, ZF, links=links)
        for k in range(2):                              # Dampf
            v = (f + 7 * k) % 14
            bild.setze(A[0] + 5 + weit + (-2 if links else 2), 7 - v // 4, (200, 210, 245))


bilder = gerafft(szene("kammer", [], [eff("herz", AUF + 8, 24, 8, 3), eff("herz", FAHRT + 26, 24, 48, 3)], ende=ENDE, hinten=hinten, extra=extra), 216)
