"""Die Maus spaziert durch ein Dorf mit kleinen bunten Häusern, und es schneit. Da ist auf einmal der Boden zu Ende, und man sieht rosa und braune Schichten, denn das ganze Dorf steht auf einer riesigen Torte. Daneben sitzt der große Bär mit dem Sieb, und der Schnee ist Puderzucker, und die beiden lachen sich an."""
from szene import szene
from _beiwerk import ausruf, herz
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stoeberkiste import baergesicht

NAME = "dorf_steht_auf_der_torte"
TITEL = "Das Dorf auf der Torte"
MODELL = "Opus 5.6"

HIMMEL, ZUCKER, ZUCKER_D = (30, 62, 140), (252, 250, 255), (190, 204, 246)
ROSA, BRAUN, CREME, TELLER, TISCH = (255, 120, 160), (150, 76, 44), (255, 232, 180), (130, 200, 255), (80, 130, 200)
SIEB, SIEB_D = (220, 228, 246), (110, 130, 180)
RAND = 88                                               # hier ist die Torte zu Ende
HAEUSER = ((10, (226, 60, 70)), (28, (70, 170, 230)), (46, (250, 180, 60)), (64, (255, 120, 170)))
GEHT, STOPP, BLICK, DA, FROH, ENDE = 6, 106, 114, 152, 172, 256


def haus(b, x, farbe):
    """Kleines Haus mit verschneitem Dach, 9 breit und 9 hoch, steht auf Zeile 8."""
    b.rechteck(x - 3, 4, 7, 5, farbe)
    for k, h in enumerate((1, 2, 3, 4)):
        b.rechteck(x - h, k, 2 * h + 1, 1, ZUCKER)
    b.rechteck(x - 4, 4, 1, 1, ZUCKER)
    b.rechteck(x + 4, 4, 1, 1, ZUCKER)
    b.rechteck(x - 2, 5, 2, 2, (255, 236, 130))
    b.rechteck(x + 1, 6, 2, 3, (90, 40, 60))


def baeumchen(b, x):
    for k, h in enumerate((0, 1, 2, 1, 2)):
        b.rechteck(x - h, 3 + k, 2 * h + 1, 1, (0, 150, 80))
    b.setze(x, 8, (120, 70, 35))


def extra(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, HIMMEL)
    leer.rechteck(0, 9, 64, 7, ZUCKER)
    bild.rechteck(0, 0, 64, 16, HIMMEL)
    mx = 2 + (RAND - 13) * min(1, max(0, (f - GEHT) / (STOPP - GEHT)))
    k = round(wegpunkt(f, ((BLICK, RAND - 38), (DA, RAND - 18)))) if f > BLICK else round(max(0, min(RAND - 38, mx - 24)))
    b = bild
    # die Torte: vorn Zuckerguss, am Rand sieht man die Schichten
    b.rechteck(0 - k, 9, RAND, 7, ZUCKER)
    for x in range(4, RAND - 20, 9):
        b.rechteck(x - k, 12 + (x // 9) % 2, 4, 1, ZUCKER_D)
    b.rechteck(RAND - 15 - k, 9, 17, 2, ZUCKER)
    for y, c in ((11, ROSA), (12, BRAUN), (13, CREME), (14, ROSA)):
        b.rechteck(RAND - 15 - k, y, 16, 1, c)
    for x in (RAND - 12, RAND - 6, RAND):               # der Zuckerguss läuft herunter
        b.rechteck(x - k, 11, 2, 1 + (x % 4 == 0), ZUCKER)
    b.rechteck(RAND - 3 - k, 6, 3, 3, (240, 30, 60))    # die Kirsche obenauf
    b.setze(RAND - 3 - k, 6, (255, 170, 180))
    b.setze(RAND - 1 - k, 5, (70, 170, 80))
    b.setze(RAND - k, 4, (70, 170, 80))
    b.rechteck(-k, 15, RAND + 8, 1, TELLER)
    b.rechteck(RAND + 8 - k, 15, 60, 1, TISCH)
    for x, c in HAEUSER:
        haus(b, x - k, c)
    for x in (19, 37, 55, 72):
        baeumchen(b, x - k)
    # der Bär mit dem Sieb
    if k > RAND - 42:
        froh = f >= FROH
        ruck = (f // 4) % 2
        s = RAND - 9 - k + ruck + round((RAND - 18 - k) * 1.5)      # das Sieb kommt mit dem Bären ins Bild
        for y, (dx, w) in enumerate(((0, 11), (1, 9), (2, 7), (4, 3))):
            for q in range(w):                          # Rand und Maschen
                b.setze(s + dx + q, y, SIEB if y == 0 or q in (0, w - 1) or (q + y) % 2 else SIEB_D)
        b.rechteck(s + 11, 0, 6, 1, SIEB)
        for j in range(8):                              # Arm und Tatze
            b.rechteck(s + 18 + j, 1 + j, 4, 3, (190, 114, 54))
        b.rechteck(s + 15, 0, 5, 4, (190, 114, 54))
        b.rechteck(s + 15, 1, 1, 1, (245, 208, 155))
        b.rechteck(s + 15, 3, 1, 1, (245, 208, 155))
        baergesicht(b, RAND + 32 - k, 8, augen="froh" if froh and (f // 16) % 3 == 0 else "auf", mund="lacht" if froh else "froh")
    # es schneit, am Ende nur noch unter dem Sieb
    for i in range(15):
        y = (f * 0.36 + i * 4.7) % 16
        x = (i * 17 + 5 * (i % 3)) % 64 + (f // 13 + i) % 2
        if f < BLICK + 10 and y < 9:
            b.setze(x, y, (255, 255, 255))
    if f >= DA - 4:
        for i in range(9):
            y = 4 + (f * 0.3 + i * 1.3) % 5
            b.setze(RAND - 7 + (i * 5) % 7 - k + (f // 9 + i) % 2, y, (255, 255, 255))
    # die Maus
    geht = f < STOPP
    hop = (f // 4) % 2 if geht else huepft(f, 1, 8) if f >= FROH else 2 if STOPP <= f < STOPP + 6 else 0
    maus(b, mx - k, 8 - hop, f, schal=(255, 80, 120))
    if STOPP + 2 <= f < STOPP + 30:
        ausruf(b, round(mx) + 5 - k, 0)
    if f >= FROH + 6:
        herz(b, RAND + 9 - k, 7 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 164)
