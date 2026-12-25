"""Write the one-line review of 2026 to the output entry file."""

import os

LINE = (
    "2026: a slow-burn drama where the hero's biggest plot twist was finding "
    "the charger already plugged in, rated three stars for effort and one "
    "for remembering why he walked into rooms."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
