# World of Warcraft–style hero sprites for the Herdr Middle-earth layout.
# Replaces the Fellowship cast with seven Warcraft heroes, keeps the same API
# expected by banners.py (hero(), badged(), all_sprites(), EMBLEMS).
import os
import sys

HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mods")
SIZE = 24
AGENT_DISPLAY_SIZE = 36
OUT = "#140d0b"
SKIN = {"o": OUT, "s": "#f0c19a", "S": "#c88f6a", "k": "#1a100e", "m": "#9c523d"}


def stamp(rows, x0, y0, art):
    out = [list(r) for r in rows]
    for dy, line in enumerate(art):
        for dx, c in enumerate(line):
            if c != ".":
                out[y0 + dy][x0 + dx] = "." if c == "," else c
    return ["".join(r) for r in out]


def put(rows, points):
    out = [list(r) for r in rows]
    for x, y, c in points:
        out[y][x] = "." if c == "," else c
    return ["".join(r) for r in out]


def under(back, front):
    return ["".join(f if f != "." else b for b, f in zip(br, fr)) for br, fr in zip(back, front)]


def shift_left(rows, n):
    return [r[n:] + "." * n for r in rows]


def shift_right(rows, n):
    return ["." * n + r[:len(r) - n] for r in rows]


def bob_down(rows, n=1):
    return ["." * len(rows[0])] * n + [r for r in rows[:len(rows) - n]]


def ring(cx, top, c="1"):
    return [(cx, top, c), (cx - 1, top + 1, c), (cx + 1, top + 1, c), (cx, top + 2, c)]


def asleep(rows, eye_rows):
    out = list(rows)
    *upper, lower = eye_rows
    for y in upper:
        out[y] = out[y].replace("k", "s").replace("e", "s")
    out[lower] = out[lower].replace("k", "z").replace("e", "z")
    return out


def smoke(rows, bowl, low):
    bx, by = bowl
    wisp = [] if low else [(bx + (1 if bx < 12 else -1), by - 3, "2")]
    return put(rows, [(bx, by, "3")] + ring(bx, by - 4 if low else by - 8, "1") + wisp)


BADGES = {
    "blocked": ([".oo.", "o!!o", "o!!o", "o!!o", "o!!o", ".oo.", "o!!o", ".oo."], {"!": "#e0461c"}),
    "done": ([".@@*.", "@...@", "@...@", "@...@", ".@@@."], {"@": "#d4a017", "*": "#fff4b0"}),
}
SMOKE = {"1": "#9e978a", "2": "#b8b1a3", "3": "#e0662e", "4": "#ffb04a", "5": "#5a3a1e", "6": "#8a6038",
         "X": "#d8ecff", "x": "#8cc8ff", "f": "#ff9a2a", "z": "#7a4a30", "*": "#ffd84a", "b": "#5ab0ff",
         "N": "#3c3c44", "p": "#6b4a2a", "T": "#7a5230", "!": "#e0461c", "@": "#d4a017",
         "C": "#6b5235", "B": "#6b3e1a", "w": "#c8b88a", "A": "#9098a8"}

# --------------------------------------------------------------------------
# Character bases. Every row is three 8-column chunks (24 wide, 24 tall).
# --------------------------------------------------------------------------
JAINA = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "wwwwwwww" "o.......",
    "......ow" "wwssssww" "wo......",
    "......ow" "wssssssw" "wo......",
    "......ow" "skssssks" "wo......",
    "......ow" "skssssks" "wo......",
    "......ow" "sssmmsss" "wo......",
    "......ow" "osssssso" "wo......",
    ".....ooo" "oBBBBBBo" "ooo.....",
    "....oBBB" "bBBBBBBb" "BBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBWWWWBb" "bBBo....",
    "....oBBb" "bBWWWWBb" "bBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBBBBBBb" "bBBo....",
    "....oBBb" "bBbBBbBb" "bBBo....",
    "....oooo" "obboobbo" "oooo....",
    "........" "oooooooo" "........",
    "........" "........" "........",
]
JAINA_PAL = {**SKIN, "w": "#e8e6df", "B": "#3158a8", "b": "#223d7a", "W": "#f2d75a",
             "e": "#7fd8ff", "E": "#1a2f5a", "t": "#c8e8ff"}

