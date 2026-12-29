"""In der Silvesternacht schläft der Schneemann im Stehen, da kracht die erste Rakete, er reißt die Augen auf, und dann tanzt er mit dem Kind Hand in Hand unter dem Feuerwerk, und der Hut fliegt ihm fast davon. Als die letzte Rakete verglüht ist, steht er wieder still und schläft, als wäre nichts gewesen, nur der Hut sitzt schief, und als das Kind sich wundert und geht, zwinkert er."""
import math

from szene import schnarchen, szene
from _form import zeichen
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS, kind
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import aufstieg, feuerblume

NAME = "schneemann_tanzt"
TITEL = "Der Schneemann tanzt"
MODELL = "Opus 5.6"

HIMMEL, WALD, SCHNEE_ = (18, 28, 96), (30, 84, 140), (150, 176, 240)
RUMPF = [".wwwwwkwwwww.", "wwwwwwwwwwwwu", "wwwwwwkwwwwuu", ".wwwwwwwwuuu."]
KOPF = [".wwwwwww.", "wwwwwwwww", "wwwwwwwww", "wwwwwwwww", "wwwwwwwww", ".wwwwwww."]
HUT = ["..hhhhhhh..", "..hhhhhhh..", "..rrrrrrr..", "hhhhhhhhhhh"]
SM = {"w": WEISS, "u": (206, 218, 255), "k": DUNKEL, "h": (120, 84, 220), "r": (255, 206, 50), "o": (255, 130, 30), "s": (240, 50, 70)}
ARM, MUND, LID = (206, 132, 76), (214, 60, 96), (104, 96, 156)
JACKE = (240, 96, 40)
KF = {"m": (40, 180, 110), "w": (255, 206, 50), "s": (255, 206, 50), "j": JACKE, "p": (90, 90, 210), "b": (190, 110, 70)}
BODEN, TAKT = 15, 8
KNALL, TANZ, WILD, LETZTE, STILL, TIPPT, GEHT, ZWINKERT, ENDE = 30, 54, 118, 132, 162, 190, 208, 220, 246
MX, KX = 24, 42                                          # hier stehen Schneemann und Kind
RAKETEN = ((KNALL, 58, 5, 5, (255, 214, 60)), (62, 5, 4, 3, (255, 100, 150)), (82, 58, 5, 5, (90, 230, 240)), (102, 5, 4, 3, (120, 240, 120)), (LETZTE, 58, 5, 5, (255, 110, 190)))


def hut(b, x, y, schief=0):
    """Lila Zylinder mit gelbem Band, y = Zeile der Krempe; schief = 1: er rutscht nach rechts und neigt sich."""
    for r, z in enumerate(HUT):
        for q, c in enumerate(z):
            if c != ".":
                b.setze(x - 5 + q + 2 * schief, y - 3 + r + (-1 if q < 4 else 0 if q < 8 else 1) * schief, SM[c])


def astarm(b, x, y, s, hoch):
    """Ein Ast als Arm: hoch = 1 schräg nach oben, 0 zur Seite, -1 hängend; an der Schulter bei (x, y)."""
    if hoch > 0:
        punkte = ((0, 0), (1, -1), (2, -2), (3, -3), (4, -4), (3, -5), (5, -4))
    elif hoch == 0:
        punkte = ((0, 0), (1, 0), (2, 0), (3, 0), (4, -1), (4, 1))
    else:
        punkte = ((0, 0), (1, 1), (2, 2), (3, 3), (2, 4), (4, 3))
    for q, r in punkte:
        b.setze(x + s * q, y + r, ARM)


def schneemann(b, x, y, augen="auf", mund="zu", dreht=0, arme=(-1, -1), schief=0, hutweg=0):
    """Dicker Schneemann, 13 breit, mit Hut 15 hoch, unterste Zeile y. dreht = so viele Spalten schaut er zur Seite."""
    x, y = round(x), round(y)
    for s, h in zip((-1, 1), arme):
        if h is not None:
            astarm(b, x + s * 6, y - 2, s, h)
    b.figur(x - 6, y - 3, RUMPF, SM)
    b.rechteck(x - 4, y - 4, 9, 1, SM["s"])              # roter Schal mit Zipfel
    b.rechteck(x + 2, y - 3, 2, 2, SM["s"])
    b.figur(x - 4, y - 10, KOPF, SM)

    def punkt(q, r, farbe, breit=1, hoch=1):
        if abs(q + dreht) <= 4:
            b.rechteck(x + q + dreht, y - r, breit, hoch, farbe)
    for s in (-2, 2):
        if augen == "zu":                                # friedlich geschlossen
            punkt(s - (s < 0), 9, LID, 2)
        elif augen == "zwinkert" and s > 0:
            punkt(s, 9, DUNKEL, 2)
        else:
            punkt(s, 10, DUNKEL, 1, 3 if augen == "weit" else 2)
    for s in (-3, 3):                                    # rosa Bäckchen
        punkt(s, 7, (255, 176, 196))
    punkt(0, 8, SM["o"], 2)
    if mund == "lacht":
        for q, r in ((-2, 7), (-1, 6), (0, 6), (1, 6), (2, 7)):
            punkt(q, r, MUND)
    elif mund == "o":
        punkt(0, 6, (110, 40, 96), 2, 2)
    else:
        punkt(0, 6, MUND, 2)
    hut(b, x, y - 11 - round(hutweg), schief)


