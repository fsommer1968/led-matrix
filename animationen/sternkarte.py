"""Sternkarte: Beim Weihnachtsmann. Er sitzt mit Brille am Tisch vor einer großen dunkelblauen
Himmelskarte und plant die Route für Heiligabend nach den Sternen. Vom rot-weißen Nordpol-Pfahl am
linken Kartenrand aus tippt er mit dem goldenen Zeigestab einen Stern nach dem anderen an: Ein Funke
springt hinüber, der Stern blitzt auf (die Brille blitzt mit), und eine gepunktete goldene Linie
wächst Punkt für Punkt vom letzten Stern zum neuen. Unter jedem erreichten Stern geht im Häuschen
am unteren Kartenrand das Fenster an. Ist die Route fertig, fliegt ein kleiner Schlitten mit
Funkenspur die Punktlinie entlang (die Fenster blitzen, wenn er drüber ist) und zum Kartenrand
hinaus, der Weihnachtsmann winkt ihm nach. Dann erlischt die Route Strecke um Strecke von hinten,
und die Planung beginnt von vorn. Die Runde schließt ohne Sprung – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Karte mit schlichtem Rand, nur
sechs Sterne ohne Funkeln (bleibende Strahlen an den angetippten Sternen kosteten 8 KB und
verdeckten die Punktlinie), Häuschen aus drei Spalten, der Tisch aus zwei Rechtecken über die
ganze Breite, der Weihnachtsmann mit wenigen Armstellungen; es bewegt sich immer nur wenig zugleich.
"""
import math

from basis import BRAUN, GOLD, HAUT, ROT, WEISS, B, Bild, dimmen

NAME = "sternkarte"
TITEL = "Der Weihnachtsmann plant die Route"
MODELL = "Opus 5.5 hoch"

WAND = (10, 6, 26)
KARTE = (0, 12, 52)                            # dunkelblaue Himmelskarte
RAND = (45, 60, 130)
TISCH_KANTE = (66, 38, 9)                      # Holz sehr dunkel (leuchtet sonst orange)
TISCH = BRAUN
STERN_AUS = (110, 110, 140)                    # noch nicht angetippt
STERN_AN = (255, 230, 120)
PUNKT = GOLD
PUNKT_NEU = (255, 235, 150)
FUNKE = (255, 245, 200)
HAUS = (55, 65, 120)
DACH = (170, 180, 220)                         # Schnee auf dem Dach
FENSTER = (255, 200, 40)
GESCHENKT = (255, 255, 220)                    # Fenster blitzt, wenn der Schlitten drüber ist
BRILLE = (120, 175, 255)
NASE = (255, 110, 110)
STAB = GOLD
KUFE = GOLD

KX0, KY0, KX1, KY1 = 16, 0, 63, 11             # Karte mit Rand (einschließlich)
START = (19, 7)                                # Nordpol: hier beginnt die Route
STERNE = [(23, 4), (30, 2), (36, 6), (43, 3), (50, 5), (57, 2)]
HAUS_Y = 9                                     # Häuschen: Dach in Zeile 9, Wand in Zeile 10

# Weihnachtsmann (Blick nach rechts) ab Spalte 1, Zeile 1: m Mütze, w Pelz/Bart, h Haut,
# b Brille, a Auge, r Mantel; der Arm wird eigens gezeichnet
MANN = ["..mmmm...",
        ".mmmmmm..",
        "wwwwwwww.",
        "whhhbhb..",
        "whhhhhhn.",
        "wwwwwwww.",
        "rwwwwwww.",
        "rrwwwwww.",
        "rrrwwwwr.",
        "rrrrwwrr.",
        "rrrrrrrr."]
MANN_FARBEN = {"m": ROT, "w": WEISS, "h": HAUT, "b": BRILLE, "n": NASE, "r": ROT}
MX, MY = 1, 1

VOR = 6                                        # Ruhe am Anfang
TAKT = 26                                      # je Stern
FLUG = 7                                       # so lange fliegt der Funke
SCHLITTEN_AB, SCHLITTEN_DAUER = 170, 54
AUS_AB = 232                                   # danach verblassen Linie und Lichter


def punkte_der_strecke(a, b):
    """Punkte einer Teilstrecke im Abstand von etwa 2,5 Pixeln (ohne den Anfang)."""
    d = math.dist(a, b)
    n = max(2, round(d / 2.5))
    return [(round(a[0] + (b[0] - a[0]) * k / n), round(a[1] + (b[1] - a[1]) * k / n))
            for k in range(1, n)]


ROUTE = [START] + STERNE
STRECKEN = [punkte_der_strecke(ROUTE[i], ROUTE[i + 1]) for i in range(len(STERNE))]


def auf_route(s):
    """Punkt nach s Pixeln Weg entlang der Route (über den letzten Stern hinaus geradeaus)."""
    for i in range(len(ROUTE) - 1):
        a, b = ROUTE[i], ROUTE[i + 1]
        d = math.dist(a, b)
        if s <= d or i == len(ROUTE) - 2:
            t = s / d
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        s -= d


ROUTE_LAENGE = sum(math.dist(ROUTE[i], ROUTE[i + 1]) for i in range(len(ROUTE) - 1))


def karte(bild):
    bild.rechteck(KX0, KY0, KX1 - KX0 + 1, KY1 - KY0 + 1, RAND)
    bild.rechteck(KX0 + 1, KY0 + 1, KX1 - KX0 - 1, KY1 - KY0 - 1, KARTE)


