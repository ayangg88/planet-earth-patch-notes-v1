"""Write the make.fun patch note to the configured output directory."""

import os


TEXT = "Deprecated: shouting into the void. The void now returns a 404 and a polite suggestion to journal instead."


def main():
    """Write the patch note without appending a newline."""
    assert 1 <= len(TEXT) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(TEXT)


if __name__ == "__main__":
    main()