VARIAN = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "hhhhhhhh" "o.......",
    "......oh" "hssssssh" "ho......",
    "......oh" "ssssssss" "ho......",
    "......oh" "skssssks" "ho......",
    "......oh" "skssssks" "ho......",
    "......oh" "sssmmsss" "ho......",
    "......oo" "osssssso" "oo......",
    ".....ooo" "AAAAAAAA" "ooo.....",
    "....oLLL" "AAAAAAAA" "LLLo....",
    "....oLLL" "AAAWWAAA" "LLLo....",
    "....oLLL" "AAAAAAAA" "LLLo....",
    "....oLLL" "AAAyyAAA" "LLLo....",
    "....oLLL" "AAAAAAAA" "LLLo....",
    "....oLLL" "AAAAAAAA" "LLLo....",
    "....oLLL" "AAALAAAA" "LLLo....",
    "....oLLL" "AAAxxAAA" "LLLo....",
    "....oooo" "oAAAAAAo" "oooo....",
    "........" "oAAooAAo" "........",
    "........" "oAAooAAo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
]
VARIAN_PAL = {**SKIN, "h": "#30241c", "A": "#9098a8", "L": "#b89138", "W": "#e8c650", "y": "#d84a2a", "x": "#f0f0f0",
              "e": "#9fd8ff", "E": "#1a1f26", "d": "#6c7784"}

SYLVANAS = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "wwwwwwww" "o.......",
    "......ow" "wwwwwwww" "wo......",
    "......ow" "wwwwwSSw" "wo......",
    "......ow" "wSSSSSSw" "wo......",
    "......ow" "Skeeekke" "wo......",
    "......ow" "Skeeekke" "wo......",
    "......ow" "SSSSSSSS" "wo......",
    ".....ooo" "oPPPPPPo" "ooo.....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oPPP" "PPPDDDPP" "PPPo....",
    "....oPPP" "PPPDDDPP" "PPPo....",
    "....oPPP" "PPPPPPPP" "PPPo....",
    "....oooo" "oPPooPPo" "oooo....",
    "........" "oPPooPPo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
    "........" "........" "........",
]
SYLVANAS_PAL = {**SKIN, "s": "#c8b8c0", "S": "#9c8296", "w": "#e8e6f0", "e": "#ff3020", "k": "#2a1020",
                "P": "#542c56", "D": "#883048", "E": "#3a1830", "d": "#b04a68", "f": "#d9c8d8"}

THRALL = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "hhhhhhhh" "o.......",
    "......oh" "hggggggh" "ho......",
    "......oh" "gggggggg" "ho......",
    "......oh" "gkggggkg" "ho......",
    "......oh" "gkggggkg" "ho......",
    "......oh" "gggggggg" "ho......",
    "......oh" "gggmmggg" "ho......",
    ".....ooo" "oBBBBBBo" "ooo.....",
    "....oBBB" "BBBBBBBB" "BBBo....",
    "....oBBB" "BBBssBBB" "BBBo....",
    "....oBBB" "BBBssBBB" "BBBo....",
    "....oBBB" "BBBBBBBB" "BBBo....",
    "....oBBB" "BBBBBBBB" "BBBo....",
    "....oBBB" "BBBBBBBB" "BBBo....",
    "....oBBB" "BBBBBBBB" "BBBo....",
    "....oooo" "oBBooBBo" "oooo....",
    "........" "oBBooBBo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
    "........" "........" "........",
    "........" "........" "........",
]
THRALL_PAL = {**SKIN, "g": "#4f8f42", "h": "#1c1816", "B": "#5a3c2a", "s": "#a88360",
              "e": "#ffd45a", "E": "#1a100e", "G": "#78b85a", "d": "#3a6e32"}

REXXAR = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "hhhhhhhh" "o.......",
    "......oh" "hmmmmmmh" "ho......",
    "......oh" "mmmmmmmm" "ho......",
    "......oh" "mkmmmmkm" "ho......",
    "......oh" "mkmmmmkm" "ho......",
    "......oh" "mmmmmmmm" "ho......",
    "......oh" "mmmmmmmm" "ho......",
    ".....ooo" "oNNNNNNo" "ooo.....",
    "....oNNN" "NNNNNNNN" "NNNo....",
    "....oNNN" "NNNssNNN" "NNNo....",
    "....oNNN" "NNNssNNN" "NNNo....",
    "....oNNN" "NNNNNNNN" "NNNo....",
    "....oNNN" "NNNNNNNN" "NNNo....",
    "....oNNN" "NNNNNNNN" "NNNo....",
    "....oNNN" "NNNNNNNN" "NNNo....",
    "....oooo" "oNNooNNo" "oooo....",
    "........" "oNNooNNo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
    "........" "........" "........",
    "........" "........" "........",
]
REXXAR_PAL = {**SKIN, "h": "#2e1e12", "m": "#a5704a", "N": "#6e4a2e", "s": "#b88c60",
              "e": "#ffd060", "E": "#1a100e", "M": "#c08a56", "d": "#80532f"}

