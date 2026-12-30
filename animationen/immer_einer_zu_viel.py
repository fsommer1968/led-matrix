"""Auf dem Schlitten ist nur Platz für drei, doch sie sind vier: Springt rechts der Pinguin auf, plumpst links der Hase in den Schnee, und springt der Hase links wieder auf, plumpst rechts der Pinguin herunter, hin und her und immer schneller. Da hüpft die Maus dem Bären auf den Kopf, ihr Platz ist frei, und alle vier sausen jubelnd davon."""
from szene import szene
from _form import mal
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "immer_einer_zu_viel"
TITEL = "Immer einer zu viel"
MODELL = "Opus 5.6"

WAND, KANTE, KUFE = (226, 44, 64), (255, 206, 60), (120, 70, 60)
HASE = [".ww...ww.", ".wp...pw.", ".wp...pw.", ".wwwwwww.", ".wkwwwkw.", ".wwwnwww.", "..wwwww..", ".wwwwwww.", "wwwwwwwww", ".wwwwwww.", ".www.www."]
MAUS = [".bb...bb.", "baabbbaab", ".bbbbbbb.", ".bkbbbkb.", ".bbbnbbb.", "..bbbbb..", ".bbbbbbb.", ".bb...bb."]
PINGU = ["..kkkkk..", ".kkkkkkk.", ".kwwkwwk.", ".kwewewk.", ".kwooowk.", ".kkkkkkk.", "kkwwwwwkk", "kwwwwwwwk", ".wwwwwww.", ".ooo.ooo."]
BAER = [".bb.....bb.", "bpbbbbbbbpb", ".bbbbbbbbb.", ".bkbbbbbkb.", ".bbbpppbbb.", ".bbppkppbb.", "..bbpppbb..", ".bbbbbbbbb.", "bbbbpppbbbb"]
HF = {"w": (250, 250, 255), "p": (255, 140, 176), "k": DUNKEL, "n": (255, 90, 130), "d": (130, 120, 170), "m": (200, 40, 80)}
MF = {"a": (255, 130, 170), "b": (204, 208, 232), "k": DUNKEL, "n": (255, 80, 130), "d": (100, 90, 150), "m": (200, 40, 80)}
PF = {"k": (60, 60, 150), "w": WEISS, "e": DUNKEL, "o": (255, 150, 30), "d": (120, 120, 170), "m": (200, 40, 80)}
BF = {"b": (190, 106, 48), "p": (246, 200, 140), "k": DUNKEL, "d": (112, 56, 26), "m": (170, 24, 56)}
PLATZ = (21, 31, 41)                                     # die drei Plätze auf dem Schlitten
SITZ = {"h": 15, "m": 13, "b": 13, "p": 15}              # so tief sitzt jeder darin, unterste Zeile der Figur
LINKS, RECHTS = 6, 57                                    # hier landet, wer herunterfällt
KOMMT = 14
# Bild, wer aufspringt (p = Pinguin von rechts, h = Hase von links), Dauer des Sprungs
SPRUENGE = ((42, "p", 16), (78, "h", 13), (108, "p", 10), (130, "h", 8), (149, "p", 8))
IDEE, HUEPFT, OBEN, STEIGT, DRIN, FAEHRT, ENDE = 174, 192, 206, 220, 234, 236, 306
TANNEN = (68, 92, 118, 143, 169, 194)


