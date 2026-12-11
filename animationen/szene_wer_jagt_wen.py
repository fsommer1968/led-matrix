"""Der Kater jagt die Maus, der Hund jagt den Kater, der Eisbär jagt den Hund. Und wer jagt den Eisbären? Die Maus."""
from szene import P, eff, fig, szene

NAME = "szene_wer_jagt_wen"
TITEL = "Wer jagt hier wen?"
MODELL = "Opus 5.5"

bilder = szene("schneefeld", [
    fig("maeuschen", P(2, -6), P(42, 70)),
    fig("kater", P(16, -10, haltung="rennt"), P(56, 72)),
    fig("kater", P(68, 72, haltung="rennt"), P(104, -10)),
    fig("hund", P(80, 74), P(120, -10)),
    fig("hund", P(130, -10), P(166, 74)),
    fig("eisbaer_gross", P(142, -12), P(184, 76)),
    fig("eisbaer_gross", P(192, 76), P(236, -12)),
    fig("maeuschen", P(206, 72, bewegung="huepfen"), P(250, -8))],
    [eff("ausruf", 78, 14, 34, 1), eff("ausruf", 140, 14, 22, 1), eff("ausruf", 206, 16, 38, 1)])
