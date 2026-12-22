"""Der Hirte wirft seinem Hund das Stöckchen weit in die Nacht hinaus, und der Hund kommt zurück und bringt statt des Stöckchens einen leuchtenden Stern. Da wirft der Hirte ihn hoch hinauf, er bleibt genau über dem Stall stehen, und alles leuchtet."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, stern
from _form import mal
from _stell import zu

NAME = "sternstoeckchen"
TITEL = "Der Hund bringt den Stern"
MODELL = "Opus 5.6"

NACHT, WIESE, WIESE_D = (12, 18, 72), (44, 120, 84), (22, 70, 60)
HIRTE = [".bbb..", "bbbbb.", ".hkhk.", ".wwww.", "ggwwgg", "gggggh", "ggggg.", "ggggg.", ".d..d."]
HF = {"b": (215, 150, 80), "h": (245, 200, 165), "k": (20, 15, 40), "w": (240, 240, 250), "g": (190, 80, 200), "d": (150, 100, 70)}
HUND = ["......b.b.", "w.....www.", ".w....kwww", ".wwwwwwwwn", "..wwbbww..", "..wwwwww..", "..w.ww.w.."]
HC = {"w": (252, 246, 236), "b": (205, 125, 60), "k": (20, 15, 30), "n": (40, 25, 40)}
SCHAF = [".www...", "wwwwwf.", "wwwwwkf", ".wwwwf.", ".f.f..."]
SF = {"w": (232, 236, 252), "f": (150, 130, 160), "k": (20, 15, 30)}
SX = 52                                                 # Mitte des Stalls
WIRFT, WEG, KOMMT, DA, NIMMT, WURF, OBEN, ENDE = 24, 58, 92, 126, 138, 150, 174, 250


def stall(b, hell):
    holz, dunkel = ((214, 140, 70), (150, 86, 36)) if hell else ((74, 56, 84), (46, 38, 66))
    for k in range(3):
        b.rechteck(SX - 2 - 3 * k, 5 + k, 5 + 6 * k, 1, holz)
    b.rechteck(SX - 7, 8, 15, 6, (255, 190, 80) if hell else (28, 26, 56))
    for x in (SX - 7, SX + 7):
        b.rechteck(x, 8, 1, 6, dunkel)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
        stall(b, False)
    if f >= OBEN:
        stall(bild, True)
        # die Krippe mit dem Kind
        bild.rechteck(SX - 3, 11, 7, 1, (255, 235, 130))
        bild.rechteck(SX - 3, 12, 7, 1, (150, 80, 36))
        bild.setze(SX - 2, 13, (150, 80, 36))
        bild.setze(SX + 2, 13, (150, 80, 36))
        bild.rechteck(SX - 1, 10, 3, 1, (255, 255, 255))
        bild.setze(SX + 2, 10, (245, 195, 160))
        for dx in (-5, 5):                              # Strahlen
            if (f // 8) % 2:
                bild.setze(SX + dx, 2, (255, 230, 130))
                bild.setze(SX + dx * 2, 2, (200, 170, 90))
    elif KOMMT - 20 <= f < KOMMT and (f // 4) % 2:      # am Rand schimmert etwas
        bild.rechteck(62, 8, 2, 4, (150, 130, 70))


def hund(bild, x, f, links, rennt=False, sitzt=False, mit=None):
    z = list(HUND)
    if (f // 3) % 2:
        z[1], z[2] = "......www.", "ww....kwww"
    if rennt and (f // 3) % 2:
        z[6] = ".w..w..w.."
    if zu(f, 48, 30):
        z[2] = z[2].replace("k", "w")
    hoch = (f // 3) % 2 if rennt else 0
    mal(bild, x, 13 - hoch, z, HC, links)
    if mit == "stern":
        stern(bild, x + (-6 if links else 6), 10 - hoch)


def extra(bild, f, leer):
    mal(bild, 4, 13, SCHAF if not zu(f, 60, 30) else [r.replace("k", "f") for r in SCHAF], SF)
    # der Hirte
    hebt = WIRFT - 8 <= f < WIRFT or WURF - 8 <= f < WURF
    z = list(HIRTE)
    if hebt or WIRFT <= f < WIRFT + 6 or WURF <= f < WURF + 8:
        z[3], z[5] = ".wwwwh", "ggggg."
    if zu(f, 52, 40) or f > OBEN + 10 and (f // 12) % 2:
        z[2] = z[2].replace("k", "h")
    hx, hy = 13, 13 - (1 if hebt else huepft(f, 1, 9) if f > OBEN + 8 else 0)
    mal(bild, hx, hy, z, HF)
    # das Stöckchen
    if f < WIRFT:
        ox, oy = hx + 4, hy - (5 if hebt else 3)
        w = 0
    elif f < WIRFT + 30:
        p = (f - WIRFT) / 30
        ox, oy = bogen(p, 17, 8, 72, 8, 5)
        w = f * 0.5
    else:
        ox = None
    if ox is not None:
        for k in (-2, -1, 0, 1, 2):
            bild.setze(ox + k * math.cos(w), oy + k * math.sin(w), (225, 160, 85))
    # der Hund saust hinterher und kommt mit dem Stern zurück
    if f < WIRFT + 4:
        hund(bild, 27, f, True)
    elif f < WEG:
        hund(bild, 27 + 45 * ((f - WIRFT - 4) / (WEG - WIRFT - 4)) ** 1.3, f, False, True)
    elif KOMMT <= f < DA:
        hund(bild, 74 - 46 * weich(f, KOMMT, DA), f, True, True, mit="stern")
    elif DA <= f < NIMMT:
        hund(bild, 28, f, True, mit="stern")
    elif f >= NIMMT:
        x = 28 + 7 * weich(f, OBEN + 6, OBEN + 24)
        hund(bild, x, f, f < OBEN - 14, OBEN + 6 < f < OBEN + 24)
    # der Stern fliegt hinauf
    if NIMMT <= f < WURF:
        q = weich(f, NIMMT, NIMMT + 8)
        stern(bild, 22 - 3 * q, 10 - 5 * q)
    elif WURF <= f < OBEN:
        x, y = bogen((f - WURF) / (OBEN - WURF), 19, 5, SX, 2, 0)
        stern(bild, x, y)
        for k in range(1, 4):
            if (f + k) % 2:
                bild.setze(x - 2 - 2 * k, y + 1, (255, 235, 150))
    elif f >= OBEN:
        stern(bild, SX, 2)


bilder = szene("kammer", [], [eff("frage", WEG + 8, 18, 14, -1), eff("ausruf", DA + 2, 12, 14, -1), eff("herz", OBEN + 26, 26, 26, 4)], ende=ENDE, hinten=hinten, extra=extra)
