"""Der kleine Kaktus breitet die Arme aus und möchte so gern umarmt werden, doch der Kater springt mit einem Satz zurück, und dem Bären bleiben lauter Stacheln im Pelz stecken. Da kommt der Igel, der kennt das, die beiden Stachligen drücken sich fest, und dem Kaktus springt vor Glück eine rosa Blüte aus dem Kopf."""
import math

from szene import szene
from _form import mal
from _gestalten import BAER, BF, wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS, kater
from _raffen import gerafft
from _schatulle import seitenkater, sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "kaktusfreund"
TITEL = "Der Kaktus will umarmt werden"
MODELL = "Opus 5.6"

GRUEN, STACHEL = (24, 170, 80), (30, 20, 50)
TOPF, TOPF_H = (226, 84, 50), (255, 130, 80)
IGEL = ["..d.d.d.....", ".ddddddd....", "ddbdbddpp...", ".dddddpppp..", "dbdbddppkpp.", ".ddddddppppn", "ddbdbddppp..", ".ddddddwww..", "dbdbddwwww..", "..ddd.www...", "...aa..aa..."]
IGELF = {"d": (116, 62, 40), "b": (226, 170, 110), "p": (255, 214, 170), "k": DUNKEL, "n": (20, 10, 26), "w": (255, 236, 206), "a": (214, 140, 90), "r": (255, 130, 140)}
KX = 23                                                  # der Kaktus steht still
KATZE, ZACK1, FORT1 = 20, 54, 74
BAERK, ZACK2, SCHUETTEL, FORT2 = 88, 122, 140, 152
IGELK, DA, DRUECKT, BLUETE, ENDE = 176, 198, 208, 218, 262


KAKTUS = ["..ggggg..", ".ggggggg.", "ggggggggg", "ggggggggg", "ggggggggg", "ggggggggg", "ggggggggg", ".ggggggg.", ".ggggggg."]


def kaktus(b, x, f, arme="offen", augen="auf", mund="froh", hebt=0):
    """Dicker Kaktus im Topf mit großem Gesicht, 9 breit, mit offenen Armen 19; arme: offen, haengt, drueckt (nur links sichtbar)."""
    x = round(x)
    b.rechteck(x - 5, 11, 11, 1, TOPF_H)
    b.rechteck(x - 4, 12, 9, 2, TOPF)
    eng = arme == "drueckt"                              # fest gedrückt ist er eine Zeile kleiner, dann ist Platz für die Blüte
    b.figur(x - 4, 3 + eng, KAKTUS[:8 - eng], {"g": GRUEN})
    for s in (-1, 1):                                    # die Arme
        if arme == "offen":
            b.rechteck(min(x + s * 5, x + s * 9), 7, 5, 2, GRUEN)
            b.rechteck(min(x + s * 8, x + s * 9), 4 - hebt, 2, 3 + hebt, GRUEN)
            stacheln = ((10, 5), (8, 9), (6, 6), (8, 3 - hebt))
        elif arme == "haengt":
            b.rechteck(min(x + s * 5, x + s * 7), 6, 3, 2, GRUEN)
            b.rechteck(min(x + s * 6, x + s * 7), 8, 2, 2, GRUEN)
            stacheln = ((8, 8), (6, 5))
        elif s < 0:
            b.rechteck(x - 6, 7, 2, 2, GRUEN)
            stacheln = ((7, 7),)
        else:
            stacheln = ()
        for q, r in stacheln:
            b.setze(x + s * q, r, STACHEL)
    for q, r in ((-3, 2), (3, 2), (0, 2), (-5, 4), (5, 4), (-5, 9), (5, 9)):    # Stacheln am Körper
        if not (eng and (q > 0 and r > 4 or q == 0)):
            b.setze(x + q, r + (eng and r == 2), STACHEL)
    for q, r in ((-3, 4), (3, 4), (-2, 10), (2, 10), (0, 3 + eng)):      # helle Stachelpunkte auf der Haut
        b.setze(x + q, r, (170, 240, 150))
    for s in (-1, 1):
        if augen == "zu" or augen == "auf" and zu(f, 58, 30):
            b.rechteck(x + s * 2 - (s < 0), 6, 2, 1, (0, 60, 40))
        elif augen == "weit":
            b.rechteck(x + s * 2 - (s < 0), 5, 2, 2, WEISS)
            b.setze(x + s * 2 + (s > 0) - (s < 0) * 0, 6, DUNKEL)
        else:
            b.rechteck(x + s * 2, 5, 1, 2, DUNKEL)
            b.setze(x + s * 2 + s, 5, (190, 255, 190))
    if mund == "froh":
        b.rechteck(x - 1, 9, 3, 1, (190, 20, 60))
        b.setze(x - 2, 8, (190, 20, 60))
        b.setze(x + 2, 8, (190, 20, 60))
        for s in (-4, 4):
            b.setze(x + s, 7, (255, 140, 160))
    elif mund == "traurig":
        b.rechteck(x - 1, 8, 3, 1, (120, 10, 50))
        b.setze(x - 2, 9, (120, 10, 50))
        b.setze(x + 2, 9, (120, 10, 50))
    elif mund == "o":
        b.rechteck(x, 8, 1, 2, (120, 10, 50))


