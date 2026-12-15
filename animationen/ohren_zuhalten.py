"""Ein großes und ein kleines Rentier schauen dem Silvesterfeuerwerk zu, doch beim ersten lauten Knall zuckt das Kleine zusammen und flüchtet zur Mutter. Die senkt den Kopf und legt ihm das Geweih wie einen Ohrenschützer über die Ohren, und schon ist das Kleine ganz ruhig und glücklich, während es weiter knallt."""
from szene import P, R, L, blume, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "ohren_zuhalten"
TITEL = "Ohrenschützer aus Geweih"
MODELL = "Opus 5.5"

GROSS = gestalt("rentier")
FARBEN = dict(GROSS[1], b=(58, 30, 10), k=(90, 46, 14))
KALB = ["...b.b.", "...kkk.", "...kcka", "e..kk..", "ekkkkf.", ".kkkk..", ".k..k..", ".k..k.."]
GEBEUGT = ["...........",                      # das große Rentier mit gesenktem, vorgestrecktem Kopf
           "........bbb",
           "........bcb",
           ".......bb..",
           "e......bb..",
           "ebbbbbbff..",
           ".bbbbbbbg..",
           ".b.b..b.b..",
           ".b.b..b.b..",
           ".b.b..b.b.."]
GX = 14                                             # linke Kante des großen Rentiers
KNALL, FLUCHT, BEUGT, ZU = 60, 66, 92, 104
GEWEIH = (225, 190, 130)


def geweih(bild, n):
    """Das gesenkte Geweih wächst vom Kopf der Mutter nach rechts; ganz ausgestreckt drücken die Enden auf die Ohren."""
    bild.rechteck(22, 4, min(n, 8), 1, GEWEIH)
    bild.setze(23, 3, GEWEIH)
    if n >= 4:
        bild.setze(25, 3, GEWEIH)
    if n >= 7:
        bild.rechteck(27, 5, 1, 2, GEWEIH)
        bild.rechteck(29, 5, 1, 2, GEWEIH)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    blume(bild, f, 30, 54, 4, (0, 200, 255), 3)
    blume(bild, f, KNALL, 50, 5, (255, 220, 60), 5)
    for t, x, y, farbe in ((130, 56, 4, (255, 0, 160)), (150, 46, 3, (0, 220, 90)), (172, 55, 5, (255, 220, 60)),
                           (194, 48, 4, (0, 200, 255)), (214, 56, 3, (255, 0, 160))):
        blume(bild, f, t, x, y, farbe, 3)
    if f < BEUGT:                                       # großes Rentier steht und schaut
        bild.figur(GX, 4, *GROSS)
    else:
        bild.figur(GX, 4, GEBEUGT, FARBEN)
    if f < KNALL + 2:                                   # das Kleine schaut dem Feuerwerk zu
        bild.figur(32, 6, KALB, FARBEN)
    elif f < FLUCHT:                                    # Schreck: ein Satz in die Luft
        bild.figur(32, 4, KALB, FARBEN)
    else:                                               # flüchtet zur Mutter und zittert, bis das Geweih da ist
        x = max(26, 32 - (f - FLUCHT) // 3)
        zittert = (f // 2) % 2 if f < ZU else 0
        bild.figur(x + zittert, 6, KALB, FARBEN, spiegeln=True)
    if f >= ZU:                                         # Geweih als Ohrenschützer über dem Kopf des Kleinen
        geweih(bild, 7)
    elif f >= BEUGT:
        geweih(bild, 1 + (f - BEUGT) // 2)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL + 2, 14, 35, 0), eff("herz", ZU + 40, 40, 32, 1)],
    ende=240, hinten=hinten, extra=extra)
