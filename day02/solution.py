import argparse
from pathlib import Path


def parse(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def calculate_travel(data: str) -> int:
    order = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    travel = 0
    current = 0

    for instruction in data:
        if order[instruction] > current:
            travel += order[instruction] - current
        else:
            travel += 6 - (current - order[instruction])

        current = order[instruction]

    return travel


def part1(data: str) -> int:
    return calculate_travel(data)


def part2(data: str) -> int:
    return calculate_travel(data)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("part", choices=("1", "2"), nargs="?", help="part to run")
    part = parser.parse_args().part
    directory = Path(__file__).resolve().parent

    if part is None or part == "1":
        result = part1(parse(directory / "input1.txt"))
        (directory / "output1.txt").write_text(str(result), encoding="utf-8")

    if part is None or part == "2":
        result = part2(parse(directory / "input2.txt"))
        print(result)
        (directory / "output2.txt").write_text(str(result), encoding="utf-8")


if __name__ == "__main__":
    main()
