import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal


@dataclass(frozen=True)
class Instruction:
    operation: Literal["add", "subtract_from"]
    value: int
    condition: tuple[Literal["<", ">"], int] | None = None

    @classmethod
    def parse(cls, line: str) -> "Instruction":
        match = re.fullmatch(
            r"acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?", line
        )
        if match:
            value, operator, threshold = match.groups()
            condition = (operator, int(threshold)) if operator else None
            return cls("add", int(value), condition)

        match = re.fullmatch(
            r"acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?", line
        )
        if match:
            value, operator, threshold = match.groups()
            condition = (operator, int(threshold)) if operator else None
            return cls("subtract_from", int(value), condition)

        raise ValueError(f"Invalid instruction: {line!r}")

    def apply(self, acc: int) -> int:
        if self.condition is not None:
            operator, threshold = self.condition
            if (operator == "<" and acc >= threshold) or (
                operator == ">" and acc <= threshold
            ):
                return acc

        if self.operation == "add":
            return acc + self.value
        return self.value - acc

    def preimage(self, output_acc: int) -> set[int]:
        if self.operation == "add":
            pre_acc = output_acc - self.value
        else:
            pre_acc = self.value - output_acc
        
        if self.condition is None:
            return {pre_acc}

        operator, threshold = self.condition
        candidates = set()
        executes = (
            pre_acc < threshold if operator == "<"
            else pre_acc > threshold
        )
        if executes:
            candidates.add(pre_acc)

        skips = (
            output_acc >= threshold if operator == "<"
            else output_acc <= threshold
        )
        
        if skips:
            candidates.add(output_acc)

        return candidates

def parse(path: Path) -> list[Instruction]:
    return [
        Instruction.parse(line)
        for line in path.read_text(encoding="utf-8").splitlines()
    ]


def part1(data: list[Instruction]) -> int:
    acc = 2026
    for instruction in data:
        acc = instruction.apply(acc)
    print(acc)
    return acc


def part2(data: list[Instruction]) -> list[Instruction]:
    candidates = {2026}
    for instruction in reversed(data):
        previous = set()
        for candidate in candidates:
            previous.update(instruction.preimage(candidate))
        candidates = previous
    print(len(candidates))
    return len(candidates)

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
