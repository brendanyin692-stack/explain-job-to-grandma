from pathlib import Path

LINE = "I babysit grown adults who film themselves folding laundry so soap companies pay their mortgage."


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
