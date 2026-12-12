"""Gemeinsame Stube für die Silvester-Motive der achten Welle: dunkles Zimmer mit Nachtfenster und Boden."""


def nachtstube(b, fenster=(40, 1, 20, 9)):
    b.rechteck(0, 0, 64, 16, (40, 22, 40))
    b.rechteck(0, 14, 64, 2, (110, 72, 40))
    x, y, w, h = fenster
    b.rechteck(x - 1, y - 1, w + 2, h + 2, (110, 72, 40))
    b.rechteck(x, y, w, h, (4, 6, 30))


def rakete(bild, f, t, x, farbe, hoehe=2, fenster=(40, 1, 20, 9)):
    """Kleine Rakete im Fenster: steigt ab t auf, platzt bei t+12."""
    from basis import WEISS
    fx, fy, fw, fh = fenster
    u = f - t
    if 0 <= u < 12:
        bild.setze(x, fy + fh - 1 - u * (fh - hoehe) // 12, (255, 200, 120))
    elif 12 <= u < 26:
        r = min(4, (u - 10) // 2)
        for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r), (r - 1, r - 1), (1 - r, r - 1), (r - 1, 1 - r), (1 - r, 1 - r)):
            px, py = x + dx, fy + hoehe + dy
            if fx <= px < fx + fw and fy <= py < fy + fh:
                bild.setze(px, py, farbe if u < 22 else WEISS)
