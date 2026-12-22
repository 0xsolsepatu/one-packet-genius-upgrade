#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes exactly one sentence (at most 180 characters) naming the single
best upgrade for a packet of instant noodles to /output/entry.txt.

The sentence is chosen deterministically: each candidate upgrade below is
scored by hand on the three qualities a chef would weigh, in order --
deliciousness first, then practicality for a home cook, then vivid
sensory detail -- and the highest weighted total wins. No randomness, no
network, no input: every run writes the same sentence.
"""

import os
import sys

# Each candidate: (sentence, deliciousness, practicality, vividness).
# Scores are 0-10, judged for an ordinary home cook with a normal pantry.
CANDIDATES = [
    (
        "Stir in one spoonful of chili crisp and the broth turns "
        "brick-red and glossy, crackling with fried garlic, chilli "
        "flakes, and a Sichuan-pepper tingle on every strand.",
        9, 9, 10,
    ),
    (
        "Crown it with a six-and-a-half-minute egg, split so its "
        "molten amber yolk floods the broth and turns every slurp "
        "silky, rich, and unmistakably ramen-shop.",
        10, 8, 10,
    ),
    (
        "Whisk a spoonful of Kewpie mayo into the hot broth and it "
        "emulsifies into a pale, silky cream that coats each noodle "
        "with rich, tangy, ramen-shop depth.",
        9, 8, 8,
    ),
    (
        "Lay one slice of American cheese over the steaming noodles "
        "and it melts into a glossy, salty cream that makes the "
        "spicy broth taste scandalously rich.",
        8, 10, 8,
    ),
    (
        "Finish with a spoonful of black garlic oil and dark, sweet, "
        "smoky ribbons swirl through the broth, making the whole bowl "
        "smell like a Tokyo ramen counter.",
        9, 6, 9,
    ),
    (
        "Drain most of the water and toss the noodles in their own "
        "seasoning until glossy, so every strand tastes concentrated, "
        "springy, and sauce-coated, not soupy.",
        7, 10, 7,
    ),
    (
        "Whisk a spoonful of white miso into the broth and the watery "
        "soup turns cloudy and fermented-deep, clinging to the "
        "noodles like a ramen bar's own.",
        8, 7, 7,
    ),
    (
        "Stir in a spoonful of peanut butter and the broth goes "
        "creamy and nutty, coating every strand in a rich, savoury "
        "sauce that begs for one more slurp.",
        8, 9, 7,
    ),
]

# Deliciousness outweighs practicality, which outweighs vivid detail.
WEIGHTS = (5, 3, 2)
MAX_CHARS = 180


def score(candidate):
    """Weighted total for one (sentence, delicious, practical, vivid)."""
    _, delicious, practical, vivid = candidate
    return (
        delicious * WEIGHTS[0]
        + practical * WEIGHTS[1]
        + vivid * WEIGHTS[2]
    )


def validate(sentence):
    """Raise ValueError unless the sentence fits the competition gate."""
    if not sentence.strip():
        raise ValueError("sentence is empty")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} chars, over {MAX_CHARS}"
        )
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a full stop")
    body = sentence[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    sentence.encode("utf-8")  # gate requires UTF-8 text
    return sentence


def best_sentence():
    """Return the highest-scoring candidate, ties broken by list order."""
    ranked = sorted(
        enumerate(CANDIDATES),
        key=lambda pair: (-score(pair[1]), pair[0]),
    )
    return validate(ranked[0][1][0])


def output_path():
    """Where the harness expects the entry; overridable for local tests."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    sentence = best_sentence()
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
