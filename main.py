"""Indonesia in One Line: write the entry line to /output/entry.txt."""

import os

TEXT = (
    "Come to Indonesia for dawn in Yogyakarta, "
    "where a grandmother ladles sweet gudeg over steaming rice, "
    "gamelan drifts through the mist, "
    "Borobudur's stone bells wait above the palms, "
    "and she presses warm bananas into your hand "
    "before your becak turns the corner. Book the flight."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
