"""Der Orgelbauer probiert seine neue Orgel, jede Pfeife ist kleiner und klingt höher, doch die letzte und kleinste springt mit einem Plopp aus der Halterung und fliegt davon. Traurig schaut er in die Lücke, da setzt sich der Hund hinein, und als der Orgelbauer noch einmal alle Töne spielt, heult der Hund genau den höchsten, und jetzt ist die Orgel fertig."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _krimskrams import puffchen, wegpunkt
from _neubau import DUNKEL, HAUT, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "orgelbauer"
TITEL = "Die letzte Orgelpfeife"
MODELL = "Opus 5.6"

WAND = (56, 36, 104)
HOLZ, HOLZ_H, BODEN_F, BODEN_D = (150, 76, 30), (214, 130, 60), (110, 62, 30), (66, 34, 14)
ZINN, MUND = (164, 178, 214), (40, 30, 70)
TOENE = ((240, 50, 70), (255, 140, 30), (255, 220, 50), (70, 210, 90), (60, 170, 255), (255, 110, 200))
XE = (19, 24, 29, 34, 39, 44)                            # linke Spalte jeder Pfeife, 4 breit
HOEHE = (9, 8, 7, 6, 5, 4)
SOCKEL = 13                                              # auf dieser Zeile beginnt die Orgelbank aus Holz
START, TAKT = 12, 10
PLOPP = START + 5 * TAKT + 6
TRAURIG, HUNDGEHT, SITZT, FREUT, ZWEITE = PLOPP + 26, PLOPP + 40, PLOPP + 58, PLOPP + 66, PLOPP + 80
HEULT = ZWEITE + 5 * TAKT
SCHLUSS, ENDE = HEULT + 26, HEULT + 70

MANN = ["..gggg...", ".ggggggg.", ".ghhhhh..", ".ghkhhkh.", "..hhgggg.", "..hhhhh..", ".wwwww...", ".wwwww...", ".wwwww...", ".wwwwwppp", "..ppppppp", ".sssss.pp", "..sss..bb"]
MF = {"g": (230, 232, 246), "h": HAUT, "k": DUNKEL, "w": (70, 160, 240), "p": (70, 80, 160), "b": (150, 84, 50), "s": HOLZ_H, "z": (180, 120, 100)}
SITZ = ["....bbbb...", "...dbbbbb..", "...ddbkbbb.", "...ddbbbbbn", "....dbbwww.", "....rrrr...", "...bbbbb...", "..bbbbwww..", "..bbbbwww..", "..bbbbbbbb."]
HEUL = ["........bbn", ".......bbbw", "....bbbbbw.", "...dbdbbm..", "...ddbbww..", "...ddrrr...", "...bbbbb...", "..bbbbwww..", "..bbbbwww..", "..bbbbbbbb."]
LAUF = ["..........bbbb..", ".........dbbbbb.", ".........ddbkbbb", "t........ddbbbbn", ".t.......dbbwww.", ".bbbbbbbbrrrr...", ".bbbbbbbbbbb....", ".bbbbbbbwwbb....", ".bb.bb..bb.bb...", ".bb.bb..bb.bb..."]
HF = {"b": (244, 184, 104), "d": (150, 78, 44), "k": DUNKEL, "n": (30, 16, 40), "w": (255, 246, 226), "r": (230, 40, 70), "t": (244, 184, 104), "m": (190, 40, 70)}
NOTE = ["..nn", "..n.", ".nn.", ".nn."]


def note(b, u, x, y, farbe):
    """Eine Note steigt auf und schaukelt dabei; u = Bilder seit dem Ton."""
    if 0 <= u < 20:
        mal(b, x + (u // 5) % 2, max(3, y - u // 5), NOTE, {"n": farbe})


def pfeife(b, x, unten, hoch, farbe=None, dy=0):
    """Orgelpfeife, 4 breit, mit Spitze unten und Mund; farbe = sie klingt gerade."""
    k = farbe or ZINN
    x, unten = round(x), round(unten)
    b.rechteck(x, unten - hoch + 1, 4, hoch, k)
    if farbe:                                            # wer klingt, glänzt
        b.rechteck(x, unten - hoch + 1, 1, hoch, WEISS)
    b.rechteck(x, unten - 1, 4, 1, MUND)


def orgel(b):
    """Bank aus Holz mit Spieltisch links und Halterungen für sechs Pfeifen."""
    b.rechteck(17, SOCKEL, 36, 1, HOLZ_H)
    b.rechteck(17, SOCKEL + 1, 36, 1, HOLZ)
    for x in XE:
        b.rechteck(x, SOCKEL, 4, 1, (60, 30, 30))
    b.rechteck(14, 8, 4, 6, HOLZ)                        # Spieltisch mit weißen Tasten
    b.rechteck(12, 9, 5, 1, HOLZ_H)
    for x in (12, 14, 16):
        b.setze(x, 8, WEISS)
    for x in (13, 15):
        b.setze(x, 8, (90, 80, 130))


def orgelbauer(b, f, spielt, augen="auf", mund="", kopf_y=0):
    z = list(MANN)
    if augen == "zu" or augen == "auf" and zu(f, 58, 8) or augen == "froh" and (f // 9) % 2:
        z[2], z[3] = ".ghhhhh..", ".ghzhhzh."
    mal(b, 6.5, 13, z, MF)
    hand = 7 - (2 if spielt else 0)
    strich(b, [(5, 8), (9, hand)], MF["w"], 2)
    b.rechteck(11, hand, 2, 1, HAUT)
    if mund == "o":
        b.rechteck(7, 6, 2, 1, (150, 40, 60))
    elif mund == "lacht":
        b.rechteck(6, 6, 3, 1, (220, 60, 90))


def hund(b, x, y, f, haltung, links=False, geht=False, froh=False):
    z = list({"sitzt": SITZ, "heult": HEUL, "laeuft": LAUF}[haltung])
    if haltung != "heult" and (zu(f, 56, 20) or froh and (f // 9) % 2):
        z[2] = z[2].replace("k", "d")
    if geht and (f // 3) % 2:
        z[8], z[9] = "..bbb....bbb....", "..b.bb..bb.b...."
    mal(b, x + (0.5 if haltung != "laeuft" else 0), y, z, HF, links)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        e.rechteck(0, 14, 64, 1, BODEN_F)
        e.rechteck(0, 15, 64, 1, BODEN_D)
    b = bild
    orgel(b)
    spielt = False
    for k in range(6):
        klang = None
        for t in (START, ZWEITE):
            if t + k * TAKT <= f < t + k * TAKT + 9:
                klang, spielt = TOENE[k], spielt or f < t + k * TAKT + 5
        if SCHLUSS <= f < SCHLUSS + 26:                  # Schlussakkord: alle zusammen
            klang = TOENE[k]
        if k < 5:
            pfeife(b, XE[k], SOCKEL - 1, HOEHE[k], klang)
        elif f < PLOPP:                                  # die kleinste zittert schon
            pfeife(b, XE[k] + ((f // 2) % 2 if klang else 0), SOCKEL - 1, HOEHE[k], klang)
        elif f < PLOPP + 24:                             # und fliegt oben aus dem Bild
            u = f - PLOPP
            x0 = XE[k]
            x, y = x0 + 0.3 * u, SOCKEL - 1 - 0.8 * u
            puffchen(b, x0 + 2, 11, u, WEISS, 5)
            b.rechteck(round(x), round(y) - 2, 4, 3, TOENE[k])
            q = (u // 4) % 4                             # der helle Rand wandert, sie überschlägt sich
            b.rechteck(round(x) + (3 if q == 1 else 0), round(y) - (2 if q != 3 else 0), 1 if q in (0, 1) else 4, 3 if q in (0, 1) else 1, WEISS)
    for t in (START, ZWEITE):
        for k in range(6 if t == ZWEITE else 5):
            u = f - t - k * TAKT
            if k or u < TAKT:                            # die erste steht neben ihrer Pfeife, denn darüber ist kein Platz
                note(b, u, (XE[k] + 2 if k else XE[1] + 2) if k < 5 else 58, SOCKEL - 2 - HOEHE[k] if k < 5 else 7, TOENE[k])
    # der Orgelbauer
    if f < PLOPP:
        orgelbauer(b, f, spielt)
    elif f < TRAURIG:
        orgelbauer(b, f, False, mund="o")
    elif f < SITZT + 4:
        orgelbauer(b, f, False, augen="zu")
    else:
        orgelbauer(b, f, spielt or SCHLUSS <= f < SCHLUSS + 26, augen="froh" if f >= SCHLUSS or f < ZWEITE else "auf", mund="lacht" if f < ZWEITE or f >= HEULT else "")
    # der Hund: sitzt rechts, schaut der Pfeife nach, setzt sich in die Lücke
    if f < HUNDGEHT:
        hund(b, 58, 13, f, "sitzt", True)
    elif f < SITZT:
        p = (f - HUNDGEHT) / (SITZT - HUNDGEHT)
        hund(b, wegpunkt(f, ((HUNDGEHT, 58), (SITZT, 48))), 13 - round(p) - round(2 * math.sin(math.pi * p)), f, "sitzt", True)
    else:
        heult = HEULT <= f < HEULT + 20 or SCHLUSS <= f < SCHLUSS + 26
        hund(b, 48, 12, f, "heult" if heult else "sitzt", links=not heult and f < ZWEITE, froh=f >= SCHLUSS + 26)
    zeichen(b, f, "ausruf", PLOPP + 2, 16, 14, 0, (255, 220, 50))
    zeichen(b, f, "frage", TRAURIG + 2, 20, 44, 3, (255, 220, 50))
    if f >= SCHLUSS + 10:
        herzchen(b, 13, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 194)
