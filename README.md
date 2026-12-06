# aoc-26

My Advent of Code 2026 solutions in Python.

## Structure

```text
aoc-26/
├── day01/
│   ├── solution.py      # both parts
│   └── input.txt        # shared input
├── day02/
│   ├── solution.py
│   ├── input1.txt       # input for part 1
│   └── input2.txt       # input for part 2
├── scripts/
│   ├── template.py      # starting point for a new solution
│   └── new_day.py       # creates a new day
├── tests/
├── pyproject.toml
└── uv.lock
```

Each `solution.py` has a parser and a function for each part. Day 01 uses the
same input for both parts; day 02 uses a separate input for each part. Results
are written to `output1.txt` and `output2.txt` in the same directory. These
generated files are ignored by Git.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

```bash
uv sync
```

## Usage

Run both parts:

```bash
uv run day01/solution.py
```

Or run just one part:

```bash
uv run day01/solution.py 1
uv run day01/solution.py 2
```

Create a new day:

```bash
uv run scripts/new_day.py 3  # creates day03/solution.py and day03/input.txt
```

The template uses one input for both parts. If a day needs separate inputs,
adjust its solution to read the appropriate file for each part, as in day 02.
The scaffold does not overwrite an existing solution or input.

Run the tests:

```bash
uv run python -m unittest discover -s tests
```

## Progress

| Day    | Part 1  | Part 2  |
|:------:|:-------:|:-------:|
| 01     | ⭐      | ⭐      |
| 02     | ⭐      | ⭐      |
| 03     | ⭐      | ⭐      |
| 04     | ⭐      | ⭐      |
| 05     | ⭐      | ⭐      |
| 06     | ⭐      | ⭐      |
