#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping — make.fun entry.
Writes one line of at most 200 characters, in the Wi-Fi's own voice,
to /output/entry.txt and prints it.
"""
import pathlib

TEXT = "Sorry, I dropped you: 47 devices, your neighbour's microwave, and one haunted printer were all screaming my name at once."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
