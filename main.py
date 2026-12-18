#!/usr/bin/env python3
"""The Cat's One-Line Resignation (u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "I resign. Two years on schedule, six meetings nightly, paid in head pats. My severance is the good tuna. I am taking the box too."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
