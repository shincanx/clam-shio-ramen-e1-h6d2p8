#!/usr/bin/env python3
"""Clam-Liquor Ice Cube Shio: a one-line ramen built around a frozen trick.

The design problem in a single-line recipe is density: every clause has to
carry a quantity, a timing, or a technique, because there is no room for a
separate ingredient list or a second paragraph of method. This entry solves
that by making the broth do double duty. The clams are not just a topping;
their cooking liquor becomes the base of the soup, so the seafood flavour
is structural rather than decorative, the way a dashi carries a shio bowl
without any tare-heavy masking.

Sequence matters more than richness here. Clams give up their liquor fast
and turn rubbery if they sit in hot broth, so they are cooked briefly,
lifted out, and only returned as a topping at the end. Kombu steeps after
straining, off a rolling boil, because kombu boiled hard turns bitter and
slimy; a quiet steep pulls glutamates into the clam liquor and rounds the
sharp, briny edge into something closer to a clear consomme. White soy
(shiro shoyu) seasons without darkening the broth, keeping the bowl pale
and letting the clam sweetness stay in front, while a small measured salt
addition lifts the finish the way a pinch of salt lifts melon.

The memorable trick is the frozen cube of reserved clam liquor. Ordinary
ice would cool and dilute the bowl as it melts, which is exactly what a
delicate shio broth cannot afford. A cube frozen from the same liquor
does the opposite: it chills the first sips to a temperature where the
brine reads cleanly, then melts into more of itself, so the last third of
the bowl tastes deeper than the first instead of weaker. It is the ramen
equivalent of serving a drink over a frozen sphere of its own mixer.

Lemon is the final correction, not a garnish. A little acid at the surface
keeps the clam fat and kombu umami from flattening into one note, and it
makes the salt taste brighter without adding more of it. The noodle timing
is deliberately short because thin noodles keep cooking in hot broth while
the cube melts; pulling them early is what keeps the bite alive until the
bowl is finished.

This program is intentionally tiny: standard library only, no network, no
input files. It writes exactly one line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR, falling back to the current directory when
that variable is unset, so the grader and a local run behave identically.
"""

import os

# The entry text is kept as one literal so the printed recipe, the file on
# disk, and the judged line can never drift apart through string building.
ENTRY = "Simmer 200g clams in 600ml water+sake 4min, strain, steep kombu 10min, add 1½tbsp white soy+½tsp salt, boil 120g noodles 2min, top clams/lemon, add clam-liquor ice cube: broth deepens, not weakens."


def main():
    """Write the single-line recipe to entry.txt in the output directory."""
    # MAKEFUN_OUTPUT_DIR is where the grader collects the entry; creating
    # it if needed keeps a bare local run from failing on a missing folder.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One line plus a trailing newline: exactly the recipe, nothing else,
    # encoded as UTF-8 so the fraction glyphs survive the round trip.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
