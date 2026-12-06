import argparse
from collections import deque
import re
from pathlib import Path


def parse(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return re.findall(r"\[([^\]]+)\]", text)

def perform_operation(val: str, instruction: str):
    prev = val
    if instruction.isdigit():
        if val == "0":
            val = instruction
        else:
            val += instruction
    elif instruction.startswith("*"):
        val = str(int(val) * int(instruction[1:]))
    elif instruction.startswith("/"):
        val = str(int(val) // int(instruction[1:]))
    elif "->" in instruction:
        a, b = instruction.split("->")
        val = str(int(val.replace(a, b)))
    elif instruction == "oct":
        val = str(oct(int(val)))[2:]
    elif instruction == "bksp":
        if len(val) == 1:
            val = "0"
        else:
            val = val[:-1]
    if val > "9999":
        return prev
    return val

def part1(data: list[str]) -> list[str]:
    q = deque([("0", 0)])
    ans = set()
    while q:
        val, ops = q.popleft()
        if ops <= 3:
            ans.add(int(val))
        if ops < 3:
            for instruction in data:
                q.append((perform_operation(val, instruction), ops + 1))
    return sum(ans)
        
        

def part2(data: list[str]) -> list[str]:
    q = deque(["0"])
    ans = set()
    while q:
        val = q.popleft()
        if len(val) <= 4:
            ans.add(int(val))
            for instruction in data:
                new_val = perform_operation(val, instruction)
                if int(new_val) not in ans:
                    q.append(new_val)
    return sum(ans)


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
