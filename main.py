import os
from pathlib import Path

LINE = "I left early, but my elevator stopped at every floor collecting side quests; apparently I was the escort mission."


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
