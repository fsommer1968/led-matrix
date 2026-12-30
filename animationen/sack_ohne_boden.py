"""Der Weihnachtsmann sucht das letzte Geschenk ganz unten im Sack, beugt sich tiefer und tiefer hinein, zappelt mit den Beinen und ist verschwunden. Da wird drüben an der Wäscheleine die kleine Ringelsocke dicker und dicker, die Leine reißt, und oben schaut sein Kopf mit der roten Mütze heraus, er gibt der Maus das Päckchen, und plopp, steht er selbst wieder daneben."""
from szene import szene
from _form import mal
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zimmer, zu

NAME = "sack_ohne_boden"
TITEL = "Der Sack ohne Boden"
MODELL = "Opus 5.6"

WAND = (30, 84, 122)
ROT = (240, 36, 54)
SACK, SACK_D, SACK_H, INNEN = (196, 134, 70), (150, 94, 46), (236, 184, 116), (60, 26, 40)
GRUEN, GOLD = (40, 180, 100), (255, 212, 60)
KOPF = ["...rrr...", "..rrrrrw.", ".rrrrrrww", ".wwwwwww.", ".hhhhhhh.", ".hkhhhkh.", ".wwnnnww.", ".wwwwwww.", "..wwwww.."]
MAUS = ["...aa......", "..aaaa.b...", "..aaaabbb..", "...aabbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "a.bbbbbb...", ".aabb.bb..."]
MF = {"a": (255, 130, 170), "b": (206, 210, 234), "k": DUNKEL, "d": (110, 100, 150), "m": (150, 30, 90), "w": WEISS}
SACKX, SOCKX, MX = 12, 40, 57
SUCHT, BUECKT, ZAPPELT, WEG, RUTSCHT = 14, 42, 56, 88, 97
BEULT, SCHAUT, GIBT, HAT, PLOPP, STEHT, ENDE = 106, 130, 156, 170, 184, 198, 250


def santa(b, x, y, f, augen="auf", mund="zu", geht=False, arme="", blick=0):
    """Weihnachtsmann von vorn, 9 bis 11 breit und 14 hoch, Füße auf Zeile y; geht = Beine geschlossen."""
    x, y = round(x), round(y)
    for s in (-1, 1):                                    # Beine und Stiefel
        b.rechteck(x + s * 2 - 1, y - 1, 2 + (s > 0), 1, ROT)
        b.rechteck(x + s * 2 - 1 - (s < 0), y, 3, 1, DUNKEL)
    if geht:
        b.rechteck(x - 1, y - 1, 3, 1, ROT)
        b.rechteck(x - 1, y, 3, 1, DUNKEL)
    for k, h in enumerate((4, 5, 5, 5)):
        b.rechteck(x - h, y - 5 + k, 2 * h + 1, 1, ROT if k != 2 else DUNKEL)
    b.rechteck(x - 1, y - 3, 3, 1, (255, 206, 40))
    b.rechteck(x, y - 5, 1, 2, WEISS)
    santakopf(b, x, y - 5, f, augen, mund, blick)
    if arme == "hoch":
        for s in (-1, 1):
            b.rechteck(x + s * 5 - (s < 0), y - 7, 2, 3, ROT)
            b.rechteck(x + s * 5 - (s < 0), y - 9, 2, 2, WEISS)


def santakopf(b, x, unten, f, augen="auf", mund="zu", blick=0, zeilen=9):
    """Kopf mit Mütze und Bart, 9 breit und 9 hoch; zeilen = nur so viele Zeilen von oben."""
    z = list(KOPF)
    if augen == "zu" or augen == "auf" and zu(f, 54, 10) or augen == "froh" and (f // 9) % 2:
        z[5] = ".hdhhhdh."
    elif blick > 0:
        z[5] = ".hhkhhhk."
    elif blick < 0:
        z[5] = ".khhhkhh."
    if mund == "lacht":
        z[7] = ".wwmmmww."
    elif mund == "o":
        z[7] = ".wwwmwww."
    b.figur(x - 4, unten - 8, z[:zeilen], {"r": ROT, "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (255, 130, 120), "m": (150, 20, 50), "d": (170, 110, 90)})


def sack(b, vorn, beult=0):
    """Großer offener Sack: hinten die dunkle Öffnung mit dem Rand, vorn der hängende Rand und der dicke, unten schattige Bauch."""
    x = SACKX
    if not vorn:
        b.rechteck(x - 5, 5, 11, 4, INNEN)
        return
    for q in range(-6, 7):                               # der Rand hängt in der Mitte durch
        y = 5 if abs(q) >= 6 else 6 if abs(q) == 5 else 7 if abs(q) >= 3 else 8
        b.rechteck(x + q, y, 1, 2, SACK_H)
        b.rechteck(x + q, y + 2, 1, 10 - y, SACK)
    for y, h in ((8, 5), (9, 7), (10, 8), (11, 8), (12, 8), (13, 7)):
        w = beult if 9 <= y <= 12 else 0
        for q in range(-h - (w < 0), h + 1 + (w > 0)):
            if y >= 9 + (abs(q) < 3) or abs(q) > 6:
                b.setze(x + q, y, SACK_D if y == 13 or q >= h - 1 and y > 9 else SACK)
    for q, y in ((-4, 9), (-5, 10), (4, 9), (4, 10)):    # zwei kleine Falten unter dem Rand
        b.setze(x + q, y, SACK_D)


GEBUECKT = ["....rrrrrr.....", "...rrrrrrrrr...", "..rrrrrrrrkkr..", "..rrrrrrrkkrrr.", "...ww.rrrrrrrw.", ".......rrrrrw..", "........ddddd..", "........dd.dd..", "........dd.dd..", ".......kkk.kkk."]


def beugt(b, f):
    """Er beugt sich über den Rand, und der Kopf mit der Mütze taucht tiefer und tiefer in den Sack."""
    b.figur(15, 4, GEBUECKT, {"r": ROT, "k": DUNKEL, "w": WEISS, "d": ROT})
    z = ["..rrr....", "wrrrrr...", "wwrrrrww.", "...hhhww.", "..khhhww.", "..nhhwww.", "...wwww.."]
    b.figur(11, round(wegpunkt(f, ((BUECKT, 0), (BUECKT + 6, 1), (ZAPPELT, 4)))), z, {"r": ROT, "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (255, 130, 120)})


def beine(b, x, tief, f):
    """Kopfüber im Sack: nur die Hose und die zappelnden Stiefel schauen heraus; tief = Zeile der Sohlen."""
    q = (f // 3) % 2
    for s in (-1, 1):
        oben = tief + (1 if (s > 0) == bool(q) else 0)
        bx = x + s * 2 - (s < 0)
        b.rechteck(bx, oben + 2, 2, max(0, 7 - oben), ROT)
        b.rechteck(bx, oben, 2, 2, DUNKEL)
        b.setze(bx - 1, oben, DUNKEL)                    # beide Stiefelspitzen zeigen nach links


LEINE = (226, 216, 196)
SOCKE = (["...yyyyy", "...yyyyy", "...gggg.", "...wwww.", "...gggg.", "...wwww.", ".gggggg.", "yyggggg.", ".yyggg.."],
         ["...yyyyyyyyy", "...yyyyyyyyy", "....ggggggg.", "....wwwwwww.", "....ggggggg.", "....wwwwwww.", "..ggggggggg.", "yyggggggggg.", ".yygggggggg."],
         ["......yyyyyyyyyyy", "......yyyyyyyyyyy", "......ggggggggggg", "......wwwwwwwwwww", ".yyggggggggggggyy", "yyyggggggggggggyy"])


def socke(b, art, oben):
    """Geringelte Socke mit goldenem Bund und goldener Spitze, der Fuß zeigt nach links; art: 0 winzig, 1 ausgebeult, 2 so weit, dass ein Kopf herausschauen kann."""
    b.figur(SOCKX - (5, 7, 11)[art], oben, SOCKE[art], {"y": GOLD, "g": GRUEN, "w": WEISS})


def paket(b, x, y):
    """Päckchen, 5 breit und 5 hoch mit Schleife, Mitte bei x, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 3, 5, 4, (236, 60, 190))
    b.rechteck(x, y - 3, 1, 4, (255, 240, 120))
    b.setze(x - 1, y - 4, (255, 240, 120))
    b.setze(x + 1, y - 4, (255, 240, 120))


def maus(b, x, y, f, augen="auf", maul="zu", links=True):
    z = list(MAUS)
    if augen == "zu" or augen == "auf" and zu(f, 50, 30) or augen == "froh" and (f // 9) % 2:
        z[3] = "...aabbdbb."
    if maul == "o":
        z[5] = "..bbbbbbm.."
    mal(b, x + 0.5, y, z, MF, links)


def extra(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 96, 60), (110, 58, 50))
    b = bild
    # der Sack und wer darin steckt
    sack(b, False)
    if f < BUECKT:
        such = SUCHT <= f
        x = wegpunkt(f, ((SUCHT, 27), (SUCHT + 10, 25)))
        santa(b, x, 13, f, blick=-1 if such else 0, mund="o" if f > SUCHT + 18 else "zu")
        if such:                                         # der Arm wühlt im Sack
            q = (f // 4) % 2
            b.rechteck(round(x) - 7, 7, 4, 2, ROT)
            b.rechteck(round(x) - 9, 6, 3, 2, ROT)
            b.rechteck(round(x) - 12, 5 + q, 4, 2, ROT)
    elif f < ZAPPELT:                                    # er beugt sich hinein, tiefer und tiefer
        beugt(b, f)
    elif f < RUTSCHT:
        beine(b, SACKX, round(wegpunkt(f, ((ZAPPELT, 1), (WEG, 1), (RUTSCHT, 11)))), f)
    sack(b, True, ((f // 3) % 2) * 2 - 1 if ZAPPELT <= f < RUTSCHT + 6 else 0)
    # die Socke hängt an der Leine und wird immer dicker
    haengt = f < SCHAUT - 6
    dehnt = f >= BEULT and (f >= BEULT + 14 or (f // 3) % 2)
    for x in (33, 48):                                   # zwei Haken an der Wand
        b.rechteck(x, 0, 2, 2, (255, 170, 70))
    if haengt:
        for x in range(35, 48):
            b.setze(x, 1 + (x <= 46) + (dehnt and 36 <= x <= 44), LEINE)
        socke(b, 1 if dehnt else 0, 4 if dehnt else 3)
        for x in ((SOCKX - 4, SOCKX + 4) if dehnt else (SOCKX - 2, SOCKX + 2)):
            b.rechteck(x, 2 + dehnt, 1, 2, (255, 120, 60))         # Wäscheklammern
    else:                                                # sie ist zu schwer: die Leine reißt, die Enden baumeln
        w = (f // 4) % 2 if f < SCHAUT + 10 else 0
        for x, s in ((34, 1), (48, -1)):
            b.rechteck(x, 2, 1, 1, LEINE)
            b.rechteck(x + s * w, 3, 1, 1, LEINE)
        if f < SCHAUT or f >= PLOPP:
            socke(b, 1, 5)
        else:
            socke(b, 2, 8)
    if SCHAUT <= f < PLOPP:                              # erst die Mütze, dann das Gesicht
        hoch = min(9, 1 + (f - SCHAUT) // 2)
        santakopf(b, SOCKX, 17 - hoch, f, blick=-1 if SCHAUT + 18 <= f < SCHAUT + 24 else 1 if f >= SCHAUT + 24 else 0, mund="lacht" if f >= GIBT - 4 else "zu", zeilen=hoch)
    # die Maus und ihr Päckchen
    froh = f >= HAT + 6
    maus(b, MX, 13 - ((f // 5) % 2 if froh else 0), f, augen="froh" if froh else "auf", maul="o" if BEULT <= f < GIBT else "zu")
    if GIBT <= f:
        q = wegpunkt(f, ((GIBT, 0), (GIBT + 6, 0.4), (HAT, 1)))
        px, py = SOCKX + 8, 8 + 5 * max(0, q - 0.4) / 0.6
        if f < HAT + 4:                                  # sein Arm reicht es ihr
            b.rechteck(SOCKX + 6, 9, 2, 2, ROT)
        paket(b, px, py)
    if PLOPP <= f:                                       # plopp, da steht er
        x = wegpunkt(f, ((PLOPP, 36), (STEHT, 25)))
        santa(b, x, 13, f, augen="froh" if f >= STEHT + 6 else "auf", mund="lacht", geht=f < STEHT, blick=1 if f < STEHT + 6 else 0, arme="hoch" if f >= STEHT + 6 and (f // 7) % 2 else "")
        if f >= STEHT + 8:
            herzchen(b, 54, (f // 9) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 200)
