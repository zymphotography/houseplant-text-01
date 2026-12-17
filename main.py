"""One-line complaint from a neglected houseplant, draft.

The plant has been dry for a week; the funniest revenge available to
something rooted in a pot is gossip. Draft wording below, will tighten.
"""

# Colon makes it read like a text message timestamped by suffering;
# "I've" keeps it inside the 160-character gate with room to spare.
LINE = "Day seven without water: I've started telling the cactus your secrets."


def main() -> None:
    assert len(LINE) <= 160
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
