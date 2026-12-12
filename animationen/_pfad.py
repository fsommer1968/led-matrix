"""Kleine Hilfe: Position auf einem Weg aus Stützpunkten (t, x, y), linear dazwischen."""


def pfad(f, punkte):
    if f <= punkte[0][0]:
        return punkte[0][1:]
    for (t0, x0, y0), (t1, x1, y1) in zip(punkte, punkte[1:]):
        if f <= t1:
            p = (f - t0) / (t1 - t0) if t1 > t0 else 1
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return punkte[-1][1:]
