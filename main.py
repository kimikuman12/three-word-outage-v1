"""Print a three-word production outage alert with a parenthetical reason."""

from pathlib import Path

# Exactly three alert words, then the parenthetical punchline: the dashboard
# is only calm because the thing that would report trouble is already gone.
ENTRY = "Everything Is Green (monitoring died first)"
assert len(ENTRY.split("(", 1)[0].split()) == 3
assert 1 <= len(ENTRY) <= 140


def main() -> None:
    # The harness provides /output; locally, fall back to ./output.
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
