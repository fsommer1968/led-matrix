#!/usr/bin/env python3
"""Erzeugt die Wechsellisten (MATRIX_GIFS…) für den Matrix-Wächter: Wechsel alle MATRIX_WECHSEL_MINUTEN
Minuten (Standard 15; erlaubt 5, 6, 10, 15, 30 – Teiler von 30, damit volle und halbe Stunden Plätze bleiben).
Der Wert steht in der Vorlage pi/matrix-waechter.default, die Umgebung (lokal/matrix.env) geht vor.
Alle Daten (Adventssonntage, Nikolaus, Weihnachten, Silvester, Ende) entstehen aus dem Jahr:
ab Juli gilt die kommende Saison (MATRIX_JAHR=2027 erzwingt Neujahr 2027). Danach die
Silvester-Animationen neu erzeugen (Jahreszahl), sie heißen dann neujahr_<Jahr>.
Ursprünglich (23.11.2026) jede Phase als exakte Liste von Plätzen (je SCHRITT) ab ihrem Beginn.

Regeln:
  - Animationen nur auf Plätze, in denen die Matrix an ist (Zeitplan + Sonnenuntergang);
    ein unsichtbarer Platz bekommt dasselbe GIF wie der nächste sichtbare (kein Upload bei aus).
  - Vor dem 1. Advent: allgemeine Winter-/Vorweihnachts-Animationen.
  - Adventswochen (ab 29.11., 6.12., 13.12., 20.12. 05:30): Kranz der Woche Sonntag früh
    06:30 und 07:30, Sonntagabend zu jeder vollen Stunde, Mittwoch und Freitag 18:00;
    Adventskalender täglich 17:00; Nikolaus am 6.12. früh 07:00/08:00 und abends zur
    halben Stunde.
  - Weihnachten 25./26.12. (Grüße). 27.–30.12.: Silvester-Motive und Wintermotive im Wechsel (BLOCK), damit
    sich weniger wiederholt. 31.12.: nur Silvester-Motive, die vorher nicht liefen (23:00 Feuerwerk, 23:30 Countdown),
    Neujahrsgruß 31.12. 23:59:18.
  - Übrige reihum, nie zweimal hintereinander.
  - Feste Plätze hängen an Uhrzeiten (volle und halbe Stunde) und sind je einen Platz lang; der
    Countdown füllt an Silvester alle Plätze ab 23:30.

Aufruf:  python3 pi/plan_erzeugen.py            schreibt den Block in die Vorlage
         python3 pi/plan_erzeugen.py --zeigen   Plan Tag für Tag ausgeben
"""
import datetime
import itertools
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matrix_zeitplan as zp  # noqa: E402

Z = zp.ZONE
VORLAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "matrix-waechter.default")
ERLAUBT = (5, 6, 10, 15, 30)                                     # Teiler von 30: :00 und :30 sind immer Plätze


def wechsel_minuten(vorlage=VORLAGE):
    """Minuten zwischen zwei Wechseln: MATRIX_WECHSEL_MINUTEN aus der Umgebung, sonst aus der Vorlage, sonst 15."""
    text = os.environ.get("MATRIX_WECHSEL_MINUTEN", "").strip().strip('"')
    if not text:
        try:
            with open(vorlage, encoding="utf-8") as f:
                m = re.search(r"^MATRIX_WECHSEL_MINUTEN=(.*)$", f.read(), flags=re.M)
            text = m.group(1).strip().strip('"') if m else ""
        except OSError:
            text = ""
    if not text:
        return 15
    if not text.isdigit() or int(text) not in ERLAUBT:
        raise ValueError(f"MATRIX_WECHSEL_MINUTEN={text}: erlaubt sind {', '.join(map(str, ERLAUBT))}")
    return int(text)


MINUTEN = wechsel_minuten()                                      # bis 25.11.2026 fest 30, dann fest 15
SCHRITT = datetime.timedelta(minutes=MINUTEN)
WECHSEL = " ".join(f"{h:02d}:{m:02d}" for h in range(24) for m in range(0, 60, MINUTEN))

ALLGEMEIN = ["kamin", "schlittenflug", "polarlicht", "lebkuchen", "zug", "glocken", "pinguine",
             "weihnachtsmarkt", "rentier", "schneeballschlacht", "auspacken", "lichterhaus",
             "eislaufen", "plaetzchen", "futterhaus", "werkstatt", "winterwald", "schneeflocken",
             "baum_schmuecken", "rodeln", "wunschzettel", "bratapfel", "geschenkeberg", "stadt_schnee",
             "weihnachtsmann_rentier",
             # Winter
             "skifahrer", "schneepflug", "schneekugel", "hundeschlitten", "eisbaer", "iglu", "eule",
             "schneemann_bauen"]
ADVENT_EXTRA = ["hirten", "krippe", "stille_nacht"]          # erst im Advent
WEIHNACHTEN = ["weihnacht_bunt", "krippe", "hohoho", "stille_nacht", "schneemann", "auspacken",
               "hirten", "baum_schmuecken", "geschenkeberg", "rentier"]
