"""Die Maus klopft an die große bunte Holzpuppe, die springt auf, darin steckt eine kleinere, darin eine noch kleinere und zuletzt eine winzige. Und als auch die aufspringt, kommt ein riesiger Bär heraus und drückt die Maus an sich."""
from szene import eff, szene
from _buehne import weich
from _gestalten import baer, maus, wurf
from _pfad import pfad
from _stell import platzer, zimmer, zu

NAME = "matroschka"
TITEL = "Die Puppe in der Puppe"
MODELL = "Opus 5.6"

WAND = (22, 62, 92)
# (Kopf, Bauch, Farben, Mitte): der Kopf ist zugleich der Deckel
PUPPEN = [
    (["...sss...", "..sssss..", ".sshhhss.", ".shkhkhs.", ".shhrhhs.", ".sshhhss.", "..sssss.."], [".bbbbbbb.", "bbbyyybbb", "bbyyoyybb", "bbbyyybbb", "bbbbbbbbb", "bbbbbbbbb", ".ddddddd."], {"s": (235, 40, 60), "b": (255, 200, 50), "y": (255, 255, 255), "o": (235, 40, 60), "d": (200, 120, 20)}, 13),
    (["..sss..", ".sssss.", ".shhhs.", ".skhks.", ".shrhs.", "..sss.."], [".bbbbb.", "bbyoybb", "bbyyybb", "bbbbbbb", ".ddddd."], {"s": (60, 130, 255), "b": (255, 110, 180), "y": (255, 255, 255), "o": (60, 130, 255), "d": (185, 45, 115)}, 26),
    ([".sss.", "shhhs", "skhks", ".sss."], ["bbbbb", "bbybb", "bbbbb", ".ddd."], {"s": (60, 200, 90), "b": (255, 140, 40), "y": (255, 255, 255), "o": (255, 255, 255), "d": (190, 80, 20)}, 35.5),
    (["sss", "khk"], ["bbb", "byb", "ddd"], {"s": (190, 90, 255), "b": (255, 225, 80), "y": (255, 60, 90), "o": (255, 60, 90), "d": (210, 140, 30)}, 43.5),
]
GANZ = {"h": (250, 215, 180), "k": (20, 15, 40), "r": (240, 50, 80)}
KLOPFT, AUF, BAER, DRUECKT, ENDE = 34, (50, 80, 110, 146), 146, 176, 238
FLUG = 15
GEHT = [(0, 70, 13), (30, 21, 13), (50, 21, 13), (60, 34, 13), (82, 34, 13), (92, 43, 13), (112, 43, 13), (122, 51, 13), (132, 51, 13), (138, 49, 13)]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (175, 105, 50), (112, 62, 30))


def puppe(bild, f, n, x, y, deckel=0, froh=False):
    kopf, bauch, c, _ = PUPPEN[n]
    c = {**GANZ, **c}
    kopf = list(kopf)
    if zu(f, 50, 6 + 9 * n) or froh:
        kopf = [z.replace("k", "s" if n == 3 else "r" if froh else "h") for z in kopf]
        if froh:
            c["r"] = (150, 60, 50)
    breit = len(bauch[0])
    x0, y0 = round(x - breit / 2), round(y) - len(bauch) + 1
    bild.figur(x0, y0, bauch, c)
    if deckel > 0.1:                                    # innen ist sie dunkel
        bild.rechteck(x0 + 1, y0, breit - 2, 1, (70, 30, 20))
    bild.figur(x0 - round(0.7 * breit * deckel), y0 - len(kopf) + (round(deckel) if n else 0), kopf, c)


def puppen(bild, f):
    for n, t in enumerate(AUF):
        da = 0 if n == 0 else AUF[n - 1] + 2
        if f < da:
            break
        x, y = PUPPEN[n][3], 13
        if n and f < da + FLUG:                         # hopp, aus der größeren heraus
            x, y = wurf((f - da) / FLUG, PUPPEN[n - 1][3], 11, x, 13, 5)
        offen = weich(f, t, t + 4) * (1 - weich(f, t + 14, t + 20))
        if t - 10 <= f < t:                             # es rumpelt darin
            x += (f // 2) % 2
        if f >= DRUECKT + 8:
            y -= 1 if (f // 8 + n) % 2 else 0
        puppe(bild, f, n, x, y, offen, f >= DRUECKT + 8)


def extra(bild, f, leer):
    puppen(bild, f)
    mx, my = pfad(f, GEHT)
    links = f < 50 or 126 <= f < BAER
    if f >= BAER:
        p = min(1, (f - BAER) / 16)
        bx, by = wurf(p, 43, 14, 56, 13, 1.2)
        gross = p >= 0.35
        if gross:
            wiegt = (f // 10) % 2 if f >= DRUECKT else 0
            baer(bild, bx + wiegt, by, f, froh=f >= DRUECKT + 6)
            if f < DRUECKT:                             # die Maus fliegt vor Schreck hoch
                q = min(1, (f - BAER) / (DRUECKT - BAER))
                mx, my = wurf(q, 49, 13, 56, 12, 8)
                maus(bild, mx, my, f, links=True)
            else:
                maus(bild, 56 + wiegt, 12, f, links=True, zu_=(f // 10) % 3 > 0)
                for s in (-1, 1):                       # die Arme schließen sich um sie
                    bild.rechteck(56 + wiegt + (-6 if s < 0 else 3), 10, 3, 2, (150, 84, 36))
            return
        bild.rechteck(41, 7, 6, 4, (178, 104, 48))
    klopft = KLOPFT <= f < AUF[0] - 2 or 132 <= f < 140
    geht = f < 30 or any(a < f < b for a, b in ((50, 60), (82, 92), (112, 122), (132, 138)))
    hoch = (f // 4) % 2 if geht else 0
    maus(bild, mx - (1 if klopft and (f // 4) % 2 else 0), my - hoch, f, links=links or f >= 50)


def klopfzeichen(bild, f, leer):
    extra(bild, f, leer)
    if KLOPFT <= f < AUF[0] - 2 and (f // 4) % 2:
        for dy in (6, 9):
            bild.rechteck(19, dy, 2, 1, (255, 240, 130))
    for t, n in zip(AUF, range(4)):
        platzer(bild, f, t, PUPPEN[n][3], 7 if n < 2 else 9, (255, 240, 130), 6 if n < 3 else 9, 9)


bilder = szene("kammer", [], [eff("ausruf", AUF[0] + 8, 12, 35, 3), eff("frage", 122, 16, 52, 2), eff("herz", DRUECKT + 4, 24, 41, 4), eff("herz", DRUECKT + 32, 24, 32, 3)], ende=ENDE, hinten=hinten, extra=klopfzeichen)
