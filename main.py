from pathlib import Path

LINE = (
    "You work eighty hours a week so I can nap eighty-four: "
    "the math is finally a life choice I endorse."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
