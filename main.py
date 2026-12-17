"""Write the one-line 2030 prediction entry to /output/entry.txt.

Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
The selected line (see NOTES.md for the candidate scoring) is
104 characters, a single line with no trailing newline.
"""

import os

ENTRY = 'By 2030, my houseplant will text me "I\'m thirsty," and my teenager will reply "same" from the next room.'


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
