"""Ein kalter Luftzug weht durchs Fenster und bläst die Kerze in der Stube aus, nur ein Rauchfaden bleibt übrig. Der kleine Drache haucht ganz vorsichtig ein Flämmchen hinüber, die Kerze brennt wieder, und beim nächsten Windstoß stellt er sich schützend davor."""
from szene import P, R, L, eff, fig, flamme, gestalt, szene
from _pfad import pfad

NAME = "drache_kerze"
TITEL = "Feuer vom Drachen"
MODELL = "Opus 5.5"

KX = 32                                             # linke Spalte der Kerze
WACHS, HALTER = (230, 230, 240), (255, 190, 0)
GLAS, RAHMEN, WIND = (8, 16, 60), (150, 150, 170), (170, 200, 255)
ZUG, AUS, HAUCH, AN, ZUG2, SCHILD = 36, 58, 96, 116, 170, 150
DRACHE = [(0, 70), (24, 46), (70, 46), (84, 41), (SCHILD - 8, 41), (SCHILD + 6, 22), (240, 22)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(1, 2, 12, 9, RAHMEN)                 # Fenster
        b.rechteck(2, 3, 10, 7, GLAS)
        b.rechteck(2, 9, 10, 1, (220, 230, 250))
        b.rechteck(KX - 1, 12, 4, 2, HALTER)            # Kerze im Halter
        b.rechteck(KX, 7, 2, 5, WACHS)


def windstoss(bild, f, t, bis):
    """Ein paar Windstriche ziehen vom Fenster nach rechts, höchstens bis Spalte bis."""
    u = f - t
    if 0 <= u < 30:
        for k, y in enumerate((4, 6, 8)):
            x = 12 + u * 2 - k * 5
            for d in range(3):
                if 12 <= x - d < bis:
                    bild.setze(x - d, y, WIND)


def extra(bild, f, leer):
    brennt = f < AUS or f >= AN
    if brennt:
        neigt = 1 if (ZUG + 8 <= f < AUS) or (ZUG2 + 8 <= f < ZUG2 + 24 and (f // 3) % 2) else 0
        flamme(bild, f, KX + neigt, 6)
    elif f < AUS + 24:                                  # Rauchfaden
        for k in range(3):
            if (f // 4 + k) % 3:
                bild.setze(KX + (k + f // 8) % 2, 5 - k * 2 + (f // 6) % 2, (130, 130, 145))
    windstoss(bild, f, ZUG, 64)
    windstoss(bild, f, ZUG2, 18)                       # der Drache fängt den Wind ab
    if HAUCH <= f < AN:                                 # vorsichtiger Hauch: kleine Funken wandern zur Kerze
        for k in range(3):
            p = ((f - HAUCH) + k * 6) % 18 / 18
            bild.setze(round(37 - 4 * p), round(8 - 2 * p), (255, 150 if k % 2 else 210, 0))
    x = round(pfad(f, [(t, x, 0) for t, x in DRACHE])[0])
    zeilen, farben = gestalt("drache")
    bild.figur(x - 4, 6, zeilen, farben, spiegeln=True)  # schaut immer zum Fenster hin


bilder = szene("kammer", [],
    [eff("frage", AUS + 8, 20, 46, 0), eff("herz", AN + 4, 30, 38, 1), eff("ausruf", ZUG2 - 4, 10, 22, 0),
     eff("herz", ZUG2 + 32, 36, 30, 1)],
    ende=240, extra=extra, hinten=hinten)
