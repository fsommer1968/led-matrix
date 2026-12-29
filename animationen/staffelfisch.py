"""Drei Pinguine laufen Staffel, und der Stab ist ein dicker Fisch, doch jeder beißt unterwegs davon ab, der zweite bekommt nur noch einen halben Fisch und der dritte die blanke Gräte. Weinend läuft er damit durchs Ziel, und dort wartet als Preis ein Fisch, der größer ist als alle drei."""
import math

from szene import szene
from _form import mal, zeichen
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "staffelfisch"
TITEL = "Der Staffelfisch"
MODELL = "Opus 5.6"

BERG = (160, 206, 252)
KOPF = ["..kkkk...", ".kkkkkk..", ".kkwwwk..", ".kkwwew..", ".kkwwewyy", ".kkkwwwyy"]
RUMPF = ["..ssssss..", "..kkwwww..", ".kkkwwwww.", ".kkkwwwww.", "..kkwwwww.", "...yy.yyy."]
PF = {"k": (28, 42, 134), "w": WEISS, "e": DUNKEL, "y": (255, 206, 40), "z": (112, 112, 164)}
SCHALE = ((236, 40, 66), (40, 180, 90), (190, 80, 240))

FISCH = ["oo...ooooo...", "ooo.oooooooo.", ".ooooooooowko", "ooo.oohhhhoo.", "oo...hhhhh..."]
HALB = ["oo..w.w.oo...", "ooo.w.w.oooo.", ".oowwwwwoowko", "ooo.w.w.hhoo.", "oo..w.w.hh..."]
GRAETE = ["oo..w.w.w....", "ooo.w.w.w.oo.", ".oowwwwwwwwko", "ooo.w.w.w.oo.", "oo..w.w.w...."]
FF = {"o": (255, 122, 24), "h": (255, 196, 90), "w": (212, 226, 255), "k": DUNKEL, "b": (236, 40, 90), "B": (255, 130, 170), "d": (206, 80, 10), "m": (150, 40, 20)}
PREIS = [
    "...........ooooooo.......oo",
    ".......ooooooooooooo....ooo",
    ".....oooooooooooooooo..oooo",
    "...oooooooooooooooooooooooo",
    "..oooowkoooooooooooooooooo.",
    ".oooookkoooooooooooooooooo.",
    ".ooooooooooooooooooooooo...",
    "oddooooooooooohhhoooooooooo",
    ".oooooohhhhhhhhhhhoooooooo.",
    "..oohhhhhhhhhhhhhhhhoo.oooo",
    "....hhhhhhhhhhhhhhhh....ooo"]

LOS, BISS1, SATT1, DA1, NIMMT1, DREHT1 = 8, 22, 42, 58, 66, 76
BISS2, SATT2, DA2, NIMMT2, SCHOCK, DREHT2 = 92, 112, 126, 134, 140, 158
ZIEL, SIEHT, KOMMEN, DA3, ENDE = 194, 198, 210, 225, 254
X1, X2, X3, XZ, XP = 12, 94, 180, 236, 258               # Start, die beiden Wartenden, im Ziel, der Preis
D = 24                                                   # so weit stehen zwei bei der Übergabe auseinander


