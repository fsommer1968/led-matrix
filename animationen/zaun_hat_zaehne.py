"""Die Maus läuft an einem langen alten Zaun entlang, der aus dem Schnee schaut. Da wackelt es, der Schnee fällt herunter, und der Zaun hebt sich, denn es sind die Zähne von einem riesigen Krokodil. Es sperrt das Maul weit auf, und die Maus erschrickt, doch es will nur, dass sie ihm mit der großen Bürste die Zähne putzt, und nun blitzen sie."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "zaun_hat_zaehne"
TITEL = "Der Zaun hat Zähne"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (16, 26, 96), (206, 220, 255), (150, 172, 236)
GRUEN, GRUEN_D, GRUEN_H = (40, 170, 70), (20, 110, 60), (110, 220, 110)
RACHEN, ZUNGE, ZAHN, GELB = (130, 16, 50), (255, 110, 140), (255, 255, 255), (255, 230, 150)
X0 = 20                                                 # Schnauzenspitze
LAEUFT, STOPP, WACKELT, FAELLT, AUF, OFFEN, PUTZT, SAUBER, FROH, ENDE = 8, 78, 84, 96, 118, 142, 166, 230, 236, 306


def zahnreihe(b, y, unten, sauber, grenze=99):
    """Spitze Zähne von der Schnauze bis zum Maulwinkel, 4 Spalten je Zahn, 3 Zeilen hoch; unten = die Spitzen zeigen nach oben."""
    for k in range(8):
        x = X0 + 2 + 4 * k
        c = ZAHN if sauber or x < grenze else GELB
        for r, (dx, w) in enumerate(((0, 3), (0, 3), (1, 1))):
            b.rechteck(x + dx, y - r if unten else y + r, w, 1, c)


def extra(bild, f, leer):
    winternacht(bild, leer, ((5, 2), (13, 5)), HIMMEL)
    b = bild
    offen = round(5 * wegpunkt(f, ((AUF, 0), (OFFEN, 1))))
    if f >= SAUBER:
        offen = round(5 - 3 * wegpunkt(f, ((SAUBER, 0), (SAUBER + 12, 1))))
    wackelt = (f // 2) % 2 if WACKELT <= f < FAELLT + 8 else 0
    putzt = PUTZT <= f < SAUBER
    p = min(1, max(0, (f - PUTZT) / (SAUBER - PUTZT - 6)))
    grenze = X0 + 34 * p
    oben = 4 - min(4, offen)                            # so hoch sitzt der Oberkiefer
    x = X0 + wackelt
    if f >= FAELLT:
        # Unterkiefer
        b.rechteck(x, 12, 44, 2, GRUEN)
        b.rechteck(x, 13, 44, 1, GRUEN_D)
        if offen:
            b.rechteck(x + 2, 11 - 1 - offen + 1, 42, offen + 1, RACHEN)
            b.rechteck(x + 8, 11, 30, 1, ZUNGE)
        zahnreihe(b, 11, True, f >= SAUBER, grenze if f >= PUTZT else 0)
        # Oberkiefer mit Nase, Auge und Hinterkopf
        b.rechteck(x, oben + 3, 44, 3, GRUEN)
        b.rechteck(x + 2, oben + 2, 5, 1, GRUEN)
        b.rechteck(x + 26, oben + 1, 18, 2, GRUEN)
        b.rechteck(x + 28, oben, 7, 1, GRUEN)
        b.rechteck(x + 36, oben + 2, 8, 12 - oben, GRUEN)
        b.rechteck(x + 3, oben + 3, 2, 1, GRUEN_D)
        for k in range(3):
            b.rechteck(x + 9 + 6 * k, oben + 3, 2, 1, GRUEN_H)
        if offen:
            zahnreihe(b, oben + 6, False, f >= SAUBER, grenze if f >= PUTZT else 0)
        if zu(f, 50, 10) or f >= FROH and (f // 10) % 2:
            b.rechteck(x + 29, oben + 2, 5, 1, (10, 50, 40))
        else:
            b.rechteck(x + 29, oben + 1, 5, 3, (255, 240, 150))
            b.rechteck(x + 29 if f < SAUBER else x + 30, oben + 1, 2, 3, (20, 20, 40))
        if f < FAELLT + 16:                             # der Schnee rutscht herunter
            u = f - FAELLT
            for k in range(11):
                b.rechteck(X0 + 1 + 4 * k, 2 + (k * 3) % 5 + round(u * 0.8), 3, 2, SCHNEE)
    else:
        # ein Schneewall, davor der alte Zaun
        for k in range(44):
            h = 4 if 27 <= k <= 40 else 5 if 24 <= k <= 42 else 7 if k > 1 else 8
            b.rechteck(x + k, h, 1, 14 - h, SCHNEE_D)
            b.rechteck(x + k, h, 1, 1, SCHNEE)
        b.rechteck(x + 1, 12, 34, 1, (110, 134, 216))
        zahnreihe(b, 12, True, False, 0)
        zahnreihe(b, 13, True, False, 0)
    # Maus und Zahnbürste
    if f < STOPP:
        mx = -4 + 60 * min(1, max(0, (f - LAEUFT) / (STOPP - LAEUFT)))
        links = False
    else:
        mx = wegpunkt(f, ((FAELLT, 56), (AUF, 8))) if f >= FAELLT else 56
        links = FAELLT <= f < AUF
    if f < WACKELT:
        maus(b, mx, 14 - (f // 4) % 2 * (f < STOPP), f, links=links, schal=(255, 80, 120))
    elif f < AUF:
        maus(b, mx, 14 - (f // 3) % 2, f, links=links, schal=(255, 80, 120))
    else:
        hop = huepft(f, 3, 11) if f >= FROH else huepft(f, 1, 8) if putzt else 0
        maus(b, 8, 13 - hop, f, schal=(255, 80, 120))
        if f >= OFFEN + 6 and f < SAUBER:               # die Bürste an langem Stiel
            bx = X0 + 2 + round(30 * p) + round(1.5 * ((f // 4) % 2)) if putzt else X0 - 4
            y = 8 if putzt else 9
            b.rechteck(12, y, max(1, bx - 12), 1, (70, 200, 255))
            b.rechteck(bx, y, 5, 1, (70, 200, 255))
            b.rechteck(bx, y + 1, 5, 2, (255, 255, 255))
    if WACKELT <= f < FAELLT:
        ausruf(b, 56, 3)
    elif AUF + 4 <= f < OFFEN + 6:
        ausruf(b, 9, 1)
    if f >= FROH:
        for k in range(8):
            if (f // 5 + 3 * k) % 9 < 2:
                gx, gy = X0 + 3 + 4 * k, 10 if k % 2 else oben + 7
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    b.setze(gx + dx, gy + dy, (190, 240, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