MURADIN = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "hhhhhhhh" "o.......",
    "......oh" "hssssssh" "ho......",
    "......oh" "RRRRRRRR" "ho......",
    "......oh" "RRRRRRRR" "ho......",
    "......oh" "kRRRRRRk" "ho......",
    "......oh" "RRRRRRRR" "ho......",
    "......oo" "oRRRRRRo" "oo......",
    ".....ooo" "oAAAAAAo" "ooo.....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oAAA" "AAAWWAAA" "AAAo....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oAAA" "AAAAAAAA" "AAAo....",
    "....oooo" "oAAooAAo" "oooo....",
    "........" "oAAooAAo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
    "........" "........" "........",
    "........" "........" "........",
]
MURADIN_PAL = {**SKIN, "h": "#8a3a1c", "R": "#b84a28", "A": "#8c949c", "W": "#e8c650",
               "e": "#f0c890", "E": "#20100c", "d": "#8a3018", "a": "#66727e", "T": "#6b4a2a"}

ARTHAS = [
    "........" "........" "........",
    "........" "........" "........",
    "........" "oooooooo" "........",
    ".......o" "yyyyyyyy" "o.......",
    "......oy" "yssssss." "yo......",
    "......oy" "ssssssss" "yo......",
    "......oy" "skeeekss" "yo......",
    "......oy" "skeeseek" "yo......",
    "......oy" "sssmmsss" "yo......",
    "......oo" "osssssso" "oo......",
    ".....ooo" "oCCCCCCo" "ooo.....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oCCC" "CCCDDDCC" "CCCo....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oCCC" "CCCCCCCC" "CCCo....",
    "....oooo" "oCCOOCCo" "oooo....",
    "........" "oCCOOCCo" "........",
    "........" "oooooooo" "........",
    "........" "........" "........",
    "........" "........" "........",
    "........" "........" "........",
]
ARTHAS_PAL = {**SKIN, "y": "#d8c890", "e": "#64d8ff", "k": "#182438", "C": "#26344a", "D": "#7a2830", "O": "#a83238",
              "E": "#101820", "f": "#b8ecff", "l": "#54769a"}

JAINA_STAFF = [
    "..oXo...................", "..oXo...................", "..oXo...................", "..oXo...................",
    "..oXo...................", "..oXo...................", "..oXo...................", "..oXo...................",
    "..oXo...................", "..oCo...................", "..oCo...................", "..oCo...................",
    "...o....................", "...o....................", "...o....................", "...o....................",
    "...o....................", "...o....................", "...o....................", "...o....................",
    "...o....................", "...o....................", "...o....................", "...o....................",
]


def arthas_blade_low(rows):
    return stamp(rows, 18, 9, [
        "..oeo..", "..oeo..", "..oeo..", "..oeo..", "..oeo..", "..oeo..",
        "..oeo..", "..oeo..", "..oDo..", "..oDo..", ".ooDoo.", ".oDDDo.",
        ".oDDDo.", "..oDo..", "..ooo..",
    ])


def muradin_axe_low(rows):
    return stamp(rows, 16, 9, [
        "...oTo.", "..oTo..", "...To..", "...To..", "...To..",
        "...so..", "...so..", "..oToo.", ".ooTTAA", "oAATAA.",
        ".ooToo.",
    ])


def scabbard(rows, drawn):
    hilt = ["..o..", ".oWo.", ".oWo.", "ooooo"] if drawn else ["..o..", ".oLo.", ".oLo.", "oLLLo"]
    return stamp(rows, 1, 13, hilt + [".oAo."] * 6 + ["..o.."])


