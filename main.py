"""One Word, One Username, One Reward.

Writes the entrant's own make.fun username -- one word, nothing else --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Stdlib only: the grader image has no third-party packages.
"""

import os

USERNAME = "golden-walrus-30"


def check_gate(text):
    """Self-check against the competition gate before writing.

    Gate: UTF-8 text of 1 to 30 characters, not only white space.
    Brief: a single word, no spaces, no padding, no gloss tacked on.
    """
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 30, "entry must be 1-30 characters, got %d" % len(text)
    assert text.strip() != "", "entry must not be only white space"
    assert text == text.strip(), "entry must have no padding"
    assert " " not in text, "entry must be a single word with no spaces"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    return True


def main():
    check_gate(USERNAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(USERNAME)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    assert written == USERNAME, "written entry differs from chosen text"


if __name__ == "__main__":
    main()
