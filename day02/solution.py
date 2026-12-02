import argparse
from pathlib import Path


def parse(path: Path) -> str:
    return path.read_text(encoding="utf-8")

alphabet = "roygbv"    
order = {c : idx for idx, c in enumerate(alphabet)}

def distance(next_c: str, current: str):
    if order[next_c] > order[current]:
        return order[next_c] - order[current]
    else:
        return len(alphabet) - (order[current] - order[next_c])

def part1(data: str) -> int:
    travel = 0
    current = 'r'

    for instruction in data:
        travel += distance(instruction, current)
        current = instruction

    return travel


def part2(data: str) -> int:
    counter = [0] * len(alphabet)
    n = len(data)
    current = 'r'
    travel = 0
    for instruction in data:
        counter[order[instruction]] += 1

    while n > 0:
        dist = -1
        for a in alphabet:
            d = distance(a, current)
            if counter[order[a]] != 0 and d>dist:
                next_i = a
                dist = d
        current = next_i
        travel += int(dist) + (max(0, counter[order[current]] - 1) * len(alphabet))
        n -= counter[order[current]]
        counter[order[current]] = 0
        
    return travel
        
        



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
