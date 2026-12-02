import argparse
from collections import defaultdict
from pathlib import Path

from numpy import prod


def parse(path: Path) -> list[int]:
    return [int(line) for line in path.read_text(encoding="utf-8").splitlines()]


def frequency_product(data: list[int], *, reverse: bool):
    freqs = defaultdict(int)
    for num in data:
        freqs[num] += 1

    three_most_common = sorted(freqs.items(), key=lambda x: x[1], reverse=reverse)[:3]
    keys = [key for key, _ in three_most_common]
    return prod(keys)


def part1(data: list[int]):
    return frequency_product(data, reverse=True)


def part2(data: list[int]):
    return frequency_product(data, reverse=False)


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
