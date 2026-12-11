# KI für die Matrix

Zwei Dinge, beide mit demselben KI-Zugang wie die [Animation auf Anruf](WUNSCH.md) (`WUNSCH_KI_…`, OpenAI-artige
Schnittstelle, Modell muss Bilder verstehen):

| | Programm | wann |
|---|---|---|
| **Tagesregie** | `matrix_regie.py` | morgens um 05:20 |
| **Blindtest** | `matrix_blindtest.py`, `werkzeug/blindtest.py` | von Hand, für neue Animationen |

Fällt die KI aus oder liefert sie Unbrauchbares, läuft die Matrix nach dem Wechselplan.

## Tagesregie

- Die KI stellt aus den vorhandenen Animationen das Programm für heute zusammen, passend zu Wetterbericht
  (Open-Meteo, Ort auf 0,1 Grad gerundet) und Wochentag.
- Zur Wahl steht eine ausgeloste Auswahl dessen, was der Wechselplan in dieser Zeit ohnehin zeigen darf. Was in
  den letzten drei Tagen lief, kommt nicht wieder.
- Danach prüft die KI ihr Programm noch einmal auf Abwechslung und tauscht aus.
- Adventskranz, Adventskalender, Nikolaus und Neujahr behalten ihre Plätze. Am 24.12., 31.12. und 1.1. gibt es
  keine Regie. Wünsche per Anruf gehen vor.
- Das Programm steht in `/var/lib/matrix-waechter/regie.json` und gilt nur an diesem Tag.
- Eigene Animationen für einen bestimmten Tag: `/var/lib/matrix-waechter/szene.json` mit
  `{"tag": "2026-12-24", "szenen": {"kamin": "Titel"}}`. Sie bekommen an diesem Tag die Plätze `SZENE_UM`.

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

Mitlesen: `journalctl -u matrix-regie`. Tests: `.venv/bin/python -m unittest pi/test_ki.py`.
