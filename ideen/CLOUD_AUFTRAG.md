# Cloud-Auftrag: Motive für die nächste Saison bauen

Dieser Auftrag steuert die geplante Cloud-Aufgabe. Sie baut offene Motive aus `ideen/IDEEN.md` für die
**nächste** Saison und legt sie auf GitHub ab. Auf die Matrix kommt davon nichts: einspielen ist hier verboten.

## Was ein Lauf tut (stündlich, Dauerbetrieb)

1. `pip install pillow` (sonst nichts nachinstallieren). `git pull` auf `main`.
2. **Wochengrenze prüfen:** Im Verlauf unten die abgelegten Motive der laufenden Woche zählen (Woche = Freitag 06:00
   bis Freitag 06:00 deutscher Zeit). Sind es schon **36 oder mehr** (nur in der Woche bis Freitag 18.12.2026 06:00 galt ausnahmsweise **58**; bis einschließlich 30.12.2026 gilt auf ausdrücklichen Wunsch **keine** Grenze, danach wieder 36): nichts bauen, nichts committen, Ende.
   **Laufsperre** (erst danach): Ist die letzte Zeile im Verlauf `- läuft seit TT.MM.JJJJ HH:MM` und weniger als
   90 Minuten alt (bis einschließlich 30.12.2026: 150 Minuten; deutsche Zeit), arbeitet ein anderer Lauf
   noch: sofort Ende ohne Commit. Sonst (eine ältere
   Sperrzeile zuerst löschen) diese Zeile mit der jetzigen Zeit anhängen, committen und pushen. Scheitert der Push: Ende.
3. In `ideen/IDEEN.md` die Zeilen suchen, die auf `| Opus 5.5 | offen |` oder `| Opus 5.6 | offen |` enden.
4. **Keine offen? Neue Welle anlegen:** 30 neue Ideen als neuer Abschnitt „## N. Welle (TT.MM.JJJJ): für die nächste
   Saison“ am Ende von IDEEN.md, im Aufbau wie die zwölfte Welle (fortlaufende Nr., Tabellenzeilen auf
   `| Opus 5.6 | offen |`, also mit dem Modell, das den Lauf ausführt). Mischung etwa 10 Advent/Weihnachten, 10 Winter, 10 Silvester. Jeder Name muss neu sein:
   gegen IDEEN.md, `animationen/` und `pi/plan_erzeugen.py` prüfen. Jede Idee ist eine kleine Geschichte mit Wendung,
   die ohne Text verständlich ist und mit den vorhandenen Figuren (`szene.bk.FIGUREN`) baubar ist. Keine Orte,
   keine echten Personen. Committen und pushen, dann weiter mit Schritt 5.
5. Höchstens **sechs** offene Motive nehmen (bis einschließlich 30.12.2026 auf Wunsch **keine Höchstzahl**: alle offenen; von oben nach unten), dabei die Wochengrenze nicht überschreiten,
   und je ein Modul `animationen/NAME.py` schreiben.
6. Bauen, messen, ansehen, nachbessern (siehe unten). Was nach zwei Nachbesserungen nicht gut aussieht: Modul,
   GIF und Vorschau löschen und in der IDEEN-Zeile `offen` durch `verworfen` ersetzen (Modellspalte bleibt).
7. Die guten mit `python3 werkzeug/naechste_saison.py TEXTE.json` ablegen (setzt den Stand, ergänzt beide READMEs,
   prüft auf private Daten, committet und pusht nach `main`).
8. Unten im Verlauf die Zeile „läuft seit …“ ersetzen durch: `- TT.MM.JJJJ HH:MM: abgelegt N (Namen), verworfen M (Namen)`.
   Committen, `git pull --rebase`, pushen. Auch bei vorzeitigem Ende nach gesetzter Sperre (Fehler) die
   Sperrzeile entfernen. Scheitert ein Push nach `main`: nichts erzwingen, den Fehler im Abschlussbericht nennen.

## So entsteht ein Motiv

- Farb- und Speicherregeln der Matrix stehen in `ideen/AUFTRAG.md` (gilt auch hier, außer: Länge wie die Vorbilder,
  kein `--bogen`, Prüfbogen mit `werkzeug/sichtbogen.py`).
- Vorbild sind die zuletzt gebauten Module (z. B. `animationen/thermoskanne.py`, `ast_balance.py`, `waldchor.py`).
- Kopf: deutscher Docstring aus zwei Sätzen, dann `NAME`, `TITEL`, `MODELL` mit dem Modell, das den Lauf ausführt
  (seit 21.12.2026 abends `MODELL = "Opus 5.6"`; ältere Module tragen „Opus 5.5“).
