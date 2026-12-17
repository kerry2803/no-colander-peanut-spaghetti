#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one recipe card (913 characters) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR overrides the output directory for local testing.
"""
import os
import pathlib

ENTRY = """No-Colander Peanut Spaghetti — 12 min, serves 1, one pan
Have: 90g spaghetti, 600ml water, 5g salt, 80g frozen peas, 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp vinegar, 1 tsp sugar, 1/2 tsp chilli flakes.
1. Spaghetti, water and salt in a wide pan, medium-high. Boil 9 minutes, stirring every 2 minutes so strands do not stick. No big pot, no colander.
2. Peas in for the last 2 minutes. By then most water is absorbed; about 80ml starchy liquid should remain.
3. Off heat. Add peanut butter, soy, vinegar, sugar and chilli straight to the pan. Toss 1 minute until the sauce turns glossy and coats every strand.
4. Too thick? Splash in hot kettle water 1 tbsp at a time. Eat now — it tightens as it cools.
Pro tip: cooking in 600ml instead of a litre concentrates the starch, so the peanut sauce emulsifies instead of sliding off. Off heat is non-negotiable: peanut butter scorches in seconds on a live burner."""


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read-back guard: the file the judge reads must be exactly this card,
    # inside the brief's 600-950 character band.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the recipe card"
    assert 600 <= len(written) <= 950, f"card length {len(written)} outside 600-950"


if __name__ == "__main__":
    main()
