#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — variant C (INTERNET lane).

Concept: the like-check. Nobody checks who liked their post to count the
likes; they check whether the one person the post was really for saw it.
"""

import os
import shutil

# v6 (final): "check" is the everyday verb; parallel "you check ... you
# check" makes it repeatable from memory. 106 chars, one sentence.
SENTENCE = "You don't check your likes to count them, you check whether the one person you posted it for even noticed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    try:
        shutil.copy("/output/entry.txt", "entry.txt")
    except Exception:
        pass


if __name__ == "__main__":
    main()