def note(b, x, y, farbe):
    """Achtelnote, 5 breit und 5 hoch, linke obere Ecke bei (x, y)."""
    b.figur(x, y, ["..xx.", "..x.x", "..x..", "xxx..", "xxx.."], {"x": farbe})


def kindarm(b, x, y, s, hoch):
    """Arm des Kindes nach außen, hoch oder waagrecht."""
    x, y = round(x), round(y)
    for q in range(3):
        b.rechteck(x + s * (4 + q), y - 4 - (q if hoch else 0), 1, 2, JACKE)
    b.rechteck(x + (6 if s > 0 else -7), y - 8 if hoch else y - 4, 2, 2, HAUT)


def buehne(e):
    """Nachthimmel, ferner Wald und Schnee."""
    e.rechteck(0, 0, 64, 13, HIMMEL)
    for x in range(64):                                  # ferner Wald
        h = 11 - (1, 2, 3, 2)[x // 2 % 4] // 2
        e.rechteck(x, h, 1, 13 - h, WALD)
    e.rechteck(0, 13, 64, 3, SCHNEE_)


def extra(bild, f, leer):
    buehne(leer)
    buehne(bild)
    b = bild
    for t, x, y, r, farbe in RAKETEN:
        aufstieg(b, f - t + 12, x, y, 11, 12)
        feuerblume(b, f - t, x, y, farbe, r, 26)
    if f < TANZ:                                         # der Knall weckt ihn
        wach = f >= KNALL + 3
        tief = 1 if KNALL + 3 <= f < KNALL + 7 else 0    # er zuckt zusammen, der Hut hüpft
        schneemann(b, MX, BODEN + tief, "weit" if wach else "zu", "o" if wach and f < KNALL + 16 else "lacht" if wach else "zu", arme=(1, 1) if f >= KNALL + 16 else (-1, -1), hutweg=2 * tief)
        kind(b, KX, BODEN, f, f >= KNALL + 6, mund="o" if KNALL + 6 <= f < KNALL + 18 else "lacht" if f >= KNALL + 18 else "", farben=KF)
        zeichen(b, f, "ausruf", KNALL + 8, 14, 33, 1, (255, 214, 60))
        if 8 < f < KNALL - 1:
            schnarchen(b, f, 32, 5, (150, 176, 250))
    elif f < STILL:                                      # sie tanzen Hand in Hand im Takt hin und her
        k, u = divmod(f - TANZ, TAKT)
        hop = round(1.4 * math.sin(math.pi * u / TAKT))
        seite = 1 if k % 2 else -1
        d = round(3 * -seite * math.cos(math.pi * u / TAKT))
        ruht = f >= STILL - 10                           # die letzte Rakete verglüht, er wird langsam starr
        if ruht:
            d, hop = 0, 0
        wild = 0 <= f - WILD < 12                        # ein besonders wilder Hopser: er taucht unter dem Hut weg, und der landet schief
        tief = (1, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0)[f - WILD] if wild else 0
        schief = 1 if f >= WILD + 6 else 0
        augen = "zu" if f >= STILL - 6 else "auf"
        schneemann(b, MX + d, BODEN - (0 if wild else hop) + tief, augen, "zu" if ruht else "lacht", 0 if ruht else -seite if u < 2 or u > 5 else 0,
                   (-1 if ruht else 1 if seite < 0 else 0, 0 if f < STILL - 6 else -1), schief, tief + 1 if tief else 0)
        hk = round(1.4 * math.sin(math.pi * ((u + TAKT // 2) % TAKT) / TAKT)) if not ruht else 0
        x = KX + d
        kind(b, x, BODEN - hk, f, True, not ruht, not ruht, mund="" if ruht else "lacht", farben=KF)
        if f < STILL - 6:
            kindarm(b, x, BODEN - hk, -1, False)
            kindarm(b, x, BODEN - hk, 1, seite > 0 and not ruht)
        w = (f - TANZ) % 32                              # Noten zwischen den beiden, eine nach der anderen
        if w < 26 and f < WILD - 2:
            note(b, 31 + d + (w // 6) % 2, 2 - w // 9, ((255, 214, 60), (120, 240, 255))[(f - TANZ) // 32 % 2])
    else:                                                # Ruhe: er schläft wieder, nur der Hut sitzt schief
        wink = f >= ZWINKERT
        schneemann(b, MX, BODEN, "zwinkert" if wink else "zu", "lacht" if wink else "zu", arme=(-1, 1 if wink and (f // 5) % 2 else 0 if wink else -1), schief=1)
        if f < STILL + 16:
            schnarchen(b, f - STILL + 8, 31, 5, (150, 176, 250))
        if TIPPT + 14 <= f < ZWINKERT - 4:
            schnarchen(b, f - TIPPT - 5, 31, 5, (150, 176, 250))
        x = wegpunkt(f, ((GEHT, KX), (ENDE, 57)))
        geht = f >= GEHT + 2
        kind(b, x, BODEN, f, not geht, geht, farben=KF, mund="o" if f < TIPPT + 10 else "")
        if TIPPT <= f < TIPPT + 14:                      # es tippt ihn an
            b.rechteck(round(x) - 7, BODEN - 4, 4, 2, JACKE)
            b.rechteck(round(x) - 9, BODEN - 4, 2, 2, HAUT)
        zeichen(b, f, "frage", STILL + 18, 22, 36, 0, (255, 214, 60))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 208)
