"""Create the folder skeleton for a new day.

Usage: uv run scripts/new_day.py 3
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(__file__).resolve().parent / "template.py"


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: uv run scripts/new_day.py <day-number>")

    day_dir = ROOT / f"day{int(sys.argv[1]):02d}"
    day_dir.mkdir(parents=True, exist_ok=True)
    solution = day_dir / "solution.py"
    if not solution.exists():
        shutil.copy(TEMPLATE, solution)
    (day_dir / "input.txt").touch()

    print(f"Created {day_dir.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
