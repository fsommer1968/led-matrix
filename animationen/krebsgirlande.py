"""Der Krebs schnippelt mit beiden Scheren an einem gefalteten Papier herum, dass die Schnipsel nur so fliegen, und die Maus schaut ratlos auf den krummen Rest. Da zieht er ihn auseinander, und es ist eine lange Girlande aus lauter kleinen tanzenden Krebsen."""
import math

from szene import eff, szene
from _buehne import weich
from _form import oval, strich
from _stell import stell, zimmer, zu

NAME = "krebsgirlande"
TITEL = "Die Krebsgirlande"
MODELL = "Opus 5.6"

WAND = (18, 58, 104)
KREBS, KREBS_H, KREBS_D = (255, 84, 40), (255, 150, 90), (190, 40, 30)
PAPIER, PAPIER_D = (255, 228, 90), (220, 165, 40)
KX = 30                                                 # Mitte des Krebses
# das gefaltete Papier wird immer krummer
STUFEN = [["ppppppd", "ppppppd", "ppppppd", "ppppppd", "ppppppd", "ppppppd"], ["pp.pppd", "ppppppd", "ppppppd", "ppppppd", "ppppp.d", "ppppppd"], ["pp...pd", ".pp.ppd", "ppppppd", "ppppppd", ".pppp.d", "p.pp.pd"], ["pp...p.", ".p..ppd", ".pppppd", "..ppppd", ".p.p.p.", "p......"]]
MINI = ["pp..p.p..pp", "p...p.p...p", "pp.ppppp.pp", ".pppkpkppp.", "..ppppppp..", ".p.p...p.p."]
# die linke Schere: zur Seite offen und zu, nach oben offen und zu
ZUR_SEITE = [[".hhh..", "hhhhhh", "hhh...", "rrrr..", ".rrrrr", "..rr.."], ["......", ".hhhhh", "hhhhhh", "rrrrrr", ".rrr..", "......"]]
NACH_OBEN = [["h...r", "hh.rr", "hhhrr", ".hrr.", "..r.."], ["..h..", ".hhr.", "hhhrr", ".hrr.", "..r.."]]
SCHNITT, FERTIG, RAETSEL, ZIEHT, HAENGT, TANZ, ENDE = 16, 92, 96, 114, 142, 150, 210
MX = 53


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 120, 60), (120, 68, 32))


def schere(bild, x, y, offen, s, hoch):
    """Schere mit der Mitte bei (x, y); s = -1 linke, 1 rechte, hoch = sie zeigt nach oben."""
    z = (NACH_OBEN if hoch else ZUR_SEITE)[0 if offen else 1]
    bild.figur(round(x) - 2, round(y) - 2, z, {"h": KREBS_H, "r": KREBS}, spiegeln=s > 0)


def krebs(bild, f, orte, offen, nach_oben=False):
    hoch = 1 if f >= TANZ and (f // 8) % 2 else 0
    y = 11 - hoch
    for s in (-1, 1):                                   # Beine
        for k in range(3):
            fuss = 13 - (1 if f >= TANZ and (f // 4 + k) % 2 else 0)
            strich(bild, [(KX + s * (4 + k), y + 1), (KX + s * (6 + 2 * k), fuss)], KREBS_D)
    for s, (sx, sy) in zip((-1, 1), orte):              # Arme
        strich(bild, [(KX + s * 6, y), (sx + s, sy + 2)], KREBS_D)
    oval(bild, KX, y, 7, 2, KREBS)
    bild.rechteck(KX - 4, y - 2, 9, 1, KREBS_H)
    for s in (-2, 2):                                   # Stielaugen
        bild.rechteck(KX + s, y - 4, 1, 2, KREBS_D)
        if zu(f, 50) or f >= TANZ and (f // 8) % 2:
            bild.setze(KX + s, y - 4, KREBS_H)
        else:
            bild.rechteck(KX + s - (s > 0), y - 4, 2, 1, (255, 255, 255))
            bild.setze(KX + s, y - 4, (10, 10, 30))
    bild.rechteck(KX - 1, y, 3, 1, (120, 10, 30))
    for s, (sx, sy), o in zip((-1, 1), orte, offen):
        schere(bild, sx - (1 if s > 0 and not nach_oben else 0), sy, o, s, nach_oben)


def schnipsel(bild, f):
    for n in range(7):
        t = SCHNITT + 4 + 11 * n
        u = f - t
        if 0 <= u:
            s = -1 if n % 2 else 1
            x = KX + s * (5 + min(u, 16) * (0.45 + 0.1 * (n % 3)))
            y = min(13, 4 - 0.35 * u + 0.05 * u * u)
            if f < TANZ or n % 2:
                bild.rechteck(round(x), round(y), 1 + n % 2, 1, PAPIER if n % 3 else PAPIER_D)


def girlande(bild, f):
    p = weich(f, ZIEHT, HAENGT)
    abstand = 2 + 10 * p
    halb = 6 + 34 * p
    for k in (0, 1, -1, 2, -2, 3, -3):
        x = KX + 2 + k * abstand
        if abs(k) * abstand > halb:
            continue
        tanzt = (f // 8 + k) % 2 if f >= TANZ else 0
        bild.figur(round(x) - 5, tanzt, MINI, {"p": PAPIER, "k": (120, 70, 10)})


def extra(bild, f, leer):
    schnipsel(bild, f)
    if f < ZIEHT:                                       # schnipp, schnapp
        stufe = 0 if f < SCHNITT + 12 else 1 if f < SCHNITT + 34 else 2 if f < SCHNITT + 58 else 3
        bild.figur(KX - 3, 1, STUFEN[stufe], {"p": PAPIER, "d": PAPIER_D})
        schneidet = SCHNITT <= f < FERTIG
        a = schneidet and (f // 5) % 2
        b = schneidet and (f // 5 + 1) % 2
        orte = [(KX - 7, 3 + (f // 20) % 2), (KX + 8, 4 - (f // 20) % 2)]
        krebs(bild, f, orte, (a, b))
    else:
        p = weich(f, ZIEHT, HAENGT)
        girlande(bild, f)
        if f < HAENGT:
            orte = [(KX - 7 - 7 * p, 4 + 5 * p), (KX + 7 + 7 * p, 4 + 5 * p)]
            krebs(bild, f, orte, (False, False), True)
        else:                                           # er tanzt mit und klappert
            hoch = (f // 8) % 2 if f >= TANZ else 0
            orte = [(KX - 14, 9 - hoch), (KX + 14, 9 - (1 - hoch))]
            krebs(bild, f, orte, (hoch, not hoch), True)
    froh = f >= HAENGT
    hoch = round(1.2 * abs(math.sin(f * 0.2))) if froh else 0
    if f >= 4:
        x = MX + 14 * (1 - weich(f, 4, 26))
        stell(bild, "maeuschen", x, 13 - hoch, "geht" if f < 26 else "steht", f // 4, True)


bilder = szene("kammer", [], [eff("frage", RAETSEL, 20, 53, 2), eff("ausruf", HAENGT - 8, 14, 60, 8), eff("herz", TANZ + 8, 26, 10, 10), eff("herz", TANZ + 30, 26, 60, 10)], ende=ENDE, hinten=hinten, extra=extra)