def bluete(b, x, u):
    """Aus dem Kopf wächst erst eine Knospe, dann springt sie auf."""
    if u < 0:
        return
    if u < 8:
        b.rechteck(x, 3 - (u > 2), 1, 1 + (u > 2), (255, 80, 170))
        if u > 5:
            b.rechteck(x - 1, 1, 3, 2, (255, 80, 170))
    else:
        b.figur(x - 3, 0, [".pp.pp.", "pppyppp", ".pyyyp.", "..ppp.."], {"p": (255, 90, 180), "y": (255, 236, 80)})


def baer(b, x, y, f, aua=False, froh=False, geht=False, stacheln=False, arm=False):
    z = list(BAER)
    z[7], z[8], z[9], z[10] = ".bbbooooobbb.", "bbbooooooobbb", "bbbooooooobbb", ".bbooooooobb."
    if aua:
        z[3] = ".bkkbbbbbkkb."
        z[6] = "..bbbnknbbb.."
    elif froh or zu(f, 50):
        z[3] = z[3].replace("k", "o")
    if geht and (f // 4) % 2:
        z[-1] = "..bbbb.bbbb.."
    mal(b, x, y, z, BF)
    x0, y0 = round(x - 6.5), round(y) - 11
    if stacheln:
        for q, r in ((-2, 9), (-1, 7), (0, 4)):   # sie stecken außen im Pelz
            b.rechteck(x0 + q, y0 + r, 2, 1, STACHEL)
            b.setze(x0 + q - 1, y0 + r - (r < 9), STACHEL)
    if arm:                                              # er legt den Arm um den Kaktus
        b.rechteck(x0 - 3, y0 + 7, 5, 2, BF["b"])


def igel(b, x, y, f, geht=False, augen="auf", arm=""):
    """Der Igel aufrecht von der Seite, 12 breit und 11 hoch, schaut nach links."""
    z = list(IGEL)
    if augen == "zu" or zu(f, 46, 20):
        z[4] = z[4].replace("k", "d")
    if geht and (f // 3) % 2:
        z[-1] = "....aaa....."
    x, y = round(x), round(y)
    mal(b, x, y, z, IGELF, True)
    if arm == "offen":
        b.rechteck(x - 6, y - 2, 3, 1, IGELF["p"])
        b.rechteck(x - 7, y - 3, 2, 1, IGELF["p"])
    elif arm == "drueckt":
        b.rechteck(x - 11, y - 4, 8, 1, IGELF["p"])


def stern(b, x, y, u):
    """Autsch: ein gelber Zackenstern blitzt kurz auf."""
    if 0 <= u < 8:
        r = 1 + u // 2
        for k in range(8):
            a = k * math.pi / 4
            for q in range(max(1, r - 1), r + 1):
                b.setze(x + q * math.cos(a), y + q * math.sin(a), (255, 230, 40))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    freut = 8 <= f < ZACK1 or BAERK + 4 <= f < ZACK2
    if freut:
        w = (f // 5) % 2
        kaktus(b, KX, f, "offen", "auf", "froh")
        if KATZE - 10 <= f < KATZE + 14:
            herzchen(b, KX + 18, 2 + w)
    elif f < 8:
        kaktus(b, KX, f, "haengt")
    elif ZACK1 <= f < ZACK1 + 14 or ZACK2 <= f < ZACK2 + 20:
        kaktus(b, KX, f, "offen", "weit", "o")
    elif f < IGELK + 8:
        kaktus(b, KX, f, "haengt", "zu" if f >= FORT2 + 8 else "auf", "traurig")
    elif f < DRUECKT:
        kaktus(b, KX, f, "haengt" if f < DA + 4 else "offen", "weit" if f < DA + 4 else "auf", "o" if f < DA + 4 else "froh")
    # der Kater
    if KATZE <= f < ZACK1:
        x = wegpunkt(f, ((KATZE, 72), (ZACK1 - 10, 42), (ZACK1 - 4, 42), (ZACK1, 37)))
        seitenkater(b, x, 13, f, links=True, geht=f < ZACK1 - 10, augen="auf")
    elif ZACK1 <= f < FORT1:
        p = min(1, (f - ZACK1) / 8)
        x, y = wurf(p, 37, 13, 49, 13, 3)
        kater(b, x, y + (0 if p < 1 else 0), f, augen="weit" if f < ZACK1 + 14 else "zu", blick=0)
        if p == 1:                                       # er schüttelt die Pfote
            q = (f // 2) % 2
            b.rechteck(41, 8 + q, 3, 2, (255, 146, 50))
            b.setze(40, 7 + 3 * q, (255, 230, 40))
    elif FORT1 <= f < FORT1 + 14:
        seitenkater(b, 49 + 2 * (f - FORT1), 13, f, geht=True, augen="auf")
    # der Bär
    if BAERK <= f < ZACK2:
        x = wegpunkt(f, ((BAERK, 74), (ZACK2 - 12, 43), (ZACK2 - 7, 43), (ZACK2, 37)))
        baer(b, x, 13 - (f // 4) % 2 * (f < ZACK2 - 12), f, froh=f > ZACK2 - 12, geht=f < ZACK2 - 12, arm=f > ZACK2 - 4)
    elif ZACK2 <= f < FORT2:
        p = min(1, (f - ZACK2) / 8)
        x, y = wurf(p, 37, 13, 49, 13, 1)
        s = ((f // 2) % 2) * 2 - 1 if f >= SCHUETTEL else 0
        baer(b, x + s, y, f, aua=f < SCHUETTEL + 8, stacheln=f < SCHUETTEL + 4)
        if SCHUETTEL + 4 <= f < SCHUETTEL + 14:
            u = f - SCHUETTEL - 4
            for dx, y0 in ((-1.1, 5), (-0.9, 9), (-0.8, 7)):
                y = y0 - 1.1 * u + 0.16 * u * u
                if y < 13.5:
                    b.rechteck(round(41 + dx * u), round(y), 2, 1, STACHEL)
    elif FORT2 <= f < FORT2 + 18:
        baer(b, 49 + 1.7 * (f - FORT2), 13 - (f // 4) % 2, f, geht=True)
    # er weint
    if FORT2 + 8 <= f < IGELK + 8:
        for s in (-1, 1):                                # große Tropfen laufen die Backen herab
            q = (f + (4 if s > 0 else 0)) % 12
            if q < 8:
                b.rechteck(KX + 3 * s, 7 + q // 2, 1, 2, (190, 232, 255))
    # der Igel
    if IGELK <= f:
        x = wegpunkt(f, ((IGELK, 72), (DA, 42), (DRUECKT - 4, 42), (DRUECKT, 35)))
        igel(b, x, 13, f, geht=f < DA, augen="zu" if f >= DRUECKT else "auf", arm="offen" if DA <= f < DRUECKT else "")
        if f >= DRUECKT:
            dy = 0
            kaktus(b, KX, f, "drueckt", "zu", "froh")
            igel_arm(b)
            bluete(b, KX, f - BLUETE)
            if f >= BLUETE + 8:
                herzchen(b, 47, 3 + (f // 9) % 2)
                herzchen(b, 7, 4 - (f // 9) % 2)
    stern(b, KX + 9, 6, f - ZACK1)
    stern(b, KX + 9, 7, f - ZACK2)


def igel_arm(b):
    b.rechteck(KX + 3, 10, 6, 1, IGELF["p"])             # die Pfote des Igels liegt auf dem Kaktus
    b.setze(KX + 3, 9, IGELF["p"])
    b.rechteck(KX + 16, 7, 2, 3, GRUEN)                  # und die Hand des Kaktus auf seinem Rücken
    b.setze(KX + 15, 8, GRUEN)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 236)
