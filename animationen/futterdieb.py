"""Die Meise pickt im Futterhaus, da springt das Eichhörnchen herein, verjagt sie und stopft sich alle Körner in die Backen, bis sie dick wie Bälle sind, und die Meisen schimpfen vom Ast. Beim Heimweg ist es viel zu schwer, plumpst in den Schnee, und alle Körner fliegen ihm wieder aus den Backen, da essen sie zusammen."""
from szene import szene
from _form import mal, oval, zeichen
from _gestalten import huepft, wurf
from _krimskrams import schneestaub, wegpunkt
from _neubau import DUNKEL, WEISS, tag
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "futterdieb"
TITEL = "Das Eichhörnchen im Futterhaus"
MODELL = "Opus 5.6"

ROT, HOLZ, HOLZ_H = (214, 44, 60), (150, 84, 52), (206, 130, 74)
KORN, KORN_D = (255, 206, 50), (206, 112, 24)
WEG, SPRINGT, FRISST, SCHAUT, WEITER, SATT, GEHT, FAELLT, PLUMPS, LEER, KOMMEN, DA, FROH, ENDE = 32, 34, 52, 74, 86, 106, 126, 136, 142, 150, 172, 186, 196, 230
HX, HY = 11, 10                                         # so sitzt das Eichhörnchen im Futterhaus
VX = 19                                                 # voll gefressen sitzt es hier
LX, PX = 36, 39                                         # so sitzt es im Schnee, von der Seite und beim Plumps von vorn
HORN = ["..tt.......", ".tttt..o.o.", ".ttttt.ooo.", ".tttt..okoo", "..ttt..oooo", "...ttooow..", "...toooww..", "....ooow...", "....oo.oo.."]
# von vorn, die Backen mittel und ganz voll
MITTEL = ["..tttt............", ".ttttt.o....o.....", "ttttttoooooooo....", "ttttttokooooko....", "ttttttooonnooo....", ".ttttwwoozzooww...", "..tttwwwoooowww...", "...tttoooooooo....", "......ooo..ooo...."]
VOLL = ["..tttt............", ".ttttt.o....o.....", "ttttttoooooooo....", "ttttttokooooko....", "tttwwwooonnooowww.", "ttwwwwwoozzoowwwww", "ttwwwwwoooooowwwww", ".ttwwwoooooooowww.", "..tt..ooo..ooo...."]
SPUCKT = ["..tttt............", ".ttttt.o....o.....", "ttttttoooooooo....", "ttttttekooooke....", "ttttttoooooooo....", ".tttttooonnooo....", "..ttt.ooonnooo....", "...tttoooooooo....", "......ooo..ooo...."]
HF = {"t": (196, 70, 30), "o": (244, 124, 40), "w": (255, 226, 190), "k": DUNKEL, "d": (150, 60, 24), "n": (120, 40, 50), "z": WEISS, "e": WEISS}
MEISE = ["...bbb..", "..wwkwo.", ".bbwwy..", "bbbyyyy.", "b.byyy..", "...l.l.."]
MF = {"b": (30, 84, 214), "w": WEISS, "k": DUNKEL, "o": (255, 130, 30), "y": (255, 224, 50), "l": (90, 50, 60)}
# wohin die Körner fliegen: (Spalte, Zeile, Wurfhöhe)
KOERNER = ((9, 10, 3), (52, 13, 1), (13, 10, 3), (42, 13, 0.5), (17, 10, 2), (21, 10, 1), (25, 10, 1))


