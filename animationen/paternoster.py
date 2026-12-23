"""In der Weihnachtswerkstatt fährt der Aufzug im Kreis, links hinauf und rechts herunter. Die Maus fährt hinauf und kommt mit Zipfelmütze herunter, die kahle Tanne kommt geschmückt herunter, und zuletzt fährt ein alter Mann im Schlafanzug hinauf, und herunter kommt der Weihnachtsmann."""
from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _requisiten import SANTAF, santa
from _spielkiste import baeumchen
from _stell import zimmer
from _truhe import Ausschnitt

NAME = "paternoster"
TITEL = "Links hinauf, rechts herunter"
MODELL = "Opus 5.6"

WAND = (52, 44, 110)
AUF, AB = 19, 32                                        # Mitte der Schächte
HOLZ, KABINE, BODEN = (232, 146, 74), (26, 20, 62), (255, 214, 120)
PYJAMA = ["........", "........", "...ww...", "..hhhhh.", ".whkhkh.", ".hhhhnn.", ".wwwwww.", "bbwwwwb.", "bsbwwsbh", "bsbsbsb.", ".sbsbsb.", ".hh..hh."]
PF = {**SANTAF, "b": (110, 160, 255), "s": (235, 242, 255)}
FAHRT = ((24, 42), (56, 74), (90, 108), (122, 140), (152, 170))     # jeweils ein Stockwerk
KAPPE = (240, 45, 60)
FROH, ENDE = 194, 254


def hoehe(f):
    """Zeilen, die der Aufzug bis Bild f gefahren ist."""
    return round(sum(16 * weich(f, a, e) for a, e in FAHRT))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b, s in ((bild, hoehe(f)), (leer, 0)):
        for x in (AUF, AB):
            b.rechteck(x - 5, 0, 11, 15, KABINE)
            for k in range(-1, 3):                      # Kabinenböden wandern
                y = 14 + 16 * k + (-(s % 16) if x == AUF else s % 16)
                if 0 <= y < 15:
                    b.rechteck(x - 5, y, 11, 1, BODEN)
        for x in (AUF - 6, AUF + 6, AUF + 7, AB + 6):
            b.rechteck(x, 0, 1, 14, HOLZ)
        b.rechteck(0, 15, 64, 1, (70, 32, 6))


def reise(f, t, ein, aus, stand):
    """Weg eines Fahrgasts, der bei Fahrt ein einsteigt und nach Fahrt aus herunterkommt; liefert (x, y, wo, geht?)."""
    s = hoehe(f)
    if f < t:
        return -8, 13, "weg", False
    ab = FAHRT[ein][0] - 3
    if f < ab:
        p = min(1, (f - t) / (ab - t))
        return -6 + (AUF + 6) * p, 13, "links", p < 1
    s0, s1 = 16 * ein, 16 * (aus + 1)
    if s <= s0 + 16 and f < FAHRT[ein][1]:
        return AUF, 13 - (s - s0), "auf", False
    if f < FAHRT[aus][0]:
        return 0, 0, "weg", False
    raus = FAHRT[aus][1] + 3
    if f < raus:
        return AB, 13 - (s1 - s), "ab", False
    p = min(1, (f - raus) / 18)
    return AB + (stand - AB) * p, 13, "rechts", p < 1


def ziel(bild, wo):
    return Ausschnitt(bild, AUF - 5, 0, AUF + 5, 13) if wo == "auf" else Ausschnitt(bild, AB - 5, 0, AB + 5, 13) if wo == "ab" else bild


def extra(bild, f, leer):
    froh = f >= FROH
    # die Maus fährt hinauf und kommt mit Mütze herunter
    x, y, wo, geht = reise(f, 9, 0, 1, 61)
    if wo != "weg":
        y -= 1 if geht and (f // 3) % 2 else huepft(f, 1, 9) if froh else 0
        b = ziel(bild, wo)
        maus(b, x, y, f, zu_=froh and (f // 9) % 2)
        if wo in ("ab", "rechts"):
            mal(b, x, y - 4, ["w.....", ".rrr..", ".www.."], {"w": (255, 255, 255), "r": KAPPE})
    # die Tanne kommt geschmückt herunter
    x, y, wo, geht = reise(f, 38, 1, 2, 52)
    if wo != "weg":
        y -= huepft(f, 2, 6) if geht else huepft(f + 4, 1, 9) if froh else 0
        baeumchen(ziel(bild, wo), x, y, f, licht=wo in ("ab", "rechts"), augen=True, froh=froh)
    # der alte Mann im Schlafanzug kommt als Weihnachtsmann herunter
    x, y, wo, geht = reise(f, 96, 3, 4, 43)
    if wo in ("links", "auf"):
        santa(ziel(bild, wo), x, y, f, geht=geht, zeilen=PYJAMA, farben=PF)
    elif wo != "weg":
        santa(ziel(bild, wo), x, y - (huepft(f + 7, 1, 9) if froh else 0), f, geht=geht, froh=froh)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
