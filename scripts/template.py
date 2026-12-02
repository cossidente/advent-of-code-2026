import argparse
from pathlib import Path


def parse(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def part1(data: list[str]) -> list[str]:
    return data


def part2(data: list[str]) -> list[str]:
    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("part", choices=("1", "2"), nargs="?", help="part to run")
    part = parser.parse_args().part
    directory = Path(__file__).resolve().parent
    data = parse(directory / "input.txt")

    if part is None or part == "1":
        result = part1(data)
        (directory / "output1.txt").write_text(str(result), encoding="utf-8")

    if part is None or part == "2":
        result = part2(data)
        (directory / "output2.txt").write_text(str(result), encoding="utf-8")


if __name__ == "__main__":
    main()
