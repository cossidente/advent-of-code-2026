import argparse
from collections import deque
from pathlib import Path


def parse(path: Path) -> list[list[list[str]]]:
    regions = []
    region = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            region.append(list(line))
        elif region:
            regions.append(region)
            region = []
    if region:
        regions.append(region)
    return regions

MOVES = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}
DIRS = list(MOVES.values())

def find_robots(region: list[list[str]]):
    robots = []
    n, m = len(region), len(region[0])
    for i in range(n):
        for j in range(m):
            if region[i][j] == '@':
                robots.append((i, j))
    return robots

def find_shelters(region: list[list[str]]):
    shelters = []
    n, m = len(region), len(region[0])
    for i in range(n):
        for j in range(m):
            if region[i][j] == 'S':
                shelters.append((i, j))
    return shelters

def bfs(region, start):
    n, m = len(region), len(region[0])

    dist = [[-1] * m for _ in range(n)]
    q = deque([start])

    dist[start[0]][start[1]] = 0

    while q:
        x, y = q.popleft()

        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy

            if not (0 <= nx < n and 0 <= ny < m):
                continue

            if region[nx][ny] == '#':
                continue

            if dist[nx][ny] != -1:
                continue

            dist[nx][ny] = dist[x][y] + 1
            q.append((nx, ny))

    return dist


def find_shared_moves(region, shelters, robots):
    shelters = set(shelters)

    start = tuple(robots)

    queue = deque([(start, 0)])
    visited = {start}

    rows = len(region)
    cols = len(region[0])

    while queue:
        state, dist = queue.popleft()
        if all(pos in shelters for pos in state):
            return dist

        for dx, dy in MOVES.values():
            next_positions = []

            for x, y in state:
                nx, ny = x + dx, y + dy

                if (
                    0 <= nx < rows
                    and 0 <= ny < cols
                    and region[nx][ny] != "#"
                ):
                    next_positions.append((nx, ny))
                else:
                    next_positions.append((x, y))

            next_state = tuple(next_positions)

            if next_state == state:
                continue

            if len(set(next_state)) != len(next_state):
                continue

            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, dist + 1))

    return None


def part1(data: list[list[list[str]]]) -> int:
    totals = []
    for region in data:
        matrix_robot_shelter = []
        total = 0
        shelters = find_shelters(region)

        for robot in find_robots(region):
            dist = bfs(region, robot)

            row = []
            for sx, sy in shelters:
                row.append(dist[sx][sy])

            matrix_robot_shelter.append(row)
            if sum(distance != -1 for distance in row) == 1:
                total += sum(distance for distance in row if distance != -1)

        totals.append(total)
    ans = 1
    for total in totals:
        ans *= total
    print(ans)
    return ans


def part2(
    data: list[list[list[str]]],
) -> int:
    ans = 1
    for region in data:
        robots = find_robots(region)
        shelters = find_shelters(region)
        print(ans)
        ans *= find_shared_moves(region, shelters, robots)
    return ans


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
