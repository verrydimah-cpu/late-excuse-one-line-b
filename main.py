"""Write one absurdly specific excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — I followed a family of ducks across three intersections "
    "assuming they knew a shortcut, and by the time I doubted it, I was "
    "legally their uncle."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
