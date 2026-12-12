"""Die Ofentür springt auf, und drei Lebkuchenmänner hüpfen heraus. Unten angekommen tanzen sie, winken und verbeugen sich."""
from szene import L, P, R, eff, fig, szene

NAME = "lebkuchen_tanz"
TITEL = "Frisch aus dem Ofen"
MODELL = "Opus 5.5"

AUF = 30


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(1, 2, 14, 12, (90, 90, 100))        # Ofen
        b.rechteck(1, 2, 14, 1, (130, 130, 140))
        b.rechteck(3, 4, 10, 7, (255, 120, 30) if f >= AUF else (110, 40, 20))
        b.rechteck(4, 12, 2, 1, (40, 40, 40))
        b.rechteck(10, 12, 2, 1, (40, 40, 40))


H = dict(haltung="winkt", bewegung="huepfen")
bilder = szene("kammer", [
    fig("lebkuchenmann", P(AUF, 8, y=10, bogen=7), P(AUF + 10, 22), P(70, 22), P(80, 22, **H), P(150, 22), P(160, 26, **R), P(190, 26, **H), P(240, 26, haltung="winkt")),
    fig("lebkuchenmann", P(AUF + 18, 8, y=10, bogen=8), P(AUF + 28, 34), P(70, 34), P(84, 34, **H), P(150, 34), P(160, 38, **L), P(190, 38, **H), P(240, 38, haltung="winkt")),
    fig("lebkuchenmann", P(AUF + 36, 8, y=10, bogen=9), P(AUF + 48, 46), P(88, 46, **H), P(150, 46), P(160, 50, **L), P(190, 50, **H), P(240, 50, haltung="winkt"))],
    [eff("rauch", AUF, 40, 8, 2), eff("note", 90, 30, 30, 1), eff("note", 112, 30, 42, 1), eff("note", 134, 30, 54, 1),
     eff("note", 192, 30, 32, 1), eff("herz", 210, 30, 44, 1)],
    ende=240, hinten=hinten)
