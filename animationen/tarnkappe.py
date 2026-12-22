"""Das Kind packt eine Sternenmütze aus, setzt sie auf und ist plötzlich unsichtbar, ein Keks schwebt vom Teller und wird Biss für Biss kleiner, der Hund staunt, schnuppert und zieht dem Kind die Mütze vom Kopf. Da ist es wieder da und lacht, doch nun setzt der Hund sie auf, und gleich ist der ganze Teller leer."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _figurinen import KIND, KINDF, bogen
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu
from _truhe import baumlicht, hund

NAME = "tarnkappe"
TITEL = "Wer isst denn da die Kekse?"
MODELL = "Opus 5.6"

WAND = (40, 52, 128)
KEKS, KEKS_D = (245, 180, 90), (150, 84, 40)
MUETZE = ["...y..", "..vv..", ".vyvv.", "vvvvyv"]
MF = {"v": (170, 90, 255), "y": (255, 230, 90)}
TISCH = 43                                              # Tischmitte
PACKT, HOCH, WEG, GEHT, NIMMT, ISST, SCHNUPPERT, ZIEHT, DA, KLAUT, HUNDWEG, FRISST, LEER, ENDE = 14, 26, 40, 48, 66, 78, 112, 124, 132, 152, 166, 178, 218, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 84, 60), (92, 48, 44), 14)
    for b in (bild, leer):
        b.rechteck(TISCH - 7, 9, 15, 1, (230, 150, 90))  # der Tisch
        b.rechteck(TISCH - 6, 10, 1, 4, (160, 96, 70))
        b.rechteck(TISCH + 6, 10, 1, 4, (160, 96, 70))
        b.rechteck(TISCH - 5, 8, 11, 1, (235, 240, 255))


def keks(b, x, y, rest=3):
    """Runder Keks mit Schokostückchen, 3×3; rest = Biss für Biss weniger."""
    x, y = round(x), round(y)
    z = {3: ["ccc", "cdc", "ccd"], 2: ["cc.", "cdc", "ccd"], 1: ["c..", "cd.", "ccd"], 0: ["...", "...", ".cc"]}[max(0, rest)]
    mal(b, x + 0.5, y, z, {"c": KEKS, "d": KEKS_D})


def glitzern(b, x, y, breit, hoch, f):
    """Umriss aus wenigen wandernden Glitzerpunkten – da steht jemand, den man nicht sieht."""
    x, y = round(x), round(y)
    rand = [(x - breit // 2, y - k) for k in range(hoch)] + [(x - breit // 2 + k, y - hoch) for k in range(breit)] + [(x - breit // 2 + breit, y - hoch + 1 + k) for k in range(hoch)]
    for k, (a, c) in enumerate(rand):
        if (k + f // 3) % 4 == 0:
            b.setze(a, c, (150, 190, 255))


def kind(b, x, y, f, links=False, arm=False, froh=False, geht=False):
    z = list(KIND)
    if zu(f, 52, 12) or froh and (f // 9) % 2:
        z[3] = ".hhhh."
    if arm:
        z[4], z[5], z[6] = "hhhhhh", "bbbbbb", ".bbbb."
    if geht and (f // 4) % 2:
        z[-1] = "d..d.."
    mal(b, x, y, z, {**KINDF, "b": (50, 200, 130)}, links)


def extra(bild, f, leer):
    baumlicht(bild, 7, 1, 12, f)
    bild.rechteck(6, 1, 3, 1, (255, 225, 80))
    bild.rechteck(7, 0, 1, 2, (255, 225, 80))
    # wie viele Kekse liegen noch auf dem Teller?
    da = 4
    if f >= NIMMT:
        da = 3
    if f >= FRISST:
        da = 3 - min(3, (f - FRISST) // 12 + 1)
    for k in range(da):
        keks(bild, TISCH - 4 + (0, 4, 8, 4)[k], 7 - (3 if k == 3 else 0))
    # das Päckchen
    if f < HOCH + 14:
        offen = f >= PACKT + 6
        bild.rechteck(24, 9, 7, 5, (240, 60, 90))
        bild.rechteck(27, 9, 1, 5, (255, 225, 90))
        if not offen:
            bild.rechteck(23, 8, 9, 1, (255, 110, 130))
            bild.setze(26, 7, (255, 225, 90))
            bild.setze(28, 7, (255, 225, 90))
        elif f < HOCH:
            y = 9 - 6 * (f - PACKT - 6) / (HOCH - PACKT - 6)
            mal(bild, 27, y + 3, MUETZE[:4], MF)
            bild.rechteck(24, 9, 7, 5, (240, 60, 90))
            bild.rechteck(27, 9, 1, 5, (255, 225, 90))
    # das Kind: sichtbar, unsichtbar, wieder sichtbar
    wo = 19 if f < GEHT else 19 + 14 * weich(f, GEHT, NIMMT - 2)
    if f < WEG:
        if f >= HOCH:
            p = weich(f, HOCH, WEG - 4)
            kind(bild, 19, 13, f, arm=f < WEG - 4, froh=True)
            x, y = bogen(p, 27, 6, 19, 8, 1)
            mal(bild, x, y, MUETZE, MF)
        else:
            kind(bild, 19, 13 - (huepft(f, 1, 8) if f < PACKT else 0), f, froh=f >= PACKT + 6)
    elif f < DA - 4:
        if f < WEG + 8:                                 # puff – weg ist es
            for k in range(6):
                bild.setze(19 + (k * 5) % 9 - 4, 13 - (k * 7) % 11 - (f - WEG) // 4, (255, 250, 200) if k % 2 else (190, 130, 255))
        glitzern(bild, wo, 13, 7, 8, f)
        if NIMMT <= f:                                  # der Keks schwebt und wird kleiner
            p = weich(f, NIMMT, ISST)
            rest = 3 if f < ISST + 6 else max(-1, 3 - (f - ISST) // 8)
            x, y = 39 - 5 * p, 7 + 1 * p - (f // 6) % 2
            if rest >= 0:
                keks(bild, x, y, rest)
                if f > ISST and (f // 4) % 2:
                    bild.setze(x + 1, y + 2, KEKS)
                    bild.setze(x - 1, y + 3, KEKS)
    if f >= DA - 4:
        froh = f < KLAUT + 10
        if f < HUNDWEG + 6:
            kind(bild, 33, 13 - (huepft(f, 1, 7) if DA < f < KLAUT else 0), f, links=f < DA + 8, froh=froh)
        else:
            schaut = f >= LEER
            kind(bild, 33 - 4 * weich(f, HUNDWEG + 6, HUNDWEG + 16), 13 - (huepft(f, 2, 8) if schaut else 0), f, links=False, froh=schaut, arm=schaut)
            if not schaut and f > FRISST:
                ausruf(bild, 33, 1)
    # der Hund
    if f < SCHNUPPERT:
        hund(bild, 57, 13, f, links=True, sitzt=True)
        if NIMMT + 6 < f:
            frage(bild, 60, 0)
    elif f < ZIEHT:                                     # er kommt am Tisch vorbei und schnuppert
        p = weich(f, SCHNUPPERT, ZIEHT)
        hund(bild, 57 - 6 * p, 13, f, links=True, geht=True)
    elif f < HUNDWEG:
        hund(bild, 51, 13, f, links=True, sitzt=False, froh=f > KLAUT)
    # die Mütze wandert vom Kind zum Hund
    if ZIEHT <= f < HUNDWEG:
        if f < DA:
            x, y = 33, 6 - 2 * weich(f, ZIEHT, DA)
        elif f < KLAUT:
            x, y = bogen(weich(f, DA, DA + 14), 33, 4, 47, 5, 2)
        else:
            x, y = 47, 5
        mal(bild, x, y, MUETZE, MF)
    if HUNDWEG <= f < HUNDWEG + 8:
        for k in range(8):
            bild.setze(51 + (k * 5) % 13 - 6, 13 - (k * 7) % 11 - (f - HUNDWEG) // 4, (255, 250, 200) if k % 2 else (190, 130, 255))
    if HUNDWEG <= f < LEER + 10:
        glitzern(bild, 53, 13, 11, 9, f)
        if f >= FRISST and da > 0 or FRISST <= f < FRISST + 40:
            for k in range(4):                          # es bröselt gewaltig
                u = (f * 0.7 + 3 * k) % 9
                bild.setze(TISCH + 3 + k + (k % 2) * 3, 5 + u, KEKS)
            if (f - FRISST) % 12 < 6 and f < FRISST + 36:
                keks(bild, 49, 5 - ((f - FRISST) % 12) // 3, 3 - ((f - FRISST) % 12) // 3)
    if f >= LEER + 10:                                  # da sitzt er wieder, die Mütze schief auf dem Kopf
        hund(bild, 55, 13, f, links=True, sitzt=True, froh=True)
        mal(bild, 56, 6, MUETZE, MF)
        herz(bild, 42, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