SILVESTER = ["feuerwerk", "countdown", "sekt", "gluecksbringer", "jahreswechsel"]
# Erzgebirge, Schwarzwald und Katze: im allgemeinen Wechsel und an Weihnachten
HEIMAT = ["kuckucksuhr", "schwibbogen", "nussknacker", "schwarzwald", "katze_baum", "pyramide", "raeuchermann", "glasblaeser", "schneesturm", "nachtwaechter", "turmblasen", "skispringen", "schwarzwaldbahn", "uhrentraeger", "baeckerei", "schlepplift", "kuhstall", "bollenhut", "holzschnitzer", "schwarzwaldhof", "feldbergturm", "trachtenkapelle", "uhrmacher", "hornschlitten", "bergwacht", "schinken_raeuchern", "koehler", "holzruecken", "heissluftballon", "fackelabfahrt", "sessellift", "wetterhaeuschen", "dorfbrunnen", "nebelmeer", "kachelofen", "berghuette", "schnapsbrenner", "muensterturm", "baechle", "rebschnitt", "fasnet_abstauben", "ravennaschlucht", "vesperbrett", "hirschsprung", "badnerlied", "christbaum_schlagen", "schildermaler", "kastelburg", "kandelhexe", "orgelbauer", "edelsteinschleifer", "elztalbahn", "elz_enten"]
ALLGEMEIN += HEIMAT
WEIHNACHTEN += HEIMAT
# Weitere: Silvester ab 27.12., Winter allgemein, Weihnachten auch am 25./26.
SILVESTER_NEU = ["gluecksschwein", "rakete", "kirchturm", "wunderkerzen", "wachsgiessen", "spaziergang", "raclette", "feuerzangenbowle", "neujahrsbrezel", "schornsteinfeger", "tischfeuerwerk", "silvesterparty", "brettspiel", "feuerwerk_tal", "nachtrodeln", "raketenbatterie", "sauna", "geschenk_testen", "glueckspilz", "sternsinger", "hund_versteckt", "drei_koenige", "berliner_senf", "konfetti", "christbaum_nadelt", "fondue", "neujahrsschwimmen", "puzzle", "thermalbad", "kinoabend", "reste_essen", "silvesterlauf", "rakete_kippt", "mitternachtsglocke", "troete", "weihnachtsmann_urlaub", "polonaise", "neujahrsjogger", "knallbonbon", "baumabholung", "neujahrsmorgen", "umtausch", "skiurlaub_stau", "dreikoenigskuchen", "altes_neues_jahr", "zwoelf_trauben", "drohnenshow", "feuerwerk_all", "kater_kater", "fast_geschafft", "vorsaetze", "butler_tiger", "korken_mond", "fotobox", "walzer", "karaoke", "glueckskeks", "ballonregen", "hund_ohrenschuetzer", "gym_januar", "luftschlangen", "welcher_tag", "sekt_schnee", "netz_ueberlastet", "abreisskalender", "katze_feuerwerk", "wunschballons", "ziffern_tausch", "sektpyramide", "wecker_mitternacht", "geschirrberg", "konfetti_ueberall", "glueckskarpfen", "smarthome_licht", "mitternachtskuss", "schneemann_wunderkerze", "feuerwerk_eis", "wunderkerzen_welle", "tischbombe", "silvesterschnee", "neujahrskonzert", "letzte_sonne", "raketenkiste", "pinguin_silvester", "nordlicht_neujahr", "boeller_faehnchen", "jahreskerze", "ueber_den_zaun", "feuerwerk_see", "zeiger_schieben", "himmelsschrift", "marienkaefer", "partyhuetchen", "neujahrspost", "wunderkerzen_herz", "jahreszeiten_rueckblick", "maus_rakete", "eisbaer_feuerwerk", "fontaene", "hufeisen", "linsensuppe", "schneeball_mitternacht", "knicklichter", "wolke_im_weg", "kuchen_wunderkerze", "kuckuck_mitternacht", "glueckspfennig", "feuerkorb", "zickzackrakete", "sprung_ins_neue_jahr", "funkenschnee", "katze_luftschlange", "schneemann_zylinder", "wunderkerzenherz", "uhr_vorgestellt", "kleeblatt_jagd", "ohren_zuhalten", "rodeln_feuerwerk", "raketenmond", "schafe_wachbleiben", "glocke_weckt", "funkenfaenger", "luftschlangenschal", "laolapinguine", "drachenfeuerwerk", "konfettischuettler", "hasensprung_feuerwerk", "verschlafener_waechter", "waldtiere_feuerwerk", "luftschlangenseil", "pendelkatze", "kinderturm", "guten_rutsch", "leuchtball", "moehrenrakete", "funkentreppe", "tunnel_neujahr", "iglu_knall", "mitternachtsfrieden", "ballonpinguin", "zauberwurf", "zylinderzauber", "funkenblumen", "himmelsmaler", "korkenschub", "neugieriger_mond", "pinguinraketen", "knall_lawine", "raketenslalom", "zeigerfahrt", "huskyspurt", "turm_huepft", "knallerbse", "lichtgruss", "mondtroete", "schildkroete_spaet", "stinktierfeuerwerk", "maulwurfbrille", "wuerfelkaefer", "kaleidoskop", "riesenhut", "zahnklavier", "tablettpinguin", "drachenobst", "tanzschuhe", "wegweiser", "vampirpunsch", "ufokuh", "hoehenangst", "kleine_stimme", "tuecherzauber", "schnarchballon", "gluckstausch", "hinterm_mond", "blitzwolke", "schichtwechsel", "computermaus", "tapetenwechsel", "leuchtboden", "kuchenberg", "wachskater", "das_dreieck", "farblichtbaer", "feuerwerk_im_auge", "eine_geht_nach_unten", "zwei_monde_am_fenster", "igel_ist_der_besen", "baer_wacht_auf", "blasenfeuerwerk", "sparschwein", "funkenglas", "schwarzweiss", "kettenreaktion", "himmelsvorhang", "wahrsagekugel", "aufziehmaus", "hochrad", "stuhltanz", "partyeinhorn", "schnickschnack", "trapezmaus", "tickkrokodil", "aus_dem_haeuschen", "huetchen_eis", "kalenderflieger", "schreibmaschine", "sternenschirm", "punktpunktkomma", "nullen_schauen", "null_per_schnecke", "drei_kekse_bis_null", "eins_wird_null", "torte_zaehlt_mit", "ruessel_zaehlt_herunter", "schneegesicht_zaehlt_herunter"]
SILVESTER += SILVESTER_NEU
WINTER_NEU = ["kirschtorte", "hermelin", "muehle", "holzfaeller", "pistenraupe", "wasserfall", "eishockey", "eichhoernchen", "rentier_flugschule", "maronen", "rotkehlchen", "igel", "eisstock", "schneehase", "schneeschuh", "sternschnuppen", "eiszapfen", "schneeschippen", "pferdeschlitten", "rentierfutter", "schneeburg", "langlauf", "futterkrippe", "fuchs_mausen", "eisangeln", "robbe", "flockenfaenger", "bobfahren", "schlitten_test", "schneeengel", "wildschweine", "schneemaus", "wal", "auerhahn", "dachlawine", "glatteis", "eisblumen", "kaminholz", "rentier_training", "schlitten_ziehen", "schneetunnel", "po_rutscher", "gaemse", "schlittschuh_lernen", "hirsch", "eisvogel", "dachs", "raben", "eisbrecher", "polarfuchs", "rentierherde", "walross", "tauwetter", "schneemann_frost", "specht", "fischotter", "spatzenbad", "schwaene", "elch", "orca", "schneemobil", "huskywelpen", "schneeballkanone", "schneefrau", "lupe_schneeflocke", "luchs", "riesenschneeball", "wolf", "muetze_weg", "hund_schneeball", "wildgaense", "maulwurf", "eisberg", "laternenumzug", "spuren", "waschbaer", "yeti", "skikurs", "schlittenschanze", "katze_schnee", "handschuh", "schneelaterne", "schneefraese", "bernhardiner", "leuchtturm", "sternwarte", "pirouette", "snowboard", "rehe", "meisenknoedel", "narwal", "unter_dem_eis", "biber", "siebenschlaefer", "auto_freikratzen", "eisschnitzer", "polarstation", "eismaschine", "frau_holle", "fledermaus", "strassenbahn", "bienenstock", "schneegloeckchen", "eispalast", "marder", "eichelhaeher", "zunge_laterne", "mammut", "endlos_schal", "bus_verschneit", "thermometer", "schneekanone", "biathlon", "eisklettern", "eissegeln", "skijoering", "gondel", "lawinenhund", "steinboecke", "murmeltiere", "schneeeule", "alphorn", "pv_schnee", "waermepumpe", "wallbox_schnee", "karottendieb", "eis_peitsche", "laufhilfe_pinguin", "streusalz", "eiszapfen_xylophon", "rodeln_badewanne", "curling", "heizung_entlueften", "ente_eis", "baeuchlings", "hirsch_lichter", "schneemann_kuehlschrank", "angel_stiefel", "tarnung", "rauf_und_runter", "eingeschneit_schlafen", "atemwolken", "pinguin_haltestelle", "fisch_im_eis", "robbe_ball", "spatzen_plustern", "pinguin_kette", "schwan_landung", "hase_haken", "scholle_kippt", "hund_buddelt", "mond_heulen", "pferd_waelzt", "baerchen_nachmachen", "heuler_mama", "pflughaufen", "auto_schieben", "drache_taut", "schlittenzug", "gipfelglueck", "raureif", "baer_winterschlaf", "schneemann_urlaub", "schindelmacher", "schneewipfel", "eishockey_teich", "baum_schuetteln", "vogeltraenke", "hundegespann", "hase_schneehoehle", "tiger_schnee", "schneemann_schatten", "rehkitz_spiel", "schneemann_hut", "welpe_versinkt", "schwein_schnee", "pferdedecke", "vogelscheuche", "rauchtiere", "fuchs_eingerollt", "schattenspiel", "bergecho", "marshmallows", "dick_eingepackt", "fahrrad_schnee", "katze_fenster", "hamster_backen", "holzhacken", "dosenwerfen", "thermoskanne", "schirm_schnee", "schneemann_wettbau", "ast_balance", "bagger_schnee", "nachtzug", "baumhaus", "zaunkoenig", "rutschkette", "spatzenkugel", "schattenspender", "schneewehe_welpe", "eisloch_otter", "spuren_im_kreis", "hund_rodelt", "pudel_luki", "pinguinkegeln", "schwan_schlittert", "flockenfang_husky", "schneekugel_rollt", "reh_skispur", "otterzug", "spatz_hut", "luchs_schwanzmaus", "schneemann_rodelt", "geweihfang", "huskytauziehen", "tiefschnee_hut", "knaeuelsprung", "pflugsurfer", "rehsprung_rodel", "dachlawine_katze", "gaemse_schanze", "falscher_schneemann", "drache_niest", "nordlichtwelpe", "walfontaene", "ski_ausreisser", "geweihgarderobe", "gegenwind", "schneemann_hundekopf", "hase_hilft", "schneebremse", "frostblase", "zirkuskugel", "iglu_ohne_tuer", "schneemann_domino", "kitz_sprung", "robbenaufzug", "pinguin_fliegt", "schneefussball", "drachenschlitten", "lok_schneeschieber", "astbruch", "schulterwurf", "nordlichtrutsche", "abgehaengt", "mausesprung", "futterraufe", "ohren_im_schnee", "sternball", "schneekatze", "wanderhuegel", "hasenherz", "ochs_am_berg", "eiswippe", "berg_niest", "eisschwan", "schafpulli", "hauchherz", "igelbommel", "kissenschlacht", "pirouettenbohrer", "affenbad", "riesenspur", "eulenschal", "schollenklavier", "schneehai", "kuehlschrankparty", "schneewand", "schalwurm", "sonnenschnur", "spurenbild", "faultierschaukel", "regenbogenrutsche", "tukannase", "reissverschluss", "wanderloch", "windhose", "gaensepfeil", "sonnenangler", "igelkuschel", "schneeraupe", "wolkenleine", "rauchzeichen", "roentgenbild", "zweigarme", "pfannkuchenmond", "schwarmfisch", "bettmonster", "eisbogen", "baumrunde", "fiebermond", "ruesselkanne", "huehnerfuchs", "schneeballfresser", "schneekraehe", "eiswuerfelhenne", "handschuhvogel", "gugelhupfmann", "wolfspuste", "schrankenmaus", "blindekuh", "zauberfass", "puderzuckerberg", "fernbedienung", "igluofen", "zaubertafel", "himmelswippe", "haengematte", "radiergummi", "kajakrolle", "eulenschraube", "flacher_teller", "plattkater", "chilinase", "zitronengesicht", "rabenkrug", "laufgondel", "loewennetz", "paarlauf", "schneemannliebe", "gute_nacht", "haare_zu_berge", "haubentaucher", "frueher_vogel", "birkenzebra", "eis_brechen", "stille_wasser", "seilschlange", "loch_im_eimer", "gras_wachsen", "blaues_vom_himmel", "schneetoepfer", "jahreskurbel", "hamsterbacken", "sonnenblume", "aus_allen_wolken", "regenbogenschal", "holzweg", "eiskugelmann", "gassi_gehen", "fischpendel", "quietscheente", "scheibenwischer", "pinguinladung", "eisbaerfell", "kippberg", "zeltschatten", "fragehaken", "ohrenwaermer", "moehrensteg", "hosensegel", "schneemannsaat", "viererbob", "mond_am_haken", "minus_geklaut", "comicstreifen", "kleiner_planet", "schielkater", "ball_kommt_wieder", "weiss_auf_weiss", "schreck_im_fernglas", "tag_gegen_nacht", "wer_wirft_da", "zwei_winde", "wer_baut_wen", "zug_kommt_zurueck", "pfuetzen_finden_sich", "minus_wird_plus", "hals_hoert_nicht_auf", "zweite_sonne", "kugel_nimmt_alles_mit", "schafe_decken_zu", "schneemann_als_wolke", "schornstein_wird_haustuer", "schnecke_nimmt_sie_mit", "schirm_wird_schlitten", "flamingo_wird_wieder_rosa", "pinguin_vertritt_den_kuckuck", "schnee_wandert_weiter", "huegel_sind_ein_kamel", "kleiner_kopf_grosser_hals", "vier_berge_ein_dino", "wolke_bringt_die_piste"]
ALLGEMEIN += WINTER_NEU
FEST_NEU = ["weihnachtsmann_kamin", "kerze", "christkind", "barbarazweig", "wichtel_teig", "christbaumkauf", "postbote", "gluehwein", "strohsterne", "windlichter", "christstollen", "riesenrad", "keksdieb", "schlitten_beladen", "spieluhr", "modellbahn", "weihnachtskarte", "drehorgel", "spekulatius", "geschenkband", "kranz_binden", "vorlesen", "lichterkette_entwirren", "lichterduell", "stiefel_putzen", "plattenspieler", "kerzenziehen", "kinderkarussell", "gebrannte_mandeln", "kasperle", "zimtsterne", "lebkuchenhaus_bauen", "lebkuchenherz", "vanillekipferl", "spielzeugband", "sternkarte", "wichtelpost", "weihnachtsmann_anziehen", "flammkuchen", "schmied", "bratwurststand", "springerle", "zauberer", "linzer_augen", "teig_naschen", "geschenkerutsche", "schlitten_waschanlage", "rentier_schmiede", "geschenke_verstecken", "christbaumkugel_spiegel", "katze_im_karton", "oma_strickt", "maus_lebkuchenhaus", "rentier_tankstelle", "sternenputzer", "himmelsampel", "verflogen", "geschenk_zu_gross", "baum_schief", "sack_loch", "stromausfall", "blockfloete", "sterntaler", "losbude", "mistelzweig", "weihnachtsmann_waage", "mehlwolke", "wichteltuer", "malerwichtel", "kaminstruempfe", "amaryllis", "zuckerwatte", "dominosteine", "kakao", "weihnachtsmann_friseur", "glockenspiel", "schaukelpferd", "zinnsoldaten", "teddy_naehen", "crepes", "schokobrunnen", "himmelsbaeckerei", "spritzgebaeck", "schaufenster", "duftorange", "zuckerstangen", "waffeleisen", "stromzaehler", "geschenkpapier_zu_kurz", "gans_flieht", "lebkuchenmann", "saugroboter", "hund_pulli", "weihnachtsmann_navi", "tanne_waechst", "socken_wichtel", "paketnachbar", "raumstation", "flockenfabrik", "keksdose_naehzeug", "lichterkette_birne", "lastenrad_baum", "rauchmelder", "stiefel_riesig", "paketdrohne", "wunschflieger", "tassenpfand", "strafzettel", "rentier_niest", "baum_treppenhaus", "tv_kamin", "landebahn", "selfie", "hausakku_licht", "kerze_trick", "schneemann_lichter", "wm_training", "leiter_stern", "geschenk_rollt", "glitzer", "papierflocke", "wichtel_teelicht", "nachtschicht", "papierrolle", "fenstersingen", "dose_versteckt", "spielzeug_nacht", "engel_schneeball", "wichtel_verstecken", "schneemannchor", "stern_verloren", "mondschaukel", "geschenk_schuetteln", "paketturm", "stiefel_bett", "lebkuchen_tanz", "mini_schneemann", "kugel_katze", "springteufel", "stecker_katze", "drache_kerzen", "hund_bestochen", "briefregen", "lange_liste", "rentier_abschlepp", "sterne_aufhaengen", "gloeckner", "schneemann_besuch", "tierbaum", "eisbaer_muetze", "wm_eislauf", "maeusebaum", "nuss_schmuck", "rentierstall", "baum_tanzt", "wichtel_kufen", "engel_backen", "wichtel_streik", "nikolaus_opa", "sterne_putzen", "zapfenwichtel", "kekse_zaehlen", "schneeflocke_einzeln", "adventskranz_wind", "pyramide_hebt_ab", "pfotenkeks", "sack_zu_schwer", "kerzenrennen", "geschenk_lasso", "wolkenbus", "wichtel_inventur", "flaschenpost", "waldchor", "sternputzer", "rentier_niesen", "krippe_schaf", "sternhebe", "engel_wecker", "schlittenschub", "lebendiger_advent", "lichterboot", "wunschzettel_wind", "geschenkwippe", "wolkentrampolin", "rentier_bocksprung", "sternjongleur", "sackhuepfen", "sternangler"]
ALLGEMEIN += FEST_NEU
WEIHNACHTEN += FEST_NEU
WEIHNACHT_NEU = ["bescherung", "festessen", "christmette", "orgel", "krippenspiel", "lichterbaum", "weihnachtsmann_schlaf", "baumkerzen", "engelchor", "glocke_bescherung", "familie_singt", "hirtenfeuer", "papierberg", "ochs_und_esel", "geschenke_vertauscht", "lametta", "bausatz_puff", "gedicht_aufsagen", "opa_marschmusik", "herbergssuche", "schaf_verirrt", "familienfoto", "warten_aufs_christkind", "roboter", "puppenhaus", "krippe_dino", "videoanruf", "pauker", "ausziehtisch", "milch_kekse", "paket_welpe", "heimlich_fuettern", "weihnachtsschnee", "wm_heimkehr", "neue_ski", "schlitten_einweihen", "verdauungsspaziergang", "katze_schleife", "engel_feierabend", "krippenbesuch", "schneemann_moehre", "wm_fussbad", "bratenduft", "teddy_adoptiert", "opa_eisenbahn", "strickpullis", "geschenk_im_geschenk", "brille_auf_dem_kopf", "komet_stall", "baumspitze_engel", "hund_tanne", "schlittenstau", "gelaenderrutsche", "eule_im_baum", "geschenk_fallschirm", "deckenbaum", "adventskerze_maus", "schneemann_geschenk", "lebkuchen_flucht", "riesenstiefel", "stiefelbote", "paketwelpe", "baumglocke_katze", "teddy_waermt", "schiefer_stern", "drache_kerze", "stubenrodeln", "flummi"]                                           # nur am 25./26.12.
WEIHNACHTEN += WEIHNACHT_NEU
# Nach Weihnachten (27.–30.12.): Winter und Heimat, ohne alles, worin der Weihnachtsmann, sein Schlitten
# oder Adventsschmuck vorkommt
VORBEI = ["rentier_flugschule", "rentierfutter", "rentier_training", "schlitten_test", "strassenbahn", "sternwarte",
          "sessellift", "schwarzwaldbahn", "schwibbogen", "nussknacker", "pyramide", "raeuchermann", "katze_baum", "turmblasen"]