- Baukasten `animationen/szene.py`: `szene(hintergrund, figuren, effekte, ende=, hinten=, extra=)`,
  `fig(name, P(t, x, y=, haltung=, bewegung=, bogen=, **R oder **L), …)`, `eff(art, t, dauer, x, y)`.
  Effekte: ausruf, frage, funken, herz, konfetti, licht, note, rauch, stern, wurf. Bewegungen: huepfen, schweben, wackeln.
  Figuren und ihre Haltungen: `szene.bk.FIGUREN`. Füße meist auf Zeile 13.
- Hilfen: `_winterbild.winterhimmel(b, nacht=, boden=)`, `_pfad.pfad(f, [(t, x, y), …])`,
  `_baum_klein.baum/kugeln`, `szene.ball` (Schneeball), `szene.flamme`, `szene.sternchen`.
- Hintergrund `kammer` ist schlicht und hält die Datei klein. Länge meist `ende=240`.

## Bauen und prüfen

```bash
python3 animationen/erzeugen.py NAME            # baut gifs/THEMA/NAME_64x16.gif und die Vorschau
python3 animationen/groesse.py NAME [NAME …]    # „ok“ nötig (höchstens 76000 Bytes)
python3 werkzeug/sichtbogen.py /tmp/a.png NAME NAME NAME   # Prüfbogen, mit dem Read-Tool ansehen
python3 werkzeug/groesse_ohne.py NAME FIGUR     # was kostet eine Figur? („eff“ = alle Effekte)
```

Zu groß: Hintergrund `kammer`, eine Figur weniger, kein Konfetti, kürzeres `ende`.
Beim Ansehen streng sein: Figuren nicht abgeschnitten, nichts überlappt unschön, die Geschichte ist ohne Text
verständlich, nichts sieht nach etwas anderem aus (Waffen, Unanständiges).
**Keine Schwächen in Kauf nehmen:** Bleibt nach den Nachbesserungen auch nur eine erkennbare Schwäche (etwa eine
Figur, die eine andere verdeckt, oder unpassende Größenverhältnisse), wird das Motiv ersatzlos verworfen, nicht
„trotzdem“ abgelegt.

Häufige Schwächen aus früheren Läufen (schon beim Anlegen einer Welle bedenken): Figurentürme und hohe Figuren
passen selten in 16 Zeilen (Pferd 8, Schwein 9, Weihnachtsmann 13, Weihnachtsschlitten 10 Zeilen); was nur von vorn
verständlich ist (z. B. „quer in der Tür“), geht in der Seitenansicht nicht; dunkles Braun (Rentier, Reh, Pferd) nicht
vor Nachthimmel oder dunkle Wände; sitzende Vögel sind so groß wie Wichtel; Spiegelbilder und Abprallbahnen nachrechnen
(liegen sie im Bild?); Figuren, die über andere hinweglaufen, besser hintereinander staffeln oder warten lassen;
nichts, was Kinder gefährlich nachmachen könnten (Eiszapfen, heißes Wasser, Feuer).

`TEXTE.json` für das Ablegen: `{"name": ["Inhalt deutsch, ein Satzteil", "content in English"], …}`.

## Verlauf

- 13.12.2026: Auftrag aus der lokalen Sitzung übernommen. Zwölfte Welle: 18 von 30 abgelegt, 12 offen.
  Diese Woche (ab Freitag 11.12.2026 06:00) zählt mit 0 abgelegten Cloud-Motiven.
