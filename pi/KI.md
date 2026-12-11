# KI für die Matrix

Drei Dinge, alle mit demselben KI-Zugang wie die [Animation auf Anruf](WUNSCH.md) (`WUNSCH_KI_…`, OpenAI-artige
Schnittstelle, Modell muss Bilder verstehen):

| | Programm | wann |
|---|---|---|
| **Szene des Tages** | `matrix_szene.py` | nachts um 03:30 |
| **Tagesregie** | `matrix_regie.py` | morgens um 05:20 |
| **Blindtest** | `matrix_blindtest.py`, `werkzeug/blindtest.py` | bei jeder Szene, sonst von Hand |

Fällt die KI aus oder liefert sie Unbrauchbares, läuft die Matrix nach dem Wechselplan.

## Szene des Tages

```
KI → Drehbuch (JSON) → Baukasten prüft und zeichnet → Blindtest → gifs/ki_szene_64x16.gif
```

- Die KI zeichnet nicht, sie schreibt nur ein Drehbuch: Hintergrund, Wetter, Figuren, Wege, Effekte. Zur Wahl steht,
  was `animationen/baukasten.py` und `animationen/figuren.py` hergeben (`baukasten.py --katalog`).
- `baukasten.pruefen()` lehnt alles Unbekannte und Unmögliche ab (plötzlich auftauchende Figuren, zu schnell, Figuren
  ineinander, zu groß …). Die Fehler gehen zurück an die KI.
- Erkennt der Blindtest die Geschichte nicht ganz (Note unter 3), sieht die KI ihr eigenes Bild und darf
  nachbessern. Unter Note 2 wird eine Szene nie gezeigt.
- Sie läuft nur an dem Tag, für den sie entstanden ist (Plätze: `SZENE_UM` in `matrix_regie.py`). Ältere
  Szenen liegen samt Drehbuch in `/var/lib/matrix-waechter/szenen`.

Ausprobieren: `matrix_szene.py probe ORDNER 3`. Eine neue Figur kommt als Pixelbild in `figuren.py`.

## Tagesregie

- Die KI stellt aus den vorhandenen Animationen das Programm für heute zusammen, passend zu Wetterbericht
  (Open-Meteo, Ort auf 0,1 Grad gerundet) und Wochentag.
- Zur Wahl steht eine ausgeloste Auswahl dessen, was der Wechselplan in dieser Zeit ohnehin zeigen darf. Was in den letzten drei Tagen lief, kommt
  nicht wieder.
- Adventskranz, Adventskalender, Nikolaus und Neujahr behalten ihre Plätze. Am 24.12., 31.12. und 1.1. gibt es
  keine Regie. Wünsche per Anruf gehen vor.
- Das Programm steht in `/var/lib/matrix-waechter/regie.json` und gilt nur an diesem Tag.

`matrix_regie.py zeigen` zeigt das geltende Programm, `vorbei` löscht es (dann gilt sofort der Wechselplan).

## Blindtest

Die KI sieht zwölf Bilder einer Animation, ohne Titel. Was sie erkennt, wird mit der Beschreibung verglichen:
3 = Motiv und Handlung erkannt, 2 = Motiv erkannt, 1 = teilweise, 0 = nicht erkannt.

```bash
.venv/bin/python werkzeug/blindtest.py NAME                     # Beschreibung aus gifs/README.md
.venv/bin/python werkzeug/blindtest.py NAME --motiv "Ein Fuchs …"   # noch nicht eingetragen
```

Die KI ist strenger als ein Mensch, der die Bewegung sieht. Eine 0 oder 1 heißt: selbst noch einmal hinsehen.

## Einrichten

`werkzeug/ki_einspielen.sh` (zurück: `werkzeug/ki_einspielen.sh zurueck`). Der KI-Zugang kommt von
`werkzeug/wunsch_einspielen.sh zugang`.

Mitlesen: `journalctl -u matrix-szene -u matrix-regie`. Tests: `.venv/bin/python -m unittest pi/test_ki.py`.
