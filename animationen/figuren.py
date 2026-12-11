"""Figuren für den Szenen-Baukasten (baukasten.py): die schönsten aus den fertigen Animationen, dazu ein paar neue.

FIGUREN: Name → Beschreibung, Blickrichtung des Bildes ("r"/"l"), Farben, Haltungen (je Haltung ein oder mehrere
Bilder, die sich abwechseln; "." = durchsichtig). Jede Figur hat mindestens die Haltung "steht".
"""

FIGUREN = {
    "fuchs": {
        "text": "roter Fuchs", "blick": "r",
        "farben": {"a": (60, 30, 15), "d": (160, 60, 0), "e": (255, 105, 0), "f": (255, 105, 0), "k": (60, 30, 15), "t": (255, 105, 0), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["............e.e.", "...........ffff.", ".wtt.......fafwk", "wttttffffffffww.", ".ttttffffffff...", ".....d.d..d.d...", ".....d.d..d.d..."],
            ],
            "geht": [
                ["............e.e.", "...........ffff.", "wtt........fafwk", "wttttffffffffww.", ".ttttffffffff...", ".....d.d..d.d...", "....d..d..d..d.."],
                ["............e.e.", "...........ffff.", ".wtt.......fafwk", "wttttffffffffww.", ".ttttffffffff...", ".....d.d..d.d...", ".....d.d..d.d..."],
            ],
            "sitzt": [
                [".....e.e..", ".....ffff.", ".....fafwk", ".....ffww.", "....fffw..", "...ffffw..", "..fffff...", "wttfff.f.."],
            ],
            "schnuppert": [
                ["wtt.........e.e.", "wtttt......ffff.", ".ttttfffffffafw.", "....fffffffffwwk", ".....d.d..d.d...", ".....d.d..d.d..."],
            ],
        },
    },
    "reh": {
        "text": "braunes Reh", "blick": "r",
        "farben": {"a": (60, 30, 15), "d": (33, 18, 7), "e": (66, 39, 14), "f": (66, 39, 14), "k": (60, 30, 15), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["........e.e.", "........fff.", "........fafk", "........ff..", "wffffffff...", "wffffffff...", ".f.d..d.f...", ".f.d..d.f...", ".f.d..d.f..."],
            ],
            "geht": [
                ["........e.e.", "........fff.", "........fafk", "........ff..", "wffffffff...", "wffffffff...", ".f.d..d.f...", ".f.d..d.f...", ".f.d..d.f..."],
                ["........e.e.", "........fff.", "........fafk", "........ff..", "wffffffff...", "wffffffff...", ".f.d..d.f...", "..fd..df....", "..df..fd...."],
            ],
            "frisst": [
                ["wffffffff....", "wffffffff.e..", ".f.d..d.fffe.", ".f.d..d.f.faf", ".f.d..d.f..fk"],
            ],
            "springt": [
                ["...........e.e.", "...........fff.", "w.........ffafk", "wwfffffffff....", ".fffffffffffff.", "f.d........d..f"],
            ],
        },
    },
    "hase": {
        "text": "weißer Schneehase", "blick": "r",
        "farben": {"a": (0, 0, 0), "e": (50, 50, 60), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["....e...", "....we..", "....ww..", "....www.", "....waww", ".wwwwww.", "wwwwwww.", "wwwwwww."],
            ],
            "geht": [
                ["......e...", "......we..", "......www.", ".wwwwwwaww", "wwwwwwwww.", "ww.....ww."],
                ["....eww....", ".......www.", ".wwwwwwwaww", "wwwwwwwwww.", "w.w.....w.w"],
            ],
            "maennchen": [
                ["..e.e.", "..w.w.", "..w.w.", "..www.", "..waww", "..www.", ".wwwww", ".www..", ".www..", "wwwww."],
            ],
            "frisst": [
                ["....e.e.", "....w.w.", "....www.", "....waww", "...www..", ".wwwww..", "wwwww...", "wwwww..."],
                ["....e...", "....we..", "....ww..", "....www.", "....waww", ".wwwwww.", "wwwwwww.", "wwwwwww."],
            ],
        },
    },
    "eichhoernchen": {
        "text": "rotes Eichhörnchen mit buschigem Schwanz", "blick": "r",
        "farben": {"a": (0, 0, 0), "e": (125, 34, 0), "f": (215, 65, 0), "k": (125, 34, 0), "t": (215, 65, 0), "w": (255, 235, 210)},
        "haltungen": {
            "steht": [
                [".ttt........", "ttttt.......", "tttt.....e..", ".ttt....fff.", ".ttt..fffafk", "..ttffffff..", "...ffffwwf..", "...ff...ff.."],
            ],
            "geht": [
                [".ttt.......e..", "ttttt.....fff.", ".ttttttffffafk", "...ttfffffwf..", "....ff....ff..", "...f........f."],
                [".ttt........", "ttttt.......", "tttt.....e..", ".ttt....fff.", ".ttt..fffafk", "..ttffffff..", "...ffffwwf..", "...ff...ff.."],
            ],
        },
    },
    "katze": {
        "text": "graue Katze", "blick": "r",
        "farben": {"a": (0, 0, 0), "c": (215, 215, 230), "d": (130, 130, 155), "k": (255, 0, 160), "t": (130, 130, 155)},
        "haltungen": {
            "steht": [
                [".t......c..c", "t.......cccc", "t.......ccac", "tcccccccccck", ".ccccccccc..", ".cccccccc...", "..c....c....", "..c....c...."],
            ],
            "geht": [
                [".t......c..c", "t.......cccc", "t.......ccac", "tcccccccccck", ".ccccccccc..", ".cccccccc...", ".c.d..c.d...", ".c.d..c.d..."],
                [".t......c..c", "t.......cccc", "t.......ccac", "tcccccccccck", ".ccccccccc..", ".cccccccc...", "..c....c....", "..c....c...."],
            ],
            "sitzt": [
                ["....c..c", "....cccc", "....ccac", "....ccck", "...cccc.", "..ccccc.", ".cccccc.", "tccccccc"],
            ],
            "lauert": [
                ["tt......c..c", "..ccc...cccc", ".cccccccccac", ".cccccccccck", ".cc.....ccc."],
            ],
            "springt": [
                ["t.......c..c", ".t......cccc", ".cccccccccac", "ccccccccccck", "c.......ccc."],
            ],
        },
    },
    "hund": {
        "text": "weiß-brauner Hund", "blick": "r",
        "farben": {"a": (0, 0, 0), "e": (70, 40, 10), "k": (70, 40, 10), "l": (255, 0, 160), "n": (0, 0, 0), "w": (225, 225, 235)},
        "haltungen": {
            "steht": [
                [".......ee..", "w......waww", ".k.....wwwn", ".kkkkwwww..", ".wkkkwwww..", ".w.w..w.w.."],
                [".......ee..", ".w.....waww", ".k.....wwwn", ".kkkkwwww..", ".wkkkwwww..", ".w.w..w.w.."],
            ],
            "geht": [
                ["wk.....ee..", ".kkkkwwwaww", ".wkkkwwwwwn", "w........w."],
                [".......ee..", "w......waww", ".k.....wwwn", ".kkkkwwww..", ".wkkkwwww..", "...ww.w...."],
            ],
            "sitzt": [
                ["....ee..", "....wwaw", "....wwwn", "...kwww.", "..kkkww.", ".kkkkww.", "wkkk.w.."],
            ],
            "bellt": [
                ["w.......ee.", ".k......waw", ".k.....wwwl", ".kkkkwwww..", ".wkkkwwww..", ".w.w..w.w.."],
                [".......ee..", "w......waww", ".k.....wwwn", ".kkkkwwww..", ".wkkkwwww..", ".w.w..w.w.."],
            ],
        },
    },
    "maus": {
        "text": "graue Maus mit rosa Ohren", "blick": "r",
        "farben": {"a": (10, 10, 20), "k": (255, 110, 150), "m": (150, 150, 165), "o": (255, 110, 150), "p": (255, 110, 150), "t": (255, 110, 150)},
        "haltungen": {
            "steht": [
                ["..........mm...", "......mmmmomm..", "t...mmmmmmmmmm.", ".t.mmmmmmmmmamk", "..tmmmmmmmmmmm.", "....pp....pp..."],
            ],
            "geht": [
                ["..........mm...", "......mmmmomm..", "t...mmmmmmmmmm.", ".t.mmmmmmmmmamk", "..tmmmmmmmmmmm.", "....pp....pp..."],
                ["..........mm...", "......mmmmomm..", "....mmmmmmmmmm.", "tt.mmmmmmmmmamk", "..tmmmmmmmmmmm.", ".....pp..pp...."],
            ],
            "sitzt": [
                [".....mm...", "....momm..", "....mmmam.", "...mmmmmmk", "...mmmmpp.", "..mmmmmm..", "t.mmmmmm..", ".tmmmmpp.."],
            ],
        },
    },
    "pinguin": {
        "text": "Pinguin mit roter Mütze", "blick": "r",
        "farben": {"b": (255, 255, 255), "f": (255, 110, 0), "k": (10, 10, 40), "m": (255, 0, 0), "o": (255, 150, 0), "p": (255, 255, 255), "s": (45, 65, 150), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["...p....", "..mmm...", ".mmmmm..", ".bbbbb..", ".sssss..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."],
            ],
            "geht": [
                ["...p....", "..mmm...", ".mmmmm..", ".bbbbb..", ".sssss..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."],
                ["...p....", "..mmm...", ".mmmmm..", ".bbbbb..", ".sssss..", ".sswksoo", ".swwws..", "sswwws..", ".swwwss.", "..ff.ff."],
            ],
            "jubelt": [
                ["...p....", "..mmm...", ".mmmmm..", ".bbbbb..", ".sssss..", "ssswksoo", "sswwwss.", ".swwws.s", ".swwws..", ".ff.ff.."],
                ["...p....", "..mmm...", ".mmmmm..", ".bbbbb..", ".sssss..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."],
            ],
            "rutscht": [
                [".......pmm..", "..ssssssbmm.", "ffssssssskoo", ".fwwwwwwww.."],
            ],
        },
    },
    "rotkehlchen": {
        "text": "Rotkehlchen, kann fliegen", "blick": "r",
        "farben": {"a": (0, 0, 0), "f": (86, 56, 12), "k": (200, 160, 60), "l": (80, 45, 20), "o": (255, 85, 0), "r": (62, 42, 8), "t": (62, 42, 8), "w": (165, 155, 145)},
        "haltungen": {
            "steht": [
                ["...rrrr.", "..rroaok", ".rrrooo.", ".rrrooo.", "ttrrooo.", "..rwww..", "...l.l.."],
            ],
            "geht": [
                ["..ff.....", "..fffrrr.", "ttrrroaok", ".rrroooo.", "..wwooo.."],
                [".....rrr.", "ttfffoaok", ".rrfoooo.", "..wwooo.."],
                [".....rrr.", "ttrrroaok", ".rffoooo.", "..fffoo..", "..ff....."],
            ],
            "fliegt": [
                ["..ff.....", "..fffrrr.", "ttrrroaok", ".rrroooo.", "..wwooo.."],
                [".....rrr.", "ttfffoaok", ".rrfoooo.", "..wwooo.."],
                [".....rrr.", "ttrrroaok", ".rffoooo.", "..fffoo..", "..ff....."],
            ],
        },
    },
    "rentier": {
        "text": "Rentier mit roter Nase", "blick": "l",
        "farben": {"a": (225, 190, 130), "b": (74, 38, 10), "h": (74, 38, 10), "n": (255, 0, 0)},
        "haltungen": {
            "steht": [
                ["a.a.a.......", ".aaa........", "..hh........", "nhhh........", "..hh......b.", "..hbbbbbbbb.", "..bbbbbbbbb.", "...bbbbbbb..", "...b.b..b.b.", "...b.b..b.b."],
            ],
            "geht": [
                ["a.a.a.......", ".aaa........", "..hh........", "nhhh........", "..hh......b.", "..hbbbbbbbb.", "..bbbbbbbbb.", "...bbbbbbb..", "...b.b..b.b.", "...b.b..b.b."],
                ["a.a.a.......", ".aaa........", "..hh........", "nhhh........", "..hh......b.", "..hbbbbbbbb.", "..bbbbbbbbb.", "...bbbbbbb..", "....b....b..", "....b....b.."],
            ],
        },
    },
    "schaf": {
        "text": "weißes Schaf", "blick": "r",
        "farben": {"k": (90, 90, 100), "l": (70, 70, 80), "w": (235, 235, 225)},
        "haltungen": {
            "steht": [
                [".wwww..", "wwwwwkk", "wwwwwk.", ".wwww..", ".l..l.."],
            ],
            "geht": [
                [".wwww..", "wwwwwkk", "wwwwwk.", ".wwww..", ".l..l.."],
                [".wwww..", "wwwwwkk", "wwwwwk.", ".wwww..", "..l.l.."],
            ],
            "frisst": [
                [".wwww..", "wwwww..", "wwwwwk.", ".wwwwkk", ".l..l.."],
            ],
        },
    },
    "eisbaer": {
        "text": "Eisbär", "blick": "r",
        "farben": {"a": (0, 0, 0), "d": (205, 185, 140), "e": (255, 250, 232), "k": (45, 45, 58), "w": (255, 250, 232)},
        "haltungen": {
            "steht": [
                ["..wwwwww...e....", ".wwwwwwwwwwwww..", "wwwwwwwwwwwwawwk", "wwwwwwwwwwwwwww.", ".www.dd.www.....", ".ww..dd..ww.....", ".ww..dd..ww....."],
            ],
            "geht": [
                ["..wwwwww...e....", ".wwwwwwwwwwwww..", "wwwwwwwwwwwwawwk", "wwwwwwwwwwwwwww.", ".www.dd.www.....", ".ww..dd..ww.....", ".ww..dd..ww....."],
                ["..wwwwww........", ".wwwwwwwww......", "wwwwwwwwwww.e...", "wwwwwwwwwwwwwww.", ".www.dd.wwwwwawk", ".ww..dd..wwwwww.", ".ww..dd..ww....."],
            ],
            "liegt": [
                ["..wwwwww...e....", ".wwwwwwwwwwwww..", "wwwwwwwwwwwwawwk", "wwwwwwwwwwwwwww."],
            ],
        },
    },
    "luchs": {
        "text": "Luchs, gelbbraune Wildkatze", "blick": "r",
        "farben": {"a": (0, 0, 0), "b": (235, 235, 225), "d": (125, 90, 35), "e": (205, 150, 65), "f": (205, 150, 65), "k": (220, 90, 100), "p": (110, 65, 15), "s": (150, 150, 175), "t": (150, 150, 175), "w": (235, 235, 225)},
        "haltungen": {
            "steht": [
                ["..........t....t.", "...........e..e..", "...........fffff.", ".ffff......ffafwk", "fffffffffffbbfww.", "sfpffpfffffb.....", ".fffffpffffw.....", ".ff.d...d.ff.....", ".ff.d...d.ff.....", ".ff.d...d.fff...."],
            ],
            "geht": [
                ["..........t....t.", "...........e..e..", ".ffff......fffff.", "fffffffffffffafwk", "sfpffpfffffbbfww.", ".fffffpffffb.....", ".ff.d...d.ff.....", ".ff.d...d.ff.....", ".ff.d...d.fff...."],
                ["..........t....t.", "...........e..e..", ".ffff......fffff.", "fffffffffffffafwk", "sfpffpfffffbbfww.", ".fffffpffffb.....", ".ff.d...d.ff.....", "ff...d.d...ff....", "ff...d.d...fff..."],
            ],
            "sitzt": [
                ["..t....t..", "...e..e...", "...fffff..", "...ffafwk.", "...bbfww..", "..fffbw...", ".fpfffw...", ".ffffff...", "fffpfff...", "sfff.ff..."],
            ],
        },
    },
    "schwein": {
        "text": "rosa Glücksschwein", "blick": "r",
        "farben": {"e": (225, 40, 110), "h": (200, 60, 110), "k": (25, 0, 20), "n": (255, 170, 200), "o": (150, 20, 70), "p": (255, 110, 160), "t": (225, 40, 110)},
        "haltungen": {
            "steht": [
                ["..........e.e..", "...pppppppeepp.", "t.pppppppppkppn", ".tpppppppppppnn", "..ppppppppppnon", "..pppppppppppn.", "..ppppppppppp..", "..pp.pp..pp.pp.", "..hh.hh..hh.hh."],
            ],
            "geht": [
                ["..........e.e..", "...pppppppeepp.", "t.pppppppppkppn", ".tpppppppppppnn", "..ppppppppppnon", "..pppppppppppn.", "..ppppppppppp..", "..pp.pp..pp.pp.", "..hh.hh..hh.hh."],
                ["..........e.e..", "...pppppppeepp.", "t.pppppppppkppn", ".tpppppppppppnn", "..ppppppppppnon", "..pppppppppppn.", "..ppppppppppp..", "...pp.pp.pp....", "...hh.hh.hh...."],
            ],
        },
    },
    "drache": {
        "text": "kleiner grüner Drache", "blick": "r",
        "farben": {"b": (150, 240, 60), "e": (255, 255, 255), "g": (0, 200, 40), "p": (0, 0, 0), "z": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["...z.z..", "...gggg.", "...gepgg", "z..ggggg", "gz.gbg..", ".gggbg..", "..ggbg..", "..ggbg.."],
            ],
            "geht": [
                ["...z.z..", "...gggg.", "...gepgg", "z..ggggg", "gz.gbg..", ".gggbg..", "..ggbg..", "..ggbg.."],
                ["...z.z..", "...gggg.", "...gepgg", "z..ggggg", "gz.gbg..", ".gggbg..", "..ggbg..", "..gg.g.."],
            ],
        },
    },
    "wichtel": {
        "text": "Wichtel mit roter Zipfelmütze", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (150, 0, 20), "g": (0, 170, 0), "h": (214, 173, 143), "r": (255, 0, 0), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."],
            ],
            "geht": [
                ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."],
                ["wrr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", "..b.."],
            ],
            "jubelt": [
                ["w....", ".rr..", ".rrr.", ".hah.", "ggwwg", ".ggg.", ".ggg.", ".b.b."],
                ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."],
            ],
        },
    },
    "kind_rot": {
        "text": "Kind mit roter Mütze und blauer Jacke", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (0, 45, 127), "g": (255, 0, 0), "h": (214, 173, 143), "j": (0, 90, 255), "k": (255, 0, 0), "m": (255, 0, 0)},
        "haltungen": {
            "steht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
            "geht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "...b...", "...k..."],
            ],
            "jubelt": [
                ["..mmm..", "g.mmm.g", "j.hha.j", ".jhhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
            ],
            "winkt": [
                ["..mmm..", "..mmm.g", "..hha.j", "..hhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
        },
    },
    "kind_gelb": {
        "text": "Kind mit gelber Mütze und grüner Jacke", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (0, 90, 30), "g": (255, 210, 0), "h": (214, 173, 143), "j": (0, 180, 60), "k": (255, 210, 0), "m": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
            "geht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "...b...", "...k..."],
            ],
            "jubelt": [
                ["..mmm..", "g.mmm.g", "j.hha.j", ".jhhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
            ],
            "winkt": [
                ["..mmm..", "..mmm.g", "..hha.j", "..hhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
        },
    },
    "kind_pink": {
        "text": "Kind mit pinker Mütze und lila Jacke", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (75, 0, 127), "g": (255, 0, 160), "h": (214, 173, 143), "j": (150, 0, 255), "k": (255, 0, 160), "m": (255, 0, 160)},
        "haltungen": {
            "steht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
            "geht": [
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "...b...", "...k..."],
            ],
            "jubelt": [
                ["..mmm..", "g.mmm.g", "j.hha.j", ".jhhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
            ],
            "winkt": [
                ["..mmm..", "..mmm.g", "..hha.j", "..hhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."],
                ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."],
            ],
        },
    },
    "opa": {
        "text": "Opa mit weißem Haar", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (90, 90, 100), "h": (205, 210, 230), "j": (175, 0, 35), "s": (214, 173, 143), "w": (205, 210, 230)},
        "haltungen": {
            "steht": [
                ["hhh", "hsa", "ssw", "jjj", "jjj", "jjj", "bbb", "b.b", "b.b", "b.b"],
            ],
            "geht": [
                ["hhh", "hsa", "ssw", "jjj", "jjj", "jjj", "bbb", "b.b", "b.b", "b.b"],
                ["hhh", "hsa", "ssw", "jjj", "jjj", "jjj", "bbb", ".b.", ".b.", ".b."],
            ],
        },
    },
    "engel": {
        "text": "Engel mit hellblauen Flügeln, kann fliegen", "blick": "r",
        "farben": {"f": (110, 185, 255), "g": (255, 210, 0), "h": (214, 173, 143), "m": (150, 0, 20), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["..ggg..", "..hhh..", "..hhh..", "ffwwwff", ".fwwwf.", "..www..", "..www.."],
            ],
            "geht": [
                ["..ggg..", "f.hhh.f", "ffhmhff", ".fwwwf.", "..www..", "..www.."],
                ["..ggg..", "..hhh..", "..hhh..", "ffwwwff", ".fwwwf.", "..www.."],
            ],
            "singt": [
                ["..ggg..", "f.hhh.f", "ffhmhff", ".fwwwf.", "..www..", "..www.."],
                ["..ggg..", "..hhh..", "..hhh..", "ffwwwff", ".fwwwf.", "..www.."],
            ],
        },
    },
    "hirte": {
        "text": "Hirte mit Stab", "blick": "r",
        "farben": {"b": (70, 70, 80), "c": (82, 38, 6), "h": (214, 173, 143), "t": (0, 150, 60), "u": (66, 26, 2)},
        "haltungen": {
            "steht": [
                ["cc.ttt.", ".c.hhh.", ".chuuu.", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.uuu.", ".c.bbb."],
            ],
            "zeigt": [
                ["cc.ttt.h", ".c.hhhu.", ".chuuu..", ".c.uuu..", ".c.uuu..", ".c.uuu..", ".c.uuu..", ".c.bbb.."],
            ],
        },
    },
    "zauberer": {
        "text": "Zauberer mit rotem Umhang", "blick": "r",
        "farben": {"Z": (110, 0, 200), "a": (0, 0, 0), "c": (190, 0, 20), "f": (255, 0, 0), "g": (90, 90, 100), "h": (214, 173, 143), "k": (55, 0, 105), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["..ggggg..", "..hhhhh..", "..hahah..", "..hgggh..", "ccZZfZZcc", "ccZZwZZcc", "ccZZwZZcc", "ccZZZZZcc", "cckk.kkcc", "..kk.kk..", "..kk.kk.."],
            ],
        },
    },
    "nikolaus": {
        "text": "Nikolaus mit Bischofsmütze und Stab", "blick": "l",
        "farben": {"a": (50, 25, 10), "f": (214, 173, 143), "g": (255, 150, 0), "r": (255, 0, 0), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                [".g...g...", "g.g.rgr..", "g..rrgrr.", "g..ggggg.", "g..wffaf.", "g..wwwww.", "g.rrwwwrr", "grrrrwrrr", "g.rrrrrrr", "g.rrrrrrr", "g.rrrrrrr", "g.rrrrrrr", "g.wwwwwww"],
            ],
        },
    },
    "weihnachtsmann": {
        "text": "Weihnachtsmann", "blick": "r",
        "farben": {"a": (50, 25, 10), "h": (214, 173, 143), "k": (60, 60, 75), "r": (255, 0, 0), "w": (255, 255, 255), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["...rrw..", "..rrrr..", ".wwwwww.", "..hahah.", "..hhhhh.", "..wwwww.", ".rrwwwrr", "rrrrwrrr", "hrrrrrrh", ".kkkyykk", ".rrrrrr.", ".rr..rr.", ".kk..kk."],
            ],
            "geht": [
                ["...rrw..", "..rrrr..", ".wwwwww.", "..hahah.", "..hhhhh.", "..wwwww.", ".rrwwwrr", "rrrrwrrr", "hrrrrrrh", ".kkkyykk", ".rrrrrr.", ".rr..rr.", ".kk..kk."],
                ["...rrw..", "..rrrr..", ".wwwwww.", "..hahah.", "..hhhhh.", "..wwwww.", ".rrwwwrr", "rrrrwrrr", "hrrrrrrh", ".kkkyykk", ".rrrrrr.", "..rrrr..", "..kkkk.."],
            ],
            "jubelt": [
                ["h..rrw.h", "r.rrrr.r", "rwwwwwwr", "r.haha.r", "rrhhhhrr", ".rwwwwr.", "..rwwrr.", "..rrrrr.", "..rrrrr.", ".kkkyykk", ".rrrrrr.", ".rr..rr.", ".kk..kk."],
                ["...rrw..", "..rrrr..", ".wwwwww.", "..hahah.", "..hhhhh.", "..wwwww.", ".rrwwwrr", "rrrrwrrr", "hrrrrrrh", ".kkkyykk", ".rrrrrr.", ".rr..rr.", ".kk..kk."],
            ],
        },
    },
    "schneemann": {
        "text": "Schneemann mit Zylinder", "blick": "r",
        "farben": {"k": (70, 70, 85), "o": (255, 150, 0), "r": (255, 0, 30), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["...kkkk...", "...kkkk...", "..kkkkkk..", "...wwww...", "...wwww.o.", "..rrrrrr..", "..wwwwrr..", ".wwwwwww..", ".wwwkwww..", ".wwwwwww..", ".wwwkwww..", "..wwwww..."],
            ],
        },
    },
    "lebkuchenmann": {
        "text": "Lebkuchenmann", "blick": "r",
        "farben": {"a": (250, 250, 255), "g": (0, 170, 0), "l": (58, 30, 8), "r": (255, 0, 0), "w": (250, 250, 255)},
        "haltungen": {
            "steht": [
                ["..lll..", ".lalal.", "..lll..", "wlllllw", "..lrl..", "..lgl..", ".ll.ll.", ".ww.ww."],
            ],
            "geht": [
                ["..lll..", ".lalal.", "..lll..", "wlllllw", "..lrl..", "..lgl..", ".ll.ll.", ".ww.ww."],
                ["..lll..", ".lalal.", "..lll..", "wlllllw", "..lrl..", "..lgl..", "..lll..", "..w.w.."],
            ],
            "winkt": [
                ["..lll.w", ".lalall", "..llll.", "wllll..", "..lrl..", "..lgl..", ".ll.ll.", ".ww.ww."],
                ["..lll..", ".lalal.", "..lll..", "wlllllw", "..lrl..", "..lgl..", ".ll.ll.", ".ww.ww."],
            ],
        },
    },
    "teddy": {
        "text": "großer Teddybär", "blick": "r",
        "farben": {"b": (110, 52, 8), "h": (200, 150, 90), "k": (0, 0, 0), "n": (90, 30, 10), "r": (255, 0, 40)},
        "haltungen": {
            "steht": [
                [".bb.....bb.", "bhhbbbbbhhb", "bbbbbbbbbbb", ".bbkbbbkbb.", ".bbbhhhbbb.", ".bbbhnhbbb.", "..brrrrrb..", "bbbbbrbbbbb", "bbbbhhhbbbb", ".bbbhhhbbb.", ".bbbhhhbbb.", ".bbb...bbb."],
            ],
        },
    },
    "weihnachtsschlitten": {
        "text": "Schlitten mit Weihnachtsmann und Geschenken", "blick": "r",
        "farben": {"a": (50, 25, 10), "b": (0, 200, 255), "g": (0, 140, 40), "h": (214, 173, 143), "k": (140, 140, 165), "p": (255, 0, 160), "r": (255, 0, 0), "w": (255, 255, 255), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["...wrr.......", "....rrr......", ".pp.www......", ".pp.hha......", "bbbbwww......", "bbbbrrrr....y", "ggggggggggggy", "gggggggggggg.", "k...........k", "kkkkkkkkkkkkk"],
            ],
        },
    },
    "schlitten": {
        "text": "leerer roter Schlitten", "blick": "r",
        "farben": {"d": (110, 0, 10), "k": (255, 170, 0), "r": (200, 0, 10)},
        "haltungen": {
            "steht": [
                ["k..........", "r..........", "rrdddddr..k", "rrrrrrrr..k", "dddddddd.k.", "kkkkkkkkk.."],
            ],
        },
    },
    "lok": {
        "text": "Dampflok", "blick": "r",
        "farben": {"g": (0, 165, 55), "k": (130, 130, 150), "l": (255, 245, 170), "o": (115, 115, 140), "r": (255, 0, 0), "w": (255, 210, 0), "x": (235, 235, 255), "y": (255, 150, 0)},
        "haltungen": {
            "steht": [
                ["............kk.....", "rrrrrr......kk.....", "rrrrrr......kk.....", "rwwrrrgggggggggggl.", "rwwrrrggggggggggg..", "rrrrrryyyyyyyyyyy..", "rrrrrrggggggggggg..", "rrrrrrrrrrrrrrrrrr.", ".oo.oo.....oo.oo..."],
            ],
            "geht": [
                ["............kk.....", "rrrrrr......kk.....", "rrrrrr......kk.....", "rwwrrrgggggggggggl.", "rwwrrrggggggggggg..", "rrrrrryyyyyyyyyyy..", "rrrrrrggggggggggg..", "rrrrrrrrrrrrrrrrrr.", ".ox.ox.....ox.ox..."],
                ["............kk.....", "rrrrrr......kk.....", "rrrrrr......kk.....", "rwwrrrgggggggggggl.", "rwwrrrggggggggggg..", "rrrrrryyyyyyyyyyy..", "rrrrrrggggggggggg..", "rrrrrrrrrrrrrrrrrr.", ".xo.xo.....xo.xo..."],
            ],
        },
    },
    "schneemobil": {
        "text": "Schneemobil mit Fahrer", "blick": "r",
        "farben": {"c": (236, 240, 255), "h": (240, 242, 250), "j": (0, 205, 80), "k": (58, 58, 74), "l": (255, 240, 150), "p": (30, 60, 200), "r": (235, 14, 8), "v": (0, 130, 255), "w": (70, 170, 230), "y": (255, 205, 0)},
        "haltungen": {
            "steht": [
                [".....hh...............", "....hhhhvv............", "....hhhhvv............", "....jjjj....ww........", "..jjjjjjjjjjww........", "..jjjjjj....rrrrrr....", "rrpppppppprrrrrrrrll..", "rrrrrrrrppyyyyyyyyrr..", "kkkkkkkkkk..cc......cc", "kkkkkkkkkk..cccccccc.."],
            ],
        },
    },
    "schneepflug": {
        "text": "oranger Schneepflug", "blick": "r",
        "farben": {"N": (175, 175, 195), "f": (110, 200, 255), "g": (120, 120, 140), "k": (185, 45, 0), "l": (255, 250, 200), "n": (78, 78, 100), "o": (255, 90, 0), "t": (255, 0, 0), "w": (78, 78, 100), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["........ooooo........", "kkkkkkkkoffff........", "kkkkkkkkoffff........", "ooooooooooooooool....", "toooooooooooooooo..yy", "oowwoooooowwooooogyy.", ".wNNw....wNNw....gyy.", ".wnnw....wnnw.....yy.", "..ww......ww.......yy"],
            ],
            "geht": [
                ["........ooooo........", "kkkkkkkkoffff........", "kkkkkkkkoffff........", "ooooooooooooooool....", "toooooooooooooooo..yy", "oowwoooooowwooooogyy.", ".wNNw....wNNw....gyy.", ".wnnw....wnnw.....yy.", "..ww......ww.......yy"],
                ["........ooooo........", "kkkkkkkkoffff........", "kkkkkkkkoffff........", "ooooooooooooooool....", "toooooooooooooooo..yy", "oowwoooooowwooooogyy.", ".wnnw....wnnw....gyy.", ".wNNw....wNNw.....yy.", "..ww......ww.......yy"],
            ],
        },
    },
    "auto": {
        "text": "rotes Auto", "blick": "r",
        "farben": {"f": (110, 200, 255), "l": (255, 245, 170), "o": (90, 90, 110), "r": (200, 0, 20)},
        "haltungen": {
            "steht": [
                ["....rrrrrrr...", "...rfffrfffr..", ".rrrrrrrrrrrr.", "rrrrrrrrrrrrrl", "rroorrrrrroorr", "..oo......oo.."],
            ],
        },
    },
    "tannenbaum": {
        "text": "geschmückter Christbaum", "blick": "r",
        "farben": {"G": (0, 190, 40), "b": (49, 19, 0), "g": (0, 110, 25), "s": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["....ss....", "....gg....", "...gGGg...", "..gGGGGg..", "...gGGg...", "..gGGGGg..", ".gGGGGGGg.", "..gGGGGg..", ".gGGGGGGg.", "gGGGGGGGGg", "....bb....", "....bb...."],
            ],
        },
    },
    "tanne": {
        "text": "kleine verschneite Tanne", "blick": "r",
        "farben": {"t": (0, 110, 40), "w": (215, 225, 250)},
        "haltungen": {
            "steht": [
                ["...w...", "...t...", "..wtw..", "..ttt..", ".wtttw.", ".ttttt.", "wtttttw", "ttttttt", "ttttttt"],
            ],
        },
    },
    "stern": {
        "text": "großer goldener Stern", "blick": "r",
        "farben": {"w": (255, 255, 255), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["....yy....", "....yy....", "...yyyy...", "yyyywwyyyy", ".yywwwwyy.", "..ywwwwy..", "..yyyyyy..", ".yyyyyyyy.", ".yyy..yyy.", "yy......yy"],
            ],
        },
    },
    "kerze": {
        "text": "rote Kerze (ohne Flamme)", "blick": "r",
        "farben": {"R": (255, 110, 110), "o": (255, 150, 0), "r": (255, 0, 30)},
        "haltungen": {
            "steht": [
                ["...rrrr...", "...Rrrr...", "...Rrrr...", "...Rrrr...", "...Rrrr...", "...Rrrr...", ".oooooooo.", "..oooooo.."],
            ],
        },
    },
    "glocke": {
        "text": "goldene Glocke", "blick": "r",
        "farben": {"O": (255, 225, 110), "o": (255, 150, 0), "r": (255, 0, 30)},
        "haltungen": {
            "steht": [
                ["..rr..rr..", "...rrrr...", "...oooo...", "..oOoooo..", "..oOoooo..", "..oOoooo..", "..oOoooo..", ".oOoooooo.", "oooooooooo"],
            ],
        },
    },
    "geschenk": {
        "text": "großes blaues Geschenk mit goldener Schleife", "blick": "r",
        "farben": {"B": (0, 110, 255), "b": (130, 60, 15), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                ["..yy..yy..", "...yyyy...", "bbbbyybbbb", "BBBByyBBBB", "BBBByyBBBB", "yyyyyyyyyy", "BBBByyBBBB", "BBBByyBBBB", "BBBByyBBBB"],
            ],
        },
    },
    "herz": {
        "text": "großes rotes Herz", "blick": "r",
        "farben": {"R": (255, 110, 110), "r": (255, 0, 30)},
        "haltungen": {
            "steht": [
                [".rrr..rrr.", "rRRrrrrrrr", "rRrrrrrrrr", "rrrrrrrrrr", "rrrrrrrrrr", ".rrrrrrrr.", "..rrrrrr..", "...rrrr...", "....rr...."],
            ],
        },
    },
    "mond": {
        "text": "Mondsichel", "blick": "r",
        "farben": {"m": (255, 225, 120)},
        "haltungen": {
            "steht": [
                ["...mmmm...", ".mmmm.....", ".mmm......", "mmmm......", "mmmm......", "mmmm......", "mmmmm.....", ".mmmmm...m", ".mmmmmmmm.", "...mmmmm.."],
            ],
        },
    },
    "paket": {
        "text": "kleines rotes Geschenk", "blick": "r",
        "farben": {"r": (225, 0, 20), "y": (255, 210, 0)},
        "haltungen": {
            "steht": [
                [".y.y.", "rryrr", "rryrr", "yyyyy", "rryrr"],
            ],
        },
    },
    "stiefel": {
        "text": "Nikolausstiefel", "blick": "r",
        "farben": {"r": (225, 0, 20), "w": (255, 255, 255)},
        "haltungen": {
            "steht": [
                ["wwww...", "wwww...", "rrrr...", "rrrr...", "rrrrrr.", "rrrrrrr", "rrrrrrr"],
            ],
        },
    },
    "kleeblatt": {
        "text": "vierblättriges Kleeblatt", "blick": "r",
        "farben": {"x": (0, 200, 40)},
        "haltungen": {
            "steht": [
                ["xx.xx", "xxxxx", ".xxx.", "xxxxx", "xx.xx"],
            ],
        },
    },
    "schneeball": {
        "text": "großer Schneeball", "blick": "r",
        "farben": {"s": (150, 165, 215), "w": (235, 240, 255)},
        "haltungen": {
            "steht": [
                [".www.", "wwwww", "wwwws", "wwwss", ".sss."],
            ],
            "geht": [
                [".www.", "wwwww", "wwwws", "wwwss", ".sss."],
                [".www.", "wwwws", "wwwws", "wwwws", ".www."],
            ],
        },
    },
}