WINTER = ["kamin", "polarlicht", "pinguine", "schneeballschlacht", "lichterhaus", "eislaufen", "futterhaus",
          "winterwald", "rodeln", "schneeflocken", "stadt_schnee", "skifahrer", "schneepflug", "schneekugel",
          "hundeschlitten", "eisbaer", "iglu", "eule", "schneemann_bauen"]
WINTER = [n for n in WINTER + WINTER_NEU + HEIMAT if n not in VORBEI]
BLOCK = (2, 8)                                                   # so viele Silvester-, so viele Wintermotive

# Nachschub: neue Motive, die nur in diesem Jahr (Schlüssel) ab dem 27.12. allein laufen („winter“ und „silvester“
# im Wechsel, BLOCK); am Silvestertag wechseln sich „nacht“ und der gewöhnliche Vorrat ab.
NACHSCHUB = {2026: {
    "winter": [
        "schulterwurf", "nordlichtrutsche", "abgehaengt", "mausesprung", "futterraufe", "ohren_im_schnee",
        "sternball", "schneekatze", "wanderhuegel", "hasenherz", "ochs_am_berg", "eiswippe", "berg_niest",
        "eisschwan", "schafpulli", "hauchherz", "igelbommel", "kissenschlacht", "pirouettenbohrer",
        "affenbad", "riesenspur", "eulenschal", "schollenklavier", "schneehai", "kuehlschrankparty",
        "schneewand", "schalwurm", "sonnenschnur", "spurenbild", "faultierschaukel", "regenbogenrutsche",
        "tukannase", "reissverschluss", "wanderloch", "windhose", "gaensepfeil", "sonnenangler",
        "igelkuschel", "schneeraupe", "wolkenleine", "rauchzeichen", "roentgenbild", "zweigarme",
        "pfannkuchenmond", "schwarmfisch", "bettmonster", "eisbogen", "baumrunde", "fiebermond",
        "ruesselkanne", "huehnerfuchs", "schneeballfresser", "schneekraehe", "eiswuerfelhenne",
        "handschuhvogel", "gugelhupfmann", "wolfspuste", "schrankenmaus", "blindekuh", "zauberfass",
        "puderzuckerberg", "fernbedienung", "igluofen", "zaubertafel", "himmelswippe", "haengematte",
        "radiergummi", "kajakrolle", "eulenschraube", "flacher_teller", "plattkater", "chilinase",
        "zitronengesicht", "rabenkrug", "laufgondel", "loewennetz", "paarlauf", "schneemannliebe",
        "gute_nacht", "haare_zu_berge", "haubentaucher", "frueher_vogel", "birkenzebra", "eis_brechen",
        "stille_wasser", "seilschlange", "loch_im_eimer", "gras_wachsen", "blaues_vom_himmel",
        "schneetoepfer", "jahreskurbel", "hamsterbacken", "sonnenblume", "aus_allen_wolken",
        "regenbogenschal", "holzweg", "eiskugelmann", "gassi_gehen", "fischpendel", "quietscheente",
        "scheibenwischer", "pinguinladung", "eisbaerfell", "kippberg", "zeltschatten", "fragehaken",
        "ohrenwaermer", "moehrensteg", "hosensegel", "schneemannsaat", "viererbob", "mond_am_haken",
        "minus_geklaut", "comicstreifen", "kleiner_planet", "schielkater", "ball_kommt_wieder",
        "weiss_auf_weiss", "schreck_im_fernglas", "tag_gegen_nacht", "wer_wirft_da", "zwei_winde",
        "wer_baut_wen", "zug_kommt_zurueck", "pfuetzen_finden_sich", "minus_wird_plus",
        "hals_hoert_nicht_auf", "zweite_sonne", "kugel_nimmt_alles_mit", "schafe_decken_zu",
        "schneemann_als_wolke", "schornstein_wird_haustuer", "schnecke_nimmt_sie_mit",
        "schirm_wird_schlitten", "flamingo_wird_wieder_rosa", "pinguin_vertritt_den_kuckuck",
        "schnee_wandert_weiter", "huegel_sind_ein_kamel", "kleiner_kopf_grosser_hals", "vier_berge_ein_dino",
        "wolke_bringt_die_piste"],
    "silvester": [
        "knallerbse", "lichtgruss", "mondtroete", "schildkroete_spaet", "stinktierfeuerwerk",
        "maulwurfbrille", "wuerfelkaefer", "kaleidoskop", "riesenhut", "zahnklavier", "tablettpinguin",
        "drachenobst", "tanzschuhe", "wegweiser", "vampirpunsch", "ufokuh", "hoehenangst", "kleine_stimme",
        "tuecherzauber", "schnarchballon", "gluckstausch", "hinterm_mond", "blitzwolke", "schichtwechsel",
        "computermaus", "tapetenwechsel", "leuchtboden", "kuchenberg", "wachskater", "das_dreieck",
        "farblichtbaer", "feuerwerk_im_auge", "eine_geht_nach_unten", "zwei_monde_am_fenster",
        "igel_ist_der_besen"],
    "nacht": [
        "baer_wacht_auf", "blasenfeuerwerk", "sparschwein", "funkenglas", "schwarzweiss", "kettenreaktion",
        "himmelsvorhang", "wahrsagekugel", "aufziehmaus", "hochrad", "stuhltanz", "partyeinhorn",
        "schnickschnack", "trapezmaus", "tickkrokodil", "aus_dem_haeuschen", "huetchen_eis",
        "kalenderflieger", "schreibmaschine", "sternenschirm", "punktpunktkomma", "nullen_schauen",
        "null_per_schnecke", "drei_kekse_bis_null", "eins_wird_null", "torte_zaehlt_mit",
        "ruessel_zaehlt_herunter", "schneegesicht_zaehlt_herunter"],
}}

