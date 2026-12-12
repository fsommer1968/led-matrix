"""Gemeinsamer schlichter Winterhintergrund der achten Welle: Himmel, Schneeboden, ein paar Sterne (spart Bytes gegenüber eis/schneefeld)."""


def winterhimmel(b, nacht=True, boden=13):
    b.rechteck(0, 0, 64, boden, (4, 6, 30) if nacht else (110, 160, 220))
    b.rechteck(0, boden, 64, 16 - boden, (200, 215, 240))
    b.rechteck(0, boden, 64, 1, (240, 245, 255))
    if nacht:
        for sx, sy in ((4, 2), (17, 5), (31, 1), (45, 4), (58, 2)):
            b.setze(sx, sy, (150, 150, 190))
