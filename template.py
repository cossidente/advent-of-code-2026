from pathlib import Path


def main() -> None:
    directory = Path(__file__).resolve().parent
    data = (directory / "input.txt").read_text(encoding="utf-8").splitlines()

    result = data

    (directory / "output.txt").write_text(str(result), encoding="utf-8")


if __name__ == "__main__":
    main()
