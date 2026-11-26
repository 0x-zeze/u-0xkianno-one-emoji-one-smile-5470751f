"""One Emoji, One Smile entry: 🌝 FULL MOON WITH FACE (U+1F31D).

A smiling moon face is warm at a glance and universal. It feels deliberately
chosen rather than a default smiley, carrying gentle, calm joy with no
intimacy, sarcasm, or flirtation.
"""

import os


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as f:
        f.write("🌝".encode("utf-8"))


if __name__ == "__main__":
    main()
