"""Ein Tiger aus dem warmen Dschungel sieht zum ersten Mal Schnee, schnuppert daran und zieht erschrocken die kalte Tatze zurück, und der kleine Hase daneben zittert vor Angst. Da duckt sich der Tiger und springt, der Hase kneift die Augen fest zu, doch er landet mitten im Schneehaufen, wälzt sich wie ein Kätzchen auf dem Rücken, und der Hase hüpft vor Freude neben ihm auf und ab."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "tiger_schnee"
TITEL = "Der Tiger und der erste Schnee"
MODELL = "Opus 5.6"

WIESE, WIESE_D, HUEGEL = (60, 190, 70), (30, 130, 50), (206, 222, 255)
RAND = 22                                                # hier hört die Wiese auf, hier fängt der Schnee an
HAUFEN, HASE, LIEGT, STEHT = 37, 57, 30, 13
KOMMT, RIECHT, TATZE, SCHAUT, DUCKT, SPRINGT, PLUMPS, WAELZT, STAUNT, MIT, BEIDE, ENDE = 0, 24, 50, 82, 96, 116, 136, 140, 158, 180, 200, 242

KOPF = [".oo...oo.", ".osoooso.", ".oosssoo.", "soeoooeos", "ooeowoeoo", "sowwnwwos", ".owwswwo.", "..wwwww.."]
RUMPF = [".ooosoosooooo.", "ooosoosoosoooo", "oosoosoosooooo", "ooooooooooooww", "ooowwwwwwoooww", "oso.oo..oso.oo", "ooo.oo..ooo.oo", "www.ww..www.ww"]
RUECKEN = [".www.www..www.www.", ".wpw.wpw..wpw.wpw.", ".oo..oo...oo..oo..", ".ss..ss...ss..ss..", ".oowwwwwwwwwwwwoo.", "oowwwwwwwwwwwwwwoo", "oosoosoosoosoosooo", ".oosoosoosoosoooo."]
TF = {"o": (255, 140, 30), "s": (70, 26, 40), "w": WEISS, "e": DUNKEL, "n": (255, 100, 130), "z": (150, 70, 40), "m": (230, 60, 100), "p": (255, 130, 160)}

HASE_AUF = [".h...h..", ".hp..hp.", ".hp..hp.", ".hh..hh.", ".hhhhhh.", "hhkhhkhh", "hhhnnhhh", ".hhwwhh.", ".hhhhhh.", "hhhwwhhh", "hh.ww.hh"]
HSF = {"h": (226, 196, 168), "p": (255, 140, 160), "k": DUNKEL, "n": (255, 100, 130), "w": WEISS, "z": (140, 100, 90), "o": (178, 134, 112), "m": (210, 40, 80)}


def kopf(b, x, y, f, augen="auf"):
    """Tigerkopf von vorn, 9 breit und 8 hoch, Mitte bei x, unterste Zeile y; augen: auf, zu, froh (lacht mit offenem Maul)."""
    z = list(KOPF)
    if augen == "zu" or augen == "auf" and zu(f, 52, 8):
        z[3], z[4] = "sooooooos", "ozzowozzo"
    elif augen == "froh":
        z[3], z[4], z[5], z[6] = "ooeoooeoo", "oeoeoeoeo", "oowwnwwoo", ".owmmmwo."
    mal(b, x + 0.5, y, z, TF)


def schwanz(b, x, y, f, wild=False):
    """Geringelter Schwanz, Ansatz bei (x, y), schwingt hin und her."""
    s = math.sin(f * (0.7 if wild else 0.2))
    for k, (dx, dy) in enumerate(((0, 0), (-1, 0), (-2, 0), (-3, -1), (-4, -1), (-5, -2), (-5, -3))):
        q = 1 if s > 0 and k > 4 else 0                  # nur die Spitze wedelt
        b.rechteck(round(x) + dx + q, round(y) + dy, 1, 2, TF["s"] if k in (2, 4, 6) else TF["o"])


def tiger(b, x, y, f, geht=False, augen="auf", kopf_dx=0, kopf_dy=0, duckt=False, streckt=False, tatze=None, wild=False):
    """Großer Tiger von der Seite, Mitte des Rumpfs bei x, der Kopf schaut uns an; 22 breit und 12 hoch."""
    x, y = round(x), round(y)
    z = list(RUMPF)
    if geht and (f // 4) % 2:
        z[5], z[6], z[7] = "oosoo...oosoo.", "oo.ooo..oo.ooo", "ww..ww..ww..ww"
    if tatze is not None:                                # die vordere Tatze ist ausgestreckt
        z[5], z[6], z[7] = "oso.oo..oso...", "ooo.oo..ooo...", "www.ww..www..."
    if duckt:
        z = z[:5] + ["wwwwoo..wwwwoo"]
    if streckt:                                          # im Sprung: alle viere von sich
        z = z[:5] + ["osoo.....oosoo", "ww.........www"]
    schwanz(b, x - 7, y - len(z) + 2, f, wild)
    mal(b, x, y, z, TF)
    if tatze is not None:
        strich(b, [(x + 6, y - 3), (x + 10, y - 1 - tatze)], TF["o"], 2)
        b.rechteck(x + 12, y - 1 - tatze, 3, 2, WEISS)
    if kopf_dx:                                          # der Hals streckt sich mit
        b.rechteck(x + 5, y - 7, 2 + kopf_dx, 4, TF["o"])
        b.rechteck(x + 6, y - 7, 1, 2, TF["s"])
    kopf(b, x + 8 + kopf_dx, y - 4 + kopf_dy + (2 if duckt else 0), f, augen)


def tiger_rollt(b, x, y, f):
    """Der Tiger liegt auf dem Rücken, strampelt mit allen vieren und lacht; Rumpf 18 breit, Mitte bei x, der Kopf rechts daneben."""
    z = list(RUECKEN)
    if (f // 5) % 2:
        z[0], z[1], z[2], z[3] = "www.www...www.www.", "wpw.wpw...wpw.wpw.", ".oo..oo...oo..oo..", ".ss..ss...ss..ss.."
    x = round(x) + (0, 1, 0, -1)[(f // 5) % 4]
    schwanz(b, x - 10, y - 1, f, True)
    mal(b, x, y, z, TF)
    kopf(b, x + 11, y, f, "froh")


def hase(b, x, y, f, augen="auf"):
    """Kleiner Hase von vorn, 8 breit und 11 hoch; augen: auf, froh, kneift (vor Angst fest zu, die Pfoten an den Backen)."""
    z = list(HASE_AUF)
    if augen == "froh":
        z[5], z[6], z[7] = "hhkhhkhh", "hkhnnhkh", ".hhmmhh."
    elif augen == "auf" and zu(f, 48, 12):
        z[5] = "hzzhhzzh"
    if augen == "kneift":
        z[4], z[5], z[6], z[7], z[8] = "hkhhhhkh", "hhkhhkhh", "hkhnnhkh", "oohhhhoo", ".ohhhho."
    mal(b, x, y, z, HSF)


def stiebt(b, u, links, rechts, n, wucht):
    """Schneeklumpen fliegen links und rechts neben dem Tiger im Bogen davon; u = Bilder seit dem Anfang."""
    if 0 <= u < 20:
        for k in range(n):
            s = -1 if k % 2 else 1
            v, h = 0.25 + 0.11 * (k % 5), 1.0 + 0.16 * ((k * 3) % 5)
            px = (rechts if s > 0 else links) + s * v * u * wucht
            py = 11 - h * wucht * u + 0.075 * u * u * wucht
            if py < 13 and px < 51:
                b.rechteck(round(px), round(py), 2 if k % 3 else 1, 2 if k % 3 else 1, WEISS)


def palme(b):
    """Eine Palme am linken Rand: dort ist es warm."""
    b.rechteck(4, 4, 2, 10, (170, 104, 56))
    for x, y, breit in ((1, 1, 3), (6, 1, 3), (0, 2, 10), (0, 3, 2), (3, 3, 4), (8, 3, 2), (0, 4, 1), (9, 4, 1)):
        b.rechteck(x, y, breit, 1, (24, 130, 50))
    b.setze(3, 4, (110, 60, 40))                         # Kokosnüsse
    b.setze(6, 4, (110, 60, 40))


def haufen(b, x, breit, hoch):
    for k, weg in enumerate((0, 0, 1, 2, 4)[:hoch]):
        b.rechteck(x - breit + weg, 12 - k, 2 * (breit - weg) + 1, 1, HUEGEL)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, RAND, 2, WIESE)
        e.rechteck(0, 15, RAND, 1, WIESE_D)
        e.rechteck(RAND, 13, 64 - RAND, 1, WEISS)
        e.rechteck(RAND, 14, 64 - RAND, 1, SCHNEE)
        e.rechteck(RAND, 15, 64 - RAND, 1, SCHATTEN)
        palme(e)
        if e is leer or f < PLUMPS:
            haufen(e, HAUFEN, 8, 5)
    b = bild
    if f >= PLUMPS:                                      # vom Haufen bleibt nur ein flacher Rest
        b.rechteck(RAND + 1, 12, 27, 1, HUEGEL)
        b.rechteck(RAND + 3, 11, 24, 1, HUEGEL)
    # der Hase: vergnügt, zittert, kneift die Augen zu, staunt, macht mit
    if f < MIT:
        angst = SCHAUT <= f < STAUNT
        hx = HASE + ((f // 2) % 2 if angst else 0)
        hase(b, hx, 13, f, "kneift" if DUCKT <= f < STAUNT else "froh" if f >= STAUNT + 14 else "auf")
    else:                                                # er kommt näher und hüpft und hüpft
        u = f - MIT
        hase(b, wegpunkt(f, ((MIT, HASE), (BEIDE, HASE - 3))), 13 - round(3 * abs(math.sin(u * math.pi / 10))), f, "froh")
        if u > 10 and u % 10 < 5:                        # bei jedem Landen stiebt ein wenig Schnee
            for s in (-1, 1):
                b.setze(HASE - 3 + s * (5 + (u % 10) // 2), 12 - (u % 10) // 2, WEISS)
    # der Tiger
    if f < RIECHT:
        tiger(b, wegpunkt(f, ((KOMMT, -4), (RIECHT, STEHT))), 13, f, True)
    elif f < TATZE:
        nah = wegpunkt(f, ((RIECHT, 0), (RIECHT + 8, 1), (TATZE - 6, 1), (TATZE, 0)))
        tiger(b, STEHT, 13, f, kopf_dx=round(3 * nah), kopf_dy=round(3 * nah) + (f // 4) % 2 * (nah == 1))
    elif f < SCHAUT:
        u = (f - TATZE) % 16
        tiger(b, STEHT, 13, f, tatze=0 if u < 7 else 2 + (f // 2) % 2, augen="zu" if u >= 7 else "auf", kopf_dy=-1 if u >= 7 else 0)
        if u >= 7:                                       # er schüttelt die kalte Tatze, dass der Schnee fliegt
            for k in range(3):
                b.rechteck(STEHT + 12 + 3 * k, 8 + (u - 7 + 2 * k) % 6, 2 - k % 2, 1, WEISS)
    elif f < DUCKT:
        tiger(b, STEHT, 13, f)
    elif f < SPRINGT:
        tiger(b, STEHT + (0, 1, 0, -1)[(f // 3) % 4] * (f >= DUCKT + 6), 13, f, duckt=True, wild=True)
    elif f < PLUMPS:
        x, y = wurf((f - SPRINGT) / (PLUMPS - SPRINGT), STEHT, 13, LIEGT, 13, 2.5)
        tiger(b, x, max(11, y), f, streckt=True)
    else:
        stiebt(b, f - PLUMPS, 21, 42, 12, 1.0)           # der Haufen spritzt nach beiden Seiten weg
        if PLUMPS + 20 <= f < MIT:
            stiebt(b, (f - PLUMPS) % 20, 19, 47, 3, 0.6)
        tiger_rollt(b, LIEGT, 13, f)
    zeichen(b, f, "frage", RIECHT + 6, 20, 32, 1, (255, 240, 60))
    zeichen(b, f, "ausruf", SCHAUT, 14, 50, 3, (230, 40, 60))
    if f >= BEIDE:
        herzchen(b, 45, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 189)
