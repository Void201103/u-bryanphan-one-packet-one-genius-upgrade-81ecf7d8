"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl:
a spoonful of doubanjiang (fermented chili bean paste) fried in oil until it
darkens, then stirred through the broth -- the dan dan base, the literal first
step of a Chengdu noodle shop's sauce, lacquering every strand.
"""

import hashlib
import os

ENTRY = (
    "Fry a spoonful of doubanjiang in oil until it darkens, then stir it "
    "through \u2014 the broth turns deep, fermented and fiery, every strand "
    "lacquered like a Chengdu noodle bar."
)

# Pinned sha256 of ENTRY (the exact bytes written to /output/entry.txt).
# Guards against accidental edits to the entry text: if ENTRY ever changes,
# the self-check in main() fails loudly instead of silently submitting a
# different sentence.
ENTRY_SHA256 = (
    "c5ed2dbe4bfa6d447780e8512d07e755611a1ed5aa28ee48c2fd88023ce764f0"
)


def main() -> None:
    # Self-check: the entry text must hash to the pinned value before
    # anything is written, so a stray edit can never change the submission.
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    assert digest == ENTRY_SHA256, f"ENTRY changed: sha256 {digest}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
