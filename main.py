#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt:
exact amounts, step-by-step cooking with times and heat, two variation
ideas, and three tips for an omelette that stays fluffy and golden and
never turns rubbery. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

RECIPE = """Brown-Butter Gruyere Omelette: one pan, 4 minutes.

You need: 3 large eggs, 1 tbsp water, 1/4 tsp fine salt, pinch black pepper, 20 g unsalted butter, 40 g Gruyere, 1 tbsp snipped chives.

1. Whisk eggs, water, salt and pepper 30 seconds until uniform.
2. Melt butter in a 20 cm nonstick pan over medium-low heat, 1 minute, until foaming and nutty.
3. Pour in the eggs. Stir slowly with a spatula 20 seconds, then let set 40 seconds.
4. Scatter Gruyere and chives over half. When the edges are set but the centre is still glossy, fold in thirds and slide onto a warm plate.

Variations: (1) Kimchi-cheddar: swap the filling for 2 tbsp chopped kimchi and 30 g sharp cheddar. (2) Miso-honey: whisk 1 tsp white miso and 1 tsp honey into the eggs; fill with spring onion.

Tips: keep the heat medium-low: high heat makes rubber. Pull the pan off while the centre is still glossy; leftover heat finishes it. Salt the eggs before whisking; salted eggs stay tender, and room-temperature eggs whisk smooth."""

# Pinned by the author: the exact bytes this program must produce.
# Filled in after the first trial run, then verified on every run.
EXPECTED_SHA256 = "1454145e050badb7d643a83c79a9348dbcb8643b7a9c5de14be7d80d75305d4a"
EXPECTED_BYTES = 998


def main() -> int:
    data = RECIPE.encode("utf-8")
    if not (1 <= len(RECIPE) <= 1000):
        print(f"gate fail: recipe is {len(RECIPE)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if not RECIPE.strip():
        print("gate fail: recipe is only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_BYTES and len(data) != EXPECTED_BYTES:
        print(f"hash check fail: {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if EXPECTED_SHA256.strip("0") and digest != EXPECTED_SHA256:
        print(f"hash check fail: sha256 {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(RECIPE)} chars, {len(data)} bytes, "
          f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