# Geschichten: Statt reihum laufen die Animationen als kleine Geschichten
# nacheinander. Jede Phase nimmt aus dieser Reihenfolge, was in ihrem Vorrat ist; noch nicht
# eingespielte Namen (Ideenliste) werden übersprungen und erscheinen von selbst, sobald es sie gibt.
# Was in keiner Geschichte steht, läuft am Ende jeder Runde.
GESCHICHTEN = [
    ("Im verschneiten Dorf", ["stadt_schnee", "schneepflug", "postbote", "lichterhaus", "windlichter",
                              "schneekugel", "zug", "pferdeschlitten", "nachtwaechter", "eiszapfen", "schneeschippen", "baeckerei", "flockenfaenger", "dachlawine", "glatteis", "lichterduell", "schneefraese", "sternwarte", "auto_freikratzen", "strassenbahn", "schaufenster", "zunge_laterne", "bus_verschneit", "thermometer", "stromzaehler", "pv_schnee", "tanne_waechst", "paketnachbar", "lastenrad_baum", "stiefel_riesig", "baum_treppenhaus", "hausakku_licht", "waermepumpe", "wallbox_schnee", "streusalz", "schneemann_lichter", "fenstersingen", "schneemannchor", "mini_schneemann", "gloeckner", "weihnachtsschnee", "schneemann_schatten", "rauchtiere", "fahrrad_schnee", "schirm_schnee", "bagger_schnee", "spatz_hut", "schneemann_moehre", "lebendiger_advent", "geschenk_fallschirm", "lichterboot", "wunschzettel_wind", "riesenstiefel", "stiefelbote", "pflugsurfer", "dachlawine_katze", "drache_niest", "gegenwind", "lok_schneeschieber", "abgehaengt", "windhose", "wolkenleine", "rauchzeichen", "gugelhupfmann", "schrankenmaus", "puderzuckerberg"]),
    ("Weihnachtsmarkt", ["christbaumkauf", "weihnachtsmarkt", "gluehwein", "maronen", "lebkuchen", "glocken", "turmblasen", "riesenrad", "drehorgel", "kerzenziehen", "kinderkarussell", "gebrannte_mandeln", "kasperle", "lebkuchenherz", "flammkuchen", "schmied", "bratwurststand", "zauberer", "losbude", "zuckerwatte", "glockenspiel", "crepes", "tassenpfand"]),
    ("Weihnachtsbäckerei", ["plaetzchen", "wichtel_teig", "bratapfel", "kirschtorte", "strohsterne", "christstollen", "keksdieb", "spekulatius", "zimtsterne", "lebkuchenhaus_bauen", "vanillekipferl", "springerle", "linzer_augen", "teig_naschen", "maus_lebkuchenhaus", "mehlwolke", "dominosteine", "schokobrunnen", "spritzgebaeck", "waffeleisen", "lebkuchenmann", "dose_versteckt", "lebkuchen_tanz", "pfotenkeks"]),
    ("Beim Weihnachtsmann", ["wunschzettel", "werkstatt", "geschenkeberg", "rentier_flugschule", "rentier",
                             "weihnachtsmann_rentier", "schlittenflug", "weihnachtsmann_kamin", "rentierfutter", "schlitten_beladen", "geschenkband", "schlitten_test", "spielzeugband", "sternkarte", "wichtelpost", "weihnachtsmann_anziehen", "rentier_training", "geschenkerutsche", "schlitten_waschanlage", "rentier_schmiede", "rentier_tankstelle", "himmelsampel", "verflogen", "sack_loch", "weihnachtsmann_waage", "malerwichtel", "weihnachtsmann_friseur", "teddy_naehen", "zuckerstangen", "weihnachtsmann_navi", "paketdrohne", "strafzettel", "rentier_niest", "landebahn", "selfie", "wm_training", "geschenk_rollt", "nachtschicht", "wichtel_verstecken", "paketturm", "hund_bestochen", "briefregen", "lange_liste", "rentier_abschlepp", "wm_eislauf", "rentierstall", "wichtel_kufen", "wichtel_streik", "kekse_zaehlen", "sack_zu_schwer", "geschenk_lasso", "wichtel_inventur", "rentier_niesen", "sternhebe", "schlittenschub", "wm_heimkehr", "wm_fussbad", "brille_auf_dem_kopf", "geschenkwippe", "rentier_bocksprung", "sackhuepfen"]),
    ("Kinder im Schnee", ["schneemann_bauen", "schneeballschlacht", "rodeln", "iglu", "eislaufen", "eishockey",
                          "eisstock", "skifahrer", "pistenraupe", "schneeschuh", "schneeburg", "skispringen", "langlauf", "bobfahren", "schneeengel", "schlitten_ziehen", "schneetunnel", "po_rutscher", "schlittschuh_lernen", "schneeballkanone", "schneefrau", "lupe_schneeflocke", "riesenschneeball", "muetze_weg", "laternenumzug", "skikurs", "schlittenschanze", "handschuh", "schneelaterne", "bernhardiner", "pirouette", "snowboard", "eisschnitzer", "eismaschine", "endlos_schal", "schneekanone", "biathlon", "eisklettern", "skijoering", "gondel", "lawinenhund", "eis_peitsche", "laufhilfe_pinguin", "eiszapfen_xylophon", "rodeln_badewanne", "curling", "rauf_und_runter", "atemwolken", "hund_buddelt", "pflughaufen", "auto_schieben", "drache_taut", "schlittenzug", "gipfelglueck", "schneemann_urlaub", "eishockey_teich", "baum_schuetteln", "schneemann_hut", "welpe_versinkt", "marshmallows", "dick_eingepackt", "dosenwerfen", "schneemann_wettbau", "baumhaus", "schattenspender", "spuren_im_kreis", "hund_rodelt", "schneekugel_rollt", "neue_ski", "schlitten_einweihen", "schneemann_geschenk", "schneemann_rodelt", "geweihfang", "rehsprung_rodel", "falscher_schneemann", "ski_ausreisser", "schneemann_hundekopf", "schneebremse", "frostblase", "zirkuskugel", "schneemann_domino", "schneefussball", "drachenschlitten", "schulterwurf", "schneekatze", "ochs_am_berg", "hauchherz", "schneehai", "schneewand", "schneeraupe", "roentgenbild", "zweigarme", "bettmonster", "schneeballfresser", "handschuhvogel", "fernbedienung", "zaubertafel", "radiergummi", "schneemannliebe", "seilschlange", "schneemannsaat", "minus_geklaut", "comicstreifen", "ball_kommt_wieder", "wer_wirft_da", "wer_baut_wen", "pfuetzen_finden_sich", "minus_wird_plus", "kugel_nimmt_alles_mit"]),
    ("Tiere im Winterwald", ["futterhaus", "rotkehlchen", "eichhoernchen", "hermelin", "winterwald",
                             "schneehase", "igel", "eule", "sternschnuppen", "schneeflocken", "futterkrippe", "fuchs_mausen", "wildschweine", "schneemaus", "auerhahn", "gaemse", "hirsch", "eisvogel", "dachs", "raben", "specht", "fischotter", "spatzenbad", "schwaene", "luchs", "hund_schneeball", "wildgaense", "maulwurf", "spuren", "waschbaer", "katze_schnee", "rehe", "meisenknoedel", "unter_dem_eis", "biber", "siebenschlaefer", "fledermaus", "bienenstock", "marder", "eichelhaeher", "steinboecke", "murmeltiere", "schneeeule", "karottendieb", "ente_eis", "hirsch_lichter", "angel_stiefel", "tarnung", "fisch_im_eis", "spatzen_plustern", "schwan_landung", "hase_haken", "mond_heulen", "pferd_waelzt", "raureif", "baer_winterschlaf", "schneewipfel", "vogeltraenke", "hase_schneehoehle", "tiger_schnee", "rehkitz_spiel", "fuchs_eingerollt", "hamster_backen", "waldchor", "thermoskanne", "ast_balance", "zaunkoenig", "spatzenkugel", "eisloch_otter", "schwan_schlittert", "reh_skispur", "otterzug", "luchs_schwanzmaus", "tiefschnee_hut", "gaemse_schanze", "geweihgarderobe", "hase_hilft", "kitz_sprung", "astbruch", "mausesprung", "futterraufe", "wanderhuegel", "hasenherz", "eisschwan", "igelbommel", "affenbad", "eulenschal", "schalwurm", "spurenbild", "faultierschaukel", "tukannase", "reissverschluss", "igelkuschel", "pfannkuchenmond", "eisbogen", "baumrunde", "ruesselkanne", "schneekraehe", "wolfspuste", "himmelswippe", "haengematte", "eulenschraube", "flacher_teller", "chilinase", "rabenkrug", "gute_nacht", "birkenzebra", "eis_brechen", "gras_wachsen", "ohrenwaermer", "hals_hoert_nicht_auf", "schafe_decken_zu", "flamingo_wird_wieder_rosa", "huegel_sind_ein_kamel", "kleiner_kopf_grosser_hals"]),
    ("Schwarzwald", ["holzfaeller", "muehle", "wasserfall", "glasblaeser", "kuckucksuhr", "schneesturm",
                     "schwarzwald", "schwarzwaldbahn", "uhrentraeger", "kuhstall", "schlepplift", "bollenhut", "holzschnitzer", "schwarzwaldhof", "feldbergturm", "trachtenkapelle", "uhrmacher", "hornschlitten", "bergwacht", "schinken_raeuchern", "koehler", "holzruecken", "heissluftballon", "fackelabfahrt", "sessellift", "wetterhaeuschen", "dorfbrunnen", "nebelmeer", "kachelofen", "berghuette", "schnapsbrenner", "alphorn", "fasnet_abstauben", "ravennaschlucht", "vesperbrett", "hirschsprung", "christbaum_schlagen", "schildermaler", "schindelmacher"]),
    ("Weihnachtsstube", ["barbarazweig", "kerze", "schwibbogen", "pyramide", "nussknacker", "raeuchermann",
                         "katze_baum", "kamin", "spieluhr", "modellbahn", "weihnachtskarte", "kranz_binden", "vorlesen", "lichterkette_entwirren", "eisblumen", "stiefel_putzen", "plattenspieler", "kaminholz", "geschenke_verstecken", "christbaumkugel_spiegel", "katze_im_karton", "oma_strickt", "geschenk_zu_gross", "baum_schief", "stromausfall", "blockfloete", "mistelzweig", "wichteltuer", "kaminstruempfe", "amaryllis", "kakao", "schaukelpferd", "duftorange", "geschenkpapier_zu_kurz", "gans_flieht", "saugroboter", "hund_pulli", "socken_wichtel", "keksdose_naehzeug", "lichterkette_birne", "rauchmelder", "tv_kamin", "heizung_entlueften", "kerze_trick", "leiter_stern", "glitzer", "papierflocke", "wichtel_teelicht", "papierrolle", "spielzeug_nacht", "geschenk_schuetteln", "stiefel_bett", "kugel_katze", "springteufel", "stecker_katze", "drache_kerzen", "schneemann_besuch", "maeusebaum", "baum_tanzt", "nikolaus_opa", "zapfenwichtel", "adventskranz_wind", "pyramide_hebt_ab", "kerzenrennen", "schattenspiel", "katze_fenster", "baumspitze_engel", "hund_tanne", "gelaenderrutsche", "eule_im_baum", "deckenbaum", "adventskerze_maus", "lebkuchen_flucht", "paketwelpe", "baumglocke_katze", "teddy_waermt", "schiefer_stern", "drache_kerze", "stubenrodeln", "flummi"]),
    ("Hoher Norden", ["hundeschlitten", "eisbaer", "pinguine", "polarlicht", "eisangeln", "robbe", "wal", "eisbrecher", "polarfuchs", "rentierherde", "walross", "elch", "orca", "schneemobil", "huskywelpen", "wolf", "eisberg", "yeti", "leuchtturm", "narwal", "polarstation", "mammut", "eissegeln", "baeuchlings", "eingeschneit_schlafen", "pinguin_haltestelle", "robbe_ball", "pinguin_kette", "scholle_kippt", "baerchen_nachmachen", "heuler_mama", "eisbaer_muetze", "wanderloch", "sonnenangler"]),
    ("Heilige Nacht", ["hirten", "krippe", "krippenspiel", "christmette", "orgel", "stille_nacht", "engelchor", "hirtenfeuer", "ochs_und_esel", "herbergssuche", "schaf_verirrt", "pauker", "krippenbesuch"]),
    ("Heiligabend zu Hause", ["baum_schmuecken", "christkind", "bescherung", "auspacken", "festessen", "lichterbaum", "weihnachtsmann_schlaf", "baumkerzen", "glocke_bescherung", "familie_singt", "papierberg", "geschenke_vertauscht", "lametta", "bausatz_puff", "gedicht_aufsagen", "opa_marschmusik", "familienfoto", "warten_aufs_christkind", "roboter", "puppenhaus", "krippe_dino", "videoanruf", "ausziehtisch", "milch_kekse", "paket_welpe", "heimlich_fuettern"]),
    ("Weihnachtsgrüße", ["weihnacht_bunt", "hohoho", "schneemann"]),
    ("Zwischen den Jahren", ["spaziergang", "raclette", "feuerzangenbowle", "neujahrsbrezel", "wachsgiessen", "brettspiel", "nachtrodeln", "sauna", "geschenk_testen", "christbaum_nadelt", "fondue", "puzzle", "thermalbad", "kinoabend", "reste_essen", "weihnachtsmann_urlaub", "baumabholung", "umtausch", "skiurlaub_stau", "neujahrsschwimmen", "neujahrsjogger", "neujahrsmorgen", "kater_kater", "vorsaetze", "gym_januar", "welcher_tag", "geschirrberg", "konfetti_ueberall", "letzte_sonne", "igel_ist_der_besen"]),
    ("Sternsinger", ["sternsinger", "drei_koenige", "dreikoenigskuchen"]),
    ("Silvesternacht", ["gluecksschwein", "schornsteinfeger", "gluecksbringer", "tischfeuerwerk",
                        "silvesterparty", "sekt", "kirchturm", "rakete", "wunderkerzen", "feuerwerk",
                        "jahreswechsel", "countdown", "feuerwerk_tal", "raketenbatterie", "glueckspilz", "hund_versteckt", "berliner_senf", "konfetti", "silvesterlauf", "rakete_kippt", "mitternachtsglocke", "troete", "polonaise", "knallbonbon", "altes_neues_jahr", "zwoelf_trauben", "drohnenshow", "feuerwerk_all", "fast_geschafft", "butler_tiger", "korken_mond", "fotobox", "walzer", "karaoke", "glueckskeks", "ballonregen", "hund_ohrenschuetzer", "luftschlangen", "sekt_schnee", "netz_ueberlastet", "abreisskalender", "katze_feuerwerk", "wunschballons", "ziffern_tausch", "sektpyramide", "wecker_mitternacht", "glueckskarpfen", "smarthome_licht", "mitternachtskuss", "schneemann_wunderkerze", "feuerwerk_eis", "wunderkerzen_welle", "silvesterschnee", "raketenkiste", "pinguin_silvester", "nordlicht_neujahr", "boeller_faehnchen", "jahreskerze", "ueber_den_zaun", "feuerwerk_see", "zeiger_schieben", "himmelsschrift", "marienkaefer", "partyhuetchen", "neujahrspost", "wunderkerzen_herz", "jahreszeiten_rueckblick", "maus_rakete", "fontaene", "hufeisen", "linsensuppe", "schneeball_mitternacht", "knicklichter", "wolke_im_weg", "kuchen_wunderkerze", "kuckuck_mitternacht", "glueckspfennig", "feuerkorb", "zickzackrakete", "sprung_ins_neue_jahr", "funkenschnee", "katze_luftschlange", "schneemann_zylinder", "wunderkerzenherz", "uhr_vorgestellt", "kleeblatt_jagd", "ohren_zuhalten", "rodeln_feuerwerk", "raketenmond", "schafe_wachbleiben", "glocke_weckt", "funkenfaenger", "luftschlangenschal", "laolapinguine", "drachenfeuerwerk", "konfettischuettler", "hasensprung_feuerwerk", "verschlafener_waechter", "waldtiere_feuerwerk", "luftschlangenseil", "pendelkatze", "kinderturm", "guten_rutsch", "leuchtball", "moehrenrakete", "funkentreppe", "tunnel_neujahr", "iglu_knall", "mitternachtsfrieden", "ballonpinguin", "zauberwurf", "zylinderzauber", "funkenblumen", "himmelsmaler", "korkenschub", "neugieriger_mond", "pinguinraketen", "knall_lawine", "raketenslalom", "zeigerfahrt", "huskyspurt", "turm_huepft", "knallerbse", "lichtgruss", "mondtroete", "schildkroete_spaet", "stinktierfeuerwerk", "maulwurfbrille", "wuerfelkaefer", "kaleidoskop", "riesenhut", "zahnklavier", "tablettpinguin", "drachenobst", "tanzschuhe", "wegweiser", "vampirpunsch", "ufokuh", "hoehenangst", "kleine_stimme", "tuecherzauber", "schnarchballon", "gluckstausch", "hinterm_mond", "blitzwolke", "schichtwechsel", "computermaus", "tapetenwechsel", "leuchtboden", "kuchenberg", "wachskater", "das_dreieck", "farblichtbaer", "feuerwerk_im_auge", "eine_geht_nach_unten", "zwei_monde_am_fenster", "baer_wacht_auf", "blasenfeuerwerk", "sparschwein", "funkenglas", "schwarzweiss", "kettenreaktion", "himmelsvorhang", "wahrsagekugel", "aufziehmaus", "hochrad", "stuhltanz", "partyeinhorn", "schnickschnack", "trapezmaus", "tickkrokodil", "aus_dem_haeuschen", "huetchen_eis", "kalenderflieger", "schreibmaschine", "sternenschirm", "punktpunktkomma", "nullen_schauen", "null_per_schnecke", "drei_kekse_bis_null", "eins_wird_null", "torte_zaehlt_mit", "ruessel_zaehlt_herunter", "schneegesicht_zaehlt_herunter"]),
    ("Tauwetter", ["tauwetter", "schneemann_frost", "schneegloeckchen", "schneemann_kuehlschrank"]),
    ("Am Himmel", ["sternenputzer", "himmelsbaeckerei", "raumstation", "flockenfabrik", "wunschflieger", "engel_schneeball", "stern_verloren", "mondschaukel", "sterne_aufhaengen", "engel_backen", "sterne_putzen", "schneeflocke_einzeln", "wolkenbus", "nachtzug", "sternputzer", "engel_wecker", "engel_feierabend", "komet_stall", "schlittenstau", "wolkentrampolin", "sternjongleur", "sternangler", "kissenschlacht", "fiebermond", "tag_gegen_nacht"]),
    ("Märchen", ["sterntaler", "zinnsoldaten", "frau_holle", "eispalast"]),
    ("Im Winterwald", ["tierbaum", "nuss_schmuck", "schnee_wandert_weiter"]),
    ("Breisgau", ["muensterturm", "baechle", "rebschnitt", "badnerlied"]),
    ("Elztal", ["kastelburg", "kandelhexe", "orgelbauer", "edelsteinschleifer", "elztalbahn", "elz_enten"]),
    ("Silvesterabend", ["tischbombe"]),
    ("Neujahr", ["neujahrskonzert"]),
    ("Im hohen Norden", ["hundegespann", "eisbaer_feuerwerk", "flaschenpost", "rutschkette", "schneewehe_welpe", "pinguinkegeln", "flockenfang_husky", "huskytauziehen", "knaeuelsprung", "nordlichtwelpe", "walfontaene", "iglu_ohne_tuer", "robbenaufzug", "pinguin_fliegt", "nordlichtrutsche", "ohren_im_schnee", "sternball", "eiswippe", "pirouettenbohrer", "schollenklavier", "kuehlschrankparty", "sonnenschnur", "schwarmfisch", "igluofen", "kajakrolle", "haubentaucher"]),
    ("Auf dem Bauernhof", ["schwein_schnee", "pferdedecke", "vogelscheuche", "holzhacken", "krippe_schaf", "schafpulli", "regenbogenrutsche", "huehnerfuchs", "eiswuerfelhenne", "blindekuh"]),
    ("In den Bergen", ["bergecho", "berg_niest", "riesenspur", "zauberfass", "laufgondel", "loewennetz", "haare_zu_berge", "vier_berge_ein_dino"]),
    ("Im Schnee", ["pudel_luki", "plattkater"]),
    ("Weihnachtstage", ["verdauungsspaziergang", "katze_schleife", "bratenduft", "teddy_adoptiert", "opa_eisenbahn", "strickpullis", "geschenk_im_geschenk"]),
    ("Winterhimmel", ["gaensepfeil"]),
    ("Im Winter", ["zitronengesicht", "paarlauf", "frueher_vogel", "stille_wasser", "loch_im_eimer", "blaues_vom_himmel", "schneetoepfer", "jahreskurbel", "hamsterbacken", "sonnenblume", "aus_allen_wolken", "regenbogenschal", "holzweg", "eiskugelmann", "gassi_gehen", "scheibenwischer", "pinguinladung", "kippberg", "zeltschatten", "moehrensteg", "kleiner_planet", "schielkater", "schreck_im_fernglas", "zwei_winde", "zug_kommt_zurueck", "zweite_sonne"]),
    ("Im Eis", ["fischpendel", "quietscheente", "eisbaerfell", "fragehaken", "hosensegel", "viererbob", "mond_am_haken", "weiss_auf_weiss"]),
    ("Winterwetter", ["schneemann_als_wolke", "schornstein_wird_haustuer", "schnecke_nimmt_sie_mit", "schirm_wird_schlitten", "pinguin_vertritt_den_kuckuck", "wolke_bringt_die_piste"]),
]


