"""Tröte auf die Nase: Silvesternacht, zwei Nachbarn mit Partyhütchen stehen sich im Profil
gegenüber. Der linke hat die aufgerollte Papiertröte im Mund, bläst die Backe auf – die Tröte rollt
sich quer durchs Bild aus und trifft den rechten mitten auf die Nase: Funken, der Kopf zuckt
zurück, das Auge kneift, die Nase leuchtet rot. Die Tröte schnurrt zurück, der linke nimmt sie
herunter und lacht. Der rechte schaut böse, hebt seine eigene Tröte an den Mund und trötet zurück:
Jetzt bekommt der linke eins auf die Nase und der rechte lacht – worauf der linke wieder ansetzt.
Die Runde geht ohne Sprung in sich über (zwei Hälften, 127 und 128 Bilder). 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand ohne Schmuck (drei Luftschlangen an
der Decke kosteten 13000 Bytes), beide Köpfe aus derselben Form (der rechte gespiegelt) mit
gleichen Spalten links und rechts der Hutspitze, Hütchen ohne Pony darunter, Hemd als Block mit
einer Stufe, die Tröte waagerecht mit festen Streifen im Sechsertakt, die Rolle als kleine Scheibe
aus zwei Ringen mit Kern; heruntergenommen schaut sie nur drei Zeilen hoch ins Bild.
"""
from basis import GELB, HAUT, LILA, PINK, TUERKIS, WEISS, Bild, dimmen

NAME = "troete"
TITEL = "Tröte auf die Nase"
MODELL = "Fable xhigh"

WAND = (10, 0, 26)                             # Zimmer bei Nacht (große Fläche, fast schwarz)
AUGE = (40, 15, 15)
MUND = (130, 0, 25)
WANGE = (240, 100, 110)
NASE_ROT = (255, 0, 0)
NASE_DUNKEL = (170, 0, 20)                     # die getroffene Nase pocht zwischen beiden Tönen
NASE_ROSA = (240, 100, 110)

# Kopf im Profil, Blick nach rechts, 11 breit: p Bommel, k Hütchen, b Hutband, h Haar, H Haut, N Nase
KOPF = ["....p......",
        "....k......",
        "...kkk.....",
        "..kkkkk....",
        "bbbbbbbb...",
        "hhHHHHHH...",
        "hhHHHHHHH..",
        "hhHHHHHHHN.",
        "hhHHHHHHHNN",
        "hhHHHHHHH..",
        "..HHHHHHH..",
        "..HHHHHHH..",
        "...HHH....."]
HEMD = ["..jjjjjjj..", "..jjjjjjj..", "jjjjjjjjjjj"]                    # Zeilen 13 bis 15, bewegt sich nicht
ROLLE = {5: [".ooo.", "oiiio", "oioio", "oiiio", ".ooo."],
         4: [".oo.", "oiio", "oiio", ".oo."],
         3: ["ooo", "oio", "ooo"]}

# Ablauf einer Hälfte (Bilder seit Beginn): der Bläser …
PUFF, AUS, HALT, EIN, PAUSE, SENKEN = 10, 24, 52, 64, 70, 80
# … und der Getroffene: sieht die Tröte kommen, hebt später die eigene
SIEHT, HEBEN, OBEN = 16, 100, 112
VOLL = 36                                      # ausgerollte Länge (bis an die Nase gegenüber)
UNTEN = (-3, 7)                                # Versatz der heruntergenommenen Tröte
HAELFTEN = (127, 128)                          # links bläst 127 Bilder lang, rechts 128


class Seite:
    """Eine der beiden Figuren; rechnet Spalten der Zeichnung (Blick nach rechts) ins Bild um."""

    def __init__(self, links, start, dauer, **farben):
        self.links, self.start, self.dauer = links, start, dauer
        self.__dict__.update(farben)

    def setze(self, bild, c, r, farbe):
        bild.setze(1 + c if self.links else 62 - c, r, farbe)

    def rechteck(self, bild, c0, r0, b, h, farbe):
        for r in range(r0, r0 + h):
            for c in range(c0, c0 + b):
                self.setze(bild, c, r, farbe)

    def figur(self, bild, c0, r0, zeilen, farben):
        for dr, zeile in enumerate(zeilen):
            for dc, z in enumerate(zeile):
                if z != ".":
                    self.setze(bild, c0 + dc, r0 + dr, farben[z])


LINKS = Seite(True, 0, HAELFTEN[0], hut=(255, 30, 0), band=GELB, bommel=GELB, haar=(125, 30, 0),
              hemd=(0, 140, 40), stueck=WEISS, t1=PINK, t2=GELB)
RECHTS = Seite(False, HAELFTEN[0], HAELFTEN[1], hut=(0, 60, 255), band=WEISS, bommel=WEISS,
               haar=(130, 130, 155), hemd=(200, 70, 0), stueck=GELB, t1=TUERKIS, t2=LILA)


