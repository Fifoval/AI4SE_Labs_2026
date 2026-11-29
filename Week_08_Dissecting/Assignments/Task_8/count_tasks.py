# Created by Claude Code (model: claude-opus-5-5)
"""Print how many tasks Week 8 has.

Counts the ``Task_*`` folders in ``Week_08_Dissecting/Assignments``
(bonus tasks are counted too and reported separately).

Usage:
    python count_tasks.py
"""

from pathlib import Path

ASSIGNMENTS_DIR = Path(__file__).resolve().parent.parent


def main() -> None:
    tasks = sorted(
        p.name for p in ASSIGNMENTS_DIR.iterdir()
        if p.is_dir() and p.name.startswith("Task_")
    )
    bonus = [name for name in tasks if "bonus" in name.lower()]
    print(f"Week 8 has {len(tasks)} tasks ({len(bonus)} bonus).")


if __name__ == "__main__":
    main()
