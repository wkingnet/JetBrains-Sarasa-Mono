import os
import sys

import fontforge


FONT_NAME = "JetBrains-Sarasa-Mono-Nerd"
FONT_PATH = sys.argv[1]
font = fontforge.open(FONT_PATH)
name_entries = {
    "Family",
    "SubFamily",
    "Fullname",
    "PostScriptName",
    "Preferred Family",
    "Preferred Styles",
    "Compatible Full",
    "WWS Family",
    "WWS Subfamily",
}

font.familyname = FONT_NAME
font.fontname = FONT_NAME + "-Regular"
font.fullname = FONT_NAME + " Regular"
font.sfnt_names = [
    entry for entry in font.sfnt_names if entry[1] not in name_entries
] + [
    ("English (US)", "Family", FONT_NAME),
    ("English (US)", "SubFamily", "Regular"),
    ("English (US)", "Fullname", FONT_NAME + " Regular"),
    ("English (US)", "PostScriptName", FONT_NAME + "-Regular"),
    ("English (US)", "Preferred Family", FONT_NAME),
    ("English (US)", "Preferred Styles", "Regular"),
    ("English (US)", "Compatible Full", FONT_NAME + " Regular"),
    ("English (US)", "WWS Family", FONT_NAME),
    ("English (US)", "WWS Subfamily", "Regular"),
]

temporary_path = FONT_PATH + ".renamed.ttf"
font.generate(temporary_path)
font.close()
os.replace(temporary_path, FONT_PATH)
