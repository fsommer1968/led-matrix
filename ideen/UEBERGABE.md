# Arbeitsweise für neue Animationen

Für eine Claude-Sitzung (oder einen Menschen), die hier weiterarbeitet. Zuerst `ideen/AUFTRAG.md` und
`ideen/IDEEN.md` lesen.

## Wo was geht

| Schritt | Ohne Zugang zum Pi (z. B. Claude im Web) | Rechner im selben Netz wie der Pi |
|---|---|---|
| Animationen bauen, prüfen, eintragen, committen | ja | ja |
| Auf den Pi einspielen (`werkzeug/einspielen.sh`) | nein | ja, mit `lokal/matrix.env` und SSH-Schlüssel |

`lokal/` ist nicht versioniert. `lokal/matrix.env` enthält das SSH-Ziel des Pi und die privaten Werte
(Name der Matrix, Schaltsteckdose, Koordinaten); Vorlage: `werkzeug/matrix.env.beispiel`.

## Einrichten

```bash
python3 -m venv .venv && .venv/bin/pip install pillow
.venv/bin/python -m unittest pi/test_matrix.py      # muss OK melden
```

## Neue Animationen bauen

- Offene Einträge stehen in `ideen/IDEEN.md` (Stand „offen“), von oben nach unten.
- Neue Ideen mit Midjourney als Stimmungsvorbild und Fable zum Bauen: `ideen/MIDJOURNEY.md`.
- Eine Animation je Auftrag, Vorgaben in `ideen/AUFTRAG.md`; mehrere Helfer dürfen parallel arbeiten
  (höchstens vier). Steht im Auftrag ein Modell, setzt der Helfer `MODELL = "…"` im Modul.
- Je fertiger Animation:
  1. `.venv/bin/python animationen/groesse.py NAME` → „ok“ (≤ 76000 Bytes, 255 Bilder).
  2. `.venv/bin/python werkzeug/pruefbogen.py NAME /tmp` und das Bild ansehen: Figuren lesbar, Braun nicht
     großflächig hell (leuchtet auf den LEDs orange), Motiv erkennbar. Taugt sie nichts: Modul, GIF und
     Vorschau löschen.
     Dazu der Blindtest (`pi/KI.md`, nur im Netz des Pi): `.venv/bin/python werkzeug/blindtest.py NAME --motiv
     "Was man sehen soll"`. Note 0 oder 1 → selbst noch einmal hinsehen und nachbessern.
  3. `python3 werkzeug/eintragen.py NAME` (Liste, Geschichte, ANIMATIONEN, Plan, Tests, Stand „gebaut“).
  4. Je eine Zeile in beide READMEs (Tabelle „Animationen“, Name als Link auf die Vorschau) und ein Eintrag
     in `gifs/README.md` (zwei bis drei Sätze deutsch, darunter englisch kursiv).
  5. Committen.

## Einspielen (nur im Netz des Pi)

```bash
werkzeug/einspielen.sh            # alle mit Stand „gebaut“, dazu Plan und Einstellungen
werkzeug/einspielen.sh NAME …     # nur diese
```
Erzeugt den Plan mit den Koordinaten aus `lokal/matrix.env` (die Einschaltzeiten hängen am
Sonnenuntergang), schreibt `/etc/default/matrix-waechter`, kopiert GIFs und Module, legt den Vorrat an
und startet den Dienst `matrix-waechter` neu (den Pi nicht neu booten). Danach Stand „eingespielt“
committen.

## Regeln für dieses öffentliche Repository

- Keine privaten Daten: keine Namen, Adressen, IPs, Gerätenamen oder Koordinaten des eigenen Standorts.
  Diese gehören nur nach `lokal/`. Vor jedem Commit danach suchen.
- Keine fremden Figuren, Marken oder Bilder; Animationen sind selbst gezeichneter Python-Code.
- Animationen ohne Text, außer er gehört ausdrücklich zum Motiv.
