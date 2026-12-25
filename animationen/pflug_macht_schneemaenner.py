"""Der orange Schneepflug fährt durch den tiefen Schnee und schluckt ihn vorne weg. Da rumpelt es in seinem Kasten, und hinten plumpst ein fertiger Schneemann mit Hut und Möhre heraus, dann noch einer und noch einer. Als er am Ende der Straße ist, steht hinter ihm eine ganze Reihe Schneemänner und winkt."""
from szene import szene
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _stell import zu

NAME = "pflug_macht_schneemaenner"
TITEL = "Der Schneepflug macht Schneemänner"
MODELL = "Opus 5.6"

HIMMEL, STRASSE, STRASSE_D = (26, 44, 128), (96, 100, 150), (70, 74, 120)
SCHNEE, SCHNEE_D, WEISS, K = (238, 243, 255), (184, 200, 244), (252, 253, 255), (30, 22, 56)
ORANGE, ORANGE_D, GELB = (255, 140, 30), (206, 90, 20), (255, 220, 70)
FAEHRT, RAUS, WINKT, ENDE = 14, 214, 232, 304
HOCH = 5                                                # so tief liegt der Schnee
PLAETZE = (6, 18, 30, 42)
MANN = ["..hhh..", ".hhhhh.", ".wkwkw.", ".wwoww.", "..www..", ".sssss.", "wwwwwww", "wwwkwww", ".wwwww."]
HUETE = ((130, 80, 220), (230, 50, 80), (40, 160, 90), (240, 160, 30))
SCHALS = ((255, 90, 110), (90, 190, 255), (255, 214, 60), (255, 130, 220))


def schneemann(b, x, y, k, f, winkt):
    """Fertiger Schneemann von vorn, 7 breit und 9 hoch, mit Armen aus Zweigen."""
    z = list(MANN)
    if zu(f, 50, 9 * k + 4):
        z[2] = ".wwwww."
    x, y = round(x), round(y)
    for s in (-1, 1):
        oben = 1 + (f // 6 + k + (s > 0)) % 2 if winkt else 0
        b.setze(x + 3 * s, y - 3, (206, 140, 90))
        b.setze(x + 4 * s, y - 3 - (oben > 0), (206, 140, 90))
        if oben:
            b.setze(x + 4 * s, y - 3 - oben, (206, 140, 90))
    mal(b, x + 0.5, y, z, {"h": HUETE[k], "w": WEISS, "k": K, "o": (255, 130, 30), "s": SCHALS[k]})


def pflug(b, x, y, f, faehrt, wackelt):
    """Schneepflug von der Seite, 21 breit und 11 hoch, fährt nach rechts; hinten der Kasten mit der Klappe, vorn die Schaufel."""
    x, y = round(x), round(y)
    o = y - 10 - wackelt
    b.rechteck(x - 10, o + 2, 11, 7 + wackelt, ORANGE)  # Kasten
    b.rechteck(x - 10, o + 2, 11, 1, (255, 190, 90))
    b.rechteck(x - 11, o + 4, 1, 5, ORANGE_D)           # Klappe hinten
    b.rechteck(x - 8, o + 4, 7, 3, (255, 255, 255))     # Schneeflocke auf dem Kasten
    for dx, dy in ((0, 0), (2, 0), (1, 1), (0, 2), (2, 2)):
        b.setze(x - 6 + dx, o + 4 + dy, (90, 170, 255))
    b.rechteck(x + 1, y - 9, 6, 8, ORANGE)              # Führerhaus
    b.rechteck(x + 2, y - 8, 4, 4, (190, 226, 255))
    b.rechteck(x + 3, y - 7, 2, 1, (255, 120, 160))     # am Steuer sitzt die Maus
    b.rechteck(x + 3, y - 6, 3, 2, (190, 194, 220))
    b.setze(x + 5 - (0 if not zu(f, 40, 5) else 0), y - 6, K)
    b.rechteck(x + 3, y - 10, 2, 1, GELB if (f // 5) % 2 else (180, 110, 30))
    b.rechteck(x - 10, y - 2, 18, 1, ORANGE_D)
    for r in (-7, 4):                                   # Räder
        b.rechteck(x + r - 1, y - 2, 4, 3, K)
        b.rechteck(x + r + ((f // 3) % 2 if faehrt else 0), y - 1, 1, 1, (200, 206, 240))
    b.rechteck(x + 7, y - 2, 2, 1, ORANGE_D)
    for k, w in enumerate((1, 1, 2, 2, 3)):             # Schaufel
        b.rechteck(x + 8, y - 4 + k, w, 1, GELB)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((5, 2), (23, 1), (41, 3), (58, 1)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 13, 64, 2, STRASSE)
        e.rechteck(0, 15, 64, 1, STRASSE_D)
    x = -14 + (f - FAEHRT) * 92 / (RAUS - FAEHRT) if f >= FAEHRT else -14
    # der tiefe Schnee vor dem Pflug, mit sanften Buckeln
    kante = max(0, round(x) + 10)
    for e in (leer, bild):
        for sx in range(0 if e is leer else kante, 64):
            h = HOCH + (1 if (sx // 7) % 3 == 1 else 0)
            e.rechteck(sx, 14 - h, 1, h, SCHNEE)
            e.setze(sx, 14 - h, WEISS)
    if f < RAUS:                                        # Schnee wirbelt an der Schaufel
        for k in range(4):
            u = (f + 4 * k) % 12
            if kante < 62:
                bild.setze(kante + 1 - u // 3, 8 - (u * (12 - u)) // 9, WEISS)
    # Schneemänner plumpsen hinten heraus
    rumpelt = 0
    for k, px in enumerate(PLAETZE):
        t = FAEHRT + (px + 14 + 16) * (RAUS - FAEHRT) / 92
        if t - 16 <= f < t:
            rumpelt = (f // 2) % 2
        if f >= t:
            u = f - t
            hop = round(3 * (1 - (u / 5 - 1) ** 2)) if u < 10 else 1 if 12 <= u < 15 else huepft(f + 4 * k, 1, 9) if f >= WINKT else 0
            schneemann(bild, px + max(0, 6 - 0.6 * u), 13 - max(0, hop), k, f, f >= WINKT)
    if FAEHRT <= f < RAUS:
        pflug(bild, x, 14, f, True, rumpelt)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