def ordnen(pool):
    """Vorrat einer Phase in Geschichten-Reihenfolge (jeder Name einmal), Rest am Ende."""
    pool = list(dict.fromkeys(pool))
    geordnet = [n for _, namen in GESCHICHTEN for n in namen if n in pool]
    geordnet = list(dict.fromkeys(geordnet))
    return geordnet + [n for n in pool if n not in geordnet]


def weihnachten_ordnen(pool):
    """Vorrat der Weihnachts-Phase: zuerst die Geschichten, die es nur an Weihnachten gibt.

    Die zwei Feiertage haben nur rund 60 sichtbare Plätze, der Vorrat ist größer. In der gewöhnlichen
    Geschichten-Reihenfolge standen die reinen Weihnachts-Animationen (Bescherung, Christmette,
    Krippenspiel …) hinten und bekamen in der ganzen Saison keinen Platz (09.12.2026). Deshalb:
    jede Geschichte, in der etwas nur im Weihnachts-Vorrat steht, kommt vollständig nach vorn, dann
    der Rest wie gewohnt. Seit es mehr reine Weihnachts-Animationen gibt, als diese Geschichten samt ihren
    übrigen Motiven Plätze finden (16.12.2026), stehen die reinen Weihnachts-Animationen selbst ganz vorn
    (in Geschichten-Reihenfolge), danach die übrigen Motive dieser Geschichten, dann der Rest."""
    geordnet = ordnen(pool)
    advent = set(ALLGEMEIN + ADVENT_EXTRA)
    nur = [n for n in geordnet if n not in advent]
    vorn = nur + [n for _, namen in GESCHICHTEN if any(m in nur for m in namen)
                  for n in namen if n in geordnet]
    vorn = list(dict.fromkeys(vorn))
    return vorn + [n for n in geordnet if n not in vorn]