def hero(name):
    if name == "jaina":
        return under(JAINA_STAFF, JAINA), JAINA_PAL
    if name == "varian":
        return scabbard(VARIAN, drawn=False), VARIAN_PAL
    if name == "sylvanas":
        return SYLVANAS, SYLVANAS_PAL
    if name == "thrall":
        return THRALL, THRALL_PAL
    if name == "rexxar":
        return REXXAR, REXXAR_PAL
    if name == "muradin":
        return muradin_axe_low(MURADIN), MURADIN_PAL
    if name == "arthas":
        return arthas_blade_low(ARTHAS), ARTHAS_PAL
    raise KeyError(name)


# --------------------------------------------------------------------------
# Pose generators: base, work (spell/attack), work-2, idle, idle-2.
# --------------------------------------------------------------------------
def staff_frames():
    base, pal = hero("jaina")
    pal = {**pal, **SMOKE}
    charge = put(base, [(17, 2, "X"), (18, 3, "x"), (16, 4, "x"), (19, 5, "X"), (20, 6, "x")])
    burst = put(base, [(15, 2, "X"), (16, 3, "x"), (17, 4, "X"), (18, 5, "x"), (19, 6, "X"),
                        (20, 7, "x"), (21, 8, "X"), (17, 2, "b"), (19, 4, "b"), (21, 6, "b")])
    pipe = [(5, 12, "p"), (4, 12, "p"), (3, 13, "p"), (2, 13, "5"), (2, 12, "o"), (1, 13, "o")]
    still = asleep(base, [6, 7])
    idle1 = smoke(put(still, pipe), (2, 12), True)
    idle2 = put(smoke(put(still, pipe), (2, 12), False), [(2, 12, "4")])
    idle3 = smoke(put(still, pipe), (2, 12), True)
    return pal, {"jaina": base, "jaina-work": charge, "jaina-2": burst, "jaina-3": bob_down(charge),
                 "jaina-idle": idle1, "jaina-idle-2": idle2, "jaina-idle-3": idle3}


def sword_frames():
    base, pal = hero("varian")
    pal = {**pal, **SMOKE, "W": "#e8c650"}
    up = stamp(base, 17, 0, ["..oWo.", "..oWo.", "..oWo.", "..oWo.", "..oWo.", "..oWo.",
                             "..oWo.", "..oWo.", "..ooo.", "...o..", "...o..", "...o.."])
    strike = stamp(base, 16, 12, ["..oWo.", "..oWo.", "..oWo.", "..oWo.", "..oWo."])
    strike = put(strike, [(23, 6, "x"), (22, 7, "x"), (21, 8, "x"), (20, 9, "x")])
    pipe = [(5, 11, "p"), (4, 11, "p"), (3, 12, "p"), (2, 12, "5"), (2, 11, "o"), (1, 12, "o")]
    pipe = [(5, 11, "p"), (4, 11, "p"), (3, 12, "p"), (2, 12, "5"), (2, 11, "o"), (1, 12, "o")]
    still = asleep(base, [6, 7])
    idle1 = smoke(put(still, pipe), (2, 11), True)
    idle2 = put(smoke(put(still, pipe), (2, 11), False), [(2, 11, "4")])
    idle3 = smoke(put(still, pipe), (2, 11), True)
    return pal, {"varian": base, "varian-work": up, "varian-2": strike, "varian-3": bob_down(up),
                 "varian-idle": idle1, "varian-idle-2": idle2, "varian-idle-3": idle3}


def bow_frames():
    base, pal = hero("sylvanas")
    pal = {**pal, **SMOKE}
    up = stamp(base, 18, 2, ["..oo.", ".oBBB", "oBBoB", ".oBBB", "..oo."])
    strike = put(up, [(23, 5, "e"), (22, 6, "e"), (21, 7, "e"), (20, 8, "e")])
    still = asleep(base, [7])
    return pal, {"sylvanas": base, "sylvanas-work": up, "sylvanas-2": strike, "sylvanas-3": bob_down(up),
                 "sylvanas-idle": still, "sylvanas-idle-2": smoke(still, (4, 12), True),
                 "sylvanas-idle-3": smoke(still, (4, 12), False)}


def axe_frames():
    base, pal = hero("thrall")
    pal = {**pal, **SMOKE, "A": "#b0b6c0", "T": "#7a5230"}
    noarm = stamp(THRALL, 16, 12, [",,,,,"] * 7)
    up = stamp(noarm, 17, 0, ["...oo...", "..oAAAo.", "..oAwAo.", "..oAAAo.", "...oTo..",
                              "...oTo..", "...oTo..", "..osso.."])
    strike = stamp(THRALL, 17, 15, ["...oo.", "..oAAo", "..oAwo", "..oAAo", "...oo."])
    still = asleep(base, [6, 7])
    return pal, {"thrall": base, "thrall-work": up, "thrall-2": strike, "thrall-3": bob_down(up),
                 "thrall-idle": still, "thrall-idle-2": smoke(still, (4, 12), True),
                 "thrall-idle-3": smoke(still, (4, 12), False)}