def haeuschen(bild, x, licht):
    bild.setze(x, HAUS_Y, DACH)
    bild.rechteck(x - 1, HAUS_Y + 1, 3, 1, HAUS)
    if licht:
        bild.setze(x, HAUS_Y + 1, licht)


def nordpol(bild):
    """Rot-weißer Pfahl am linken Kartenrand: Hier beginnt die Route."""
    for k in range(4):
        bild.setze(START[0], START[1] + k, ROT if k % 2 == 0 else WEISS)


def mann(bild, haltung, glanz=False):
    bild.figur(MX, MY, MANN, MANN_FARBEN)
    if glanz:                                                        # die Brille blitzt
        bild.setze(MX + 6, MY + 3, WEISS)
    if haltung == "zeigt":                                           # zeigt mit dem Stab zur Karte
        bild.rechteck(MX + 8, MY + 6, 2, 1, ROT)
        bild.setze(MX + 10, MY + 5, HAUT)
        bild.linie(MX + 11, MY + 4, MX + 13, MY + 2, STAB)
        return
    bild.rechteck(MX + 11, MY + 10, 4, 1, STAB)                      # Stab liegt auf dem Tisch
    if haltung == "ruht":                                            # Hand ruht auf dem Tisch
        bild.rechteck(MX + 8, MY + 9, 2, 1, ROT)
        bild.setze(MX + 10, MY + 10, HAUT)
    else:                                                            # winkt dem Schlitten nach
        bild.setze(MX + 8, MY + 6, ROT)
        bild.setze(MX + 9, MY + 5, ROT)
        bild.setze(MX + 9 + (haltung == "winkt1"), MY + 4 - (haltung == "winkt1"), HAUT)


def schlitten(bild, x, y):
    """Kleiner Schlitten, x/y = Mitte der Kufe; bleibt innerhalb der Karte."""
    for px, py, farbe in ((x - 2, y - 2, ROT), (x - 2, y - 1, ROT), (x - 1, y - 1, ROT), (x, y - 1, ROT),
                          (x + 1, y - 1, ROT), (x + 2, y - 1, KUFE),
                          (x - 2, y, KUFE), (x - 1, y, KUFE), (x, y, KUFE), (x + 1, y, KUFE)):
        if KX0 < px < KX1:
            bild.setze(px, py, farbe)


def bilder():
    liste = []
    spitze = (MX + 13, MY + 2)
    for f in range(255):
        bild = Bild(WAND)
        karte(bild)
        bild.rechteck(0, 12, B, 1, TISCH_KANTE)
        bild.rechteck(0, 13, B, 3, TISCH)
        nordpol(bild)
        aus = max(0, f - AUS_AB)                                     # verblassen am Ende
        haltung, glanz = "ruht", False
        s = f - SCHLITTEN_AB
        sx_schlitten = None
        if 0 <= s < SCHLITTEN_DAUER:
            weg = (ROUTE_LAENGE + 12) * s / (SCHLITTEN_DAUER - 1)
            sx_schlitten, sy_schlitten = (round(v) for v in auf_route(weg))
            if s > 4:
                haltung = "winkt1" if (s // 5) % 2 else "winkt0"
        for i, (sx, sy) in enumerate(STERNE):
            t = f - (VOR + i * TAKT)
            if 0 <= t < FLUG + 4:
                haltung = "zeigt"
            if 2 <= t < 2 + FLUG:                                    # Funke fliegt vom Stab zum Stern
                u = (t - 2 + 1) / FLUG
                bild.setze(spitze[0] + (sx - spitze[0]) * u, spitze[1] + (sy - spitze[1]) * u, FUNKE)
            an = t >= 2 + FLUG
            punkte = STRECKEN[i]
            gezeigt = len(punkte) if t >= 2 + FLUG + 2 * len(punkte) else max(0, (t - 2 - FLUG) // 2)
            if aus:                                                  # erlischt Strecke um Strecke
                if i >= len(STERNE) - aus // 3:
                    gezeigt, an = 0, False
            for k, p in enumerate(punkte[:gezeigt]):
                bild.setze(*p, PUNKT_NEU if k == gezeigt - 1 and gezeigt < len(punkte) else PUNKT)
            licht = None
            if an and gezeigt == len(punkte):
                licht = FENSTER
                if sx_schlitten is not None and abs(sx_schlitten - sx) <= 1:
                    licht = GESCHENKT                                # der Schlitten ist da
            haeuschen(bild, sx, licht)
            if an and t < 2 + FLUG + 4:                              # Stern blitzt auf, die Brille auch
                glanz = True
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(sx + dx, sy + dy, STERN_AN)
            bild.setze(sx, sy, STERN_AN if an else STERN_AUS)
        if sx_schlitten is not None:                                 # Schlitten fliegt die Route entlang
            for k, abstand in enumerate((5, 9)):                     # Funkenspur dahinter
                if (s + k) % 3:
                    fx, fy = auf_route(max(0, weg - abstand))
                    if KX0 < round(fx) < KX1:
                        bild.setze(fx, fy - 1, dimmen(FUNKE, 0.8 - 0.3 * k))
            schlitten(bild, sx_schlitten, sy_schlitten)
        mann(bild, haltung, glanz)
        liste.append(bild)
    return liste