def zustand(s, f):
    """Was die Figur s im Bild f tut: Kopfversatz, Auge, Mund, Backe, Tröte (Versatz, Länge)."""
    t = (f - s.start) % 255
    z = dict(dx=0, dy=0, auge="auf", mund="zu", backe=False, ox=0, oy=0, laenge=0, funke=-1)
    lacht = dict(auge="froh", mund="lach", dy=int(f % 5 < 2), ox=UNTEN[0], oy=UNTEN[1])   # 255 = 51 × 5
    if t < s.dauer:                                                  # diese Figur trötet
        z.update(mund=None)
        if t < PUFF:                                                 # holt Luft, zielt
            z.update(auge="boese", backe=t >= 4)
        elif t < AUS:                                                # die Tröte rollt sich aus
            p = (t - PUFF + 1) / (AUS - PUFF)
            z.update(backe=True, laenge=round((VOLL - 1) * (1 - (1 - p) ** 1.6)))
        elif t < HALT:                                               # drückt auf die Nase, zittert
            z.update(backe=True, auge="froh", laenge=VOLL - ((t - AUS) // 2) % 2, funke=t - AUS)
        elif t < EIN:                                                # schnurrt zurück
            p = (t - HALT + 1) / (EIN - HALT)
            z.update(auge="froh", laenge=round(VOLL * (1 - p ** 1.6)))
        elif t < PAUSE:
            pass
        elif t < SENKEN:                                             # nimmt die Tröte herunter
            p = (t - PAUSE + 1) / (SENKEN - PAUSE)
            z.update(mund="zu", ox=round(UNTEN[0] * p), oy=round(UNTEN[1] * p))
        else:                                                        # lacht den anderen aus
            z.update(lacht)
    else:                                                            # diese Figur wird getroffen
        t -= s.dauer
        z.update(ox=UNTEN[0], oy=UNTEN[1])
        if t < SIEHT:                                                # lacht noch
            z.update(lacht)
        elif t < AUS:                                                # sieht die Tröte kommen
            z.update(auge="gross")
        elif t < HALT:                                               # Treffer: Kopf zuckt zurück
            z.update(auge="kneif", dx=-2 if t < AUS + 3 else -1)
        elif t < HALT + 8:
            z.update(auge="zu")
        elif t < HEBEN:                                              # schaut böse, schüttelt sich kurz
            z.update(auge="boese", dx=-((t - 62) // 3 % 2) if 62 <= t < 74 else 0)
        elif t < OBEN:                                               # hebt die eigene Tröte
            p = 1 - (t - HEBEN + 1) / (OBEN - HEBEN)
            z.update(auge="boese", ox=round(UNTEN[0] * p), oy=round(UNTEN[1] * p))
        else:
            z.update(auge="boese", mund=None, ox=0, oy=0)
    # Nase: nach dem Treffer rot und pochend, dann rosa, bis der eigene Treffer sitzt
    seit = (f - (s.start + s.dauer + AUS)) % 255
    if seit < 70:
        z["nase"] = NASE_DUNKEL if seit >= 28 and (seit // 5) % 2 else NASE_ROT
    else:
        z["nase"] = NASE_ROSA if seit < 127 else HAUT
    return z


def kopf(bild, s, z):
    dx, dy = z["dx"], z["dy"]
    s.figur(bild, dx, dy, KOPF, {"p": s.bommel, "k": s.hut, "b": s.band, "h": s.haar, "H": HAUT,
                                 "N": z["nase"]})
    if z["backe"]:                                                   # dicke Backe beim Blasen
        s.rechteck(bild, 3 + dx, 8 + dy, 3, 3, WANGE)
    auge = z["auge"]
    if auge in ("auf", "boese", "gross"):
        s.setze(bild, 6 + dx, 6 + dy, WEISS)
        s.setze(bild, 7 + dx, 6 + dy, AUGE)
        if auge == "boese":                                          # Braue tief
            s.rechteck(bild, 6 + dx, 5 + dy, 2, 1, AUGE)
        elif auge == "gross":
            s.rechteck(bild, 6 + dx, 5 + dy, 2, 1, WEISS)
    elif auge == "kneif":
        for c, r in ((6, 5), (7, 6), (6, 7)):
            s.setze(bild, c + dx, r + dy, AUGE)
    else:                                                            # froh oder zu: ein Strich
        s.rechteck(bild, 6 + dx, 6 + dy, 2, 1, AUGE)
    if z["mund"] == "zu":
        s.rechteck(bild, 7 + dx, 10 + dy, 2, 1, MUND)
    elif z["mund"] == "lach":
        s.rechteck(bild, 6 + dx, 9 + dy, 3, 2, MUND)
        s.setze(bild, 8 + dx, 9 + dy, WEISS)
    s.figur(bild, 0, 13, HEMD, {"j": s.hemd})


def troete(bild, s, z):
    """Tröte: Mundstück, gestreifter Schlauch, Rolle am Ende; darunter Hand und Ärmel."""
    ox, oy, n = z["ox"], z["oy"], 2 + z["laenge"]
    s.rechteck(bild, 10 + ox, 13 + oy, 2, 3, s.hemd)                # Ärmel
    s.rechteck(bild, 10 + ox, 11 + oy, 2, 2, HAUT)                  # Hand
    s.rechteck(bild, 9 + ox, 9 + oy, 2, 2, s.stueck)
    for c in range(11, 11 + n):
        s.rechteck(bild, c + ox, 9 + oy, 1, 2, s.t2 if (c - 11) // 3 % 2 else s.t1)
    g = 5 if z["laenge"] < 8 else (4 if z["laenge"] < 20 else 3)
    s.figur(bild, 11 + n + ox, 11 - g + oy, ROLLE[g], {"o": s.t1, "i": s.t2})
    k = z["funke"]                                                   # Funken am Treffer
    if 0 <= k < 9:
        e = 13 + n                                                   # rechte Spalte der Rolle
        for dc, farbe in ((0, WEISS), (-3, GELB), (2, GELB)):
            s.setze(bild, e + dc + (dc > 0) * (k // 3) - (dc < 0) * (k // 3), 6 - k // 3,
                    farbe if k < 6 else dimmen(farbe, 0.5))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        zustaende = [(s, zustand(s, f)) for s in (LINKS, RECHTS)]
        for s, z in zustaende:
            kopf(bild, s, z)
        for s, z in sorted(zustaende, key=lambda sz: sz[1]["laenge"]):   # die ausgerollte Tröte liegt vorn
            troete(bild, s, z)
        liste.append(bild)
    return liste