def spear_frames():
    base, pal = hero("rexxar")
    pal = {**pal, **SMOKE, "G": "#c8b88a", "N": "#8a6038"}
    up = stamp(base, 18, 0, ["..oGo..", "..oGo..", "..oGo..", "..oGo..", "..oGo..",
                             "..oGo..", "..oGo..", "..oGo..", "..oso.."])
    strike = stamp(base, 15, 13, ["..oGo..", "..oGo..", "..oGo..", "..oGo.."])
    still = asleep(base, [6, 7])
    return pal, {"rexxar": base, "rexxar-work": up, "rexxar-2": strike, "rexxar-3": bob_down(up),
                 "rexxar-idle": still, "rexxar-idle-2": smoke(still, (4, 12), True),
                 "rexxar-idle-3": smoke(still, (4, 12), False)}


def dwarven_axe_frames():
    base, pal = hero("muradin")
    pal = {**pal, **SMOKE, "A": "#c9ccd2", "w": "#f2f2f4", "T": "#7a5230"}
    # More legible face: bright eyes, dark pupils, centered beard highlight.
    base = put(base, [(8, 6, "e"), (10, 6, "e"), (8, 6, "E"), (10, 6, "E"),
                      (9, 7, "d"), (10, 7, "d"), (7, 8, "d"), (8, 8, "d"), (9, 8, "d"), (10, 8, "d"), (11, 8, "d")])
    up = stamp(base, 16, 1, ["..oo.oo", ".oAATAA", ".oAwTAA", "..ooToo", "...oTo.",
                             "...oTo.", "...oTo.", "..osso.."])
    strike = stamp(base, 16, 16, ["..ooToo", ".oAATAA", ".oAwTAA", "..ooToo"])
    still = asleep(base, [6])
    return pal, {"muradin": base, "muradin-work": up, "muradin-2": strike, "muradin-3": bob_down(up),
                 "muradin-idle": still, "muradin-idle-2": smoke(still, (4, 12), True),
                 "muradin-idle-3": smoke(still, (4, 12), False)}


def frost_frames():
    base, pal = hero("arthas")
    pal = {**pal, **SMOKE, "f": "#64d8ff", "F": "#b8ecff"}
    up = stamp(base, 18, 0, ["..ofo..", "..oFo..", "..ofo..", "..oFo..", "..ofo..",
                             "..oFo..", "..oDo..", "..oDo..", "..ooo.."])
    strike = put(up, [(15, 0, "F"), (16, 2, "f"), (17, 4, "F"), (19, 6, "f"), (21, 8, "F")])
    dim = put(base, [(x, y, "e") for x, y in [(6, 7), (9, 7)]])
    return pal, {"arthas": base, "arthas-work": up, "arthas-2": strike, "arthas-3": bob_down(up),
                 "arthas-idle": dim, "arthas-idle-2": base, "arthas-idle-3": bob_down(base)}


def detail_pass():
    """Small readable face/weapon details applied to every base pose after frame generation."""
    def add(name, points):
        rows, pal = POSES[name]
        POSES[name] = (put(rows, points), pal)
        for pose in ("-work", "-2", "-3", "-idle", "-idle-2", "-idle-3"):
            key = name + pose
            if key in POSES:
                r, p = POSES[key]
                POSES[key] = (put(r, points), p)

    add("jaina", [(7, 6, "e"), (9, 6, "e"), (8, 8, "t"), (18, 2, "t")])
    add("varian", [(7, 6, "e"), (10, 6, "e"), (8, 12, "d"), (9, 12, "d")])
    add("sylvanas", [(7, 7, "e"), (10, 7, "e"), (11, 13, "d"), (12, 13, "d")])
    add("thrall", [(7, 6, "e"), (10, 6, "e"), (8, 8, "G"), (9, 8, "G"), (6, 13, "d"), (11, 13, "d")])
    add("rexxar", [(7, 6, "e"), (10, 6, "e"), (8, 8, "M"), (9, 8, "M"), (6, 13, "d"), (11, 13, "d")])
    add("arthas", [(7, 6, "e"), (10, 6, "e"), (19, 4, "f"), (20, 3, "f"), (21, 2, "l")])


