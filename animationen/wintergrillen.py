"""Papa grillt im Schneetreiben mit Stirnlampe, während die Familie warm hinter dem Fenster zuschaut. Er bekommt eine Schneemütze, die Würstchen werden trotzdem perfekt."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "wintergrillen"
TITEL = "Grillen im Schnee"
MODELL = "Opus 5.5"

FERTIG, REIN = 170, 196
HAUT = (214, 173, 143)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 22, 13, (130, 100, 90))        # das Haus mit Fenster
        b.rechteck(4, 3, 14, 8, (255, 200, 90))
        b.rechteck(10, 3, 1, 8, (130, 100, 90))
        b.rechteck(40, 8, 7, 3, (30, 30, 35))           # der Grill
        b.rechteck(41, 11, 1, 2, (30, 30, 35))
        b.rechteck(45, 11, 1, 2, (30, 30, 35))


def extra(bild, f, leer):
    for x, farbe in ((6, (220, 30, 40)), (13, (0, 150, 70)), (15, (255, 0, 160))):   # Köpfe im Fenster
        winkt = f >= FERTIG and (f // 6) % 2
        bild.rechteck(x, 6, 2, 2, HAUT)
        bild.rechteck(x, 5, 2, 1, farbe)
        bild.rechteck(x, 8, 2, 3, farbe)
        if winkt:
            bild.setze(x + 2, 6, HAUT)
    if f < REIN:
        for k in range(3):                              # Würstchen auf dem Rost
            braun = min(1, f / FERTIG)
            farbe = (round(220 - 90 * braun), round(110 - 50 * braun), round(90 - 60 * braun))
            bild.rechteck(41 + 2 * k, 7 - ((f // 20 + k) % 2 if f < FERTIG else 0), 1, 1, farbe)
            bild.setze(41 + 2 * k, 8, (255, 90, 0) if (f + k) % 6 < 3 else (200, 30, 0))
        # Stirnlampe und Lichtkegel
        bild.setze(52, 5, (255, 255, 200))
        for d in range(1, 6):
            bild.setze(52 - d, 5 + d // 2, (120, 120, 80))
        hoehe = min(3, f // 50)                         # Schneemütze
        for k in range(hoehe):
            bild.rechteck(51, 3 - k, 3, 1, WEISS)


bilder = szene("kammer", [
    fig("laeufer", P(0, 52, **L), P(40, 52, bewegung="wackeln", **L), P(46, 52, **L), P(FERTIG, 52, **L), P(FERTIG + 2, 52, haltung="jubelt"), P(REIN - 4, 52, **L), P(REIN, 52, **L), P(REIN + 30, 26, **L), P(REIN + 34, 26, haltung="jubelt"), P(244, 26, haltung="jubelt"))],
    [eff("rauch", 20, 140, 43, 5), eff("frage", 60, 24, 10, 0), eff("stern", FERTIG, 20, 44, 3), eff("herz", REIN + 30, 30, 11, 0), eff("herz", REIN + 38, 30, 26, 0)],
    wetter="schneesturm", ende=244, hinten=hinten, extra=extra)
