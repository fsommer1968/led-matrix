"""Zusätzliche Figuren mit vielen Haltungen für die kleinen Szenen (szene.py), zusammengestellt aus den anderen
Animationen. Aufbau wie in figuren.py; alle blicken nach rechts. Gleichnamige ersetzen in den Szenen die aus figuren.py.
"""

FIGUREN = {
    "fuchs": {
        "text": "roter Fuchs", "blick": "r",
        "farben": {"a": (255, 105, 0), "b": (60, 30, 15), "c": (255, 255, 255), "d": (160, 60, 0)},
        "haltungen": {
            "steht": [
                ["............a.a.", "...........aaaa.", "...........abacb", ".aaa.aaaaaaaacc.", "caaaaaaaaaaaa...", "ccaaa.d.a.d.a...", "......d.a.d.a..."],
            ],
            "geht": [
                ["............a.a.", "...........aaaa.", "...........abacb", ".aaa.aaaaaaaacc.", "caaaaaaaaaaaa...", "ccaaa.d.a.d.a...", ".....d..a.d..a.."],
                ["............a.a.", "...........aaaa.", "...........abacb", ".aaa.aaaaaaaacc.", "caaaaaaaaaaaa...", "ccaaa.d.a.d.a...", "......d.a.d.a..."],
            ],
            "lauscht": [
                ["............a.a.", "...........aaaa.", "...........abacb", "...........aacc.", ".aaa.aaaaaaaac..", "caaaaaaaaaaaa...", "ccaaa.d.a.d.a...", "......d.a.d.a..."],
                ["...........a..a.", "...........aaaa.", "...........abacb", "...........aacc.", ".aaa.aaaaaaaac..", "caaaaaaaaaaaa...", "ccaaa.d.a.d.a...", "......d.a.d.a..."],
            ],
            "schleicht": [
                [".cc..............", ".aaa.........a.a.", "..aaa.......aaaa.", "..aaaaaaaaaaabacb", "...aaaaaaaaaacc..", "......d.a.d.a....", "......d.a.d.a...."],
                [".cc..............", ".aaa.........a.a.", "..aaa.......aaaa.", "..aaaaaaaaaaabacb", "...aaaaaaaaaacc..", "......d.a.d.aa...", "......d.a.d......"],
            ],
            "duckt": [
                [".cc..............", ".aaa.............", "..aaa........a.a.", "..aaaaaa....aaaa.", "...aaaaaaaaaabacb", ".....aaaaaaaacc..", "......daa.daa...."],
                ["..cc.............", "..aaa............", "...aaa.......a.a.", "...aaaaa....aaaa.", "...aaaaaaaaaabacb", ".....aaaaaaaacc..", ".....daa..daa...."],
            ],
            "absprung": [
                [".........a.a.", "........aaaa.", "........abacb", ".......aaacc.", ".....aaaa.d..", "...aaaaa.d...", ".aaaaaa......", "caaa.ad......", "cca.a.d......"],
            ],
            "flug": [
                ["...........a.a..", "..........aaaa..", "......aaaaabacb.", "..aaaaaaaaaacc..", "caaa.d.....dd...", "cc..d..........."],
            ],
            "sturz": [
                ["cc...........", "caa..........", ".aaa.........", "..aaaa.......", ".d.aaaa......", "..d.aaaa.a...", ".....aaaaaa..", "......aabaa..", ".......dacc..", "........d.b.."],
            ],
            "kopfueber": [
                ["..cc..", "..aa..", "..aaa.", "d.aaa.", ".daaa.", "..aaa.", "..aaaa", "..aaa.", "..abaa", "..cca.", "..b..."],
            ],
            "strampelt": [
                ["......cc.", "..a...aa.", "..a..aaa.", "d.a..aaa.", ".daaaaa..", "..aaaaa.."],
                ["......cc.", "...d..aa.", "...d.aaa.", "aa.d.aaa.", "..aaaaa..", "..aaaaa.."],
                ["......cc.", "......aa.", ".....aaa.", ".....aaa.", ".daaaaa..", "..aaaaa.."],
            ],
            "sitzt": [
                [".....a.a..", ".....aaaa.", ".....abacb", ".....aacc.", "....aaac..", "...aaaac..", "..aaaaa...", "caaaaa.a.."],
            ],
            "haube": [
                ["....cccc..", "....ccccc.", ".....abacc", ".....aacc.", "....aaac..", "...aaaac..", "..aaaaa...", "caaaaa.a.."],
            ],
            "schuettelt": [
                ["....a.a...", "....aaaa..", "....abacb.", "....aacc..", "....aaac..", "...aaaac..", "..aaaaa...", "caaaaa.a.."],
                ["...a.a....", "..aaaa....", ".bcaba....", "..ccaa....", "..caaa....", "..caaaa...", "...aaaaa..", "..a.aaaaac"],
            ],
            "traurig": [
                ["....aaaaa.", ".....abacb", "....aaacc.", "...aaaac..", "..aaaaa...", "caaaaa.a.."],
            ],
            "trottet": [
                ["............a....", ".....aaaaaaaaaaa.", ".aaaaaaaaaaaabacb", "caaaa.d.a.d.a.cc.", "cca..d..a.d..a..."],
                ["............a....", ".....aaaaaaaaaaa.", ".aaaaaaaaaaaabacb", "caaaa.d.a.d.a.cc.", "cca...d.a.d.a...."],
            ],
        },
    },
    "hase": {
        "text": "weißer Schneehase", "blick": "r",
        "farben": {"a": (50, 50, 60), "b": (255, 255, 255), "c": (0, 0, 0)},
        "haltungen": {
            "steht": [
                ["....a...", "....ba..", "....bb..", "....bbb.", "....bcbb", ".bbbbbb.", "bbbbbbb.", "bbbbbbb."],
            ],
            "geht": [
                ["......a...", "......ba..", "......bbb.", ".bbbbbbcbb", "bbbbbbbbb.", "bb.....bb."],
                ["....abb....", ".......bbb.", ".bbbbbbbcbb", "bbbbbbbbbb.", "b.b.....b.b"],
            ],
            "satz": [
                ["....abb....", ".......bbb.", ".bbbbbbbcbb", "bbbbbbbbbb.", "b.b.....b.b"],
                ["....abb....", ".......bbb.", "..bbbbbbcbb", ".bbbbbbbbb.", "...bb.bb..."],
            ],
            "maennchen": [
                ["..a.a.", "..b.b.", "..b.b.", "..bbb.", "..bcbb", "..bbb.", ".bbbbb", ".bbb..", ".bbb..", "bbbbb."],
                ["..a...", "..b.a.", "..b.b.", "..bbb.", "..bcbb", "..bbb.", ".bbbbb", ".bbb..", ".bbb..", "bbbbb."],
            ],
            "frisst": [
                ["....a.a.", "....b.b.", "....bbb.", "....bcbb", "...bbb..", ".bbbbb..", "bbbbb...", "bbbbb..."],
                ["....a.a.", "....b.b.", "....bbb.", "....bcb.", "...bbbb.", ".bbbbb..", "bbbbb...", "bbbbb..."],
            ],
            "graebt": [
                ["......a...", ".bbb..ba..", "bbbbbbbbb.", "bbbbbbbbcb", "bb..bbbbb.", ".......bb."],
                ["......a...", "..bb..ba..", "bbbbbbbbb.", "bbbbbbbbcb", "bb..bbbbb.", ".....bb..."],
            ],
            "liegt": [
                ["......a...", "......ba..", "......bbb.", "..bbbbbcbb", "bbbbbbbbbb"],
            ],
        },
    },
    "kater": {
        "text": "kleiner roter Kater", "blick": "r",
        "farben": {"a": (255, 105, 0), "b": (0, 0, 0), "c": (235, 225, 205)},
        "haltungen": {
            "steht": [
                ["a.......a.a", "a.......aaa", "a.......aba", ".aaaaaaaaaa", ".aaaaaaaaa.", ".a.a...a.a.", ".a.a...a.a."],
            ],
            "geht": [
                ["a.......a.a", "a.......aaa", "a.......aba", ".aaaaaaaaaa", ".aaaaaaaaa.", ".a.a...a.a.", ".a.a...a.a."],
                ["a.......a.a", "a.......aaa", ".a......aba", ".aaaaaaaaaa", ".aaaaaaaaa.", "..aa...aa..", ".a..a.a..a."],
            ],
            "sitzt": [
                [".....a.a", ".....aaa", ".....aba", "...aaaaa", "..aaaaca", "a.aaaaca", ".aaaaa.a"],
                [".....a.a", ".....aaa", ".....aba", "...aaaaa", "..aaaaca", "..aaaaca", "aaaaaa.a"],
            ],
            "lauert": [
                ["........a.a", ".aa.....aaa", "aaaaaaaaaba", "a.aaaaaaaaa", "..aa....aa."],
                [".aaa....a.a", "aaaa....aaa", "aaaaaaaaaba", "..aaaaaaaaa", "..aa....aa."],
            ],
            "springt": [
                [".........a.a", "........aaaa", "a.aaaaaaabaa", ".aaaaaaaa..a", ".a.........."],
            ],
            "tatze": [
                [".....a.a..", ".....aaa..", ".....aba..", "...aaaaaaa", "..aaaac...", "..aaaac...", "aaaaaa.a.."],
                [".....a.a..", ".....aaa..", ".....aba..", "...aaaaa..", "..aaaaca..", "..aaaacaaa", "aaaaaa...."],
            ],
            "aufgerichtet": [
                ["..a.a..", "..aaa..", "..aba..", "..aaaaa", "..aca..", "..aca..", ".aaaa..", "a.a.a..", "a.a.a.."],
                ["..a.a..", "..aaa..", "..aba..", "..aaa..", "..acaaa", "..aca..", ".aaaa..", "a.a.a..", "a.a.a.."],
            ],
            "buckel": [
                ["a..aaa....", "a.aaaaaa.a", "aaaaaaaaaa", ".aaaaaabaa", ".aa...aa..", ".a.....a..", ".a.....a.."],
            ],
            "rennt": [
                [".........a.a", "aa.......aaa", "..aaaaaaabaa", "...aaaaaaa..", ".aa.......aa"],
                ["........a.a.", "a.......aaa.", ".aaaaaaaaba.", "..aaaaaaa...", "...aa.aa...."],
            ],
        },
    },
    "tiger": {
        "text": "große getigerte Katze", "blick": "r",
        "farben": {"a": (150, 40, 0), "b": (255, 96, 0), "c": (60, 255, 60), "d": (235, 235, 245), "e": (60, 16, 0)},
        "haltungen": {
            "steht": [
                ["a................", "a...........b...b", ".a..........bbbbb", "..bbbbabbabbbcbcb", "..bbbbabbabbbbdbb", "..bbbbabbabb.bbb.", "..bbbbbbbbbb.....", "..bb......bb.....", "..bb......bb.....", "..dd......dd....."],
            ],
            "geht": [
                ["a................", "a...........b...b", ".a..........bbbbb", "..bbbbabbabbbcbcb", "..bbbbabbabbbbdbb", "..bbbbabbabb.bbb.", "..bbbbbbbbbb.....", "..bb......bb.....", "..bb......bb.....", "..dd......dd....."],
                ["a................", "a...........b...b", ".a..........bbbbb", "..bbbbabbabbbcbcb", "..bbbbabbabbbbdbb", "..bbbbabbabb.bbb.", "..bbbbbbbbbb.....", "...bb....bb......", "...bb....bb......", "...dd....dd......"],
            ],
            "buckel": [
                [".....bbbbb.......", "a..bbbabbabb.....", "a.bbbbabbabbb...b", ".abbb......bbbbbb", "..bb.......bbcbcb", "..bb.......bbbdbb", "..bb.......bbbbb.", "..bb.......bb....", "..bb.......bb....", "..bb.......bb....", "..dd.......dd...."],
            ],
            "sitzt": [
                ["b...b...", "bbbbb...", "bcbcb...", "bbdbb...", ".bbbb...", ".ddbbb..", ".ddbbbb.", ".bdbbbbb", ".bdbbbbb", ".ddbbaaa"],
                ["b...b...", "bbbbb...", "bcbcb...", "bbdbb...", ".bbbb...", ".ddbbb..", ".ddbbbb.", ".bdbbbbb", ".bdbbbba", ".ddbbbaa"],
            ],
            "schlaeft": [
                ["...bbbbbbbbb.....", "..bbbbbabbabb....", ".bbbbbbabbabb...b", "abbbbbbabbabbbbbb", "abbbbbbbbbbbbebeb", "aabbbbbbbbbbbbdbb", ".aaaaaadbbbddbbb."],
                ["....bbbbbbb......", "..bbbbbabbabb....", ".bbbbbbabbabb...b", "abbbbbbabbabbbbbb", "abbbbbbbbbbbbebeb", "aabbbbbbbbbbbbdbb", ".aaaaaadbbbddbbb."],
            ],
            "ruht": [
                ["............b...b", "...bbbbbbbbbbbbbb", "..bbbbbabbabbcbcb", ".bbbbbbabbabbbdbb", "abbbbbbabbabbbbb.", "abbbbbbbbbbbbbb..", "aabbbbbbbbbbbdd..", ".aaaaaadbbbbbbdd."],
            ],
        },
    },
    "maeuschen": {
        "text": "kleine graue Maus", "blick": "r",
        "farben": {"a": (255, 110, 150), "b": (150, 150, 165), "c": (10, 10, 20), "d": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["..aa....", "..bbbb..", "..bbbcba", ".bbbbb..", ".bbbbad.", "abbbbb.."],
            ],
            "geht": [
                ["..aa....", "..bbbb..", "..bbbcba", ".bbbbb..", ".bbbbad.", "abbbbb.."],
                ["..aa....", "..bbbb..", "..bbbcba", ".bbbbad.", ".bbbbb..", "abbbbb.."],
            ],
            "sitzt": [
                ["..aa....", "..bbbb..", "..bbbcba", ".bbbbb..", ".bbbbad.", "abbbbb.."],
                ["..aa....", "..bbbb..", "..bbbcba", ".bbbbad.", ".bbbbb..", "abbbbb.."],
            ],
            "schreck": [
                ["a...a", "bbbbb", "bcbcb", ".bab.", ".bdb.", "bbbbb"],
            ],
        },
    },
    "husky": {
        "text": "grauer Huskywelpe", "blick": "r",
        "farben": {"a": (84, 90, 118), "b": (134, 141, 172), "c": (235, 240, 255), "d": (0, 200, 255), "e": (72, 84, 124)},
        "haltungen": {
            "steht": [
                [".....a.a", ".....bbb", "cb...cdc", ".bbbbccc", ".bbbbc..", ".c...c.."],
            ],
            "geht": [
                [".....a.a", ".....bbb", "cb...cdc", "..bbbccc", ".bbbbc..", "c.....c."],
                [".....a.a", "c....bbb", ".b...cdc", ".bbbbccc", ".bbbbc..", "..c.c..."],
            ],
            "sitzt": [
                [".....a.a", ".....bbb", ".....cdc", "...bbccc", "..bbbcc.", "cbbbbcc."],
                [".....a.a", ".....bbb", ".....cdc", "...bbccc", "c.bbbcc.", ".bbbbcc."],
            ],
            "spielt": [
                ["c.......", "ee......", ".ee..e.e", ".eee.eee", ".ceeecdc", ".c..cccc"],
                [".....a.a", ".....bbb", "cb...cdc", ".bbbbccc", ".bbbbc..", ".c...c.."],
            ],
            "ruecken": [
                [".c..c...", "..c..c..", ".cccccbb", "cbbbbbdc", ".bbbbbbc"],
                ["..c..c..", "..c..c..", ".cccccbb", "cbbbbbdc", ".bbbbbbc"],
            ],
        },
    },
    "husky_dunkel": {
        "text": "dunkler Huskywelpe", "blick": "r",
        "farben": {"a": (72, 84, 124), "b": (235, 240, 255), "c": (0, 200, 255), "d": (84, 90, 118), "e": (134, 141, 172), "f": (172, 178, 206)},
        "haltungen": {
            "steht": [
                [".....a.a", "b....aaa", "a....bcb", ".aaaabbb", ".aaaab..", ".b...b.."],
            ],
            "geht": [
                [".....a.a", ".....aaa", "ba...bcb", "..aaabbb", ".aaaab..", "b.....b."],
                [".....a.a", "b....aaa", ".a...bcb", ".aaaabbb", ".aaaab..", "..b.b..."],
            ],
            "sitzt": [
                [".....d.d", ".....eee", ".....bcb", "...eebbb", "..eeebb.", "beeeebb."],
                [".....d.d", ".....eee", ".....bcb", "...eebbb", "b.eeebb.", ".eeeebb."],
            ],
            "spielt": [
                ["b.......", "aa......", ".aa..a.a", ".aaa.aaa", ".baaabcb", ".b..bbbb"],
                [".b......", ".a......", ".aa..a.a", ".aaa.aaa", ".baaabcb", ".b..bbbb"],
            ],
            "ruecken": [
                [".b..b...", "..b..b..", ".bbbbbff", "bfffffcb", ".ffffffb"],
                ["..b..b..", "..b..b..", ".bbbbbff", "bfffffcb", ".ffffffb"],
            ],
        },
    },
    "huskyknaeuel": {
        "text": "zwei balgende Welpen", "blick": "r",
        "farben": {"a": (72, 84, 124), "b": (235, 240, 255), "c": (134, 141, 172), "d": (0, 200, 255)},
        "haltungen": {
            "steht": [
                ["..aaa.b", ".aaabc.", "aadbbcc", "aabbccc", "abbbdcc", ".abccc.", "b.ccc.."],
                ["b.aaa..", ".abaaa.", "cbbbdaa", "ccbbbaa", "ccdcbba", ".ccccc.", "..ccc.b"],
                ["..ccc.b", ".cccba.", "ccdbbba", "cccbbaa", "ccbbdaa", ".cbaaa.", "b.aaa.."],
                ["b.ccc..", ".ccccc.", "abbcdcc", "aabbbcc", "aadbbbc", ".aaaba.", "..aaa.b"],
            ],
        },
    },
    "hund": {
        "text": "heller Hund", "blick": "r",
        "farben": {"a": (235, 225, 205), "b": (66, 30, 6), "c": (0, 0, 0), "d": (70, 60, 70)},
        "haltungen": {
            "steht": [
                [".........aa..", "a.......baca.", ".aaaaaaaaaaad", "..aaaaaaaaa..", "..aa....aa...", ".a.a....a.a.."],
            ],
            "geht": [
                [".........aa..", "a.......baca.", ".aaaaaaaaaaad", "..aaaaaaaaa..", "..aa....aa...", ".a.a....a.a.."],
                [".........aa..", "........baca.", "aaaaaaaaaaaad", "..aaaaaaaaa..", "...aa..aa....", "....a..a....."],
            ],
            "sitzt": [
                ["...baaa..", "...baaca.", "...baaaad", "...aaaa..", "..aaaaa..", ".aaaaaa..", ".aaa.aa..", "aaaa.aa.."],
            ],
            "liegt": [
                [".......baaa..", "..aaaaabaaca.", "aaaaaaaaaaaad", ".aaaaaaaaaa..", "..aaaaa..aaa."],
                [".......baaa..", "..aaaaabaaca.", "aaaaaaaaaaaad", ".aaaaaaaaaa..", "..aaaa...aa.."],
            ],
        },
    },
    "welpe": {
        "text": "Hund von vorn", "blick": "r",
        "farben": {"a": (215, 215, 228), "b": (100, 48, 8), "c": (20, 10, 5), "d": (0, 110, 255), "e": (110, 110, 125), "f": (255, 0, 160)},
        "haltungen": {
            "steht": [
                [".aaaaa.", "bacacab", "baacaab", ".aaaaa.", "..ddd..", ".aaaaa.", ".aaaaa.", "aaa.aa."],
            ],
            "sitzt": [
                [".aaaaa.", "bacacab", "baacaab", ".aaaaa.", "..ddd..", ".aaaaa.", ".aaaaa.", "aaa.aa."],
                [".aaaaa.", "baeaeab", "baacaab", ".aaaaa.", "..ddd..", ".aaaaa.", ".aaaaa.", "aaa.aa."],
            ],
            "hechelt": [
                [".aaaaa.", "bacacab", "baacaab", ".aaaaa.", "..ddd..", ".aaaaa.", ".aaaaa.", "aaa.aa."],
                [".aaaaa.", "bacacab", "baacaab", ".aafaa.", "..ddd..", ".aaaaa.", ".aaaaa.", "aaa.aa."],
            ],
        },
    },
    "robbe": {
        "text": "graue Robbe", "blick": "r",
        "farben": {"a": (132, 140, 164), "b": (0, 0, 0), "c": (62, 68, 92)},
        "haltungen": {
            "steht": [
                ["...........aaa..", "...........abac.", "...........aaa..", "....aaaaaaaaa...", "..aaaacaaaaaa...", "caaaaaaaaaaaaa..", "cc.aaaaaaacccc.."],
            ],
            "geht": [
                ["...........aaa..", "....aaaaaaabac..", "..aaaacaaaaaaaa.", "caaaaaaaaaaaaa..", "cc.aaaaaaccaa..."],
                ["......aaaa......", "....aaaaaaa.aaa.", "...aaacaaaaabac.", "..aaaaaaaaaaaa..", ".caaaaaaaaaaaa..", ".cc.aaaaaccaa..."],
            ],
            "liegt": [
                ["...........aaa..", "....aaaaaaabac..", "..aaaacaaaaaaaa.", "caaaaaaaaaaaaa..", "cc.aaaaaaccaa..."],
            ],
            "vorn": [
                [".......aaa......", "......ababa.....", "......aacaa.....", ".....aaaaaaa....", "...aaaaaaaaaaa..", "..aaaaaaaaaaaaa.", "..ccaaaaaaaaacc."],
            ],
        },
    },
    "heuler": {
        "text": "weißer Heuler", "blick": "r",
        "farben": {"a": (255, 250, 235), "b": (0, 0, 0), "c": (150, 160, 190)},
        "haltungen": {
            "steht": [
                [".....aaaaa", ".....ababa", "..aaaaabaa", ".aaaaaaaa.", "caaaacaaa."],
            ],
            "vorn": [
                ["..aaaaa...", "..ababa...", ".aaabaaa..", ".aaaaaaa..", "caaaaaaac."],
            ],
            "ruecken": [
                ["...c......", "c..c.c....", "aaaaaaabaa", "aaaaaababa", ".aaaaaaaa."],
                [".....c....", "...c.c....", "caaaaaabaa", "aaaaaababa", ".aaaaaaaa."],
            ],
        },
    },
    "eisbaer_gross": {
        "text": "Eisbär", "blick": "r",
        "farben": {"a": (255, 250, 232), "b": (0, 0, 0), "c": (45, 45, 58), "d": (205, 185, 140)},
        "haltungen": {
            "steht": [
                ["..aaaaaa...a....", ".aaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", "aaaaaaaaaaaaaaa.", ".aaa.dd.aaa.....", ".aa..dd..aa.....", ".aa..dd..aa....."],
            ],
            "geht": [
                ["..aaaaaa........", ".aaaaaaaaa.a....", "aaaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", ".aaa.dd.aaaaaaa.", ".aa..dd..aa.....", ".aa..dd..aa....."],
                ["..aaaaaa........", ".aaaaaaaaa.a....", "aaaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", ".aaa.dd.aaaaaaa.", ".aa..dd..aa.....", "..aa.dd.aa......"],
                ["..aaaaaa........", ".aaaaaaaaa.a....", "aaaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", ".aaa.dd.aaaaaaa.", ".aa..dd..aa.....", "aa....dd..aa...."],
            ],
            "schnuppert": [
                ["..aaaaaa........", ".aaaaaaaaa......", "aaaaaaaaaaa.a...", "aaaaaaaaaaaaaaa.", ".aaa.dd.aaaaabac", ".aa..dd..aaaaaa.", ".aa..dd..aa....."],
            ],
            "duckt": [
                ["..aaaaaa........", ".aaaaaaaaa.a....", "aaaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", ".aaa.dd.aaaaaaa.", ".aa..dd..aa....."],
            ],
            "liegt": [
                ["..aaaaaa........", ".aaaaaaaaa.a....", "aaaaaaaaaaaaaa..", "aaaaaaaaaaaabaac", ".aaa.dd.aaaaaaa."],
            ],
        },
    },
    "baerchen": {
        "text": "Eisbärenkind", "blick": "r",
        "farben": {"a": (255, 250, 232), "b": (0, 0, 0), "c": (45, 45, 58)},
        "haltungen": {
            "steht": [
                ["....aa..", ".aaaaaa.", "aaaaabac", "aaaaaaaa", ".aa.aa.."],
            ],
            "geht": [
                ["....aa..", ".aaaaaa.", "aaaaabac", "aaaaaaaa", ".aa.aa.."],
                ["....aa..", ".aaaaaa.", "aaaaabac", "aaaaaaaa", "aa...aa."],
            ],
            "sitzt": [
                ["..aa....", ".aaaa...", ".aabac..", "aaaaa.a.", "aaaaaaaa"],
                ["..aa..a.", ".aaaa.a.", ".aabaca.", "aaaaaa..", "aaaaaaa."],
            ],
        },
    },
    "polarfuchs": {
        "text": "Polarfuchs", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (0, 0, 0), "c": (125, 138, 185)},
        "haltungen": {
            "steht": [
                ["...............a.a...", "..............aaaaa..", ".aaa..........aabaab.", "aaaaa..aaaaaaaaaaaa..", "aaaaaaaaaaaaaaaaaa...", "aaaaaaaaaaaaaaaaa....", ".aac..accccccccca....", "......aa.cc..aa.cc...", "......aa.cc..aa.cc..."],
            ],
            "geht": [
                ["...............a.a...", "..............aaaaa..", ".aaa..........aabaab.", "aaaaa..aaaaaaaaaaaa..", "aaaaaaaaaaaaaaaaaa...", "aaaaaaaaaaaaaaaaa....", ".aac..accccccccca....", "......aa.cc..aa.cc...", ".......aacc...aacc..."],
                ["...............a.a...", "..............aaaaa..", ".aaa..........aabaab.", "aaaaa..aaaaaaaaaaaa..", "aaaaaaaaaaaaaaaaaa...", "aaaaaaaaaaaaaaaaa....", ".aac..accccccccca....", "......aa.cc..aa.cc...", ".....aa...cc.aa...cc."],
            ],
            "kauert": [
                [".aa.............a.a..", "aaaa...........aaaaa.", "aaaaa..aaaaa...aabaab", ".aaaaaaaaaaaaaaaaaaa.", "..aaaaaaaaaaaaaaaaa..", "....aacccccccccaaa...", "....aaa.cc....aaa.cc."],
            ],
            "springt": [
                ["................a.a...", "...............aaaaa..", "...........aaaaaabaab.", ".......aaaaaaaaaaaa...", ".aa.aaaaaaaaaaaaaa....", "aaaaaaaaaaaaaaaa.aa...", "aaaaaaaaaaaaa.....aa..", ".aaa.aaaa.............", "....aa.cc.............", "...aa.cc.............."],
                ["........aaaaaa........", ".aa..aaaaaaaaaaa......", "aaaaaaaaaaaaaaaa.a.a..", "aaaaaaaaaaaaaaaaaaaaa.", ".aa.aaaccccc.aaaaabaab", "....aa.cc....aa.aaaa..", "....a..c....aa........"],
            ],
            "sturz": [
                ["..aa................", ".aaaaaaaa...........", ".aaaaaaaaaaa........", "..aaaaaaaaaaaa......", "...aa.aaaaaaaa......", "..aa.cc..aaaaaaa.a..", "...........aaaaaaa..", "............aaaabaa.", ".............aaaaaab", "..............aa.aa.", "...............a..a."],
            ],
            "steckt": [
                [".........aaa..", "aa..aa..aaaaa.", ".a..a...aaaaa.", "..a..a..aaaa..", "..aa.a.aaa....", "..aaaaaaaa....", "..aaaaaaaa....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa....."],
                [".aa.aa.....aa.", "..a..a...aaaaa", "..a..a..aaaaaa", "..aa.aa.aaaaaa", "..aaaaaaaaaa..", "..aaaaaaaa....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa.....", "...aaaaaa....."],
            ],
            "sitzt": [
                ["..a.....a..", "..aa...aa..", "..aaaaaaa..", ".aabaaabaa.", "..aaaaaaa..", "...aabaa...", "..aaaaaaa..", ".aaacacaaaa", ".aaacacaaaa"],
            ],
        },
    },
    "schwan": {
        "text": "Schwan", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (0, 0, 0), "c": (255, 90, 0), "d": (150, 165, 205)},
        "haltungen": {
            "steht": [
                ["........aa.....", "........abcc...", ".......a.......", ".......a.......", "........a......", "..a..aaaaa.....", "..aaaddddaaa...", "..aaaaaaaaa....", "...aaaaaaa.....", ".....c..c......", ".....cc.cc....."],
            ],
            "geht": [
                ["........aa.....", "........abcc...", ".......a.......", ".......a.......", "........a......", "..a..aaaaa.....", "..aaaddddaaa...", "..aaaaaaaaa....", "...aaaaaaa.....", ".....c..cc.....", ".....cc........"],
                ["........aa.....", "........abcc...", ".......a.......", ".......a.......", "........a......", "..a..aaaaa.....", "..aaaddddaaa...", "..aaaaaaaaa....", "...aaaaaaa.....", "....cc..c......", "........cc....."],
            ],
            "fliegt": [
                ["....d..........", "...da..........", "...aa......aa..", "...aaa.....abcc", "....aa....a....", "..a.aaa..a.....", "..aaaaaaaa.....", "..aaaaaaaaa....", "...aaaaaaa....."],
                ["...........aa..", "...........abcc", "..........a....", "..a..aaaaa.....", "..aaaaaaaaa....", "..aaaadaaaa....", "...aaadaaa.....", "...aaad........", "....ad........."],
            ],
            "rutscht": [
                ["..d............", ".da....aa......", ".aa....abcc....", ".aaa..a........", "..aa..a........", "..aaaaa........", "..aaaaaaaa.....", "..aaaaaaaaa....", "...aaaaaaa.....", "......c..c.....", ".......cc.cc..."],
                [".......aa......", ".......abcc....", "......a........", "dd....a........", ".daa.aa........", "..aaaaaaaa.....", "..aaaaaaaaa....", "...aaaaaaa.....", ".......c..c....", "........cc.cc.."],
            ],
            "sitzt": [
                ["......aa.......", "......abcc.....", "......a......cc", ".d....a......cc", ".dd..aa.....c..", "..daaaaaaa.c.cc", "..aaaaaaaaaaccc", "..aaaaaaaaaa...", "...aaaaaaa....."],
                [".....aa........", ".....abcc......", "......a......cc", ".d....a......cc", ".dd..aa.....c..", "..daaaaaaa.c.cc", "..aaaaaaaaaaccc", "..aaaaaaaaaa...", "...aaaaaaa....."],
            ],
            "flattert": [
                ["........aa.....", "........abcc...", ".......a.......", ".......a.......", "........a......", "..a..aaaaa.....", "..aaaddddaaa...", "..aaaaaaaaa....", "...aaaaaaa.....", ".....c..c......", ".....cc.cc....."],
                ["....d...aa.....", "...da...abcc...", "...aa..a.......", "...aaa.a.......", "....aa..a......", "..a.aaaaaa.....", "..aaaaaaaaaa...", "..aaaaaaaaa....", "...aaaaaaa.....", ".....c..c......", ".....cc.cc....."],
            ],
        },
    },
    "knirps_rot": {
        "text": "Kind mit Gesicht, rote Mütze", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 0, 0), "c": (214, 173, 143), "d": (50, 25, 10), "e": (0, 90, 255), "f": (255, 200, 0), "g": (41, 27, 15)},
        "haltungen": {
            "steht": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc...", "...cccc...", "...eeee...", "...eeeef..", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "ausholen": [
                ["....aa....", "aa.bbbb...", "f..bbbb...", ".e.ccdc...", "..ecccc...", "...eeee...", "...eeeef..", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "wurf": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc.f.", "...cccce..", "...eeeee..", "..feeee...", "...eeee...", "...gggg...", "..g...g..."],
            ],
            "duckt": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc...", "..eeeeef..", "..gggggg.."],
            ],
            "getroffen": [
                ["...aa.....", "..bbbb....", "..bbbb.a..", "..ccaaa...", ".fccaa..f.", "..eeeeee..", "...eeee...", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "jubelt": [
                ["....aa....", ".f.bbbb.f.", ".e.bbbb.e.", "..eccdce..", "...cccc...", "...eeee...", "...eeee...", "...eeee...", "...gggg...", "...g..g..."],
            ],
        },
    },
    "knirps_pink": {
        "text": "Kind mit Gesicht, pinke Mütze", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 0, 160), "c": (214, 173, 143), "d": (50, 25, 10), "e": (0, 190, 70), "f": (255, 120, 0), "g": (41, 27, 15)},
        "haltungen": {
            "steht": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc...", "...cccc...", "...eeee...", "...eeeef..", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "ausholen": [
                ["....aa....", "aa.bbbb...", "f..bbbb...", ".e.ccdc...", "..ecccc...", "...eeee...", "...eeeef..", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "wurf": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc.f.", "...cccce..", "...eeeee..", "..feeee...", "...eeee...", "...gggg...", "..g...g..."],
            ],
            "duckt": [
                ["....aa....", "...bbbb...", "...bbbb...", "...ccdc...", "..eeeeef..", "..gggggg.."],
            ],
            "getroffen": [
                ["...aa.....", "..bbbb....", "..bbbb.a..", "..ccaaa...", ".fccaa..f.", "..eeeeee..", "...eeee...", "...eeee...", "...gggg...", "...g..g..."],
            ],
            "jubelt": [
                ["....aa....", ".f.bbbb.f.", ".e.bbbb.e.", "..eccdce..", "...cccc...", "...eeee...", "...eeee...", "...eeee...", "...gggg...", "...g..g..."],
            ],
        },
    },
    "schneekind": {
        "text": "Kind, das eingeschneit wird", "blick": "r",
        "farben": {"a": (255, 0, 0), "b": (214, 173, 143), "c": (50, 25, 10), "d": (255, 210, 0), "e": (0, 90, 255), "f": (70, 70, 110), "g": (255, 255, 255), "h": (255, 90, 0), "i": (0, 0, 0)},
        "haltungen": {
            "steht": [
                [".aaa..", "aaaaa.", ".bcb..", "bbbb..", ".ddddd", "eeeee.", "eeeee.", ".f.f..", ".f.f.."],
            ],
            "geht": [
                [".aaa..", "aaaaa.", ".bcb..", "bbbb..", ".ddddd", "eeeee.", "eeeee.", ".f.f..", ".f.f.."],
                [".aaa..", "aaaaa.", ".bcb..", "bbbb..", ".dddd.", "eeeeed", "eeeee.", ".f.f..", "f...f."],
            ],
            "schaut": [
                ["..aaa.", ".aaaaa", ".cbb..", "bbbb..", ".dddd.", "eeeee.", "eeeee.", ".f.f..", ".f.f.."],
            ],
            "schreck": [
                ["..aaa..", "daaaaad", "e.cbc.e", "e.bbb.e", ".eddde.", "..eee..", "..eee..", "..f.f..", "..f.f.."],
            ],
            "verschneit": [
                ["..aaa..", ".aaaaa.", ".ggggg.", ".gghgg.", ".ddddd.", "egggdge", "gggiggg", "ggggggg", ".ggggg."],
                ["..aaa..", ".aaaaa.", ".igigg.", ".ghggg.", ".ddddd.", "egggdge", "gggiggg", "ggggggg", ".ggggg."],
            ],
            "verschneit_geht": [
                ["..aaa..", ".aaaaa.", ".ggigi.", ".ggghg.", ".ddddd.", "egggdge", "gggiggg", "ggggggg", ".ggggg."],
                ["..aaa..", ".aaaaa.", ".igigg.", ".ghggg.", "eddddde", "ggggdgg", "gggiggg", ".ggggg.", "..f.f.."],
            ],
        },
    },
    "wichtelmann": {
        "text": "Wichtel mit Bart von vorn", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 0, 0), "c": (214, 173, 143), "d": (0, 0, 0), "e": (0, 170, 0), "f": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["....a....", "....b....", "...bbb...", "..bbbbb..", "..ccccc..", "..cdcdc..", "..eaaae..", ".eeeaeee.", ".eeeeeee.", "..fffff..", "..eeeee..", "..ee.ee..", "..bb.bb.."],
            ],
            "jubelt": [
                ["....a....", "....b....", "...bbb...", "..bbbbb..", "..ccccc..", "..cdcdc..", "..eaaae..", ".eeeaeee.", ".eeeeeee.", "..fffff..", "..eeeee..", "..ee.ee..", "..bb.bb.."],
                ["....a....", "....b....", "...bbb...", "..bbbbb..", "c.ccccc.c", "e.cdcdc.e", ".eeaaaee.", "..eeaee..", "..eeeee..", "..fffff..", "..eeeee..", "..ee.ee..", "..bb.bb.."],
            ],
        },
    },
    "rentier": {
        "text": "Rentier mit rotem Halsband", "blick": "r",
        "farben": {"a": (225, 190, 130), "b": (58, 30, 10), "c": (200, 200, 220), "d": (120, 105, 95), "e": (255, 255, 255), "f": (255, 0, 0), "g": (255, 190, 0)},
        "haltungen": {
            "steht": [
                ["......a.a.a", ".......aaa.", ".......bbb.", ".......bcbd", "e......bb..", "ebbbbbbff..", ".bbbbbbbg..", ".b.b..b.b..", ".b.b..b.b..", ".b.b..b.b.."],
            ],
            "geht": [
                ["......a.a.a", ".......aaa.", ".......bbb.", ".......bcbd", "e......bb..", "ebbbbbbff..", ".bbbbbbbg..", ".b.b..b.b..", ".b.b..b.b..", ".b.b..b.b.."],
                ["......a.a.a", ".......aaa.", ".......bbb.", ".......bcbd", "e......bb..", "ebbbbbbff..", ".bbbbbbbg..", ".b.b..b.b..", ".b.b..b..b.", ".b.b..b...."],
            ],
        },
    },
    "pinguin_blau": {
        "text": "Pinguin mit blauer Mütze", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (0, 60, 255), "c": (45, 65, 150), "d": (10, 10, 40), "e": (255, 150, 0), "f": (255, 110, 0)},
        "haltungen": {
            "steht": [
                ["...a....", "..bbb...", ".bbbbb..", ".aaaaa..", ".ccccc..", ".ccadcee", ".caaac..", "ccaaacc.", ".caaac..", ".ff.ff.."],
            ],
            "ausholen": [
                ["...a....", "..bbb...", ".bbbbb..", ".aaaaa..", ".ccccc..", "cccadcee", "ccaaac..", ".caaacc.", ".caaac..", ".ff.ff.."],
            ],
            "jubelt": [
                ["...a....", "..bbb...", ".bbbbb..", ".aaaaa..", ".ccccc..", ".ccadcee", ".caaac..", "ccaaacc.", ".caaac..", ".ff.ff.."],
                ["...a....", "..bbb...", ".bbbbb..", ".aaaaa..", ".ccccc..", "cccadcee", "ccaaacc.", ".caaac.c", ".caaac..", ".ff.ff.."],
            ],
        },
    },
    "spielzug": {
        "text": "bunte Spielzeuglok", "blick": "r",
        "farben": {"a": (120, 120, 140), "b": (255, 0, 20), "c": (120, 220, 255), "d": (0, 190, 70), "e": (255, 255, 160), "f": (255, 210, 0), "g": (110, 110, 130), "h": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["..........aa...", "bbbbbb....aa...", "bccccb...daad..", "bccccb.dddddddd", "bbbbbbdddddddde", "bbbbbbdddddddd.", "fffffffffffffff", ".ggg.ggg..ggg..", ".ghg.ghg..ghg..", ".ggg.ggg..ggg.."],
            ],
        },
    },
    "gaemse": {
        "text": "Gämse", "blick": "r",
        "farben": {"a": (0, 0, 0), "b": (58, 24, 4), "c": (232, 222, 190), "d": (20, 8, 2), "e": (33, 11, 0)},
        "haltungen": {
            "steht": [
                ["........a.a..", ".........a.a.", ".........a.a.", "........bcdc.", "........bccdd", ".bbbbbbbbbc..", "cbbbbbbbbbb..", ".bbbbbbbbb...", ".b.e...e.b...", ".b.e...e.b...", ".b.e...e.b..."],
            ],
            "lauscht": [
                ["........a.a..", ".........a.a.", ".........a.a.", ".......bbcdc.", "........bccdd", ".bbbbbbbbbc..", "cbbbbbbbbbb..", ".bbbbbbbbb...", ".b.e...e.b...", ".b.e...e.b...", ".b.e...e.b..."],
            ],
            "frisst": [
                ["..........a.a..", ".bbbbbbbbbba.a.", "cbbbbbbbbbbcdc.", ".bbbbbbbbb.ccdd", ".b.e...e.b.....", ".b.e...e.b.....", ".b.e...e.b....."],
            ],
            "duckt": [
                ["........a.a..", ".........a.a.", ".........a.a.", "........bcdc.", "........bccdd", ".bbbbbbbbbc..", "cbbbbbbbbbb..", ".bbbbbbbbb...", "bb.e...e.bb..", ".b.e...e.b..."],
            ],
            "springt": [
                [".........a.a...", "..........a.a..", "..........a.a..", ".....bbbbbcdc..", ".bbbbbbbbbbccdd", "cbbbbbbbbbbc...", ".bbbbb..e.bb...", ".b.e.......bb..", "b.e............", "b.e............"],
                [".........a.a....", "..........a.a...", "..........a.a...", ".........bcdc...", "..bbbbbbbbbccdd.", ".cbbbbbbbbbbc...", ".bbbbbbbbbbbb...", ".b.e......e.bb..", "b.e........e..bb"],
                [".........a.a...", "..........a.a..", "..........a.a..", ".bbbb....bcdc..", "cbbbbbbbbbbccdd", ".bbbbbbbbbbbc..", "bb.e..bbbbbb...", "........e.b....", ".........e.b...", ".........e.b..."],
            ],
        },
    },
    "otter": {
        "text": "Fischotter", "blick": "r",
        "farben": {"a": (74, 40, 11), "b": (0, 0, 0), "c": (235, 205, 160), "d": (30, 12, 2)},
        "haltungen": {
            "steht": [
                ["............aaa..", "...........aabaa.", "...aaaaaaaaaacccb", "ddaaaaaaaaaccc...", "d..ccccccccc.....", "...d.d....d.d...."],
            ],
            "geht": [
                ["............aaa..", "...........aabaa.", "...aaaaaaaaaacccb", "ddaaaaaaaaaccc...", "d..ccccccccc.....", "...d.d....d.d...."],
                ["......aaaaa......", "....aaaaaaaaaaa..", "...aaaaaaaaaabaa.", "..aaacccccaaacccb", ".daac.....cacc...", "dd.dd.....dd....."],
            ],
            "rutscht": [
                ["............aaa..", "...........aabaa.", "....aaaaaaaaacccb", "ddaaaaaaaaaaacc..", "..daaaaaaaaccc...", "...d.cccccccd...."],
                ["............aaa..", "...........aabaa.", "d...aaaaaaaaacccb", ".daaaaaaaaaaacc..", "..daaaaaaaaccc...", "...d.cccccccd...."],
            ],
            "vorn": [
                [".a.....a.", "aaaaaaaaa", "aabaaabaa", "aaacbcaaa", ".accccca.", "..ccccc.."],
                [".a.....a.", "aaaaaaaaa", "aaaaaaaaa", "aaacbcaaa", ".accccca.", "..ccccc.."],
            ],
        },
    },
    "eisvogel": {
        "text": "Eisvogel", "blick": "r",
        "farben": {"a": (0, 200, 255), "b": (0, 0, 0), "c": (240, 240, 255), "d": (255, 90, 0), "e": (140, 140, 160), "f": (0, 70, 235), "g": (255, 30, 0)},
        "haltungen": {
            "steht": [
                ["..aaa....", ".aaaba...", ".acddeeee", ".faddc...", "ffaddd...", "fffdd....", "f..g....."],
            ],
            "nickt": [
                ["..aaa....", ".aaaba...", ".acddeeee", "ffadddc..", "fffdd....", "f..g....."],
                ["..aaa....", ".aaaba...", ".acdde...", ".faddcee.", "ffaddd..e", "fffdd....", "f..g....."],
            ],
            "fliegt": [
                [".......aaa...", "faaaaaaaaba..", ".dfffdcddeeee", "..fff........", "...ff........"],
                [".......aaa..", "faaaaaaaaba.", ".dfffdcdde..", "..fff.....e.", "...ff......e"],
            ],
        },
    },
    "schimmel": {
        "text": "weißes Pferd mit rotem Sattel", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (120, 125, 150), "c": (60, 60, 75), "d": (255, 0, 0), "e": (200, 110, 0), "f": (255, 210, 0)},
        "haltungen": {
            "steht": [
                [".........a...", "........baaa.", ".......baacaa", ".......baa.aa", "baadddaaa....", "baaeeeaaa....", ".aaaaaaaa....", "..a....a.....", ".a.b..b.a....", "a...bb...a..."],
            ],
            "geht": [
                [".........a...", "........baaa.", ".......baacaa", ".......baa.aa", "baadddaaa....", "baaeeeaaa....", ".aaaaaaaa....", "..a....a.....", ".a.b..b.a....", "a...bb...a..."],
                [".........a...", "........baaa.", ".......baacaa", ".......baa.aa", "baadddaaa....", "baafffaaa....", ".aaaaaaaa....", "..a....a.....", "..a....ab....", "..b....a....."],
                [".........a...", "........baaa.", ".......baacaa", ".......baa.aa", "baadddaaa....", "baaeeeaaa....", ".aaaaaaaa....", "..a....a.....", ".b.a..a.b....", "b...aa...b..."],
                [".........a...", "........baaa.", ".......baacaa", ".......baa.aa", "baadddaaa....", "baafffaaa....", ".aaaaaaaa....", "..a....a.....", "..a....aa....", "..a....b....."],
            ],
        },
    },
    "pferd": {
        "text": "braunes Pferd", "blick": "r",
        "farben": {"a": (155, 46, 0), "b": (255, 255, 255), "c": (60, 14, 0), "d": (20, 8, 0), "e": (96, 26, 0)},
        "haltungen": {
            "steht": [
                ["..........aaa", "b........cadb", "a........caab", ".aaaaaaaaabb.", ".aaaaaaaaab..", ".aaaaaaaaa...", ".a.e...e.a...", ".b.e...e.b..."],
            ],
            "geht": [
                ["..........aaa", "b........cadb", "a........caab", ".aaaaaaaaabb.", ".aaaaaaaaab..", ".aaaaaaaaa...", ".a.e...e.a...", ".b.e...e.b..."],
                ["..........aaa", "b........cadb", "a........caab", ".aaaaaaaaabb.", ".aaaaaaaaab..", ".aaaaaaaaa...", ".a.e...e.a...", "b...e.e...b.."],
            ],
            "zieht": [
                ["b...............", "a...............", ".aaaaa..........", ".aaaaaaa........", ".aaaaaaaaa......", ".a.e.aaaaaaca...", ".a.e...aaa.cadb.", ".b.e...e.b..bbbd"],
                ["b...............", "a...............", ".aaaaa..........", ".aaaaaaa........", ".aaaaaaaaa......", ".a.e.aaaaaaca...", ".a..e..aaa.cadb.", "b...e..e.b..bbbd"],
            ],
        },
    },
    "oma": {
        "text": "Oma im Sessel", "blick": "r",
        "farben": {"a": (0, 70, 100), "b": (205, 205, 225), "c": (214, 173, 143), "d": (120, 175, 255), "e": (170, 0, 255), "f": (0, 115, 155), "g": (255, 0, 160)},
        "haltungen": {
            "steht": [
                ["aaaa..........", "aaaabbbb......", "aaabbbbbb.....", "aaabbbcdc.....", "aaaabbccc.....", "aaaaeecc......", "aaaaeeeee.....", "aaaaeeeeeeeccc", "ffffffffff....", "aaaaaaaaaaeee.", "aaaaaaaaaa.ee.", "aaaaaaaaaa.ee.", "aaaaaaaaaa.ggg"],
            ],
        },
    },
    "mama": {
        "text": "Mutter, grünes Kleid", "blick": "r",
        "farben": {"a": (140, 40, 0), "b": (214, 173, 143), "c": (50, 25, 10), "d": (0, 170, 50), "e": (90, 90, 100)},
        "haltungen": {
            "steht": [
                [".aaa.", "aaaaa", "aabcb", "aabbb", ".ddd.", ".ddd.", ".ddd.", "ddddd", "ddddd"],
            ],
            "geht": [
                [".aaa.", "aaaaa", "aabcb", "aabbb", ".ddd.", ".ddd.", ".ddd.", "ddddd", "ddddd", ".e.e.", ".e.e."],
                [".aaa.", "aaaaa", "aabcb", "aabbb", ".ddd.", ".ddd.", ".ddd.", "ddddd", "ddddd", "..e..", "..e.."],
            ],
        },
    },
    "skifahrer": {
        "text": "Skifahrer, gelb", "blick": "r",
        "farben": {"a": (255, 210, 0), "b": (214, 173, 143), "c": (50, 25, 10), "d": (0, 220, 70), "e": (235, 235, 245), "f": (0, 60, 255), "g": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["..aaa..", "..bbc..", "..ddd..", ".eddd..", "e.fff..", ".gggggg"],
            ],
            "tief": [
                ["..aaa.", "..bbc.", ".ddde.", ".ffffe", "gggggg"],
            ],
        },
    },
    "skifahrerin": {
        "text": "Skifahrerin, pink", "blick": "r",
        "farben": {"a": (0, 255, 170), "b": (214, 173, 143), "c": (50, 25, 10), "d": (255, 0, 160), "e": (235, 235, 245), "f": (170, 0, 255), "g": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["..aaa..", "..bbc..", "..ddd..", ".eddd..", "e.fff..", ".gggggg"],
            ],
            "tief": [
                ["..aaa.", "..bbc.", ".ddde.", ".ffffe", "gggggg"],
            ],
        },
    },
    "wanderer": {
        "text": "Wanderer mit Stock", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 210, 0), "c": (214, 173, 143), "d": (60, 30, 15), "e": (0, 60, 255), "f": (255, 0, 0), "g": (150, 155, 175), "h": (0, 130, 50)},
        "haltungen": {
            "steht": [
                ["..a...", ".bbb..", ".ccd..", "efff..", "efffag", "efff.g", ".hhh.g", ".h.h.g", ".h.h.g"],
            ],
            "geht": [
                ["..a...", ".bbb..", ".ccd..", "efff..", "efffag", "efff.g", ".hhh.g", ".h.h.g", ".h.h.g"],
                ["..a...", ".bbb..", ".ccd..", "efff..", "efffag", "efff.g", ".hhh.g", "..hh.g", "..h..g"],
            ],
            "beugt": [
                ["....a..", "...bbb.", "...ccd.", ".efff..", ".efffag", "efff..g", ".hhh..g", ".h..h.g", "h...h.g"],
                ["....a..", "...bbb.", "...ccd.", ".efff..", ".efffag", "efff..g", ".hhh..g", "..hh..g", "..h...g"],
            ],
            "schaut": [
                ["..a...", ".bbba.", ".ccdf.", "efff..", "efff.g", "efff.g", ".hhh.g", ".h.h.g", ".h.h.g"],
            ],
            "jubelt": [
                ["a..a..a", ".fbbbf.", "..ccd..", ".efff..", ".efff..", ".efff..", "..hhh..", "..h.h..", "..h.h.."],
                ["...a...", "a.bbb.a", ".fccdf.", ".efff..", ".efff..", ".efff..", "..hhh..", "..h.h..", "..h.h.."],
            ],
        },
    },
    "nachtwaechter": {
        "text": "Nachtwächter mit Hellebarde", "blick": "r",
        "farben": {"a": (200, 200, 215), "b": (150, 130, 90), "c": (0, 40, 170), "d": (214, 173, 143), "e": (50, 25, 10), "f": (0, 60, 255), "g": (150, 150, 175)},
        "haltungen": {
            "steht": [
                [".a.......", "aaa......", "aa.......", ".b.ccc...", ".bccccc..", ".b.dde...", ".b.ddd...", ".dccccc..", ".bffffffd", ".bfffff..", ".bfffff..", ".b.g.g...", ".b.g.g..."],
            ],
            "geht": [
                [".a.......", "aaa......", "aa.......", ".b.ccc...", ".bccccc..", ".b.dde...", ".b.ddd...", ".dccccc..", ".bffffffd", ".bfffff..", ".bfffff..", ".b.g.g...", ".b.g.g..."],
                [".a.......", "aaa......", "aa.......", ".b.ccc...", ".bccccc..", ".b.dde...", ".b.ddd...", ".dccccc..", ".bffffffd", ".bfffff..", ".bfffff..", ".b.ggg...", ".b..g...."],
            ],
        },
    },
    "laeufer": {
        "text": "Läufer", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 210, 0), "c": (255, 255, 210), "d": (214, 173, 143), "e": (50, 25, 10), "f": (255, 0, 0), "g": (60, 60, 105), "h": (220, 220, 235)},
        "haltungen": {
            "steht": [
                ["..a..", ".bbb.", ".bbbc", ".dde.", "bfff.", ".fffb", ".fff.", ".ggg.", ".gggg", ".hh.."],
            ],
            "geht": [
                ["..a..", ".bbb.", ".bbbc", ".dde.", "bfff.", ".fffb", ".fff.", ".ggg.", ".gggg", ".hh.."],
                ["...a...", "..bbb..", "..bbbc.", "..dde..", "..fffb.", ".bfff..", "..fff..", "..ggg..", ".gg.gg.", "hh...hh"],
            ],
            "jubelt": [
                ["...a...", "..bbb..", "b.bcb.b", ".fedef.", "..fff..", "..fff..", "..fff..", "..ggg..", "..g.g..", "..h.h.."],
                ["b..a..b", "f.bbb.f", ".fbcbf.", "..ede..", "..fff..", "..fff..", "..fff..", "..ggg..", "..g.g..", ".hh.hh."],
            ],
        },
    },
    "laeuferin": {
        "text": "Läuferin", "blick": "r",
        "farben": {"a": (255, 255, 255), "b": (255, 0, 160), "c": (255, 255, 210), "d": (214, 173, 143), "e": (50, 25, 10), "f": (0, 200, 255), "g": (60, 60, 105), "h": (220, 220, 235)},
        "haltungen": {
            "steht": [
                ["..a..", ".bbb.", ".bbbc", ".dde.", "bfff.", ".fffb", ".fff.", ".ggg.", ".gggg", ".hh.."],
            ],
            "geht": [
                ["...a...", "..bbb..", "..bbbc.", "..dde..", "..fffb.", ".bfff..", "..fff..", "..ggg..", ".gg.gg.", "hh...hh"],
                ["..a..", ".bbb.", ".bbbc", ".dde.", "bfff.", ".fffb", ".fff.", ".ggg.", ".gggg", ".hh.."],
            ],
            "jubelt": [
                ["...a...", "..bbb..", "b.bcb.b", ".fedef.", "..fff..", "..fff..", "..fff..", "..ggg..", "..g.g..", "..h.h.."],
                ["b..a..b", "f.bbb.f", ".fbcbf.", "..ede..", "..fff..", "..fff..", "..fff..", "..ggg..", "..g.g..", ".hh.hh."],
            ],
        },
    },
    "spatz": {
        "text": "Spatz", "blick": "r",
        "farben": {"a": (120, 125, 140), "b": (75, 30, 4), "c": (235, 235, 245), "d": (0, 0, 0), "e": (230, 150, 0), "f": (66, 38, 9), "g": (26, 10, 0), "h": (170, 162, 148), "i": (120, 60, 20)},
        "haltungen": {
            "steht": [
                [".....aaaa.", "....bccdce", "....bcccd.", "f..fffccdd", "ff.fggfhdh", ".fffggfhhh", "..ffffhhhh", "....fhhhh.", "......i.i."],
            ],
            "kugel": [
                [".....aaaa..", "...fbccdce.", "..ffbcccdh.", ".fffffcddhh", "fffggfhhhhh", ".ffggfhhhhh", "..fffhhhhh.", "...fhhhhh.."],
            ],
            "fliegt": [
                [".....aaaa.", "....bccdce", "....bcccd.", "f..fffccdd", "ff.fggfhdh", ".fffggfhhh", "..ffffhhhh", "....fhhhh.", ".....i.i.."],
                [".......aaaa.", "f.....bccdce", "ff.fffbcccd.", ".ffffffccdd.", "ggggggfhddh.", ".ggggffhhhh.", "...fffhhhhh."],
            ],
        },
    },
    "jaulhund": {
        "text": "sitzender Hund, der heult", "blick": "r",
        "farben": {"a": (235, 225, 200), "b": (120, 50, 0), "c": (80, 25, 0), "d": (20, 10, 0)},
        "haltungen": {
            "steht": [
                ["..baa..", "..badac", "..aaaaa", "..aaa..", "..aaa..", "aaaaa..", "aaaaa..", "aaaaa.."],
            ],
            "heult": [
                ["......c", ".....aa", "....aa.", "..bad..", "..baa..", "..aaa..", "..aaa..", "..aaa..", "aaaaa..", "aaaaa..", "aaaaa.."],
            ],
        },
    },
}