def figur(b, art, x, y, f, augen="auf", lacht=False, sitzt=False, klein=False, bis=99):
    """Eine der vier Figuren von vorn, Mitte x, unterste Zeile y; sitzt = die Füße sind nach dem Plumps im Schnee verschwunden, klein = nur Kopf und Füße, bis = darunter verdeckt sie der Schlitten."""
    z = list({"h": HASE, "m": MAUS, "p": PINGU, "b": BAER}[art])
    fb = {"h": HF, "m": MF, "p": PF, "b": BF}[art]
    a = 4 if art == "h" else 3
    k = "e" if art == "p" else "k"
    if augen == "zu" or augen == "auf" and zu(f, 50, {"h": 5, "m": 17, "p": 29, "b": 40}[art]) or augen == "froh" and (f // 9) % 2:
        z[a] = z[a].replace(k, "d")
    elif augen == "weit" and art != "p":
        z[a - 1] = z[a]
    if lacht:
        if art == "p":
            z[5] = ".kkmmmkk."
        elif art == "b":
            z[6] = "..bbmmmbb.."
        else:
            z[a + 2] = z[a + 2][:3] + "mmm" + z[a + 2][6:]
    if klein:
        z[6:] = ["..b...b.."]
    if sitzt:
        z = z[:-2]
    oben = round(y) - len(z) + 1
    z = z[:max(0, bis - oben + 1)]
    mal(b, x + 0.5, oben + len(z) - 1, z, fb)


def schlitten(b):
    """Langer roter Schlitten mit niedriger Wand, 34 breit; die Kufe ist vorn (rechts) hoch gebogen."""
    for y, x, w, c in ((12, 15, 33, KANTE), (13, 15, 33, WAND), (14, 13, 37, KUFE)):
        b.rechteck(x, y, w, 1, c)
    for x, y in ((50, 13), (51, 13), (51, 12), (50, 11), (49, 11), (48, 11)):
        b.setze(x, y, KUFE)


def sprung(a, z, p, hoch=4):
    """Bogen von a = (x, y) nach z; p = 0 bis 1."""
    p = min(1, max(0, p))
    return a[0] + (z[0] - a[0]) * p, a[1] + (z[1] - a[1]) * p - 4 * hoch * p * (1 - p)


def orte(f):
    """Ort jeder Figur (x, unterste Zeile) während des Hin und Her; wer aufspringt, schiebt die anderen vor sich her."""
    o = {"h": (PLATZ[0], SITZ["h"]), "m": (PLATZ[1], SITZ["m"]), "b": (PLATZ[2], SITZ["b"]),
         "p": (wegpunkt(f, ((KOMMT, 69), (KOMMT + 18, RECHTS))), 14)}
    plumps = None                                        # wer zuletzt gelandet ist und wann
    for t, wer, d in SPRUENGE:
        if f < t:
            break
        faellt = min(1, max(0, (f - t - 0.4 * d) / (0.6 * d + 6)))
        if wer == "p":
            px, py = sprung((RECHTS, 14), (PLATZ[2], SITZ["p"]), (f - t) / d)
            o = {"p": (px, py), "b": (max(PLATZ[1], min(PLATZ[2], px - 10)), SITZ["b"]), "m": (max(PLATZ[0], min(PLATZ[1], px - 20)), SITZ["m"]),
                 "h": sprung((PLATZ[0], SITZ["h"]), (LINKS, 14), faellt)}
            plumps = ("h", LINKS, t + d + 6)
        else:
            px, py = sprung((LINKS, 14), (PLATZ[0], SITZ["h"]), (f - t) / d)
            o = {"h": (px, py), "m": (min(PLATZ[1], max(PLATZ[0], px + 10)), SITZ["m"]), "b": (min(PLATZ[2], max(PLATZ[1], px + 20)), SITZ["b"]),
                 "p": sprung((PLATZ[2], SITZ["p"]), (RECHTS, 14), faellt)}
            plumps = ("p", RECHTS, t + d + 6)
    return o, plumps


def tanne(b, x, y):
    """Tanne in der Ferne, blass wie im Dunst, damit sie sich von den Köpfen abhebt."""
    x, y = round(x), round(y)
    for k, h in enumerate((0, 1, 2, 1, 2, 3, 2, 3)):
        b.rechteck(x - h, y - 8 + k, 2 * h + 1, 1, (156, 200, 250) if k in (0, 2, 5) else (56, 138, 186))
    b.setze(x, y, (84, 110, 160))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 15, TAG)
        e.rechteck(0, 15, 64, 1, SCHNEE)
    b = bild
    u = max(0, f - FAEHRT)                               # nun sausen sie los: die Tannen ziehen vorbei
    weit = 0.045 * min(u, 24) ** 2 + 2.16 * max(0, u - 24)
    for x in TANNEN:
        if u:
            tanne(b, x - weit, 14)
    hop = (f // 3) % 2 if u > 8 else 0
    o, plumps = orte(f)
    froh = f >= DRIN
    if f >= HUEPFT:                                      # die Maus springt dem Bären auf den Kopf
        o["m"] = sprung((PLATZ[0], SITZ["m"]), (PLATZ[1], 6), (f - HUEPFT) / (OBEN - HUEPFT), 2)
    if f >= STEIGT:                                      # ihr Platz ist frei, der Hase steigt ein
        o["h"] = sprung((LINKS, 14), (PLATZ[0], SITZ["h"]), (f - STEIGT) / (DRIN - STEIGT))
    for w in ("b", "m", "h", "p"):
        x, y = o[w]
        augen, lacht, sitzt = "auf", False, False
        if plumps and plumps[0] == w and plumps[2] <= f < plumps[2] + 12:
            augen, sitzt = "zu", True
        if froh:
            augen, lacht = "froh", True
        elif f < 34:
            lacht = w != "p"
        if w == "m" and IDEE <= f < HUEPFT:
            augen = "weit"
        obenauf = w == "m" and f >= HUEPFT + 4
        if any(t + 0.4 * d <= f < t + d for t, _, d in SPRUENGE) and w in "mb":
            augen = "zu"                                 # sie kneifen die Augen zu, wenn sie geschubst werden
        figur(b, w, x, y - (0 if obenauf else hop), f, augen, lacht, sitzt, obenauf, 12 if 15 < x < 47 else 14)
    if u:
        for x in range(0, 200, 9):                       # Spuren im Schnee sausen vorbei
            b.rechteck(round(x - weit), 15, 3, 1, SCHATTEN)
    schlitten(b)
    if plumps:
        v = f - plumps[2]
        if 0 <= v < 12:                                  # plumps: der Schnee stäubt zu beiden Seiten
            for s in (-1, 1):
                for k in range(2):
                    g = 2 if v < 6 else 1
                    b.rechteck(round(plumps[1] + s * (5 + (k + 1) * v * 0.3)), round(13 - k * v * 0.35), g, g, (176, 204, 255))
    if IDEE <= f < HUEPFT:                               # da hat die Maus eine Idee
        b.rechteck(21, 0, 2, 3, (255, 240, 90))
        b.rechteck(21, 4, 2, 1, (255, 240, 90))
    if u > 6:                                            # Schnee stiebt hinter den Kufen auf
        for k in range(5):
            q = (f * 2 + k * 3) % 11
            b.setze(12 - q, 14 - (k * 2 + f // 2) % 4, WEISS)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 232)
