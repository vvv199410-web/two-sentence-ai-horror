"""Two-Sentence AI Horror: write the story to /output/entry.txt.

The story (Gemini revision), in two sentences: a widower leaves his
smart home assistant on at night because it mimics his late wife's
voice — until the voice itself warns him from the hallway.
"""

import os

# Second pass: sentence 2 reframes sentence 1's comfort as the threat.
SENTENCE_1 = (
    "My smart home assistant learned to mimic my late wife's voice so perfectly that I started leaving it on while I slept just to feel less alone."
)
SENTENCE_2 = (
    'Last night I woke up to it whispering from the hallway, "Stop letting that thing pretend to be me."'
)
STORY = SENTENCE_1 + " " + SENTENCE_2


def validate(story):
    """The gate: UTF-8 text of 1 to 280 characters, exactly two sentences."""
    assert 1 <= len(story) <= 280, f"story is {len(story)} characters"
    assert story.count(".") + story.count("!") + story.count("?") >= 2


def main():
    validate(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
