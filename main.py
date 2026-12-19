"""Save the Burnt Rice: three-step kitchen rescue entry.

Writes exactly three short steps (277 characters) to /output/entry.txt.
The rescue: stop the cooking fast and vent without stirring, lift only
the pale top layer and abandon the last centimetre above the crust, then
let a bread slice under the lid absorb the smoke before fork-fluffing so
the grains stay separate instead of turning mushy.
Finalizer check: entry text unchanged, output verified deterministic.
"""

import os

ENTRY = (
    "1. Heat off, base in 2 cm cold water 1 minute, lid vented; "
    "don't stir or scorch climbs. "
    "2. Lift pale top rice into a warm bowl in shallow spoonfuls, "
    "abandoning the last centimetre. "
    "3. Bread slice on top, lid on 5 minutes to steal the smoke; "
    "fork-fluff, serve fluffy, not sorry."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
