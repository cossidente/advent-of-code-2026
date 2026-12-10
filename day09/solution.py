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


def fill_obvious_positions(matrix: list[list[str]]) -> None:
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


def part1(matrix: list[list[str]]) -> int:
    fill_obvious_positions(matrix)
    n, m = len(matrix), len(matrix[0])
    res = 0
    for i in range(n):
        for j in range(m):
            if matrix[i][j] in MICROSECONDS:
                res += MICROSECONDS[matrix[i][j]] * position_factor(i, j)
    print(res)        
    return res

def is_compatible(trace_a: str, trace_b: str, dx: int, dy: int) -> bool:
    connects_a = (dx, dy) in TRACES[trace_a]
    connects_b = opposite(dx, dy) in TRACES[trace_b]
    return connects_a == connects_b

def propagate(
    matrix: list[list[str]],
    domains: dict[tuple[int, int], set[str]],
) -> bool:
    while True:
        changed = False
        for (i, j), candidates in list(domains.items()):
            valid = set(possible_traces(i, j, matrix))
            for dx, dy in DIRS:
                neighbor = (i + dx, j + dy)
                if neighbor in domains:
                    valid = {
                        trace
                        for trace in valid
                        if any(
                            is_compatible(trace, other, dx, dy)
                            for other in domains[neighbor]
                        )
                    }

            if not valid:
                return False
            if valid != candidates:
                domains[(i, j)] = valid
                changed = True
            if len(valid) == 1:
                matrix[i][j] = next(iter(valid))
                del domains[(i, j)]
                changed = True

        if not changed:
            return True


def is_single_circuit(matrix: list[list[str]]) -> bool:
    pipes = {
        (i, j)
        for i, row in enumerate(matrix)
        for j, cell in enumerate(row)
        if cell in TRACES
    }
    if not pipes:
        return False

    for i, j in pipes:
        for dx, dy in TRACES[matrix[i][j]]:
            ni, nj = i + dx, j + dy
            if (ni, nj) not in pipes:
                return False
            if opposite(dx, dy) not in TRACES[matrix[ni][nj]]:
                return False

    start = next(iter(pipes))
    visited = {start}
    stack = [start]
    while stack:
        i, j = stack.pop()
        for dx, dy in TRACES[matrix[i][j]]:
            neighbor = (i + dx, j + dy)
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return visited == pipes


def has_closed_circuit(
    matrix: list[list[str]],
    domains: dict[tuple[int, int], set[str]],
) -> bool:
    if not domains:
        return False

    pipes = {
        (i, j)
        for i, row in enumerate(matrix)
        for j, cell in enumerate(row)
        if cell in TRACES
    }
    visited = set()

    for start in pipes:
        if start in visited:
            continue

        component = {start}
        stack = [start]
        visited.add(start)
        closed = True
        while stack:
            i, j = stack.pop()
            for dx, dy in TRACES[matrix[i][j]]:
                neighbor = (i + dx, j + dy)
                if neighbor in domains:
                    closed = False
                elif (
                    neighbor in pipes
                    and opposite(dx, dy) in TRACES[matrix[neighbor[0]][neighbor[1]]]
                ):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        component.add(neighbor)
                        stack.append(neighbor)
                else:
                    closed = False

        if closed:
            return True

    return False


def solve(
    matrix: list[list[str]],
    domains: dict[tuple[int, int], set[str]],
) -> list[list[str]] | None:
    if not propagate(matrix, domains):
        return None
    if has_closed_circuit(matrix, domains):
        return None
    if not domains:
        return matrix if is_single_circuit(matrix) else None

    position, candidates = min(domains.items(), key=lambda item: len(item[1]))
    i, j = position
    for candidate in sorted(candidates):
        next_matrix = [row.copy() for row in matrix]
        next_domains = {pos: options.copy() for pos, options in domains.items()}
        next_matrix[i][j] = candidate
        del next_domains[position]
        solution = solve(next_matrix, next_domains)
        if solution is not None:
            return solution
    return None

def part2(matrix: list[list[str]]) -> int:
    fill_obvious_positions(matrix)
    n, m = len(matrix), len(matrix[0])
    domains = {}
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == ".":
                domains[(i, j)] = set(possible_traces(i, j, matrix))
    
    solution = solve(matrix, domains)
    if solution is None:
        raise ValueError("No valid pipe arrangement found")
    matrix = solution


    res = 0
    for i in range(n):
        for j in range(m):
            if matrix[i][j] in MICROSECONDS:
                res += MICROSECONDS[matrix[i][j]] * position_factor(i, j)
    print(res) 
    return res
    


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
