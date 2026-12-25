"""Die Maus hüpft auf dem großen Klavier von einer Taste zur nächsten, und bei jeder klingt ein Ton. Da geht der Deckel hoch, und darunter sind lauter Augen und Schnäbel, denn die weißen und schwarzen Tasten sind Pinguine, die ganz dicht nebeneinanderstehen. Sie sperren die Schnäbel auf und singen, und die Maus hüpft dazu."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "tasten_haben_augen"
TITEL = "Tasten mit Augen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (92, 160, 236), (240, 244, 255), (166, 186, 240)
HOLZ, HOLZ_H, HOLZ_D = (156, 56, 92), (206, 92, 120), (104, 34, 72)
SCHWARZ, WEISS, FUGE, SCHNABEL, AUGE = (34, 38, 96), (250, 252, 255), (176, 190, 232), (255, 160, 40), (16, 14, 44)
TOENE = ((255, 90, 110), (255, 170, 60), (255, 224, 80), (110, 226, 120), (90, 196, 255), (214, 130, 255))
X0, N = 14, 6                                           # linke Spalte der ersten Taste, sechs Tasten zu je acht Spalten
LIED = (0, 1, 2, 3, 4, 5, 4, 3, 2, 1)
T0, TAKT = 30, 11                                       # die erste Taste und der Takt
RUNTER = T0 + TAKT * len(LIED)
HOCH, OFFEN, SINGT, ENDE = RUNTER + 18, RUNTER + 40, RUNTER + 60, 282


PINGU = ["..kkk..", ".kkkkk.", "kwwwwwk", "kwwwwwk", "kwooowk", "kkwowkk", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", ".wwwww.", ".wwwww.", ".wwwww.", ".oo.oo."]
SINGT_P = {4: "kwooowk", 5: "kkorokk", 6: "kwwowwk"}      # der Schnabel ist weit offen


def taste(b, k, farbe):
    """Weiße Taste Nummer k mit halben schwarzen Tasten daneben; farbe = sie wird gerade gedrückt und leuchtet."""
    x, dy = X0 + 8 * k, 1 if farbe else 0
    if dy:                                              # über der gedrückten Taste ist Schatten
        b.rechteck(x, 7, 8, 1, HOLZ_D)
    for y in range(7, 14):
        b.rechteck(x + 1, y + dy, 6, 1, farbe or WEISS)
        for c in (0, 7):
            b.setze(x + c, y + dy, SCHWARZ if y < 11 else FUGE)


def pinguin(b, k, f, singt):
    """Der Pinguin, der die Taste Nummer k war, 7 breit und 14 hoch; beim Singen duckt er sich und sperrt den Schnabel auf."""
    x, y = X0 + 8 * k, 1 + singt
    z = [SINGT_P.get(n, r) for n, r in enumerate(PINGU)] if singt else PINGU
    b.figur(x, y, z[:-1] if singt else z, {"k": SCHWARZ, "w": WEISS, "o": SCHNABEL, "r": (190, 40, 70)})
    if singt:
        b.figur(x, 14, z[-1:], {"o": SCHNABEL})
    for d in (2, 4):
        if zu(f + 9 * k, 56, 12):
            b.setze(x + d, y + 3, FUGE)
        else:
            b.rechteck(x + d, y + 2, 1, 2, AUGE)


def note(b, x, y, farbe):
    """Achtelnote, 4 breit und 5 hoch, linke untere Ecke (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x, y - 1, 2, 2, farbe)
    b.rechteck(x + 2, y - 4, 1, 4, farbe)
    b.setze(x + 3, y - 3, farbe)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
    n = (f - T0) // TAKT if f >= T0 else -1
    spielt = 0 <= n < len(LIED)
    auf = anteil(f, HOCH, OFFEN)
    kopf = f >= HOCH
    for k in range(N):
        druck = spielt and LIED[n] == k and (f - T0) % TAKT < 7
        singt = f >= SINGT and ((f - SINGT) // 12 + k) % 3 == 0
        if kopf:
            pinguin(bild, k, f, singt)
        else:
            taste(bild, k, TOENE[k] if druck else None)
    x1 = X0 + 8 * N
    # das Holz: Deckel über den Köpfen, Leiste unten, eine Wange auf jeder Seite
    h = round(8 * auf)
    if h < 7:
        bild.rechteck(X0 - 2, 0 - h, 8 * N + 4, 7, HOLZ)
        bild.rechteck(X0 - 2, 0 - h, 8 * N + 4, 1, HOLZ_H) if h == 0 else None
        bild.rechteck(X0 - 2, 6 - h, 8 * N + 4, 1, HOLZ_D)
    t = round(3 * auf)
    if t < 2:
        bild.rechteck(X0 - 2, 14 + t, 8 * N + 4, 1, HOLZ_H)
        if t == 0:
            bild.rechteck(X0 - 2, 15, 8 * N + 4, 1, HOLZ)
    if auf < 0.6:
        for x in (X0 - 2, x1):
            bild.rechteck(x, 6 - (h if h < 7 else 6), 2, 8 + min(h, 6), HOLZ)
    # Noten steigen über den Tasten auf
    for i, k in enumerate(LIED):
        u = f - (T0 + i * TAKT)
        if 0 <= u < 16:
            note(bild, X0 + 8 * k + 2, 5 - u // 8, TOENE[k])
    if f >= SINGT:                                      # neben ihnen klingt es weiter
        t = (f - SINGT) // 12
        note(bild, 4, 6 - (f - SINGT) % 12 // 6, TOENE[t % 6])
    # die Maus hüpft von Taste zu Taste
    orte = [(T0 + i * TAKT, X0 + 8 * k + 4) for i, k in enumerate(LIED)]
    if f < T0 - TAKT:
        x, hop, links = wegpunkt(f, ((2, -6), (T0 - TAKT, 6))), 0, False
    elif f < RUNTER - TAKT + 8:
        weg = [(T0 - TAKT, 6)] + orte
        for (t0, a), (t1, c) in zip(weg, weg[1:]):
            if t0 <= f < t1:
                q = min(1, max(0, (f - t0 - 3) / (t1 - t0 - 3)))
                x, hop, links = a + (c - a) * q, round(2 * math.sin(math.pi * q)), c < a
                break
        else:
            x, hop, links = orte[-1][1], 0, True
    else:
        q = anteil(f, RUNTER - TAKT + 8, RUNTER + 8)
        x, hop, links = orte[-1][1] + (6 - orte[-1][1]) * q, round(2 * math.sin(math.pi * q)), q < 1
        if f >= SINGT:
            hop = huepft(f - SINGT, 1, 12)
    unten = 13 - hop + (1 if spielt and hop == 0 and (f - T0) % TAKT < 3 else 0)
    maus(bild, x, min(13, unten), f, links=links, schal=(255, 60, 90))
    if HOCH + 8 <= f < SINGT - 4:
        ausruf(bild, 6, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
