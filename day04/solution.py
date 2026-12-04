import argparse
from pathlib import Path


def parse(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()

def find_smallest_period(s: str):
    n = len(s)
    for period in range(1, n + 1):
        char_set = [set() for _ in range(period)]
        valid = True
        for i in range(n):
            char_set[i%period].add(s[i])
            if len(char_set[i%period]) > 2 or len(char_set[i%period]) == 2 and not '?' in char_set[i%period]:
                valid = False
                break
        if valid:
            return period
    return 0

def part1(data: list[str]) -> list[str]:
    total_instructions = 0
    for s in data:
        total_instructions += find_smallest_period(s)
    print(total_instructions)
    return total_instructions


def part2(data: list[str]) -> list[str]:
    s = ''.join(data)
    return find_smallest_period(s)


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
