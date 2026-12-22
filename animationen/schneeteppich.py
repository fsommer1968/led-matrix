"""Der Wichtel rollt den Winter wie einen weißen Teppich über die grüne Wiese aus und merkt nicht, dass der braune Hase darunter gerät, eine Beule wandert hin und her, er springt darauf, und sie rutscht weiter. Da hebt er die Ecke hoch, und heraus kommt der Hase und ist nun ganz weiß."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _figurinen import WICHTEL, WICHTELF, bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schneeteppich"
TITEL = "Der Winter wird ausgerollt"
MODELL = "Opus 5.6"

HIMMEL = (96, 170, 236)
WIESE, WIESE_D, ERDE = (70, 180, 70), (40, 130, 60), (120, 80, 60)
WEISS_, WEISS_D = (245, 249, 255), (170, 190, 236)
HASE = [".b...b..", ".bp..bp.", ".bb..bb.", ".bbbbbb.", ".bkbbkb.", ".bbppbb.", "bbbbbbb.", ".bbbbbbs", ".bb..bb."]
BRAUN_ = {"b": (196, 116, 66), "p": (255, 160, 170), "k": (24, 14, 34), "s": (255, 250, 240)}
WEISSF = {"b": (250, 252, 255), "p": (255, 150, 180), "k": (24, 14, 34), "s": (255, 255, 255)}
HX = 40                                                 # hier sitzt der Hase zuerst
ROLLT, WEG, FERTIG, SIEHT, SPRUNG1, SPRUNG2, SPRUNG3, HEBT, RAUS, ENDE = 14, 48, 92, 100, 112, 134, 156, 180, 194, 254
BEULEN = ((0, 40), (SPRUNG1, 40), (SPRUNG1 + 8, 22), (SPRUNG2, 22), (SPRUNG2 + 8, 48), (SPRUNG3, 48), (SPRUNG3 + 8, 32), (HEBT + 4, 32), (RAUS, 50))


def rolle(f):
    """Mitte und Halbmesser der Rolle."""
    p = (f - ROLLT) / (FERTIG - ROLLT)
    p = min(1, max(0, p))
    return -1 + 70 * p, 4.6 - 2.2 * p


def beule(f):
    if f < FERTIG - 30:
        return None
    for (t0, a), (t1, b) in zip(BEULEN, BEULEN[1:]):
        if t0 <= f < t1:
            return a + (b - a) * weich(f, t0, t1)
    return BEULEN[-1][1]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, WIESE)
        b.rechteck(0, 14, 64, 1, WIESE_D)
        b.rechteck(0, 15, 64, 1, ERDE)
        for x, c in ((8, (255, 230, 90)), (19, (255, 120, 170)), (29, (255, 255, 255)), (54, (255, 230, 90)), (61, (255, 120, 170))):
            b.setze(x, 12, WIESE)                       # Blumen
            b.setze(x, 11, c)
            b.setze(x - 1, 11, c)
            b.setze(x, 10, c)


def hase(b, x, y, f, farben, froh=False, angst=False, zeilen=9):
    z = list(HASE)
    if froh and (f // 9) % 2 or zu(f, 46, 10):
        z[4] = ".bbbbbb."
    if angst:
        z[0], z[1], z[2] = "........", "........", "bb....bb"
    mal(b, x, y, z[:zeilen] if zeilen < 9 else z, farben)


def extra(bild, f, leer):
    rx, r = rolle(f)
    bx = beule(f)
    # der braune Hase sitzt ahnungslos in der Wiese
    if f < WEG + 6:
        hase(bild, HX, 13 - (huepft(f, 1, 9) if f < 26 else 0), f, BRAUN_, angst=f > WEG - 10)
        if f > WEG - 12:
            ausruf(bild, HX + 7, 3)
    # der ausgerollte Schnee
    kante = min(64, round(rx))
    if f >= ROLLT and kante > 0:
        for x, br in ((7, 2), (18, 2), (28, 2), (53, 2), (60, 2)):
            if x + br <= kante:                         # auch die Blumen liegen jetzt darunter
                bild.rechteck(x, 10, br, 2, HIMMEL)
        for x in range(0, kante):
            y = 12
            if bx is not None and abs(x - bx) < 6 and f < RAUS:
                y = 12 - round(4.4 * math.cos((x - bx) / 6 * math.pi / 2) ** 0.8)
                if any(t <= f < t + 4 for t in (SPRUNG1, SPRUNG2, SPRUNG3)):
                    y = min(12, y + 2)
            if f >= HEBT and x > 46 and f < RAUS + 16:  # die Ecke wird hochgehoben
                h = weich(f, HEBT, HEBT + 8) * (1 - weich(f, RAUS + 8, RAUS + 16))
                y = min(y, 12 - round((x - 46) * 0.42 * h))
                bild.setze(x, y, WEISS_)
                bild.setze(x, y + 1, WEISS_D)
                if h > 0.3:
                    continue
            bild.rechteck(x, y, 1, 14 - y, WEISS_)
            bild.setze(x, 14, WEISS_D)
            if y < 11 and x < bx:
                bild.setze(x, y + 1, WEISS_)
    if ROLLT - 14 <= f and rx < 68:                     # die Rolle
        cy = 13 - r
        scheibe(bild, round(rx) if f >= ROLLT else -1, round(cy), r, WEISS_)
        w = -(f - ROLLT) * 0.35
        for q in range(12):                             # die Spirale darin
            rr = r * (0.2 + 0.065 * q)
            bild.setze((round(rx) if f >= ROLLT else -1) + rr * math.cos(w + q * 0.75), round(cy) + rr * math.sin(w + q * 0.75), WEISS_D)
    # der Wichtel
    z = list(WICHTEL)
    if zu(f, 52, 12) or f > RAUS + 24 and (f // 9) % 2:
        z[3] = ".hhhh."
    if f < FERTIG:
        x = rx - r - 4
        z[6], z[7] = "ggwwgg", ".ggggh"
        if f >= ROLLT and (f // 4) % 2:
            z[-1] = "d..d.."
        mal(bild, x, 11 if f >= ROLLT else 12, z, WICHTELF)
    elif f < SPRUNG1:
        x = 53 + 3 * weich(f, FERTIG, FERTIG + 8)
        mal(bild, x, 11, z, WICHTELF, links=True)
        if f >= SIEHT - 2:
            frage(bild, 48, 0)
    elif f < HEBT - 4:
        # drei Sprünge auf die Beule, jedes Mal rutscht sie davon
        orte = (56, 40, 22, 48)
        for k, t in enumerate((SPRUNG1, SPRUNG2, SPRUNG3)):
            nah = orte[k]
            if t - 12 <= f < t:
                xx, yy = bogen((f - t + 12) / 12, nah, 11, orte[k + 1], 9, 4)
                mal(bild, xx, yy, z, WICHTELF, links=orte[k + 1] < nah)
                break
            if t <= f < t + 10:
                mal(bild, orte[k + 1], 11, z, WICHTELF, links=orte[k + 1] < nah)
                break
        else:
            k = sum(f >= t for t in (SPRUNG1, SPRUNG2, SPRUNG3))
            z[5], z[6] = "gwwwwg", "hggggh"
            mal(bild, orte[k], 11, z, WICHTELF, links=beule(f) < orte[k])
            ausruf(bild, orte[k] + (6 if orte[k] < 50 else -6), 0)
    elif f < RAUS + 10:                                 # er hebt die Ecke hoch
        x = 48 + 11 * weich(f, HEBT - 4, HEBT)
        z[4], z[5], z[6] = ".hhhh.", "hwwwwh", "gggggg"
        mal(bild, min(60, x), 13, z, WICHTELF, links=True)
    else:
        froh = f > RAUS + 24
        mal(bild, 58, 11 - (huepft(f, 2, 8) if froh else 0), z, WICHTELF, links=True)
    # heraus kommt der Hase und ist ganz weiß
    if f >= RAUS - 4:
        p = weich(f, RAUS - 4, RAUS + 10)
        x, y = bogen(p, 50, 13, 34, 11, 4) if p < 1 else (34, 11)
        froh = f > RAUS + 20
        hase(bild, x, y - (huepft(f + 4, 2, 9) if froh else 0), f, WEISSF, froh=froh)
        if RAUS + 10 <= f < RAUS + 24:
            ausruf(bild, 48, 0)
        if f > RAUS + 28:
            herz(bild, 46, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