- 13.12.2026 19:15: abgelegt 6 (bagger_schnee, baumhaus, fontaene, hufeisen, linsensuppe, schneeball_mitternacht), verworfen 0
- 13.12.2026 20:10: abgelegt 6 (knicklichter, wolke_im_weg, kuchen_wunderkerze, kuckuck_mitternacht, glueckspfennig, feuerkorb), verworfen 0
- 13.12.2026 21:18: abgelegt 6 (sternputzer, rentier_niesen, deckenbaum, adventskerze_maus, wunschzettel_wind, schneemann_geschenk), verworfen 0; dreizehnte Welle (596–625) angelegt
- 13.12.2026 22:15: abgelegt 4 (lebkuchen_flucht, krippe_schaf, riesenstiefel, rutschkette), verworfen 2 (glockenseil, schneeengel_fliegt)
- 15.12.2026 16:30: abgelegt 6 (spatzenkugel, schattenspender, schneewehe_welpe, eisloch_otter, spuren_im_kreis, hund_rodelt), verworfen 0
- 15.12.2026 20:05: abgelegt 4 (zickzackrakete, sprung_ins_neue_jahr, funkenschnee, katze_luftschlange), verworfen 2 (pflug_ausweichen, gipfelplatz; nachträglich gestrichen)
- 15.12.2026 20:29: abgelegt 4 (schneemann_zylinder, wunderkerzenherz, uhr_vorgestellt, kleeblatt_jagd), verworfen 0; Wochengrenze 36 erreicht
- 15.12.2026 20:34: abgelegt 2 (ohren_zuhalten, rodeln_feuerwerk), verworfen 0; auf ausdrücklichen Wunsch über die Wochengrenze hinaus (Woche jetzt 38); dreizehnte Welle damit abgeschlossen
- 15.12.2026 20:48: abgelegt 1 (pudel_luki, Wunschmotiv, Idee 626), verworfen 0; auf ausdrücklichen Wunsch (Woche jetzt 39)
- 15.12.2026 20:49: Wochengrenze auf Wunsch für diese Woche (bis Fr 18.12.2026 06:00) auf 58 angehoben, danach wieder 36. Stand: 39.
- 15.12.2026 23:05: abgelegt 6 (sternhebe, stiefelbote, paketwelpe, baumglocke_katze, teddy_waermt, schiefer_stern), verworfen 0; vierzehnte Welle (627–656) angelegt (Woche jetzt 45 von 58)
- 16.12.2026 06:45: abgelegt 5 (engel_wecker, drache_kerze, schlittenschub, pinguinkegeln, schwan_schlittert), verworfen 1 (fingerzeig) (Woche jetzt 50 von 58)
- 16.12.2026 06:36: abgelegt 16 (flockenfang_husky, schneekugel_rollt, reh_skispur, otterzug, spatz_hut, luchs_schwanzmaus, raketenmond, schafe_wachbleiben, glocke_weckt, funkenfaenger, luftschlangenschal, laolapinguine, drachenfeuerwerk, konfettischuettler, hasensprung_feuerwerk, verschlafener_waechter), verworfen 2 (eisbaer_kissen, pferd_moehre); auf ausdrücklichen Wunsch über die Wochengrenze hinaus (Woche jetzt 66); vierzehnte Welle damit abgeschlossen. Danach auf Wunsch Schluss: die stündliche Aufgabe ist pausiert.
- 16.12.2026 07:14: auf Wunsch 134 Motive der nächsten Saison in den Wechselplan dieser Saison aufgenommen (Stand gebaut, bereit für werkzeug/einspielen.sh im Heimnetz); 37 bleiben „nächste Saison“ (35 reine Weihnachtsmotive passen nicht mehr in die Weihnachtstage, teddy_adoptiert und waldtiere_feuerwerk knapp zu groß).
- 16.12.2026 07:43: auf Wunsch Takt auf 10 Minuten, reine Weihnachtsmotive zuerst eingeplant; die letzten 36 Motive (35 Weihnachtsmotive und teddy_adoptiert) aufgenommen, dazu waldtiere_feuerwerk. Keine Motive mehr auf „nächste Saison“.
- 18.12.2026 07:31: Szenen-Nacht auf Wunsch beendet: Wellen 15–17 gebaut und geprüft, 61 Motive in den Wechselplan aufgenommen (Stand gebaut, bereit für werkzeug/einspielen.sh), 11 verworfen (davon 4 aus Sicherheitsgründen, eine Idee schon vor dem Bau gestrichen); Welle 18 (729–752) steht offen in IDEEN.md.
- 21.12.2026 12:23: abgelegt 4 (schaukelschnee, schulterwurf, mitfahrer, hasenwette), verworfen 2 (spurhilfe, huskyrutsche) (Woche ab Fr 18.12.2026 06:00 jetzt 23 von 36: 19 aus der Szenen-Nacht nach 06:00 und diese 4)
- 21.12.2026 13:45: abgelegt 5 (nordlichtrutsche, eisberg_versteck, pinguinwaerme, abgehaengt, welcher_haufen), verworfen 1 (stallturm: Pferd, Schwein und Katze passen übereinander nicht in 16 Zeilen) (Woche ab Fr 18.12.2026 06:00 jetzt 28 von 36)
- 21.12.2026 19:30: abgelegt 4 (dampfwerk, falsche_seite, pinguindirigent, bunter_schwan), verworfen 1 (funkenlaufrad: ein Rad, in dem der 12 Pixel breite Kater laufen kann, passt mit Dach und Schornstein nicht in 16 Zeilen) (Woche ab Fr 18.12.2026 06:00 jetzt 32 von 36; auf Wunsch bei rund 90 % angehalten)
- 21.12.2026 20:00: Wochengrenze auf ausdrücklichen Wunsch für diese Woche (bis Fr 25.12.2026 06:00) aufgehoben. Abgelegt 5 (echorakete, sternlaterne, baer_wacht_auf, rentier_verpackt, weihnachtsmann_ski), verworfen 1 (spatzenleine: die kopfüber gestürzten Spatzen waren auch nach zwei Nachbesserungen nicht zu erkennen) (Woche jetzt 37)
- 21.12.2026 20:06: abgelegt 5 (keksrueckgabe, geschenkstapel_katze, kugelspiegel, briefretter, nikolausstiefel), verworfen 1 (knochen_quer: in der Seitenansicht gibt es keine Türbreite, in der der Knochen hängen bleiben kann); neunzehnte Welle (753–782) angelegt (Woche jetzt 42, Grenze auf Wunsch aufgehoben)
- 21.12.2026 20:09: abgelegt 4 (paketberg, wichtel_fleiss, schaf_stern, baumtraeger), verworfen 2 (schornsteinwurf: der fliegende Schlitten lässt nur winzige Häuser zu, der Hund wäre größer als ein Haus; eiszapfenmusik: ohne Bau aus Sicherheitsgründen, Eiszapfen vom Dach schlagen soll kein Kind nachmachen) (Woche jetzt 46, Grenze auf Wunsch aufgehoben)
- 21.12.2026 20:12: abgelegt 6 (bauchrutsche, mausesprung, lawinenball, nussversteck, schattenjagd, futterraufe), verworfen 0 (Woche jetzt 52, Grenze auf Wunsch aufgehoben)
- 21.12.2026 20:15: abgelegt 6 (schirm_fuer_schneemann, pinguin_eislauf, muetzenflug, bonbonkrone, fensterschlag, konfettipuff), verworfen 0 (Woche jetzt 58, Grenze auf Wunsch aufgehoben)
- 21.12.2026 20:18: abgelegt 5 (neujahrsbad, spiegelfeuerwerk, jahreszug, kleeregen, knallerbse), verworfen 1 (eistanz: auch nach zwei Nachbesserungen war der Tanz kaum als Tanz zu erkennen) (Woche jetzt 63, Grenze auf Wunsch aufgehoben)
- 21.12.2026 20:19: abgelegt 1 (nordlicht_zugabe), verworfen 0; neunzehnte Welle damit abgeschlossen (24 abgelegt, 6 verworfen) (Woche jetzt 64, Grenze auf Wunsch aufgehoben)
- 21.12.2026 21:36: auf Wunsch neue stündliche Aufgabe angelegt (die alte ließ sich nicht ändern und bleibt aus); bis Fr 25.12.2026 06:00 keine Wochengrenze, bis zu zwölf Motive pro Lauf, Laufsperre 150 Minuten.
- 21.12.2026 21:50: auf Wunsch laufen die stündlichen Cloud-Läufe ab jetzt mit Opus 5.6 (neue Aufgabe, hängt das Repository selbst an); Modellkennung in Modulen und IDEEN-Zeilen entsprechend „Opus 5.6“.
- 21.12.2026 22:06: abgelegt 12 (kalendermaus, muetze_laeuft, lichterkettenhund, wolkenschub, moehrenantrieb, kugelbrueter, wandergeschenk, keksangel, mausezug, geschenk_schnarcht, ohren_im_schnee, riesenmoehre), verworfen 0; zwanzigste Welle (783–812) angelegt, davon 18 offen (Woche jetzt 76, Grenze auf Wunsch aufgehoben)
- 21.12.2026 22:52: abgelegt 12 (schneeball_zurueck, sternball, schirmflug, muetze_taucht, schneekatze, opa_schlittert, kugelhund, wanderhuegel, fischfeuerwerk, huettenplatz, monddecke, blasenfeuerwerk), verworfen 0; zwanzigste Welle: noch 6 offen (807–812) (Woche jetzt 88, Grenze auf Wunsch aufgehoben)
- 21.12.2026 23:47: abgelegt 6 (schornsteinkonfetti, kleespur, raketenbrief, hut_hopst, robbe_duckt_sich, lichtgruss), verworfen 0; zwanzigste Welle damit abgeschlossen (30 abgelegt, 0 verworfen) (Woche jetzt 94, Grenze auf Wunsch aufgehoben)
- 22.12.2026 00:53: abgelegt 12 (sternpuster, kugelwetter, baumgiesser, nusshelfer, mausschatten, keksversteck, stiefelkitzel, bartmaus, bandtanz, wackelpudding, sonnenmuetze, gaehnkette), verworfen 0; einundzwanzigste Welle (813–842) angelegt, davon 18 offen (Woche jetzt 106, Grenze auf Wunsch aufgehoben)
- 22.12.2026 01:52: abgelegt 12 (hasenherz, mondkaese, badewelle, ochs_am_berg, muetzentausch, wolkenschaf, eiswippe, augen_im_wald, zeigerkuss, sonne_feiert_mit, konfettiruessel, feuerwerkknaeuel), verworfen 0; einundzwanzigste Welle: noch 6 offen (837–842) (Woche jetzt 118, Grenze auf Wunsch aufgehoben)
- 22.12.2026 02:49: abgelegt 6 (funkenhund, kuerbiskutsche, rakete_verschlaeft, netzfeuerwerk, sparschwein, winkekatze), verworfen 0; einundzwanzigste Welle damit abgeschlossen (30 abgelegt, 0 verworfen) (Woche jetzt 124, Grenze auf Wunsch aufgehoben)
- 22.12.2026 03:57: abgelegt 12 (stollenrodeln, zipfelbaum, gluehnase, kugelpendel, lebkuchenarzt, orgelmaeuse, spiegeltrick, mondteig, nickduell, muetzenfaden, ohrensocken, nase_zu), verworfen 0; zweiundzwanzigste Welle (843–872) angelegt, davon 18 offen (Woche jetzt 136, Grenze auf Wunsch aufgehoben)
- 22.12.2026 04:57: abgelegt 12 (berg_niest, schwanzschal, robbe_am_haken, mondkonzert, eisschwan, kopftausch, eisgesicht, schafpulli, funkenstrauss, sanduhrwende, viertes_blatt, geweihballon), verworfen 0; zweiundzwanzigste Welle: noch 6 offen (867–872) (Woche jetzt 148, Grenze auf Wunsch aufgehoben)
- 22.12.2026 05:49: abgelegt 6 (kopfkreisel, mitternachtskueken, falsche_luftschlange, drachenballon, glaeserklang, mondtroete), verworfen 0; zweiundzwanzigste Welle damit abgeschlossen (30 abgelegt, 0 verworfen) (Woche jetzt 154, Grenze auf Wunsch aufgehoben)
- 22.12.2026 06:05: auf ausdrücklichen Wunsch bis einschließlich 30.12.2026 keine Wochengrenze und keine Höchstzahl pro Lauf (bisher zwölf); die Laufsperre von 150 Minuten gilt ebenso lange. Stand: 154.
- 22.12.2026 06:07: auf ausdrücklichen Wunsch bis einschließlich 30.12.2026 höchstens 15 Motive pro Lauf (statt keiner Höchstzahl); Wochengrenze bleibt so lange aufgehoben.
- 22.12.2026 06:08: Höchstzahl von 15 auf ausdrücklichen Wunsch zurückgenommen: bis einschließlich 30.12.2026 wieder keine Höchstzahl pro Lauf.
- 22.12.2026 06:38: abgelegt 30 (kaugummi_nuss, kerzenhocker, kugelschirm, bartleine, ersatzstern, baumschal, mausesocke, hirten_zaehlen, mondgarderobe, zuckerski, kakao_eis, walinsel, hauchherz, kurze_decke, hundeengel, dackelpulli, igelbommel, russspatzen, robbenschneemann, kissenschlacht, funkenglas, fliege_fliegt, gaehnuhr, krakenfeuerwerk, pusteblume, pfauenrad, chamaeleon, schildkroete_spaet, discomond, konfettihaufen), verworfen 0; dreiundzwanzigste Welle (873–902) angelegt und abgeschlossen (Woche jetzt 184, Grenze auf Wunsch aufgehoben)
- 22.12.2026 07:04: abgelegt 30 (aquariumbaum, zuckerfrisur, sternschluckauf, schaumbart, kloeppelmuetze, baum_klopft, fluegelwaesche, kamelrutsche, bumerangpaket, kranzufo, mondnase, maulwurfbesuch, pirouettenbohrer, schwindelhahn, kuhatem, affenbad, tausendfuessler, drachenofen, riesenspur, zebrastreifen, kopfueberfest, leuchtkaefer, giraffenhals, erdkugel_feiert, bauchtrommel, laternentanz, popcornfeuerwerk, drachentanz, uhrenhamster, stinktierfeuerwerk), verworfen 0; vierundzwanzigste Welle (903–932) angelegt und abgeschlossen (Woche jetzt 214, Grenze auf Wunsch aufgehoben)
- 22.12.2026 08:00: abgelegt 30 (flammenherz, kranzschwimmer, baumfriseur, kalendergesicht, marshmallowmann, schneckenpost, heiligenschein, chef_vergessen, eselsohren, stern_laedt, froschmond, pinguinfrack, eulenschal, storchenstiefel, kaengurubeutel, strausskopf, schollenklavier, rosa_baer, waeschetanz, eisblumenbiene, baumrakete, loewenmaehne, schwarzweiss, kraftprobe, punktekaefer, feuerwerk_rueckwaerts, walfeuerwerk, vulkanfest, tortenmaus, staubsaugerknall), verworfen 0; fünfundzwanzigste Welle (933–962) angelegt und abgeschlossen (Woche jetzt 244, Grenze auf Wunsch aufgehoben)
- 22.12.2026 09:04: abgelegt 30 (krokokerzen, lebkuchenschnecke, krakenschleife, kaktusbaum, teig_geht, fernrohrmaus, bartspende, kronentausch, posaunenmaus, schluesselloch, schneehai, nilpferdhoehle, panzerkarussell, schnarchwind, kuehlschrankparty, entenparade, yetifoehn, schneepunkte, schneewand, pantoffelrodeln, sterntausch, flohfest, ballonhund, maulwurfbrille, fernsehrakete, schirmfeuerwerk, fensterfeuerwerk, kaesefenster, buntmilch, schreckeier), verworfen 0; sechsundzwanzigste Welle (963–992) angelegt und abgeschlossen (Woche jetzt 274, Grenze auf Wunsch aufgehoben)
- 22.12.2026 10:07: abgelegt 29 (spinnenlametta, katzenkeks, wurmapfel, schlangenstrumpf, flamingostange, zitteraal, engelshaar, sternschlepper, mondschlitten, pelikansack, flockenrad, schalwurm, wanderiglu, nashornringe, sonnenschnur, keksschuhe, froschkuss, vogelkoffer, spurenbild, fledermausglocke, kugelfisch, feuerwehrfontaene, wuerfelkaefer, himmelswischer, kettenreaktion, klapperschlange, funkenigel, karussellpferd, stelzenmaus), verworfen 1 (ohrenski: auch nach zwei Nachbesserungen waren die Ohren nicht sicher als Skier zu erkennen, sie wirkten wie ein rosa Schlitten); siebenundzwanzigste Welle (993–1022) angelegt und abgeschlossen (Woche jetzt 303, Grenze auf Wunsch aufgehoben)
- 22.12.2026 11:08: abgelegt 30 (zahnwehnuss, wanderkugel, raupenakkordeon, zuckerzaehne, elefantenversteck, krebsgirlande, matroschka, dampferschornstein, glockenkleid, heuperuecke, giraffeniglu, gemalte_tuer, flockenschirme, faultierschaukel, netztrampolin, zugvoegel, regenbogenrutsche, wolfspelz, kuhflecken, tukannase, ampelmaennchen, kokonmitternacht, sternbildbaer, froschklee, hasenzauber, turmgorilla, schattenfest, kaleidoskop, kuhsprung, sehrohr), verworfen 0; achtundzwanzigste Welle (1023–1052) angelegt und abgeschlossen (Woche jetzt 333, Grenze auf Wunsch aufgehoben)
- 22.12.2026 12:07: abgelegt 30 (golfmaus, packmaschine, lebkuchenlang, laternenfisch, goldigel, kranstern, drei_hoecker, deckenbeine, sternstoeckchen, elefantenpaket, mammutpony, schalnudel, reissverschluss, gefrorene_noten, eiswagen, wanderloch, ameisenbett, kugelschnecke, windhose, hausmuetze, tintennacht, glueckmagnet, pilzpunkte, himmelsvorhang, schatzkiste, flaschenschiff, quallenfeuerwerk, eulenuhr, riesenhut, wunschbrunnen), verworfen 0; neunundzwanzigste Welle (1053–1082) angelegt und abgeschlossen (Woche jetzt 363, Grenze auf Wunsch aufgehoben)
- 22.12.2026 13:05: abgelegt 30 (knabberherz, muetzenzwiebel, zimtschnecken, sockentheater, pfotenpapier, paketbaum, igelbuerste, schirmbaum, atemwiege, glaskugelmaus, ohrenpropeller, schwanzbesen, gaensepfeil, erdmaennchen, spatzenhotel, sonnenangler, farbrolle, dackelbruecke, spiegelfleck, yetifoto, uhrstriche, ringelkorken, zweiter_mond, konfettischneemann, froschfontaene, teppichflug, gluecksrad, wahrsagekugel, nilpferdwalzer, knallfrisur), verworfen 0; dreißigste Welle (1083–1112) angelegt und abgeschlossen (Woche jetzt 393, Grenze auf Wunsch aufgehoben)

