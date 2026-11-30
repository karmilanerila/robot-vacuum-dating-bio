"""Robot vacuum dating bio entry.

Writes a single original one-line dating-app bio to entry.txt.
Deterministic: the same line every run, no randomness, no network,
no non-stdlib dependencies.
"""

import os

BIO = (
    "I go in circles for hours, eat your crumbs, and once swallowed "
    "a sock whole. My only red flag: I'd do it again."
)


def main():
    # Gate mirror: the sealed scorer requires UTF-8 text of 1 to 160
    # characters, not only white space, on a single line.
    text = BIO.strip()
    assert text and not text.isspace(), "bio must not be blank"
    assert "\n" not in text and "\r" not in text, "bio must be one line"
    assert 1 <= len(text) <= 160, "bio must be 1-160 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
