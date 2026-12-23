"""Hase und Maus laufen um die Wette, und der Hase springt in hohem Bogen über eine Hürde nach der anderen und wird dabei immer müder. An der letzten bleibt er wie ein nasses Handtuch hängen, die Maus aber läuft einfach unter allen hindurch, auch unter ihm, und ist als Erste im Ziel."""
from szene import szene
from _beiwerk import tropfen
from _buehne import draussen, weich
from _flohmarkt import strecke
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zu

NAME = "huerdenlauf"
TITEL = "Unten durch"
MODELL = "Opus 5.6"

HIMMEL = (36, 84, 190)
HASE = ["......ww..", ".......ww.", "......www.", "......wkwp", ".wwwwwwww.", "wwwwwwww..", ".ww...ww.."]
SPRUNG = ["...wwww...", "......www.", "......wkwp", ".wwwwwwww.", "wwwwwwwww.", "ww......ww"]
HAENGT = ["....wwwwww.....", "..wwwwwwwwww...", ".wwwwwwwwwwwww.", "ww.........wkww", "w..........wwwp", "...........w.w."]
HF = {"w": (252, 250, 255), "k": (24, 16, 44), "p": (255, 130, 170)}
START, V, MX, HX = 14, 0.95, 12, 33                     # Maus und Hase auf dem Bildschirm
HUERDEN = (62, 106, 150, 194)                           # Orte auf der Bahn
ZIEL = 236
ROT, WEISS = (240, 50, 64), (255, 255, 255)
STECKT = START + (HUERDEN[3] - HX) / V                  # hier bleibt der Hase hängen
IMZIEL = START + (ZIEL - 34) / V
ENDE = 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def fahrt(f):
    return V * min(max(0, f - START), IMZIEL - START)


def huerde(b, x):
    x = round(x)
    for s in (-3, 3):                                   # Pfosten mit Füßen
        b.rechteck(x + s, 7, 1, 7, (214, 224, 250))
        b.setze(x + s - 1, 13, (214, 224, 250))
    for k in range(7):                                  # rot-weiße Latte, zwei Zeilen dick
        for d in range(2):
            b.setze(x - 3 + k, 7 + d, ROT if ((k + d) // 2) % 2 == 0 else WEISS)


def tor(b, x):
    """Zieltor mit kariertem Band."""
    x = round(x)
    b.rechteck(x - 1, 0, 2, 14, (255, 210, 70))
    b.rechteck(x + 17, 0, 2, 14, (255, 210, 70))
    for k in range(16):
        for d in range(3):
            b.setze(x + 1 + k, d, WEISS if (k // 2 + d) % 2 else (40, 40, 80))


def extra(bild, f, leer):
    s = fahrt(f)
    for k in range(7):                                  # Spuren im Schnee
        bild.rechteck(round((k * 11 - s) % 77) - 6, 15, 4, 1, (170, 186, 230))
    strecke(bild, s, [(ort, huerde) for ort in HUERDEN] + [(ZIEL, tor)])
    # der Hase
    steckt = f >= STECKT
    if not steckt:
        n = sum(HUERDEN[k] - s < HX - 11 for k in range(4))
        weite = min((abs(h - s - HX) for h in HUERDEN[:3]), default=99)
        hoch = min(7, 9 * (1 - (weite / 12) ** 2)) if weite < 12 else 0
        if HUERDEN[3] - s - HX < 12:                    # vor der letzten kommt er nicht mehr hoch genug
            hoch = 5 * (1 - (HUERDEN[3] - s - HX) / 12)
        z = list(SPRUNG if hoch > 0.7 else HASE)
        if hoch <= 0.7 and f >= START and (f // 3) % 2:
            z[-1] = "..ww.ww..."
        if zu(f, 50, 12):
            z = [r.replace("k", "w") for r in z]
        mal(bild, HX, 13 - round(hoch), z, HF)
        if n >= 1:                                      # er kommt ins Schwitzen
            tropfen(bild, f, HX - 4, 4 - round(hoch * 0.5) + 2, weit=-1, farbe=(190, 230, 255))
            if n >= 2:
                tropfen(bild, f + 5, HX - 6, 8 - round(hoch * 0.5), weit=-1, farbe=(190, 230, 255))
    else:                                               # er hängt über der Latte
        x = HUERDEN[3] - s
        if x > -10:
            z = list(HAENGT)
            if (f // 12) % 3:
                z[3] = z[3].replace("k", "w")
            w = 1 if (f - STECKT) < 12 and (f // 2) % 2 else 0
            mal(bild, x + 0.5, 9 + w, z, HF)
    # die Maus läuft unten durch
    q = weich(f, STECKT + 4, IMZIEL - 6)
    mx = MX + 30 * q
    laeuft = START <= f < IMZIEL
    froh = f >= IMZIEL + 2
    maus(bild, mx, 13 - (huepft(f, 3, 9) if froh else 0), f, zu_=froh and (f // 9) % 2)
    if laeuft and (f // 3) % 2:
        bild.rechteck(round(mx) - 2, 13, 2, 1, (225, 232, 250))
    if froh:                                            # Konfetti am Ziel
        for k in range(12):
            y = 3 + ((f - IMZIEL) * 0.45 + 4 * k) % 11
            if f - IMZIEL > 3 * (k % 4):
                bild.setze(38 + (k * 5) % 15 - 0, y, ((255, 80, 120), (255, 220, 80), (120, 230, 140), (160, 200, 255))[k % 4])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
