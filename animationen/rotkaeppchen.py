"""Der Wolf liegt mit Omas Haube im Bett und wartet auf Rotkäppchen, da geht die Tür auf, und etwas Rotes mit Mütze kommt herein, doch es ist der Weihnachtsmann. Verlegen zieht der Wolf die Decke hoch, da bekommt er ein Päckchen, und darin ist ein eigenes rotes Käppchen, das setzt er überglücklich auf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen, paket
from _form import mal, oval
from _manege import herzen
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer, zu

NAME = "rotkaeppchen"
TITEL = "Wer steht da vor dem Wolf?"
MODELL = "Opus 5.6"

WAND = (54, 44, 128)
HOLZ, HOLZ_D, KISSEN, DECKE, DECKE_H, TUER = (206, 128, 70), (140, 82, 50), (246, 246, 255), (70, 180, 160), (150, 230, 205), (190, 110, 66)
WOLF = [".g.......g.", ".gg.....gg.", ".ggggggggg.", ".ggggggggg.", ".gykgggkyg.", ".ggggggggg.", "..gwwnwwg..", "..wwwwwww..", "...wwwww..."]
WF = {"g": (150, 156, 196), "y": (255, 225, 90), "k": (20, 14, 40), "w": (235, 235, 250), "n": (30, 20, 44), "z": (255, 110, 140), "p": (255, 170, 205)}
HAUBE = [".pppppppp.", "pppppppppp", "wpwpwpwpwpw"]
KAPPE = ["...rrrrr...", "..rrrrrrr..", ".rrrrrrrrr."]
GIRL = [".rrrr.", "rrrrrr", "rhkhkr", "rhhhhr", ".rrrr."]
WX = 11
AUF, KOMMT, STEHT, DECKT, GIBT, LIEGT, OEFFNET, SETZT, FROH, ENDE = 44, 50, 78, 88, 112, 128, 140, 154, 168, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 76), (90, 52, 60), 14)
    for b in (bild, leer):
        b.rechteck(2, 4, 2, 10, HOLZ)                   # Bettgestell
        b.rechteck(34, 8, 2, 6, HOLZ)
        b.rechteck(2, 12, 34, 1, HOLZ_D)
        b.rechteck(4, 7, 15, 5, KISSEN)
        b.rechteck(50, 1, 12, 13, HOLZ_D)               # Türrahmen


def wolf(b, f, haube, kappe, augen, unten, zunge=False):
    z = list(WOLF)
    if augen == "zu" or augen == "auf" and zu(f, 52, 14):
        z[4] = ".ggggggggg."
    elif augen == "froh":
        z[4] = ".ggkgggkgg." if (f // 9) % 2 else ".gykgggkyg."
        z[7] = "..wkzzzkw.."
    elif augen == "weit":
        z[3], z[4] = ".gyygggyyg.", ".gkygggykg."
    if zunge and (f // 8) % 2:
        z[7] = "..wwwzzww.."
        z[8] = "...wwzzw..."
    mal(b, WX + 0.5, unten, z, WF)
    top = unten - 8
    if haube:
        mal(b, WX + 0.5, top + 3, HAUBE, WF)
    if kappe:
        mal(b, WX + 0.5, top + 3, KAPPE, {"r": (240, 40, 60)})


def extra(bild, f, leer):
    offen = weich(f, AUF, AUF + 8)
    # die Tür
    if offen > 0.2:
        bild.rechteck(51, 2, 10, 12, (24, 34, 104))
        for x, y in ((53, 4), (58, 3), (56, 8)):
            bild.setze(x, y, (240, 244, 255))
        bild.rechteck(51, 13, 10, 1, (225, 232, 250))
        bild.rechteck(60, 2, 1, 12, TUER)
    else:
        bild.rechteck(51, 2, 10, 12, TUER)
        bild.rechteck(53, 4, 6, 3, (160, 88, 54))
        bild.setze(52, 8, (255, 220, 90))
    # der Wolf im Bett
    versteckt = weich(f, DECKT, DECKT + 8) - weich(f, LIEGT + 2, LIEGT + 10)
    kappe = f >= SETZT + 10
    froh = f >= FROH
    augen = "weit" if STEHT - 4 <= f < LIEGT or AUF <= f < STEHT - 4 and f < AUF + 16 else "froh" if froh else "auf"
    hoch = huepft(f, 1, 8) if froh else 0
    wolf(bild, f, not kappe, kappe, augen, 9 - hoch, zunge=f < AUF)
    # die Decke
    d = round(3 * versteckt)
    bild.rechteck(5, 10, 29, 3, DECKE)
    bild.rechteck(19, 9, 15, 1, DECKE)
    if d:
        bild.rechteck(5, 10 - d, 15, d, DECKE)
    bild.rechteck(5, 9 - d if d else 9, 15, 1, DECKE_H)
    for x in (WX - 4, WX + 4):                          # seine Pfoten halten sie fest
        bild.rechteck(x - 1, 8 - d if d else 9, 2, 2, (196, 200, 230))
    # er denkt an Rotkäppchen
    if 12 <= f < AUF:
        oval(bild, 28, 4, 6, 3.4, (250, 250, 255))
        bild.setze(20, 5, (250, 250, 255))
        mal(bild, 28, 6, GIRL, {"r": (240, 40, 60), "h": (250, 208, 172), "k": (20, 15, 40)})
    # der Weihnachtsmann
    if f >= KOMMT:
        x = 58 - 15 * weich(f, KOMMT, STEHT)
        laeuft = f < STEHT
        santa(bild, x, 13 - (1 if laeuft and (f // 4) % 2 else 0), f, links=True, geht=laeuft, froh=f > GIBT)
        if f < GIBT:
            if f > STEHT:
                paket(bild, x - 5, 10, 5, 4, (255, 210, 70), (230, 40, 60))
        elif f < LIEGT:
            px, py = bogen((f - GIBT) / (LIEGT - GIBT), x - 5, 10, 26, 8, 3)
            paket(bild, px, py, 5, 4, (255, 210, 70), (230, 40, 60))
        if STEHT - 2 <= f < STEHT + 16:
            ausruf(bild, 21, 1)
            ausruf(bild, 37, 1)
    if f >= LIEGT:                                      # das Päckchen auf der Decke
        if f < OEFFNET:
            paket(bild, 26, 8, 5, 4, (255, 210, 70), (230, 40, 60))
        else:
            bild.rechteck(24, 6, 5, 3, (255, 210, 70))
            if f < OEFFNET + 14:
                bild.rechteck(30 + (f - OEFFNET) // 4, 5 - (f - OEFFNET) // 5, 5, 1, (255, 240, 150))
            if f < SETZT + 10:                          # das Käppchen fliegt ihm auf den Kopf
                p = weich(f, OEFFNET, SETZT + 9)
                px, py = bogen(p, 26, 6, WX, 3, 2)
                mal(bild, px + 0.5, max(2, py), KAPPE, {"r": (240, 40, 60)})
    if froh:
        herzen(bild, f, FROH, ((23, 2), (33, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