def silvester_teilen(plaetze):
    """(Vorrat 27.–30.12., Vorrat 31.12.): Der Silvestertag bekommt so viele Motive, wie er freie Plätze hat –
    die letzten der Reihenfolge, also die Silvesternacht –, alles andere läuft an den Tagen davor."""
    alle = [n for n in ordnen(SILVESTER) if n not in ("feuerwerk", "countdown")]     # die haben feste Plätze
    return alle[:-plaetze], alle[-plaetze:]


def mischen(silvester, winter):
    """Silvester- und Wintermotive blockweise im Wechsel (BLOCK), jedes höchstens einmal."""
    gemischt = []
    s, w = BLOCK
    while silvester or winter:
        gemischt += silvester[:s] + winter[:w]
        silvester, winter = silvester[s:], winter[w:]
    return gemischt


def neues_jahr(heute=None):
    """Das Jahr, das an Silvester beginnt (ab Juli das folgende); MATRIX_JAHR setzt es fest."""
    if os.environ.get("MATRIX_JAHR"):
        return int(os.environ["MATRIX_JAHR"])
    heute = heute or datetime.date.today()
    return heute.year + 1 if heute.month >= 7 else heute.year


NEU = neues_jahr()
JAHR = NEU - 1                                                   # Jahr der Adventszeit


