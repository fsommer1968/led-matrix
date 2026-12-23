"""Der Kater rollt mit dem Schlüssel hungrig den Deckel der Fischdose auf, da blinkt es ihm bunt entgegen. In der Dose feiern vier kleine Fische mit Partyhüten Silvester, sie setzen ihm auch einen auf, und er rollt den Deckel leise wieder zu und tanzt draußen mit."""
import math

from szene import szene
from _beiwerk import herz, note
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt

NAME = "sardinenfest"
TITEL = "Silvester in der Fischdose"
MODELL = "Opus 5.6"

WAND = (34, 70, 130)
BLECH, BLECH_D, BLECH_H = (176, 190, 226), (120, 134, 186), (226, 234, 255)
L, R, OBEN = 3, 44, 6
KATER = 55
ROLLT, OFFEN, HUT, SITZT, ZUROLLT, ZU, ENDE = 26, 78, 118, 136, 176, 214, 254
FISCHE = ((12, (255, 150, 70)), (21, (90, 220, 210)), (30, (255, 120, 180)), (39, (255, 220, 80)))
HUETE = ((255, 80, 160), (255, 220, 80), (90, 180, 255), (120, 230, 120))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def huetchen(b, x, y, c):
    """Partyhütchen, 3 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, c)
    b.setze(x, y - 1, (255, 255, 255))
    b.setze(x, y - 2, c)


def fischlein(b, x, y, c, hut, f, links, froh):
    """Kleiner Fisch mit Hut, 7 breit und 4 hoch; unterste Zeile y."""
    z = [".fff..f", "fkffff.", "ffffff.", ".fff..f"]
    if froh and (f // 8) % 2:
        z[1] = "ffffff."
    mal(b, x, y, z, {"f": c, "k": (24, 14, 40)}, not links)
    huetchen(b, x + (1 if not links else -2), y - 4, hut)


def extra(bild, f, leer):
    # wie weit ist der Deckel aufgerollt? er rollt von rechts nach links
    p = weich(f, ROLLT, OFFEN) * (1 - weich(f, ZUROLLT, ZU))
    kante = R - (R - L - 1) * p
    # Dose: Boden und Rand
    bild.rechteck(L, OBEN, R - L + 1, 8, BLECH_D)
    bild.rechteck(L + 1, OBEN, R - L - 1, 7, (52, 22, 90))
    party = p > 0.1
    if party:                                           # bunte Lichter in der Dose
        for k in range(5):
            c = HUETE[(k + f // 10) % 4]
            x = L + 3 + 8 * k
            bild.rechteck(x, OBEN + 6, 4, 1, tuple(v // 2 for v in c))
        for n, (x, c) in enumerate(FISCHE):
            takt = (f // 9 + n) % 2
            fischlein(bild, x + (1 if (f // 18 + n) % 2 else 0), 12 - takt, c, HUETE[n], f + 5 * n, (f // 36 + n) % 2 == 0, True)
    # der Deckel, soweit er noch zu ist
    if kante > L + 1:
        k = round(kante)
        bild.rechteck(L, OBEN, k - L + 1, 7, BLECH)
        bild.rechteck(L, OBEN, k - L + 1, 1, BLECH_H)
        if k > 30:                                      # ein Fisch ist aufgemalt
            mal(bild, 17, OBEN + 5, [".bbbb..b", "bwbbbbb.", "bbbbbbb.", ".bbbb..b"], {"b": (60, 110, 220), "w": (255, 255, 255)})
    bild.rechteck(L, 13, R - L + 1, 1, BLECH_D)
    bild.rechteck(L, OBEN, 1, 8, BLECH_H)
    bild.rechteck(R, OBEN, 1, 8, BLECH_D)
    # die Rolle mit dem Schlüssel
    if p > 0.02:
        x = round(kante)
        r = 1.2 + 1.3 * p
        scheibe(bild, x, OBEN - 1, r, BLECH)
        scheibe(bild, x, OBEN - 1, max(0.3, r - 1.3), BLECH_D)
        w = kante * 0.7
        for q in range(1, 4):
            bild.setze(x + q * math.cos(w), OBEN - 1 + q * math.sin(w), (255, 210, 80))
    else:
        bild.rechteck(R - 2, OBEN - 2, 1, 2, (255, 210, 80))
        bild.rechteck(R - 3, OBEN - 4, 3, 2, (255, 210, 80))
        bild.setze(R - 2, OBEN - 3, WAND)
    # Schein aus der Dose
    if party and p > 0.5:
        for k in range(3):
            u = (f + 13 * k) % 39
            x = 10 + 12 * k
            c = HUETE[k]
            if u < 26 and x < R - 4 and abs(x - kante) > 4:
                y = 4 - u // 7
                bild.rechteck(x, y, 1, 2, c)
                bild.setze(x - 1, y + 1, c)
    # der Kater
    hat_hut = f >= SITZT
    tanzt = f >= ZU + 6
    if f < ROLLT:
        augen, maul = "links", "zunge" if (f // 10) % 2 else "zu"
    elif f < OFFEN + 24:
        augen, maul = ("links", "zu") if f < ROLLT + 24 else ("weit", "auf")
    elif f < SITZT:
        augen, maul = "links", "zu"
    else:
        augen, maul = "zu" if tanzt and (f // 9) % 2 else "links", "zu"
    hoch = huepft(f, 1, 11) if tanzt else 0
    nick = 0
    katersitzt(bild, KATER, 13 - hoch, f, augen=augen, maul=maul, nickt=nick)
    if HUT <= f < SITZT:                                # ein Hütchen fliegt zu ihm
        x, y = bogen((f - HUT) / (SITZT - HUT), 39, 6, KATER, 3, 2.5)
        huetchen(bild, x, max(2, y), (255, 80, 160))
    elif hat_hut:
        huetchen(bild, KATER, 3 - hoch, (255, 80, 160))
    if tanzt:
        note(bild, f, 33, 2, (255, 235, 120))
        note(bild, f + 10, 14, 1, (150, 230, 255))
    if SITZT + 6 <= f < ZUROLLT:
        herz(bild, 48, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
