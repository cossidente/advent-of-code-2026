import argparse
from collections import deque
from pathlib import Path


def parse(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def part1(data: list[str]) -> list[str]:
    n, m = len(data), len(data[0])
    max_sq_size = min(n, m)
    trees = set()
    squares = 0
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                trees.add((i, j))

    for tree in trees:
        r, c = tree
        for side in range(1, max_sq_size):
            if (
                (r + side, c) in trees and
                (r, c + side) in trees and
                (r + side, c + side) in trees
            ):
                squares += 1

    print(squares)
    return squares

def part2(data: list[str]) -> list[str]:
    n, m = len(data), len(data[0])
    max_sq_size = min(n, m)
    trees = set()
    squares = set()
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                trees.add((i, j))

    for r, c in trees:
        for dx in range(max_sq_size):
            for dy in range(max_sq_size):

                if dx == 0 and dy == 0:
                    continue

                p1 = (r + dx, c + dy)
                p2 = (r - dy, c + dx)
                p3 = (r + dx - dy, c + dy + dx)

                if p1 in trees and p2 in trees and p3 in trees:
                    squares.add(tuple(sorted(((r, c), p1, p2, p3))))

    print(len(squares))
    return len(squares)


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