def adventssonntage(jahr):
    """1.–4. Advent: der 4. ist der Sonntag am oder vor dem 24.12."""
    heilig = datetime.date(jahr, 12, 24)
    vierter = heilig - datetime.timedelta(days=(heilig.weekday() + 1) % 7)
    return [vierter - datetime.timedelta(weeks=3 - k) for k in range(4)]


def _um(d, h, m, s=0):
    return datetime.datetime(d.year, d.month, d.day, h, m, s, tzinfo=Z)


ADVENTE = [_um(d, 5, 30) for d in adventssonntage(JAHR)]
START = ADVENTE[0] - datetime.timedelta(days=7)                  # eine Woche vor dem 1. Advent
NIKOLAUS = datetime.date(JAHR, 12, 6)
HEILIGABEND = datetime.date(JAHR, 12, 24)
WEIHNACHT_AB = _um(datetime.date(JAHR, 12, 25), 5, 30)
SILVESTER_AB = _um(datetime.date(JAHR, 12, 27), 5, 30)
SILVESTER_TAG = datetime.date(JAHR, 12, 31)
NEUJAHR_AB = f"{JAHR}-12-31 23:59:18"                    # Upload ~42 s (70 KB) → läuft um 0 Uhr
ENDE = _um(datetime.date(NEU, 1, 1), 1, 0)
ENDE_TEXT = f"{NEU}-01-01 01:00"
EXTRA = [f"{JAHR}-12-31T21:30/{NEU}-01-01T01:00"]


