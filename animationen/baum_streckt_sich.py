"""Der kleine Christbaum steht zwischen zwei großen, die tragen einen Stern, nur er hat keinen und schaut sehnsüchtig zum Himmel hinauf. Da macht er sich lang und länger, wächst an der Eule und an der Wolke vorbei bis zu den Sternen und schnappt sich einen, schnellt zurück wie ein Gummiband, und nun leuchtet auf seiner Spitze der schönste von allen."""
import math

from szene import szene
from _buehne import scheibe
from _form import mal, oval
from _krimskrams import schneestaub, wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, WEISS
from _raffen import gerafft
from _schatulle import dicke_eule, sparblende
from _stell import zu

NAME = "baum_streckt_sich"
TITEL = "Der Baum streckt sich"
MODELL = "Opus 5.6"

HIMMEL = (18, 34, 112)
GRUEN, TIEF = (40, 190, 90), (20, 130, 64)
FERN, FERN_H = (12, 104, 78), (30, 140, 104)
GOLD, KERN = (255, 214, 60), (255, 250, 200)
STAMM = (170, 96, 50)
CX, FUSS = 32, 13
KLEIN, HOCH = 9, 53                                      # Höhe des Baums (ohne Stamm) klein und ganz lang
STERNHIMMEL = [(4, -33), (14, -38), (24, -44), (60, -43), (9, -45), (49, -30), (19, -31), (58, -28), (12, -22), (5, -16), (57, -14), (40, -26), (8, -5), (60, -4), (22, -14)]
GRIFF = -40                                              # hier hängt der Stern, den er sich holt
SCHAUT, DEHNT, LANG, SCHNAPP, ZURUECK, UNTEN = 14, 60, 150, 156, 172, 182
JUBELT, ENDE = 200, 262


def stern(b, x, y, gross=True):
    """Fünfzackiger Stern, groß 7 breit und 5 hoch, klein 5 breit und 4 hoch, unterste Zeile y."""
    if gross:
        mal(b, x + 0.5, y, ["...s...", "sssssss", ".skkks.", ".sskss.", ".s...s."], {"s": GOLD, "k": KERN})
    else:
        mal(b, x + 0.5, y, ["..s..", "sssss", ".sss.", ".s.s."], {"s": GOLD})


def grosser_baum(b, x, v):
    """Großer Nachbar mit Stern, etwas dunkler, 13 breit."""
    b.rechteck(x - 1, 13 + v, 3, 1, STAMM)
    for k, h in enumerate((0, 1, 2, 3, 2, 4, 5, 6, 7)):
        b.rechteck(x - h, 4 + k + v, 2 * h + 1, 1, FERN)
        if k in (3, 8):
            b.setze(x - h, 4 + k + v, FERN_H)
            b.setze(x + h, 4 + k + v, FERN_H)
    for q, r, c in ((-1, 6, (255, 70, 90)), (2, 9, (255, 206, 60)), (-3, 11, (90, 180, 255)), (4, 12, (255, 70, 90))):
        b.setze(x + q, r + v, c)
    stern(b, x, 4 + v, False)


