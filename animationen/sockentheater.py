"""Hinter der großen Kiste tauchen eine rote und eine grüne Socke mit Knopfaugen auf, sie streiten sich und geben sich dann einen Kuss, und der Hund schaut gebannt zu. Am Ende kommen zwei Mäuse zum Vorschein, die darin gesteckt haben, und verbeugen sich."""
from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _stell import stell, zimmer

NAME = "sockentheater"
TITEL = "Das Sockentheater"
MODELL = "Opus 5.6"

WAND = (36, 24, 86)
ZU = ["..sssshh.", ".sskkshhh", "ossksshhh", "oosssshh.", ".sssss...", ".hhhhh...", ".sssss...", ".hhhhh...", ".wwwww..."]
AUF = ["..sssshhh", ".sskkshhh", "ossksshh.", "oosmmm...", ".ssshhhh.", ".hhhhh...", ".sssss...", ".hhhhh...", ".wwwww..."]
ROT = {"s": (240, 50, 65), "d": (170, 20, 45), "k": (255, 255, 255), "m": (90, 10, 40), "w": (255, 250, 240), "h": (255, 200, 60), "o": (255, 200, 60)}
GRUEN = {"s": (50, 190, 95), "d": (25, 125, 70), "k": (255, 255, 255), "m": (10, 70, 50), "w": (255, 250, 240), "h": (225, 250, 140), "o": (225, 250, 140)}
KX0, KB, KY = 8, 38, 9                                  # die Kiste
AUF_T, STREIT, STILL, KUSS, WEG, MAEUSE, ENDE = 12, 66, 100, 126, 160, 174, 244


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kiste(bild):
    bild.rechteck(KX0, KY, KB, 6, (196, 120, 50))
    bild.rechteck(KX0 - 1, KY - 1, KB + 2, 1, (240, 170, 80))
    bild.rechteck(KX0, KY + 3, KB, 1, (140, 78, 30))
    bild.rechteck(KX0, 15, KB, 1, (70, 32, 6))
    for x in (KX0 + 6, KX0 + 18, KX0 + 30):             # Sterne darauf
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, KY + 3 + dy, (255, 225, 90))


def spricht(f, wer):
    """Klappt die Socke gerade den Mund auf?"""
    if STREIT <= f < STILL:
        return (f // 3 + wer) % 2 == 0
    if AUF_T + 22 <= f < STREIT:
        return ((f - AUF_T - 22) // 15) % 2 == wer and (f // 4) % 2 == 0
    if STILL + 8 <= f < KUSS - 4 and wer == 1:
        return (f // 5) % 2 == 0
    return False


def extra(bild, f, leer):
    # die beiden Socken
    for wer, (x0, farben) in enumerate(((18, ROT), (36, GRUEN))):
        s = 1 if wer == 0 else -1
        hoch = weich(f, AUF_T + 8 * wer, AUF_T + 12 + 8 * wer) - weich(f, WEG, WEG + 10)
        if hoch <= 0:
            continue
        x, y = x0, 8 + 9 * (1 - hoch)
        if spricht(f, wer):
            y -= 0 if STREIT <= f else 0
        if STREIT <= f < STILL:                         # sie gehen aufeinander los
            x += s * (2 + (2 if (f // 6 + wer) % 2 else 0))
            y += (f // 3) % 2
        elif STILL <= f < KUSS:                         # beleidigt und geknickt
            x -= s * 2 * weich(f, STILL, STILL + 6)
            y += 2 * weich(f, STILL, STILL + 8) * (1 - weich(f, KUSS - 10, KUSS))
        elif KUSS <= f < WEG:
            x += s * 4 * weich(f, KUSS, KUSS + 8)
        weg_ = STILL <= f < KUSS - 12                   # drehen sich voneinander weg
        mal(bild, x, y, AUF if spricht(f, wer) else ZU, farben, (wer == 1) != weg_)
    if STREIT <= f < STILL and (f // 4) % 2:            # Funken des Streits
        for dx, dy in ((0, 1), (-1, 3), (1, 4), (0, 6)):
            bild.setze(27 + dx, dy, (255, 225, 90))
    if f >= MAEUSE:                                     # die Mäuse selbst, jede mit ihrer Socke auf der Pfote
        hoch = weich(f, MAEUSE, MAEUSE + 12)
        for wer, (x, farben) in enumerate(((20, ROT), (34, GRUEN))):
            s = -1 if wer == 0 else 1
            ab = 2 if f > MAEUSE + 18 and (f - MAEUSE - 18) % 26 < 10 else 0
            y = 7 + 7 * (1 - hoch) + ab
            mal(bild, x + s * 7, y + 1, ZU, farben, wer == 1)
            maus(bild, x, y, f, wer == 1, versatz=9 * wer)
    kiste(bild)
    # das Publikum
    hopst = 0
    if KUSS + 8 <= f < WEG or f > MAEUSE + 14:
        hopst = huepft(f, 2, 9)
    elif STREIT <= f < STILL:
        hopst = (f // 5) % 2
    stell(bild, "welpe", 57, 13 - hopst, "hechelt" if f > KUSS else "sitzt", (f // 5) % 2, True)


bilder = szene("kammer", [], [eff("ausruf", AUF_T + 6, 14, 51, 2), eff("herz", KUSS + 9, 24, 27, 4), eff("herz", MAEUSE + 20, 24, 50, 5)], ende=ENDE, hinten=hinten, extra=extra)
