"""Hase und Igel laufen um die Wette durch den Schnee, doch sooft der Hase am Ziel ankommt, winkt dort schon der Igel, er rennt zurück, und auch dort winkt der Igel, hin und her, bis er umfällt. Da kommen von beiden Seiten zwei Igel herbei, die genau gleich aussehen, und bringen ihm eine Möhre."""
from szene import gestalt, szene
from _beiwerk import ausruf, frage
from _buehne import SCHATTEN, draussen, huepft, weich
from _form import mal
from _manege import IGEL, IGELF, herzen, tier
from _raffen import gerafft

NAME = "schon_da"
TITEL = "Ich bin schon da!"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (50, 110, 206), (230, 238, 252)
LAUF = [gestalt("hase", "satz", k)[0] for k in range(2)]
STEHT = [".w..w.", ".p..p.", ".wwww.", ".kwwk.", ".wppw.", "wwwwww", ".wwww.", ".w..w."]
MATT = ["..........", ".......wwp", ".wwww.wwww", "wwwwwwwkkw", "wwwwwwwwwz"]
HF = {"w": (250, 250, 255), "p": (255, 150, 180), "k": (20, 15, 40), "z": (255, 90, 120)}
XL, XR = 9, 55                                          # hinter diesen Hügeln sitzen die Igel
LINKS, RECHTS = 19, 45                                  # so weit läuft der Hase
START = 26
# (los, Ankunft, Ziel) – er wird immer schneller
LAEUFE = ((START, 50, RECHTS), (68, 88, LINKS), (102, 116, RECHTS), (126, 138, LINKS), (144, 154, 32))
FAELLT, KOMMEN, DA, MERKT, ENDE = 154, 176, 200, 212, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, schnee=SCHNEE)


def huegel(b, x):
    for k, br in enumerate((15, 13, 9)):
        b.rechteck(x - br // 2, 13 - k, br, 1, SCHNEE if k else (206, 220, 246))
    b.rechteck(x - 8, 14, 17, 1, SCHNEE)
    b.rechteck(x - 8, 15, 17, 1, SCHATTEN)


def fahne(b, x, f):
    b.rechteck(x, 2, 1, 12, (240, 220, 190))
    b.rechteck(x + 1, 2, 4, 3, (240, 60, 80))
    b.setze(x + 4 - (f // 8) % 2, 4, HIMMEL)


def igel(b, x, y, f, links, winkt=False, versatz=0):
    tier(b, x, y, f, IGEL, IGELF, links=links, haut="g", versatz=versatz)
    if winkt and (f // 5) % 2:
        b.rechteck(round(x) + (-3 if links else 2), y - 6, 1, 2, IGELF["g"])


def extra(bild, f, leer):
    fahne(bild, 1, f)
    fahne(bild, 58, f)
    # wo ist der Hase, und wo schaut gerade ein Igel heraus?
    x, rennt, nach_links = LINKS, False, False
    y = 13
    for t0, t1, ziel in LAEUFE:
        if f >= t0:
            von = x
            x, rennt, nach_links = von + (ziel - von) * weich(f, t0, t1), f < t1, ziel < von
    # Igel A links, Igel B rechts: Höhe über dem Hügel
    a = 1.0 if f < START + 2 else 1 - weich(f, START + 2, START + 10)
    b = 0.0
    for t0, t1, ziel in LAEUFE[:4]:
        auf, ab = weich(f, t1 - 6, t1), weich(f, t1 + 12, t1 + 18)
        if ziel == RECHTS:
            b = max(b, auf - ab)
        else:
            a = max(a, auf - ab)
    if f < KOMMEN:
        for h, ix, links in ((a, XL, False), (b, XR, True)):
            if h > 0.05:
                igel(bild, ix, round(16 - 6 * h), f, links, winkt=h > 0.9 and f > START + 20)
    huegel(bild, XL)
    huegel(bild, XR)
    # der Hase
    if f < FAELLT:
        if rennt:
            mal(bild, x, 13 - (f // 3) % 2, LAUF[(f // 4) % len(LAUF)], {**HF, **gestalt("hase")[1]}, links=nach_links)
            for k in range(2):
                bild.setze(x + (7 + 2 * k) * (1 if nach_links else -1), 12 - (f + k) % 3, (255, 255, 255))
        else:
            mal(bild, x, 13 - (huepft(f, 1, 5) if f < START else 0), STEHT, HF)
            for t0, t1, ziel in LAEUFE[:4]:
                if t1 <= f < t1 + 12:
                    ausruf(bild, round(x) + (-6 if ziel == RECHTS else 6), 4)
    elif f < DA + 6:
        mal(bild, 32, 13, MATT, HF)
        for k in range(3):                              # ihm ist ganz schwindelig
            if (f // 5 + k) % 3 == 0:
                bild.setze(32 + 4 * k, 6 + k % 2, (255, 230, 90))
    else:
        froh = f > MERKT + 16
        mal(bild, 32, 13 - (huepft(f, 2, 8) if froh else 0), STEHT[:3] + [".wwww."] + STEHT[4:] if froh and (f // 9) % 2 else STEHT, HF)
        if f < MERKT + 14:
            frage(bild, 26, 0)
            ausruf(bild, 37, 0)
    if f >= KOMMEN:
        p = weich(f, KOMMEN, DA)
        h = 1 if p < 1 and (f // 5) % 2 else 0
        if f > MERKT + 16:
            h = huepft(f + 5, 2, 8)
        igel(bild, XL + 11 * p, 13 - h, f, False)
        igel(bild, XR - 11 * p, 13 - h, f, True, versatz=20)
        if f < MERKT + 10:                              # die Möhre
            mx = round(XL + 11 * p) + 6
            bild.rechteck(mx, 9 - h, 3, 1, (255, 130, 30))
            bild.setze(mx - 1, 8 - h, (90, 210, 90))
        else:
            bild.rechteck(33, 11 - (huepft(f, 2, 8) if f > MERKT + 16 else 0), 3, 1, (255, 130, 30))
        if f > MERKT + 16:
            herzen(bild, f, MERKT + 16, ((25, 3), (37, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
