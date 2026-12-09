import argparse
from pathlib import Path


def parse(path: Path) -> list[list[str]]:
    data = path.read_text(encoding="utf-8").splitlines()
    return [list(line) for line in data]

TRACES = {
    '|': [(-1, 0), (1, 0)],
    '-': [(0, -1), (0, 1)],
    'F': [(1, 0), (0, 1)],
    '7': [(1, 0), (0, -1)],
    'L': [(-1, 0), (0, 1)],
    'J': [(-1, 0), (0, -1)]
}

DIRS = (
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
)

MICROSECONDS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def position_factor(i, j):
    return (1 + i + j*1000)

def opposite(dx, dy):
    return -dx, -dy

def possible_traces(i, j, matrix):
    n, m = len(matrix), len(matrix[0])
    candidates = []

    for shape, dirs in TRACES.items():
        valid = True
        for dx, dy in DIRS:
            ni, nj = i + dx, j + dy
            wants_connection = (dx, dy) in dirs
            if not (0 <= ni < n and 0 <= nj < m):
                if wants_connection:
                    valid = False
                    break
                continue

            cell = matrix[ni][nj]

            if cell == "#":
                if wants_connection:
                    valid = False
                    break
                continue

            if cell in TRACES:
                neighbor_connects = opposite(dx, dy) in TRACES[cell]

                if wants_connection and not neighbor_connects:
                    valid = False
                    break

                if not wants_connection and neighbor_connects:
                    valid = False
                    break

        if valid:
            candidates.append(shape)

    return candidates



def part1(matrix: list[list[str]]) -> list[list[str]]:
    changed = True
    n, m = len(matrix), len(matrix[0])
    while changed:
        changed = False
        for i in range(n):
            for j in range(m):
                if matrix[i][j] != ".":
                    continue

                candidates = possible_traces(i, j, matrix)

                if len(candidates) == 1:
                    matrix[i][j] = candidates[0]
                    changed = True
    res = 0
    for i in range(n):
        for j in range(m):
            if matrix[i][j] in MICROSECONDS:
                res += MICROSECONDS[matrix[i][j]] * position_factor(i, j)
    print(res)        
    return res


def part2(data: list[list[str]]) -> list[list[str]]:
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
