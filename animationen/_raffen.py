"""Sparhilfe der einunddreißigsten Welle: eine Szene gleichmäßig auf weniger Bilder raffen; erstes und letztes Bild bleiben, die Runde schließt weiter."""


def gerafft(bilder, anzahl):
    """Aus der Funktion bilder() wird eine, die nur anzahl gleichmäßig verteilte Bilder liefert."""
    def weniger():
        alle = bilder()
        n = len(alle)
        return [alle[round(k * (n - 1) / (anzahl - 1))] for k in range(anzahl)] if anzahl < n else alle
    return weniger
