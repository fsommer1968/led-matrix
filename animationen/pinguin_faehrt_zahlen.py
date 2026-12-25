"""Der kleine Pinguin läuft Schlittschuh, und hinter ihm bleibt eine helle Spur im Eis. Er fährt eine 3, dann eine 2 und eine 1, und zuletzt dreht er eine große runde Null. Da bekommt sie zwei Augen und einen Mund und lacht, und alle vier Zahlen leuchten bunt auf, und ringsum platzt ein kleines Feuerwerk."""
from szene import szene
from _brotdose import himmelsfeuer
from _form import mal
from _gestalten import huepft
from _kramkiste import abgetastet
from _raffen import gerafft
from _stell import zu

NAME = "pinguin_faehrt_zahlen"
TITEL = "Der Pinguin fährt Zahlen ins Eis"
MODELL = "Opus 5.6"

EIS, EIS_D, SPUR, WEISS, K = (58, 116, 214), (74, 134, 226), (226, 242, 255), (255, 255, 255), (20, 16, 50)
BUNT = ((255, 90, 110), (255, 206, 50), (120, 236, 130), (255, 150, 60))
#        Bahn der Ziffer, Beginn, Dauer
ZAHLEN = (((4, 6), (9, 6), (11, 7), (11, 8), (9, 10), (6, 10), (9, 10), (11, 11), (11, 13), (9, 14), (4, 14)),
          ((19, 7), (21, 6), (24, 6), (26, 7), (26, 9), (19, 14), (27, 14)),
          ((34, 8), (37, 6), (37, 10), (37, 14)),
          ((51, 6), (48, 7), (47, 9), (47, 11), (48, 13), (51, 14), (54, 13), (55, 11), (55, 9), (54, 7), (51, 6)))
ZEITEN = ((20, 54), (86, 48), (144, 26), (182, 50))
LACHT, BUNT_AB, ENDE = 240, 252, 316
LAEUFER = [".kkk.", "kwewo", "kwwwk", ".ooo."]


def pinguin(b, x, y, f, links, hop):
    """Kleiner Pinguin auf Schlittschuhen, 5 breit und 5 hoch, die Kufen auf Zeile y."""
    x, y = round(x), round(y) - hop
    z = list(LAEUFER)
    if zu(f, 48, 10):
        z[1] = "kwwwo"
    mal(b, x + 0.5, y - 1, z, {"k": (24, 34, 110), "w": WEISS, "e": K, "o": (255, 160, 40)}, links)
    b.rechteck(x - 1, y, 3, 1, (206, 216, 246))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, EIS)                   # Eisfläche mit ein paar Kratzern
        for x, y in ((14, 2), (31, 3), (43, 12), (59, 2), (2, 11), (30, 14)):
            e.rechteck(x, y, 3, 1, EIS_D)
        for x in range(64):                             # verschneites Ufer oben und unten
            e.rechteck(x, 0, 1, 2 if (x // 5) % 3 == 1 else 1, WEISS)
            e.setze(x, 15, WEISS)
    ort, links = (-6, 6), False
    for k, (punkte, (t, dauer)) in enumerate(zip(ZAHLEN, ZEITEN)):
        n = 60
        weg = abgetastet(punkte, n)
        q = min(1, max(0, (f - t) / dauer))
        c = SPUR if f < BUNT_AB + 5 * k else BUNT[k]
        huepf = huepft(f + 3 * k, 1, 10) if f >= BUNT_AB + 5 * k else 0
        for i in range(round(q * (n - 1)) + 1 if f >= t else 0):
            bild.rechteck(round(weg[i][0]), round(weg[i][1]) - huepf, 2, 1, c)
        if f >= t:
            i = round(q * (n - 1))
            ort = weg[i]
            links = i + 1 < n and weg[min(n - 1, i + 2)][0] < ort[0] - 0.05
    # zwischen den Zahlen gleitet er ohne Spur weiter
    hop = 0
    for k in range(4):
        t, dauer = ZEITEN[k]
        vor_t = ZEITEN[k - 1][0] + ZEITEN[k - 1][1] if k else 0
        vor = ZAHLEN[k - 1][-1] if k else (-6, 6)
        if vor_t <= f < t:
            p = (f - vor_t) / (t - vor_t)
            ziel = ZAHLEN[k][0]
            ort = (vor[0] + (ziel[0] - vor[0]) * p, vor[1] + (ziel[1] - vor[1]) * p)
            hop = round(2.4 * 4 * p * (1 - p)) if k else 0
            links = False
    if f >= LACHT - 8:                                  # am Schluss steht er stolz neben der Null
        p = min(1, (f - LACHT + 8) / 12)
        ort = (51 + (42 - 51) * p, 6 + 8 * p)
        links = f < LACHT + 4
        hop = huepft(f, 2, 10) if f >= BUNT_AB else 0
    elif f >= ZEITEN[3][0] + ZEITEN[3][1]:
        ort, links = ZAHLEN[3][-1], False
    if f >= LACHT:                                      # die Null bekommt ein Gesicht
        h = huepft(f + 9, 1, 10) if f >= BUNT_AB + 15 else 0
        for x in (50, 53):
            if zu(f, 40, 30):
                bild.setze(x, 10 - h, SPUR)
            else:
                bild.rechteck(x, 9 - h, 1, 2, WEISS)
        bild.rechteck(50, 12 - h, 4, 1, (255, 200, 210))
    if f >= BUNT_AB + 8:                                # und ringsum platzt es bunt
        himmelsfeuer(bild, f, tuple((BUNT_AB + 8 + 9 * k, (15, 31, 61, 15, 31, 61)[k], (5, 4, 5, 8, 9, 10)[k], 2, ((255, 120, 200), (255, 255, 140), (150, 255, 170), (255, 140, 120), (255, 240, 120), (255, 150, 220))[k]) for k in range(6)), EIS)
    pinguin(bild, ort[0] + 0.5, ort[1], f, links, hop)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
