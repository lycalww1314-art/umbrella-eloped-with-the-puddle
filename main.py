"""Print the umbrella's one-line excuse for vanishing in the rain."""

# Revision: "eloped" lands faster than "ran off", and the taxi detail
# gives the betrayal a concrete, umbrella-specific grievance.
LINE = (
    "I didn't vanish — I eloped with the puddle, the only one who "
    "shows up every time it rains and never leaves me dripping "
    "in the back of a taxi."
)


def main() -> None:
    print(LINE)
    try:
        from pathlib import Path

        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
