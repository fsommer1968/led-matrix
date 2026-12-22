"""Das Kind schaufelt den Weg frei und kommt gegen den vielen Schnee nicht an, da holt es den Elch, der senkt sein breites Geweih und schiebt alles auf einmal weg. Stolz hebt er den Kopf, der ganze Haufen fliegt hoch, und dann steckt er selbst bis zum Geweih im Schnee."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "schaufelelch"
TITEL = "Der Elch als Schneepflug"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (24, 32, 104), (232, 238, 255), (150, 166, 220)
ELCH = ["............ggg....ggg", "............ggggggggg.", ".............ggggggg..", "..............bbbb....", ".............bbbkbbb..", "..bbbbbbbbbbbbbbbbbbbb", ".bbbbbbbbbbbbbbbbbbbbb", ".bbbbbbbbbbbbbb...bbb.", ".bbbbbbbbbbbbb....b...", ".bbbbbbbbbbbb.........", ".bb.bb...bb.bb........", ".bb.bb...bb.bb........", ".dd.dd...dd.dd........"]
SCHIEBT = ["..bbbbbbbbbbb.........", ".bbbbbbbbbbbbbb.......", ".bbbbbbbbbbbbbbbb.....", ".bbbbbbbbbbbbbkbbbg...", ".bbbbbbbbbbbbbbbbbggg.", ".bb.bb...bb.bbbbbggggg", ".bb.bb...bb.bb.bbggggg", ".dd.dd...dd.dd..gggggg"]
EF = {"b": (176, 104, 62), "g": (240, 206, 140), "k": (20, 12, 30), "d": (110, 66, 54), "w": (255, 255, 255)}
KX = 19
WAND = 34                                               # hier beginnt der hohe Schnee
GRAEBT, HOLT, TAPPT, SENKT, SCHIEBT_T, HEBT, FAELLT, STECKT, ENDE = 10, 56, 74, 104, 114, 160, 172, 184, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for b in (bild, leer):
        for x, y in ((6, 2), (18, 4), (40, 1)):
            b.setze(x, y, (160, 170, 225))


def haufen(bild, x0, x1, hoch, buckel=0):
    """Schneemasse von Spalte x0 bis x1 mit welliger Kante."""
    for x in range(max(0, round(x0)), min(64, round(x1) + 1)):
        rand = min(x - x0, x1 - x) if x1 < 63 else x - x0
        h = min(hoch + math.sin(x * 0.42) * 0.8 + buckel * max(0, 1 - (x - x0) / 9), (rand + 1) * 2.4)
        h = max(0, round(h))
        bild.rechteck(x, 14 - h, 1, h, SCHNEE)
        if h > 3 and x % 5 == 2:
            bild.setze(x, 14 - h + 2, SCH_D)


def extra(bild, f, leer):
    # Schnee: hohe Masse rechts, wird zusammengeschoben
    if f < SCHIEBT_T:
        haufen(bild, WAND, 66, 7)
    # der Elch
    if TAPPT <= f < HEBT:
        ex = -14 + 36 * weich(f, TAPPT, SENKT)          # das Kind hat ihn geholt
        unten = f >= SENKT + 4
        if f >= SCHIEBT_T:
            ex = 22 + 20 * ((f - SCHIEBT_T) / (HEBT - SCHIEBT_T)) ** 1.1
        z = list(SCHIEBT if unten else ELCH)
        geht = (f // 4) % 2 and (f < SENKT or f >= SCHIEBT_T)
        beine = "..bb.bb...bb.bb"
        if geht:
            z[-1] = "..dd.dd...dd.dd.gggggg" if unten else "..dd.dd...dd.dd......."
        if f >= SCHIEBT_T:                              # vor ihm türmt sich alles auf
            p = (f - SCHIEBT_T) / (HEBT - SCHIEBT_T)
            haufen(bild, ex + 9, 66, 7 + 3 * p, 2 * p)
        mal(bild, ex, 13, z, EF)
        if f >= SCHIEBT_T and (f // 2) % 2:             # es stiebt
            for k in range(3):
                bild.setze(ex + 8 + 3 * k, 3 - k % 2 + (f // 4) % 2, SCHNEE)
    elif f >= HEBT:
        ex = 42
        z = list(ELCH)
        if zu(f, 44, 8):
            z[4] = z[4].replace("k", "b")
        if f < STECKT:
            mal(bild, ex, 13, z, EF)
            if f < FAELLT:                              # der ganze Haufen fliegt hoch
                u = (f - HEBT) / (FAELLT - HEBT)
                for k in range(24):
                    x = 45 + (k * 11) % 19 - 14 * u * ((k * 5) % 7) / 6
                    y = 5 + (k * 7) % 9 - (9 + (k * 13) % 9) * u
                    bild.rechteck(round(x), round(y), 2 + k % 2, 2, SCHNEE)
            else:                                       # und kommt wieder herunter
                u = (f - FAELLT) / (STECKT - FAELLT)
                haufen(bild, 28, 60, 11 * u, 0)
                for k in range(24):
                    x = 29 + (k * 11) % 29
                    y = -9 + (k * 7) % 11 + 13 * u
                    bild.rechteck(round(x), round(y), 2 + k % 2, 2, SCHNEE)
        else:                                           # nur noch Geweih und Augen
            wackelt = (f // 3) % 2 if f % 50 < 12 else 0
            mal(bild, ex + wackelt, 13, z, EF)
            haufen(bild, 28, 60, 9.4, 0)
            bild.rechteck(43, 5, 5, 4, SCHNEE)
            kopf = round(ex - 11)
            mal(bild, ex + wackelt, 5, z[:5], EF)
            for k in (0, 1):                            # auch auf dem Geweih liegt Schnee
                bild.rechteck(kopf + 12 + 7 * k + wackelt, 0, 3, 1, SCHNEE)
    # das Kind schaufelt
    if f < SCHIEBT_T:
        x = KX + 6 if f < HOLT else KX + 6 - 34 * weich(f, HOLT, TAPPT - 2) if f < TAPPT else -31 + 36 * weich(f, TAPPT, SENKT)
        u = (f - GRAEBT) % 24
        schaufelt = GRAEBT <= f < HOLT
        kind(bild, x, 13, f, geht=HOLT <= f < SENKT, links=HOLT <= f < TAPPT)
        if f < HOLT:
            hoch = 0 if not schaufelt or u < 10 else min(5, (u - 10)) if u < 16 else max(0, 5 - (u - 16))
            sx, sy = x + 7, 12 - hoch
            strich(bild, [(x + 3, 10), (sx - 1, sy)], (214, 142, 84))
            bild.rechteck(round(sx), round(sy) - 1, 2, 2, (120, 200, 255))
            if schaufelt and 6 <= u < 16:
                bild.rechteck(round(sx), round(sy) - 2, 2, 1, SCHNEE)
            if schaufelt and u >= 16:                   # die kleine Ladung fällt gleich wieder zurück
                bild.rechteck(round(sx) + (u - 16) // 3, round(6 + (u - 16) * 0.5), 2, 1, SCHNEE)
        if f > GRAEBT + 14 and f < HOLT:
            tropfen(bild, f, x - 4, 6, weit=-1)
    else:
        froh = f >= SCHIEBT_T + 10
        x = 5
        if f >= STECKT + 14:                            # läuft zu ihm und lacht
            x = 5 + 18 * weich(f, STECKT + 14, STECKT + 36)
        hopp = huepft(f, 2, 8) if froh else 0
        kind(bild, x, 13 - hopp, f, froh=froh)
        if f >= STECKT + 38:
            herz(bild, 26, 2 - (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 230)
