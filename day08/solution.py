import argparse
from math import isqrt
from pathlib import Path


def parse(path: Path) -> tuple[str, int, int]:
    data = path.read_text(encoding="utf-8").splitlines()
    seed = data[0].split()[-1]
    start = data[1].split()[-1]
    length = data[2].split()[-1]

    return seed, int(start), int(length)

def part1(data: tuple[str, int, int]) -> str:
    seed, start, length = data
    N = 0
    while len(seed) < start + length:
        letters = seed[N:2*N+1]
        seed += letters[::-1]
        N += 1
    password = seed[start-1:start+length - 1]
    print(password)
    return password


def character_at(seed: str, index: int) -> str:
    seed_length = len(seed)
    while index >= seed_length:
        block = (isqrt(1 + 8 * (index - seed_length)) - 1) // 2
        block_start = seed_length + block * (block + 1) // 2
        offset_in_block = index - block_start
        index = 2 * block - offset_in_block
    return seed[index]


def part2(data: tuple[str, int, int]) -> str:
    seed, start, length = data
    offset = 100000000000000
    first_index = start + offset - 1
    password = "".join(
        character_at(seed, first_index + i)
        for i in range(length)
    )
    print(password)
    return password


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