def pinguin(b, x, y, f, schal, links=False, geht=False, kopf=(0, 0), augen="auf", schnabel="zu", traegt=False, fluegel="", versatz=0):
    """Pinguin von der Seite, 10 breit und 13 hoch, schaut nach rechts; kopf = Versatz des Kopfs; traegt = ein Flügel nach vorn gestreckt."""
    x, y, s = round(x), round(y), -1 if links else 1
    r = list(RUMPF)
    if geht:
        r[-1] = ("...yyy....", "..yy..yy..", "...yyyy...", ".yy...yyy.")[(f // 2) % 4]
    fb = {**PF, "s": schal}
    if kopf[0] > 0:                                      # der Schal rutscht mit
        r[0] = "..." + r[0][2:-1]
    mal(b, x, y, r, fb, links)
    if traegt:
        b.rechteck(min(x + s, x + 3 * s), y - 4, 3, 2, PF["k"])
        b.rechteck(min(x + 3 * s, x + 6 * s), y - 3, 4, 2, PF["k"])
    k = list(KOPF)
    if schnabel == "auf":
        k[3], k[4], k[5] = ".kkwwewyy", ".kkwwew..", ".kkkwwwyy"
    if augen == "zu" or augen == "auf" and zu(f, 50, 12 + versatz):
        k[3], k[4] = k[3].replace("e", "w"), k[4].replace("wwew", "wzzw")
    elif augen == "weit":
        k[2] = ".kkwwew.."
    elif augen == "unten":
        k[3], k[4] = k[3].replace("e", "w"), k[4]
        k[5] = ".kkkwewyy"
    mal(b, x - (0.5 * s) + kopf[0] * s + (0 if s > 0 else 0), y - 6 + kopf[1], k, fb, links)
    if fluegel == "hoch":                                # er flattert vor Freude
        b.rechteck(x + 3, y - 4 - (f // 3) % 2, 3, 2, PF["k"])
    elif fluegel == "bauch":                             # er reibt sich den Bauch
        b.rechteck(x + s * (0 + (f // 4) % 2) - (s < 0) * 3, y - 3, 4, 1, PF["k"])


def fisch(b, links_, y, art, f=0):
    """Der Fisch, 13 breit und 5 hoch, linke Spalte links_, unterste Zeile y; der Kopf zeigt immer nach rechts."""
    b.figur(round(links_), round(y) - 4, {0: FISCH, 1: HALB, 2: GRAETE}[art], FF)


def kruemel(b, x, y, f):
    """Beim Beißen fliegen kleine Stücke davon."""
    for k in range(4):
        u = (f + 3 * k) % 12
        b.setze(x + 2 + (k + 1) * u * 0.35, y - 2.6 * math.sin(math.pi * u / 12) + u * 0.3, FF["o"] if k % 2 else FF["h"])


def bogen(b, x):
    """Das Ziel: zwei rote Pfosten und darüber ein Band mit Schachbrettmuster."""
    for q in (x, x + 16):
        b.rechteck(q, 0, 2, 14, (236, 40, 66))
    for q in range(8):
        for r in (0, 1):
            b.rechteck(x + 2 * q + 1, r, 2, 1, WEISS if (q + r) % 2 else DUNKEL)


def lauf(f):
    """(Nummer des Läufers, sein Ort in der Welt)."""
    if f < DREHT1:
        return 0, wegpunkt2(f, LOS, DA1, X1, X2 - D)
    if f < DREHT2:
        return 1, wegpunkt2(f, DREHT1 + 6, DA2, X2, X3 - D)
    return 2, wegpunkt2(f, DREHT2 + 6, ZIEL, X3, XZ - 11) if f < KOMMEN else wegpunkt2(f, KOMMEN, KOMMEN + 6, XZ - 11, XZ)


def wegpunkt2(f, t0, t1, a, z):
    p = min(1, max(0, (f - t0) / (t1 - t0)))
    return a + (z - a) * p


def kamera(f):
    return wegpunkt(f, ((LOS, 0), (DA1, X2 - D - 14), (DREHT1, X2 - D - 14), (DA2, X3 - D - 14), (DREHT2, X3 - D - 14), (ZIEL, XZ - 30), (KOMMEN + 4, XZ - 27)))


def esser(b, x, f, nr, schal, t0, t1, art):
    """Läuft mit dem Fisch, beißt zwischen t0 und t1 dreimal zu; art = so sieht der Fisch vorher aus."""
    if t0 <= f < t1:
        u = f - t0
        nah = min(1, u / 4, (t1 - f) / 4)
        beisst = (u // 3) % 2 == 1 and nah == 1
        fisch(b, x + 6 - (5 + nr) * nah, 11, art + (u >= (t1 - t0) * 0.55), f)
        pinguin(b, x, 13, f, schal, geht=True, kopf=(2 if beisst else 1, 1 if beisst else 0), schnabel="zu" if beisst else "auf", traegt=True)
        if nah == 1:
            kruemel(b, x + 9, 6, f)
    else:
        fisch(b, x + 6, 11, art + (f >= t1), f)
        satt = t1 <= f < t1 + 10
        pinguin(b, x, 13, f, schal, geht=True, augen="froh" if satt else "auf", traegt=True)


def extra(bild, f, leer):
    s = round(kamera(f))
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHNEE)
    b = bild
    for k in range(4):                                   # Eisberge in der Ferne, ziehen halb so schnell vorbei
        m = 40 + 60 * k - s // 2
        if -8 < m < 72:
            for r, h in enumerate((0, 2, 3, 5)):
                b.rechteck(m - h, 10 + r, 2 * h + 1 + (r > 1), 1, BERG)
    for q in range(-(s % 32), 64, 32):                   # Riefen im Eis
        b.rechteck(q, 15, 16, 1, SCHATTEN)
    bogen(b, 191 - s)
    if XP - s < 80:
        b.rechteck(XP - 13 - s, 13, 27, 1, (236, 240, 255))      # er liegt auf einer Silberplatte
        b.rechteck(XP - 14 - s, 12, 29, 1, (176, 186, 220))
        b.figur(XP - 13 - s, 2, PREIS, FF)
        b.rechteck(XP + 1 - s, 2, 2, 11, FF["b"])        # das Geschenkband mit der Schleife
        b.figur(XP - 2 - s, 0, ["bbb..bbb", ".bbbbbb.", "bb.bb.bb"], FF)
    nr, x = lauf(f)
    x -= s
    # die Wartenden und die, die schon gelaufen sind
    if f >= DREHT1 and f < DREHT2:
        q = X2 - D - s
        if q > -8:
            pinguin(b, q, 13, f, SCHALE[0], augen="froh", fluegel="bauch")
    if f < DREHT1 and X2 - s < 72:
        warten(b, X2 - s, f, 1, DA1, NIMMT1, 1)
    if DREHT1 <= f < DREHT2 and X3 - s < 72:
        warten(b, X3 - s, f, 2, DA2, NIMMT2, 2)
    if DREHT2 <= f < KOMMEN:
        q = X3 - D - s
        if q > -8:
            pinguin(b, q, 13, f, SCHALE[1], augen="froh", fluegel="bauch")
    # der Läufer
    if nr == 0:
        if f < LOS:
            fisch(b, x + 6, 11, 0)
            pinguin(b, x, 13, f, SCHALE[0], traegt=True)
        elif f < DA1:
            esser(b, x, f, 0, SCHALE[0], BISS1, SATT1, 0)
        else:
            if f < NIMMT1:
                fisch(b, x + 6, 11, 1)
            pinguin(b, x, 13, f, SCHALE[0], traegt=f < NIMMT1, augen="froh" if f >= NIMMT1 else "auf", fluegel="bauch" if f >= NIMMT1 + 2 else "")
    elif nr == 1:
        if f < DREHT1 + 6:
            p = (f - DREHT1) / 6
            fisch(b, x - 18 + 24 * p, 11, 1)
            pinguin(b, x, 13, f, SCHALE[1], links=p < 0.4)
        elif f < DA2:
            esser(b, x, f, 1, SCHALE[1], BISS2, SATT2, 1)
        else:
            if f < NIMMT2:
                fisch(b, x + 6, 11, 2)
            pinguin(b, x, 13, f, SCHALE[1], traegt=f < NIMMT2, augen="froh" if f >= NIMMT2 else "auf", fluegel="bauch" if f >= NIMMT2 + 2 else "")
    else:
        if f < DREHT2 + 6:
            p = (f - DREHT2) / 6
            fisch(b, x - 18 + 24 * p, 11, 2)
            pinguin(b, x, 13, f, SCHALE[2], links=p < 0.4, augen="zu")
        elif f < SIEHT:
            fisch(b, x + 6, 11, 2)
            pinguin(b, x, 13, f if (f // 2) % 2 else f, SCHALE[2], geht=f < ZIEL, traegt=True, augen="zu", schnabel="auf" if (f // 6) % 2 else "zu")
            traene(b, x, f)
        else:
            froh = f >= SIEHT + 12
            if f < SIEHT + 12:                           # vor Staunen wirft er die Gräte in die Luft
                fisch(b, x + 6, 11 - 1.4 * (f - SIEHT), 2)
            y = 13 - (round(2 * abs(math.sin((f - SIEHT - 12) * math.pi / 9))) if froh else 0)
            pinguin(b, x, y, f, SCHALE[2], augen="froh" if froh else "weit", schnabel="auf", geht=KOMMEN <= f < KOMMEN + 6, fluegel="hoch" if froh and f >= KOMMEN + 6 else "")
    if f >= KOMMEN:                                      # die anderen beiden kommen auch
        for k, (ziel, schal) in enumerate(((XZ - 22, SCHALE[0]), (XZ - 11, SCHALE[1]))):
            q = wegpunkt2(f, KOMMEN, DA3 - 3 * k, ziel - 26, ziel) - s
            da = f >= DA3
            y = 13 - (round(2 * abs(math.sin((f - KOMMEN + 3 + 3 * k) * math.pi / 9))) if da else 0)
            pinguin(b, q, y, f, schal, geht=not da, augen="froh" if da else "auf", schnabel="auf" if da else "zu", fluegel="hoch" if da else "", versatz=9 * k)
    zeichen(b, f, "frage", NIMMT1 - 4, 14, X2 - 14 - s, 1, (255, 60, 60))
    zeichen(b, f, "ausruf", SIEHT + 7, 9, XZ + 1 - s, 3, (236, 40, 66))


def warten(b, x, f, nr, da, nimmt, art):
    """Der nächste Läufer schaut dem Fisch entgegen, streckt den Flügel aus und nimmt ihn."""
    streckt = f >= da - 10
    traurig = nr == 2 and f >= SCHOCK
    if f >= nimmt:
        fisch(b, x - 18, 11, art)
    y = 13 - (1 if f < da and (f // 4) % 2 else 0)
    pinguin(b, x, y, f, SCHALE[nr], links=True, traegt=streckt, augen=("zu" if f >= SCHOCK + 8 else "unten") if traurig else "weit" if f >= da else "auf", schnabel="auf" if f >= nimmt and (not traurig or (f // 6) % 2) else "zu")
    if traurig and f >= SCHOCK + 8:
        traene(b, x, f)


def traene(b, x, f):
    """Dicke helle Tränen spritzen in Bögen nach beiden Seiten vom Kopf weg."""
    for k in range(4):
        q = (f + 4 * k) % 16 / 16
        px = x + (4 + 5 * q if k % 2 else -5 - 5 * q)
        b.rechteck(round(px), round(5 - 12 * q * (1 - q) + 5 * q * q), 1, 2, (224, 246, 255))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 206)
