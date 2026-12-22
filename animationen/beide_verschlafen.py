"""Das Kind will wach bleiben, bis der Weihnachtsmann kommt, und schläft im Sessel ein, da kommt er, setzt sich nur kurz in den anderen Sessel und schläft auch ein. Das Kind wacht auf, deckt ihn zu und schläft wieder ein, dann wacht er auf, deckt das Kind zu und setzt ihm seine Mütze auf."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal
from _raffen import gerafft
from _requisiten import SANTA, SANTAF, santa
from _stell import zimmer, zu
from _truhe import baumlicht
from _zutaten import zett

NAME = "beide_verschlafen"
TITEL = "Fast hätten sie sich getroffen"
MODELL = "Opus 5.6"

WAND = (34, 40, 116)
KSITZT = [".gggg.", "gggggg", "gghkhk", ".hhhhh", ".bbbb.", ".bbbbb", ".bbbdd"]
KGEHT = [".gggg.", "gggggg", "ghkhk.", ".hhhh.", "bbbbbb", "hbbbbh", ".b..b."]
KF = {"g": (255, 205, 80), "h": (250, 210, 175), "k": (20, 15, 40), "b": (120, 215, 255), "d": (255, 255, 255)}
SITZT = ["....ww...", "..rrrw...", ".rrrrr...", ".wwwwww..", ".hhkhkh..", ".hhhhnn..", ".wwwwww..", "rrwwwwr..", "rrrwwrrrr", "rryyrrrrr"]
KAPPE = ["....ww", "..rrrw", ".rrrrr", "wwwwww"]
KAHL = ["........", "........", "..hhhh..", ".whhhhh."]
DECKE, DECKE_H = (255, 150, 60), (255, 220, 120)
KX, SX = 9, 54                                          # die beiden Sessel
MUEDE, KOMMT, SETZT, NICKT, WACH1, HOLT, DECKT1, HEIM, SCHLAEFT2, WACH2, GEHT2, DECKT2, KAPPT, PAKET, WEG, MORGEN, ENDE = 14, 26, 54, 64, 82, 90, 108, 116, 138, 146, 154, 176, 184, 194, 200, 228, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 84, 60), (92, 48, 44), 14)
    for x, s in ((KX, 1), (SX, -1)):                    # zwei Ohrensessel, einander zugewandt
        c, d = ((60, 170, 160), (36, 112, 120)) if s == 1 else ((190, 90, 190), (124, 54, 140))
        lehne = x - 6 if s == 1 else x + 4
        for b in (bild, leer):
            b.rechteck(lehne, 4, 3, 9, c)
            b.rechteck(lehne if s == 1 else lehne + 2, 5, 1, 8, d)
            b.rechteck(x - 5, 11, 11, 2, c)
            b.rechteck(x + 4 if s == 1 else x - 5, 9, 2, 3, c)
            b.rechteck(x - 5, 12, 11, 1, d)
            b.setze(x - 5, 13, d)
            b.setze(x + 5, 13, d)


def decke(b, x, y, breit, hoch):
    for dy in range(hoch):
        for dx in range(breit):
            b.setze(x + dx, y + dy, DECKE_H if (dx // 2 + dy // 2) % 2 else DECKE)


def extra(bild, f, leer):
    baumlicht(bild, 31, 2, 12, f, voll=True)
    bild.rechteck(30, 1, 3, 1, (255, 225, 80))
    bild.rechteck(31, 0, 1, 2, (255, 225, 80))
    # ── das Kind im Sessel ──
    schlaeft = MUEDE + 8 <= f < WACH1 or SCHLAEFT2 <= f < MORGEN
    laeuft = HOLT <= f < SCHLAEFT2 - 6
    if not laeuft:
        z = list(KSITZT)
        froh = f >= MORGEN
        if schlaeft or MUEDE <= f < MUEDE + 8 and (f // 3) % 2 or froh and (f // 9) % 2:
            z[2] = "gghhhh"
        mal(bild, KX + 1, 10 - (huepft(f, 1, 7) if f < MUEDE or froh else 0), z, KF)
        if DECKT2 <= f:                                 # zugedeckt
            decke(bild, KX - 2, 8, 8, 4)
        if f >= KAPPT:
            mal(bild, KX + 1.5, 5 - (huepft(f, 1, 7) if froh else 0), KAPPE, SANTAF)
        if schlaeft and f < WEG + 20:
            zett(bild, f, KX + 6, 3)
        if WACH1 <= f < HOLT or MORGEN <= f < MORGEN + 8:
            ausruf(bild, KX + 7, 1)
    else:
        hin = f < HEIM
        x = KX + 8 + (43 - KX - 8) * (weich(f, HOLT, DECKT1) if hin else 1 - weich(f, HEIM, SCHLAEFT2 - 6))
        z = list(KGEHT)
        geht = f < DECKT1 or f > HEIM
        if geht and (f // 4) % 2:
            z[-1] = "b..b.."
        mal(bild, x, 13, z, KF, links=not hin)
        if hin and f < DECKT1:                          # es trägt die Decke
            decke(bild, round(x) + 2, 9, 4, 3)
        if DECKT1 <= f < HEIM + 6:
            herz(bild, 43, 1)
    # ── der Weihnachtsmann ──
    zugedeckt = DECKT1 <= f < WACH2 + 4
    if KOMMT <= f < SETZT:
        x = 72 - 27 * weich(f, KOMMT, SETZT - 6)
        santa(bild, x, 13, f, links=True, geht=f < SETZT - 6)
    elif SETZT <= f < GEHT2:
        z = list(SITZT)
        if NICKT <= f < WACH2 or zu(f, 40, 12):
            z[4] = ".hhhhhh.."
        mal(bild, SX, 12, z, SANTAF, links=True)
        if zugedeckt:
            decke(bild, SX - 5, 9, 9, 4)
        if NICKT + 4 <= f < WACH2:
            zett(bild, f + 20, 42, 3, (255, 235, 190))
        if WACH2 <= f < GEHT2:
            ausruf(bild, 46, 1)
    elif GEHT2 <= f < WEG + 28:
        kahl = f >= KAPPT
        z = (KAHL + SANTA[4:]) if kahl else list(SANTA)
        if f < WEG:
            x = 45 - 25 * weich(f, GEHT2, DECKT2 - 2)
            geht = f < DECKT2 - 2
            links = True
        else:
            x = 20 + 52 * weich(f, WEG, WEG + 26)
            geht, links = True, False
        if DECKT2 - 4 <= f < WEG:
            z[7], z[8] = "rrwwwwrr", "rrrwwrrrh"
        santa(bild, x, 13, f, links=links, geht=geht, zeilen=z)
        if f < DECKT2:
            decke(bild, round(x) - 7, 9, 4, 3)
    # der Sack steht neben seinem Sessel, das Päckchen bleibt unter dem Baum
    if f >= PAKET:
        paket(bild, 23, 13, 5, 4, (240, 60, 90), (255, 225, 90))
    if f >= MORGEN + 8:
        herz(bild, 20, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 186)
