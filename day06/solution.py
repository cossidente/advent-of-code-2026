import argparse
from collections import defaultdict
from math import isqrt, sqrt
from pathlib import Path
import numpy as np

def parse(path: Path) -> list[str]:
    data = path.read_text(encoding="utf-8").splitlines()
    adj = defaultdict(list)
    for row in data:
        origin, destinations = row.split("-")
        for light in destinations.split(","):
            adj[origin].append(light)
            adj[light].append(origin)
    return adj

def build_matrix(adj: dict[list]) -> list[list]:
    N = isqrt(len(adj))
    corner_light = next(u for u, vicini in adj.items() if len(vicini) == 2)
    seen = {corner_light}

    first_row = [corner_light]
    curr = adj[corner_light][0]
    first_row.append(curr)
    seen.add(curr)

    while(len(first_row)) < N:
        next_light = next(
            v for v in adj[curr]
            if v not in seen and len(adj[v]) <= 3
        )
        first_row.append(next_light)
        seen.add(next_light)
        curr = next_light

    matrix = [first_row]
    for _ in range(N-1):
        last_row = matrix[-1]
        new_row = []
        for x in last_row:
            light_under_x = next(v for v in adj[x] if v not in seen)
            new_row.append(light_under_x)
            seen.add(light_under_x)
        matrix.append(new_row)
    return matrix

def check_and_solve(matrix, constraints) -> bool:
    pos = {int(val): (r, c) for r, row in enumerate(matrix) for c, val in enumerate(row)}
    r1_int, c1_int = pos[1]
    r1_target, c1_target = constraints[1]
    dr = r1_target - r1_int
    dc = c1_target - c1_int

    for node_id, (r_target, c_target) in constraints.items():
        r_int, c_int = pos[node_id]
        if (r_int + dr, c_int + dc) != (r_target, c_target):
            return None

    r_2026, c_2026 = pos[2026]
    return (r_2026 + dr, c_2026 + dc)


def part1(adj: dict[list]) ->  int:
    # Matrix N*N
    N = isqrt(len(adj))
    matrix = build_matrix(adj)
    print(matrix)
    print(matrix[N//2][N//2])
    return matrix[N//2][N//2]
    

def part2(adj: dict[list]) -> int:
    # Matrix N*N
    N = isqrt(len(adj))
    matrix = build_matrix(adj)
    matrix_t = np.transpose(matrix)
    constraints = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }

    for _ in range(4):
        ans = check_and_solve(matrix, constraints)
        if ans is not None:
            return ans

        ans_t = check_and_solve(matrix_t, constraints)
        if ans_t is not None:
            return ans_t
        
        matrix = np.rot90(matrix)
        matrix_t = np.rot90(matrix_t)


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