def meise(b, x, y, f, links=False, schimpft=False, fliegt=False, pickt=False, versatz=0, froh=False):
    """Blaumeise, 8 breit und 6 hoch, schaut nach rechts."""
    z = list(MEISE)
    if schimpft:                                        # Schnabel weit offen
        z[0], z[2], z[3] = "...bbb.o", ".bbwwyo.", "bbbyyy.o"
    if zu(f, 50, 16 + versatz) and not schimpft or froh and ((f + versatz) // 9) % 2:
        z[1] = "..wwbwo."
    if pickt:
        z = ["........", "........", ".bbbbb..", "bbbbwwk.", "b.byywwo", "...l.l.o"]
    if fliegt:
        z[5] = "........"
        if (f // 2) % 2:
            z[1], z[2], z[3] = "bbwwkwo.", "bbbwwy..", ".bbyyyy."
    mal(b, x, y, z, MF, links)


def horn(b, x, y, f, art="seite", backe=0.0, kaut=False, augen="auf"):
    """Eichhörnchen, 9 hoch; art: seite (11 breit), mittel, voll, spuckt (von vorn, 18 breit); backe 0 bis 1 = Beule in der Seitenansicht."""
    z = list({"seite": HORN, "mittel": MITTEL, "voll": VOLL, "spuckt": SPUCKT}[art])
    if augen == "zu" or augen == "auf" and zu(f, 48, 14) or augen == "froh" and (f // 9) % 2:
        z[3] = z[3].replace("k", "d")
    x, y = round(x), round(y)
    if art != "seite":
        if art == "mittel" and (f // 3) % 2:            # er mampft
            z[5] = ".ttttwwooooooww..."
        mal(b, x + 1, y, z, HF)
        return
    mal(b, x + 0.5, y, z, HF)
    if backe > 0.1:
        r = 0.9 + 1.1 * backe
        oval(b, x + 3.6, y - 3.4, r, r, HF["w"])
        b.setze(x + 3, y - 5, HF["d"] if augen == "zu" else DUNKEL)
    if kaut:                                            # die Pfote schaufelt
        b.rechteck(x + 5 + (f // 3) % 2, y - 1, 2, 1, HF["o"])


def futterhaus(b, menge):
    """Pfahl, Boden und Körnerberg (menge 1 bis 0); das Dach kommt davor."""
    for x in (4, 30):
        b.rechteck(x, 3, 1, 8, HOLZ_H)
    b.rechteck(2, 11, 31, 1, HOLZ_H)
    b.rechteck(16, 12, 3, 2, HOLZ)
    n = round(12 * menge)
    for r, (x0, lang) in enumerate(((17, 12), (19, 8), (21, 4))):
        for x in range(max(x0, 29 - n + r), x0 + lang):
            b.setze(x, 10 - r, KORN_D if (x * 2 + r) % 5 == 0 else KORN)


def dach(b):
    b.rechteck(12, 0, 11, 1, WEISS)
    b.rechteck(7, 1, 21, 1, WEISS)
    b.rechteck(11, 1, 13, 1, ROT)
    b.rechteck(2, 2, 31, 1, WEISS)
    b.rechteck(6, 2, 23, 1, ROT)


def baum(b):
    """Kahler Baum am rechten Rand mit dem Ast der Meisen."""
    b.rechteck(62, 0, 2, 14, HOLZ)
    b.rechteck(43, 7, 19, 1, HOLZ)


def korn(b, x, y):
    b.rechteck(round(x), round(y) - 1, 2, 2, KORN)
    b.setze(round(x) + 1, round(y), KORN_D)


def extra(bild, f, leer):
    tag(bild, leer)
    for e in (bild, leer):
        baum(e)
        futterhaus(e, 1.0 if e is leer else 1 - min(1, max(0, (f - FRISST) / (SATT - FRISST))))
    dach(leer)
    b = bild
    # das Eichhörnchen springt herein, stopft sich voll, plumpst hinunter
    if SPRINGT <= f < GEHT:
        x = wegpunkt(f, ((SPRINGT, -8), (SPRINGT + 12, HX)))
        if f >= FRISST:                                 # es rückt dem Körnerberg nach
            x = max(HX, 23 - round(12 * (1 - min(1, (f - FRISST) / (SATT - FRISST)))))
        if f >= SATT:
            horn(b, VX, HY, f, "voll")
        elif SCHAUT <= f < WEITER:
            horn(b, x, HY, f, "mittel")
        else:
            horn(b, x, HY, f, backe=max(0, (f - FRISST) / (SCHAUT - FRISST)) if f < SCHAUT else 1, kaut=f >= FRISST)
    elif GEHT <= f < PLUMPS + 4:
        x = wegpunkt(f, ((GEHT, VX), (FAELLT, 30), (PLUMPS, PX)))
        y = HY + 3 * min(1, max(0, (f - FAELLT - 2) / 4))
        horn(b, x, y, f, "voll", augen="zu" if f >= PLUMPS else "auf")
    elif PLUMPS + 4 <= f < LEER + 6:
        horn(b, PX, 13, f, "spuckt")
    elif f >= LEER + 6:
        horn(b, LX, 13 - (huepft(f, 1, 9) if f >= FROH else 0), f, augen="froh" if f >= FROH else "auf")
    # beim Aufprall platzen die Körner aus beiden Backen und bleiben liegen
    for k, (x, y, hoch) in enumerate(KOERNER):
        u = (f - PLUMPS - 4 - k // 2) / 16
        if u > 0:
            korn(b, *wurf(min(1, u), PX + 6 if x > PX else PX - 3, 10, x, y, hoch))
    schneestaub(b, PX, 13, f - PLUMPS, 6, WEISS, 7)
    dach(b)
    # die Meisen: eine wird verjagt, beide schimpfen, am Ende kommen sie herunter
    boese = FRISST + 4 <= f < PLUMPS + 2
    if f < WEG:
        meise(b, 11, 10, f, pickt=(f // 7) % 3 == 1)
    elif f < FRISST + 2:
        x = 11 + (48 - 11) * (f - WEG) / (FRISST + 2 - WEG)
        meise(b, x, 8 if x < 36 else 6, f, fliegt=True)
    for k, ax in enumerate((48, 58)):
        los, an = KOMMEN + 5 * k, DA + 2 * k
        if k == 0 and f < FRISST + 2:
            continue
        if f < los:
            schrei = boese and (f // 6 + k) % 2 == 0
            meise(b, ax, 6 - schrei, f, True, schimpft=schrei, versatz=9 * k)
        elif f < an:
            meise(b, ax, 6 + 7 * (f - los) / (an - los), f, True, fliegt=True)
        else:
            meise(b, ax, 13, f, True, pickt=((f + 5 * k) // 7) % 3 == 1, versatz=9 * k)
    if boese and (f // 6) % 2 == 0:
        zeichen(b, f, "ausruf", 0, 999, 40, 0, ROT)
    if f >= FROH:
        herzchen(b, 42, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 204)
