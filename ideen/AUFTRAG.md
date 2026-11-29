# Auftrag für eine neue Matrix-Animation (Vorgaben für Helfer)

Du baust EINE neue Animation für die Surplife-LED-Matrix 64×16 (Weihnachts-/Winterdeko im Schwarzwald).
Repo: dieses Repository (`led-matrix`); Python 3 mit Pillow (z. B. `.venv/bin/python`).
Motiv, NAME und TITEL stehen in deinem Auftrag.

## Vorbilder lesen
`animationen/basis.py` (Bild, Farben, Schrift, dimmen, mischen, speichern, B=64, H=16, MAX_BILDER=255),
dann `animationen/rodeln.py` und `animationen/winterwald.py` (Stil, Docstring und Kommentare
auf Deutsch, sparsame Zeichnung) sowie `animationen/groesse.py`.

## Harte Vorgaben
- **Genau 255 Bilder**, die Runde schließt nahtlos (letztes → erstes Bild ohne Sprung).
- **Speicher:** Die Matrix speichert nur 80 KB je Animation; jedes Bild wird einzeln, spaltenweise
  komprimiert (a2pl). Summe ≤ **76000 Bytes**, prüfen mit
  `.venv/bin/python animationen/groesse.py NAME`. Billig: gleiche Nachbarspalten, einfarbige
  Flächen, wenig Flimmern, wenige Sterne, kein dichter Schneefall. Einfachheit vor Detail.
- **Kein Text** (außer der Auftrag verlangt ihn ausdrücklich).
- **Farben, gemessen an der Matrix (25.11.2026):** Jede Farbe wird 16-Bit-HSV (128 Farbtöne,
  16 Sättigungs-, nur 32 Helligkeitsstufen). Helligkeitsstufe 1–2 von 31 ist **schwarz**, ab 3 schwach
  sichtbar; feine Abstufungen sind unsichtbar → deutliche Stufen, keine feinen Verläufe.
  **Braun und Haut leuchten auf LEDs orange:** Holz/Fell/Braun sehr dunkel nehmen (wie `BRAUN`
  (33,11,0) bzw. `HELLBRAUN` (49,19,0) aus basis.py, Helligkeitsstufe 4–10), Haut blass wie `HAUT`
  (214,173,143). Dunkles Braun nicht direkt auf ebenso dunklen Grund setzen (verschmilzt).
- **Lesbar auf LEDs:** kräftige, gesättigte Farben für Figuren, große Flächen gedämpft, Figuren
  mindestens 3 Pixel breit. Abends 67 % Helligkeit; ruhige, flüssige Bewegungen.
- **Modell markieren:** Steht in deinem Auftrag ein MODELL (z. B. „Opus 5.5 hoch“),
  setz im Modul direkt unter TITEL `MODELL = "…"` mit genau diesem Wert. So lassen sich diese
  Animationen später finden und ggf. mit einem anderen Modell neu bauen.
- Schreib **nur** `animationen/NAME.py`. Keine andere Datei ändern (nicht erzeugen.py, nichts unter
  pi/), **kein git commit**.
- **Kontingent:** Du kannst jederzeit unterbrochen werden. Darum ZUERST schnell eine vollständige,
  einfache Fassung (255 Bilder, nahtlos, unter 76000) anlegen und das GIF erzeugen; erst dann in
  Schritten verfeinern und nach jedem Schritt neu erzeugen.

## Erzeugen und prüfen
`.venv/bin/python animationen/erzeugen.py NAME --bogen` (im Repo-Ordner)
schreibt `gifs/NAME_64x16.gif`, `vorschau/NAME_64x16_vorschau.gif` und `NAME_bogen.png` (im Repo-Ordner). Den Bogen mit dem Read-Tool
selbst ansehen und verbessern, bis es gut aussieht. Eigene Hilfsdateien nur im Scratchpad-Ordner aus
deinem Auftrag. Zum Schluss `NAME_bogen.png` löschen.

## Bericht (kurz, Deutsch)
Name, TITEL, Bilder, Bytes laut groesse.py, zwei Sätze, was man sieht, ob die Runde sauber schließt.