def sichtbar(t):
    """Ist die Matrix im Platz (SCHRITT) ab t irgendwann an?"""
    return any(zp.soll_an(t + datetime.timedelta(minutes=m), extra=EXTRA, ende=ENDE_TEXT)
               for m in range(0, MINUTEN, 5))


def fest(t, woche):
    """Fester Platz (Kranz, Kalender, Nikolaus, Heiligabend, Silvester-Abend) oder None."""
    if t.date() == SILVESTER_TAG:                               # zu Mitternacht hin
        if (t.hour, t.minute) == (23, 0):
            return "feuerwerk"
        if t.hour == 23 and t.minute >= 30:                     # die letzte halbe Stunde
            return "countdown"
    hm, tag = (t.hour, t.minute), (t.date() - ADVENTE[woche].date()).days if woche is not None else None
    if woche is None or woche < 0:
        return None
    kranz = f"advent{woche + 1}"
    if t.date() == HEILIGABEND and t.hour >= 17 and t.minute == 30:   # Bescherung, stündlich zur halben
        return "bescherung"                                     # Stunde (Kranz und Kalender: volle)
    if t.date() == NIKOLAUS:                                    # Nikolaus und 2. Advent
        if hm in ((7, 0), (8, 0)) or (t.hour >= 16 and t.minute == 30):
            return "nikolaus"
        if hm in ((6, 30), (7, 30)) or (t.hour >= 16 and t.minute == 0):
            return kranz
    if tag == 0 and (hm in ((6, 30), (7, 30)) or (t.hour >= 16 and t.minute == 0)):
        return kranz                                            # Sonntag
    if tag in (3, 5) and hm == (18, 0):                         # Mittwoch, Freitag
        return kranz
    if hm == (17, 0):
        return "adventskalender"
    return None


def phase_liste(von, bis, pool, woche=None, zaehler=None):
    """Liste der GIF-Namen je Platz (SCHRITT) von `von` bis `bis`."""
    plaetze = []
    t = von
    while t < bis:
        plaetze.append(t)
        t += SCHRITT
    namen = [None] * len(plaetze)
    letzter = None
    for i, t in enumerate(plaetze):
        if not sichtbar(t):
            continue
        name = fest(t, woche)
        if name is None:
            for _ in range(len(pool)):
                kandidat = pool[zaehler[0] % len(pool)]
                zaehler[0] += 1
                if kandidat != letzter:
                    name = kandidat
                    break
        namen[i] = letzter = name
    for i in range(len(namen) - 1, -1, -1):                     # unsichtbar: wie der nächste sichtbare
        if namen[i] is None:
            namen[i] = namen[i + 1] if i + 1 < len(namen) else letzter
    return namen


def plan():
    zaehler = [0]
    phasen = [(START, phase_liste(START, ADVENTE[0], ordnen(ALLGEMEIN), None, zaehler))]
    for w, ab in enumerate(ADVENTE):
        bis = ADVENTE[w + 1] if w + 1 < len(ADVENTE) else WEIHNACHT_AB
        phasen.append((ab, phase_liste(ab, bis, ordnen(ALLGEMEIN + ADVENT_EXTRA), w, zaehler)))
    phasen.append((WEIHNACHT_AB, phase_liste(WEIHNACHT_AB, SILVESTER_AB, weihnachten_ordnen(WEIHNACHTEN), None, [0])))
    # ab dem 27.12.: die Wintermotive in der Reihenfolge, in der sie im Advent als Nächste dran gewesen wären
    advent = ordnen(ALLGEMEIN + ADVENT_EXTRA)
    k = zaehler[0] % len(advent)
    winter = [n for n in advent[k:] + advent[:k] if n in WINTER]
    nacht_ab = _um(SILVESTER_TAG, 5, 30)
    mitternacht = _um(SILVESTER_TAG + datetime.timedelta(days=1), 0, 0)   # dann kommt der Neujahrsgruß
    nacht_plaetze = [nacht_ab + SCHRITT * i for i in range((mitternacht - nacht_ab) // SCHRITT)]
    frei = sum(sichtbar(t) and fest(t, -1) is None for t in nacht_plaetze)
    davor, nacht = silvester_teilen(frei)
    neu = NACHSCHUB.get(JAHR)
    if neu:
        davor, winter = neu["silvester"], neu["winter"]
        alt = [n for n in nacht if n not in neu["nacht"]]
        alt = alt[-max(frei - len(neu["nacht"]), 0):]            # die letzten, also die Silvesternacht
        nacht = [n for paar in itertools.zip_longest(neu["nacht"], alt) for n in paar if n]
    phasen.append((SILVESTER_AB, phase_liste(SILVESTER_AB, nacht_ab, mischen(davor, winter), -1, [0])))
    phasen.append((nacht_ab, phase_liste(nacht_ab, ENDE, nacht, -1, [0])))
    return phasen


def block(phasen):
    zeilen = ["# Wechsellisten, erzeugt mit pi/plan_erzeugen.py (nicht von Hand ändern): alle "
              f"{MINUTEN} Minuten (MATRIX_WECHSEL_MINUTEN)",
              f"# ein Platz je {MINUTEN} Minuten ab Phasenbeginn; Namen ohne _64x16.gif. Phasen: 1 vor Advent,",
              "# 2–5 Adventswochen, 6 Weihnachten, 7 nach Weihnachten, 8 Silvester, 9 Neujahrsgruß.",
              f'MATRIX_GIF_WECHSEL="{WECHSEL}"']
    for i, (ab, liste) in enumerate(phasen, 1):
        name = "MATRIX_GIFS" if i == 1 else f"MATRIX_GIFS_{i}"
        zeilen.append(f'{name}="{" ".join(liste)}"')
        zeilen.append(f'MATRIX_GIFS_START="{ab:%Y-%m-%d %H:%M}"' if i == 1 else f'{name}_AB="{ab:%Y-%m-%d %H:%M}"')
    zeilen.append(f'MATRIX_GIFS_{len(phasen) + 1}="neujahr_{NEU}"')
    zeilen.append(f'MATRIX_GIFS_{len(phasen) + 1}_AB="{NEUJAHR_AB}"')
    zeilen.append(f'MATRIX_ZEITPLAN_EXTRA="{EXTRA[0]}"')
    zeilen.append(f'MATRIX_ENDE="{ENDE_TEXT}"')
    return "\n".join(zeilen) + "\n"


def zeigen(phasen):
    for ab, liste in phasen:
        t, vorher = ab, None
        for name in liste:
            if sichtbar(t) and name != vorher:
                print(f"{t:%a %d.%m. %H:%M}  {name}")
            if sichtbar(t):
                vorher = name
            t += SCHRITT


if __name__ == "__main__":
    phasen = plan()
    if "--zeigen" in sys.argv:
        zeigen(phasen)
        sys.exit(0)
    vorlage = VORLAGE
    with open(vorlage) as f:
        s = f.read()
    s = re.sub(r'^MATRIX_GIF_WECHSEL=.*\n', '', s, flags=re.M)
    s = re.sub(r'^MATRIX_(ZEITPLAN_EXTRA|ENDE)=.*\n', '', s, flags=re.M)
    s = re.sub(r'^MATRIX_GIFS(_\d)?(_AB|_START)?=.*\n', '', s, flags=re.M)
    s = re.sub(r'^# Wechsellisten.*\n(^#.*\n)*', '', s, flags=re.M)
    s = s.rstrip("\n") + "\n" + block(phasen)
    with open(vorlage, "w") as f:
        f.write(s)
    print(f"{sum(len(l) for _, l in phasen)} Plätze in {len(phasen) + 1} Phasen geschrieben (Wechsel alle {MINUTEN} min)")