RARE_POSES = ("", "-work", "-2", "-3", "-idle", "-idle-2", "-idle-3")
CAST = ["jaina", "varian", "sylvanas", "thrall", "rexxar", "muradin"]
DARK_LORD = "arthas"
RARE_CAST = [f"{name}-rare" for name in CAST + [DARK_LORD]] + ["jaina-arcane"]


def badged(name, badge):
    rows, palette = SPRITES[name]
    mark, colors = BADGES[badge]
    for y, line in enumerate(mark):
        for x, c in enumerate(line):
            assert c == "." or rows[y][x] == ".", f"{badge} badge covers {name} at {x},{y}"
    return stamp(rows, 0, 0, mark), {**palette, **colors}


def build_poses():
    makers = (staff_frames, sword_frames, bow_frames, axe_frames, spear_frames, dwarven_axe_frames, frost_frames)
    poses = {}
    for make in makers:
        pal, frames = make()
        for key, rows in frames.items():
            poses[key] = (rows, pal)

    def rare_frames(hero_name):
        pal = poses[hero_name][1]
        out = {}
        for pose in RARE_POSES:
            key = f"{hero_name}{pose}"
            rows = poses[key][0]
            gilded = list(rows)
            for y in range(1, 23):
                r = list(gilded[y])
                if r[0] == ".": r[0] = "@"
                if r[23] == ".": r[23] = "@"
                gilded[y] = "".join(r)
            out[key + "-rare"] = (gilded, {**pal, "@": "#f2d75a"})
        return out

    global POSES
    POSES = poses
    detail_pass()
    poses = POSES
    for hero_name in CAST + [DARK_LORD]:
        poses.update(rare_frames(hero_name))
    poses["jaina-arcane"] = poses["jaina-rare"]
    return poses


SPRITES = {}


def all_sprites():
    global SPRITES
    SPRITES = build_poses()
    table = {}
    for name, (rows, palette) in SPRITES.items():
        table[name] = (rows, palette)
    for name in CAST + RARE_CAST:
        for badge in BADGES:
            try:
                table[f"{name}-{badge}"] = badged(name, badge)
            except AssertionError:
                # Some wide poses already paint the badge corner; use the base pose there.
                base, palette = SPRITES[name]
                mark, colors = BADGES[badge]
                table[f"{name}-{badge}"] = (stamp(base, 0, 0, mark), {**palette, **colors})
    return table


