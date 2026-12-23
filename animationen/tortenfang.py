"""Der Kater wirft dem Bären beim Silvesterfest eine Sahnetorte nach der anderen ins Gesicht, doch der Bär macht jedes Mal nur das Maul auf und schluckt sie im Flug, er wird runder und runder. Da hat der Kater keine mehr, der Bär muss aufstoßen, und die letzte Torte fliegt zurück und landet mitten im Katergesicht."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal, oval
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import platzer, zimmer, zu

NAME = "tortenfang"
TITEL = "Tortenschlacht mit vollem Bauch"
MODELL = "Opus 5.6"

WAND = (92, 40, 120)
TORTE = ["...r...", ".wwwww.", "wpwpwpw", "nnnnnnn"]
TF = {"w": (255, 252, 240), "r": (255, 40, 70), "p": (255, 150, 200), "n": (240, 180, 90)}
FELL, FELL_H, NASE, MAUL = (190, 114, 54), (240, 190, 130), (24, 14, 34), (150, 30, 60)
KX, BX = 9, 49
WUERFE = (22, 56, 90)                                   # hier fliegt je eine Torte los
FLUG = 16
LEER, GRUMMELT, RUELPST, KLATSCH, SCHLECKT, ENDE = 124, 136, 158, 172, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kater(b, x, y, f, wirft=False, augen="auf", sahne=0, leckt=False, maul=False):
    b.rechteck(x - 3, y - 4, 7, 5, KATERF["o"])         # Leib und Pfoten
    b.rechteck(x - 1, y - 3, 3, 3, KATERF["w"])
    b.rechteck(x - 4, y - 1 - (f // 9) % 2, 1, 2, KATERF["o"])
    if wirft:
        b.rechteck(x + 4, y - 6, 2, 3, KATERF["o"])
    z = list(KATER)
    if augen == "zu" or zu(f, 50, 15):
        z[3] = "ooooooo"
    elif augen == "weit":
        z[2] = "oggoggo"
    if maul:
        z[5] = "wwkkkww"
    mal(b, x + 0.5, y - 5, z, KATERF)
    if sahne:                                           # die Sahne klebt im Gesicht und wird weniger
        zeilen = ["..www..", ".wwwww.", "wwwwwww", "wwwwwww", "wwwwwww", ".wwwww."][: 6]
        for r, q in enumerate(zeilen):
            if r >= 6 - sahne:
                for c, ch in enumerate(q):
                    if ch == "w":
                        b.setze(x - 3 + c, y - 11 + r, TF["w"])
        if sahne > 4:
            b.setze(x, y - 12, TF["r"])                 # obenauf die Kirsche
        if sahne > 3:
            for px, py in ((-1, -9), (2, -10), (0, -7)):
                b.setze(x + px, y + py, TF["p"])
        for ax in (x - 2, x + 2):
            if (f // 8) % 5 and sahne > 2:
                b.setze(ax, y - 8, (20, 12, 36))
    if leckt:
        b.rechteck(x - 1 + (f // 5) % 3, y - 6, 1, 2, (255, 90, 130))


def baer(b, x, y, f, dick, offen=0.0, froh=False, kaut=False, uebel=False):
    """Bär von vorn, der Bauch wächst mit dick von 0 bis 3."""
    rx = 5 + 1.5 * dick
    oval(b, x, y - 2.6 - 0.1 * dick, rx, 2.6 + 0.25 * dick, FELL)
    oval(b, x, y - 2.4 - 0.1 * dick, rx - 2.4, 1.8 + 0.2 * dick, FELL_H)
    for s in (-1, 1):
        b.rechteck(x + s * 3 - 1, y, 3, 1, FELL)
    z = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbkbnnbkbb", "bbbnkknbbb", ".bbbnnbbb."]
    if froh or uebel or zu(f, 48, 24):
        z[2], z[3] = "bbbbbbbbbb", "bkkbnnbkkb"
    if froh and not kaut:
        z[5] = ".bbbkkbbb."
    if kaut and (f // 3) % 2:                           # die Backen mahlen
        z[4], z[5] = "bbnnkknnbb", "bbbnkknbbb"
    if uebel:
        z[4] = "bpbnkknbpb"
    ky = y - 5
    mal(b, x + 0.5, ky, z, {"b": FELL, "n": FELL_H, "k": NASE, "p": (150, 200, 90)})
    if offen:
        h = max(1, round(4 * offen))
        b.rechteck(x - 3, ky - 1, 6, h, MAUL)
        if h > 2:
            b.rechteck(x - 2, ky - 2 + h, 4, 1, (255, 120, 150))


def extra(bild, f, leer):
    dick = sum(weich(f, t + FLUG + 3, t + FLUG + 9) for t in WUERFE) * (1 - 0.6 * weich(f, RUELPST, RUELPST + 10))
    offen = 0.0
    for t in WUERFE:
        if t + 2 <= f < t + FLUG + 2:
            offen = min(1, (f - t - 2) / 5)
    if RUELPST <= f < RUELPST + 14:
        offen = 1.0
    kaut = any(t + FLUG + 2 <= f < t + FLUG + 14 for t in WUERFE)
    uebel = GRUMMELT <= f < RUELPST
    wackelt = (f // 2) % 2 if uebel else 0
    baer(bild, BX + wackelt, 13, f, dick, offen, froh=kaut or f > KLATSCH + 6, kaut=kaut or f > KLATSCH + 6, uebel=uebel)
    # der Vorrat des Katers
    rest = sum(f < t - 8 for t in WUERFE)
    if rest:
        mal(bild, 21.5, 13, TORTE, TF)
        if rest > 1:
            mal(bild, 21.5, 9, TORTE, TF)
    # der Kater
    wirft = any(t - 8 <= f < t + 4 for t in WUERFE)
    if f < KLATSCH:
        nichts = f >= LEER
        kater(bild, KX, 13 - (huepft(f, 1, 8) if f < 14 else 0), f, wirft=wirft, augen="weit" if any(t + FLUG <= f < t + FLUG + 14 for t in WUERFE) or nichts else "auf", maul=f >= RUELPST)
        if LEER <= f < GRUMMELT:
            ausruf(bild, 17, 3)
    else:
        sahne = 6 if f < SCHLECKT else max(0, 6 - (f - SCHLECKT) // 8)
        kater(bild, KX, 13, f, sahne=sahne, leckt=f >= SCHLECKT, augen="zu" if f >= SCHLECKT and (f // 9) % 2 else "auf")
        if f < KLATSCH + 9:
            platzer(bild, f, KLATSCH, KX, 5, TF["w"], 8, 14)
    # die Torten im Flug
    for t in WUERFE:
        if t - 8 <= f < t:
            mal(bild, KX + 6, 9, TORTE, TF)
        elif t <= f < t + FLUG:
            x, y = bogen((f - t) / FLUG, KX + 7, 9, BX, 9, 3.5)
            mal(bild, x, y, TORTE, TF)
    if RUELPST + 2 <= f < KLATSCH:                      # und die letzte kommt zurück
        x, y = bogen((f - RUELPST - 2) / (KLATSCH - RUELPST - 2), BX, 9, KX + 2, 9, 2)
        mal(bild, x, y, TORTE, TF)
        for k in range(4):
            bild.rechteck(round(x) + 6 + 3 * k, round(y) - 2 + (k % 2), 1, 2, (220, 240, 190))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
