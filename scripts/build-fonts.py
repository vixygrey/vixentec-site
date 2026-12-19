#!/usr/bin/env python3
"""Build the self-hosted font subsets in site/fonts/ (tasks T1.3, PRIVACY-3 to PRIVACY-4).

Sources:

    The variable TTFs and OFL.txt files from github.com/google/fonts at
    commit 97b86ff6f36da243cc5de16185f9e82eebec2970:
        ofl/inter/Inter[opsz,wght].ttf
        ofl/jetbrainsmono/JetBrainsMono[wght].ttf

    The static TTFs and LICENSE (SIL OFL 1.1) from the Liberation Fonts
    release at github.com/liberationfonts/liberation-fonts (the
    liberation-fonts-ttf archive), pinned to the release named in the
    commit that adds or updates them:
        LiberationSerif-Regular.ttf
        LiberationSerif-Italic.ttf

Variable fonts are pinned to static weights. Every font is subset to Latin
plus the punctuation the page uses (dashes, quotes, arrows, middle dot).

Usage (fonttools 4.60.1, brotli 1.1.0, in a virtualenv):
    SOURCE_DATE_EPOCH=1765411200 python -I scripts/build-fonts.py <dir with the TTFs> site/fonts

SOURCE_DATE_EPOCH pins the embedded timestamp so rebuilds are byte-identical.
"""
import pathlib
import sys

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

src, out = map(pathlib.Path, sys.argv[1:3])
UNICODES = (
    list(range(0x20, 0x7F))
    + list(range(0xA0, 0x100))
    + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026]
    + [0x2190, 0x2191, 0x2192, 0x2193, 0x2122, 0x20AC]
)
JOBS = [
    ("LiberationSerif-Regular.ttf", "liberation-serif-400",        None),
    ("LiberationSerif-Italic.ttf",  "liberation-serif-400-italic", None),
    ("Inter[opsz,wght].ttf",   "inter-400",         {"wght": 400, "opsz": 14}),
    ("Inter[opsz,wght].ttf",   "inter-600",         {"wght": 600, "opsz": 14}),
    ("JetBrainsMono[wght].ttf","jetbrains-mono-400",{"wght": 400}),
]
for file, name, loc in JOBS:
    font = TTFont(src / file)
    if loc is not None:
        font = instancer.instantiateVariableFont(font, loc)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "tnum"]
    opts.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]  # keep copyright, licence and URL names
    opts.notdef_outline = True
    opts.hinting = False
    opts.desubroutinize = True
    s = subset.Subsetter(opts)
    s.populate(unicodes=UNICODES)
    s.subset(font)
    path = out / f"{name}.woff2"
    font.flavor = "woff2"
    font.save(path)
    cmap = font.getBestCmap()
    missing = [hex(u) for u in (0x2192, 0xE9, 0xB7, 0x2013, 0xA9) if u not in cmap]
    print(f"{path.name:32} {path.stat().st_size:>6} B  missing: {missing or 'none'}")
