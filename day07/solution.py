import argparse
from pathlib import Path
import matplotlib.pyplot as plt

def parse(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()

def parse_instruction(splitted_line):
    if 'at' in splitted_line:
        x, y = splitted_line[-1].split(",")
        return ('at', int(x), int(y))

    if 'from' in splitted_line:
        x, y = splitted_line[-3].split(",")
        from_point = splitted_line[-1]
        return ('from', from_point, int(x), int(y))

    if 'between' in splitted_line:
        a, b = splitted_line[-3], splitted_line[-1]
        return ('between', a, b)



def part1(data: list[str]) -> list[str]:
    coords_map = {}
    rules = {}
    for rule in data:
        splitted_line = rule.split()
        point = splitted_line[0]
        rules[point] = parse_instruction(splitted_line)

    def solve(point):
        if point in coords_map:
            return coords_map[point]

        if 'at' in rules[point]:
            coords_map[point] = (rules[point][1], rules[point][2])
            return coords_map[point]
        if 'from' in rules[point]:
            px, py = solve(rules[point][1])
            dx, dy = rules[point][2], rules[point][3]
            coords_map[point] = (px + dx, py + dy)
            return coords_map[point]
        if 'between' in rules[point]:
            px, py = solve(rules[point][1])
            px2, py2 = solve(rules[point][2])

            coords_map[point] = ((px + px2)//2, (py + py2)//2)

            return coords_map[point]


    return solve("SHOVEL")


def part2(data: list[str]) -> list[str]:
    coords_map = {}
    rules = {}
    for rule in data:
        splitted_line = rule.split()
        point = splitted_line[0]
        rules[point] = parse_instruction(splitted_line)
    
    def solve(point):

        if point in coords_map:
            return coords_map[point]
        if 'at' in rules[point]:
            coords_map[point] = (rules[point][1], rules[point][2])
            return coords_map[point]
        if 'from' in rules[point]:
            px, py = solve(rules[point][1])
            dx, dy = rules[point][2], rules[point][3]
            coords_map[point] = (px + dx, py + dy)
            return coords_map[point]
        if 'between' in rules[point]:
            px, py = solve(rules[point][1])
            px2, py2 = solve(rules[point][2])

            coords_map[point] = ((px + px2)//2, (py + py2)//2)

            return coords_map[point]

    for point in rules:
        try:
            solve(point)
        except:
            continue

    points = set(coords_map.values())
    for x, y in points:
        if (x + 1, y + 1) in coords_map and (x + 1, y - 1) in coords_map and (x - 1, y - 1) in coords_map and (x - 1, y + 1) in coords_map:
            print(x, y)
            return (x, y)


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
