"""Die kleine Wolke möchte so gern schneien, doch es kommt immer nur Regen heraus, und die Maus unter ihr wird pitschnass. Traurig hängt die Wolke am Himmel, da kommt der dicke Wintersturm und bläst sie kalt an. Die Tropfen bekommen sechs Zacken, und nun fallen lauter dicke Flocken, die grüne Wiese wird weiß, und die Maus tanzt."""
from szene import szene
from _buehne import scheibe
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu
from _wunderkammer import pustewolke

NAME = "wolke_lernt_schneien"
TITEL = "Die Wolke, die nur regnen konnte"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D, SCHNEE, SCHATTEN, TROPFEN = (58, 84, 150), (60, 170, 80), (34, 120, 66), (238, 242, 255), (150, 168, 226), (110, 190, 255)
TRAURIG, STURM, BLAEST, KALT, WEISS, WEG, ENDE = 40, 66, 92, 104, 150, 146, 236
WX = 45
FLOCKE = ["..w..", "w.w.w", ".www.", "w.w.w", "..w.."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)


def wolke(b, x, y, f, froh, farbe, dunkel=(150, 164, 214), k=(40, 44, 96)):
    """Dicke Wolke, 15 breit und 8 hoch; Augen und Mund stehen weit auseinander."""
    b.rechteck(x - 6, y, 13, 3, farbe)
    for dx, dy, r in ((-5, 1, 2), (5, 1, 2), (-2, -1, 2.5), (2, -1, 2.5)):
        scheibe(b, x + dx, y + dy, r, farbe)
    b.rechteck(x - 6, y + 3, 13, 1, dunkel)
    for s in (-1, 1):
        if zu(f, 58, 21):
            b.rechteck(x + 3 * s - (s < 0), y - 1, 2, 1, k)
        else:
            b.rechteck(x + 3 * s, y - 2, 1, 2, k)
        b.setze(x + 2 * s, y + (1 if froh else 2), (220, 60, 100) if froh else k)
    b.rechteck(x - 1, y + (2 if froh else 1), 3, 1, (220, 60, 100) if froh else k)


def extra(bild, f, leer):
    kalt = f >= KALT
    froh = f >= KALT + 22
    # der Schnee bleibt liegen: von der Mitte unter der Wolke nach außen
    if f > KALT + 16:
        w = round(wegpunkt(f, ((KALT + 16, 0), (WEISS + 20, 64))))
        bild.rechteck(WX - w, 14, 2 * w, 1, SCHNEE)
        bild.rechteck(WX - w, 15, 2 * w, 1, SCHATTEN)
        if f > WEISS:
            bild.rechteck(WX - 11, 13, 6, 1, SCHNEE)
            bild.rechteck(WX + 6, 13, 9, 1, SCHNEE)
    # Regen oder Flocken
    for k, (dx, ph) in enumerate(((-7, 0), (-3, 9), (1, 4), (5, 13), (8, 7))):
        if not kalt:
            u = (f + ph) % 16
            y = 7 + u * 0.5
            if 8 < f and y < 13:
                bild.rechteck(WX + dx, round(y), 1, 2, TROPFEN)
    if kalt:
        for k, (dx, ph) in enumerate(((-8, 0), (0, 14), (8, 28))):
            u = (f - KALT + 42 - ph) % 42
            y = 8 + u * 0.18
            if f - KALT >= ph * 0.6 and y < 14.5:
                b0 = max(-9, min(9, dx)) + (1 if (u // 9) % 2 else 0)
                mal(bild, WX + b0 + 0.5, y + 2, FLOCKE, {"w": (255, 255, 255)})
    # die Maus
    nass = 14 < f < KALT + 14
    zittert = (f // 2) % 2 if nass else 0
    mx = wegpunkt(f, ((KALT + 22, 46), (WEG + 4, 30)))
    hop = huepft(f, 2, 9) if f > WEG + 4 else (f // 3) % 2 if froh else 0
    maus(bild, mx + zittert, 13 - hop, f, links=f < WEG + 4 or (f // 18) % 2 == 0, schal=(255, 206, 50) if not nass else (160, 120, 40), zu_=nass and (f // 10) % 3 > 0)
    # die Wolke
    wolke(bild, WX, 4, f, f < 14 or kalt, (206, 214, 240) if not kalt else (246, 249, 255))
    # der Wintersturm kommt von links und bläst
    if STURM <= f < WEG + 30:
        sx = wegpunkt(f, ((STURM, -10), (BLAEST - 4, 9), (WEG, 9), (WEG + 28, -10)))
        pustet = BLAEST <= f < WEG - 8
        pustewolke(bild, sx, 7, f, pustet=pustet, augen="auf", froh=f >= WEG - 8)
        if pustet:                                      # eisige Luft
            for k, (y, ph) in enumerate(((4, 0), (7, 6), (9, 11))):
                u = (f * 1.2 + ph * 2) % 18
                bild.rechteck(round(19 + u), y, 4, 1, (170, 236, 255))
    if f > WEISS + 14:
        herzchen(bild, 30, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
