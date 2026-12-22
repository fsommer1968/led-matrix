"""Zwei Wichtel halten eine lange Zuckerstange, darunter tanzen erst der Hase und dann der geduckte Kater hindurch, und jedes Mal rutscht die Stange tiefer. Der Bär schaut nur noch ratlos, da knabbert die Maus einfach ein Stück aus der Mitte heraus und spaziert aufrecht hindurch."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import HASE, HASEF, wichtel
from _form import mal, strich
from _gestalten import baer
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "zuckerlimbo"
TITEL = "Der Zuckerlimbo"
MODELL = "Opus 5.6"

WAND = (40, 30, 104)
ROT, WEISS_ = (240, 35, 60), (255, 255, 255)
HASE_D = ["ww..ww", "pwwwwp", ".kwwk.", "wwppww", "wwwwww"]
KATER = ["a.....a", "aa...aa", "aaaaaaa", "akaaaka", "aacncaa", ".aaaaa.", ".accca.", ".accca.", ".aa.aa."]
KATER_D = ["aa...aa", "akaaaka", "aacncaa", "aaaaaaa"]
KF = {"a": (255, 120, 20), "k": (20, 15, 40), "c": (255, 230, 200), "n": (255, 110, 140)}
MAUS = ["pp...pp", "pbbbbbp", ".kbbbk.", ".bbnbb.", ".bbbbb.", "..b.b.."]
MF = {"p": (255, 130, 165), "b": (190, 194, 216), "k": (15, 12, 30), "n": (255, 110, 150), "w": WEISS_}
HINTEN, VORN = 13, 15                                   # Fußzeilen vor und hinter der Stange
TIEF1, TIEF2, KNABBERT, DURCH, ENDE = 70, 134, 198, 224, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 90, 50), dunkel=(110, 62, 34))


def hoehe(f):
    return round(5 + 3 * weich(f, TIEF1, TIEF1 + 10) + 3 * weich(f, TIEF2, TIEF2 + 10))


def stange(bild, f):
    y = hoehe(f)
    luecke = min(4, (f - KNABBERT) // 6 + 0.5) if f >= KNABBERT else -1
    for x in range(17, 47):
        if abs(x - 31.5) <= luecke:
            continue
        for k in range(2):
            bild.setze(x, y + k, ROT if (x + k) % 6 < 3 else WEISS_)
    for x, hx in ((14, 17), (49, 46)):                  # die Arme der Wichtel
        s = 1 if hx > x else -1
        strich(bild, [(x + 2 * s, 11), (hx, y + 1)], (60, 190, 95))
        bild.setze(hx, y + 1, (245, 200, 165))
        bild.setze(hx, y, (245, 200, 165))


def taenzer(bild, f, vorn):
    """Hase und Kater: kommen hinter die Stange, ducken sich, stehen vorne wieder auf."""
    for wer, (t, start, platz) in enumerate(((4, -5, 58), (68, 69, 5))):
        u = f - t
        if u < 0:
            continue
        if (u >= 44) != vorn:
            continue
        lang, kurz, farben = ((HASE, HASE_D, HASEF), (KATER, KATER_D, KF))[wer]
        if u < 24:                                      # kommt gelaufen
            x, y, z = start + (31.5 - start) * u / 24, HINTEN - (u // 3) % 2, lang
        elif u < 34:                                    # schaut die Stange an
            x, y, z = 31.5, HINTEN, lang
        elif u < 44:
            x, y, z = 31.5 + (1 if (u // 2) % 2 else 0), HINTEN, kurz
        elif u < 50:
            x, y, z = 31.5, VORN, kurz
        elif u < 58:
            x, y, z = 31.5, VORN - huepft(u - 50, 2, 8), lang
        else:                                           # hüpft an seinen Platz
            p = min(1, (u - 58) / 16)
            x = 31.5 + (platz - 31.5) * p
            y = VORN - ((u // 3) % 2 if p < 1 else 0)
            if p >= 1 and f >= DURCH + 4:
                y -= huepft(f + 5 * wer, 2, 7)
            z = lang
        z = list(z)
        if zu(f, 50, 9 + 20 * wer) or u >= 74 and f >= DURCH + 4:
            z = [r.replace("k", "p" if wer == 0 else "c") for r in z]
        mal(bild, x, y, z, farben)


def extra(bild, f, leer):
    if f >= 136:                                        # der Bär passt nicht mehr hindurch
        p = min(1, (f - 136) / 22)
        x = 31.5 + 40 * (1 - p) + 9 * weich(f, 180, 192)   # macht der Maus Platz
        y = HINTEN - ((f // 4) % 2 if p < 1 or 180 <= f < 192 else 0)
        if 164 <= f < 170 or 174 <= f < 180:            # geht in die Knie und passt doch nicht hindurch
            y += 1
        baer(bild, x, y, f, froh=f >= DURCH + 4)
    taenzer(bild, f, False)
    if 184 <= f < DURCH:                                # die Maus steht hinter der Stange
        p = min(1, (f - 184) / 12)
        z = list(MAUS)
        if f >= KNABBERT and (f // 3) % 2:
            z[3] = ".bkkkb."
        mal(bild, 31.5 - 24 * (1 - p), HINTEN - ((f // 3) % 2 if p < 1 else 0), z, MF)
    wichtel(bild, 14, 13, f, froh=f >= DURCH)
    wichtel(bild, 49, 13, f, links=True, froh=f >= DURCH, versatz=20)
    stange(bild, f)
    if KNABBERT <= f < DURCH:                           # Krümel
        for k in range(4):
            q = ((f + 4 * k) % 12) / 12
            bild.setze(31.5 + (k - 1.5) * (2 + 2 * q), 11 - 3 * q + 6 * q * q, ROT if k % 2 else WEISS_)
    taenzer(bild, f, True)
    if f >= DURCH:
        u = f - DURCH
        y = HINTEN + round(2 * min(1, u / 6)) - (huepft(u, 3, 8) if u > 8 else 0)
        z = list(MAUS)
        if u > 8:
            z[2] = ".bbbbb."
            z[3] = ".kbnbk."
            z[4] = "bbbbbbb"
        mal(bild, 31.5, y, z, MF)


bilder = gerafft(szene("kammer", [], [eff("frage", 162, 18, 42, 0), eff("herz", DURCH + 8, 22, 24, 3), eff("herz", DURCH + 14, 16, 29, 1)], ende=ENDE, hinten=hinten, extra=extra), 230)
