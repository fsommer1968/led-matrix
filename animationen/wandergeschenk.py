"""Das Kind schenkt Opa ein Päckchen, Opa schenkt es Mama weiter, und Mama gibt es dem Hund. Der trägt es schwanzwedelnd zurück zum Kind, da geht das Päckchen auf, und ein großes Herz für alle schwebt heraus."""
from szene import gestalt, szene
from _pfad import pfad

NAME = "wandergeschenk"
TITEL = "Das Wandergeschenk"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (42, 14, 34), (120, 60, 14), (70, 32, 6)
BLAU, GOLD, ROT = (0, 90, 230), (255, 200, 0), (255, 0, 50)
TANNE, STAMM = (0, 110, 45), (100, 60, 30)
KIND, KF = gestalt("kind_rot", "steht")
KGEHT = [gestalt("kind_rot", "geht", k)[0] for k in range(2)]
KJUBELT, _ = gestalt("kind_rot", "jubelt")
OPA, OF = gestalt("opa", "steht")
OGEHT = [gestalt("opa", "geht", k)[0] for k in range(2)]
MAMA, MF = gestalt("mama", "geht", 0)
MGEHT = [gestalt("mama", "geht", k)[0] for k in range(2)]
HUND, HF = gestalt("hund", "sitzt")
HGEHT = [gestalt("hund", "geht", k)[0] for k in range(2)]
GROSSES_HERZ, GF = gestalt("herz", "steht")
# jeder trägt das Päckchen ein Stück weiter und geht wieder an seinen Platz (linke Kanten)
KWEG = [(0, 2, 0), (20, 2, 0), (36, 11, 0), (48, 11, 0), (60, 2, 0), (240, 2, 0)]
OWEG = [(0, 21, 0), (60, 21, 0), (74, 29, 0), (86, 29, 0), (98, 21, 0), (240, 21, 0)]
MWEG = [(0, 37, 0), (98, 37, 0), (108, 41, 0), (120, 41, 0), (128, 37, 0), (240, 37, 0)]
OPA_HAT, MAMA_HAT, HUND_HAT, ZURUECK, DA, AUF = 40, 78, 112, 134, 168, 184


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        for k, halb in enumerate((1, 2, 3)):        # schmaler Christbaum in groben Stufen (spart Speicher)
            b.rechteck(60 - halb, 2 + 3 * k, 2 * halb + 1, 4, TANNE)
        b.rechteck(59, 12, 3, 1, STAMM)
        b.rechteck(60, 0, 1, 3, GOLD)
        b.rechteck(59, 1, 3, 1, GOLD)
        for x, y, c in ((61, 5, ROT), (62, 9, GOLD), (59, 8, BLAU)):
            b.setze(x, y, c)


def paket(bild, x, y):
    """Päckchen 5×4 mit goldenem Band; (x, y) linke obere Ecke."""
    bild.rechteck(x, y, 5, 4, BLAU)
    bild.rechteck(x + 2, y, 1, 4, GOLD)
    bild.setze(x + 1, y - 1, GOLD)
    bild.setze(x + 3, y - 1, GOLD)


def herzchen(bild, x, y):
    bild.figur(x, y, ["x.x", "xxx", ".x."], {"x": ROT})


def person(bild, f, weg, steht, geht, farben, y):
    """Zeichnet die Person auf ihrem Weg und liefert (x, schaut nach links?)."""
    x, naechst = pfad(f, weg)[0], pfad(f + 1, weg)[0]
    laeuft = naechst != x
    links = laeuft and naechst < x
    bild.figur(round(x), y, geht[(f // 4) % 2] if laeuft else steht, farben, spiegeln=links)
    return round(x)


def extra(bild, f, leer):
    jubel = f >= AUF and (f // 6) % 2
    # Opa und Mama
    ox = person(bild, f, OWEG, OPA, OGEHT, OF, 3 - (1 if jubel else 0))
    mx = person(bild, f, MWEG, MAMA, MGEHT, MF, 2 - (1 if jubel else 0))
    # das Kind
    if f >= AUF:
        kx = 2
        bild.figur(kx, 5 - (1 if jubel else 0), KJUBELT, KF)
    else:
        kx = person(bild, f, KWEG, KIND, KGEHT, KF, 5)
    # der Hund wartet rechts, trägt das Päckchen vorn vorbei zurück und setzt sich vor das Kind
    if f < ZURUECK:
        wedelt = 1 if f >= HUND_HAT and (f // 3) % 2 else 0
        bild.figur(53, 5 - wedelt, HUND, HF, spiegeln=True)
        px, py = 48, 8 - wedelt
    elif f < DA:
        hx = round(53 - 36 * (f - ZURUECK) / (DA - ZURUECK))
        bild.figur(hx, 10 - (f // 3) % 2, HGEHT[(f // 3) % 2], HF, spiegeln=True)
        px, py = hx - 5, 10 - (f // 3) % 2
    elif f < DA + 10:                               # legt es ab und macht Platz
        bild.figur(round(17 + f - DA), 10 - (f // 3) % 2, HGEHT[(f // 3) % 2], HF)
        px, py = 12, 9
    else:
        bild.figur(28, 6 + (1 if f < AUF or (f // 5) % 2 else 0), HUND, HF, spiegeln=True)
        px, py = 12, 9
    # wo das Päckchen gerade ist
    if f < OPA_HAT:
        paket(bild, kx + 6, 8)
    elif f < MAMA_HAT:
        paket(bild, ox + 3, 7)
    elif f < HUND_HAT:
        paket(bild, mx + 5, 7)
    elif f < AUF:
        paket(bild, px, py)
    for t, x in ((OPA_HAT, ox + 4), (MAMA_HAT, mx + 6), (HUND_HAT, 49)):  # jeder freut sich
        if t + 2 <= f < t + 18:
            herzchen(bild, x, 2)
    if f >= AUF:                                    # das Päckchen springt auf
        u = f - AUF
        bild.rechteck(12, 9, 5, 4, BLAU)
        bild.rechteck(14, 9, 1, 4, GOLD)
        if u > 1:
            y = max(0, 6 - u // 3)
            bild.figur(9, y, GROSSES_HERZ[: max(0, 9 - y)], GF)


bilder = szene("kammer", [], ende=226, hinten=hinten, extra=extra)
