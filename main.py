"""Write one Monday-morning commit message to the output file.

Joke structure (3 beats): SETUP "the deploy succeeded Friday" (good news,
Friday deploy went fine) -> TURN "the rollback succeeded Monday at 9am"
(the rescue also succeeded, on Monday morning) -> PUNCH "both were the same
commit" (the rollback re-deployed the very commit that broke prod: the fix
was the bug). No stock excuse: no "worked on my machine", no Friday-deploy
blame, no Kevin's laptop.
"""

import os

# Beat 1: the Friday deploy, reported as a success.
SETUP = "the deploy succeeded Friday"
# Beat 2: the Monday-morning rollback, also reported as a success.
TURN = "the rollback succeeded Monday at 9am"
# Beat 3: the reversal — both operations applied the same commit.
PUNCH = "both were the same commit"

LINE = "fix: " + SETUP + ", " + TURN + ", and " + PUNCH


def main():
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip() == text and "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
