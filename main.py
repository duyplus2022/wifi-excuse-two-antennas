"""Write a one-line Wi-Fi excuse to entry.txt in the output directory."""

import os

ENTRY = "Your cat fell asleep across both my antennas; I blinked amber and let your signal die rather than wake the only creature here who touches me without a paperclip."


def main():
    """Create the output directory if needed and write the entry as UTF-8.

    The file holds exactly one line with no trailing newline.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
