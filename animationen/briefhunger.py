"""Der rote Briefkasten hat solchen Hunger, dass er den Wunschzettel verschlingt und gleich noch die Mütze des Kindes hinterher, da wird ihm ganz grün ums Gesicht. Er muss aufstoßen, die Mütze landet wieder auf dem Kind, und der Brief fliegt in hohem Bogen genau dem Weihnachtsmann in die Hand."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft
from _figurinen import KIND, KINDF, bogen
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _requisiten import santa
from _stell import mischen, zu

NAME = "briefhunger"
TITEL = "Der hungrige Briefkasten"
MODELL = "Opus 5.6"

HIMMEL = (72, 140, 230)
ROT, ROT_D, GRUEN_, MAUL, ZUNGE = (228, 30, 46), (160, 14, 40), (120, 200, 90), (70, 8, 36), (255, 120, 150)
BRIEF = ["wwwww", "wrwrw", "wwrww", "wwwww"]
BF = {"w": (255, 255, 255), "r": (255, 90, 110)}
MUETZE = ["..w...", ".rrrr.", "rrrrrr"]
MFARBE = {"w": (255, 255, 255), "r": (255, 190, 40)}
KX, BX, SX = 13, 31, 55                                 # Kind, Briefkasten, Weihnachtsmann
DA, WIRFT, IM, SAUGT, MIT, UEBEL, RUELPST, ZURUECK, FAENGT, ENDE = 20, 32, 42, 74, 86, 110, 142, 156, 172, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def kasten(b, x, f, offen=0, gruen=0.0, kaut=False, froh=False, blick=-1):
    """Briefkasten mit Gesicht, 13 breit; offen = Höhe des Mauls in Zeilen."""
    c = mischen(ROT, GRUEN_, gruen)
    b.rechteck(x - 1, 11, 3, 3, (150, 156, 196))        # der Pfosten
    b.rechteck(x - 6, 2, 13, 9, c)
    b.rechteck(x - 5, 1, 11, 1, c)
    b.rechteck(x - 5, 0, 11, 1, (255, 255, 255))        # Schneehaube
    b.rechteck(x - 6, 1, 13, 1, (232, 240, 255))
    b.rechteck(x - 5, 11, 11, 1, mischen(ROT_D, (60, 120, 60), gruen))
    if froh and (f // 9) % 2 or zu(f, 52, 16):
        b.rechteck(x - 4, 4, 3, 1, (24, 14, 34))
        b.rechteck(x + 2, 4, 3, 1, (24, 14, 34))
    else:
        for q in (-4, 2):
            b.rechteck(x + q, 3, 3, 3, (255, 255, 255))
            b.rechteck(x + q + (0 if blick < 0 else 2 if blick > 0 else 1), 4, 1, 2, (24, 14, 34))
    if kaut:
        w = (f // 4) % 2
        b.rechteck(x - 3 + w, 8, 5, 1, MAUL)
        b.setze(x - 5, 7 + w, mischen(c, (255, 255, 255), 0.4))
        b.setze(x + 5, 7 + w, mischen(c, (255, 255, 255), 0.4))
    elif offen:
        b.rechteck(x - 4, 7, 9, offen, MAUL)
        if offen > 2:
            b.rechteck(x - 2, 6 + offen, 5, 1, ZUNGE)
    elif gruen > 0.4:
        for q in range(-3, 4):
            b.setze(x + q, 8 + (q % 2), MAUL)
    else:
        b.rechteck(x - 3, 9, 7, 1, MAUL)
        b.setze(x - 4, 8, MAUL)
        b.setze(x + 4, 8, MAUL)


def kind(b, x, y, f, geht=False, muetze=True, froh=False, schreck=False, brief=False):
    z = list(KIND)
    if not muetze:
        z[0], z[1], z[2] = "......", ".nnnn.", "nnnnnn"
    if zu(f, 52, 12) or froh and (f // 10) % 2:
        z[3] = ".hhhh."
    if schreck:
        z[4] = ".hkkh."
    if geht and (f // 4) % 2:
        z[-1] = "..dd.."
    mal(b, x, y, z, {**KINDF, "r": MFARBE["r"], "n": (190, 110, 50)})
    if brief:
        mal(b, x + 5.5, y - 1, BRIEF, BF)


def extra(bild, f, leer):
    gruen = 0.0
    if UEBEL <= f < FAENGT:
        gruen = min(1, (f - UEBEL) / 14) if f < RUELPST + 6 else max(0, 1 - (f - RUELPST - 6) / 20)
    offen = 0
    if WIRFT - 4 <= f < IM:
        offen = 4
    elif SAUGT - 8 <= f < MIT:
        offen = 4
    elif RUELPST <= f < ZURUECK + 4:
        offen = 4
    kaut = IM <= f < SAUGT - 12 or MIT <= f < UEBEL - 6
    wackelt = (f // 3) % 2 if UEBEL + 6 <= f < RUELPST else 0
    kasten(bild, BX + wackelt, f, offen, round(gruen * 5) / 5, kaut, froh=f > FAENGT, blick=-1 if f < RUELPST else 1)
    # das Kind
    if f < DA:
        kind(bild, -4 + (KX + 4) * f / DA, 13, f, geht=True, brief=True)
    else:
        ohne = SAUGT + 2 <= f < ZURUECK
        jubelt = f > FAENGT or IM < f < SAUGT - 14
        kind(bild, KX, 13 - (huepft(f, 2, 9) if f > FAENGT else 0), f, muetze=not ohne, froh=jubelt, schreck=ohne, brief=f < WIRFT)
    if WIRFT <= f < IM:
        x, y = bogen((f - WIRFT) / (IM - WIRFT), KX + 6, 12, BX, 10, 1.5)
        mal(bild, x, y, BRIEF, BF)
    if SAUGT <= f < MIT:                                # die Mütze wird eingesogen
        x, y = bogen((f - SAUGT) / (MIT - SAUGT), KX, 7, BX - 1, 9, 2)
        mal(bild, x, y, MUETZE, MFARBE)
        for k in range(3):
            u = (f * 2 + 5 * k) % 10
            bild.rechteck(KX + 4 + u, 7 + k, 2, 1, (220, 240, 255))
    if SAUGT + 6 <= f < UEBEL:
        ausruf(bild, KX - 6, 5)
    if RUELPST <= f < RUELPST + 12:                     # er stößt auf
        for k in range(3):
            bild.rechteck(BX - 9 - 3 * k, 11 + (k + f // 3) % 2, 1, 2, (190, 240, 150))
    if RUELPST + 2 <= f < ZURUECK:
        x, y = bogen((f - RUELPST - 2) / (ZURUECK - RUELPST - 2), BX - 3, 9, KX, 8, 1.5)
        mal(bild, x, y, MUETZE, MFARBE)
    # der Weihnachtsmann fängt den Brief
    kommt = UEBEL - 8
    if f >= kommt:
        x = 70 - (70 - SX) * min(1, (f - kommt) / 24)
        santa(bild, x, 13, f, links=True, geht=f < kommt + 24, froh=f > FAENGT)
    if RUELPST + 6 <= f < FAENGT:
        x, y = bogen((f - RUELPST - 6) / (FAENGT - RUELPST - 6), BX + 3, 9, SX - 7, 9, 1.6)
        mal(bild, x, y, BRIEF, BF)
    elif f >= FAENGT:
        mal(bild, SX - 6.5, 9 - (f // 12) % 2, BRIEF, BF)
        bild.rechteck(SX - 5, 9, 2, 1, (230, 35, 50))
        herzen(bild, f, FAENGT + 6, ((SX - 14, 4), (KX + 5, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