def baum(b, f, spitze, v, augen="auf", mund="zu", blick=(0, 0), breit=0, bunt=0):
    """Der kleine Baum: oben der Kopf mit dem Gesicht, der nie größer wird, darunter dehnt sich der Leib wie ein Gummiband bis zum Boden."""
    y0 = round(spitze) + v
    lang = FUSS - round(spitze)
    duenn = 5 if lang < 14 else 4 if lang < 18 else 3 if lang < 24 else 2
    b.rechteck(CX - 1, FUSS + v, 3, 1, STAMM)
    for k in range(lang):
        rest = lang - 1 - k
        h = (0, 1, 2, 3, 4, 5, 5, 6, 6)[k] if k < 9 else 0
        if lang > 9 and (k > 8 or k == 8):
            h = max(duenn, 7 - rest if rest < 5 else 0, min(6, duenn + (0, 1, 2, 3, 3)[(k - 8) % 5]))      # Zweigstufen wie bei einer hohen schlanken Tanne
        if breit and k > 3:
            h += breit
        y = y0 + k
        if -1 <= y < 16:
            b.rechteck(CX - h, y, 2 * h + 1, 1, GRUEN)
            if k > 1:
                b.setze(CX - h, y, TIEF)
                b.setze(CX + h, y, TIEF)
    ey = y0 + min(4, lang - 4)
    for s in (-1, 1):
        ex = CX + (1 if s > 0 else -2)                   # linke Spalte des Auges
        if augen == "zu" or augen == "auf" and zu(f, 50, 8) or augen == "froh" and (f // 9) % 2:
            b.rechteck(ex, ey, 2, 1, DUNKEL)
        else:
            b.rechteck(ex, ey - 1, 2, 2, WEISS)
            b.setze(ex + (1 if blick[0] > 0 else 0 if blick[0] < 0 else (s < 0)), ey - (blick[1] < 0), DUNKEL)
    if mund in ("lacht", "traurig"):
        d, m = (-1, 3) if mund == "lacht" else (1, 2)
        b.rechteck(CX - 1, ey + m, 3, 1, (110, 16, 50))
        for s in (-2, 2):
            b.setze(CX + s, ey + m + d, (110, 16, 50))
    elif mund == "o":
        b.rechteck(CX - 1, ey + 2, 3, 2, (110, 16, 50))
    else:
        b.rechteck(CX - 1, ey + 2, 3, 1, (110, 16, 50))
    for k in range(bunt):                                # seine eigenen Lichter
        q, r, c = ((-5, 7, (255, 70, 90)), (4, 5, (90, 200, 255)), (-4, 5, (255, 220, 70)), (5, 7, (255, 120, 220)))[k]
        b.setze(CX + q, y0 + r, c)


def wolke(b, x, y, f, wach):
    """Wolke mit Gesicht, 17 breit; wach = sie staunt."""
    oval(b, x, y + 1, 8, 2.4, (214, 226, 255))
    scheibe(b, x - 3, y - 1, 2.6, (214, 226, 255))
    scheibe(b, x + 3, y - 2, 3.2, (214, 226, 255))
    for s in (-2, 2):
        b.rechteck(x + s, y - (1 if wach else 0), 1, 2 if wach else 1, DUNKEL)
        if not wach:
            b.setze(x + s + (1 if s > 0 else -1), y, DUNKEL)
    b.rechteck(x, y + 2, 1 + wach, 1 + wach, (150, 40, 90))


def extra(bild, f, leer):
    b = bild
    # wie hoch die Spitze ist: erst langsam, dann immer weiter, zurück in zehn Bildern, dann zweimal gestaucht
    lang = wegpunkt(f, ((DEHNT, KLEIN), (DEHNT + 14, 15), (DEHNT + 22, 14), (LANG - 14, HOCH - 4), (LANG, HOCH - 4), (SCHNAPP, HOCH)))
    breit = 0
    if ZURUECK <= f < UNTEN:
        p = (f - ZURUECK) / (UNTEN - ZURUECK)
        lang = HOCH - (HOCH - KLEIN) * p * p
    elif f >= UNTEN:
        u = f - UNTEN
        lang = KLEIN + (-2, -2, -1, 0, 0, -1, -1, 0, 0, 0)[u // 2] if u < 20 else KLEIN
        breit = 1 if u < 4 else 0
    spitze = FUSS - lang
    # der Blick folgt der Spitze, am Boden steht er fest; oben rückt sie tiefer ins Bild, damit der Stern Platz hat
    platz = wegpunkt(f, ((LANG - 44, 2), (LANG - 18, 9), (SCHNAPP, 9), (SCHNAPP + 6, 7), (ZURUECK, 7), (UNTEN, 4)))
    v = max(0, round(platz) - round(spitze)) if f < UNTEN else 0
    if LANG - 14 <= f < LANG - 4:                        # nur noch ein kleines Stück, er reckt sich
        spitze -= (f // 3) % 2
    for e in (bild, leer):
        w = v if e is bild else 0
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in STERNHIMMEL:
            if abs(x - CX) > 6:
                e.setze(x, y + w, (200, 210, 255))
        e.rechteck(0, 14 + w, 64, 1, SCHNEE)
        e.rechteck(0, 15 + w, 64, 1, SCHATTEN)
    for x in (9, 55):
        grosser_baum(b, x, v)
    scheibe(b, 11, -38 + v, 4.2, (255, 240, 180))        # der Mond
    scheibe(b, 13, -39 + v, 3.4, HIMMEL)
    for x, y in ((21, -47), (43, -40), (55, -44), (50, -34)):
        stern(b, x, y + v, False)
    dicke_eule(b, 13, -9 + v + (f // 6) % 2, f, "auf", 1 + (f // 4) % 2)
    wolke(b, 50, -21 + v, f, spitze < -16)
    # der Baum
    augen, mund, blick = "auf", "zu", (0, 0)
    if f < DEHNT:
        mund = "traurig"
        blick = (0, 0) if f < SCHAUT else (-1, 0) if f < SCHAUT + 10 else (1, 0) if f < SCHAUT + 20 else (0, -1)
    elif f < SCHNAPP:
        blick, mund = (0, -1), "o" if LANG - 14 < f < LANG - 6 else "zu"
        if f < DEHNT + 16 or f >= LANG - 6:
            augen = "zu"                                 # er strengt sich an
    else:
        mund = "lacht"
        augen = "froh" if f >= JUBELT else "auf"
    if f >= JUBELT:                                      # vor Freude federt er
        spitze += (f // 5) % 2
    bunt = 0 if f < JUBELT else min(4, 1 + (f - JUBELT) // 6)
    baum(b, f, spitze, v, augen, mund, blick, breit, bunt)
    stern(b, CX, round(spitze) + v if f >= SCHNAPP else GRIFF + v)
    if SCHNAPP <= f < SCHNAPP + 14:                      # Funkeln beim Schnappen
        r = 4 + (f - SCHNAPP) * 0.5
        for k in range(8):
            w = k * math.pi / 4 + 0.4
            b.setze(CX + r * 1.3 * math.cos(w), GRIFF - 2 + v + r * math.sin(w), KERN if k % 2 else (255, 170, 60))
    schneestaub(b, CX, 13, f - UNTEN, 8)
    if f >= JUBELT + 6:
        for s in (-1, 1):                                # sein Stern strahlt
            if (f // 5) % 2:
                b.rechteck(CX + s * 6 - (s < 0), 2, 2, 1, KERN)
                b.setze(CX + s * 5, 0, KERN)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 250)
