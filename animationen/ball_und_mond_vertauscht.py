"""Der Seehund balanciert seinen roten Ball auf der Nase und wirft ihn hoch, viel zu hoch. Da stößt er an den Mond, der purzelt herunter und landet auf der Nase, und der Ball bleibt am Himmel hängen und macht die Nacht ganz lila. Der Mond schaut verdutzt, und der Seehund wirft ihn schnell wieder hinauf."""
from szene import szene
from _buehne import scheibe
from _form import mal
from _gestalten import huepft, wurf
from _raffen import gerafft
from _setzkasten import pingu
from _stell import mischen, zu
from _zettelkasten import kleiner_mond

NAME = "ball_und_mond_vertauscht"
TITEL = "Ball und Mond vertauscht"
MODELL = "Opus 5.6"

HIMMEL, ROTLICHT = (24, 38, 116), (72, 40, 124)
EIS, EIS_ROT, WASSER = (232, 240, 255), (255, 176, 190), (150, 186, 246)
ROT, WEISS, K = (255, 50, 70), (255, 255, 255), (20, 16, 44)
FELL, FELL_D, FELL_H = (150, 168, 214), (106, 124, 184), (226, 234, 255)
MOND = (49, 4)
PROBE, WIRFT, STOSS, LANDET, WIRFT2, STOSS2, ZURUECK, ENDE = 26, 62, 78, 96, 164, 180, 198, 264
ROBBE = [".........k..", "........sss.", ".......ssss.", ".......sess.", ".......sshh.", ".....ssshhh.", "...sssssshh.", "tssssssssshf", "ttsssssssfff"]
NX = 25                                                 # Spalte der Nase


def robbe(b, f, tief, blinzelt):
    """Seehund sitzt und reckt die Nase nach oben; tief = um so viele Zeilen drückt ihn die Last zusammen."""
    z = list(ROBBE)
    if tief:                                            # die mittleren Zeilen fallen weg
        z = z[:4] + z[4 + tief:]
    if blinzelt:
        z[3] = z[3].replace("e", "t")
    mal(b, NX - 3, 13, z, {"s": FELL, "t": FELL_D, "h": FELL_H, "k": K, "e": K, "f": FELL_D})


def ball(b, x, y, f, dreht):
    x, y = round(x), round(y)
    scheibe(b, x, y, 2.3, ROT)
    b.rechteck(x - 1, y + 2, 3, 1, (190, 20, 60))
    b.setze(x + 2, y + 1, (190, 20, 60))
    gx, gy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[(f // 3) % 4 if dreht else 0]
    b.rechteck(x + gx, y + gy, 1, 1, WEISS)
    b.setze(x + gx - (gx > 0) + (gx < 0), y + gy, (255, 200, 210))


def extra(bild, f, leer):
    rot = 0
    if STOSS <= f < ZURUECK:
        rot = min(1, (f - STOSS) / 8) if f < STOSS2 else max(0, 1 - (f - STOSS2) / 8)
    rot = round(rot * 4) / 4
    for e, r in ((bild, rot), (leer, 0)):
        e.rechteck(0, 0, 64, 14, mischen(HIMMEL, ROTLICHT, r))
        for x, y in ((6, 2), (36, 9), (61, 9)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 14, 64, 1, mischen(EIS, EIS_ROT, r))
        e.rechteck(0, 15, 64, 1, WASSER)
    last = LANDET <= f < WIRFT2                         # der Mond drückt ihn zusammen
    robbe(bild, f, 2 if last else 0, zu(f, 52, 14))
    nase = 7 if last else 5                             # Zeile der Nase
    # der Ball
    if f < WIRFT or f >= ZURUECK:
        ball(bild, NX, nase - 3, f, PROBE <= f < WIRFT)
    elif f < STOSS:
        x, y = wurf((f - WIRFT) / (STOSS - WIRFT), NX, 2, MOND[0] - 5, MOND[1], 0.4)
        ball(bild, x, max(2, y), f, True)
    elif f < STOSS2:
        ball(bild, MOND[0], MOND[1], f, False)
    else:
        x, y = wurf((f - STOSS2) / (ZURUECK - STOSS2), MOND[0], MOND[1], NX, 2, 0.4)
        ball(bild, x, max(2, y), f, True)
    # der Mond
    if f < STOSS or f >= STOSS2:
        kleiner_mond(bild, *MOND, f, mund="froh" if f >= STOSS2 + 14 or f < WIRFT else "o", blick=-1 if PROBE <= f < STOSS2 else 0)
    elif f < LANDET:
        x, y = wurf((f - STOSS) / (LANDET - STOSS), MOND[0], MOND[1], NX, 3, 0.2)
        kleiner_mond(bild, x, y, 30, mund="o")
    elif f < WIRFT2:
        kleiner_mond(bild, NX, 3, f, mund="zu", blick=1 if (f // 22) % 2 else -1)
        bild.rechteck(NX + (0 if (f // 22) % 2 else -1), 5, 2, 1, (226, 80, 90))
    else:
        x, y = wurf((f - WIRFT2) / (STOSS2 - WIRFT2), NX, 3, MOND[0], MOND[1], 0.2)
        kleiner_mond(bild, x, max(3, y), 30, mund="o")
    froh = f >= ZURUECK + 6
    pingu(bild, 8, 13 - (huepft(f, 2, 10) if froh or STOSS <= f < STOSS + 20 else 0), f, schal=(255, 214, 60), froh=froh, staunt=STOSS <= f < ZURUECK)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
