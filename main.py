"""make.fun entry: a houseplant texts its owner after a week without water."""

import os

ENTRY = "Day seven without water. I’ve started photosynthesizing out of spite. My leaves aren’t drooping—they’re just bowing out of profound disappointment."

assert len(ENTRY) <= 240


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
