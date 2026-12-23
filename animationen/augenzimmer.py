"""Das Kind macht das Licht aus, und im Dunkeln leuchten zwei Augen, schnell macht es wieder an, und es ist nur der Teddy. Beim zweiten Mal sind es Kater und Maus, beim dritten Mal ist das ganze Zimmer voller Augen, und als das Licht angeht, stehen ertappt der Weihnachtsmann und das Rentier mit einem Berg Geschenke da."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft
from _figurinen import paket
from _form import mal
from _kabinett import wenig_farben
from _manege import herzen
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer, zu
from _tiere import rentier
from _truhe import katersitzt, mausvorn

NAME = "augenzimmer"
TITEL = "Augen im Dunkeln"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (92, 116, 176), (196, 120, 74), (130, 76, 52)
DUNKEL, DUNKEL_B = (6, 8, 40), (14, 16, 54)
BETT, DECKE, DECKE_H, KISSEN = (206, 130, 76), (190, 60, 150), (250, 130, 200), (255, 255, 255)
TEDDY = ["bb..bb", "bbbbbb", "bkbbkb", "bbnnbb", ".bnnb.", "bboobb", "bb..bb"]
TF = {"b": (178, 92, 40), "n": (255, 224, 176), "k": (24, 14, 34), "o": (226, 160, 96)}
# an/aus: das Licht ist aus in diesen Abschnitten
DUNKELZEIT = ((26, 50), (76, 102), (128, 158), (182, 200))
ZWEI, DREI, FORT, ENDE = 76, 128, 182, 254
TX, KX, MX, SX, RX = 25, 34, 43, 45, 56


def aus(f):
    return any(a <= f < b for a, b in DUNKELZEIT)


def hinten(bild, f, leer):
    zimmer(leer, leer, WAND, BODEN, BODEN_D)
    if aus(f):
        zimmer(bild, bild, DUNKEL, DUNKEL_B, DUNKEL_B)
    else:
        zimmer(bild, bild, WAND, BODEN, BODEN_D)


def augen(b, x, y, f, farbe=(255, 255, 255), weit=4, gross=False, versatz=0):
    """Ein Augenpaar im Dunkeln, das linke Auge bei x."""
    if zu(f, 34, 14 + versatz):
        return
    for d in (0, weit):
        b.rechteck(x + d, y, 2 if gross else 1, 2, farbe)


def kind_im_bett(b, f, dunkel, froh, schreck):
    if dunkel:
        augen(b, 5, 7, f, weit=3, versatz=6)
        return
    b.rechteck(0, 5, 2, 9, BETT)
    b.rechteck(0, 11, 19, 2, BETT)
    b.rechteck(17, 9, 2, 5, BETT)
    b.rechteck(2, 9, 4, 2, KISSEN)
    h = huepft(f, 1, 7) if froh else 0
    # das Kind sitzt mit Schlafmütze im Bett
    kopf = [".rr...", "rrrr..", "wwwwww", "hkhhkh", "hhhhhh", ".hmmh."]
    z = list(kopf)
    if zu(f, 48, 9) or froh and (f // 9) % 2:
        z[3] = "hhhhhh"
    if not (froh or schreck):
        z[5] = ".hhhh."
    mal(b, 7, 9 - h, z, {"r": (240, 60, 80), "w": KISSEN, "h": (250, 205, 170), "k": (24, 14, 40), "m": (150, 30, 60)})
    b.rechteck(4, 10, 13, 3, DECKE)
    b.rechteck(4, 10, 13, 1, DECKE_H)
    if froh:
        b.rechteck(3, 7 - h, 1, 3, (250, 205, 170))
        b.rechteck(11, 7 - h, 1, 3, (250, 205, 170))


def geschenke(b):
    paket(b, 33, 13, 7, 5, (230, 50, 80), (255, 220, 80))
    paket(b, 41, 13, 6, 4, (70, 150, 255), (255, 255, 255))
    paket(b, 38, 8, 5, 3, (90, 210, 110), (255, 120, 200))


def extra(bild, f, leer):
    dunkel = aus(f)
    froh = f >= DUNKELZEIT[3][1]
    schreck = DREI < f < FORT
    kind_im_bett(bild, f, dunkel, froh, schreck)
    # der Lichtschalter an der Wand
    bild.rechteck(20, 3, 2, 3, (90, 90, 130) if dunkel else (255, 255, 255))
    bild.setze(20, 5 if dunkel else 3, (255, 200, 60))
    # der Teddy ist immer da
    if dunkel:
        augen(bild, TX - 3, 8, f, (255, 240, 170), 4, True)
    else:
        mal(bild, TX, 13 - (huepft(f, 2, 9) if froh else 0), TEDDY, TF)
    if ZWEI <= f < DREI:                                # Kater und Maus
        if dunkel:
            augen(bild, KX + 2, 5, f, (120, 255, 120), 4, True, 5)
            augen(bild, 52, 10, f, (255, 255, 255), 2, False, 9)
        else:
            katersitzt(bild, KX + 4, 13, f, maul="zunge" if (f // 12) % 3 == 0 else "zu")
            mausvorn(bild, 53, 13 - huepft(f, 1, 8), f)
    elif DREI <= f < FORT:                              # das ganze Zimmer ist voll
        if dunkel:
            augen(bild, 31, 3, f, (120, 255, 120), 3, False, 8)
            augen(bild, 36, 9, f, (255, 255, 255), 2, False, 3)
            augen(bild, 43, 5, f, (255, 255, 255), 3, True, 10)
            augen(bild, 53, 4, f, (255, 240, 170), 4, True, 6)
            bild.rechteck(51, 8, 2, 2, (255, 40, 50))
            if (f // 6) % 2:
                bild.setze(50, 7, (150, 30, 50))
                bild.setze(53, 10, (150, 30, 50))
        else:                                           # ertappt
            geschenke(bild)
            rentier(bild, 58, 13, f, farben={"n": (255, 40, 50), "b": (150, 74, 30), "m": (240, 200, 150)})
            santa(bild, 48, 13, f, links=True, blinzelt=False)
            bild.rechteck(43, 5, 1, 3, (245, 200, 165))     # der Finger: pst!
            if f < DUNKELZEIT[2][1] + 12:
                ausruf(bild, 13, 0, (255, 255, 255))
    elif f >= FORT:                                     # sie sind fort, die Geschenke bleiben
        if not dunkel:
            geschenke(bild)
            katersitzt(bild, 49, 13, f, augen="zu" if (f // 12) % 2 else "auf")
            mausvorn(bild, 58, 13 - huepft(f, 2, 8), f, froh=True)
            herzen(bild, f, DUNKELZEIT[3][1] + 6, ((15, 3), (54, 2)), farbe=(255, 30, 90))
        else:
            augen(bild, 47, 5, f, (120, 255, 120), 4, True, 5)
            augen(bild, 57, 10, f, (255, 255, 255), 2, False, 9)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208))