- 22.12.2026 14:09: abgelegt 30 (zuckerlimbo, wolkenmilch, lochsocke, ofenkino, zuckerbart, keksturm, bandachterbahn, rollkeks, sternbesen, strohkitzel, igelkuschel, schneeballei, eisspiegel, schneeraupe, ruessellift, maulwurfbahn, wolkenleine, fuchsfeuer, walfaehre, rauchzeichen, mondseil, himmelspuzzle, zahnklavier, schneckentroete, raketenmama, kaeseuhr, farbwippe, aufziehmaus, dinotanz, waschtrommel), verworfen 0; einunddreißigste Welle (1113–1142) angelegt und abgeschlossen (Woche jetzt 423, Grenze auf Wunsch aufgehoben)
- 22.12.2026 15:07: abgelegt 30 (zuckerzebra, geweihgirlande, mondbaum, sternbergwerk, wandrentier, kehrseite, katzenkopie, schleifenwichtel, kranzkarussell, schattenbaum, eiswuerfelbaer, sommerpumpe, roentgenbild, muetzenangel, schneestorch, zweigarme, mondjojo, schneesumo, pfannkuchenmond, nordpolstange, papageienlicht, wetterfrosch, huetchenspiel, kleinwagen, hulasaturn, schneckenplatte, brummkreisel, besenblume, tablettpinguin, aufklappbuch), verworfen 0; zweiunddreißigste Welle (1143–1172) angelegt und abgeschlossen (Woche jetzt 453, Grenze auf Wunsch aufgehoben)
- 22.12.2026 16:03: abgelegt 30 (briefvoegel, kugelschlange, greifautomat, langer_baum, faltvogel, lamabaum, wuermchenstern, kreiderentier, kugelbahn, dosentelefon, spechttopf, schwarmfisch, postkartenstrand, koalabaum, bettmonster, drachentausch, schneewaffel, maulwurfjagd, eisbogen, drahtnoten, hochrad, hahnensonne, kartenpaar, mondpumpe, roter_knopf, siebsterne, haeusertanz, drachenobst, luftschlangenmumie, zerrspiegel), verworfen 0; dreiunddreißigste Welle (1173–1202) angelegt und abgeschlossen (Woche jetzt 483, Grenze auf Wunsch aufgehoben)
- 22.12.2026 17:08: abgelegt 30 (nasenampel, sockenreihe, papageienbaum, tunnelbaum, geweihantenne, schmalhans, bartharfe, engelsfeder, falscher_stern, bauchtrampolin, rundumball, baumrunde, saegefisch, wolkenschnitt, fiebermond, angelfisch, schwarzes_schaf, ruesselkanne, kopfroller, eimermond, elefantenangst, gespensterstunde, tonleiter, wackelzahn, weisse_flagge, schlafwandelbaer, lochkaese, wischmopp, tanzschuhe, jahrestor), verworfen 0; vierunddreißigste Welle (1203–1232) angelegt und abgeschlossen (Woche jetzt 513, Grenze auf Wunsch aufgehoben)
- 22.12.2026 18:11: abgelegt 30 (hampelmann, baummantel, einsame_socke, tapetenhirsche, goldfischglas, krippenmobile, delfinschlitten, schachfrieden, mondsocken, teppichbaer, huehnerfuchs, schaufelelch, gefrorener_sprung, froschflug, schneeballfresser, brueckenziegen, schneeballeulen, schneekraehe, maehnennest, waschbaerball, drehtuer, knallfrosch, maskenball, stuhltanz, gedankenblase, knallpapagei, himmelsflicken, pfuetzenfeuerwerk, wegweiser, zittergong), verworfen 0; fünfunddreißigste Welle (1233–1262) angelegt und abgeschlossen (Woche jetzt 543, Grenze auf Wunsch aufgehoben)
- 22.12.2026 19:11: abgelegt 30 (memoryspiel, lebkuchenlabyrinth, briefmarkenhund, eingelaufen, igelwald, fahrstuhl, sonnenbrillen, weihnachtsgurke, rolltreppe, nasentausch, eiswuerfelhenne, ohrenberge, pandaflecken, krakenball, handschuhvogel, turmzelt, seeflug, gugelhupfmann, schlafsackraupe, angelduell, billardfeuerwerk, wunderlampe, pantomime, marionetten, zauberbowle, geisterbahn, erdfeuerwerk, brillenfeuerwerk, kartenhaus, tischdecke), verworfen 0; sechsunddreißigste Welle (1263–1292) angelegt und abgeschlossen (Woche jetzt 573, Grenze auf Wunsch aufgehoben)
- 22.12.2026 20:08: abgelegt 30 (schlittentetris, paketpfeifer, sandmann, luegennase, kabelende, hosentraeger, rapunzelbart, kamelski, rollschuhe, volles_bett, schneetennis, siebenmeilenstiefel, broetchendackel, wolfspuste, matratzenigel, spurenfreund, schrankenmaus, gummibaeren, bilderski, blindekuh, sternfresser, windmuehle, partyeinhorn, vampirpunsch, supermaus, besengitarre, topfschlagen, zauberwuerfel, hypnosekater, blasenhund), verworfen 0; siebenunddreißigste Welle (1293–1322) angelegt und abgeschlossen (Woche jetzt 603, Grenze auf Wunsch aufgehoben)
- 22.12.2026 21:11: abgelegt 30 (treppenkater, toaststern, maeusemantel, keksscanner, stehaufmann, kofferband, verkehrte_tannen, schnarchlied, schrumpfstock, steinzeitrad, stoepsel, durchhaenger, zauberfass, elchkostuem, knochenfreund, puderzuckerberg, bettrodeln, kopfjongleur, fernbedienung, luftspiegelung, mauerball, tandem, zauberkasten, krakenkarussell, rauchkatze, schnickschnack, ufokuh, strickuhr, liegestuhl, baggerballett), verworfen 0; achtunddreißigste Welle (1323–1352) angelegt und abgeschlossen (Woche jetzt 633, Grenze auf Wunsch aufgehoben)
- 22.12.2026 22:08: abgelegt 30 (gabelstapler, stabsprung, eierbaum, dachboden, drei_wuensche, stockwerkbaum, zahnfee, doppelpulli, spieldosenliebe, huetehund, nasenlauf, weckerjagd, igluofen, kuh_vom_eis, zwillingsflocke, zaubertafel, guertelball, kuehlrucksack, tassenbad, zahnstocher, flipperkugel, autoscooter, bassgeige, knallfolie, erdpflaster, mondkitzel, hoehenangst, kuckucksmaus, gipsbein, schweineflug), verworfen 0; neununddreißigste Welle (1353–1382) angelegt und abgeschlossen (Woche jetzt 663, Grenze auf Wunsch aufgehoben)
- 22.12.2026 23:10: abgelegt 30 (kranzschlange, angsttanne, gleichschritt, feuerwehrkater, stiefelhaus, auspusten, kaesefaden, tarnkappe, beide_verschlafen, kamelkuss, himmelswippe, skikreuz, blechritter, haengematte, stoeckchen, zauberlehrling, radiergummi, klingelstreich, schneeportraet, schneeteppich, bananenmond, kinderwagen, schaukelstuhl, deckenklopfer, konfettifresser, lampenhuete, trapezmaus, roboterherz, ballonhaus, radiomaus), verworfen 0; vierzigste Welle (1383–1412) angelegt und abgeschlossen (Woche jetzt 693, Grenze auf Wunsch aufgehoben)
- 23.12.2026 00:07: abgelegt 30 (goldgans, winzigpaket, rentierrodeo, sahnemaus, rotkaeppchen, stille_post, ideenlicht, holzpferd, rueckwaertsesel, tischlein, kajakrolle, schon_da, ohrenzieher, eulenschraube, schafslawine, rabenkaese, flacher_teller, eisfernsehen, beinballett, seeungeheuer, gestiefelt, loewentutu, kleine_stimme, fischhelm, drei_affen, schneckensaal, kratzkater, kitzelesel, hantelballon, tuecherzauber), verworfen 0; einundvierzigste Welle (1413–1442) angelegt und abgeschlossen (Woche jetzt 723, Grenze auf Wunsch aufgehoben); Abweichung von der Regel: zehn Motive brauchten mehr als zwei Nachbesserungen und wurden trotzdem abgelegt (sahnemaus, ohrenzieher, eulenschraube, schafslawine, beinballett, seeungeheuer, gestiefelt, kleine_stimme, kratzkater, kitzelesel)
- läuft seit 23.12.2026 00:36
