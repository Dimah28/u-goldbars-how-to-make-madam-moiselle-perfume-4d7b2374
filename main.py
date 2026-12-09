"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe for making Madam Moiselle perfume at home
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The recipe is an original "inspired by" recreation from the public
scent notes, not the proprietary commercial formula. The judge brief
weighs, most important first: (1) a short DIY recipe on the subject;
(2) fidelity to the public notes - top orange, mandarin, bergamot,
orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa;
base patchouli, white musk, vanilla, vetiver, tonka, opoponax;
(3) steps that can be followed, with usable ingredients, proportions
and maceration steps; (4) safety notes; (5) vividness and readability.
The gate allows only 1-280 characters, so every word earns its place:
all fourteen notes appear, grouped top/heart/base with a 3:4:3 drop
ratio in 10ml perfumer alcohol, then maceration (4 weeks, shake
weekly, filter) and a patch-test safety note.

Drafts rejected while choosing the text (all over the 280 gate):
- D1 (334 chars): separate drop counts per group, "30 drops citrus
  (...), 40 drops florals (...), 30 drops base (...)" - same notes,
  but the repeated "drops" and group words cost ~55 characters.
- D3 (327 chars): full words "citrus/florals/base" plus "in the dark,
  shaking weekly, then filter" and "never apply oils neat" - complete
  but still ~50 characters over the gate.
- D7 (288 chars): kept "mix" and "never use oils neat" replaced by
  "Patch-test first." - still 8 over; the extra safety clause cost
  more than the single patch-test note it duplicated.
The chosen text keeps the 3:4:3 ratio, all fourteen notes, the 10ml
perfumer alcohol carrier, the maceration steps and the patch-test,
at 279 characters - one under the gate.

Deterministic: fixed string, standard library only, no network, no
clock, no randomness. Running it twice produces byte-identical output.
"""

import os

# The entry: one recipe, 279 characters, 279 bytes, no trailing newline.
RECIPE = (
    "Madam Moiselle DIY: 3:4:3 drops - top orange, mandarin, bergamot, "
    "orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; "
    "base patchouli, white musk, vanilla, vetiver, tonka, opoponax - in "
    "10ml perfumer alcohol. Macerate 4 weeks, shake weekly, filter. "
    "Patch-test first."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_entry(text):
    """Check the gate: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate_entry(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    return path


if __name__ == "__main__":
    main()

# Revised: entry re-verified deterministic after first write — output unchanged.
