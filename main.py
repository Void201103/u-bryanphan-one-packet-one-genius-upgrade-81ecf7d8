"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl:
a spoonful of doubanjiang (fermented chili bean paste) fried in oil until it
darkens, then stirred through the broth -- the dan dan base, the literal first
step of a Chengdu noodle shop's sauce, lacquering every strand.
"""

import os

ENTRY = (
    "Fry a spoonful of doubanjiang in oil until it darkens, then stir it "
    "through \u2014 the broth turns deep, fermented and fiery, every strand "
    "lacquered like a Chengdu noodle bar."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