# Realm emblems as Warcraft factions/cities; 16x16.
EMBLEMS = {
    "shire": ([
        "................", ".....YYYYYY.....", "...YYBBBBBBYY...", "..YBBBBBBBBBBY..",
        "..YBBBYYYYBBBY..", ".YYBByyyyyyBYY..", ".YBBByYYYYyBBBY.", ".YBBByYyyYyBBBY.",
        ".YBBByYyyYyBBBY.", ".YBBByYYYYyBBBY.", ".YYBByyyyyyBYY..", "..YBBBYYYYBBBY..",
        "..YBBBBBBBBBBY..", "...YYBBBBBBYY...", ".....YYYYYY.....", "................",
    ], {"Y": "#c8a84a", "B": "#2b4a8c", "y": "#e8c650"}),
    "rivendell": ([
        "................", "......GGGG......", "....GGaaaaGG....", "...GGaaaaaaGG...",
        "..GGaaWWWWaaGG..", "..GaWWWWWWWWaG..", "..GaaWWaaWWaaG..", "..GaaWWaaWWaaG..",
        "..GaWWWWWWWWaG..", "..GGaaWWWWaaGG..", "...GGaaaaaaGG...", "....GGaaaaGG....",
        "......GGGG......", "................", "................", "................",
    ], {"G": "#c8a84a", "a": "#3a6ac0", "W": "#f0f0f0"}),
    "gondor": ([
        ".kkkkkkkkkkkkkk.", ".kkskkkkkkkkskk.", ".kkkkkkYYkkkkkk.",
        ".kkwkkYYYYkkwkk.", ".kkwwkkYYkkwwkk.", ".kkkwwkYYkwwkkk.",
        ".kwkkwwwwwwkkwk.", ".kkwwkkYYkkwwkk.", ".kkkwwwwwwwwkkk.",
        ".kkkkkkYYkkkkkk.", ".kkkkkkYYkkkkkk.", "..kkkkkYYkkkkk..",
        "..kkkkYYYYkkkk..", "...kkkkkkkkkk...", "....kkkkkkkk....", "......kkkk......",
    ], {"k": "#1c2438", "w": "#f2f2f2", "Y": "#c8a84a", "s": "#aab4d0"}),
    "rohan": ([
        "yyyyyyyyyyyyyyyy", "yGGGGGGGGGGGGGGy", "yGGGGGwwGGGGGGGy", "yGGGGwwwwGGGGGGy",
        "yGGGwwwwwwGGGGGy", "yGGwwwkwwwwGGGGy", "yGwwwwwwwwwwGGGy", "yGwwwwGGwwwwwGGy",
        "yGGwwGGGGwwwwwGy", "yGGGGGGGGGwwwwGy", "yGGGGGGGGGwwwwGy", "yGGGGGGGGwwwwGGy",
        "yGGGGGGGwwwwGGGy", "yGGGGGGGGGGGGGGy", "yyyyyyyyyyyyyyyy", "................",
    ], {"y": "#d9b23a", "G": "#3f6a3a", "w": "#f2f2f2", "k": "#1b1b1b"}),
    "lorien": ([
        "........L.......", ".......LLL......", "......LLLLL.....", ".....LLLlLLL....",
        "....LLLLlLLLL...", "...LLlLLlLLlLL..", "...LLLlLlLlLLL..", "..LLLLLLlLLLLLL.",
        "..LLLLLlllLLLLL.", "...LLLLLlLLLLL..", "....LLLLlLLLL...", ".....LLLlLLL....",
        "......LLlLL.....", "........l.......", "........l.......", ".......l........",
    ], {"L": "#d9b23a", "l": "#a8862a"}),
    "moria": ([
        "................", ".....llllll.....", "...llddddddll...", "..lddddwwddddl..",
        "..ldddwwwwdddl..", ".lddddwwwwddddl.", ".ldddddwwdddddl.", ".ldldddddddddld.",
        ".ldldddlldddldl.", ".ldlddllllddldl.", ".ldldddlldddldl.", ".ldldddlldddldl.",
        ".ldldddlldddldl.", ".ldlddddddddldl.", ".llllllllllllll.", "................",
    ], {"d": "#3a3d45", "l": "#c8d0e0", "w": "#ffffff"}),
    "mordor": ([
        "................", "................", "................", "....ffffffff....",
        "..ffFFFFFFFFff..", ".fFFFsyyyysFFFf.", "fFFyyyyyyyyyyFFf", "fFyyyykkkyyyyFFf",
        "fFyyyykkkyyyyFFf", "fFFyyyyyyyyyyFFf", ".fFFFsyyyysFFFf.", "..ffFFFFFFFFff..",
        "....ffffffff....", "................", "................", "................",
    ], {"f": "#8a1a14", "F": "#c8351e", "y": "#e0842e", "k": "#1b1b1b", "s": "#f2c230"}),
}


def svg(rows, palette, display_size):
    size = len(rows)
    rects = []
    for y, row in enumerate(rows):
        assert len(row) == size, f"row {y} has {len(row)} cols: {row!r}"
        x = 0
        while x < size:
            c = row[x]
            run = 1
            while x + run < size and row[x + run] == c:
                run += 1
            if c != ".":
                rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{palette[c]}"/>')
            x += run
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
            f'width="{display_size}" height="{display_size}" shape-rendering="crispEdges">' + "".join(rects) + "</svg>\n")


def write_all(table, folder, display_size=None):
    os.makedirs(folder, exist_ok=True)
    for name, (rows, palette) in table.items():
        with open(os.path.join(folder, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(svg(rows, palette, display_size or len(rows)))


if __name__ == "__main__":
    sprites = all_sprites()
    for name, (rows, _) in sprites.items():
        assert len(rows) == SIZE, f"{name} has {len(rows)} rows"
    write_all(sprites, os.path.join(HOME, "fellowship", "sprites"), AGENT_DISPLAY_SIZE)
    write_all(EMBLEMS, os.path.join(HOME, "realms", "emblems"))
    print("ok", len(sprites), "sprites,", len(EMBLEMS), "emblems", file=sys.stderr)
