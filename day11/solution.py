import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

INF = float("inf")

def intersect(
    a, b
):
    low = max(a[0], b[0])
    hi = min(a[1], b[1])
    return (low, hi) if low <= hi else None


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for low, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]
        if low <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((low, hi))
    return merged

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

    def preimage_intervals(self, low, hi) -> set[int]:
        if self.operation == "add":
            pre_int = (low - self.value, hi - self.value)
        else:
            pre_int = (self.value - hi, self.value - low)
        
        if self.condition is None:
            return [pre_int]

        operator, threshold = self.condition
        out = []

        if operator == "<":
            exec_seg = intersect(pre_int, (-INF, threshold - 1))
            skip_seg = intersect((low, hi), (threshold, INF))
        else:
            exec_seg = intersect(pre_int, (threshold + 1, INF))
            skip_seg = intersect((low, hi), (-INF, threshold))

        if exec_seg is not None:
            out.append(exec_seg)
        if skip_seg is not None:
            out.append(skip_seg)
        return out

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
    intervals = [(2026, 2026)] # (target) 
    for instruction in reversed(data):
        previous = []
        for low, hi in intervals:
            previous.extend(instruction.preimage_intervals(low, hi))
        intervals = merge_intervals(previous)
    total = sum(hi - low + 1 for low, hi in intervals)
    print(total)
    return total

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
