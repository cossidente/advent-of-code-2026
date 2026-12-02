from collections import defaultdict
from functools import reduce
from operator import mul
from pathlib import Path

from numpy import prod


def main() -> None:
    directory = Path(__file__).resolve().parent
    data = [
        int(line)
        for line in (directory / "input.txt").read_text(encoding="utf-8").splitlines()
    ]

    freqs = defaultdict(int)
    for num in data:
        freqs[num] += 1

    three_most_common = sorted(freqs.items(), key=lambda x: x[1], reverse=False)[:3]
    
    keys = [key for key, _ in three_most_common]

    result = prod(keys)
    
    (directory / "output.txt").write_text(str(result), encoding="utf-8")


if __name__ == "__main__":
    main()
