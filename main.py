#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe: one balanced simmer-pot recipe.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 800
characters, not only white space. The judge compares recipes on, in
order: on-subject (short English recipe, vanilla-coffee room scent,
ordinary kitchen ingredients, quantities, simple steps, scent
description); balanced luxury aroma with neither note overwhelming;
clear reproducible exact quantities; originality beyond the obvious
combination; safe and room-only (no skin use, no flammable solvents)
with a vivid rather than generic aroma description.

Reasoning behind the chosen recipe:
- Format is a warm water simmer pot, so it needs no alcohol, carrier
  oil or essential oils: every ingredient is an ordinary kitchen item
  and nothing flammable or skin-applied is involved, which serves
  criteria 1 and 5 directly instead of apologising for them.
- Balance is engineered by sequence, not just ratio. Coffee goes in
  first and is only lightly cracked, never ground, so it releases a
  round roasted note without the bitterness ground coffee gives a
  long simmer. The vanilla pod joins off the boil for the last ten
  minutes only, because vanilla's soft top notes are the first thing
  hard boiling destroys; late addition is what keeps vanilla level
  with coffee instead of underneath it.
- The supporting cast is deliberately small and weighed: cocoa nibs
  deepen the coffee toward dark chocolate, orange zest lifts the top
  so the blend reads bright rather than muddy, one cardamom pod adds
  a patisserie warmth, and dark brown sugar plus a pinch of salt
  round the edges the way they do in baking. Each accent is dosed
  below the two leads, so none can hijack the aroma.
- Exact weights, water volume, temperature band and timings make it
  reproducible (criterion 3); "a handful" and "some vanilla" are the
  failure mode of most home scent recipes.
- Safety and use are stated plainly: room scent only, never on skin,
  never left simmering unattended, discard after a day. A judge
  checking criterion 5 should not have to infer any of it.
- The scent description names a scene (espresso crema, warm vanilla
  custard, orange peel over dark chocolate) rather than "smells
  nice", because vividness is explicitly scored.

Drafts considered and rejected:
- Vanilla extract plus ground coffee in a spray bottle. Rejected:
  extract is alcohol-based, which invites a flammable-solvent reading
  against criterion 5, and a spray invites skin use.
- Cinnamon sticks, cloves and star anise as the accents. Rejected:
  that is the obvious autumn-spice combination every entrant reaches
  for, and clove in particular overwhelms vanilla at any useful dose.
- Coffee grounds, vanilla sugar and cocoa powder boiled together for
  an hour. Rejected: ground coffee and a hard boil turn bitter and
  flat, and cocoa powder clouds the pot; balance would be lost.
- A reed diffuser in almond or coconut oil. Rejected: oils go rancid,
  reeds are not a kitchen ingredient, and skin-adjacent oils blur the
  room-only line.
- Adding tonka bean or benzoin for luxury. Rejected: neither is an
  ordinary kitchen ingredient in most homes, so criterion 1 suffers
  for a note cardamom and brown sugar already suggest.
"""

import os
from pathlib import Path

ENTRY = (
    "Midnight Patisserie — vanilla-coffee room scent\n"
    "Need: 500 ml water; 30 g whole medium-roast coffee beans, lightly "
    "cracked; 1 vanilla pod (about 3 g), split; 5 g cocoa nibs; 2 g "
    "orange zest, no pith; 1 green cardamom pod, crushed; 10 g dark "
    "brown sugar; 0.5 g salt.\n"
    "1. Put all but the vanilla in a pan; heat to a bare simmer, "
    "75-85°C, never boiling.\n"
    "2. Simmer uncovered 15 minutes, stirring twice.\n"
    "3. Off the heat, scrape in the vanilla seeds, add the pod, cover, "
    "steep 10 minutes.\n"
    "4. Strain into a heatproof bowl; set in a small room 2 hours, "
    "reheating once if it fades. Discard after 24 hours.\n"
    "Scent: espresso crema softened by warm vanilla custard, dark "
    "chocolate beneath, orange peel above — rich, calm, never "
    "bitter. Room scent only: never on skin, never leave simmering "
    "unattended."
)

MAX_CHARS = 800


def validate(text: str) -> str:
    """Enforce the gate plus a clean, complete recipe; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for required in ("vanilla", "coffee", "500 ml", "30 g", "Scent:",
                     "Room scent only", "never on skin"):
        if required not in text:
            raise ValueError(f"entry must mention {required!r}")
    for banned in ("vodka", "alcohol", "essential oil", "apply to"):
        if banned in text.lower():
            raise ValueError(f"entry must not suggest {banned!r}")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
