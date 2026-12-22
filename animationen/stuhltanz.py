"""Die Tiere spielen Stuhltanz, in jeder Runde ist ein Stuhl weniger da, zuletzt laufen nur noch Bär und Maus um den letzten. Der Bär plumpst als Erster darauf, doch der Stuhl kracht unter ihm zusammen, und die Maus sitzt auf seinem Bauch und gewinnt den Pokal."""
import math

from szene import szene
from _beiwerk import ausruf, baer, note
from _buehne import huepft, weich
from _figurinen import bogen, hase
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "stuhltanz"
TITEL = "Der Stuhltanz"
MODELL = "Opus 5.6"

WAND = (30, 70, 110)
STUHL, STUHL_H, GOLD = (240, 90, 80), (255, 150, 120), (255, 215, 60)
MITTE = 30
LAUF1, SITZT1, RAUS, LAUF2, SITZT2, KRACH, SIEG, ENDE = 6, 70, 88, 104, 158, 168, 186, 254
S1 = (22, 39)                                           # die beiden Stühle der ersten Runde
S2 = 30                                                 # der letzte


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        for x in range(64):                             # Wimpelkette
            if x % 8 < 5:
                c = ((255, 90, 160), (255, 215, 60), (90, 190, 255), (110, 230, 130))[(x // 8) % 4]
                b.setze(x, 0, c)


def stuhl(bild, x, y=13):
    """Stuhl von vorn: Lehne, Sitz, zwei Beine; 8 breit, 8 hoch."""
    x, y = round(x), round(y)
    bild.rechteck(x - 4, y - 7, 8, 1, STUHL_H)
    bild.rechteck(x - 4, y - 6, 1, 3, STUHL)
    bild.rechteck(x + 3, y - 6, 1, 3, STUHL)
    bild.rechteck(x - 1, y - 6, 2, 3, STUHL)
    bild.rechteck(x - 4, y - 3, 8, 1, STUHL_H)
    bild.rechteck(x - 4, y - 2, 1, 3, STUHL)
    bild.rechteck(x + 3, y - 2, 1, 3, STUHL)


def oval_weg(w, a):
    """Ort auf dem Rundlauf um die Stühle; vorn (w = 0 bis pi) nach links, hinten nach rechts."""
    return MITTE + a * math.cos(w), 13 + (1 if math.sin(w) >= 0 else -1.4), math.sin(w) >= 0


def tier(bild, name, x, y, f, links=False, froh=False, **k):
    if name == "maus":
        maus(bild, x, y, f, links=links, schal=(255, 215, 60), zu_=froh and (f // 9) % 2 == 1)
    elif name == "hase":
        hase(bild, x, y, f, links=links, geht=not froh and k.get("geht", False), froh=froh)
    else:
        baer(bild, x, y, f, froh=froh, **{a: b for a, b in k.items() if a != "geht"})


def pokal(bild, x, y, f):
    bild.rechteck(x - 1, y, 4, 3, GOLD)
    bild.rechteck(x, y + 3, 2, 1, GOLD)
    bild.rechteck(x - 1, y + 4, 4, 1, (220, 160, 40))
    bild.setze(x - 2, y, GOLD)
    bild.setze(x + 3, y, GOLD)
    if (f // 6) % 2:
        bild.setze(x, y, (255, 255, 230))
        bild.setze(x + 3, y - 1, (255, 255, 230))


def extra(bild, f, leer):
    laeuft = LAUF1 <= f < SITZT1 or LAUF2 <= f < SITZT2
    if laeuft:                                          # Musik
        note(bild, f, 5, 4)
        note(bild, f + 10, 57 if f < SITZT1 else 49, 3, (150, 235, 255))
    if f < LAUF2:
        teile = ("baer", "maus", "hase")
        if f < SITZT1:                                  # erste Runde: drei Tiere, zwei Stühle
            w0 = 0.105 * max(0, f - LAUF1)
            vorn, dahinter = [], []
            for n, name in enumerate(teile):
                x, y, v = oval_weg(w0 + n * 2 * math.pi / 3, 24)
                y -= huepft(f + 5 * n, 1.6, 6) if f >= LAUF1 else 0
                (vorn if v else dahinter).append((name, x, y, v))
            for name, x, y, v in dahinter:
                tier(bild, name, x, y, f, links=v, geht=True)
            for x in S1:
                stuhl(bild, x)
            for name, x, y, v in vorn:
                tier(bild, name, x, y, f, links=v, geht=True)
        else:                                           # die Musik hört auf: Bär und Maus sitzen
            w0 = 0.105 * (SITZT1 - LAUF1)
            p = min(1, (f - SITZT1) / 8)
            for x in S1:
                stuhl(bild, x)
            for n, (name, zx, zy) in enumerate((("baer", S1[0], 11), ("maus", S1[1], 9), ("hase", 54, 13))):
                x0, y0, _ = oval_weg(w0 + n * 2 * math.pi / 3, 24)
                x, y = bogen(p, x0, y0, zx, zy, 1.5)
                if name == "hase" and f >= RAUS:        # er scheidet aus und geht zur Seite
                    x = zx + 5 * weich(f, RAUS, RAUS + 10)
                tier(bild, name, x, y, f, froh=name != "hase" and p >= 1)
            if SITZT1 + 8 <= f < RAUS + 6:
                ausruf(bild, 54, 0)
        return
    # zweite Runde: nur noch ein Stuhl
    hx = 59
    if f < SITZT2:
        w0 = 0.12 * (f - LAUF2) + 0.6
        vorn, dahinter = [], []
        for n, name in enumerate(("baer", "maus")):
            x, y, v = oval_weg(w0 + n * math.pi, 17)
            y -= huepft(f + 5 * n, 1.6, 6)
            p = weich(f, LAUF2, LAUF2 + 8)
            x = S1[n] + (x - S1[n]) * p
            (vorn if v else dahinter).append((name, x, y, v))
        for name, x, y, v in dahinter:
            tier(bild, name, x, y, f, links=v)
        stuhl(bild, S2)
        for name, x, y, v in vorn:
            tier(bild, name, x, y, f, links=v)
        hase(bild, hx, 13 - (f // 8) % 2, f, links=True)
        return
    w0 = 0.12 * (SITZT2 - LAUF2) + 0.6
    bx0, by0, _ = oval_weg(w0, 17)
    mx0, my0, _ = oval_weg(w0 + math.pi, 17)
    if f < KRACH:                                       # der Bär springt auf den Stuhl
        p = (f - SITZT2) / (KRACH - SITZT2)
        stuhl(bild, S2)
        x, y = bogen(p, bx0, by0, S2, 11, 1.2)
        baer(bild, x, y, f, froh=True)
        maus(bild, mx0 + (14 - mx0) * p, 13, f, schal=(255, 215, 60))
        hase(bild, hx, 13, f, links=True)
        return
    # krach: er liegt auf dem Rücken im Kleinholz
    u = f - KRACH
    for k in range(7):                                  # Stuhlteile fliegen und bleiben liegen
        w = math.pi * (0.1 + 0.8 * k / 6)
        q = min(1, u / 9)
        x = S2 + math.cos(w) * 13 * q
        y = min(13, 12 - 9 * math.sin(w) * 4 * q * (1 - q) * 0.9 + q)
        bild.rechteck(round(x), round(y), 3 if k % 2 else 1, 1 if k % 2 else (2 if q < 1 else 1), STUHL if k % 3 else STUHL_H)
    platt = [".dd........dd.", ".bb........bb.", ".bbbb....bbbb.", "bbbooooooobbbb", "bbooooooooobbb", "bbbbbbbbbbbbbb"]
    kopf = [".bb..bb.", "bbbbbbbb", "bkbbbbkb" if u % 44 > 3 else "bnbbbbnb", "bbbnnbbb", "bbnkknbb", ".bbbbbb."]
    farben = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "d": (245, 208, 155)}
    wippe = 1 if f >= SIEG and huepft(f, 2, 9) == 0 else 0
    mal(bild, S2 + 3, 13, ["bbbbbbbbbbbb", "bbbbbbbbbbbbb"], farben)
    mal(bild, S2 + 2, 13, ["...oooooo...", "..bboooobbb.", ".bbooooooobb", "bbbooooooobb", "bbbbooooobbb"][wippe:] if u > 3 else ["bbbbbbbbbbbb"], farben)
    for x in (S2 + 9, S2 + 12):                         # die Füße ragen in die Höhe
        bild.rechteck(x, 9, 2, 4, farben["b"])
        bild.rechteck(x, 8, 2, 1, farben["d"])
    mal(bild, S2 - 8, 13, kopf, farben)
    if u < 14:
        ausruf(bild, S2 - 12, 2)
        for k in range(3):
            bild.setze(S2 - 12 + 4 * k, 5 - (f // 3 + k) % 2, GOLD)
    # die Maus hüpft auf seinen Bauch: der beste Platz von allen
    if f < KRACH + 8:
        maus(bild, 14 - 4 * u / 8, 13, f, schal=(255, 215, 60))
    else:
        t = KRACH + 8
        if f < t + 12:
            x, y = bogen((f - t) / 12, 10, 13, S2 + 2, 8, 3)
        else:
            x, y = S2 + 2, 8 + wippe - (huepft(f, 2, 9) if f >= SIEG else 0)
        maus(bild, x, y, f, schal=(255, 215, 60), zu_=f > SIEG + 10 and (f // 9) % 2 == 1)
    if f >= SIEG:                                       # der Hase bringt den Pokal
        p = weich(f, SIEG, SIEG + 20)
        hx = 59 - 8 * p
        pokal(bild, round(hx) - 6, 6 - (f // 9) % 2, f)
        for k in range(8):                              # Konfetti
            y = (f - SIEG) // 3 + (k * 5) % 12 - 12
            y = y % 14 if f > SIEG + 36 else y
            if 2 <= y < 7:
                bild.setze(4 + k * 8, y, ((255, 90, 160), (255, 215, 60), (90, 190, 255), (110, 230, 130))[k % 4])
    hase(bild, hx, 13 - (huepft(f + 4, 1, 8) if f > SIEG + 20 else 0), f, links=True, froh=f > SIEG)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
